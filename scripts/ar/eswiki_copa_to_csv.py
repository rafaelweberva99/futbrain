"""Convierte las páginas de Wikipedia en español de una copa CONMEBOL (wikitexto) al CSV canónico,
solo con los partidos en que juega al menos un club argentino.

Uso:
    python3 -I scripts/ar/eswiki_copa_to_csv.py <competición> <dir con PREF_AAAA.wiki> <salida.csv> [prefijo]

    competición: id de catalog/competitions.json (p. ej. copa-libertadores)
    prefijo:     nombre de archivo de cada edición sin el año (por defecto CL_ → CL_1995.wiki)

El wikitexto se baja con
https://es.wikipedia.org/w/index.php?title=Copa_Libertadores_AAAA&action=raw

Lee tres tipos de bloques:
  - plantillas {{Partido …}} (eliminatorias: fecha completa, penales);
  - tablas {{tablapartidos}} de la fase de grupos (día y mes; el año es el de la edición);
  - cuadros de llaves de las fases previas («Fechas | Local en la ida | Global | … | Ida | Vuelta»).
Los clubes extranjeros llevan su código de país (de las plantillas {{bandera}} de la página), así el
ingest los crea como extranjeros. Licencia de Wikipedia: CC BY-SA 4.0 (ver matches/LICENCIA.md).
"""
import collections, csv, glob, json, os, re, sys, unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HEADER = ['date', 'season', 'competition', 'tournament', 'stage', 'home', 'away', 'home_goals', 'away_goals',
          'home_pens', 'away_pens', 'home_country', 'away_country', 'is_final', 'source_ref']
TITLES = {
    'copa-libertadores': ('Copa Libertadores', 'Copa_Libertadores_{y}'),
    'copa-sudamericana': ('Copa Sudamericana', 'Copa_Sudamericana_{y}'),
    'copa-conmebol': ('Copa Conmebol', 'Copa_Conmebol_{y}'),
    'copa-mercosur': ('Copa Mercosur', 'Copa_Mercosur_{y}'),
    'copa-de-la-liga': ('Copa de la Superliga', 'Copa_de_la_Superliga_{y}'),
}
MONTHS = {m: i + 1 for i, m in enumerate(
    'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split())}
MONTHS['setiembre'] = 9
COUNTRY = {'argentina': 'ARG', 'bolivia': 'BOL', 'brasil': 'BRA', 'chile': 'CHI', 'colombia': 'COL',
           'ecuador': 'ECU', 'méxico': 'MEX', 'mexico': 'MEX', 'paraguay': 'PAR', 'perú': 'PER', 'peru': 'PER',
           'uruguay': 'URU', 'venezuela': 'VEN', 'estados unidos': 'USA', 'costa rica': 'CRC'}
# Resultados que no son los de la cancha (se anotan en source_ref; el marcador es el oficial de Wikipedia)
NOTES = {
    ('2015-05-14', 'boca-juniors'): 'suspendido en el entretiempo 0-0 por la agresión a los jugadores de River; Boca descalificado',
    ('2017-05-17', 'lanus'): 'resultado administrativo: en cancha ganó Chapecoense 2-1 (mala inclusión)',
    ('2018-08-21', 'independiente'): 'resultado administrativo: en cancha 0-0 (mala inclusión de Santos)',
    ('2018-08-28', 'santos'): 'suspendido al minuto 81; quedó el resultado',
    ('2018-07-26', 'san-lorenzo'): 'resultado administrativo: en cancha 0-0 (mala inclusión de Deportes Temuco)',
    ('2025-08-13', 'universidad-de-chile'): 'la vuelta (20-08-2025) se suspendió por incidentes con 1-1 y no se reanudó; Independiente descalificado',
}
# copas nacionales: todos los clubes son argentinos y la temporada es la de la liga que cierra
DOMESTIC = {'copa-de-la-liga': -1}
# un solo nombre por club extranjero en todos los CSV del país (los artículos enlazados varían)
CANON = {'Atlético Paranaense': 'Athletico Paranaense', 'Binacional': 'Deportivo Binacional',
         'Santa Fe': 'Independiente Santa Fe', 'LDU Quito': 'Liga de Quito'}
# penales que la página no trae en una plantilla legible: (fecha, local) → (local, visita)
PENS_FIX = {('1995-12-19', 'rosario-central'): (4, 3)}
# partidos que la página solo trae en formatos sueltos (verificados con RSSSF)
EXTRA = {
    'copa-mercosur': [
        ('2001-12-12', 2001, 'Final (ida)', 'Flamengo', 'BRA', 'San Lorenzo', 'ARG', (0, 0), None),
        ('2002-01-24', 2001, 'Final (vuelta)', 'San Lorenzo', 'ARG', 'Flamengo', 'BRA', (1, 1), (4, 3)),
    ],
}
# eliminatorias de ida y vuelta de las que solo se jugó un partido
LONE_LEG = {('2025-08-13', 'universidad-de-chile'): ' (ida)'}
EXTRA_COUNTRY = {'Clube de Regatas Vasco da Gama': 'BRA', 'Fútbol Club Motagua': 'HON', 'Talleres de Córdoba': 'ARG', 'Juan Aurich': 'PER', 'Club Deportivo Unión Española': 'CHI'}


def slug(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not ('̀' <= c <= 'ͯ'))
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def country_code(c):
    c = c.strip()
    if re.fullmatch(r'[A-Z]{3}', c):
        return c
    return COUNTRY.get(c.lower())


def strip_refs(s):
    s = re.sub(r'<ref[^>]*/>', '', s)
    s = re.sub(r'<ref[^>]*>.*?</ref>', '', s, flags=re.S)
    # {{refn|…}} / {{nota|…}} con llaves anidadas
    out, i = [], 0
    while i < len(s):
        m = re.match(r'\{\{\s*(refn|nota|efn|ref)\b', s[i:], re.I)
        if m:
            depth, j = 0, i
            while j < len(s):
                if s.startswith('{{', j):
                    depth += 1; j += 2; continue
                if s.startswith('}}', j):
                    depth -= 1; j += 2
                    if depth == 0:
                        break
                    continue
                j += 1
            i = j
            continue
        out.append(s[i]); i += 1
    return ''.join(out)


def link(s):
    """Primer enlace [[Destino|Texto]] → (destino, texto)."""
    m = re.search(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]', s)
    if not m:
        t = re.sub(r"'''?|\{\{[^}]*\}\}", '', s).strip()
        return t, t
    return m.group(1).strip(), (m.group(2) or m.group(1)).strip()


def plain(s):
    s = strip_refs(s)
    s = re.sub(r'\{\{\s*(?:nowrap|small|sin negrita|nobold)\s*\|([^{}]*)\}\}', r'\1', s, flags=re.I)
    s = re.sub(r'\[https?://\S+\s+([^\]]+)\]', r'\1', s)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    s = re.sub(r"'''?", '', s)
    s = s.replace('&nbsp;', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def score(s):
    m = re.search(r'(\d+)\s*[:\-–ː]\s*(\d+)', plain(s))
    return (int(m.group(1)), int(m.group(2))) if m else None


def templates(text, name):
    """Plantillas {{name …}} de primer nivel con sus campos."""
    for m in re.finditer(r'\{\{\s*' + name + r'\s*\n?\|', text):
        i, depth, j = m.start(), 0, m.start()
        while j < len(text):
            if text.startswith('{{', j):
                depth += 1; j += 2; continue
            if text.startswith('}}', j):
                depth -= 1; j += 2
                if depth == 0:
                    break
                continue
            j += 1
        body = text[i + 2:j - 2]
        parts, buf, dep, k = [], '', 0, 0
        while k < len(body):
            two = body[k:k + 2]
            if two in ('{{', '[['):
                dep += 1; buf += two; k += 2; continue
            if two in ('}}', ']]'):
                dep -= 1; buf += two; k += 2; continue
            if body[k] == '|' and dep == 0:
                parts.append(buf); buf = ''; k += 1; continue
            buf += body[k]; k += 1
        parts.append(buf)
        fields = {}
        for p in parts[1:]:
            if '=' in p:
                a, b = p.split('=', 1)
                fields[a.strip()] = b.strip()
        yield m.start(), fields


def sections(text):
    """[(posición, nivel, título de sección de nivel ≥2)]"""
    return [(m.start(), len(m.group(1)), m.group(2).strip())
            for m in re.finditer(r'^(={2,5})\s*(.*?)\s*\1\s*$', text, re.M)]


def section_at(secs, pos):
    """Ruta jerárquica de títulos (de mayor a menor nivel) en la posición dada."""
    cur = []
    for p, lvl, t in secs:
        if p > pos:
            break
        cur = [c for c in cur if c[0] < lvl] + [(lvl, t)]
    return [t for _, t in cur]


def parse_date(s, year, default_year=None):
    s = re.sub(r'\{\{\s*fecha\s*\|\s*(\d+)\s*\|\s*(\d+)\s*(?:\|\s*(\d*))?[^}]*\}\}',
               lambda m: f'{m.group(1)}/{m.group(2)}' + (f'/{m.group(3)}' if m.group(3) else ''), s, flags=re.I)
    s = plain(s)
    m = re.search(r'(\d{1,2})\s+de\s+(\w+)(?:\s+de\s+(\d{4}))?', s)
    if m and m.group(2).lower() in MONTHS:
        y = int(m.group(3)) if m.group(3) else (default_year or year)
        return f'{y:04d}-{MONTHS[m.group(2).lower()]:02d}-{int(m.group(1)):02d}'
    m = re.search(r'(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?', s)
    if m:
        y = int(m.group(3)) if m.group(3) else (default_year or year)
        if y < 100:
            y += 2000
        return f'{y:04d}-{int(m.group(2)):02d}-{int(m.group(1)):02d}'
    return None


STAGE_ES = [
    (r'^octavos de final', 'Octavos de final'), (r'^cuartos de final', 'Cuartos de final'),
    (r'^semifinal', 'Semifinales'), (r'^final$', 'Final'), (r'^fase 1$', 'Fase 1'), (r'^fase 2$', 'Fase 2'),
    (r'^fase 3$', 'Fase 3'), (r'^primera fase$', 'Primera fase'), (r'^fase preliminar$', 'Fase preliminar'),
    (r'^grupo (\w+)$', r'Grupo \1'), (r'^repechaje$', 'Repechaje'), (r'^ronda preliminar$', 'Ronda preliminar'),
    (r'^fase previa$', 'Fase previa'), (r'^dieciseisavos de final$', 'Dieciseisavos de final'),
    (r'^segunda fase$', 'Segunda fase'), (r'^(?:eliminatoria|playoffs?) de octavos', 'Playoffs de octavos de final'),
    (r'^primera ronda$', 'Primera fase'), (r'^fase de playoffs$', 'Playoffs'), (r'^play-?offs?$', 'Playoffs'),
]
KO_ORDER = ['Fase 1', 'Fase 2', 'Fase 3', 'Primera fase', 'Fase preliminar', 'Ronda preliminar', 'Fase previa',
            'Repechaje', 'Playoffs', 'Dieciseisavos de final', 'Playoffs de octavos de final', 'Octavos de final', 'Cuartos de final',
            'Semifinales', 'Final']


def stage_of(path):
    for t in reversed(path):
        tt = plain(t).lower()
        for pat, rep in STAGE_ES:
            if re.match(pat, tt):
                if r'\1' in rep:
                    g = re.match(pat, tt).group(1)
                    return rep.replace(r'\1', g.upper() if len(g) == 1 else g)
                return rep
    return None


class Arg:
    def __init__(self):
        teams = json.load(open(os.path.join(ROOT, 'data', 'ar', 'catalog', 'teams.json'), encoding='utf-8'))
        self.by_slug, self.name = {}, {}
        for t in teams:
            self.name[t['id']] = t['name']
            for n in [t['id'], t['name']] + t.get('aliases', []):
                self.by_slug[slug(n)] = t['id']

    def resolve(self, target, text):
        for cand in (text, target, re.sub(r'\s*\(.*\)$', '', target)):
            s = slug(cand)
            if s in self.by_slug:
                return self.name[self.by_slug[s]]
        raise SystemExit(f'club argentino sin resolver: {text!r} ({target!r})')


def main():
    comp, src, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    prefix = sys.argv[4] if len(sys.argv) > 4 else 'CL_'
    label, page = TITLES[comp]
    files = sorted(glob.glob(os.path.join(src, f'{prefix}*.wiki')))
    argr = Arg()

    # país de cada club (destino del enlace), de todas las páginas
    ctry = collections.defaultdict(collections.Counter)
    shown = collections.defaultdict(collections.Counter)
    pat = re.compile(r"\{\{\s*[Bb]andera\s*\|([^|}]+)(?:\|[^}]*)?\}\}\s*(?:'{2,3})?\s*\[\[([^|\]]+)(?:\|([^\]]+))?\]\]")
    pat_after = re.compile(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]\s*(?:'{2,3})?\s*\{\{\s*[Bb]andera\s*\|([^|}]+)(?:\|[^}]*)?\}\}")
    texts = {}
    for f in files:
        y = int(re.search(r'(\d{4})\.wiki$', f).group(1))
        t = open(f, encoding='utf-8').read()
        texts[y] = t
        for c, tgt, txt in pat.findall(t):
            code = country_code(c)
            if code:
                ctry[tgt.strip()][code] += 1
        for tgt, txt, c in pat_after.findall(t):
            code = country_code(c)
            if code:
                ctry[tgt.strip()][code] += 1

    missing = set()

    def club(cell):
        """El enlace de la celda que es un club (con país conocido); si no hay, el primero."""
        links = re.findall(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]', strip_refs(cell))
        for tgt, txt in links:
            if tgt.strip() in ctry or tgt.strip() in EXTRA_COUNTRY:
                return tgt.strip(), (txt or tgt).strip()
        return link(strip_refs(cell))

    def country_of(target, explicit=None):
        if explicit:
            c = country_code(plain(explicit))
            if c:
                return c
        if target in ctry:
            return ctry[target].most_common(1)[0][0]
        if target in EXTRA_COUNTRY:
            return EXTRA_COUNTRY[target]
        if comp in DOMESTIC:
            return 'ARG'
        missing.add(target)
        return '???'

    raw = []  # (y, fecha, etapa, (destino, texto, país) local, visita, gl, gv, pl, pv, nota, orden)
    for y, t in sorted(texts.items()):
        secs = sections(t)
        ref = f'https://es.wikipedia.org/wiki/{page.format(y=y)}'
        # 1) {{Partido}}
        for pos, f in templates(t, 'Partidos?'):
            st = stage_of(section_at(secs, pos))
            if not st or 'local' not in f:
                continue
            res = score(f.get('resultado', ''))
            if not res:
                continue
            h, a = club(f['local']), club(f['visita'])
            hc, ac = country_of(h[0], f.get('paíslocal')), country_of(a[0], f.get('paísvisita'))
            pen = score(f.get('resultado penalti', '') or f.get('penaltis', ''))
            d = parse_date(f.get('fecha', ''), y)
            if d and y == 2020 and d[5:7] == '01':
                d = '2021' + d[4:]  # semifinales y final de 2020 en enero de 2021
            raw.append([y, d, st, h, hc, a, ac, res, pen, ref, pos])
        # 2) tablas de partidos de grupos
        for m in re.finditer(r'\{\|\s*\{\{\s*tablapartidos[^\n]*\n(.*?)\n\|\}', t, re.S):
            st = stage_of(section_at(secs, m.start()))
            if not st:
                continue
            for row in re.split(r'\n\|-[^\n]*', '\n' + m.group(1)):
                cells = []
                for line in row.split('\n'):
                    line = line.lstrip()
                    if line.startswith('|') and not line.startswith('|}'):
                        for c in re.split(r'\|\|', line[1:]):
                            c = re.sub(r'^\s*(align|style|bgcolor)\s*=[^|\[]*\|(?!\|)', '', c.strip())
                            cells.append(c.strip())
                if len(cells) < 5:
                    continue
                date, _city, loc, res, vis = cells[:5]
                res = score(res)
                d = parse_date(date, y)
                if not res or not d:
                    continue
                h, a = club(loc), club(vis)
                raw.append([y, d, st, h, country_of(h[0]), a, country_of(a[0]), res, None, ref, m.start()])
        # 3) cuadros de llaves (Fechas | Local en la ida | Global | Local en la vuelta | Ida | Vuelta)
        for m in re.finditer(r'\{\|[^\n]*\n(?:(?!\n\|\}).)*?Local en la ida(.*?)\n\|\}', t, re.S):
            st = stage_of(section_at(secs, m.start()))
            if not st:
                continue
            for row in re.split(r'\n\|-[^\n]*', m.group(1))[1:]:
                lines = [l.lstrip() for l in row.split('\n')]
                cells = [l[1:].strip() for l in lines if l.startswith('|') and not l.startswith('|}')]
                cells = [re.sub(r'^\s*(align|style|bgcolor)\s*=\s*"?[^|\[]*"?\s*\|(?!\|)', '', c).strip() for c in cells]
                if len(cells) >= 7 and not re.match(r'\d', plain(cells[0])) and re.match(r'\d', plain(cells[1])):
                    cells = cells[1:]  # columna inicial con el nombre de la llave (p. ej. 'Bolivia 1')
                if len(cells) < 6:
                    continue
                fechas, loc, glob_, vis, ida, vta = cells[:6]
                h, a = club(loc), club(vis)
                hc = country_of(h[0]); ac = country_of(a[0])
                ds = plain(fechas)
                mm = re.match(r'(\d{1,2})(?:\s+(?:de\s+)?([a-z]+))?\s+y\s+(\d{1,2})\s+(?:de\s+)?([a-z]+)', ds.lower())
                if not mm:
                    raise SystemExit(f'fechas de llave sin leer ({y}): {ds!r}')
                m2 = MONTHS[mm.group(4).lower()]
                m1 = MONTHS[mm.group(2).lower()] if mm.group(2) else m2
                d1, d2 = f'{y:04d}-{m1:02d}-{int(mm.group(1)):02d}', f'{y:04d}-{m2:02d}-{int(mm.group(3)):02d}'
                r1, r2 = score(ida), score(vta)
                if not r1 or not r2:
                    continue
                pen = None
                pm = re.search(r'\((\d+)\s*[:\-–]\s*(\d+)\s*(?:p|pen|penales)?\.?\)', plain(glob_))
                if pm:
                    # penales desde el punto de vista del local de la ida → vuelta al revés
                    pen = (int(pm.group(2)), int(pm.group(1)))
                raw.append([y, d1, st + ' (ida)', h, hc, a, ac, r1, None, ref, m.start()])
                # los dos resultados de la fila van desde el punto de vista del local de la ida
                raw.append([y, d2, st + ' (vuelta)', a, ac, h, hc, (r2[1], r2[0]), pen, ref, m.start()])

    if missing:
        raise SystemExit('clubes sin país (agregar a EXTRA_COUNTRY): ' + '; '.join(sorted(missing)))
    # solo partidos con un club argentino; ida/vuelta de las eliminatorias por {{Partido}}
    rows = []
    ties = collections.defaultdict(list)
    for r in raw:
        y, d, st, h, hc, a, ac, res, pen, ref, pos = r
        if 'ARG' not in (hc, ac):
            continue
        if st.startswith('Grupo') or st.endswith(')'):
            rows.append(r)
        else:
            ties[(y, st, frozenset(((slug(h[1]), hc), (slug(a[1]), ac))))].append(r)
    for (y, st, _), legs in ties.items():
        legs.sort(key=lambda r: (r[1] or '', r[10]))
        if len(legs) == 1:
            r = list(legs[0])
            r[2] = st + LONE_LEG.get((r[1], slug(r[3][1])), '')
            rows.append(r)
        else:
            for i, r in enumerate(legs):
                r = list(r)
                r[2] = st + (' (ida)' if i == 0 else ' (vuelta)' if i == 1 else ' (desempate)')
                rows.append(r)

    # un único nombre visible por club extranjero: el más usado para el mismo artículo
    disp = collections.defaultdict(collections.Counter)
    for r in raw:
        disp[r[3][0]][r[3][1]] += 1
        disp[r[5][0]][r[5][1]] += 1

    def shown_name(club_):
        n = disp[club_[0]].most_common(1)[0][0] if club_[0] in disp else club_[1]
        return CANON.get(n, n)

    out = []
    for y, d, st, h, hc, a, ac, res, pen, ref, pos in rows:
        if not d:
            raise SystemExit(f'partido sin fecha ({y}): {h[1]} - {a[1]} {st}')
        hn = argr.resolve(*h) if hc == 'ARG' else shown_name(h)
        an = argr.resolve(*a) if ac == 'ARG' else shown_name(a)
        is_final = 1 if st.split(' (')[0] == 'Final' else 0
        pen = PENS_FIX.get((d, slug(hn)), pen)
        note = NOTES.get((d, slug(hn)))
        if note:
            ref = f'{ref} ({note})'
        out.append([d, y + DOMESTIC.get(comp, 0), comp, f'{label} {y}', st, hn, an, res[0], res[1],
                    pen[0] if pen else '', pen[1] if pen else '',
                    '' if hc == 'ARG' else hc, '' if ac == 'ARG' else ac, is_final, ref])
    for d, y, st, hn, hc, an, ac, res, pen in EXTRA.get(comp, []):
        out.append([d, y, comp, f'{label} {y}', st, hn, an, res[0], res[1],
                    pen[0] if pen else '', pen[1] if pen else '',
                    '' if hc == 'ARG' else hc, '' if ac == 'ARG' else ac,
                    1 if st.split(' (')[0] == 'Final' else 0,
                    'https://es.wikipedia.org/wiki/' + page.format(y=y)])
    # nombre visible único por club extranjero (el más frecuente)
    names = collections.defaultdict(collections.Counter)
    for r in out:
        for n, c in ((r[5], r[11]), (r[6], r[12])):
            if c:
                names[(slug(n), c)][n] += 1
    out.sort(key=lambda r: (r[0], r[5]))
    seen = set()
    final = []
    for r in out:
        k = (r[0], slug(r[5]), slug(r[6]))
        if k in seen:
            continue
        seen.add(k)
        final.append(r)
    with open(out_path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        w.writerows(final)
    c = collections.Counter(r[1] for r in final)
    print(f'{out_path}: {len(final)} partidos; por edición: {dict(sorted(c.items()))}')


if __name__ == '__main__':
    main()
