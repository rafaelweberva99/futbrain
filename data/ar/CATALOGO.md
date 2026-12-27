# Catálogo del fútbol argentino 1990–2026 (versión AR de GaleríaStats)

Síntesis de la investigación guardada en [`investigacion/`](investigacion/) (un informe por tema, con
fuentes y discrepancias). Este documento fija **cómo se modela** cada competición en el CSV canónico
(`matches/*.csv`, ver [README](README.md)) y **de dónde se carga** cada tramo.

Fecha de corte: 23-12-2026. Cargadas la final del Clausura 2026 (12-12, Rosario Central–River) y las dos
finales del Reducido de la Primera Nacional 2026 (13-12 y 19-12, Colón–Deportivo Madryn; ascendió Madryn, 4-3 global).

## 1. Competiciones (`catalog/competitions.json`)

| id | Período con clubes ARG | Qué entra |
|---|---|---|
| `primera-division` | 1990-91 → | Torneos cortos, ligas largas, finales/desempates por el título, liguillas pre-Libertadores/pre-Sudamericana, desempates por descenso y **promociones Primera–B Nacional (1999-00 a 2011-12)** |
| `primera-nacional` | 1990-91 → | Nacional B (1986-96), Primera B Nacional (1996-2019), Primera Nacional (2019 →). Incluye Reducidos, finales por ascenso, desempates y promociones/reclasificatorios con la 3.ª categoría |
| `copa-de-la-liga` | 2019–2024 | Copa de la Superliga 2019 y 2020 (cancelada), Copa Diego Maradona 2020, Copa de la Liga 2021–2024 |
| `copa-argentina` | 2011-12 → | No se jugó entre 1971 y 2010. Ediciones 2011-12 a 2019-20 con nombre de temporada; desde 2022 por año (no hubo 2021) |
| `copa-centenario-afa` | 1993-94 | Única copa nacional de los 90 (doble eliminación) |
| `copa-campeonato` | 2014 | San Lorenzo 0-1 River (24-05-2014) |
| `copa-bicentenario` | 2016 | Racing 0-1 Lanús (14-08-2016) |
| `trofeo-de-campeones` | 2019 → | |
| `supercopa-argentina` | 2012 → | Edición ≠ año de juego (usar `tournament` = edición) |
| `supercopa-internacional` | 2022 → | Edición ≠ año de juego |
| `copa-libertadores` | todos | |
| `copa-sudamericana` | 2002 → | |
| `recopa-sudamericana` | 1990 → | |
| `copa-conmebol` | 1992–1999 | Finales definidas por puntos |
| `supercopa-libertadores` | 1988–1997 | |
| `copa-mercosur` | 1998–2001 | Finales por puntos con 3.er partido (1998, 2000) |
| `copa-master-supercopa` | 1992 | (la de 1994/95 no tuvo argentinos) |
| `copa-master-conmebol` | 1996 | Rosario Central semifinalista |
| `copa-de-oro` | 1993, 1996 | |
| `copa-intercontinental` | 1994–2003 | La Copa Intercontinental FIFA (2024 →) no tuvo argentinos |
| `mundial-de-clubes` | 2007 → | Incluye el formato de 32 equipos de 2025 |
| `copa-interamericana` | 1994 (jugada en 1996) | Vélez |
| `suruga-bank` | 2008–2018 | |

**Copa Merconorte (1998-2001): sin clubes argentinos, no se modela.**

## 2. Reglas del CSV canónico para casos especiales

- **`tournament` se asigna explícitamente**, nunca se deriva de la fecha: hay muchos partidos postergados
  jugados fuera de la ventana del torneo (p. ej. fecha 19 del Apertura 2001 jugada en febrero de 2002;
  Racing–San Lorenzo Ap06 jugado 21-02-2007; el Inicial 2012 terminó el 13-02-2013, ya empezado el Final).
- **`season`**: año de inicio para temporadas europeas (`1990-91` → `1990`), año calendario desde 2014.
  Las fuentes discrepan (ver §5): normalizar al cargar.
- **`is_final = 1`** solo en partidos que deciden un título: finales, superfinal 2013, desempates por el
  título (Ap06, triangular Ap08), finales de copas y supercopas, finales por el 1.er ascenso/título de la
  Primera Nacional. **No** en: promociones, desempates por descenso o por cupos internacionales,
  liguillas, finales del Reducido (sí van con `stage` = `Reducido – Final`).
- **`stage`**: `Fecha N` en fase regular; `Final`, `Semifinales`, `Cuartos de final`, `Octavos de final`,
  `Promoción`, `Desempate`, `Reducido – <ronda>`, `Liguilla Pre-Libertadores – <ronda>`, `Grupo X`,
  `Fase 1/2/3`, `Primera fase`… Ida y vuelta: sufijo ` (ida)` / ` (vuelta)`.
- **Goles**: el marcador final incluyendo alargue. Penales en `home_pens`/`away_pens`; en una serie de
  ida y vuelta van en la vuelta (`stage` con `(vuelta)`), aunque ese partido no haya terminado empatado.
  Alargue sin penales (p. ej. River 3-1 Boca, Madrid 2018): queda en el marcador; anotar `aet` en `source_ref` hasta que el esquema tenga columna propia.
- **Resultados de tribunal**: se carga el marcador **oficial** y se documenta el de cancha en
  `corrections.csv` / `source_ref`. Casos con resultado distinto por equipo (Colón–Unión Cl99,
  Almagro–Boca Cl05) no caben en el esquema actual → **pendiente de decisión** (ver §6).
  Partidos anulados (Boca–River Libertadores 2015, vuelta) se cargan sin resultado.
- **Sede neutral**: no hay columna. Se mantiene la localía oficial de la fuente; ESPN invierte a veces la
  localía en partidos neutrales (no usarla como referencia para eso).
- **Puntos**: 2 por victoria en Primera hasta 1994-95 y en la B hasta su cambio equivalente; 3 después.
  Es lógica de tabla, no del CSV.
- **"Campeón de Liga" (2025 →)**: título por tabla anual, no es un partido; se registra aparte.
- **Reducidos de la B 1990-96 con invitados** de la B Metro/zonales: los partidos van en
  `primera-nacional`; los equipos invitados se crean igual (pueden ser clubes de 3.ª categoría).

## 3. Primera División: torneos por temporada

| Temporada | `tournament` (canónico) | Nombre oficial / patrocinio | Formato y partidos especiales | Campeón |
|---|---|---|---|---|
| 1990-91 | Apertura 1990 / Clausura 1991 | — | Final Ap–Cl 6 y 9-07-1991; Liguilla Pre-Libertadores 1991 | Newell's (Ap y final), Boca (Cl) |
| 1991-92 | Apertura 1991 / Clausura 1992 | — | Serie Newell's–River por cupo, Octogonal 1992 | River / Newell's |
| 1992-93 | Apertura 1992 / Clausura 1993 | — | | Boca / Vélez |
| 1993-94 | Apertura 1993 / Clausura 1994 | — | | River / Independiente |
| 1994-95 | Apertura 1994 / Clausura 1995 | — | Último con 2 puntos por victoria | River / San Lorenzo |
| 1995-96 | Apertura 1995 / Clausura 1996 | — | Desempate subcampeones 22-08-1996 | Vélez / Vélez |
| 1996-97 | Apertura 1996 / Clausura 1997 | — | Desempate subcampeones 03-12-1997 | River / River |
| 1997-98 | Apertura 1997 / Clausura 1998 | — | | River / Vélez |
| 1998-99 | Apertura 1998 / Clausura 1999 | — | Clasificatorio Libertadores 24-06-1999 | Boca / Boca |
| 1999-00 | Apertura 1999 / Clausura 2000 | — | Desde aquí: promoción 17.º/18.º vs B Nacional | River / River |
| 2000-01 | Apertura 2000 / Clausura 2001 | — | | Boca / San Lorenzo |
| 2001-02 | Apertura 2001 / Clausura 2002 | — | Fecha 19 Ap01 jugada en feb-2002 | Racing / River |
| 2002-03 | Apertura 2002 / Clausura 2003 | — | | Independiente / River |
| 2003-04 | Apertura 2003 / Clausura 2004 | — | 4 descensos | Boca / River |
| 2004-05 | Apertura 2004 / Clausura 2005 | — | | Newell's / Vélez |
| 2005-06 | Apertura 2005 / Clausura 2006 | «Gillette Prestobarba Excel» | | Boca / Boca |
| 2006-07 | Apertura 2006 / Clausura 2007 | «Gillette Prestobarba Excel» | Desempate Ap06 13-12-2006 (final) | Estudiantes / San Lorenzo |
| 2007-08 | Apertura 2007 / Clausura 2008 | «Cablevisión» | | Lanús / River |
| 2008-09 | Apertura 2008 / Clausura 2009 | «Cablevisión» | Triangular Ap08 (final) | Boca / Vélez |
| 2009-10 | Apertura 2009 / Clausura 2010 | Ap09 ¿Cablevisión? (conflicto) / «Iveco del Bicentenario» | | Banfield / Argentinos |
| 2010-11 | Apertura 2010 / Clausura 2011 | «Iveco del Bicentenario» / «Néstor Kirchner» – Copa Malvinas Argentinas | Desempate descenso 22-06-2011 | Estudiantes / Vélez |
| 2011-12 | Apertura 2011 / Clausura 2012 | «Néstor Kirchner» – Copa René Favaloro / «Crucero General Belgrano» – Copa Gaucho Rivero | Última temporada con promoción | Boca / Arsenal |
| 2012-13 | Inicial 2012 / Final 2013 | «Eva Perón» – Copa Evita Capitana / Copa Juana Azurduy | Superfinal 29-06-2013 (final, cuenta como liga) | Vélez / Newell's; Superfinal Vélez |
| 2013-14 | Inicial 2013 / Final 2014 | «Nietos Recuperados» – Copa Miguel B. Sánchez / Copa Dr. Raúl R. Alfonsín | Desempate descenso 24-05-2014; Copa Campeonato aparte | San Lorenzo / River |
| 2014 | Transición 2014 | «Dr. Ramón Carrillo» | Sin descensos | Racing |
| 2015 | Primera División 2015 | «Julio H. Grondona» | 30 eq.; liguillas Pre-Libertadores y Pre-Sudamericana | Boca |
| 2016 | Transición 2016 | Copa AXION Energy | 2 zonas; final 29-05-2016 | Lanús |
| 2016-17 | Primera División 2016-17 | «Torneo de la Independencia», Copa AXION Energy | | Boca |
| 2017-18 | Superliga 2017-18 | «Superliga Quilmes Clásica» | | Boca |
| 2018-19 | Superliga 2018-19 | «Superliga Quilmes Clásica» | | Racing |
| 2019-20 | Superliga 2019-20 | «Superliga Quilmes Clásica» | Descensos anulados | Boca |
| 2021 | Liga Profesional 2021 | «Torneo Socios.com» | | River |
| 2022 | Liga Profesional 2022 | «Torneo Binance» | | Boca |
| 2023 | Liga Profesional 2023 | «Torneo Binance» | Desempate descenso 01-12-2023 | River |
| 2024 | Liga Profesional 2024 | «Torneo Betano» | Descensos anulados | Vélez |
| 2025 | Apertura 2025 / Clausura 2025 | «Betano» | 2 zonas + playoffs; Campeón de Liga: Rosario Central | Platense / Estudiantes |
| 2026 | Apertura 2026 / Clausura 2026 | «Mercado Libre» | Campeón de Liga: Boca | Belgrano / (12-12) |

Promociones Primera–B Nacional (en `primera-division`, `stage` = `Promoción (ida|vuelta)`): 2000–2012, detalle en
`investigacion/06-primera-1990-2005.md` y `01-2005-2012.md`. Las de 2008-2012 están en ESPN `arg.1`, no en `arg.2`.

## 4. Primera Nacional / B Nacional

Detalle por temporada (formato, Reducido, finales, promociones, ascensos y descensos) en
`investigacion/07-bnacional-1990-2005.md` y `investigacion/09-bnacional-2005-2026.md`.

- `tournament`: `Nacional B 1990-91` … `Primera B Nacional 1996-97` … `Primera Nacional 2019-20`,
  `Transición Primera Nacional 2020`, `Primera Nacional 2021` …. Las temporadas con Apertura y Clausura
  (1995-96 y 2001-02 a 2006-07) separan la fase regular en torneos propios (`Nacional B Apertura 1995`,
  `Primera B Nacional Clausura 2003`…); los partidos posteriores (finales, Reducido, promociones) van al
  torneo de la temporada. En las temporadas con zonas (1996-97 a 2000-01, Clausura 2002) la zona va en
  `stage`: `Zona Interior – Fecha 5`, `Grupo A – Fecha 3`, `Zona Permanencia Metropolitana – Fecha 2`.
- Nombres homenaje: «Osvaldo Guerra» 2014, «Malvinas Argentinas» 2022, «Campeones del Mundo» 2023,
  «Carlos Timoteo Griguol» 2024. Patrocinio «La Nueva Seguros» (2005-07) y «Efectivo Sí» (2007-11).
- 2019-20: cancelada en la fecha 21 (334 de 480 partidos), sin ascensos ni descensos.

Grandes en la segunda (1990-2026): River 2011-12; Independiente 2013-14; Rosario Central 2010-13;
Gimnasia LP 2011-13; Estudiantes LP 1994-95; Huracán; Talleres (también en el Argentino A/Federal A
2009-2015, fuera del alcance); Belgrano; Instituto; Colón; Unión; Banfield; Lanús 1991-92; Argentinos;
Platense; Ferro; Chacarita; Quilmes; Atlético Tucumán; San Martín (T); Godoy Cruz; Olimpo; Aldosivi.
Grilla completa club × temporada en `investigacion/11-clubes-categorias.md`.

## 4 bis. Ingesta y verificación

- `npm run data:ingest:ar` carga todos los CSV de `matches/` y borra de la base los partidos de esta fuente
  que ya no están en ningún CSV (club renombrado, fecha corregida, fila quitada). Los que tengan asistencias
  registradas no se borran: se listan como aviso para revisarlos a mano.
- `verified.csv` (columnas `id`, `witness`) lista los partidos confirmados por una segunda fuente
  independiente; la ingesta les pone `verified = 1` y es lo que muestra /datos. Lo genera
  `scripts/ar/build_verified.py` comparando la base con los testigos (mismo marcador y localía, ±1 día,
  ±2 en RSSSF): ESPN (Libertadores 2008-2026 y Sudamericana), RSSSF (Libertadores 1990-2007, Mercosur
  1998-2001) y Promiedos (Primera 2026, cargada desde rhinoah). Al 11-12-2026: 2 531 de 36 078 partidos
  (7,0 %): ESPN 1 616, RSSSF 407, Promiedos 508. Los datos de los testigos no se guardan en el repo (ESPN no
  permite redistribuirlos); solo el id del partido y el nombre del testigo.

## 4 ter. Goleadores

- `goals/*.csv` (columnas `match_id`, `team_id`, `player`, `minute`, `kind` = `gol` / `penal` / `en contra`,
  `source_ref`): la ingesta borra los goles de esta fuente y los vuelve a cargar. Los goles de cada equipo en un
  partido salen de un solo archivo, el primero por orden alfabético que los tenga: por eso `1-wikipedia.csv`
  (nombre completo y minuto) va antes que `2-rsssf.csv`. Un archivo trae los goles de un equipo solo si están
  todos (tantos como su marcador); se ignoran los de partidos que no están en la base. En un gol en contra,
  `team_id` es el equipo que se benefició del gol.
- `goals/1-wikipedia.csv` lo genera `scripts/ar/wiki_goals.py`
  (`python3 -I scripts/ar/wiki_goals.py data/ar/galeriastats-ar.db data/ar/goals/1-wikipedia.csv <dir>...`): lee los
  recuadros `football box` / `Partido` / `Partidos` de wikitextos guardados (`.wiki`, con la URL del artículo en un
  `.url` al lado) y acepta un partido si cuadra con la base (±1 día con un club reconocible, ±3 días con los dos, mismo
  marcador). Fuentes, al 12-12-2026 (unos 2 600 artículos):
  - es.wiki: cada edición de Libertadores, Sudamericana, Conmebol y Mercosur con sus anexos por fase y grupo
    (`Anexo:Grupo 3 de la Copa Libertadores 2011`…); los anexos de resultados de Primera
    (`Anexo:Torneo Clausura 2012 (Argentina) - Resultados`, `Anexo:Campeonato de Primera División 2016-17 (Argentina) -
    Resultados`…, de 2010 a 2019) y de Copa Argentina; los anexos de temporada de clubes (`Anexo:Temporada AAAA del
    <club>`, categoría «Temporadas de los equipos de fútbol de Argentina» y listado por prefijo).
  - en.wiki: artículos de temporada de clubes (`AAAA–AA <club> season`, categoría «Argentine football club seasons»),
    fases de Libertadores y Sudamericana (`group stage`, `Second Stage`, `final stages`…), Copa Argentina, Copa de la
    Liga, Supercopas y Recopa.
  Wikipedia no tiene goleadores partido a partido de Primera 1991-1995 y 2009, de la Liga Profesional 2019-2024 (salvo
  en los artículos de algunos clubes) ni de la Primera Nacional (solo liguillas y finales).
  Los anexos de resultados de es.wiki (`Anexo:Torneo Clausura 2011 (Argentina) - Resultados`…) usan `{{Partidos}}`
  con la fecha sin año: el año sale del título (en una temporada 2012-13, julio-diciembre es 2012 y enero-junio
  2013). «a.g.» es gol en contra y el gol figura en la columna del equipo beneficiado. Los clubes se comparan sin
  palabras genéricas («Club Atlético», «Deportivo»…): antes «Club Atlético X» igualaba a cualquier club.
  Partidos suspendidos y completados otro día (Boca–River y Banfield–Argentinos del Clausura 2010, Vélez–San
  Lorenzo y Huracán–Estudiantes del Clausura 2011, entre otros; RSSSF los marca «abandoned … remaining N'»): la base
  conserva la fecha original y Wikipedia da la del final, así que sus goles se cargan a mano. Estudiantes–Banfield
  del Apertura 2011 no se jugó el 21-11-2011 sino el 4-2-2012 (RSSSF y Wikipedia): corregido en el CSV.
  `goals/1b-wikipedia-manual.csv`: unos pocos lados leídos a mano de Wikipedia (relatos de anexos de temporada,
  partidos reprogramados) que el script no puede cruzar.
  Más partidos suspendidos y completados otro día, con goles a mano: Boca–Racing (14-09-2014, terminado el 25-09) y
  Tigre–Lanús (2-11-2014, terminado el 12-11), del anexo de resultados 2014; Huracán–Aldosivi (postergado por el
  accidente del plantel en Venezuela, jugado el 24-03-2016); Gimnasia–Boca (6-10-2022, suspendido a los 9' por los
  incidentes y completado el 20-10, goles de Promiedos). ESPN confirmó como testigo los goleadores de estos casos.
  Arsenal–Olimpo del Transición 2014 fue el 22-08-2014 (ESPN, rhinoah); el anexo dice 22 de octubre por error.
  `goals/1c-wikipedia-extra.csv`: el mismo script sobre artículos bajados el 15-12-2026 (anexos de las liguillas
  pre-Libertadores y pre-Sudamericana 2015, versiones actuales de temporadas 2019-20 de clubes en en.wiki).
  `wiki_goals.py` lee también `{{goal|22, 45}}` (varios minutos en un argumento) y `{{#invoke:football box|main`.
  `goals/4-otros.csv` (17, 21 y 26-12-2026): 148 lados buscados a mano, uno por uno, con todos sus goles verificados contra el
  marcador de la base. Promiedos (`promiedos:<id>`): B Nacional 2010-12, donde Promiedos llama «San Martín
  Tucumán» a Atlético Tucumán y usa `cai-comodoro`, `san-martin` (San Juan), `desamparados-(san-juan)`; partidos
  de la B 2012-2026 que Promiedos tiene con la fecha de la reprogramación (la base guarda la original);
  Atlético Tucumán–Huracán de la Copa de la Liga 2021. Wikipedia: tablas de artículos de clásicos (Apertura 2009,
  B 2007-08, sin minutos), temporada 2009-10 de River en en.wiki, Copa Argentina 2012-13, Promoción 2011
  (artículo de San Martín de San Juan), Suruga 2014 y copas internacionales.
  Wikipedia en portugués e italiano (21-12-2026): Copa Diego Maradona 2020 y Copa de la Liga 2021 (pt.wiki),
  fechas 1 y 2 del Apertura 2009 (pt.wiki, la única con fichas de ese torneo), temporadas de Chacarita 2022-2026
  (it.wiki, `{{Incontro di club}}`). En pt/it/fr/de no hay goleadores por partido de la B 2007-2010.
  Sin goleadores posibles: Lanús–Chapecoense 2017, Independiente–Santos 2018 y San Lorenzo–Temuco 2018 (ganados
  en mesa). Corregidos en `data/ar/corrections.csv` (confirmados por el usuario y
  Promiedos): Independiente Rivadavia–Atlanta 2020-02-09 y Chacarita–Gimnasia de Jujuy 2018-10-29 fueron 0-0.
  Para revisar en la base: 21 partidos de
  la B 2016 con `juventud-unida-universitario` que Promiedos da como Juventud Unida de Gualeguaychú (revisado el
  23-12-2026: en la fecha 9 se enfrentan los dos clubes, así que los dos jugaron la B 2016; queda como está).
  B Nacional 2007-08 a 2009-10 y ago-oct 2010: sin fuente permitida con goleadores (RSSSF y los artículos de
  temporada de es/en.wiki, revisadas todas sus versiones, solo traen resultados; Promiedos empieza en nov 2010).
  Primera desde 2011: faltan 22 lados de 11 910. Colón–Rafaela del Inicial 2013 no se jugó (resultado de
  escritorio, sin goles). Sin fuente permitida: la fecha 14 de la Superliga 2019-20 y algunos partidos
  reprogramados de 2018-2020 (Promiedos los tiene sin resultado y los artículos de temporada de en.wiki se
  cortan en septiembre de 2019), Godoy Cruz–Vélez y Barracas–Gimnasia 2022 (no están en Promiedos),
  Huracán–Independiente (Copa de la Liga 2021, Promiedos), Atlético Tucumán 1-3 San Lorenzo (8-04-2023) y
  Godoy Cruz–San Lorenzo 2024 (suspendido con 1-1, completado el 12-10-2024 sin más goles; la base guarda la fecha
  original), estos dos con los anexos de temporada de San Lorenzo en es.wiki, se cargaron el 26-12-2026.
  Boca en el Apertura 2009 (11 partidos, 22 goles): goleadores y minutos aportados por el usuario el 27-12-2026
  (referencia: historiadeboca.com.ar) y verificados uno por uno con ESPN como testigo; van en `4-otros.csv`.
  Para revisar: Boca 2-3 Godoy Cruz (20-09-2009), la segunda lista del usuario da un gol en contra de Sebastián
  Salomón (37') donde su primera lista y ESPN dan a Battaglia (36'): queda Battaglia, con el minuto del usuario (37').
  Boca 4-0 Gimnasia (22-11-2009), segundo gol de Insúa: 57' según el usuario, 67' según ESPN: queda 57' (el usuario
  indicó que el minuto da lo mismo).
  Atlético Tucumán–San Lorenzo (Superliga 2019-20, 23-11-2019) se jugó, pero Promiedos lo tiene como «Prog.» y no hay otra fuente permitida con sus goleadores.
  El 15-12-2026 se reintentaron los ids del rastreo que habían fallado por tiempo de espera o error 502 (no los 500,
  que son ids vacíos) y se siguieron sus vecinos: 17 077 partidos terminados, 19 671 lados completos.
- Temporadas 2008-2010 (el sitio carga desde 2007, `fromSeason`; Primera 2007-08 al 99 %, 5 lados sin goleadores). Primera: completa salvo el Apertura 2009
  (197 lados, 48 %), del que no hay goleadores partido a partido en ninguna fuente permitida: Promiedos tiene
  los partidos sin eventos, RSSSF (`arg2010`) solo resultados y es.wiki/en.wiki solo grillas (también en
  versiones viejas del anexo, que se revisaron); los anexos de temporada de clubes cubren a Boca, Rosario Central y
  San Lorenzo. Tampoco hay fuente para el desempate Huracán–Gimnasia y la Promoción Gimnasia–San Martín (SJ) de
  2011 (4 lados). Promiedos carga la B Nacional recién desde noviembre de 2010 (antes, solo algunas campañas
  cargadas hacia atrás por club, como la de All Boys en Primera).
  Correcciones de esta pasada: el script de Wikipedia reconoce `{{penal|N}}` y resultados con `&ndash;` (Copa
  Sudamericana 2008, Suruga Bank 2008); Colón–Estudiantes del Final 2014 queda con Franco Jara y Carrillo de
  penal (anexo de resultados y ESPN; el anexo de Colón decía Leonardo Jara). Manuales: San Martín (T)–Tigre y
  Colón–Vélez del Clausura 2009 desde RSSSF `arg09` (la página no separa los equipos con «;»; ESPN confirmó cuántos
  goles hizo cada uno) y Arsenal–Colón del Clausura 2010 (8-03-2010; el anexo dice «8 de febrero»).
  Para bajarlos: `action=query&prop=revisions&rvprop=content` por POST, 50 títulos por pedido (los pedidos sueltos
  por GET reciben 429 enseguida).
- `goals/2-rsssf.csv` lo genera `scripts/ar/rsssf_goals.py`
  (`python3 -I scripts/ar/rsssf_goals.py data/ar/galeriastats-ar.db data/ar/goals/2-rsssf.csv <páginas .txt>...`)
  desde las páginas de RSSSF guardadas como texto con su nombre original: Primera `arg91`, `arg96`, `arg97` y
  `arg00`–`arg09` (las demás temporadas no traen goleadores), B Nacional `arg2-00`–`arg2-07`,
  Libertadores `copa90`–`copa07`, Supercopa, Conmebol, Mercosur y Sudamericana 2002-2004. Acepta un partido solo si la
  cantidad de goles leída es igual al marcador de la base, con el local correcto. En los 830 partidos que también están
  en Wikipedia, solo 2 difieren en el equipo de un gol (goles en contra marcados en una fuente y no en la otra); el
  resto de las diferencias son de grafía o apodos («Jorginho» / «Silva»).
  B Nacional: RSSSF da goleadores de 1999-2000 a 2006-07 (en 2003-04 y 2005-06, solo parte de las fechas); 1990-91 a
  1998-99 y 2007-08 a 2009-10 no los traen, y Wikipedia tampoco (los artículos de temporada solo tienen tablas y
  finales). Un corchete sin cerrar en la página no se extiende a los renglones sin sangría, y la fecha de
  `Round N [Aug 14]` sirve para elegir entre partidos repetidos.
  Generar contra una base con todas las temporadas (`fromSeason` bajo), no contra la del sitio. El lector acepta
  «Saviola (2, 1 pen)», «90+» sin descuento, «82'Coria», «Morínigo90+», el minuto antes del nombre y erratas como
  «Palaci0»/«pèn»; ante dos candidatos prefiere el de la temporada de la página (agosto a junio).
  Si un corchete no separa local y visitante y los dos marcaron, cada goleador va al equipo con el que hizo goles en
  ±400 días (en esta salida o en los otros archivos de `goals/`); se acepta solo si todos encajan y dan el marcador
  de un único partido (10 partidos, p. ej. Lanús 1-2 Independiente 2000: «Kmet, Graf (2)»).
  `RSSSF_DEBUG=1` lista en stderr los corchetes ilegibles, sin partido o ambiguos. Las 3 líneas de Racing de Córdoba
  de noviembre de 1999 (`arg2-00`, que la llama solo «Racing») se conservan a mano al final del archivo.
- El carnet («Goleadores que viste») cuenta un partido con detalle si están todos los goles del club del hincha
  (si el club no hizo goles, no falta nada) y dice cuántos no lo tienen. RSSSF a veces da solo el apellido o
  iniciales: el carnet suma «Palermo» o «Guillermo B.S.» al nombre completo cuando es el único que encaja.
- `goals/3-promiedos.csv` (se versiona: los términos de Promiedos permiten compartir su información citando la
  fuente; ver `matches/LICENCIA.md`) lo genera
  `scripts/ar/promiedos_goals.py` (`python3 -I scripts/ar/promiedos_goals.py <rastreo.jsonl> data/ar/galeriastats-ar.db
  data/ar/goals/3-promiedos.csv`) desde el gamecenter de `api.promiedos.com.ar` (encabezado `X-VER`). Eventos: tipo 1
  gol, 3 penal, 2 en contra (el equipo es el beneficiado); 9 = gol anulado y 7 = penal errado se ignoran, igual que
  la tanda de penales. Los ids de partido son números escritos con letras (a=0…j=9), globales para todos los deportes;
  `league/games` y `games/dd-mm-aaaa` solo listan desde 2025, así que los años anteriores se alcanzan rastreando: desde
  los partidos 2025-2026, los ids vecinos (el fixture de un torneo se crea en un bloque contiguo) y los
  `head_to_head` (los últimos 5 cruces, con id), limitado a Liga Profesional (`hc`, que incluye los torneos viejos de
  Primera), Primera Nacional (`ebj`), Copa de la Liga (`hcbe`), Copa Argentina (`gea`), Libertadores (`bac`),
  Sudamericana (`dij`), supercopas y Recopa. Al 12-12-2026: 43 384 ids consultados, 16 972 partidos terminados, 15 402
  cruzados con la base, 19 607 lados completos. Promiedos tiene detalle desde 2010; los equipos se identifican por su
  `url_name` (el nombre visible es ambiguo: «Estudiantes» es Buenos Aires o Río Cuarto).
  En la B Nacional 2011-12 Promiedos rotula varios partidos de Atlético Tucumán como `san-martin-de-tucuman`
  (San Martín jugaba el Argentino A; mismas fechas, rivales y resultados): el script los corrige con `LABEL_FIX`,
  acotado a esa liga y temporada. Esa temporada Promiedos no tiene 50 de los 380 partidos y en otros le faltan
  goleadores; no hay otra fuente permitida, así que quedan 82 lados sin detalle (89 %; el River de la B está completo).
  Atlanta–Quilmes de la Copa Argentina 2011-12 fue el 15-03-2012 (rhinoah y ESPN; Wikipedia dice 17-03): sus goles
  van en `1b-wikipedia-manual.csv`.
- Cobertura (lados con goles cuyos goleadores están completos), al 12-12-2026, con los tres archivos: 33 895 de
  48 592 (70 %). Por temporada: 2011-2026, 93-100 %; Primera 1999-2008, 50-66 %; B Nacional 1999-2006, 41-89 %. Sin
  fuente partido a partido (ni Wikipedia, ni RSSSF, ni Promiedos): B Nacional 1990-1998 y 2007-2009, Primera
  1991-1994 y 2009. Sin el archivo de Promiedos la base queda cerca de 46 %.

## 5. Plan de carga por fuente

| Tramo | Fuente principal | Testigo / relleno | Notas |
|---|---|---|---|
| Primera 1990-91 → 2026 | `rhinoah/futbol-argentino-data` (CC BY-SA 4.0) **si se aprueba la licencia** | RSSSF `argNN` (1990-2010), `cache.wfb.txt` `ar.1` (1990-2024) | Falta Fecha 4 de 2019-20 y finales 2016 en rhinoah → rellenar con wfb. Sin penales antes de 2025 → completar desde RSSSF/Wikipedia |
| Primera 2026 | Promiedos + Wikipedia | rhinoah | |
| B Nacional 1990-91 → 2006-07 | RSSSF `arg2-NN` (parser propio, **cargado**) | Wikipedia, `cache.wfb.txt` `ar.2.nacional` | 1998-99 y 1999-00 solo con rango de fechas por ronda → fecha aproximada |
| Primera Nacional 2007-08 → 2026 | rhinoah | RSSSF `argYYYY#second`, ESPN `arg.2` (solo validación) | |
| Copa de la Liga 2019-2024 | rhinoah | RSSSF, Wikipedia | wfb no las tiene |
| Copa Argentina 2011-12 → 2026 | rhinoah | wfb `ar.cup` (hasta 2024), RSSSF | es.wiki 2018-19 con errores en 32avos |
| Supercopas, Trofeo, Copa Centenario, Copa Campeonato, Bicentenario | Wikipedia / RSSSF (pocos partidos, a mano) | | `investigacion/02`, `03`, `04`, `06` |
| Libertadores 1990-2026 | es.wiki por edición (**cargado**) | RSSSF `copaYY` (1990-2007), ESPN (2008-2026, solo validación) | `investigacion/10`, `14` |
| Sudamericana 2002-2026 | es.wiki por edición (**cargado**) | RSSSF `sudamcupYY` (2002-2004), ESPN (2005-2026, solo validación) | |
| Copa Conmebol 1992-1999, Mercosur 1998-2001 | es.wiki por edición (**cargado**) | RSSSF `sacups/` | |
| Supercopa 1990-1997, Máster, Copa de Oro | RSSSF (`sacups/`, resumen + «full details») (**cargado**) | en.wiki | es.wiki no tiene páginas por edición → `investigacion/13` |
| Recopa, Intercontinental, Mundial de Clubes, Interamericana, Suruga | `investigacion/08-intercontinentales.csv` (62 partidos, ya en formato casi canónico) | | |

Reglas de normalización comunes:
- Fechas en hora local argentina (ESPN viene en UTC: convertir con `America/Argentina/Buenos_Aires`).
- Año de las fechas sin año (wfb, RSSSF): inferir de forma monótona dentro del torneo, no por mes fijo.
- Deduplicar por (fecha, local, visitante); las promociones aparecen en dos torneos en algunas fuentes.
- ESPN no se redistribuye (sus términos no lo permiten): solo como testigo de calidad.
- El Nine **no se usa** (robots.txt lo prohíbe para este agente).

## 6. Decisiones pendientes

1. **Licencia rhinoah (CC BY-SA 4.0)**: obliga a atribuir y a publicar los datos derivados bajo la misma licencia.
2. **Excel de davooxeneize** — *descartado (13-12-2026)*: no se usa como fuente de datos. La importación de
   historiales personales (`scripts/import-historial.ts`) sigue disponible para cualquier usuario.
   - *Id de la fuente — decidido (13-12-2026)*: `sources.json` usa `ar-historico`, porque los partidos cargados
     salen de Wikipedia, RSSSF y rhinoah, no del Excel; antes figuraban como `excel-davooxeneize`. En una base vieja,
     borrar una vez los goles con `source = 'excel-davooxeneize'` antes de volver a cargar (los partidos se
     actualizan solos).
   - *Clausura 2026 completo (13-12-2026)*: final del 12-12, Rosario Central 0-0 River (2-4 en penales), de
     Wikipedia. Final del Reducido 2026: ida del 13-12 (Colón 1-1 Deportivo Madryn, con goleadores) cargada a mano desde Wikipedia; falta la vuelta.
3. **Resultados de tribunal distintos por equipo** — *decidido (11-12-2026)*: no se cargan; quedan como nota en «Huecos conocidos» (Boca–San Lorenzo, Apertura 1990; San Lorenzo–Huracán, Apertura 1997; Almagro–Boca, Clausura 2005; en los tres perdieron los dos equipos). El esquema no cambia.
4. **Sede neutral y alargue**: ¿se agregan columnas `neutral` y `aet` al esquema? Afecta también a Chile, así que requiere cambio de esquema compartido.
5. **Catálogo de clubes**: `catalog/teams.json` tiene 110 clubes, todos los que jugaron Primera o la
   B Nacional entre 1990-91 y 2026, con los homónimos separados por sufijo (§3 de
   `investigacion/11-clubes-categorias.md`). Los nombres oficiales compartidos (p. ej. «Club Atlético
   San Martín», «Club Atlético Talleres») no se usan como alias. Los invitados a los Reducidos de los
   90 que no jugaron la B, y los rivales extranjeros, se crean al cargar.

## 7. Estado de la carga

Base: `rhinoah/futbol-argentino-data` (CC BY-SA 4.0, ver [`matches/LICENCIA.md`](matches/LICENCIA.md)).
Conversión: `scripts/ar/rhinoah_to_csv.py` (`python3 -I scripts/ar/rhinoah_to_csv.py <clon de rhinoah> data/ar/matches`) (nombres de torneo, temporada, ida/vuelta,
promociones Primera–B Nacional y finales según §2 y §3).
Copas Conmebol (Libertadores, Sudamericana, Conmebol, Mercosur): wikitexto de cada edición en es.wiki
(`Copa_Libertadores_AAAA`, etc., con `action=raw`) convertido con `scripts/ar/eswiki_copa_to_csv.py`
(`python3 -I scripts/ar/eswiki_copa_to_csv.py <competición> <dir con PREF_AAAA.wiki> <salida.csv> <PREF_>`, prefijos
`CL_`, `CS_`, `CC_`, `CM_`). Solo se guardan los partidos con un club argentino.
Supercopa 1990-1997: páginas `supcopaYY` y `supcopaYYfull`/`supcopaYYdet` de RSSSF guardadas como texto, convertidas con
`scripts/ar/rsssf_supercopa_to_csv.py` (`python3 -I scripts/ar/rsssf_supercopa_to_csv.py <dir con supcopaYY.txt y supcopaYYfull.txt> <salida.csv>`;
las de detalle de 1996-97 se guardan con el nombre `supcopaYYfull.txt`). Las Máster y la Copa de Oro (10 partidos) se cargaron a mano.
B Nacional 1990-91 → 2006-07: páginas `arg2-YY` de RSSSF guardadas como texto, convertidas con
`scripts/ar/rsssf_bnacional_to_csv.py` (`python3 -I scripts/ar/rsssf_bnacional_to_csv.py <dir con arg2-91.txt … arg2-07.txt> data/ar/matches`;
el lector de las páginas está en `scripts/ar/rsssf_b.py`).

| Archivo en `matches/` | Partidos | Contenido |
|---|---|---|
| `rhinoah-primera-division.csv` | 13 929 | Primera 1990-91 → 2026, liguillas 2015, promociones 2008, 2010-2012 |
| `rhinoah-primera-nacional.csv` | 9 264 | Primera B Nacional 2007-08 → Primera Nacional 2026, con Reducidos y promociones con la 3.ª |
| `rhinoah-copa-argentina.csv` | 871 | Copa Argentina 2011-12 → 2026 |
| `rhinoah-copa-de-la-liga.csv` | 921 | Copa Diego Maradona 2020, Copa de la Liga 2021-2024 |
| `rsssf-primera-nacional-1990-2007.csv` | 8 286 | Nacional B 1990-91 → Primera B Nacional 2006-07: fase regular, zonas, Reducidos, finales por el ascenso, desempates, reclasificatorios y promociones con la 3.ª; promociones con Primera 2000-2005 (24, en `primera-division`) |
| `wikipedia-especiales.csv` | 57 | Final 1990-91, liguillas y desempates, promociones 2006/2007/2009, River–Belgrano 2011 (vuelta), Superfinal 2013, Transición 2016 (final), Copa Centenario, Copa Campeonato, Bicentenario, Supercopa Argentina, Trofeo de Campeones, Supercopa Internacional |
| `wikipedia-copa-libertadores.csv` | 1 430 | Libertadores 1990-2026, partidos de clubes argentinos (fases previas, grupos y eliminatorias, con penales) |
| `wikipedia-copa-sudamericana.csv` | 754 | Sudamericana 2002-2026, ídem |
| `wikipedia-copa-conmebol.csv` | 80 | Copa Conmebol 1992-1999 |
| `wikipedia-copa-mercosur.csv` | 166 | Copa Mercosur 1998-2001 (la final 2001 se jugó en enero de 2002) |
| `rsssf-supercopa-libertadores.csv` | 168 | Supercopa 1990-1997 (los triangulares de 1995 y 1996 van como «(triangular)»; Vasco–River 1997, suspendido con 0-2, con nota) |
| `rsssf-copas-master-oro.csv` | 10 | Máster de Supercopa 1992, Copa de Oro 1993 y 1996, Máster de Conmebol 1996 |
| `rsssf-primera-division-huecos.csv` | 12 | Fecha 4 de la Superliga 2019-20, que no está en rhinoah ni en es.wiki (RSSSF `arg2020`) |
| `wikipedia-copa-de-la-superliga-2019.csv` | 49 | Copa de la Superliga 2019 completa (convertida con `eswiki_copa_to_csv.py copa-de-la-liga`, prefijo `CSL_`) |
| `rsssf-liguillas-1991-1992.csv` | 21 | Liguilla Pre-Libertadores 1991 (cuartos y semifinales), Serie de campeones 1992 River–Newell's (3 partidos) y Octogonal 1992 (cuartos y semifinales); las finales están en `wikipedia-especiales.csv` |
| `wikipedia-intercontinentales.csv` | 62 | Recopa, Intercontinental, Mundial de Clubes, Interamericana, Suruga |

El sitio carga desde la temporada 2011 (`fromSeason` en `sources.json`; 2011 = Apertura 2011, Clausura 2012 y B
Nacional 2011-12, la de River): los CSV conservan todo y `ingest-csv.ts` salta lo anterior.

Total en la base: 36 080 partidos, 0 errores. Las copas Conmebol se validaron así: Libertadores 2008-2026 y
Sudamericana 2005-2026, partido a partido contra ESPN (mismo número de partidos por año; las únicas diferencias
son errores de ESPN y resultados administrativos, anotados en `source_ref`), y los años anteriores, Conmebol y Mercosur
contra RSSSF (llave por llave, penales incluidos). La Supercopa se revisó por orden de rondas y fechas de ida y vuelta. La B 1990-2007 se validó por torneo (todos los clubes con
el mismo número de partidos salvo los huecos de abajo) y con los campeones conocidos de cada temporada. Validación: los 508 partidos jugados de Primera 2026
coinciden en fecha y marcador con Promiedos.

**Huecos conocidos** (a completar desde RSSSF/Wikipedia):
- B Nacional 1990-2007, 10 partidos sin resultado: 9 suspendidos sin resultado final en RSSSF
  (Douglas Haig–Aldosivi 1998-11-26, All Boys–Nueva Chicago 1999-03-20, Quilmes–Nueva Chicago 1999-11-06,
  Villa Mitre–Gimnasia (J) 2000-12-03, Platense–All Boys 2001-03-11, San Martín (M)–Platense 2001-04-29,
  Tigre–San Martín (M) 2001-12-04, Olimpo–Ferro 2006-10-14, Tiro Federal–Huracán 2007-02-05) y
  Gimnasia (J)–Tiro Federal del Apertura 2003, que RSSSF no trae.
- B Nacional 1998-99 y 1999-00: RSSSF da un rango de días por fecha; se usa el primer día (834 partidos,
  marcados con «fecha aproximada» en `source_ref`).
- 3 partidos de liga que el tribunal dio por perdidos a ambos equipos; por decisión (§6, punto 3) no se cargan:
  Boca–San Lorenzo (Apertura 1990, suspendido a los 45' con 0-1) y San Lorenzo–Huracán (Apertura 1997,
  suspendido a los 22' con 0-0) y Almagro–Boca (Clausura 2005, 3-07-2005, suspendido con 3-2 por invasión de
  cancha; 2-3 para Boca y 0-2 para Almagro). Fuente: RSSSF `arg91`, `arg98` y `arg05`.
- Partidos que las fuentes ponen el mismo día que otro del mismo club, sin poder confirmarlo: San Lorenzo
  3-04-1992 (Clausura ante Rosario Central y Libertadores en Coquimbo) y Racing y Vélez 2-03-1997 (Clausura
  entre ellos y Libertadores en Ecuador); RSSSF los trae igual. Independiente 11-05-2021 sí jugó dos partidos
  (Copa de la Liga y Sudamericana).
- B Nacional 1998-99, vueltas de las semifinales por el ascenso (Chacarita–Atlético Tucumán e Instituto–Arsenal):
  RSSSF no da la fecha y quedan con la de la ida, marcadas como aproximadas.
- Penales de Primera anteriores a 2025 en series que no son finales.
- River–Cruzeiro (03-08-1999 y 23-09-1999) valió a la vez para el Grupo A de la Mercosur 1999 y para la
  Recopa 1998: la base guarda cada partido una sola vez, como Recopa, así que en la tabla de ese grupo
  faltan esos dos partidos.
- Copa Sudamericana 2025: la vuelta Independiente–Universidad de Chile (20-08) se suspendió y no tiene
  resultado; queda solo la ida, con nota.
- Final del Clausura 2026 (12-12) y final del Reducido 2026 (13 y 19-12).
- Los 62 clubes de categorías menores que aparecen en la Copa Argentina se crean automáticamente,
  sin ciudad ni colores.

El Excel de davooxeneize quedó **descartado como fuente** (13-12-2026); lo que sigue describe su formato, que es
el que lee la importación de historiales personales.

**Qué es el Excel (visto en una captura, 11-12-2026).** «HISTORIAL MIO EN CANCHA»: no es una base de
partidos sino el historial personal de un hincha de Boca, una fila por partido al que fue, con las columnas
`Año | Local | Resultado | Visitante | Competencia | Ronda`, filas pintadas por resultado (verde, amarillo,
rojo), un resumen (PJ, G, E, P, goles a favor y en contra) y una tabla de goleadores que vio en la cancha.
No trae fecha. Por eso no se mapea a `matches/*.csv` sino a **asistencias** de un usuario:
`scripts/import-historial.ts` (lógica en `src/lib/ingest/historial.ts`) busca cada fila entre los partidos
del club ese año, con el mismo resultado, reconoce el rival aunque venga abreviado («Atl. Tucumán», «DIM»,
«Argentinos Jrs.»), acepta local y visitante invertidos (finales en cancha neutral), desempata ida y
vuelta por localía y saltea amistosos (la base no los tiene). Con las 31 filas visibles en la captura:
30 encontradas y 1 amistosa salteada. Lo que el sitio todavía no tiene del Excel: los **goleadores
vistos**, porque la base no guarda goles por jugador.

## Colores de los clubes

- Clubes del catálogo: campo `colors` de `catalog/teams.json`. Clubes creados automáticamente (rivales de copas,
  clubes de ascenso de la Copa Argentina): `catalog/colors.json` (`id` → `[principal, secundario]`), que
  `scripts/ingest-csv.ts` aplica al final de la carga.
- Para los clubes argentinos se tomaron del campo «Colores» o de la sección de uniforme de su artículo en la Wikipedia
  en español; donde el artículo no los da, y para los extranjeros, son los colores tradicionales del club.
  Son aproximados: corregir aquí si alguno está mal.
