"""Convierte rhinoah/futbol-argentino-data (CC BY-SA 4.0) al CSV canónico de GaleríaStats AR.

Uso: python3 -I rhinoah_to_csv.py <repo_rhinoah> <dir_salida>
Escribe rhinoah-<competicion>.csv. Solo Primera, Primera Nacional, Copa Argentina y Copa de la Liga, 1990-91 en adelante.
"""
import csv, glob, sys, collections

repo, outdir = sys.argv[1], sys.argv[2]
COLS = ['date', 'season', 'competition', 'tournament', 'stage', 'home', 'away', 'home_goals', 'away_goals',
        'home_pens', 'away_pens', 'home_country', 'away_country', 'is_final', 'source_ref']

rows = []
for f in sorted(glob.glob(repo + '/data/partidos-*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8')):
        t = r['tournament']
        if not (t.startswith('Primera Division') or t in ('Primera Nacional', 'Copa Argentina', 'Copa de la Liga')):
            continue
        if t == 'Primera Division - Nacional' or int(r['season']) < 1990:
            continue
        rows.append(r)

def yy(y): return f"{y % 100:02d}"

def naming(r):
    """-> (competition, tournament, season)"""
    t, L, d = r['tournament'], int(r['season']), r['date']
    if t.startswith('Primera Division'):
        sub = t.split(' - ')[1] if ' - ' in t else None
        if sub == 'Apertura': return 'primera-division', f'Apertura {L}', L
        if sub == 'Clausura': return 'primera-division', f'Clausura {L}', (L if L >= 2025 else L - 1)
        if sub == 'Inicial': return 'primera-division', f'Inicial {L}', L
        if sub == 'Final': return 'primera-division', f'Final {L}', L - 1
        names = {2014: 'Transición 2014', 2015: 'Primera División 2015', 2017: 'Superliga 2017-18',
                 2018: 'Superliga 2018-19', 2019: 'Superliga 2019-20'}
        if L == 2016: return 'primera-division', ('Transición 2016' if d < '2016-07-01' else 'Primera División 2016-17'), 2016
        if L in names: return 'primera-division', names[L], L
        if 2021 <= L <= 2024: return 'primera-division', f'Liga Profesional {L}', L
        raise ValueError(f'sin nombre: {t} {L}')
    if t == 'Primera Nacional':
        if L <= 2013: return 'primera-nacional', f'Primera B Nacional {L}-{yy(L + 1)}', L
        if L in (2014, 2015): return 'primera-nacional', f'Primera B Nacional {L}', L
        if L == 2016: return 'primera-nacional', ('Primera B Nacional 2016' if d < '2016-07-01' else 'Primera B Nacional 2016-17'), 2016
        if L in (2017, 2018): return 'primera-nacional', f'Primera B Nacional {L}-{yy(L + 1)}', L
        if L == 2019: return 'primera-nacional', 'Primera Nacional 2019-20', 2019
        if L == 2020: return 'primera-nacional', 'Transición Primera Nacional 2020', 2020
        return 'primera-nacional', f'Primera Nacional {L}', L
    if t == 'Copa Argentina':
        if L <= 2020: return 'copa-argentina', f'Copa Argentina {L - 1}-{yy(L)}', L - 1
        return 'copa-argentina', f'Copa Argentina {L}', L
    if t == 'Copa de la Liga':
        return 'copa-de-la-liga', ('Copa Diego Maradona 2020' if L == 2020 else f'Copa de la Liga {L}'), L
    raise ValueError(t)

for r in rows:
    r['_comp'], r['_tour'], r['_season'] = naming(r)

# Clubes de Primera por campaña (año de inicio) para ubicar las promociones Primera–B Nacional.
primera_by_season = collections.defaultdict(set)
for r in rows:
    if r['_comp'] == 'primera-division':
        primera_by_season[r['_season']].update((r['home_team'], r['away_team']))

for r in rows:
    if r['_comp'] == 'primera-nacional' and r['matchday'] in ('Promoción 1', 'Promoción 2', 'Promoción'):
        clubs = primera_by_season.get(r['_season'], set())
        if r['home_team'] in clubs or r['away_team'] in clubs:
            r['_comp'] = 'primera-division'
            r['_tour'] = f"Promoción {r['_season'] + 1}"
            r['matchday'] = 'Promoción'

# Ida y vuelta: mismo cruce (en cualquier orden) dentro del mismo torneo y ronda eliminatoria.
groups = collections.defaultdict(list)
for r in rows:
    if r['phase'] == 'eliminacion':
        groups[(r['_comp'], r['_tour'], r['matchday'], frozenset((r['home_team'], r['away_team'])))].append(r)
for g in groups.values():
    if len(g) == 2:
        g.sort(key=lambda r: r['date'])
        g[0]['_leg'], g[1]['_leg'] = ' (ida)', ' (vuelta)'

# Final del campeonato de la Primera Nacional (2020 en adelante): la primera "Final" de la temporada, a partido único.
pn_title_final = set()
by_season = collections.defaultdict(list)
for r in rows:
    if r['_comp'] == 'primera-nacional' and r['matchday'] == 'Final':
        by_season[r['_season']].append(r)
for s, g in by_season.items():
    g.sort(key=lambda r: r['date'])
    if s >= 2020 and not g[0].get('_leg'):
        pn_title_final.add(id(g[0]))

TITLE = {'primera-division': {'Final', 'Desempate', 'Desempate del primer puesto'},
         'copa-argentina': {'Final'}, 'copa-de-la-liga': {'Final'}}

out = collections.defaultdict(list)
seen = set()
dups = 0
for r in sorted(rows, key=lambda r: (r['date'], r['time'])):
    key = (r['date'], r['home_team'], r['away_team'])
    if key in seen:
        dups += 1
        continue
    seen.add(key)
    md = r['matchday']
    comp = r['_comp']
    is_final = md in TITLE.get(comp, set())
    if comp == 'primera-nacional':
        if id(r) in pn_title_final:
            is_final = True
        elif md == 'Partido de desempate del primer puesto':
            is_final = True
        elif md in ('Final', 'Semifinales', 'Cuartos', 'Primera fase', 'Segunda fase', 'Semifinal 1', 'Semifinal 2') and r['_season'] >= 2015:
            md = f'Reducido – {md}'
    if comp == 'primera-division' and r['_tour'] == 'Primera División 2015' and r['phase'] == 'eliminacion':
        is_final = False
        md = ('Liguilla Pre-Sudamericana – ' if md.startswith('Llave') else 'Liguilla Pre-Libertadores – ') + md
    if comp == 'copa-de-la-liga' and r['_tour'] == 'Copa Diego Maradona 2020' and md == 'Final' and r['date'] == '2021-01-16':
        is_final, md = False, 'Final Fase Complementación'
    stage = md + r.get('_leg', '')
    if r['phase'] == 'zonas' and r['group']:
        stage = f"{r['group']} – {stage}"
    ref = r['source']
    if r['status']:
        ref += f" [{r['status']}]"
    out[comp].append({
        'date': r['date'], 'season': r['_season'], 'competition': comp, 'tournament': r['_tour'], 'stage': stage,
        'home': r['home_team'], 'away': r['away_team'], 'home_goals': r['home_score'], 'away_goals': r['away_score'],
        'home_pens': r['home_pens'], 'away_pens': r['away_pens'], 'home_country': '', 'away_country': '',
        'is_final': 1 if is_final else 0, 'source_ref': ref,
    })

for comp, lst in out.items():
    with open(f'{outdir}/rhinoah-{comp}.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        w.writerows(lst)
    print(f'{comp:20s} {len(lst):6d}  finales={sum(x["is_final"] for x in lst)}')
print('duplicados descartados:', dups)
