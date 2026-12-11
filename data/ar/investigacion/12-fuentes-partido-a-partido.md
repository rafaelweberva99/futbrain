Informe: fuentes de resultados partido por partido del fútbol argentino entre 1990 y 2026 (Primera, B Nacional / Primera Nacional y copas)

**Respuesta corta:** ninguna fuente sola cubre todo el período. La más completa es `rhinoah/futbol-argentino-data` (CSV, Wikipedia más RSSSF): Primera de 1985 a 2026, Primera Nacional desde 2007-08, Copa de la Liga y Copa Argentina. El hueco grande de todas las fuentes con licencia o formato cómodo es la **B Nacional de 1990 a 2002**. Ese tramo solo está en RSSSF, en texto plano y con formatos heterogéneos. `yorobot/cache.wfb.txt` sirve tal como está para Primera 1990-2024 y B Nacional 2002-2024, pero tiene huecos importantes: le faltan las Copas de la Liga y el 2025-2026.

No modifiqué `/home/user/futbrain`. Para leer `cache.wfb.txt` lo cloné en `/home/user/yorobot/cache.wfb.txt`, que es una carpeta nueva fuera del repo (el árbol por API de GitHub estaba bloqueado en esta sesión). Los demás repos están clonados en `/tmp/claude-0/s/477615853797/scratchpad/repos/`. Las muestras están en `/tmp/claude-0/s/477615853797/scratchpad/fuentes/`, en las subcarpetas `wfb/`, `openfootball_south-america_argentina/`, `rhinoah/`, `el-ega/`, `rsssf/` (páginas de temporada, B Nacional y sus `.txt`) y `espn/` (JSON de eventos y sondeos).

---

## 1. yorobot/cache.wfb.txt (espejo de worldfootball.net, Football.TXT)
https://github.com/yorobot/cache.wfb.txt (último commit: 2024-10-22)

**Códigos argentinos:**
- `ar.1`
- `ar.2.nacional`
- `ar.2.metro` (Primera B Metropolitana, desde 2018-19)
- `ar.cup` (Copa Argentina)

En los mismos directorios también hay `copa.l` (Libertadores).

**Ojo con la URL:** las temporadas anteriores a 2000 están en `archive/1980s/…` y `archive/1990s/{1990-91…1999-00}/ar.1.txt`. El `urlTemplate` actual de `data/sources.json` (`{season}/{code}.txt`) no las alcanza.

**Cobertura medida** (partidos jugados contra el encabezado `# Matches`):

| Archivo | Partidos | Comentario |
|---|---|---|
| ar.1 1990-91…1999-00 y 2000-01…2012-13 | 380 por temporada | Apertura + Clausura = 2×190; 1990-91 trae 382 con la final; algunas suman 381-383 con desempates. 2004-05 tiene 2 sin resultado y 2007-08 tiene 1. |
| ar.1 2013-14 | 381 | |
| ar.1 2014-15 | 190 | Es la Transición 2014. |
| ar.1 2014 | 1 | Solo el desempate. |
| ar.1 2015 | 468 | |
| ar.1 2016 / 2016-17 | 242 / 450 | |
| ar.1 2017-18 | 378 | |
| ar.1 2018-19 | 325 | |
| ar.1 2019-20 | 276 | |
| ar.1 2020 | 135 | Copa Diego Maradona. |
| ar.1 2021 / 2022 / 2023 | 325 / 378 / 378 | Solo la liga. |
| ar.1 2024 | 233 de 378 | Quedan 145 sin jugar: el repo se congeló en octubre de 2024. |
| ar.2.nacional | 2002 (190, solo el Apertura) a 2024 | |
| ar.cup | 2011-12 a 2024 | 63 por edición, desde 32avos (sin fases previas). 2012-13 trae 112 con la preclasificación. La de 2024 está incompleta (59+2, falta la final). |

**Huecos:**
- Faltan **todas las Copas de la Liga** (Copa de la Superliga 2019, Copa LPF 2021-2024).
- No hay nada de 2025 ni 2026.
- No hay B Nacional de 1990 a 2002, y falta el Clausura 2002.
- 2005-06 y 2006-07 de `ar.2.nacional` traen solo la promoción (10 y 8 partidos).
- 1988-89 no trae los penales por punto extra.

**Agrupación rara de la B Nacional 2003-2006:** los archivos `2003`…`2006/ar.2.nacional` agrupan por año calendario y no por temporada. Por ejemplo, `2003` = Apertura 2003 (ago-dic) seguido del Clausura (feb-jun 2003), en ese orden.

**Formato:**
- Fecha por bloque `[Fri Jan/27]` **sin año** y hora local, pero no siempre.
- Rondas `Matchday N`, `Final`, `Semifinals`. Se cuelan nombres en alemán: `Aufstieg`, `Endrunde`, `Entscheidung`, `Gruppe`, `N. Aufstieg Zone A`.
- Penales y alargue como `5-3 pen. 0-0 a.e.t. (0-0)`. Hay casos viejos como `1-3 pen.` sin el resultado del partido (final de 1990-91).
- Los postergados aparecen repitiendo `Matchday 13` fuera de orden.

**Problema de años:** el año hay que inferirlo, y hay partidos postergados fuera de orden. Por ejemplo, el Apertura 1993 tiene un partido del 26 de febrero de 1994, y la propia herramienta lo fechó en 1993. El parser tiene que ir incrementando el año cuando el mes retrocede; no sirve una regla fija de "julio a diciembre es el primer año".

**Licencia:** no declara ninguna; son datos derivados de worldfootball.

**Validación cruzada, LPF 2023:** 378 de 378 coinciden exactamente en fecha local y marcador con ESPN.

**Repos relacionados:**
- **openfootball/south-america** (CC0): https://github.com/openfootball/south-america/tree/master/argentina
  - Solo `ar1`, de 2018-19 a 2025.
  - Solo fase regular: 2025 trae únicamente el Apertura en zonas (240 partidos, sin playoffs ni Clausura). No tiene Copa de la Liga ni B Nacional.
  - Usa otro formato Football.TXT, con `v` y el marcador al final y fechas con año (`Thu Jan 23 2025`).
- **openfootball/football.json:** tiene `ar.1.json` solo para 2018-19, 2019-20 y 2025.
- **footballcsv/cache.wfb:** https://github.com/footballcsv/cache.wfb
  - En CSV: `ar.1` de 2018-19 a 2024, más `ar.2.nacional` y `ar.2.metro` 2024. Última actualización en septiembre de 2024.
- `footballcsv/argentina` no existe.

## 2. RSSSF (Osvaldo Gorgazzi y colaboradores)
- Índice: https://www.rsssf.org/tablesa/arghist.html
- Segunda división: https://www.rsssf.org/tablesa/arg2champ.html

**Primera, temporada por temporada, todas con resultados y fechas:**
- Patrón: `https://www.rsssf.org/tablesa/argYY.html`, de `arg90` (1989/90) a `arg09` (2008/09), y luego `arg2010` (2009/10).
- Conteo aproximado: unos 380-394 partidos por temporada, con fecha por bloque `[Aug 20]` o `[Aug 4, 1995]`. Algunas páginas tienen pocas fechas por ronda (arg90: 58 bloques para 38 rondas).
- Ojo: `arg10.html` corresponde a 1910.

**B Nacional:**
- Patrón: `https://www.rsssf.org/tablesa/arg2-YY.html`, de `arg2-90` a `arg2-09` y `arg2-2010`.
- 1989/90 a 1997/98: unos 480-700 partidos por temporada, con fechas.
- 1998/99 y 1999/00: **solo rango de fechas por ronda** (`Round 1 [Aug 15-16]`).
- 2000/01 en adelante: unos 390-485, con fecha.
- 2004/05 usa otro formato (`12/08/04: Team 0-0 Team`).

**Desde 2010/11:** páginas grandes de 0,2 a 0,9 MB (`arg2011`…`arg2026`).
- Traen todas las divisiones (Primera, Copa de la Liga, Copa Argentina con preliminares, Primera Nacional `#second`, B Metro, C, D, Federal) y amistosos.
- Incluyen fecha y día, estadio, y penales como `[2] 0- 0 [3] … aet, pso`.
- Los títulos `<title>` están corridos: `arg2023` dice "2022/23" pero contiene 2023. Hay además `arg2015a.html` (2015); `arg2015` es en realidad 2014.

**Problemas:**
- Formato heterogéneo entre páginas: tabuladores, espacios, `2 - 0`, `1- 0`, `(Aug 9)`, `dd/mm/yy:`.
- Codificación mezclada: algunas páginas en Latin-1 y otras en UTF-8 doble codificado, con entidades HTML.
- Nombres abreviados ("Racing", "Talleres" a secas): hace falta un mapeo manual por página.

**Licencia:** "© Gorgazzi and RSSSF", con autorización de copia citando al autor. No es una licencia abierta formal.

**Es la única fuente con la B Nacional de 1990 a 2002.**

## 3. API de ESPN (site.api.espn.com)
Slugs válidos:

| Slug | Competición |
|---|---|
| `arg.1` | Primera (id 745) |
| `arg.2` | Nacional B (3903) |
| `arg.3` | Primera B |
| `arg.4` | Primera C |
| `arg.5` | Primera D |
| `arg.copa` | Copa Argentina (8107) |
| `arg.copa_lpf` | Copa de la Liga (20243) |
| `arg.supercopa` | Supercopa |

`arg.copa_liga`, `arg.nacional_b` y `arg.primera_nacional` devuelven 400.

**Uso:**
- Los rangos `dates=A-B` devuelven 400: hay que pedir **un día a la vez**.
- `leagues[0].calendar` lista los días con partidos de la temporada de las ligas. En las copas no sirve (trae una sola entrada), así que hay que recorrer día por día.

**Cobertura `arg.1`:**
- Primeros años con huecos:
  - 2000/01: solo el Clausura 2001, con 88 de 190 partidos.
  - 2001/02: solo el Apertura 2001, con 185 partidos, 10 de ellos sin resultado.
  - 2002/03: solo el Clausura 2003, con 180 de 190.
- Completo desde 2003/04 (390, con 10 que se cuelan del Clausura anterior).
- Muestras:
  - 2005/06: 390.
  - 2008/09: 374 de 383 (faltan 9 del Clausura 2009).
  - 2012/13: 399, con la final y la promoción.
  - 2016 + 2016/17: 692.
  - 2023: 378 de 378.
  - 2025: 510 = 2×(240+15), con playoffs y penales (`STATUS_FINAL_PEN`, `shootoutScore`, notes "advance 4-2 on penalties").

**Cobertura `arg.2`:**
- El calendario arranca en 2007/08, pero esa temporada tiene **257 de 380 partidos sin marcador** (SCHEDULED).
- 2008/09: 383, prácticamente completo.
- 2010/11 a 2025: completo, con reducido y promociones. Por ejemplo, 2023: 670 y 2025: 634.

**Copas:**
- `arg.copa`: desde 2011/12, 63 partidos por edición desde 32avos, con penales.
- `arg.copa_lpf`: 2021 (176), 2023 (92, fecha 15/10-20/12) y 2024 (203).

**Fechas en UTC:** entre el 15 % y el 30 % de los partidos tienen fecha UTC distinta de la argentina.
- En la LPF 2023, truncar el UTC deja 98 de 378 partidos con la fecha equivocada.
- El día pedido en `dates=` coincidió siempre con el día local argentino.
- Regla: convertir `event.date` con `zoneinfo('America/Argentina/Buenos_Aires')`, que además contempla el horario de verano 2007-2009, o usar el día de la consulta. Nunca usar `date[:10]`.

**Otros datos:** ESPN aporta ids estables, estado del partido, estadio y nombres de ronda (`season.slug`, por ejemplo `apertura---round-of-16`).

**Licencia:** los términos de ESPN no permiten extraer datos para armar una base. El propio `rhinoah` retiró las filas que venían de ESPN por eso. Conviene usarlo solo como testigo o validación, no para redistribuir.

## 4. Otros datasets en GitHub y registros de paquetes

**rhinoah/futbol-argentino-data** — https://github.com/rhinoah/futbol-argentino-data
- Código MIT; datos **CC BY-SA 4.0** (`LICENSE-DATOS.md`).
- Se actualiza a diario (último commit: 2026-12-08). Es reciente y tiene 1 estrella, pero viene con una suite de tests y documentación detallada.
- CSV `data/partidos-AAAA.csv` con las columnas date, time, home/away, scores, pens, tournament, season, phase, group, matchday, venue, neutral, source (URL por fila) y status.
- 50 560 filas.
- Cobertura medida:
  - Primera 1985-2026 completa en el tramo 1990-2026 (190 por torneo corto; 2025 y 2026 con 255 por torneo, playoffs incluidos).
  - Copa de la Liga 2020-2024: 135 / 176 / 203 / 204 / 203.
  - Primera Nacional desde 2007-08 (380-745 por temporada).
  - Copa Argentina 2011-12 a 2026 (63 por edición).
  - También Primera B, C, Argentino A y Federal A.
- Problemas que encontré:
  - **Superliga 2019-20 sin la Fecha 4**: 264 de 276 (wfb y ESPN la tienen).
  - Apertura 1990: 189 de 190.
  - La Transición 2016 y la 2016-17 están fusionadas en `season=2016` con etiquetas `Fecha N` que se pisan (690 partidos; faltan las finales de 2016).
  - Las temporadas se etiquetan por año de inicio.
  - 19 duplicados documentados (promociones que aparecen en dos torneos).
  - River 1-0 Defensa (LPF 2023) figura el 03/06, el día en que se suspendió; ESPN y wfb lo dan el 17/06, cuando se completó.
  - Los penales de Primera solo aparecen en 1988-89 y desde 2025, y las horas faltan en Primera hasta 1997.
  - No tiene B Nacional antes de 2007-08.

**el-ega/data** — https://github.com/el-ega/data
- CC BY-SA 4.0, sin actividad desde 2018.
- CSV por torneo (date, round, home, away, goals, extra time, pk) de 1997-98 a 2016-17, con 190 por torneo más las promociones.
- **Falta 2011-12** completo. No trae penales.

**mivramos/data_liga_argentina:** el repo está vacío (solo README y LICENSE, aunque dice cubrir 1931-2023). Lo descarto.

**Paquetes:** no encontré datasets publicados en PyPI ni npm.
- `soccerdata` y `EasySoccerData` son scrapers (Sofascore, Promiedos, etc.) sin licencia de redistribución.
- Lo mismo vale para `iheredia/promiedos-scrapper` y `sebasur90/Scraper-python-Promiedos…`.

## Recomendación para combinar
1. **Base:** `rhinoah` (CSV, licencia abierta, URL de origen por fila) para Primera 1990-2026, Copa de la Liga 2020-24, Copa Argentina 2012-26 y Primera Nacional 2007-08 a 2026. Hay que mostrar la atribución CC BY-SA.
2. **Rellenar huecos** con `cache.wfb.txt`, que ya parsea `footballtxt.ts`: la Fecha 4 de 2019-20, las finales de la Transición 2016 y la B Nacional del Apertura 2002 al Clausura 2007.
3. **B Nacional 1990-2002:** parser específico de RSSSF `arg2-90` a `arg2-02`. 1998-99 y 1999-00 solo tienen rango de fechas por ronda, así que habría que marcarlas como fecha aproximada.
4. **Testigo de calidad** para 2003-2026 (`arg.1`) y 2008-2026 (`arg.2`): ESPN, sin redistribuir sus datos. La clave de cruce es la fecha local AR + marcador dentro de la jornada, porque los nombres no coinciden (por ejemplo, "Central Córdoba (Santiago del Estero)" contra "Central Córdoba SdE").
5. **Normalizar:**
   - Mapa de alias de clubes por fuente.
   - Temporada por torneo corto (Apertura/Clausura/Inicial/Final) y no por archivo.
   - Deduplicar por (fecha, local, visitante).
   - Inferir el año de las fechas wfb de forma monótona.
   - Convertir de UTC a America/Argentina/Buenos_Aires.

**Para memoria** (lo aprendí en esta sesión, no viene de la memoria del usuario): la app GaleríaStats/futbrain ya usa `data/sources.json` con plantilla `raw.githubusercontent.com/yorobot/cache.wfb.txt/master/{season}/{code}.txt` y el parser `src/lib/ingest/footballtxt.ts`.