#!/usr/bin/env python3
"""Arma data/ar/verified.csv: los partidos de la base argentina confirmados por una segunda fuente independiente.

Uso:
  python3 -I scripts/ar/build_verified.py <base.db> <salida.csv> TIPO:ARCHIVO[:AÑO] ...

Tipos de testigo (los archivos no se versionan; ESPN no permite redistribuir sus datos, por eso aquí solo
se guarda el id del partido y el nombre del testigo):
  espn-csv       CSV con edicion,fase,fecha_utc,local,visita,resultado,estado (Libertadores 2008-2026)
  espn-txt       líneas «AAAA-MM-DD | fase | Local 1-0 Visita [pen x-y] | estadio | FT | …» (Sudamericana)
  rsssf-groups   líneas «===== 90» y «[Group …]  Mar 25: Local - Visita  0-0» (Libertadores 1990-2007)
  rsssf-dated    páginas de RSSSF con líneas «27 Jul: Local-Visita  3-3»; AÑO obligatorio
  canonical      CSV canónico (date,home,away,home_goals,away_goals) con nombres o ids del catálogo (Promiedos)

Un partido queda verificado si el testigo trae el mismo marcador con la misma localía, a ±1 día
(±2 en RSSSF) y con al menos uno de los dos clubes reconocible por nombre.
"""
import collections
import csv
import datetime as dt
import re
import sqlite3
import sys
import unicodedata

MON = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}


def key(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not ('̀' <= c <= 'ͯ'))
    return re.sub(r'[^a-z0-9]', '', s.lower())


def same(witness, names):
    w = key(re.sub(r'\(.*?\)', '', witness))
    if len(w) < 3:
        return False
    for n in names:
        n = key(re.sub(r'\(.*?\)', '', n))
        if n and (w[:5] in n or n[:5] in w):
            return True
    return False


def read_espn_csv(path):
    for r in csv.DictReader(open(path, encoding='utf-8')):
        if r['estado'] in ('STATUS_SCHEDULED', 'STATUS_POSTPONED', 'STATUS_CANCELED'):
            continue
        utc = dt.datetime.fromisoformat(r['fecha_utc'].replace('Z', '+00:00'))
        nums = re.findall(r'\d+', r['resultado'])
        if len(nums) < 2:
            continue
        yield (utc - dt.timedelta(hours=3)).date(), r['local'], r['visita'], int(nums[0]), int(nums[1]), 1


def read_espn_txt(path):
    for line in open(path, encoding='utf-8'):
        p = [x.strip() for x in line.split('|')]
        if len(p) < 5 or p[4] not in ('FT', 'FT-Pens', 'SO', 'AET'):
            continue
        m = re.match(r'(.+?) (\d+)-(\d+) (.+?)(?: pen \d+-\d+)?$', p[2])
        if m:
            yield dt.date.fromisoformat(p[0]), m.group(1), m.group(4), int(m.group(2)), int(m.group(3)), 1


def read_rsssf_groups(path):
    year = None
    for line in open(path, encoding='utf-8'):
        m = re.match(r'=+ (\d{2})', line)
        if m:
            y = int(m.group(1))
            year = 1900 + y if y >= 50 else 2000 + y
            continue
        m = re.search(r'\]\s+([A-Z][a-z]{2})\s+(\d{1,2}): (.+?) - (.+?)\s{2,}(\d+)-(\d+)', line)
        if m and year and m.group(1).lower() in MON:
            d = dt.date(year, MON[m.group(1).lower()], int(m.group(2)))
            yield d, m.group(3), m.group(4), int(m.group(5)), int(m.group(6)), 2


def read_rsssf_dated(path, year):
    cur = None
    for line in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'\s*(\d{1,2}) ([A-Z][a-z]{2}):?\s', line)
        if m and m.group(2).lower() in MON:
            cur = (MON[m.group(2).lower()], int(m.group(1)))
            line = line[m.end():]
        elif not re.match(r'\s{6,}\S', line):
            if line.strip() and not line[0].isspace():
                cur = None
            continue
        g = re.match(r'\s*(.+?)\s{2,}(\d+)-(\d+)\b', line)
        if not g or cur is None or '[' in g.group(1):
            continue
        teams = g.group(1)
        # «Vélez Sarsfield-Grêmio», «San Lorenzo - Cruzeiro»: se parte por el guion que deja dos nombres reconocibles
        parts = [(teams[:i].strip(), teams[i + 1:].strip()) for i, ch in enumerate(teams) if ch == '-']
        yr = year + 1 if cur[0] <= 2 and year else year
        for h, a in parts or [(teams, '')]:
            yield dt.date(yr, cur[0], cur[1]), h, a, int(g.group(2)), int(g.group(3)), 2


def read_canonical(path):
    for r in csv.DictReader(open(path, encoding='utf-8')):
        if r.get('home_goals', '') == '':
            continue
        yield (dt.date.fromisoformat(r['date']), r['home'].replace('-', ' '), r['away'].replace('-', ' '),
               int(r['home_goals']), int(r['away_goals']), 1)


READERS = {'espn-csv': read_espn_csv, 'espn-txt': read_espn_txt, 'rsssf-groups': read_rsssf_groups,
           'canonical': read_canonical}
WITNESS = {'espn-csv': 'ESPN', 'espn-txt': 'ESPN', 'rsssf-groups': 'RSSSF', 'rsssf-dated': 'RSSSF',
           'canonical': 'Promiedos'}


def main():
    db_path, out_path, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
    db = sqlite3.connect(db_path)
    names = {}
    for tid, name, short in db.execute('SELECT id, name, short_name FROM teams'):
        names[tid] = [tid.replace('-', ' '), name] + ([short] if short else [])
    by_date = collections.defaultdict(list)
    for mid, d, h, a, hg, ag in db.execute(
            'SELECT id, date, home_team_id, away_team_id, home_goals, away_goals FROM matches WHERE home_goals IS NOT NULL'):
        by_date[d].append((mid, h, a, hg, ag))
    verified = {}
    for spec in specs:
        kind, path, *rest = spec.split(':')
        rows = read_rsssf_dated(path, int(rest[0])) if kind == 'rsssf-dated' else READERS[kind](path)
        n = ok = 0
        for d, h, a, hg, ag, tol in rows:
            n += 1
            for k in range(-tol, tol + 1):
                hit = [m for m in by_date.get((d + dt.timedelta(days=k)).isoformat(), [])
                       if (m[3], m[4]) == (hg, ag) and (same(h, names[m[1]]) and (not a or same(a, names[m[2]])))]
                if len(hit) == 1:
                    verified.setdefault(hit[0][0], WITNESS[kind])
                    ok += 1
                    break
        print(f'{spec}: {ok} de {n} filas del testigo coinciden con la base', file=sys.stderr)
    with open(out_path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['id', 'witness'])
        for mid in sorted(verified):
            w.writerow([mid, verified[mid]])
    print(f'{out_path}: {len(verified)} partidos verificados ({dict(collections.Counter(verified.values()))})',
          file=sys.stderr)


if __name__ == '__main__':
    main()
