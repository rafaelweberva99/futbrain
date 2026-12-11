"""Convierte las páginas de RSSSF de la segunda división argentina (1990-91 a 2006-07) al CSV canónico.

Uso:
    python3 -I scripts/ar/rsssf_bnacional_to_csv.py <dir con arg2-91.txt … arg2-07.txt> data/ar/matches

Las páginas se bajan de https://www.rsssf.org/tablesa/arg2-YY.html y se guardan como texto plano
(`arg2-YY.txt`, sin el HTML). Escribe `rsssf-primera-nacional-1990-2007.csv`. Las promociones contra
clubes de Primera van a `primera-division` (torneo «Promoción AAAA», como en rhinoah_to_csv.py) y se
omiten si ya están en otro CSV de `matches/` (misma fecha, local y visitante).

RSSSF permite copiar sus páginas «provided that proper acknowledgement is given to the author»: ver
matches/LICENCIA.md.
"""
import csv, glob, json, os, re, sys, unicodedata, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsssf_b  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT_NAME = 'rsssf-primera-nacional-1990-2007.csv'
HEADER = ['date', 'season', 'competition', 'tournament', 'stage', 'home', 'away', 'home_goals', 'away_goals',
          'home_pens', 'away_pens', 'home_country', 'away_country', 'is_final', 'source_ref']


def slug(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not ('̀' <= c <= 'ͯ'))
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


# ---------------------------------------------------------------- nombres de RSSSF → id del catálogo
# Patrones sobre el slug del nombre tal como lo escribe RSSSF (abreviaturas, erratas, mayúsculas).
PATTERNS = [
    (r'^(a|alte|almirante)-?brown-(a|arr|arrecifes)$|^brown-(a|arr|arrecifes)$|^brown-de-arrecifes$|^a-brown$|^brown$', 'almirante-brown-arrecifes'),
    (r'^(a-de-rosario|argentino|argentino-r|argentino-de-rosario)$', 'argentino-rosario'),
    (r'^argentinos-jrs$', 'argentinos-juniors'),
    (r'^aldosivi-mdp$', 'aldosivi'),
    (r'^atl-?tucuman$|^tucuman$', 'atletico-tucuman'),
    (r'^atletico-raf[a-z]*$|^atl-rafaela$|^rafaela$|^atletico-de-rafaela$|^atletico-rafaela-santa-fe$|^atl-rafaela-santa-fe$', 'atletico-rafaela'),
    (r'^belgrano-?(cba|cordoba)?$', 'belgrano'),
    (r'^(c|cent|central)-cord(oba)?-?(r|ros|rosario)?$', 'central-cordoba-rosario'),
    (r'^(c-de-act-infantiles|com-de-act-infantiles|c-a-i)$', 'cai'),
    (r'^cipolletti-(rn|rio-negro)$', 'cipolletti'),
    (r'^colon-(santa-fe|sta-fe)$', 'colon'),
    (r'^(d|def|defensa)-?y-?(j|justicia)$', 'defensa-y-justicia'),
    (r'^def-de-belgrano$|^defensores$', 'defensores-de-belgrano'),
    (r'^dep-espanol$', 'deportivo-espanol'),
    (r'^dep-moron$', 'deportivo-moron'),
    (r'^deportivo-maipu-(mza|mendoza)$', 'deportivo-maipu'),
    (r'^estudiantes(-bs-as)?$', 'estudiantes-buenos-aires'),
    (r'^ferro-c-o$', 'ferro-carril-oeste'),
    (r'^(general|gral)-paz-juniors(-cordoba)?$', 'general-paz-juniors'),
    (r'^gimn?-y-esgrima-jujuy$|^gimnasia-juj$', 'gimnasia-jujuy'),
    (r'^gimnasia-(entre-rios)$|^gimnasia-y-esgrima-cu$', 'gimnasia-concepcion-del-uruguay'),
    (r'^gimnasia-y-t$', 'gimnasia-y-tiro'),
    (r'^godoy-(cruz|cuz)(-mza|-mendoza)?$', 'godoy-cruz'),
    (r'^huracan-(ba|buenos-aires)$|^huracan$', 'huracan'),
    (r'^huracan-(ctes|corrientes)$', 'huracan-corrientes'),
    (r'^(i|ind|indep|independiente)-?riv(adavia)?$|^rivadavia$|^independiente$', 'independiente-rivadavia'),
    (r'^in?s?tituto-?(cba|cordoba|cordoaba)?$', 'instituto'),
    (r'^(j|juv|juventud)-?antoniana(-s)?$|^antoniana$|^juventud$', 'juventud-antoniana'),
    (r'^olimpo-?(b-blanca|bb)?$', 'olimpo'),
    (r'^racing-?(cba|cordoba|de-cordoba)?$', 'racing-cordoba'),
    (r'^san-maa?rtin-?(t|tuc|tucuman)$', 'san-martin-tucuman'),
    (r'^san-martin-?(m|mza|mendoza)$', 'san-martin-mendoza'),
    (r'^san-martin-?(sj|san-juan)$', 'san-martin-san-juan'),
    (r'^sarmiento$', 'sarmiento-junin'),
    (r'^t?a?alleres-?(cba|cordoba)$', 'talleres'),
    (r'^talleres-re$', 'talleres-remedios-de-escalada'),
    (r'^union-?(sf|sta-fe|santa-fe)$', 'union-santa-fe'),
    (r'^villa-mitre-bahia-blanca$', 'villa-mitre'),
    (r'^estudiantes-ba$', 'estudiantes-buenos-aires'),
]
# Nombres que dependen de la temporada (RSSSF abrevia distinto en cada página).
SEASON_NAMES = {
    (2002, 'San Martín'): 'san-martin-san-juan',
    (2000, 'Atlético'): 'atletico-tucuman',
}
# Abreviaturas que en el catálogo apuntan a otro club pero en la B 1990-2007 son siempre estos
# (Brown de Adrogué, Independiente y Racing Club no jugaron la B Nacional ni promociones en esos años).
OVERRIDE = {
    'brown-a': 'almirante-brown-arrecifes',
    'independiente': 'independiente-rivadavia',
    'racing': 'racing-cordoba',
}
# Clubes invitados o de categorías inferiores que no están en el catálogo: se crean al cargar.
NEW_TEAMS = {
    '9 de Julio (Rafaela)': '9 de Julio (Rafaela)',
    'Argentino de Quilmes': 'Argentino de Quilmes',
    'Deportivo Armenio': 'Deportivo Armenio',
    'Sportivo Dock Sud': 'Dock Sud',  # mismo nombre que usa rhinoah en la Copa Argentina
    'Huracán (San Rafael)': 'Huracán (San Rafael)',
}


class Names:
    def __init__(self, teams_path):
        self.teams = json.load(open(teams_path, encoding='utf-8'))
        self.by_slug = {}
        self.name = {}
        for t in self.teams:
            self.name[t['id']] = t['name']
            for n in [t['id'], t['name']] + t.get('aliases', []):
                self.by_slug[slug(n)] = t['id']

    def resolve(self, raw, season):
        """Devuelve el nombre canónico a escribir en el CSV (el `name` del catálogo, o el nombre nuevo)."""
        if (season, raw) in SEASON_NAMES:
            return self.name[SEASON_NAMES[(season, raw)]]
        if raw in NEW_TEAMS:
            return NEW_TEAMS[raw]
        s = slug(raw)
        if s in OVERRIDE:
            return self.name[OVERRIDE[s]]
        if s in self.by_slug:
            return self.name[self.by_slug[s]]
        for pat, tid in PATTERNS:
            if re.match(pat, s):
                return self.name[tid]
        raise SystemExit(f'nombre de RSSSF sin resolver: {raw!r} (temporada {season})')

    def team_id(self, name):
        return self.by_slug.get(slug(name), slug(name))


# ---------------------------------------------------------------- torneos y fases
def season_label(s):
    return f'{s}-{str(s + 1)[2:]}'


def base_tournament(s):
    return f'Nacional B {season_label(s)}' if s <= 1995 else f'Primera B Nacional {season_label(s)}'


ZONE_ES = [
    (r'^sub-zona\s+(\w+)$', r'Subzona \1'),
    (r'^group\s+(\w+)$', r'Grupo \1'),
    (r'^group metropolitano$', 'Grupo Metropolitano'),
    (r'^group interior$', 'Grupo Interior'),
]
RND_ES = [
    (r'^first round$', 'Primera ronda'), (r'^second round$', 'Segunda ronda'),
    (r'^first stage$', 'Primera fase'), (r'^second stage$', 'Segunda fase'), (r'^third stage$', 'Tercera fase'),
    (r'^quarter-?finals?$', 'Cuartos de final'), (r'^semi-?finals?$', 'Semifinales'), (r'^final$', 'Final'),
    (r'^playoff against (\d+)th place.*$', r'Contra el \1.º'),
]


def tr(pairs, text):
    t = re.sub(r'\s+', ' ', text.strip())
    for pat, rep in pairs:
        if re.match(pat, t, re.I):
            return re.sub(pat, rep, t, flags=re.I)
    return t


def leg_suffix(leg):
    l = leg.lower()
    if l.startswith('first'):
        return ' (ida)'
    if l.startswith('second'):
        return ' (vuelta)'
    return ''


def classify(season, m):
    """→ (categoría, ronda en castellano o '', es_final)."""
    major = re.sub(r'\s+', ' ', m['major']).strip()
    low = major.lower()
    rnd = tr(RND_ES, m['rnd']) if m['rnd'] else ''
    if 'reclassification' in low or 'confirm participation' in low:
        return 'Reclasificatorio', rnd, False
    if low == 'fourth places playoff':
        return 'Desempate por el 4.º puesto', rnd, False
    if low.startswith('playoff against') or (low.startswith('relegation playoff') and season == 1990) \
            or low == 'interior relegation playoff':
        return 'Desempate por el descenso', rnd, False
    if 'promotion/relegation' in low or low.startswith('relegation') or low in ('promotion playoff',) \
            or 'third and fourth promotion' in low or 'corresponding third' in low:
        return 'Promoción', rnd, False
    if 'third promotion playoff qualifying' in low:
        return 'Desempate por la promoción', rnd, False
    if low.startswith('reducido') or 'second promotion place' in low:
        return 'Reducido', rnd, False
    if low == 'second promotion playoff':
        if m['rnd']:
            return 'Reducido', rnd, False
        return 'Final por el segundo ascenso', rnd, False
    if low.startswith('championship playoff') or low == 'first promotion playoff':
        if season == 1992:
            return 'Desempate por el título', rnd, True
        return 'Final', rnd if rnd != 'Final' else '', rnd in ('', 'Final')
    if low == 'playoff':  # 1996-97 y 1997-98: Reducido por el segundo ascenso
        return 'Reducido', rnd, False
    raise SystemExit(f'sección sin clasificar ({season}): {major!r} / {m["rnd"]!r}')


def zone_label(season, major):
    t = re.sub(r'\s+', ' ', major).strip()
    if season == 1996 and t in ('Zona Interior', 'Zona Metropolitana'):
        return 'Zona Permanencia ' + t.split()[1]
    if season == 1996 and t.startswith('Sub-Zona'):
        # RSSSF separa subzonas, pero las fechas interzonales figuran en ambas: se rotula por zona
        return 'Zona Interior' if 'A' in t.split()[-1] else 'Zona Metropolitana'
    if re.match(r'^(torneo )?(apertura|clausura)\b|^nacional b|^primera b', t, re.I):
        return ''
    return tr(ZONE_ES, t)


def main():
    src_dir, out_dir = sys.argv[1], sys.argv[2]
    names = Names(os.path.join(ROOT, 'data', 'ar', 'catalog', 'teams.json'))

    # Clubes de Primera por temporada (para separar las promociones contra Primera)
    primera = collections.defaultdict(set)
    existing = set()
    for f in glob.glob(os.path.join(out_dir, '*.csv')):
        if os.path.basename(f) == OUT_NAME:
            continue
        for r in csv.DictReader(open(f, encoding='utf-8')):
            existing.add((r['date'], names.team_id(r['home']), names.team_id(r['away'])))
            if r['competition'] == 'primera-division' and r['stage'].startswith('Fecha'):
                primera[int(r['season'])].update((names.team_id(r['home']), names.team_id(r['away'])))

    rows, skipped_dup, approx_n = [], 0, 0
    for f in sorted(glob.glob(os.path.join(src_dir, 'arg2-*.txt'))):
        yy = int(re.search(r'arg2-(\d\d)\.txt$', f).group(1))
        season = (1900 if yy > 50 else 2000) + yy - 1
        if not 1990 <= season <= 2006:
            continue
        url = f'https://www.rsssf.org/tablesa/arg2-{yy:02d}.html'
        for m in rsssf_b.parse(f, season):
            home, away = names.resolve(m['home'], season), names.resolve(m['away'], season)
            competition, tournament, is_final = 'primera-nacional', base_tournament(season), False
            if m['rnd'].startswith('Round'):
                n = int(m['rnd'].split()[1])
                z = zone_label(season, m['major'])
                stage = f'{z} – Fecha {n}' if z else f'Fecha {n}'
                if m['top']:
                    year = season if m['top'] == 'Apertura' else season + 1
                    tournament = f'{tournament.rsplit(" ", 1)[0]} {m["top"]} {year}'
            else:
                cat, rnd, is_final = classify(season, m)
                stage = f'{cat} – {rnd}' if rnd else cat
                stage += leg_suffix(m['leg'])
                if cat == 'Promoción':
                    ids = {names.team_id(home), names.team_id(away)}
                    if ids & primera[season]:
                        competition, tournament = 'primera-division', f'Promoción {season + 1}'
            ref = url
            notes = []
            if m['approx']:
                notes.append('fecha aproximada: RSSSF da un rango de días')
                approx_n += 1
            nl = m['note'].lower()
            if 'awd' in nl or 'awarded' in nl:
                notes.append('resultado administrativo')
            elif 'abandoned' in nl or 'suspended' in nl:
                notes.append('suspendido; quedó el resultado')
            if notes:
                ref += ' (' + '; '.join(notes) + ')'
            key = (m['date'], names.team_id(home), names.team_id(away))
            if key in existing:
                skipped_dup += 1
                continue
            existing.add(key)
            rows.append([m['date'], season, competition, tournament, stage, home, away, m['hg'], m['ag'],
                         '' if m['hp'] is None else m['hp'], '' if m['ap'] is None else m['ap'], '', '',
                         1 if is_final else 0, ref])

    rows.sort(key=lambda r: (r[0], r[3], r[5]))
    out = os.path.join(out_dir, OUT_NAME)
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        w.writerows(rows)
    by = collections.Counter((r[2]) for r in rows)
    print(f'{out}: {len(rows)} partidos ({dict(by)}); {skipped_dup} ya estaban en otro CSV; {approx_n} con fecha aproximada')


if __name__ == '__main__':
    main()
