"""Goleadores desde el gamecenter de Promiedos (api.promiedos.com.ar) -> goals/3-promiedos.csv.

Entrada: JSONL del rastreo (uno por partido: n, d, t, sc, ev=[[tipo, minuto, equipo(1|2), [jugador, ...], penales?], ...]).
Tipos: 1 gol, 3 gol de penal, 2 gol en contra (equipo = el beneficiado). Se ignoran tandas de penales.
Cruce con la base: fecha ±1 día, ambos equipos reconocidos por nombre (o uno + resultado idéntico, y se aprende
el otro). Un lado solo se escribe si sus goles suman exactamente el marcador de la base.
Términos de Promiedos (página «Legal»): su información se puede compartir citando la fuente (ver data/ar/matches/LICENCIA.md).
Uso: python3 scripts/ar/promiedos_goals.py <crawl.jsonl> <db> <out.csv>
"""
import csv, json, re, sqlite3, sys, unicodedata, collections
from datetime import date, timedelta

src, dbp, out = sys.argv[1:4]
STOP = {'club', 'atletico', 'atl', 'de', 'del', 'la', 'el', 'cf', 'fc', 'ca', 'sc', 'ac', 'deportivo', 'sportivo', 'y', 'social', 'cultural', 'asociacion', 'futbol'}
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return ' '.join(w for w in re.findall(r'[a-z0-9]+', s))
def core(s): return ' '.join(w for w in norm(s).split() if w not in STOP)

db = sqlite3.connect(dbp)
name2id = collections.defaultdict(set)
for tid, name, short in db.execute('select id, name, short_name from teams'):
    for x in (name, short, tid.replace('-', ' ')):
        if x:
            name2id[norm(x)].add(tid); name2id[core(x)].add(tid)
bydate = collections.defaultdict(list)
for r in db.execute('select id,date,home_team_id,away_team_id,home_goals,away_goals from matches where home_goals is not null'):
    bydate[r[1]].append(r)

def ids_for(name):
    for k in (norm(name), core(name)):
        if len(name2id.get(k, ())) == 1: return next(iter(name2id[k]))
    return None

# Errores de etiqueta de Promiedos, acotados a liga y período: en la B Nacional 2011-12 varios partidos de
# Atlético Tucumán figuran como "san-martin-de-tucuman" (San Martín jugaba el Argentino A; mismas fechas,
# rivales y resultados que Atlético Tucumán en Wikipedia).
LABEL_FIX = [('ebj', '2011-08-01', '2012-06-30', 'san-martin-de-tucuman', 'atletico-tucuman', 'Atlético Tucumán')]
def iso(d): return f'{d[6:10]}-{d[3:5]}-{d[:2]}'

games = {}
for l in open(src):
    r = json.loads(l)
    for lg, d0, d1, bad, good, label in LABEL_FIX:
        if r.get('lg') == lg and r.get('tu') and d0 <= iso(r.get('d') or '00-00-0000') <= d1:
            r['tu'] = [good if u == bad else u for u in r['tu']]
            r['t'] = [label if u == good else t for t, u in zip(r['t'], r['tu'])]
    if r.get('st') == 3 and 'ev' in r and r.get('tu') and r.get('sc') and None not in r['sc']:
        games[r['n']] = r
learned = {}
names = collections.defaultdict(set)
for g in games.values():
    for t, u in zip(g['t'], g['tu']): names[t].add(u)
ambiguous = {u for v in names.values() if len(v) > 1 for u in v}
def tid(name, url):
    # url_name de Promiedos es único por club (el nombre visible no: "Estudiantes" = Buenos Aires o Río Cuarto)
    return learned.get(url) or ids_for(url.replace('-', ' ')) or (None if url in ambiguous else ids_for(name))

def candidates(g):
    dd, mm, yy = g['d'][:10].split('-')
    d0 = date(int(yy), int(mm), int(dd))
    for k in (0, -1, 1):
        for m in bydate.get((d0 + timedelta(k)).isoformat(), []):
            yield m

def match(g, learn):
    h, a = tid(g['t'][0], g['tu'][0]), tid(g['t'][1], g['tu'][1]); sh, sa = int(g['sc'][0]), int(g['sc'][1])
    best = None
    for m in candidates(g):
        if m[2] == h and m[3] == a: return m, False
        if m[2] == a and m[3] == h: return m, True
        if learn and (m[2] == h or m[3] == a) and (m[4], m[5]) == (sh, sa) and best is None:
            best = (m, False)
    if best:
        m = best[0]
        if m[2] == h and a is None: learned[g['tu'][1]] = m[3]
        elif m[3] == a and h is None: learned[g['tu'][0]] = m[2]
        else: return None
        return best
    return None

stats = collections.Counter(); rows = []; done = set()
for learn in (False, True, False):
    for n, g in sorted(games.items()):
        if n in done: continue
        r = match(g, learn)
        if not r: continue
        m, swap = r; done.add(n)
        goals = {1: [], 2: []}
        for typ, minute, team, texts, pens in g['ev']:
            if pens or typ not in (1, 2, 3) or team not in (1, 2) or not texts: continue
            kind = {1: 'gol', 2: 'en contra', 3: 'penal'}[typ]
            mi = (minute or '').replace("'", '').strip()
            goals[team].append((re.sub(r'\s*\($', '', texts[0].strip()), mi, kind))
        sides = [(m[2], goals[2 if swap else 1], m[4]), (m[3], goals[1 if swap else 2], m[5])]
        for team_id, gl, score in sides:
            if score == 0: continue
            if len(gl) != score: stats['lado incompleto'] += 1; continue
            stats['lado ok'] += 1
            for p, mi, kind in gl:
                rows.append([m[0], team_id, p, mi, kind, f'promiedos:{"".join(chr(97+int(c)) for c in str(n))}'])
stats['partidos promiedos'] = len(games); stats['cruzados'] = len(done)
unk = collections.Counter(x for g in games.values() if g['n'] not in done for x, u in zip(g['t'], g['tu']) if not tid(x, u))
with open(out, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['match_id', 'team_id', 'player', 'minute', 'kind', 'source_ref']); w.writerows(rows)
print(dict(stats)); print('aprendidos', sorted(learned.items())); print('sin equipo', unk.most_common(25))
