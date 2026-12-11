#!/usr/bin/env python3
"""Supercopa Libertadores 1990-1997 (partidos de clubes argentinos) desde RSSSF.

Uso: python3 -I scripts/ar/rsssf_supercopa_to_csv.py <dir con supcopaYY.txt y supcopaYYfull.txt> <salida.csv>

Las páginas de RSSSF (https://www.rsssf.org/sacups/supcopaYY.html, guardadas como texto) usan tres formatos:
  A) cuadro de llaves «Equipo  Arg  Equipo  Bra  1-0  0-1  1-1x 2-4p» con fechas en el título de la ronda
     y notas al pie (1990, 1992);
  B) «Equipo (ARG) - Equipo (BRA)   1-0  0-1  4-2 p.» con «[Oct 5-12]» antes de cada llave (1991, 1993-1995);
  C) un partido por línea «Equipo  1-0 Equipo  [Oct 16]» (1996, 1997).
Los resultados de cada llave van desde el punto de vista del primer equipo, que es local en la ida.
Las fechas que la página resumen no trae salen de la página de detalle («full details»).
"""
import collections
import csv
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HEADER = ['date', 'season', 'competition', 'tournament', 'stage', 'home', 'away', 'home_goals', 'away_goals',
          'home_pens', 'away_pens', 'home_country', 'away_country', 'is_final', 'source_ref']
MON = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
CTY = {'arg': 'ARG', 'bra': 'BRA', 'chi': 'CHI', 'uru': 'URU', 'par': 'PAR', 'col': 'COL', 'per': 'PER',
       'ecu': 'ECU', 'bol': 'BOL', 'ven': 'VEN'}

# nombre en RSSSF → (nombre usado en los demás CSV, país); los argentinos se resuelven con el catálogo
CLUBS = {
    'estudiantes': ('Estudiantes de La Plata', 'ARG'), 'estudiantes-lp': ('Estudiantes de La Plata', 'ARG'),
    'argentinos jrs.': ('Argentinos Juniors', 'ARG'), 'arg. juniors': ('Argentinos Juniors', 'ARG'),
    'nacional': ('Nacional', 'URU'), 'nacional montevideo': ('Nacional', 'URU'), 'penarol': ('Peñarol', 'URU'),
    'peñarol': ('Peñarol', 'URU'), 'santos': ('Santos', 'BRA'), 'fc santos': ('Santos', 'BRA'),
    'cruzeiro': ('Cruzeiro', 'BRA'), 'cruzeiro b.h.': ('Cruzeiro', 'BRA'), 'flamengo': ('Flamengo', 'BRA'),
    'olimpia': ('Olimpia', 'PAR'), 'olimpia asunción': ('Olimpia', 'PAR'), 'olimpia as.': ('Olimpia', 'PAR'),
    'grêmio': ('Grêmio', 'BRA'), 'gremio': ('Grêmio', 'BRA'), 'são paulo': ('São Paulo', 'BRA'),
    'sao paulo': ('São Paulo', 'BRA'), 'colo colo': ('Colo-Colo', 'CHI'),
    'atlético nacional': ('Atlético Nacional', 'COL'), 'atl. nacional': ('Atlético Nacional', 'COL'),
    'atl. nacional medellin': ('Atlético Nacional', 'COL'), 'vasco da gama': ('Vasco da Gama', 'BRA'),
    'independiente': ('Independiente', 'ARG'), 'racing club': ('Racing Club', 'ARG'),
    'rácing club': ('Racing Club', 'ARG'), 'vasco': ('Vasco da Gama', 'BRA'),
}
# notas por (fecha, local)
NOTES = {('1997-10-30', 'Vasco da Gama'): 'suspendido a los 70 minutos con 0-2 (piedra a un juez de línea); '
                                          'quedó ese resultado'}


def slug(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not ('̀' <= c <= 'ͯ'))
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


class Clubs:
    def __init__(self):
        teams = json.load(open(os.path.join(ROOT, 'data', 'ar', 'catalog', 'teams.json'), encoding='utf-8'))
        self.arg = {}
        for t in teams:
            for n in [t['id'], t['name']] + t.get('aliases', []):
                self.arg[slug(n)] = t['name']
        self.unknown = set()

    def get(self, raw, cty=None):
        n = re.sub(r'\s+', ' ', raw).strip()
        if n.lower() in CLUBS:
            return CLUBS[n.lower()]
        if cty in (None, 'ARG') and slug(n) in self.arg:
            return self.arg[slug(n)], 'ARG'
        if cty and cty != 'ARG':
            return n, cty
        self.unknown.add((n, cty))
        return n, cty or '?'


def year_of(mon, y):
    return y + 1 if mon <= 2 else y


def iso(y, mon, day):
    return f'{year_of(mon, y):04d}-{mon:02d}-{int(day):02d}'


def stage_name(h):
    h = h.strip().lower()
    for pat, rep in [(r'^first (round|stage)', 'Primera fase'), (r'^preliminary', 'Ronda preliminar'),
                     (r'^1/8', 'Octavos de final'), (r'^second round', 'Octavos de final'),
                     (r'^quarter', 'Cuartos de final'), (r'^semi', 'Semifinales'), (r'^final', 'Final'),
                     (r'^group (\d)', r'Grupo \1')]:
        m = re.match(pat, h)
        if m:
            return re.sub(pat, rep, h[:m.end()]).strip().capitalize() if '\\1' in rep else rep
    return None


def heading_dates(text):
    """'(Oct 26 & Nov 8)', '(Jan 5 & 11, 1991)', '[Nov 5/6, 26/27]', '[Dec 4, 17]' → [(mes, día), (mes, día)]"""
    out, mon = [], None
    for tok in re.findall(r'([A-Za-z]{3})?\.?\s*(\d{1,2})(?:/\d+)?', text):
        if tok[0] and tok[0].lower() in MON:
            mon = MON[tok[0].lower()]
        if mon:
            out.append((mon, int(tok[1])))
    return out[:2]


def full_dates(path):
    """Partidos fechados en las páginas de detalle: [(mes, día, local, visitante, gl, gv)]"""
    out = []
    if not os.path.exists(path):
        return out
    cur = None
    for line in open(path, encoding='utf-8', errors='replace'):
        # ' 7- 9 Buenos Aires, River Plate (ARG)   2-2 (1-1) Nacional Montevideo (URU)'
        m = re.match(r'\s?(\d{1,2})-\s?(\d{1,2})\s+[^,\d]+,\s*(.+?)\s{1,}(?:\(\w+\))?\s*(\d+)-(\d+)\s+\([^)]*\)\s*(.*)', line)
        if m:
            out.append((int(m.group(2)), int(m.group(1)), m.group(3), m.group(6), int(m.group(4)), int(m.group(5))))
            continue
        m = re.match(r'\[([A-Z][a-z]{2}) (\d{1,2})\]', line)
        if m:
            cur = (MON[m.group(1).lower()], int(m.group(2)))
            continue
        # 'River Plate<TAB>2-2<TAB>Grêmio' (1991)
        m = re.match(r'(\S[^\t]*?)(?:\t+|\s{2,})\s*(?:\[\d+\])?(\d+)-(\d+)(?:\[\d+\])?\t+([^\t\[]+)', line)
        if m and cur:
            out.append((cur[0], cur[1], m.group(1), m.group(4), int(m.group(2)), int(m.group(3))))
            cur = None
            continue
        m = re.match(r'([A-Z][a-z]+ \d{1,2}), (\d{4})\s', line)  # 'October 26, 1990   Belo Horizonte'
        if m:
            mm = re.match(r'([A-Za-z]{3})\w* (\d+)', m.group(1))
            cur = (MON[mm.group(1).lower()], int(mm.group(2)))
            continue
        m = re.match(r'(?:\d\w\w leg,?)?\s+(\S.*?)\s*(?:\(\w{3}\))?\s*(\d+)-(\d+) \(\d+-[\d?]+\)\s*(.*)', line)
        if m and cur:
            out.append((cur[0], cur[1], m.group(1), m.group(4), int(m.group(2)), int(m.group(3))))
            cur = None
    return out


def same_club(x, y):
    x, y = slug(re.sub(r'\(.*?\)', '', x)), slug(re.sub(r'\(.*?\)', '', y))
    if not x or not y:
        return False
    words = {w for w in x.split('-') if len(w) >= 5} & {w for w in y.split('-') if len(w) >= 5}
    return x[:5] in y or y[:5] in x or bool(words)


def find_date(fd, home, away, hg, ag, y):
    c = [(mo, d) for mo, d, h, a, gh, ga in fd if same_club(home, h) and same_club(away, a) and (gh, ga) == (hg, ag)]
    return c[0] if len(set(c)) == 1 else None


def parse(path, y, fd, clubs):
    """→ [(fecha, etapa, local, país, visita, país, gl, gv, pl, pv)]"""
    rows = []
    stage, hdates, notes, pending, bdate = None, [], {}, [], None
    lines = open(path, encoding='utf-8', errors='replace').read().split('\n')

    def flush():
        for leg in pending:
            letter = leg.pop()
            d1, d2 = hdates if len(hdates) == 2 else (None, None)
            n = notes.get(letter, '')
            m1 = re.search(r'1st leg ([A-Z][a-z]{2}) (\d+)', n)
            m2 = re.search(r'2nd leg ([A-Z][a-z]{2}) (\d+)', n)
            if m1:
                d1 = (MON[m1.group(1).lower()], int(m1.group(2)))
            if m2:
                d2 = (MON[m2.group(1).lower()], int(m2.group(2)))
            leg.extend([d1, d2])
            rows.append(leg)
        pending.clear()
        notes.clear()

    for line in lines:
        s = line.strip()
        if not s or s.startswith('['):
            m = re.match(r'\[([A-Z][a-z]{2}) (\d{1,2})-(?:([A-Z][a-z]{2}) )?(\d{1,2})\]$', s)
            if m:
                mo1 = MON[m.group(1).lower()]
                bdate = ((mo1, int(m.group(2))), (MON[m.group(3).lower()] if m.group(3) else mo1, int(m.group(4))))
            continue
        st = stage_name(re.sub(r'[\(\[].*', '', s))
        if st and not re.search(r'\d-\d', re.sub(r'[\(\[].*', '', s)):
            flush()
            stage, hdates, bdate = st, heading_dates(s[len(re.sub(r'[\(\[].*', '', s)):]), None
            continue
        m = re.match(r'([a-z]) (1st|2nd) leg', s)
        if m:
            notes[m.group(1)] = s
            continue
        # A) cuadro de llaves
        m = re.match(r'(\S.*?)\s{2,}([A-Z][a-z]{2})\s+(\S.*?)\s{2,}([A-Z][a-z]{2})\s+(\d+)-(\d+)\s+(\d+)-(\d+)\s+'
                     r'\d+-\d+([a-z])?\s*(?:(\d+)-(\d+)p)?', s)
        if m and m.group(2).lower() in CTY and m.group(4).lower() in CTY:
            t1 = clubs.get(m.group(1), CTY[m.group(2).lower()])
            t2 = clubs.get(m.group(3), CTY[m.group(4).lower()])
            pen = (int(m.group(10)), int(m.group(11))) if m.group(10) else None
            pending.append([stage, t1, t2, (int(m.group(5)), int(m.group(6))), (int(m.group(7)), int(m.group(8))),
                            pen, m.group(9) or ''])
            continue
        # B) «Equipo (ARG) - Equipo (BRA)»
        m = re.match(r'(.+?) \(([A-Z]{3})\) - (.+?) \(([A-Z]{3})\)\s{2,}(\d+)-(\d+)(?:\[\w\])?'
                     r'(?:\s+(\d+)-(\d+)(?:\[\w\])?)?(?:\s+(\d+)-(\d+) p\.)?', s)
        if m:
            t1 = clubs.get(m.group(1), m.group(2))
            t2 = clubs.get(m.group(3), m.group(4))
            r1 = (int(m.group(5)), int(m.group(6)))
            if m.group(7) is None:  # partido único (triangular de 1995)
                d = find_date(fd, m.group(1), m.group(3), *r1, y)
                rows.append(['single', stage, t1, t2, r1, None, d])
                continue
            r2 = (int(m.group(7)), int(m.group(8)))
            pen = (int(m.group(9)), int(m.group(10))) if m.group(9) else None
            d1 = bdate[0] if bdate else find_date(fd, m.group(1), m.group(3), *r1, y)
            d2 = bdate[1] if bdate else find_date(fd, m.group(3), m.group(1), r2[1], r2[0], y)
            rows.append([stage, t1, t2, r1, r2, pen, d1, d2])
            bdate = None
            continue
        # C) un partido por línea; los suspendidos traen el marcador en la nota
        s = re.sub(r'(\S)\s+abd\s+(\S.*?)\s+\[([A-Z][a-z]{2} \d+); abandoned at (\d+)-(\d+).*',
                   r'\1  \4-\5 \2  [\3]', s)
        m = re.match(r'(\S.*?)\s+(\d+)-(\d+)\s+(\S.*?)\s*(?:\((\d+)-(\d+) pen\))?\s*'
                     r'(?:\[([A-Z][a-z]{2}) (\d+)\??(?:,[^\]]*)?\])?\s*$', s)
        if m and stage and not re.match(r'\d', s):
            d = (MON[m.group(7).lower()], int(m.group(8))) if m.group(7) else None
            if d is None and hdates:
                d = hdates.pop(0)
            pen = (int(m.group(5)), int(m.group(6))) if m.group(5) else None
            rows.append(['single', stage, clubs.get(m.group(1)), clubs.get(m.group(4)),
                         (int(m.group(2)), int(m.group(3))), pen, d])
    flush()
    out = []
    for r in rows:
        if r[0] == 'single':
            _, st, t1, t2, res, pen, d = r
            out.append([d, st, t1, t2, res, pen])
        else:
            st, t1, t2, r1, r2, pen, d1, d2 = r
            out.append([d1, st + ' (ida)', t1, t2, r1, None])
            out.append([d2, st + ' (vuelta)', t2, t1, (r2[1], r2[0]), (pen[1], pen[0]) if pen else None])
    return out


def main():
    src, out_path = sys.argv[1], sys.argv[2]
    clubs = Clubs()
    final = []
    for y in range(1990, 1998):
        yy = f'{y % 100:02d}'
        fd = full_dates(os.path.join(src, f'supcopa{yy}full.txt'))
        rows = parse(os.path.join(src, f'supcopa{yy}.txt'), y, fd, clubs)
        # ida/vuelta de las llaves escritas partido por partido (1996-97)
        ties = collections.defaultdict(list)
        for r in rows:
            if not r[1].endswith(')') and not r[1].startswith('Grupo'):
                ties[(r[1], frozenset((r[2][0], r[3][0])))].append(r)
        for (st, _), legs in ties.items():
            # en un triangular cada club aparece en más de un cruce de la misma ronda
            teams = [t for (st2, pair) in ties for t in pair if st2 == st]
            if len(legs) == 2 and teams.count(legs[0][2][0]) == 1 and teams.count(legs[0][3][0]) == 1:
                legs.sort(key=lambda r: r[0] or (99, 99))
                legs[0][1], legs[1][1] = st + ' (ida)', st + ' (vuelta)'
            else:
                for r in legs:
                    r[1] = st + ' (triangular)'
        for d, st, t1, t2, res, pen in rows:
            if 'ARG' not in (t1[1], t2[1]):
                continue
            if d is None:
                raise SystemExit(f'sin fecha ({y}): {t1[0]} - {t2[0]} {st}')
            final.append([iso(y, *d), y, 'supercopa-libertadores', f'Supercopa Libertadores {y}', st,
                          t1[0], t2[0], res[0], res[1], pen[0] if pen else '', pen[1] if pen else '',
                          '' if t1[1] == 'ARG' else t1[1], '' if t2[1] == 'ARG' else t2[1],
                          1 if st.startswith('Final') else 0,
                          f'https://www.rsssf.org/sacups/supcopa{yy}.html'])
            note = NOTES.get((final[-1][0], t1[0]))
            if note:
                final[-1][-1] += f' ({note})'
    if clubs.unknown:
        raise SystemExit('clubes sin resolver: ' + '; '.join(sorted(f'{n} ({c})' for n, c in clubs.unknown)))
    final.sort(key=lambda r: (r[0], r[5]))
    with open(out_path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        w.writerows(final)
    c = collections.Counter(r[1] for r in final)
    print(f'{out_path}: {len(final)} partidos; por edición: {dict(sorted(c.items()))}')


if __name__ == '__main__':
    main()
