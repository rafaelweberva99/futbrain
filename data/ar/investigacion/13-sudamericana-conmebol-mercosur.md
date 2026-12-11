
# Clubes argentinos en las copas sudamericanas de segundo nivel y en las copas extintas (1988-2026)

Todo lo descargado está en `/tmp/claude-0/s/477615853797/scratchpad/sud/`. No toqué el repositorio. Carpetas y archivos:
- `enwiki/`, `eswiki/`: wikitexto obtenido con `action=raw`.
- `rsssf/`: HTML original y versión `.txt`.
- `espn/sb_YYYY.json`: un archivo por año, de 2002 a 2026.
- `espn/arg_matches.txt`: 705 partidos de clubes argentinos, con fecha, fase, resultado, estadio y nota de la serie.
- `of_arg_matches.txt`: 485 partidos de clubes argentinos según openfootball, de 2012 a 2025.
- `en_cs_arg.txt`: series de clubes argentinos extraídas de en.wikipedia, de 2002 a 2014.
- Clones: `repo_wfb/` (yorobot, sin descargar el contenido) y `of_south-america/`.

Los scripts están en `/tmp/claude-0/s/477615853797/scratchpad/` (`fetch.sh`, `twoleg.py`, `espn_arg.py`, `of_parse.py`).

---

## 0. Fuentes de datos estructurados

**`yorobot/cache.wfb.txt`** (https://github.com/yorobot/cache.wfb.txt, último commit del 22-10-2024):
- **No tiene `copa.s` ni ningún otro código de Sudamericana, Copa Conmebol, Supercopa, Mercosur, Merconorte, Master ni Copa de Oro.**
- De Sudamérica solo tiene `copa.l.txt` (Libertadores): 2000-2024 en la raíz y 1960-1999 en `archive/`.
- También tiene ligas y copas nacionales: `ar.1`, `ar.2.nacional`, `ar.2.metro`, `ar.cup`, `br.*`, `uy.cup`, `cl.cup`, `co.cup`, etc.
- Cobertura de 2024: 47 equipos y 154 partidos, del 6 de febrero al 30 de octubre.

**Alternativa en GitHub: `openfootball/south-america`** (https://github.com/openfootball/south-america/tree/master/copa-libertadores):
- Tiene `2012_copas.txt` … `2025_copas.txt`, con encabezado "= Copa Sudamericana YYYY", fechas, horarios y resultados al descanso.
- 2012-2024 está completo. **2025 está incompleto**: solo la fase preliminar y parte de los grupos (64 partidos jugados); el resto figura como N.N.
- **Error de datos:** en 2013 y 2014 el River Plate argentino aparece como "River Plate (URU)" (por ejemplo "Godoy Cruz (ARG) v River Plate (URU)" en 2014, y "Lanús (ARG) v River Plate (URU)" en 2013). También hay etiquetas URU en 2019, 2020, 2022 y 2023 que hay que revisar a mano.
- El repositorio `openfootball/copa-sudamericana` existe, pero contiene fútbol belga; no sirve.

**ESPN** (`https://site.api.espn.com/apis/site/v2/sports/soccer/conmebol.sudamericana/scoreboard?dates=YYYY&limit=500`):
- Funciona con `dates=YYYY`. Con `dates=AAAAMMDD-AAAAMMDD` devuelve error 400.
- Cobertura de **2005 a 2026**; de 2002 a 2004 devuelve 0 eventos.
- `season.slug` indica la fase (first-phase, group-stage, knockout-round-playoffs, round-of-16, final…). También trae estadio, nota de la serie y penales (`shootoutScore`).
- La final de 2020 se jugó el 23-01-2021 y aparece en `dates=2021`.
- Hay dos "River Plate": el argentino tiene id 16 y el uruguayo id 5498.

---

## 1. Copa Sudamericana (2002-2026)

### Nombres
Fuente: campo `other_titles` / "officially" de cada https://en.wikipedia.org/wiki/YYYY_Copa_Sudamericana.

| Años | Nombre |
|---|---|
| 2002 | "Copa Sudamericana de Clubes". RSSSF dice que la patrocinaba una empresa argentina de marketing deportivo, sin nombrarla (https://www.rsssf.org/sacups/sudamcup02.html). |
| 2003-2010 | "Copa Nissan Sudamericana" (en.wiki: contrato de ocho años firmado en 2003, con "citation needed") |
| 2011-2012 | "Copa Bridgestone Sudamericana" |
| 2013-2016 | "Copa Total Sudamericana" |
| 2017-2026 | "CONMEBOL Sudamericana" / "Copa CONMEBOL Sudamericana" |

Patrocinadores actuales: https://es.wikipedia.org/wiki/Copa_Sudamericana, sección Patrocinadores.

### Formato por época
Fuentes: https://es.wikipedia.org/wiki/Copa_Sudamericana y las ediciones en en.wiki.

- **2002:** 21 equipos, sin clubes brasileños. Todas las series a ida y vuelta.
  - No se aplicaba el gol de visitante: San Lorenzo–Racing terminó 3-3 y se definió por penales (4-3).
  - Según https://en.wikipedia.org/wiki/2022_Copa_Sudamericana, el gol de visitante se usó desde 2005.
- **Fase nacional argentina:**
  - 2003-2004: "Argentina Preliminary" y luego "Argentina Zone".
  - 2005-2016: cruces entre argentinos en la primera o segunda fase (first/second stage).
  - Los campeones vigentes o invitados entraban más tarde, en octavos o cuartos.
- **2005-2008:** hubo invitados de la CONCACAF.
- **2017-2020:** primera y segunda fase internacionales a ida y vuelta, sin fase nacional obligatoria. En 2017-2018 la segunda fase incluía a los terceros de la Libertadores. Aun así hubo cruces entre argentinos por sorteo (2017, 2018, 2019, 2020).
- **2021 en adelante:** fase de grupos (8 grupos de 4). Argentina y Brasil entran directamente a los grupos.
- **2023 en adelante:**
  - La primera fase, entre clubes del mismo país (salvo Argentina y Brasil), pasa a partido único.
  - Se agregan "play-offs de octavos": los segundos de grupo contra los terceros de grupo de la Libertadores.
- **Gol de visitante:** abolido el 25-11-2021, aplicado desde 2022 (en.wiki 2022).
- **Finales:**
  - 2002-2018: a ida y vuelta.
  - 2007: Arsenal ganó por gol de visitante. Según es.wiki fue la última final en que se aplicó esa regla.
  - 2008-2018: prórroga y penales; en 2008 se definió en la prórroga.
  - **Desde 2019:** final única en sede neutral, con prórroga y penales (en.wiki 2019 y es.wiki "Fase eliminatoria y final").

### Clubes argentinos por edición e instancia alcanzada
Fuentes:
- 2002-2011: en.wiki + RSSSF (https://www.rsssf.org/sacups/sudamcup02.html, .../sudamcup03.html, .../sudamcup04.html) + ESPN desde 2005.
- 2012-2024: openfootball + ESPN.
- 2025-2026: ESPN.

Abreviaturas: 1ª F / 2ª F = primera / segunda fase; Fase arg. = fase nacional argentina; OF = octavos; CF = cuartos; SF = semifinal; G = fase de grupos; PO = play-offs; CL = clasificado desde la Libertadores.

| Año | Clubes e instancia |
|---|---|
| 2002 | **San Lorenzo CAMPEÓN**; Racing CF; Gimnasia LP CF; River 1ª ronda; Boca 1ª ronda |
| 2003 | **River FINAL (perdió)**; Boca CF; San Lorenzo 2ª fase (perdió con The Strongest); Colón y Independiente Zona argentina; Vélez y Rosario Central preliminar |
| 2004 | **Boca CAMPEÓN**; Arsenal CF; San Lorenzo y River Zona argentina; Banfield y Quilmes preliminar |
| 2005 | **Boca CAMPEÓN**; Vélez SF; Banfield, Rosario Central y River OF; Estudiantes y Newell's 1ª F |
| 2006 | San Lorenzo, Lanús y Gimnasia LP CF; Boca y River OF; Banfield y Vélez 1ª F |
| 2007 | **Arsenal CAMPEÓN**; River SF; Lanús y Boca OF; Estudiantes y San Lorenzo 1ª F |
| 2008 | **Estudiantes FINAL (perdió)**; Argentinos SF; Boca y River CF; Arsenal OF (entró en 1ª F contra Motagua); Independiente y San Lorenzo 1ª F |
| 2009 | San Lorenzo y Vélez CF; Lanús OF; River, Boca y Tigre 1ª F |
| 2010 | **Independiente CAMPEÓN**; Newell's CF; Banfield OF; Argentinos, Vélez y Estudiantes 2ª F |
| 2011 | Vélez SF; Arsenal CF; Godoy Cruz e Independiente OF (Independiente entró como campeón vigente); Estudiantes, Lanús y Argentinos 2ª F |
| 2012 | **Tigre FINAL (perdió)**; Independiente CF; Colón OF; Argentinos, Boca y Racing 2ª F |
| 2013 | **Lanús CAMPEÓN**; River y Vélez CF; San Lorenzo, Belgrano y Racing 2ª F |
| 2014 | **River CAMPEÓN**; Boca SF; Estudiantes CF; Lanús OF; Gimnasia, Godoy Cruz y Rosario Central 2ª F |
| 2015 | **Huracán FINAL (perdió)**; River SF; Independiente CF; Lanús OF; Arsenal, Tigre y Belgrano 2ª F |
| 2016 | San Lorenzo SF; Belgrano e Independiente OF; Banfield, Estudiantes y Lanús 2ª F |
| 2017 | **Independiente CAMPEÓN**; Racing CF; Atlético Tucumán y Estudiantes OF; Huracán, Arsenal y Defensa 2ª F; Gimnasia 1ª F |
| 2018 | Defensa CF; Colón, San Lorenzo y Banfield OF; Lanús 2ª F; Newell's y Rosario Central 1ª F |
| 2019 | **Colón FINAL (perdió)**; Independiente CF; Argentinos OF; Defensa, Racing y Unión 1ª F |
| 2020 | **Defensa y Justicia CAMPEÓN** (CL); **Lanús FINAL (perdió)**; Vélez SF; Independiente CF; Unión OF; Atlético Tucumán 2ª F (CL); Huracán y Argentinos 1ª F |
| 2021 | Rosario Central CF; Independiente y Arsenal OF; San Lorenzo, Newell's, Talleres y Lanús G |
| 2022 | Lanús y Unión OF; Racing, Banfield, Defensa e Independiente G |
| 2023 | Defensa SF; Estudiantes CF; Newell's y San Lorenzo OF; Tigre PO; Patronato PO (CL); Huracán y Gimnasia G |
| 2024 | **Racing CAMPEÓN**; Lanús SF; Belgrano y Boca OF; Rosario Central OF (CL); Defensa y Argentinos G |
| 2025 | **Lanús CAMPEÓN**; Huracán y Godoy Cruz OF; Central Córdoba OF (CL); Independiente OF (la vuelta contra la U. de Chile del 21-08-2025 figura "Canceled" en ESPN, con el marcador 1-1); Defensa y Unión G |
| 2026 | **Boca CAMPEÓN** (CL, entró en los play-offs); River OF (perdió por penales 7-8 con Santa Fe); Tigre OF (vía play-offs); Lanús PO (CL); Racing, Riestra, San Lorenzo y Barracas G |

La tabla de 2025 sale de ESPN; los ganadores de grupo pasaron directo a octavos.

Notas sobre 2025 y 2026:
- En 2026 entraron directamente a los grupos River, Racing, Riestra, San Lorenzo, Tigre y Barracas (https://en.wikipedia.org/wiki/2026_Copa_Sudamericana).
- La resolución disciplinaria de la serie Independiente–U. de Chile de 2025: **NO VERIFICADO**.

### Cruces entre clubes argentinos
Fuera de las fases nacionales de 2002-2016 (lista completa en `en_cs_arg.txt`) también se cruzaron argentinos en:

| Año | Ronda | Cruce y resultado |
|---|---|---|
| 2002 | CF | San Lorenzo–Racing 3-1 / 0-2, 4-3 por penales |
| 2006 | — | Lanús–Vélez y San Lorenzo–Banfield (2ª fase) |
| 2008 | OF | Estudiantes–Arsenal |
| 2008 | SF | Argentinos–Estudiantes, 1-1 / 0-1 |
| 2013 | CF | Lanús–River, 0-0 / 3-1 |
| 2014 | CF | Estudiantes–River |
| 2014 | SF | Boca–River, 0-0 / 0-1 |
| 2015 | SF | River–Huracán, 0-1 / 2-2 |
| 2017 | OF | Atlético Tucumán–Independiente, 1-0 / 0-2 |
| 2018 | OF | Defensa–Banfield, 0-0 / 2-0 |
| 2019 | OF | Colón–Argentinos, 0-1 / 1-0, 4-3 por penales para Colón |
| 2020 | 2ª F | Independiente–Atlético Tucumán |
| 2020 | CF | Lanús–Independiente |
| 2020 | SF | Vélez–Lanús, 0-1 / 3-0 |
| 2020 | Final | Lanús–Defensa |
| 2021 | Grupo A | Rosario Central–San Lorenzo |
| 2025 | OF | Central Córdoba–Lanús, 1-0 / 0-1, 4-2 por penales para Lanús |

Fuente: `espn/arg_matches.txt`.

### Finales con clubes argentinos
El primer equipo nombrado en cada partido es el local.

| Año | Partidos | Resultado |
|---|---|---|
| 2002 | 27-11, Atlético Nacional 0-4 San Lorenzo (Atanasio Girardot, Medellín); 11-12, San Lorenzo 0-0 Nacional (Pedro Bidegain) | San Lorenzo campeón |
| 2003 | 10-12, River 3-3 Cienciano (Monumental); 19-12, Cienciano 1-0 River (Estadio de la UNSA, Arequipa) | River pierde |
| 2004 | 8-12, Bolívar 1-0 Boca (Hernando Siles, La Paz); 17-12, Boca 2-0 Bolívar (Bombonera) | Boca campeón |
| 2005 | 7-12, Pumas 1-1 Boca (Olímpico Universitario); 19-12, Boca 1-1 Pumas (Bombonera) | Boca gana 4-3 por penales (es.wiki; ESPN no trae los penales) |
| 2007 | 1-12, América 2-3 Arsenal (Azteca); 6-12, Arsenal 1-2 América (Presidente Perón) | Arsenal gana por gol de visitante |
| 2008 | 27-11, Estudiantes 0-1 Internacional (Ciudad de La Plata); 4-12, Internacional 1-1 Estudiantes (Beira-Rio) | Estudiantes pierde; 2-1 global en la prórroga |
| 2010 | 2-12, Goiás 2-0 Independiente (Serra Dourada); 9-12, Independiente 3-1 Goiás (Libertadores de América) | Independiente gana 5-3 por penales |
| 2012 | 5-12, Tigre 0-0 São Paulo (Bombonera); 12-12, São Paulo 2-0 Tigre (Morumbí) | Tigre pierde; no salió al segundo tiempo de la vuelta (es.wiki) |
| 2013 | 4-12, Ponte Preta 1-1 Lanús (Pacaembu); 11-12, Lanús 2-0 Ponte (Ciudad de Lanús) | Lanús campeón |
| 2014 | 4-12, Atlético Nacional 1-1 River (Atanasio Girardot); 11-12, River 2-0 Nacional (Monumental) | River campeón |
| 2015 | 3-12, Huracán 0-0 Santa Fe (Ducó); 10-12, Santa Fe 0-0 Huracán (El Campín) | Huracán pierde 1-3 por penales |
| 2017 | 6-12, Independiente 2-1 Flamengo (Libertadores de América); 13-12, Flamengo 1-1 Independiente (Maracanã) | Independiente campeón |
| 2019 | 9-11, Independiente del Valle 3-1 Colón (La Nueva Olla, Asunción) | Colón pierde; final única |
| 2020 | 23-01-2021, Lanús 0-3 Defensa y Justicia (Mario Alberto Kempes, Córdoba) | Defensa campeón |
| 2024 | 23-11, Racing 3-1 Cruzeiro (La Nueva Olla, Asunción) | Racing campeón |
| 2025 | 22-11, Lanús 0-0 Atlético Mineiro (Defensores del Chaco, Asunción) | Lanús gana 5-4 por penales |
| 2026 | 21-11, Atlético Mineiro 0-2 Boca (Metropolitano Roberto Meléndez, Barranquilla) | **Boca campeón** (goles de Ascacíbar y Merentiel, es.wiki) |

Fuentes de las finales:
- 2002-2004: en.wiki y RSSSF (por ejemplo https://www.rsssf.org/sacups/sudamcup03.html).
- 2005-2026: ESPN.
- Tabla "Historial" de https://es.wikipedia.org/wiki/Copa_Sudamericana.

Sobre lo que mencionaste:
- Independiente ganó en 2010 y 2017, no en 2010 "y" otra final perdida.
- Lanús jugó tres finales: 2013 (ganó), 2020 (perdió) y 2025 (ganó).
- Los argentinos que perdieron finales son River 2003, Estudiantes 2008, Tigre 2012, Huracán 2015, Colón 2019 y Lanús 2020.

---

## 2. Copa Conmebol (1992-1999)

- **Nombre:** "Copa Conmebol" (también "Copa CONMEBOL"). No encontré nombre de patrocinador: **NO VERIFICADO**.
- **Formato:** 16 equipos en eliminación directa a ida y vuelta (https://es.wikipedia.org/wiki/Copa_Conmebol).
  - Las finales se definían **por puntos**, luego por diferencia de goles y luego por penales (https://en.wikipedia.org/wiki/List_of_Copa_CONMEBOL_finals).
  - Ninguna final fue en sede neutral.
  - Si se aplicaba el gol de visitante: **NO VERIFICADO**.
- **Partidos:** en las páginas de RSSSF (https://www.rsssf.org/sacups/conmebol92.html … conmebol99.html) cada línea va "local de ida – rival, ida, vuelta, global, penales". Los rangos de fechas son por ronda.

| Año | Clubes argentinos y resultados |
|---|---|
| 1992 | Vélez 0-0 / 0-2 Deportivo Español (1ª ronda). **Español:** CF contra Olimpia, 0-0 / 0-0, perdió 3-4 por penales. **Gimnasia LP:** 1ª ronda O'Higgins 0-0 / 2-0; CF Peñarol 0-0 / 3-1; **SF** Olimpia 0-0 / 0-0, perdió 0-3 por penales. |
| 1993 | Huracán quedó afuera con Peñarol (1-2 global). Deportivo Español quedó afuera con Luqueño (2-3). **San Lorenzo:** Danubio 0-0 / 2-0; CF Luqueño 0-3 / 4-1, ganó 4-2 por penales; **SF** Peñarol 0-1 / 2-1, perdió 2-4 por penales. |
| 1994 | Lanús–San Lorenzo 1-1 / 2-2, San Lorenzo ganó 4-2 por penales. Huracán quedó afuera con Cerro Corá (3-5). San Lorenzo cayó en CF con la U. de Chile (2-3). |
| 1995 | Gimnasia LP quedó afuera con Sud América (1-4). **Rosario Central CAMPEÓN:** Defensor 3-1 / 2-1; Cobreloa 2-0 / 3-1; Colegiales 2-0 / 3-1. **Final:** 12-12, Atlético Mineiro 4-0 Central (Mineirão); 19-12, Central 4-0 Atlético Mineiro (Gigante de Arroyito); Central ganó 4-3 por penales. |
| 1996 | **Lanús CAMPEÓN:** Bolívar 0-1 / 4-1; Guaraní 2-0 / 6-2; **SF contra Rosario Central** 3-0 / 3-1. **Final:** 20-11, Lanús 2-0 Santa Fe (La Fortaleza); 4-12, Santa Fe 1-0 Lanús (El Campín). Rosario Central llegó a SF: Cobreloa 2-3 / 4-1; River (URU) 4-0 / 0-0. |
| 1997 | **Lanús FINAL (perdió):** Real Santa Cruz 1-1 / 5-0; Vitória 0-1 / 3-1; **SF contra Colón** 2-0 / 1-1. **Final:** 6-11, Lanús 1-4 Atlético Mineiro (La Fortaleza); 17-12, Atlético Mineiro 1-1 Lanús (Mineirão). Colón: U. de Chile, ganó 3-2 por penales; CF contra Danubio, ganó 3-2 por penales. |
| 1998 | Gimnasia LP quedó afuera con Wilstermann (penales 2-4). **Rosario Central FINAL (perdió):** Audax 2-0 / 0-1; Huracán Buceo 3-2 / 2-0; SF Atlético Mineiro 1-1 / 1-0. **Final:** 7-10, Santos 1-0 Central (Vila Belmiro); 21-10, Central 0-0 Santos (Arroyito). |
| 1999 | **Talleres CAMPEÓN:** Independiente Petrolero 1-4 / 3-0, ganó 5-4 por penales; Paraná 1-0 / 0-1, ganó 3-1 por penales; Deportes Concepción 2-1 / 1-1. **Final:** 1-12, CSA 4-2 Talleres (Rei Pelé, Maceió); 8-12, Talleres 3-0 CSA (Chateau Carreras); a la par en puntos, Talleres ganó 5-4 en el global. Rosario Central tuvo bye en 1ª ronda y cayó en CF con Deportes Concepción (3-4). |

Estadios de las finales: https://en.wikipedia.org/wiki/List_of_Copa_CONMEBOL_finals. Fechas de las finales: RSSSF de cada año.

Dos avisos:
- En el wikitexto de en.wiki, el orden de los equipos en `TwoLegResult` no indica quién ganó. Para los ganadores me guié por RSSSF.
- Las fechas exactas de las rondas previas a la final: **NO VERIFICADO**. RSSSF solo da rangos por ronda.

---

## 3. Supercopa Libertadores / Supercopa Sudamericana (1988-1997)

- **Nombres:** "Supercopa Libertadores", "Supercopa Sudamericana", "Supercopa João Havelange" (este último es un homenaje, no un patrocinio). En.wiki usa "Supercopa Sudamericana João Havelange" desde 1994 (https://en.wikipedia.org/wiki/Supercopa_Libertadores).
- **Participantes:** solo excampeones de la Libertadores. En 1997 se sumó Vasco por el título de 1948.
- **Formato:** ida y vuelta, desempate por puntos, luego diferencia de gol, luego gol de visitante y por último penales (https://es.wikipedia.org/wiki/Supercopa_Sudamericana_1988). Ninguna final en sede neutral.
  - 1995: un grupo de 3 en la primera fase (Boca, Olimpia y São Paulo).
  - 1996: grupo de 3 en octavos (Boca, Racing y Argentinos).
  - 1997: fase preliminar y cuatro grupos de 4.
- **Fuente de los partidos:** https://www.rsssf.org/sacups/supcopa88.html … supcopa97.html. Las de 1996 y 1997 traen fecha de cada partido.

Clubes argentinos y finales:

| Año | Clubes argentinos | Final |
|---|---|---|
| 1988 | Independiente, Racing, Boca, Estudiantes, Argentinos, River. SF Racing–River 2-1 / 1-1. | **Racing campeón** contra Cruzeiro: 13-06, 2-1 (Cilindro); 18-06, 1-1 (Mineirão). Fechas según RSSSF (https://www.rsssf.org/sacups/supcopa88det.html); en.wiki dice julio por error. |
| 1989 | Argentinos, Estudiantes, Independiente, River, Racing, Boca. SF Independiente–Argentinos. | **Boca campeón** contra Independiente: 0-0 (Bombonera) y 0-0 (Doble Visera), 5-3 por penales; 22 y 29 de noviembre. |
| 1990 | Independiente, Racing, Argentinos, River, Estudiantes (SF, perdió por penales con Nacional), Boca (CF). | Final Nacional–Olimpia, sin argentinos. |
| 1991 | River (finalista), Racing, Argentinos, Estudiantes, Boca, Independiente (CF). | River perdió con Cruzeiro: 13-11, River 2-0 (Monumental); 20-11, Cruzeiro 3-0 (Mineirão). Fuente: https://www.rsssf.org/sacups/supcopa91full.html |
| 1992 | Boca–Estudiantes, Argentinos–River y Racing–Independiente en 1ª ronda. Racing finalista. | Racing perdió con Cruzeiro: 18-11, Cruzeiro 4-0 (Mineirão); 25-11, Racing 1-0 (Cilindro). |
| 1993 | Racing, River, Argentinos, Estudiantes (CF), Boca, Independiente. | Final Flamengo–São Paulo, sin argentinos. |
| 1994 | Estudiantes, Independiente, Racing, Argentinos, River, Boca. CF River–Boca, ganó Boca por penales. | **Independiente campeón** contra Boca: 2-11, 1-1 (Bombonera); 9-11, 1-0 (Doble Visera). La lista de finales de en.wiki dice 2-1 en la vuelta; RSSSF y la página de la edición dicen 1-0. |
| 1995 | Boca (eliminado en grupo), Independiente, Argentinos, Racing, River, Vélez, Estudiantes. SF Independiente–River, 4-1 por penales. | **Independiente campeón** contra Flamengo: 29-11, 2-0 (Avellaneda); 6-12, 0-1 (Maracanã). Fuente: https://www.rsssf.org/sacups/supcopa95full.html |
| 1996 | Boca, Racing, Argentinos, Independiente, River, Estudiantes, Vélez. | **Vélez campeón** contra Cruzeiro: 20-11, 1-0 (Mineirão); 4-12, 2-0 (Amalfitani). |
| 1997 | Grupos: Independiente, Boca, Vélez, Racing, Estudiantes; River ganó su grupo. | **River campeón** contra São Paulo: 4-12, 0-0 (Morumbí); 17-12, 2-1 (Monumental). |

Estadios de las finales: https://en.wikipedia.org/wiki/List_of_Supercopa_Libertadores_finals.

---

## 4. Copa Mercosur (1998-2001)

- **Nombre:** "Copa Mercosur" ("Copa Mercosul" en portugués). Se organizó con la empresa Teledeportes (https://es.wikipedia.org/wiki/Copa_Mercosur). Nombre de patrocinador: **NO VERIFICADO**.
- **Participantes:** 20 invitados (Brasil 7, Argentina 6, Chile 3, Paraguay 2, Uruguay 2).
- **Formato:**
  - 5 grupos de 4, todos contra todos a ida y vuelta.
  - Pasaban a cuartos los primeros y los tres mejores segundos.
  - Eliminatorias a ida y vuelta, con penales si había empate en goles.
  - **Finales por puntos, con tercer partido de desempate** (es.wiki "Formato"). Hubo desempate en 1998 y 2000; en 2001 se definió por penales.
- **Argentinos por año:**
  - 1998 y 1999: Boca, River, Vélez, Racing, Independiente, San Lorenzo.
  - 2000: Rosario Central reemplaza a Racing.
  - 2001: Talleres reemplaza a Central.
- **Partidos de grupo con fecha:** https://www.rsssf.org/sacups/mercosur98.html, mercosur99.html, mercosur00.html, mercosur01.html.

| Año | Resultados de los argentinos |
|---|---|
| 1998 | Grupos: Racing 1º; Vélez 1º; River 1º; San Lorenzo 2º; Boca 2º; Independiente 3º. CF: Palmeiras–Boca 3-1 / 1-1; River–Cruzeiro 1-2 / 0-2; Vélez–Olimpia 3-4 / 1-2; San Lorenzo–Racing 0-0 / 1-1, San Lorenzo ganó 2-0 por penales. SF: Cruzeiro–San Lorenzo 1-0 / 1-1. |
| 1999 | Independiente y San Lorenzo 1º de grupo; Boca 2º; River 3º; Vélez y Racing 4º. CF: Independiente–Flamengo 1-1 / 0-4; San Lorenzo–Corinthians 2-1 / 2-1. SF: San Lorenzo–Palmeiras 1-0 / 0-3. |
| 2000 | River, Rosario Central y Boca 1º de grupo; Vélez e Independiente 3º; San Lorenzo 4º. CF: Flamengo–River 1-2 / 3-4; Vasco–Rosario Central 1-0 / 0-1, Vasco ganó 5-4 por penales; Atlético Mineiro–Boca 2-0 / 2-2. SF: River–Vasco 1-4 / 0-1. |
| 2001 | Talleres 1º de grupo; San Lorenzo, Independiente, Vélez y River 2º; Boca 4º. CF: San Lorenzo–Cerro Porteño 4-2 / 2-1; Independiente–Flamengo 0-0 / 0-4; Grêmio–Talleres 0-0 / 2-0. SF: Corinthians–San Lorenzo 2-1 / 1-4 (22-11 en el Maracanã y 28-11 en el Bidegain, según es.wiki). **Final: San Lorenzo CAMPEÓN.** 12-12-2001, Flamengo 0-0 San Lorenzo (Maracanã); 24-01-2002, San Lorenzo 1-1 Flamengo (Bidegain), San Lorenzo ganó 4-3 por penales. La vuelta se postergó por la crisis social argentina. |

Fuentes de la final de 2001: https://es.wikipedia.org/wiki/Copa_Mercosur_2001 y RSSSF mercosur01. Las demás finales (1998 Palmeiras–Cruzeiro, 1999 Flamengo–Palmeiras, 2000 Vasco–Palmeiras) no tuvieron argentinos.

---

## 5. Copa Merconorte (1998-2001)

**Confirmado: ningún club argentino.** Era la copa paralela para Colombia, Ecuador, Perú, Venezuela y Bolivia, más invitados de México, EE. UU. y Costa Rica. Los clubes argentinos jugaban la Mercosur.

Fuentes: https://es.wikipedia.org/wiki/Copa_Merconorte (líneas sobre los países participantes) y https://www.rsssf.org/sacups/merconorte98.html … merconorte01.html. Busqué clubes argentinos en esas páginas y no apareció ninguno.

---

## 6. Copa Master de Supercopa, Copa Master de Conmebol y Copa de Oro

**Copa Master de Supercopa** (https://es.wikipedia.org/wiki/Copa_Máster_de_Supercopa, https://en.wikipedia.org/wiki/Copa_Master_de_Supercopa):
- **1992:** campeones de la Supercopa 1988-91, en cancha de Vélez (Buenos Aires), del 27 al 31 de mayo (https://www.rsssf.org/sacups/sasupmas92.html).
  - SF 27-05: Boca 1-0 Olimpia.
  - SF 29-05: Racing 1-1 Cruzeiro, perdió 1-3 por penales.
  - Tercer puesto 31-05: Olimpia 2-1 Racing.
  - **Final 31-05: Boca 2-1 Cruzeiro, Boca campeón.**
- **Edición "1994", jugada en 1995:** Olimpia–Cruzeiro, sin argentinos. Discrepancia en la ida: 9-03-1995 según RSSSF (https://www.rsssf.org/sacups/sasupmas94.html) y 3-03 según en.wiki.
- Edición de 1998 en Avellaneda: cancelada.

**Copa Master de Conmebol 1996**, en Cuiabá (https://www.rsssf.org/sacups/mastconmebol96.html):
- SF 9-02-1996: Atlético Mineiro 0-0 Rosario Central; Central perdió 9-10 por penales.
- Final: São Paulo 3-0 Atlético Mineiro.

**Copa de Oro / Copa de Oro Nicolás Leoz** (https://es.wikipedia.org/wiki/Copa_de_Oro_Nicolás_Leoz):
- **1993** (https://www.rsssf.org/sacups/oro93.html):
  - SF 7-07: Boca 1-0 São Paulo (Bombonera).
  - SF 10-07: São Paulo 1-1 Boca (Pacaembú), gol de oro de S. Martínez en el minuto 91.
  - **Final:** 14-07, Atlético Mineiro 0-0 Boca (Mineirão); 22-07, Boca 1-0 Atlético Mineiro (Bombonera, gol de Mac Allister). **Boca campeón.**
- **1994:** no se jugó.
- **1995:** Cruzeiro–São Paulo, sin argentinos. Vélez e Independiente declinaron (en.wiki Copa de Oro). Discrepancia en el estadio de la vuelta: Pacaembú según RSSSF, Morumbí según en.wiki.
- **1996**, en Manaus (https://www.rsssf.org/sacups/oro96.html): SF 13-08, Flamengo 2-1 Rosario Central.

---

## 7. Datos para revisar
- La final de la Supercopa 1988 se jugó en junio (RSSSF y es.wiki), no en julio como dice en.wiki.
- La vuelta de la final de la Supercopa 1994 fue 1-0 (RSSSF y la página de la edición), no 2-1.
- openfootball etiqueta mal al River Plate argentino como "URU" en 2013 y 2014.
- ESPN no trae los penales de la final de 2005 (4-3 para Boca según es.wiki).
- No confirmé el patrocinador de 2002 ni el de la Mercosur.

Nada de esto salió de la memoria del usuario, que estaba vacía.
