#!/usr/bin/env python3
"""Extrae los goleadores de las páginas de RSSSF (texto plano) y los vincula con los partidos de la base
argentina.

Uso:
  python3 -I scripts/ar/rsssf_goals.py <base.db> <salida.csv> <página.txt> [...más páginas]

Cada página es el texto de una página de RSSSF guardada con su nombre original: argYY.txt / argYYYY.txt
(Primera), arg2-YY.txt (segunda división), copaYY.txt (Libertadores), supcopaYY[full].txt, conmebolYY.txt,
mercosurYY.txt, sudamcupYY.txt. La URL de origen se arma con el nombre (tablesa/ para arg*, sacups/ para el
resto) y queda en `source_ref`.

RSSSF escribe los goles entre corchetes debajo del partido, con el local primero y los lados separados por
«;» o « - » (en las páginas viejas, en dos columnas):

  Boca Juniors   3-2  Argentinos Juniors
    [Abramovich, Pico, Tapia]       [P.Hernández, Mac Allister]
  Banfield       0-3  Estudiantes-LP
    [Ezequiel Maggiolo 74, Javier Sanguinetti 82og,
     Juan Sebastián Verón 90+4pen]
  Colón (Santa Fe)   Arg  Vélez Sarsfield   Arg   3-1  4-1  7-2      (ida y vuelta: un corchete por partido)

Se acepta un corchete solo si la cantidad de goles leída es igual al marcador de un partido de la base entre
esos dos clubes, con el local que corresponde, en la ventana de años de la página. Si un lado no tiene
separador y los dos equipos marcaron, se descarta. Un gol en contra va al equipo que se benefició, como en
RSSSF. Licencia: RSSSF permite copiar sus páginas citando a los autores (ver data/ar/matches/LICENCIA.md).
"""
import collections
import csv
import datetime as dt
import html
import json
import os
import re
import sqlite3
import sys
import unicodedata

MONTHS = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
SCORE = re.compile(r'(?<![\d:/+\'])(\d{1,2})\s?-\s?(\d{1,2})(?![\d\'])')
NOTE_START = re.compile(r'^\s*(played|at |awarded|originally|abandon|aet|a\.e\.t|susp|replay|match|annul|note|'
                        r'jugado|ida|vuelta|first leg|second leg|both|won|\d+-\d+ on pen|pen)', re.I)
DATE_BR = re.compile(r'^\s*(?:(?:round|fecha|matchday|jornada)\s*\d+\s*)?[\[(]\s*(?:[A-Za-z]+,?\s+)?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})', re.I)
DATE_DM = re.compile(r'^\s*(\d{1,2})\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s*:', re.I)
DATE_MD = re.compile(r'^\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\s*:', re.I)
OG = re.compile(r'\(o\.\)|\b(o\.?\s?g\.?|o/g|own goal|own|en contra|e/c|pp)\b|\d(og|o\.g\.)\b|\(og\)', re.I)
PEN = re.compile(r'\b(pen\.?|p|pk|penalty|penal)\b|\d\s?(pen|p)\b|\(pen\)|\(p\)', re.I)
MINUTE = r"\d{1,3}(?:\s?\+\s?\d{0,2})?'?"   # «90+» sin descuento también
KIND_SUFFIX = r"(?:\s?(?:pen|p|og|o\.g\.|o/g|en|\(pen\)|\(p\)|\(og\)))?"


def key(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not ('̀' <= c <= 'ͯ'))
    return re.sub(r'[^a-z0-9]', '', s.lower())


def years_of(name):
    """Ventana de años de la página: argYY es la temporada que termina en YY; las copas, el año YY."""
    m = re.search(r'(\d{4})', name) or re.search(r'(\d{2})(?!\d)', name)
    if not m:
        return None
    y = int(m.group(1))
    if y < 100:
        y += 1900 if y >= 50 else 2000
    return y - 1, y + 1


def url_of(name):
    base = re.sub(r'\.txt$', '', name)
    folder = 'tablesa' if base.startswith('arg') else 'sacups'
    return f'https://www.rsssf.org/{folder}/{base}.html'


def kind_of(text):
    if OG.search(text):
        return 'en contra'
    if PEN.search(text):
        return 'penal'
    return 'gol'


NAME_KIND = re.compile(r"\((pen\.?|p|o\.?g\.?|o\.|o/g|e/c|own goal)\)|\s(pen\.?|o/g|o\.g\.?|og|e/c|own goal)\s*$", re.I)


def kind_of_name(text):
    """Tipo de gol escrito junto al nombre («Ortega pen», «Sanvicente o/g», «Pérez (p)»), sin confundir iniciales."""
    m = NAME_KIND.search(text)
    return kind_of(m.group(0)) if m else 'gol'


def clean_minute(text):
    m = re.match(r"\s*(\d{1,3})(?:\s?\+\s?(\d{1,2}))?", text)
    return (m.group(1) + (f'+{m.group(2)}' if m.group(2) else ('+' if re.match(r"\s*\d{1,3}\s?\+", text) else ''))) if m else ''


NOTE_NAME = re.compile(r'\b(remaining|score|allowed|stand|played|abandoned|awarded|originally|suspended|replay|minutes)\b', re.I)


def clean_player(s):
    s = re.sub(r'\((?:pen\.?|p|o\.?g\.?|o\.|o/g|e/c|own goal)\)', '', s, flags=re.I)
    s = re.sub(r'\s+(?:o/g|o\.g\.?|og|e/c|own goal|pen\.?)$', '', s.strip(), flags=re.I)
    s = re.sub(r'\s+', ' ', s).strip(' .,*')
    return s


def expand_counts(text):
    """«Saviola (2, 1 pen)» → «Saviola pen, Saviola»: la coma dentro del paréntesis partía el renglón."""
    def rep(m):
        name, n, k = m.group(1).strip(), int(m.group(2)), int(m.group(3))
        if k > n:
            return m.group(0)
        return ', '.join([name + ' pen'] * k + [name] * (n - k))
    return re.sub(r"([^,;\-\[\]()\d]+?)\s*\((\d)\s*,\s*(\d)\s*pen\.?\)", rep, text)


def parse_side(text):
    """«Euller 12, 36, Oseas 15 pen, Sanvicente o/g, Crespo(2), 8' and 88' Carrario» → [(jugador, minuto, tipo)]."""
    text = expand_counts(text.replace("''", "'"))
    text = re.sub(r"(\d)'(?=[A-Za-zÁ-úÑñ])", r"\1' ", text)          # «82'Coria»
    text = re.sub(r"\b([A-ZÁ-Ú][a-záéíóúñ]+)0\b", r"\1o", text)                 # «Palaci0»
    text = re.sub(r"([a-záéíóúñ])(\d)", r"\1 \2", text).replace('pèn', 'pen')   # «Morínigo90+», «90pèn»
    goals, pending, last = [], [], None
    for item in re.split(r',|\band\b(?=\s*\d)', text):
        s = item.strip()
        if not s:
            continue
        if re.fullmatch(MINUTE + KIND_SUFFIX, s, re.I):
            # minuto suelto: otro gol del jugador anterior, o del siguiente si va delante («8' and 88' Carrario»)
            if last is None or "'" in s:
                pending.append((clean_minute(s), kind_of(s)))
            else:
                goals.append((last, clean_minute(s), kind_of(s)))
            continue
        m = re.fullmatch(r"(" + MINUTE + KIND_SUFFIX + r")\s+(\D.*)", s, re.I)       # «4' N.A. Fernández»
        if m:
            name = clean_player(m.group(2))
            if not name:
                return None
            k1 = kind_of(m.group(1))
            goals += [(name, mi, k) for mi, k in pending] + [(name, clean_minute(m.group(1)), k1 if k1 != 'gol' else kind_of_name(m.group(2)))]
            pending, last = [], name
            continue
        if pending:
            return None
        m = re.fullmatch(r"(\D+?)\s*\((\d)\)\s*(.*)", s)                          # «Crespo (2)»
        if m:
            name, extra, count = clean_player(m.group(1)), m.group(3), int(m.group(2))
        else:
            m = re.fullmatch(r"(\D+?)\s+(" + MINUTE + KIND_SUFFIX + r")", s, re.I)    # «Verón 90+4pen»
            if m:
                name = clean_player(m.group(1))
                if not name:
                    return None
                goals.append((name, clean_minute(m.group(2)), kind_of(m.group(2)) if kind_of(m.group(2)) != 'gol' else kind_of_name(m.group(1))))
                last = name
                continue
            if re.search(r'\d', s):
                return None
            name, extra, count = clean_player(s), s, 1
            extra = NAME_KIND.search(s).group(0) if NAME_KIND.search(s) else ''                                # «Sanvicente o/g»
        if not name or len(name) > 40 or ':' in name:
            return None
        goals += [(name, '', kind_of(extra))] * count
        last = name
    if pending:
        return None
    # notas de RSSSF leídas como nombre («Remaining», «Score allowed to stand»): el lado no se usa
    if any(NOTE_NAME.search(g[0]) for g in goals):
        return None
    return goals


def split_sides(groups):
    """Corchetes de un partido → (lado local o None, lado visitante o None) en texto, o un solo texto sin lado."""
    if len(groups) == 2:
        return groups[0], groups[1], False
    text = groups[0]
    for sep in (';', ' - ', ' – '):
        if sep in text:
            a, b = text.split(sep, 1)
            return a, b, False
    return text, None, True   # sin separador: un solo lado, a decidir por el marcador


def team_keys(db):
    names = collections.defaultdict(set)
    for tid, name, short in db.execute('SELECT id, name, short_name FROM teams'):
        for n in (name, short, tid.replace('-', ' ')):
            if n:
                names[tid].add(n)
    path = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'catalog', 'teams.json')
    if os.path.exists(path):
        for t in json.load(open(path, encoding='utf-8')):
            names[t['id']].update([t.get('name', ''), t.get('short', '')] + t.get('aliases', []))
    out = {}
    for tid, ns in names.items():
        ks = set()
        for n in ns:
            k = key(re.sub(r'\b(club|atletico|atlético|ca|cd|ac|sc|fc|asociacion|asociación|deportivo)\b', ' ', n.lower()))
            if len(k) >= 4:
                ks.add(k[:7])
        out[tid] = ks
    return out


def position(linekey, keys):
    pos = [linekey.find(k) for k in keys if k in linekey]
    return min(pos) if pos else -1


def read_blocks(lines):
    """Agrupa cada línea con marcador con los corchetes de goles que la siguen. Devuelve
    (texto del partido, [corchetes], fecha de contexto (mes, día) o None, [días del encabezado de ida y vuelta])."""
    ctx_date, leg_days = None, []
    i, n = 0, len(lines)
    while i < n:
        raw = lines[i]
        line = raw.rstrip()
        m = DATE_BR.match(line)
        if m and not SCORE.search(line[line.find(']') + 1:] if ']' in line else ''):
            ctx_date = (MONTHS[m.group(1).lower()[:3]], int(m.group(2)))
            leg_days = [int(d) for d in re.findall(r'(?<![\d])(\d{1,2})(?![\d])', line[m.start(2):].split(']')[0].split(')')[0])][:3]
            i += 1
            continue
        if not SCORE.search(line.split('[')[0]) or line.startswith((' ', '\t')) and line.lstrip().startswith('['):
            i += 1
            continue
        day = None
        dm, md = DATE_DM.match(line), DATE_MD.match(line)
        if dm:
            day = (MONTHS[dm.group(2).lower()[:3]], int(dm.group(1)))
        elif md:
            day = (MONTHS[md.group(1).lower()[:3]], int(md.group(2)))
        match_text = line.split('[')[0]
        groups_per_bracket = []
        j = i + 1
        while j < n and lines[j].startswith((' ', '\t')) and lines[j].lstrip().startswith('['):
            # un renglón de corchetes; puede seguir en los renglones siguientes hasta cerrar
            text = lines[j]
            # solo sigue en renglones con sangría: RSSSF a veces deja el corchete sin cerrar
            while text.count('[') > text.count(']') and j + 1 < n and lines[j + 1].startswith((' ', '\t')) \
                    and not lines[j + 1].lstrip().startswith('['):
                j += 1
                text += ' ' + lines[j].strip()
            if text.count('[') > text.count(']'):
                text += ']'
            groups = [g.strip() for g in re.findall(r'\[([^\]]*)\]', text)]
            if groups and not NOTE_START.match(groups[0]) and re.search(r'[A-Za-zÁ-ú]{2}', groups[0]):
                groups_per_bracket.append(groups[:2])
            j += 1
        yield match_text, groups_per_bracket, day or ctx_date, leg_days
        i = j


def surname(player):
    k = [key(w) for w in re.split(r'[^A-Za-zÀ-ÿ]+', player)]
    k = [w for w in k if len(w) >= 3 and w not in ('pen', 'own', 'goal')]
    return k[-1] if k else ''


def split_by_roster(unsplit, goals_by_match, matches, out_path, stats):
    """Corchetes sin separador entre local y visitante: cada goleador va al equipo con el que hizo goles en la
    misma época (±400 días, en esta salida o en los otros archivos de goles). Se acepta solo si todos encajan en
    uno de los dos equipos y las cantidades dan el marcador de un único partido."""
    date_of = {r[0]: r[1] for rows in matches.values() for r in rows}
    roster = collections.defaultdict(list)   # (equipo, apellido) → fechas
    def add(mid, team, player, kind):
        if kind != 'en contra' and mid in date_of and surname(player):
            roster[(team, surname(player))].append(dt.date.fromisoformat(date_of[mid]))
    for rs in goals_by_match.values():
        for mid, team, player, _, kind, _ in rs:
            add(mid, team, player, kind)
    gdir = os.path.dirname(os.path.abspath(out_path))
    for f in sorted(os.listdir(gdir)) if os.path.isdir(gdir) else []:
        p = os.path.join(gdir, f)
        if f.endswith('.csv') and os.path.abspath(p) != os.path.abspath(out_path):
            for row in csv.DictReader(open(p, encoding='utf-8')):
                add(row['match_id'], row['team_id'], row['player'], row['kind'])

    def plays_for(team, player, when):
        return any(abs((d - when).days) <= 400 for d in roster.get((team, surname(player)), ()))

    for name, match_text, ga, cands, ref in unsplit:
        found = {}
        for r in cands:
            if r[0] in goals_by_match:
                continue
            when = dt.date.fromisoformat(r[1])
            gh, gv, ok = [], [], True
            for g in ga:
                ih, iv = plays_for(r[2], g[0], when), plays_for(r[3], g[0], when)
                if ih == iv:
                    ok = False
                    break
                if g[2] == 'en contra':
                    ih = not ih
                (gh if ih else gv).append(g)
            if ok and (len(gh), len(gv)) == (r[4], r[5]):
                found[r[0]] = (r, gh, gv)
        if len(found) == 1:
            r, gh, gv = next(iter(found.values()))
            goals_by_match[r[0]] = [(r[0], r[2], *g, ref) for g in gh] + [(r[0], r[3], *g, ref) for g in gv]
            stats['partidos con goles'] += 1
            stats['separados por plantel'] += 1
        else:
            stats['sin partido en la base'] += 1
            if os.environ.get('RSSSF_DEBUG'):
                print('sin separar', name, match_text.strip(), [g[0] for g in ga], file=sys.stderr)


def main():
    db_path, out_path, pages = sys.argv[1], sys.argv[2], sys.argv[3:]
    db = sqlite3.connect(db_path)
    tkeys = team_keys(db)
    matches = collections.defaultdict(list)   # año → [(id, fecha, local, visita, gl, gv)]
    for row in db.execute('SELECT id, date, home_team_id, away_team_id, home_goals, away_goals FROM matches '
                          'WHERE home_goals IS NOT NULL'):
        matches[int(row[1][:4])].append(row)

    stats = collections.Counter()
    goals_by_match = {}
    unsplit = []
    for page in pages:
        name = os.path.basename(page)
        win = years_of(name)
        if not win:
            continue
        ref = url_of(name)
        pool = [r for y in range(win[0], win[1] + 1) for r in matches.get(y, [])]
        # argYY y arg2-YY suelen ser la temporada de agosto a junio que termina en YY; algunas páginas traen
        # además partidos de fuera (por eso la ventana es de tres años), pero ante dos candidatos gana el de adentro
        season_win = ((f'{win[0]}-06-15', f'{win[0] + 1}-08-31')
                      if re.fullmatch(r'arg(2-)?\d\d\.txt', name) else None)
        by_pair = collections.defaultdict(list)
        for r in pool:
            by_pair[(r[2], r[3])].append(r)
        teams_in_pool = {t for r in pool for t in (r[2], r[3])}
        lines = html.unescape(open(page, encoding='utf-8', errors='replace').read()).splitlines()
        for match_text, brackets, day, leg_days in read_blocks(lines):
            if not brackets:
                continue
            lk = key(match_text)
            present = {}
            for t in teams_in_pool:
                p = position(lk, tkeys.get(t, ()))
                if p >= 0:
                    present[t] = p
            if len(present) < 2:
                continue
            for k, groups in enumerate(brackets):
                stats['corchetes'] += 1
                a, b, one_side = split_sides(groups)
                ga = parse_side(a)
                gb = parse_side(b) if b is not None else []
                if ga is None or gb is None:
                    stats['ilegibles'] += 1
                    if os.environ.get('RSSSF_DEBUG'):
                        print('ilegible', name, match_text.strip(), groups, file=sys.stderr)
                    continue
                options = [(ga, gb)] if not one_side else [(ga, []), ([], ga)]
                hits = []
                for gh, gv in options:
                    for (h, v), rows in by_pair.items():
                        if h not in present or v not in present:
                            continue
                        # local: el primero nombrado en la ida (k=0), el segundo en la vuelta (k=1)
                        if k == 0 and present[h] > present[v]:
                            continue
                        if k == 1 and present[h] < present[v]:
                            continue
                        for r in rows:
                            if (r[4], r[5]) == (len(gh), len(gv)) and r[0] not in goals_by_match:
                                hits.append((r, gh, gv))
                if not hits and one_side and len(ga) > 1:
                    # sin separador y con goles de los dos: se intenta después, con los planteles conocidos
                    cands = [r for (h, v), rows in by_pair.items() if h in present and v in present
                             and not (k == 0 and present[h] > present[v]) and not (k == 1 and present[h] < present[v])
                             for r in rows if r[4] + r[5] == len(ga) and r[4] and r[5]]
                    if cands:
                        unsplit.append((name, match_text, ga, cands, ref))
                        continue
                if not hits:
                    stats['sin partido en la base'] += 1
                    if os.environ.get('RSSSF_DEBUG'):
                        print('sin partido', name, match_text.strip(), len(ga), len(gb), sorted(present), file=sys.stderr)
                    continue
                if len(hits) > 1 and day:
                    month, d = day
                    if leg_days and k < len(leg_days):
                        d = leg_days[k]

                    def dist(hit):
                        dd = dt.date.fromisoformat(hit[0][1])
                        best = 999
                        for y in (dd.year - 1, dd.year, dd.year + 1):
                            try:
                                best = min(best, abs((dd - dt.date(y, month, d)).days))
                            except ValueError:
                                pass
                        return best
                    hits.sort(key=dist)
                    if dist(hits[0]) <= 3 and (len(hits) == 1 or dist(hits[1]) > dist(hits[0])):
                        hits = hits[:1]
                    elif len({h[0][0] for h in hits}) > 1 and dist(hits[0]) <= 20 and dist(hits[1]) >= 60:
                        hits = hits[:1]   # fecha de contexto algo corrida, pero el otro candidato es de otra temporada
                if len({h[0][0] for h in hits}) > 1 and season_win:
                    inside = [h for h in hits if season_win[0] <= h[0][1] <= season_win[1]]
                    if len({h[0][0] for h in inside}) == 1:
                        hits = inside
                if len({h[0][0] for h in hits}) != 1:
                    stats['ambiguos'] += 1
                    if os.environ.get('RSSSF_DEBUG'):
                        print('ambiguo', name, match_text.strip(), day, [h[0][0] for h in hits], file=sys.stderr)
                    continue
                r, gh, gv = hits[0]
                goals_by_match[r[0]] = [(r[0], r[2], *g, ref) for g in gh] + [(r[0], r[3], *g, ref) for g in gv]
                stats['partidos con goles'] += 1
    split_by_roster(unsplit, goals_by_match, matches, out_path, stats)
    with open(out_path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['match_id', 'team_id', 'player', 'minute', 'kind', 'source_ref'])
        rows = sorted((m, tm, pl.strip(' -'), *rest) for rs in goals_by_match.values() for m, tm, pl, *rest in rs)
        w.writerows(rows)
    print(f'{out_path}: {len(rows)} goles en {len(goals_by_match)} partidos; {dict(stats)}', file=sys.stderr)


if __name__ == '__main__':
    main()
