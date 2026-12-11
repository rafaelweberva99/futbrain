"""Lector de las páginas de RSSSF de la segunda división argentina (arg2-YY.txt, texto plano).

Uso: python3 -I rsssf_b.py <archivo.txt> <año_inicio> [--dump]
Imprime (o devuelve vía parse()) una lista de partidos con fecha, contexto de sección y marcador.
"""
import re, sys

MONTHS = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
DATE_BR = re.compile(r'^\s*[\[(]\s*(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})(?:\s*[-/&]\s*(?:(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+)?\d{1,2})*(?:,?\s*(\d{4}))?(?:[,;]?\s*[A-Za-z][^\])]*)?\s*[\])]')
DATE_NUM = re.compile(r'^\s*(\d{1,2})/(\d{1,2})/(\d{2,4})\s*:?\s*(.*)$')
# marcador con penales opcionales: "[5]0-0[4]" o "2-1"
SCORE = re.compile(r'^(?P<home>.+?)\s+(?:\[(?P<hp>\d+)\]\s*)?(?P<hg>\d{1,2})\s*-\s*(?P<ag>\d{1,2})(?:\s*\[(?P<ap>\d+)\])?\s+(?P<rest>\S.*)$')
AWD = re.compile(r'^(?P<home>.+?)\s+awd\s+(?P<rest>\S.*)$')

def clean_team(s):
    s = re.sub(r'\s+', ' ', s).strip()
    return s.strip('*').strip()

def split_away(rest):
    rest = rest.rstrip()
    note = ''
    m = re.search(r'\s*\[.*$', rest)
    if m:
        note = rest[m.start():].strip(); rest = rest[:m.start()]
    parts = re.split(r'\s{2,}|\t', rest.strip())
    away = parts[0]
    extra = ' '.join(parts[1:]).strip()
    # "Team (aet) at X" / "Team at X"
    m = re.search(r'\s+\((aet|a\.e\.t\.)\)', away)
    if m:
        extra = ('aet ' + extra).strip(); away = away[:m.start()] + away[m.end():]
    m = re.search(r'\s+at\s+[A-Z].*$', away)
    if m:
        extra = (away[m.start():].strip() + ' ' + extra).strip(); away = away[:m.start()]
    return clean_team(away), (extra + ' ' + note).strip()

HEAD_OK = re.compile(r"^(round|roudn|torneo|interior|metropolitana|apertura|clausura|zona|zone|sub-zona|group|grupo|first|second|third|fourth|fifth|semi|quarter|final|play-?off|promotion|relegation|reducido|championship|reclasif|reclass|descenso|desempate|liguilla|octogonal|cuadrangular|triangular|tiebreak|tie-break|decider|qualif|preliminary|1st|2nd|3rd|4th|aggregate|general table|nacional b|primera b)", re.I)
def strip_gloss(s):
    return re.sub(r'\s*\[[A-Za-z][^\]]*\]\s*:?\s*$', '', s.strip()) if not DATE_BR.search(s[s.rfind('['):] if '[' in s else '') else s.strip()

DATE_TAIL = re.compile(r'\s*\[(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[^\]]*\]\s*:?\s*$')

def is_heading(l):
    s = DATE_TAIL.sub('', strip_gloss(l))
    if not s or len(s) > 80: return False
    if re.search(r'\bbye\b|\babd\b', s): return False
    if s.startswith('[') or s.endswith(']') and not DATE_BR.search(s[s.rfind('['):] if '[' in s else ''): return False
    if re.match(r'^\d+\.', s) or s.startswith('-'): return False
    if ',' in s or ';' in s: return False
    return bool(HEAD_OK.match(s)) or (s.isupper() and len(s) > 6)

def parse(path, y0):
    out = []
    month_day = None; cur_year = None; seen_next = False; approx = False
    major = ''; rnd = ''; leg = ''; top = ''
    in_table = False; in_note = False
    skipped = []; prev_h = ''; prev_was_head = False; pending_awd = None
    def infer(mo):
        # temporada ago→jul; julio/agosto tras haber pasado el año nuevo = final de temporada
        if mo <= 6: return y0 + 1
        if mo <= 8 and seen_next: return y0 + 1
        return y0
    for raw in open(path, encoding='utf-8', errors='replace'):
        l = raw.rstrip('\n').replace('\x96', '-').replace('\u2013', '-')
        s = l.strip()
        if not s:
            continue
        if re.match(r'^(Table|Relegation Table|Top scorer|Final Table|Aggregate Table|General Table|Promedio|Average|Relegation table)', s, re.I) and not re.match(r'^Table.{0,3}\d+-\d+', s):
            in_table = True; continue
        if in_table:
            if re.match(r'^(Round \d+|First leg|Second leg|Final|Semi|Quarter|Torneo|[A-Z][A-Z ]{6,})', s) or DATE_BR.match(s) or (is_heading(l) and not re.match(r'^(Final Table|Table|General)', s, re.I)):
                in_table = False
            else:
                continue
        if pending_awd is not None:
            # «X awd Y» con el resultado adjudicado en la línea de nota siguiente
            aw = re.search(r'awarded\s+(\d+)\s*-\s*(\d+)', s, re.I) if raw[:1].isspace() else None
            if aw:
                pending_awd.update(hg=int(aw.group(1)), ag=int(aw.group(2)))
                out.append(pending_awd)
                pending_awd = None
                in_note = ']' not in s and '[' in s
                continue
            if not raw[:1].isspace():
                skipped.append(('awd sin resultado', pending_awd['date'], pending_awd['home'], pending_awd['away']))
                pending_awd = None
        if in_note:
            if ']' in s: in_note = False
            if raw[:1].isspace() or not SCORE.match(s):
                continue
            s = re.sub(r'\s{3,}[a-z][^\[]*\]\s*$', '', s)
        if s.startswith('About this document') or s.startswith('list of champions'):
            break
        m = DATE_BR.match(s)
        rest_after = s[m.end():].strip() if m else ''
        inline_match = bool(m and rest_after and re.match(r'^[A-ZÁÉÍÓÚ]', rest_after) and SCORE.match(rest_after))
        if m and (inline_match or not SCORE.match(rest_after or 'x')):
            mo, d, yr = MONTHS[m.group(1)], int(m.group(2)), m.group(3)
            approx = bool(re.search(r'\d\s*[-/&]\s*\d', m.group(0)))
            if yr:
                cur_year = int(yr)
            else:
                cur_year = infer(mo)
                if cur_year == y0 + 1: seen_next = True
            month_day = (mo, d)
            if not inline_match:
                continue
            s = rest_after
        prev_was_head_now = prev_was_head; prev_was_head = False
        line = s
        m = DATE_NUM.match(s)
        if m and SCORE.match(m.group(4) or ''):
            d, mo, yr = int(m.group(1)), int(m.group(2)), int(m.group(3))
            yr = yr + 2000 if yr < 50 else (yr + 1900 if yr < 100 else yr)
            cur_year, month_day, approx = yr, (mo, d), False
            line = m.group(4)
        if re.search(r'\sabd\s', line) and month_day and not SCORE.match(line):
            skipped.append((cur_year, month_day, line))
            if '[' in line and ']' not in line: in_note = True
            continue
        if re.search(r'\sawd\s', line):
            sm = None; am = AWD.match(line)
        else:
            sm = SCORE.match(line); am = None
        if (sm or am) and '[' in line and ']' not in line[line.index('['):]:
            in_note = True
        if (sm or am) and month_day and not line.startswith('[') and not re.search(r'\]\s*$', sm.group('home') if sm else ''):
            if sm:
                home = clean_team(sm.group('home')); away, note = split_away(sm.group('rest'))
                hg, ag = int(sm.group('hg')), int(sm.group('ag'))
                hp = sm.group('hp'); ap = sm.group('ap')
            else:
                home = clean_team(am.group('home')); away, note = split_away(am.group('rest'))
                hg = ag = None; hp = ap = None
            pm = re.search(r'(\d+)\s*-\s*(\d+)\s*pen', note)
            if pm and hp is None: hp, ap = pm.group(1), pm.group(2)
            aw = re.search(r'awarded\s+(\d+)\s*-\s*(\d+)', note)
            if aw: hg, ag = int(aw.group(1)), int(aw.group(2))
            if hg is None:
                if month_day and re.match(r'^[A-ZÁÉÍÓÚÑ]', home):
                    pending_awd = dict(date=f'{cur_year:04d}-{month_day[0]:02d}-{month_day[1]:02d}', approx=approx,
                                       major=major, rnd=rnd, leg=leg, top=top, home=home, away=away, hg=None, ag=None,
                                       hp=None, ap=None, note=(note + ' awd').strip())
                    in_note = False
                continue
            if re.search(r'suspended[^\]]*;\s*continued', note, re.I):
                continue  # parcial: el partido completo figura después
            if not re.match(r'^[A-ZÁÉÍÓÚÑ]', home) or re.search(r'[\[\];]', home):
                continue
            if re.match(r'^(Goals?|Referee|Attendance|Coach)', home) or re.search(r'\d\s*$', home) or re.match(r'^\d+$', away): continue
            out.append(dict(date=f'{cur_year:04d}-{month_day[0]:02d}-{month_day[1]:02d}', approx=approx, major=major,
                            rnd=rnd, leg=leg, top=top, home=home, away=away, hg=hg, ag=ag,
                            hp=int(hp) if hp else None, ap=int(ap) if ap else None, note=note))
            continue
        if is_heading(l):
            h = strip_gloss(s).rstrip(':').strip()
            _ph, _pw = prev_h, prev_was_head_now
            prev_h, prev_was_head = h, True
            dm = re.search(r'[\[(](Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d.*$', h)
            if dm:
                inner = DATE_BR.match(h[dm.start():])
                h = h[:dm.start()].strip()
                if inner:
                    mo, d, yr = MONTHS[inner.group(1)], int(inner.group(2)), inner.group(3)
                    approx = bool(re.search(r'\d\s*[-/&]\s*\d', inner.group(0)))
                    if yr: cur_year = int(yr)
                    else:
                        cur_year = infer(mo)
                        if cur_year == y0 + 1: seen_next = True
                    month_day = (mo, d)
            h = re.sub(r'^roudn', 'Round', h, flags=re.I)
            low = h.lower()
            if low in ('playoff', 'play-off', 'playoffs'):
                major = (_ph + ' Playoff') if _pw and _ph.lower() in ('championship', 'relegation') else 'Playoff'; rnd = ''; leg = ''
            elif re.match(r'^round \d+', low): rnd = re.match(r'^round \d+', h, re.I).group(0).title(); leg = ''
            elif re.match(r'^(first|second|third|1st|2nd) (leg|match)s?$', low) or low == 'replay': leg = h
            elif re.match(r'^(first|second|third|fourth|fifth)\s+(round|stage|phase)|^(semi|quarter|final|play-?off|1st|2nd|3rd|4th)', low) and not h.isupper() and not re.search(r'promotion|relegation|place|championship', low):
                rnd = h; leg = ''
            elif len(h) > 3 and not re.match(r'^(source|prepared|author|last updated|\(c\))', low):
                major = h; rnd = ''; leg = ''
                if re.match(r'^(zona|zone|sub-zona|torneo apertura|apertura|nacional b|primera b)', low): seen_next = False
                if re.match(r'^(torneo )?(apertura|clausura)\b', low): top = 'Apertura' if 'apertura' in low else 'Clausura'
                elif re.search(r'playoff|promotion|relegation|reducido|final|championship|permanencia|descenso', low): top = ''
    global LAST_SKIPPED; LAST_SKIPPED = skipped
    return out

if __name__ == '__main__':
    ms = parse(sys.argv[1], int(sys.argv[2]))
    if '--dump' in sys.argv:
        for x in ms: print(x['date'], '~' if x['approx'] else ' ', f"{x['major'][:30]:30s}|{x['rnd'][:14]:14s}|{x['leg'][:10]:10s}", x['home'], x['hg'], '-', x['ag'], x['away'], x['hp'] or '', x['ap'] or '', x['note'][:40])
    else:
        import collections
        c = collections.Counter((x['major'], x['rnd'] if not x['rnd'].startswith('Round') else 'Round', x['leg']) for x in ms)
        print(sys.argv[1], len(ms))
        for k, v in c.items(): print('  ', v, k)
