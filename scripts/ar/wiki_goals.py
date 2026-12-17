#!/usr/bin/env python3
"""Extrae los goles (quién, minuto, penal o en contra) de las fichas de partido de Wikipedia y los
vincula con los partidos de la base argentina.

Uso:
  python3 -I scripts/ar/wiki_goals.py <base.db> <salida.csv> <carpeta-wikitexto> [...más carpetas]

Cada carpeta tiene archivos .wiki con el wikitexto de un artículo (temporadas de clubes en Wikipedia
en inglés, «2019–20 Club Atlético Boca Juniors season», y ediciones de copas) y, opcionalmente, un
.url al lado con su dirección, que queda en `source_ref`. Lee las plantillas {{football box}} y
{{footballbox collapsible}}: date, team1, team2, score, goals1, goals2.

De cada equipo se toman sus goles solo si la cantidad listada coincide con su marcador (muchas fichas de
artículos de club listan solo los goles propios: se guarda ese lado) y si está en la base: misma fecha (±1 día), mismo resultado y al menos un club
reconocible por nombre. Los goles en contra se anotan al equipo que los recibe a favor, como en la ficha.
Las tarjetas y cambios ({{yel}}, {{sent off}}, {{sub}}) se ignoran.

Salida: match_id,team_id,player,minute,kind,source_ref (kind: gol, penal o en contra). La licencia es la
de Wikipedia (CC BY-SA 4.0); `source_ref` lleva el artículo.
"""
import collections
import html
import csv
import datetime as dt
import os
import re
import sqlite3
import sys
import unicodedata

MONTHS = {m: i + 1 for i, m in enumerate(
    'january february march april may june july august september october november december'.split())}
MONTHS_ES = {m: i + 1 for i, m in enumerate(
    'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split())}


def key(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not ('̀' <= c <= 'ͯ'))
    return re.sub(r'[^a-z0-9]', '', s.lower())


def templates(text, names):
    """Devuelve el cuerpo de cada plantilla {{name ...}} (respetando llaves anidadas)."""
    out = []
    low = text.lower()
    for name in names:
        start = 0
        pat = '{{' + name
        while True:
            i = low.find(pat, start)
            if i < 0:
                break
            depth, j = 0, i
            while j < len(text) - 1:
                if text.startswith('{{', j):
                    depth += 1
                    j += 2
                    continue
                if text.startswith('}}', j):
                    depth -= 1
                    j += 2
                    if depth == 0:
                        break
                    continue
                j += 1
            out.append((i, text[i + 2:j - 2]))
            start = j
    seen, res = set(), []
    for i, b in sorted(out):
        if i not in seen:  # «football box» también encuentra «football box collapsible»
            seen.add(i); res.append(b)
    return res


def split_params(body):
    """Parte «name|a=b|c=d» en un dict, sin cortar dentro de [[...]] ni {{...}}."""
    parts, depth_sq, depth_br, cur = [], 0, 0, ''
    i = 0
    while i < len(body):
        two = body[i:i + 2]
        if two == '[[':
            depth_sq += 1; cur += two; i += 2; continue
        if two == ']]':
            depth_sq -= 1; cur += two; i += 2; continue
        if two == '{{':
            depth_br += 1; cur += two; i += 2; continue
        if two == '}}':
            depth_br -= 1; cur += two; i += 2; continue
        if body[i] == '|' and depth_sq == 0 and depth_br == 0:
            parts.append(cur); cur = ''; i += 1; continue
        cur += body[i]; i += 1
    parts.append(cur)
    params = {}
    for p in parts[1:]:
        if '=' in p:
            k, v = p.split('=', 1)
            params[k.strip().lower()] = v.strip()
    return params


def strip_links(s):
    s = s.replace("'''", '').replace("''", '')
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    s = re.sub(r'\{\{[^{}]*\}\}', '', s)
    s = re.sub(r'<[^>]+>', '', s)
    return s.strip()


def parse_date(s, years=()):
    try:
        return _parse_date(s) or _partial_date(s, years)
    except ValueError:   # fecha imposible en la ficha (31 de junio): se descarta
        return None


def _partial_date(s, years):
    """«11 de febrero» sin año (anexos de resultados de es.wiki): el año sale del título del artículo; en una
    temporada de dos años, julio-diciembre es el primero y enero-junio el segundo."""
    if not years:
        return None
    m = re.search(r'(\d{1,2})(?:\s+de)?\s+([a-záéíóú]+)', strip_links(s).lower())
    mon = m and (MONTHS.get(m.group(2)) or MONTHS_ES.get(key(m.group(2))))
    if not mon:
        return None
    return dt.date(years[0] if mon >= 7 or len(years) == 1 else years[-1], mon, int(m.group(1)))


def title_years(name):
    """Años del título: «Torneo Clausura 2011» → (2011,); «… 2012-13 …» → (2012, 2013)."""
    m = re.search(r'((?:19|20)\d{2})\s*[-–]\s*(\d{2,4})', name)
    if m:
        a, b = int(m.group(1)), m.group(2)
        return (a, int(b) if len(b) == 4 else a // 100 * 100 + int(b))
    ys = sorted({int(y) for y in re.findall(r'(?<!\d)((?:19|20)\d{2})(?!\d)', name)})
    return tuple(ys[:2])


def _parse_date(s):
    m = re.search(r'\{\{\s*fecha\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})\s*\|\s*(\d{4})', s, re.I)
    if m:
        return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    m = re.search(r'\{\{\s*(?:start date|dts|fecha)[^|]*\|\s*(\d{4})\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})', s, re.I)
    if m:
        return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    t = strip_links(s).lower()
    m = re.search(r'(\d{1,2})(?:\s+de)?\s+([a-záéíóú]+)(?:\s+de)?\s+(\d{4})', t)
    if m:
        mon = MONTHS.get(m.group(2)) or MONTHS_ES.get(key(m.group(2)))
        if mon:
            return dt.date(int(m.group(3)), mon, int(m.group(1)))
    m = re.search(r'([a-z]+)\s+(\d{1,2}),?\s+(\d{4})', t)
    if m and m.group(1) in MONTHS:
        return dt.date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2)))
    m = re.search(r'(\d{4})-(\d{2})-(\d{2})', t)
    if m:
        return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def team_name(s):
    """«[[Club Atlético Huracán|Huracán]] {{fbaicon|ARG}}» → («Club Atlético Huracán», «Huracán»)."""
    s = re.sub(r'\[\[(?:file|archivo|imagen|image):[^\]]*\]\]', '', s, flags=re.I)   # escudos y banderas
    m = re.search(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]', s)
    if m:
        return [re.sub(r'\s*\(.*?\)', '', m.group(1)).strip(), (m.group(2) or m.group(1)).strip()]
    plain = strip_links(s)
    return [plain]


GOAL_TPL = re.compile(r'\{\{\s*(goal|pengoal|penalty goal|ogoal|own goal|gol|gol en contra|gol penal|penalti|penal)\s*((?:\|[^{}]*)?)\}\}', re.I)


def parse_goals(field):
    """Goles de un lado: [(jugador, minuto, tipo)]."""
    goals = []
    # Cada jugador va separado por <br>, salto de línea o «;». El nombre es el enlace o el texto antes de la plantilla.
    for item in re.split(r'<br\s*/?>|\n|;', field):
        if not GOAL_TPL.search(item):
            continue
        link = re.search(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]', item)
        if link:
            player = re.sub(r'^:?[a-z]{2,3}:', '', re.sub(r'\s*\(.*?\)', '', link.group(1))).strip(' *:#')   # sin «pt:» de interwiki
        else:
            player = strip_links(item.split('{{', 1)[0]).strip(' ,*:#')
        player = re.sub(r'[\u0591-\u05c7\u200b-\u200f\u00ad]', '', player).strip()   # signos invisibles pegados al nombre
        if not player or '|' in player or ']' in player:
            continue
        for tm in GOAL_TPL.finditer(item):
            kind_tpl = tm.group(1).lower()
            args = [a.strip() for a in tm.group(2).split('|')[1:]]
            # {{goal|65||73|pen.}}: minutos en posiciones impares, notas en las pares.
            pairs = []
            for k in range(0, len(args), 2):
                minute = args[k]
                note = args[k + 1] if k + 1 < len(args) else ''
                if minute or note:
                    # {{goal|22, 45}}: varios minutos en un mismo argumento
                    parts = [x for x in re.split(r'\s*,\s*', minute) if x] if re.fullmatch(r"[\d+'\s,]+", minute or '-') else [minute]
                    pairs += [(x, '') for x in parts[:-1]] + [(parts[-1] if parts else '', note)]
            if not pairs:
                pairs = [('', '')]
            for minute, note in pairs:
                n = note.lower()
                if kind_tpl in ('ogoal', 'own goal', 'gol en contra') or re.search(r'\bo\.?\s?g\b|\ba\.\s?g\.?|en contra|\bp\.?\s?p\b|propia', n):
                    kind = 'en contra'
                elif kind_tpl in ('pengoal', 'penalty goal', 'gol penal', 'penalti', 'penal') or re.search(r'pen|p\.|^p$', n):
                    kind = 'penal'
                else:
                    kind = 'gol'
                mm = re.match(r"\s*(\d{1,3})(?:\s*\+\s*(\d{1,2}))?", minute)
                minute_txt = (mm.group(1) + (f"+{mm.group(2)}" if mm.group(2) else '')) if mm else ''
                goals.append((player, minute_txt, kind))
    return goals


def parse_score(s):
    t = html.unescape(strip_links(s))  # «0&ndash;1»
    m = re.search(r'(\d+)\s*[–\-−:]\s*(\d+)', t)
    return (int(m.group(1)), int(m.group(2))) if m else None


def boxes(text, years=()):
    for body in templates(text, ['football box collapsible', 'footballbox collapsible', 'football box', 'footballbox', 'partido',
                                '#invoke:football box']):
        p = split_params(body)
        if 'score' not in p and 'score1' in p and 'score2' in p:
            p['score'] = f"{p['score1']}–{p['score2']}"
        if not {'team1', 'team2', 'score'} <= p.keys() and not ({'local', 'resultado'} <= p.keys() and ({'visita', 'visitante'} & p.keys())):
            continue
        t1 = p.get('team1', p.get('local', ''))
        t2 = p.get('team2', p.get('visita', p.get('visitante', '')))
        score = parse_score(p.get('score', p.get('resultado', '')))
        date = parse_date(p.get('date', p.get('fecha', '')), years)
        if not score or not date:
            continue
        g1 = parse_goals(p.get('goals1', p.get('goleslocal', '')))
        g2 = parse_goals(p.get('goals2', p.get('golesvisita', p.get('golesvisitante', ''))))
        yield date, team_name(t1), team_name(t2), score, g1, g2


GENERIC = re.compile(r'\b(club|atletico|atlético|asociacion|asociación|deportivo|deportiva|social|sportivo|cultural|'
                     r'biblioteca|y|de|del|la|el|ca|cd|cs|ac|fc|sc|futbol|fútbol)\b', re.I)


def core(s):
    """Nombre sin palabras genéricas: «Club Atlético Lanús» → «lanus» (antes «clubat…» igualaba a cualquier club)."""
    return key(GENERIC.sub(' ', strip_links(s)))


def same(written, names):
    w = core(written)
    if len(w) < 3:
        return False
    for n in names:
        n = core(n)
        if n and (w[:6] in n or n[:6] in w):
            return True
    return False


def main():
    db_path, out_path, dirs = sys.argv[1], sys.argv[2], sys.argv[3:]
    db = sqlite3.connect(db_path)
    names = {tid: [name, short, tid.replace('-', ' ')] for tid, name, short in
             db.execute('SELECT id, name, short_name FROM teams')}
    by_date = collections.defaultdict(list)
    for row in db.execute('SELECT id, date, home_team_id, away_team_id, home_goals, away_goals FROM matches '
                          'WHERE home_goals IS NOT NULL'):
        by_date[row[1]].append(row)

    stats = collections.Counter()
    goals_by_side = {}
    for d in dirs:
        for fn in sorted(os.listdir(d)):
            if not fn.endswith('.wiki'):
                continue
            text = open(os.path.join(d, fn), encoding='utf-8').read()
            url_file = os.path.join(d, fn[:-5] + '.url')
            ref = open(url_file).read().strip() if os.path.exists(url_file) else fn[:-5]
            for date, n1, n2, (s1, s2), g1, g2 in boxes(text, title_years(fn[:-5].replace('_', ' '))):
                stats['fichas'] += 1
                ok1, ok2 = len(g1) == s1, len(g2) == s2
                if not ok1 and not ok2:
                    stats['goles incompletos'] += 1
                    continue
                if not (ok1 and ok2):
                    stats['un solo lado completo'] += 1
                hit = None
                # ±1 día basta con que cuadre un club; ±2-3 días (partido reprogramado) exige los dos.
                for k in (0, -1, 1, -2, 2, -3, 3):
                    day = (date + dt.timedelta(days=k)).isoformat()
                    both = abs(k) > 1
                    for mid, _, h, a, hg, ag in by_date.get(day, []):
                        for swapped, (m1, m2) in ((False, (n1, n2)), (True, (n2, n1))):
                            if (hg, ag) != ((s2, s1) if swapped else (s1, s2)):
                                continue
                            ok_h = any(same(x, names[h]) for x in m1)
                            ok_a = any(same(x, names[a]) for x in m2)
                            if (ok_h and ok_a) if both else (ok_h or ok_a):
                                hit = (mid, h, a, swapped); break
                        if hit:
                            break
                    if hit:
                        break
                if not hit:
                    stats['sin partido en la base'] += 1
                    continue
                mid, h, a, swapped = hit
                side1, side2 = (a, h) if swapped else (h, a)
                added = False
                for ok, side, gs in ((ok1, side1, g1), (ok2, side2, g2)):
                    # un lado con 0 goles no se guarda: no hay filas que escribir
                    if ok and gs and (mid, side) not in goals_by_side:
                        goals_by_side[(mid, side)] = [(mid, side, *g, ref) for g in gs]
                        added = True
                stats['partidos con goles' if added else 'repetidas'] += 1
    with open(out_path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['match_id', 'team_id', 'player', 'minute', 'kind', 'source_ref'])
        rows = sorted(r for rs in goals_by_side.values() for r in rs)
        w.writerows(rows)
    print(f'{out_path}: {len(rows)} goles en {len({m for m, _ in goals_by_side})} partidos; {dict(stats)}', file=sys.stderr)


if __name__ == '__main__':
    main()
