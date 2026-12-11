# Clubes argentinos en la Copa Libertadores 1990–2007: informe por edición

Tengo las 18 ediciones verificadas en RSSSF (todos los partidos, también los de grupos, con fecha). Crucé las eliminatorias con es.wikipedia, que da fecha y estadio de cada partido de ida y vuelta, y con yorobot/cache.wfb.txt. No modifiqué el repositorio futbrain.

## Fuentes y descargas

**URLs por edición** (YY = dos dígitos, YYYY = cuatro):
- **RSSSF:** `https://www.rsssf.org/sacups/copaYY.html`, por ejemplo copa94.html.
  - El índice es `https://www.rsssf.org/sacups/copalib.html`.
  - Ojo: `copa1990.html` devuelve 404. El formato correcto es `copa90.html`.
- **es.wikipedia:** `https://es.wikipedia.org/wiki/Copa_Libertadores_YYYY`, con el texto crudo en `?action=raw`. Hice 18 peticiones con 3 s de pausa y no hubo ningún 429.
- **en.wikipedia:** `https://en.wikipedia.org/wiki/YYYY_Copa_Libertadores`. Solo comprobé 1990, 1997, 1998, 2007, 2008 y 2013. Para los demás años el patrón es el mismo, pero queda NO VERIFICADO.

**Archivos guardados** en `/tmp/claude-0/s/477615853797/scratchpad/lib1990/`:
- `rsssf/copa90.html` a `rsssf/copa07.html`, más una versión en texto (`.txt`) de cada una.
- `eswiki/es1990.txt` a `eswiki/es2007.txt`.
- `enwiki/*.txt`.
- `wfb/`: clon parcial de yorobot.
- Extractos:
  - `/tmp/claude-0/s/477615853797/scratchpad/lib1990/arg_matches_rsssf.txt`: todos los partidos argentinos según RSSSF.
  - `/tmp/claude-0/s/477615853797/scratchpad/lib1990/ko_eswiki.txt`: eliminatorias con fecha y estadio.
  - `/tmp/claude-0/s/477615853797/scratchpad/lib1990/groups_compact.txt`: grupos en formato compacto. A este archivo le faltan 4 partidos por un fallo del parser; abajo están añadidos a mano.

**Cómo lee RSSSF las eliminatorias:** el equipo nombrado primero es local en la ida, y los dos resultados se dan desde su punto de vista. En las tablas de abajo ya están convertidos a formato local–visita.

## Nombres por fuente y patrocinador

- **Por fuente:**
  - RSSSF: título "Copa Libertadores YYYY" y encabezado "Copa Libertadores de América YYYY".
  - es.wikipedia: "Copa Libertadores YYYY".
  - en.wikipedia: "YYYY Copa Libertadores".
- **Copa Toyota Libertadores:**
  - es.wikipedia dice "denominada por motivos comerciales Copa Toyota Libertadores YYYY" en todas las ediciones de 1998 a 2007. En 1990–1997 no aparece.
  - Según en.wikipedia (artículo "Copa_Libertadores", sección Sponsorship), Toyota firmó con la CONMEBOL en 1997 por diez años. Es decir, el contrato es de 1997, pero es.wikipedia solo usa el nombre desde 1998. Que la edición 1997 llevara ya el nombre comercial queda NO VERIFICADO.
  - La página en inglés de 2007 dice "2007 Copa Toyota Libertadores de América".
- **Copa Santander Libertadores:** 2008–2012. Contrato de cinco años firmado en 2008; la página en inglés de 2008 dice "2008 Copa Santander Libertadores de América".
- **Copa Bridgestone Libertadores:** 2013–2017.

## Formato general (es.wikipedia, sección "Formato" de cada edición)

**1990–1999:**
- El campeón vigente entraba directo a octavos.
- 20 equipos en 5 grupos de 4, armados por país: los dos clubes de una misma federación caían en el mismo grupo, con dos países por grupo.
- Pasaban los 3 primeros de cada grupo; con el campeón suman 16 en octavos.
- Excepciones:
  - **1990:** los clubes colombianos se retiraron, así que el grupo argentino quedó con solo 2 equipos y los dos pasaron.
  - **1992:** el campeón Colo-Colo jugó la fase de grupos, y el grupo de Argentina y Chile tuvo 5 equipos (pasaron 4).
  - **1998–1999:** hubo una ronda previa de México y Venezuela.

**2000–2003:**
- 32 equipos en 8 grupos de 4, sin agrupar por país.
- El campeón vigente ya no entra directo.
- Pasan los 2 primeros de cada grupo a octavos.
- Argentina tiene 4 cupos, más el campeón si es argentino.

**2004:**
- 9 grupos de 4.
- Pasan los primeros y los 5 mejores segundos.
- Los otros 4 segundos jugaron un repechaje a partido único.

**2005–2007:**
- Hay una primera fase de 6 llaves de ida y vuelta. Uno de los clubes argentinos jugó esa fase previa: Quilmes en 2005, River en 2006 y Vélez en 2007.
- Después, 8 grupos de 4; pasan los 2 primeros.
- Argentina tiene 5 cupos.

**Reglas de las eliminatorias:**
- Todas las eliminatorias y todas las finales fueron a ida y vuelta.
- Gol de visitante: según es.wikipedia (2005), "desde esta edición en adelante, rigió la regla del gol de visitante"; antes solo se había usado en 1988. Lo confirma RSSSF: llaves empatadas en el global se definían por penales antes de 2005 (por ejemplo Colón–Olimpia 1998 terminó 3-3 y fue a penales), y desde 2005 aparecen llaves resueltas por goles de visitante (marcadas "*").
- El gol de visitante en la final queda NO VERIFICADO.
- Si no había gol de visitante o este no desempataba, se iba directo a penales.
- Que no hubiera alargue queda NO VERIFICADO: wfb etiqueta "a.e.t." incluso partidos sin tiempo extra, así que no es fiable en ese punto.

## Ediciones

En cada edición, primero los clubes y la instancia a la que llegaron, después los grupos y después las eliminatorias. Si no se indica otra cosa, las fechas y estadios de las eliminatorias vienen de es.wikipedia y los resultados coinciden con RSSSF.

### 1990

Fuentes: RSSSF copa90 · es Copa_Libertadores_1990 · en 1990_Copa_Libertadores

**Clubes:**
- River Plate: semifinal.
- Independiente: cuartos de final.

**Grupo 2** (Argentina y Colombia; los colombianos se retiraron):
- 25/03 River 0-0 Independiente
- 01/04 Independiente 1-0 River

**Octavos:**

| Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|
| 04/08 | Pepeganga | 0-6 | Independiente | Pueblo Nuevo, San Cristóbal | – |
| 15/08 | Independiente | 3-0 | Pepeganga | La Doble Visera | – |
| 05/08 | Defensor Sporting | 1-2 | River | Centenario | – |
| 12/08 | River | 2-1 | Defensor Sporting | Monumental | – |

**Cuartos:**

| Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|
| 22/08 | River | 2-0 | Independiente | Monumental | – |
| 29/08 | Independiente | 1-1 | River | Doble Visera | – |

**Semifinal:**

| Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|
| 05/09 | River | 1-0 | Barcelona | Monumental | – |
| 12/09 | Barcelona | 1-0 | River | Monumental de Guayaquil | Barcelona 4-3 |

### 1991

Fuentes: RSSSF copa91 · es Copa_Libertadores_1991

**Clubes:**
- Boca Juniors: semifinal.
- River Plate: fase de grupos, 4.º.

**Grupo 1** (Argentina y Bolivia):
- 27/02 Boca 4-3 River
- 05/03 Bolívar 4-1 River
- 08/03 Oriente Petrolero 1-1 River
- 12/03 Bolívar 2-0 Boca
- 15/03 Oriente 1-0 Boca
- 20/03 River 0-2 Boca
- 26/03 River 2-0 Bolívar
- 29/03 Boca 0-0 Bolívar
- 02/04 River 3-1 Oriente
- 05/04 Boca 0-0 Oriente

**Eliminatorias (Boca):**

| Instancia | Fecha | Local | Resultado | Visita | Estadio |
|---|---|---|---|---|---|
| Octavos | 17/04 | Boca | 3-1 | Corinthians | Bombonera |
| Octavos | 24/04 | Corinthians | 1-1 | Boca | Morumbi |
| Cuartos | 01/05 | Flamengo | 2-1 | Boca | Maracaná |
| Cuartos | 08/05 | Boca | 3-0 | Flamengo | Bombonera |
| Semifinal | 16/05 | Boca | 1-0 | Colo-Colo | Bombonera |
| Semifinal | 22/05 | Colo-Colo | 3-1 | Boca | Monumental, Santiago |

Fecha de la ida de semifinal: es.wikipedia dice 16/05; el encabezado de RSSSF dice "May 17 & 22".

### 1992

Fuentes: RSSSF copa92 · es Copa_Libertadores_1992

**Clubes:**
- Newell's Old Boys: final perdida.
- San Lorenzo: cuartos de final.

**Grupo 1** (Argentina y Chile, 5 equipos):
- 26/02 Newell's 0-6 San Lorenzo
- 03/03 San Lorenzo 1-0 Colo Colo
- 03/03 Newell's 3-0 Coquimbo
- 06/03 San Lorenzo 3-0 Coquimbo
- 06/03 Newell's 3-1 Colo Colo
- 09/03 Universidad Católica 1-1 Newell's
- 13/03 Universidad Católica 4-0 San Lorenzo
- 25/03 San Lorenzo 0-1 Newell's
- 31/03 Coquimbo 1-2 Newell's
- 31/03 Colo Colo 1-0 San Lorenzo
- 03/04 Coquimbo 0-1 San Lorenzo
- 03/04 Colo Colo 1-1 Newell's
- 07/04 San Lorenzo 2-2 Universidad Católica
- 10/04 Newell's 0-0 Universidad Católica

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 29/04 | San Lorenzo | 2-0 | Valdez | Ricardo Etcheverri | – |
| Octavos | 05/05 | Valdez | 2-0 | San Lorenzo | Modelo, Guayaquil | San Lorenzo 6-5 |
| Octavos | 29/04 | Defensor Sporting | 1-1 | Newell's | Centenario | – |
| Octavos | 06/05 | Newell's | 1-0 | Defensor Sporting | Coloso del Parque | – |
| Cuartos | 13/05 | Newell's | 4-0 | San Lorenzo | Coloso del Parque | – |
| Cuartos | 20/05 | San Lorenzo | 1-1 | Newell's | Etcheverri | – |
| Semifinal | 27/05 | Newell's | 1-1 | América de Cali | Coloso del Parque | – |
| Semifinal | 03/06 | América de Cali | 1-1 | Newell's | Pascual Guerrero | Newell's 11-10 |
| Final | 10/06 | Newell's | 1-0 | São Paulo | Gigante de Arroyito | – |
| Final | 17/06 | São Paulo | 1-0 | Newell's | Morumbi | São Paulo 3-2 |

### 1993

Fuentes: RSSSF copa93 · es Copa_Libertadores_1993

**Clubes:**
- Newell's Old Boys: octavos.
- River Plate: fase de grupos, 4.º.

**Grupo 5** (Argentina y Paraguay):
- 07/02 River 0-1 Newell's
- 12/02 Cerro Porteño 0-0 Newell's
- 16/02 Olimpia 1-1 Newell's
- 23/02 Cerro Porteño 2-1 River
- 26/02 Olimpia 1-1 River
- 10/03 Newell's 0-0 River
- 16/03 River 1-1 Cerro Porteño
- 19/03 Newell's 1-2 Cerro Porteño
- 23/03 Newell's 1-1 Olimpia
- 26/03 River 1-0 Olimpia

**Octavos:**

| Fecha | Local | Resultado | Visita | Estadio |
|---|---|---|---|---|
| 07/04 | Newell's | 2-0 | São Paulo | Coloso del Parque |
| 14/04 | São Paulo | 4-0 | Newell's | Morumbi |

### 1994

Fuentes: RSSSF copa94 · es Copa_Libertadores_1994

**Clubes:**
- Vélez Sarsfield: campeón.
- Boca Juniors: fase de grupos, 4.º.

**Grupo 2** (Argentina y Brasil):
- 13/02 Vélez 1-1 Boca
- 09/03 Palmeiras 6-1 Boca
- 09/03 Cruzeiro 1-1 Vélez
- 16/03 Boca 1-2 Cruzeiro
- 17/03 Vélez 1-0 Palmeiras
- 23/03 Boca 1-2 Vélez
- 30/03 Boca 2-1 Palmeiras
- 31/03 Vélez 2-0 Cruzeiro
- 06/04 Cruzeiro 2-1 Boca
- 07/04 Palmeiras 4-1 Vélez

**Eliminatorias (Vélez):**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 21/04 | Defensor Sporting | 1-1 | Vélez | Centenario | – |
| Octavos | 27/04 | Vélez | 0-0 | Defensor Sporting | José Amalfitani | ver nota |
| Cuartos | 27/07 | Minervén | 0-0 | Vélez | Cachamay | – |
| Cuartos | 03/08 | Vélez | 2-0 | Minervén | Amalfitani | – |
| Semifinal | 10/08 | Junior | 2-1 | Vélez | Metropolitano | – |
| Semifinal | 17/08 | Vélez | 2-1 | Junior | Amalfitani | Vélez 5-4 |
| Final | 24/08 | Vélez | 1-0 | São Paulo | José Amalfitani | – |
| Final | 31/08 | São Paulo | 1-0 | Vélez | Morumbi | Vélez 5-3 |

**Discrepancia en los penales de octavos contra Defensor:** RSSSF y wfb dan Vélez 4-2; es.wikipedia da 4:3. El dato queda dudoso.

### 1995

Fuentes: RSSSF copa95 · es Copa_Libertadores_1995

**Clubes:**
- River Plate: semifinal.
- Vélez Sarsfield: entró directo a octavos como campeón vigente; cuartos de final.
- Independiente: octavos.

**Grupo 1** (Argentina y Uruguay):
- 19/02 Independiente 1-1 River
- 22/02 Peñarol 1-2 Independiente
- 23/02 Cerro 0-1 River
- 08/03 Peñarol 1-1 River
- 09/03 Cerro 1-0 Independiente
- 29/03 River 2-0 Independiente
- 13/04 River 5-0 Cerro
- 14/04 Independiente 0-1 Peñarol
- 19/04 River 1-1 Peñarol
- 20/04 Independiente 2-1 Cerro

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 26/04 | Independiente | 0-3 | Vélez | Doble Visera | – |
| Octavos | 03/05 | Vélez | 2-2 | Independiente | Amalfitani | – |
| Octavos | 27/04 | Universidad Católica | 2-1 | River | San Carlos de Apoquindo | – |
| Octavos | 03/05 | River | 3-1 | Universidad Católica | Monumental | – |
| Cuartos | 26/07 | River | 1-1 | Vélez | Monumental | – |
| Cuartos | 02/08 | Vélez | 0-0 | River | Amalfitani | River 5-3 |
| Semifinal | 09/08 | Atlético Nacional | 1-0 | River | Atanasio Girardot | – |
| Semifinal | 16/08 | River | 1-0 | Atlético Nacional | Monumental | Nacional 8-7 |

### 1996

Fuentes: RSSSF copa96 · es Copa_Libertadores_1996

**Clubes:**
- River Plate: campeón.
- San Lorenzo: cuartos de final.

**Grupo 5** (Argentina y Venezuela):
- 13/03 San Lorenzo 1-1 River
- 18/03 Minervén 2-2 San Lorenzo
- 22/03 Caracas 1-1 San Lorenzo
- 25/03 Minervén 1-2 River
- 29/03 Caracas 1-4 River
- 03/04 River 0-0 San Lorenzo
- 09/04 San Lorenzo 4-0 Minervén
- 12/04 River 5-0 Minervén
- 16/04 San Lorenzo 5-1 Caracas
- 19/04 River 2-0 Caracas

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio |
|---|---|---|---|---|---|
| Octavos | 01/05 | Sporting Cristal | 2-1 | River | Nacional de Lima |
| Octavos | 08/05 | River | 5-2 | Sporting Cristal | Monumental |
| Octavos | 02/05 | San Lorenzo | 3-2 | Peñarol | Pedro Bidegain |
| Octavos | 08/05 | Peñarol | 1-5 | San Lorenzo | Centenario |
| Cuartos | 15/05 | San Lorenzo | 1-2 | River | Bidegain |
| Cuartos | 22/05 | River | 1-1 | San Lorenzo | Monumental |
| Semifinal | 05/06 | Universidad de Chile | 2-2 | River | Nacional de Santiago |
| Semifinal | 12/06 | River | 1-0 | Universidad de Chile | Monumental |
| Final | 19/06 | América de Cali | 1-0 | River | Pascual Guerrero |
| Final | 26/06 | River | 2-0 | América de Cali | Monumental |

### 1997

Fuentes: RSSSF copa97 · es Copa_Libertadores_1997

**Clubes:**
- Racing Club: semifinal.
- Vélez Sarsfield: octavos.
- River Plate: entró directo a octavos como campeón vigente; octavos.

**Grupo 2** (Argentina y Ecuador):
- 19/02 Racing 1-2 Vélez
- 26/02 El Nacional 1-0 Vélez
- 27/02 Emelec 2-2 Racing
- 02/03 El Nacional 2-0 Racing
- 02/03 Emelec 2-3 Vélez
- 12/03 Vélez 1-0 Racing
- 18/03 Vélez 3-0 El Nacional
- 21/03 Racing 2-0 El Nacional
- 05/04 Vélez 1-1 Emelec
- 08/04 Racing 2-0 Emelec

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 23/04 (RSSSF) | Racing | 3-3 | River | NO VERIFICADO | – |
| Octavos | 07/05 | River | 1-1 | Racing | Monumental | Racing 5-3 |
| Octavos | 23/04 | Sporting Cristal | 0-0 | Vélez | Nacional de Lima | – |
| Octavos | 08/05 | Vélez | 0-1 | Sporting Cristal | Amalfitani | – |
| Cuartos | 21/05 | Peñarol | 1-0 | Racing | Centenario | – |
| Cuartos | 28/05 | Racing | 1-0 | Peñarol | Presidente Perón | Racing 3-2 |
| Semifinal | 23/07 | Racing | 3-2 | Sporting Cristal | Presidente Perón | – |
| Semifinal | 30/07 | Sporting Cristal | 4-1 | Racing | Nacional de Lima | – |

La ida Racing–River no aparece en es.wikipedia; la fecha y el resultado son de RSSSF.

### 1998

Fuentes: RSSSF copa98 · es Copa_Libertadores_1998

**Clubes:**
- River Plate: semifinal.
- Colón: cuartos de final.

**Grupo 5** (Argentina y Perú):
- 04/03 Colón 1-2 River
- 11/03 Colón 1-0 Sporting Cristal
- 12/03 Alianza Lima 1-1 River
- 18/03 Colón 1-0 Alianza
- 19/03 Sporting Cristal 2-3 River
- 25/03 River 4-1 Colón
- 01/04 Alianza 1-0 Colón
- 02/04 River 3-1 Sporting Cristal
- 08/04 Sporting Cristal 1-1 Colón
- 09/04 River 2-0 Alianza

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 23/04 | Colón | 3-2 | Olimpia | Brigadier López | – |
| Octavos | 30/04 | Olimpia | 1-0 | Colón | Defensores del Chaco | Colón 2-1 |
| Octavos | 22/04 | América (México) | 1-1 | River | Azteca | – |
| Octavos | 07/05 | River | 1-0 | América (México) | Monumental | – |
| Cuartos | 20/05 | River | 2-1 | Colón | Monumental | – |
| Cuartos | 27/05 | Colón | 1-3 | River | Brigadier López | – |
| Semifinal | 16/07 | Vasco | 1-0 | River | São Januário | – |
| Semifinal | 22/07 | River | 1-1 | Vasco | Monumental | – |

La vuelta River–América (07/05) se postergó desde el 30/04 por falta de árbitro (nota de RSSSF).

### 1999

Fuentes: RSSSF copa99 · es Copa_Libertadores_1999

**Clubes:**
- River Plate: semifinal.
- Vélez Sarsfield: cuartos de final.

**Grupo 2** (Argentina y Colombia):
- 24/02 Vélez 1-1 River
- 02/03 Once Caldas 4-1 River
- 04/03 Deportivo Cali 1-0 River
- 09/03 Once Caldas 0-0 Vélez
- 11/03 Deportivo Cali 1-0 Vélez
- 17/03 River 1-1 Vélez
- 23/03 Vélez 1-0 Once Caldas
- 25/03 River 3-0 Once Caldas
- 06/04 River 2-1 Deportivo Cali
- 08/04 Vélez 3-0 Deportivo Cali

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 14/04 | Universitario | 0-0 | Vélez | Nacional de Lima | – |
| Octavos | 21/04 | Vélez | 4-0 | Universitario | Amalfitani | – |
| Octavos | 14/04 | River | 1-0 | LDU | Monumental | – |
| Octavos | 21/04 | LDU | 1-0 | River | Casa Blanca | River 5-4 |
| Cuartos | 05/05 | River | 2-0 | Vélez | Monumental | – |
| Cuartos | 12/05 | Vélez | 1-0 | River | Amalfitani | – |
| Semifinal | 19/05 | River | 1-0 | Palmeiras | Monumental | – |
| Semifinal | 26/05 | Palmeiras | 3-0 | River | Palestra Itália | – |

Ojo: el "Estudiantes" que aparece en 1999 y 2003 es Estudiantes de Mérida (Venezuela), no el argentino.

### 2000

Fuentes: RSSSF copa00 · es Copa_Libertadores_2000

**Clubes:**
- Boca Juniors: campeón.
- River Plate: cuartos de final.
- Rosario Central: octavos.
- San Lorenzo: fase de grupos, 3.º.

**Grupo 2 (Boca):**
- 23/02 Blooming 1-0 Boca
- 02/03 Boca 2-1 Universidad Católica
- 16/03 Peñarol 0-0 Boca
- 22/03 Boca 6-1 Blooming
- 12/04 Universidad Católica 1-3 Boca
- 19/04 Boca 3-1 Peñarol

**Grupo 4 (River):**
- 23/02 Atlas 1-1 River
- 01/03 River 3-1 Universidad de Chile
- 08/03 Atlético Nacional 1-1 River
- 15/03 River 3-2 Atlas
- 06/04 Universidad de Chile 1-1 River
- 20/04 River 2-3 Atlético Nacional

**Grupo 5 (San Lorenzo):**
- 22/02 San Lorenzo 3-0 Universitario
- 02/03 Junior 3-1 San Lorenzo
- 07/03 San Lorenzo 2-2 Cerro Porteño
- 16/03 Universitario 1-1 San Lorenzo
- 21/03 San Lorenzo 2-0 Junior
- 06/04 Cerro Porteño 3-1 San Lorenzo

**Grupo 6 (Rosario Central):**
- 22/02 Rosario Central 3-1 Sporting Cristal
- 07/03 América de Cali 5-3 Rosario Central (América jugó de local en Bogotá)
- 14/03 Rosario Central 4-2 Colegiales
- 23/03 Sporting Cristal 3-3 Rosario Central
- 04/04 Rosario Central 3-3 América de Cali
- 19/04 Colegiales 3-3 Rosario Central (Colegiales jugó de local en Ciudad del Este)

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 03/05 | Rosario Central | 3-2 | Corinthians | Gigante de Arroyito | – |
| Octavos | 09/05 | Corinthians | 3-2 | Rosario Central | Pacaembú | Corinthians 4-3 |
| Octavos | 03/05 | El Nacional | 0-0 | Boca | Atahualpa | – |
| Octavos | 09/05 | Boca | 5-3 | El Nacional | Bombonera | – |
| Octavos | 04/05 | Cerro Porteño | 0-4 | River | Pablo Rojas | – |
| Octavos | 10/05 | River | 1-0 | Cerro Porteño | Monumental | – |
| Cuartos | 17/05 | River | 2-1 | Boca | Monumental | – |
| Cuartos | 24/05 | Boca | 3-0 | River | Bombonera | – |
| Semifinal | 31/05 | Boca | 4-1 | América (México) | Bombonera | – |
| Semifinal | 07/06 | América (México) | 3-1 | Boca | Azteca | – |
| Final | 14/06 | Boca | 2-2 | Palmeiras | Bombonera | – |
| Final | 21/06 | Palmeiras | 0-0 | Boca | Morumbi | Boca 4-2 |

### 2001

Fuentes: RSSSF copa01 · es Copa_Libertadores_2001

**Clubes:**
- Boca Juniors: campeón (jugó la fase de grupos como campeón vigente).
- Rosario Central: semifinal.
- River Plate: cuartos de final.
- Vélez Sarsfield: fase de grupos, 3.º.
- San Lorenzo: fase de grupos, 3.º.

**Grupo 1 (Rosario Central y Vélez):**
- 06/02 Universitario 0-2 Vélez
- 07/02 Junior 3-1 Rosario Central
- 21/02 Rosario Central 6-0 Universitario
- 22/02 Vélez 2-0 Junior
- 08/03 Rosario Central 2-0 Vélez
- 20/03 Universitario 1-1 Rosario Central
- 22/03 Junior 4-0 Vélez
- 04/04 Rosario Central 1-0 Junior
- 05/04 Vélez 1-0 Universitario
- 19/04 Vélez 0-2 Rosario Central

**Grupo 3 (San Lorenzo):**
- 07/02 Jorge Wilstermann 4-2 San Lorenzo
- 01/03 San Lorenzo 2-1 Deportes Concepción
- 13/03 Nacional 1-0 San Lorenzo
- 03/04 San Lorenzo 2-0 Wilstermann
- 17/04 Concepción 3-2 San Lorenzo
- 03/05 San Lorenzo 1-1 Nacional

**Grupo 5 (River):**
- 22/02 River 5-1 The Strongest
- 28/02 El Nacional 1-0 River
- 06/03 River 4-0 Guaraní
- 05/04 The Strongest 4-1 River
- 18/04 River 2-0 El Nacional
- 03/05 Guaraní 0-1 River

**Grupo 8 (Boca):**
- 21/02 Boca 2-1 Oriente Petrolero
- 28/02 Cobreloa 0-1 Boca
- 07/03 Boca 2-1 Deportivo Cali
- 20/03 Boca 1-0 Cobreloa
- 04/04 Oriente 0-1 Boca
- 02/05 Deportivo Cali 3-0 Boca

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 10/05 | Junior | 2-3 | Boca | Metropolitano | – |
| Octavos | 16/05 | Boca | 1-1 | Junior | Bombonera | – |
| Octavos | 08/05 | Cobreloa | 2-3 | Rosario Central | Municipal de Calama | – |
| Octavos | 15/05 | Rosario Central | 1-1 | Cobreloa | Arroyito | – |
| Octavos | 09/05 | Emelec | 2-0 | River | George Capwell | – |
| Octavos | 17/05 | River | 5-0 | Emelec | Monumental | – |
| Cuartos | 23/05 | Vasco | 0-1 | Boca | São Januário | – |
| Cuartos | 30/05 | Boca | 3-0 | Vasco | Bombonera | – |
| Cuartos | 22/05 | Rosario Central | 1-0 | América de Cali | Arroyito | – |
| Cuartos | 29/05 | América de Cali | 3-2 | Rosario Central | Pascual Guerrero | Rosario Central 4-3 |
| Cuartos | 23/05 | River | 0-0 | Cruz Azul | Monumental | – |
| Cuartos | 29/05 | Cruz Azul | 3-0 | River | Azteca | – |
| Semifinal | 07/06 | Boca | 2-2 | Palmeiras | Bombonera | – |
| Semifinal | 13/06 | Palmeiras | 2-2 | Boca | Palestra Itália | Boca 3-2 |
| Semifinal | 07/06 | Cruz Azul | 2-0 | Rosario Central | Azteca | – |
| Semifinal | 14/06 | Rosario Central | 3-3 | Cruz Azul | Arroyito | – |
| Final | 20/06 | Cruz Azul | 0-1 | Boca | Azteca | – |
| Final | 28/06 | Boca | 0-1 | Cruz Azul | Bombonera | Boca 3-1 |

### 2002

Fuentes: RSSSF copa02 · es Copa_Libertadores_2002

**Clubes:**
- Boca Juniors: cuartos de final.
- River Plate: octavos.
- San Lorenzo: fase de grupos, 3.º.
- Vélez Sarsfield: fase de grupos, 3.º.
- Talleres: fase de grupos, 3.º.

**Grupo 3 (San Lorenzo):**
- 05/02 Real Potosí 1-0 San Lorenzo
- 26/02 San Lorenzo 1-0 El Nacional
- 06/03 Peñarol 1-0 San Lorenzo
- 12/03 San Lorenzo 5-1 Real Potosí
- 19/03 El Nacional 3-0 San Lorenzo
- 09/04 San Lorenzo 0-2 Peñarol

**Grupo 5 (Vélez):**
- 05/02 Morelia 0-0 Vélez
- 26/02 Vélez 1-0 Sporting Cristal
- 05/03 Nacional 2-2 Vélez
- 13/03 Vélez 2-3 Morelia
- 20/03 Sporting Cristal 2-3 Vélez
- 11/04 Vélez 0-1 Nacional

**Grupo 6 (Boca):**
- 13/02 Boca 0-0 Santiago Wanderers
- 27/02 Emelec 1-2 Boca
- 06/03 Boca 2-0 Montevideo Wanderers
- 14/03 Santiago Wanderers 1-0 Boca (en Viña del Mar)
- 20/03 Boca 1-0 Emelec
- 10/04 Montevideo Wanderers 0-2 Boca

**Grupo 7 (River y Talleres):**
- 06/02 América de Cali 2-0 Talleres
- 14/02 River 0-0 Talleres
- 27/02 Talleres 2-1 Tuluá
- 28/02 River 0-1 América
- 07/03 River 2-0 Tuluá
- 12/03 Tuluá 4-2 Talleres (en Pereira)
- 13/03 América 0-0 River
- 21/03 Talleres 0-1 América
- 21/03 Tuluá 2-5 River (en Pereira)
- 11/04 Talleres 1-1 River

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio |
|---|---|---|---|---|---|
| Octavos | 24/04 | River | 1-2 | Grêmio | Monumental |
| Octavos | 02/05 | Grêmio | 4-0 | River | Olímpico, Porto Alegre |
| Octavos | 25/04 | El Nacional | 0-0 | Boca | Atahualpa |
| Octavos | 01/05 | Boca | 2-0 | El Nacional | Bombonera |
| Cuartos | 08/05 | Boca | 1-1 | Olimpia | Bombonera |
| Cuartos | 16/05 | Olimpia | 1-0 | Boca | Defensores del Chaco |

### 2003

Fuentes: RSSSF copa03 · es Copa_Libertadores_2003

**Clubes:**
- Boca Juniors: campeón.
- River Plate: cuartos de final.
- Racing Club: octavos.
- Gimnasia y Esgrima La Plata: fase de grupos, 3.º.

**Grupo 1 (River):**
- 19/02 Deportivo Cali 2-0 River
- 27/02 River 3-1 Libertad
- 13/03 Emelec 3-1 River
- 20/03 River 2-1 Deportivo Cali
- 09/04 Libertad 0-2 River
- 17/04 River 2-0 Emelec

**Grupo 4 (Gimnasia):**
- 12/02 Cobreloa 0-0 Gimnasia
- 26/02 Gimnasia 5-1 Alianza Lima
- 04/03 Gimnasia 1-1 Olimpia
- 19/03 Gimnasia 0-0 Cobreloa
- 26/03 Alianza 1-1 Gimnasia
- 08/04 Olimpia 4-1 Gimnasia

**Grupo 6 (Racing):**
- 18/02 Universitario 1-1 Racing
- 25/02 Nacional 1-2 Racing
- 12/03 Racing 2-0 Oriente Petrolero
- 25/03 Racing 1-1 Universitario
- 09/04 Racing 4-1 Nacional
- 16/04 Oriente 0-1 Racing

**Grupo 7 (Boca):**
- 20/02 Boca 2-0 Independiente Medellín
- 26/02 Colo Colo 1-2 Boca
- 05/03 Boca 2-1 Barcelona
- 26/03 Medellín 1-0 Boca
- 03/04 Boca 2-2 Colo Colo
- 10/04 Barcelona 2-2 Boca

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 24/04 | Boca | 0-1 | Paysandu | Bombonera | – |
| Octavos | 15/05 | Paysandu | 2-4 | Boca | Mangueirão | – |
| Octavos | 29/04 | América de Cali | 1-1 | Racing | Pascual Guerrero | – |
| Octavos | 13/05 | Racing | 0-0 | América de Cali | Presidente Perón | América 6-5 |
| Octavos | 01/05 | River | 2-1 | Corinthians | Monumental | – |
| Octavos | 14/05 | Corinthians | 1-2 | River | Morumbi | – |
| Cuartos | 20/05 | River | 2-1 | América de Cali | Monumental | – |
| Cuartos | 27/05 | América de Cali | 4-1 | River | Pascual Guerrero | – |
| Cuartos | 21/05 | Cobreloa | 1-2 | Boca | Calama | – |
| Cuartos | 28/05 | Boca | 2-1 | Cobreloa | Bombonera | – |
| Semifinal | 11/06 | Boca | 2-0 | América de Cali | Bombonera | – |
| Semifinal | 19/06 | América de Cali | 0-4 | Boca | Pascual Guerrero | – |
| Final | 25/06 | Boca | 2-0 | Santos | Bombonera | – |
| Final | 02/07 | Santos | 1-3 | Boca | Morumbi | – |

### 2004

Fuentes: RSSSF copa04 · es Copa_Libertadores_2004

**Clubes:**
- Boca Juniors: final perdida.
- River Plate: semifinal.
- Rosario Central: octavos.
- Independiente: repechaje de segundos.
- Vélez Sarsfield: fase de grupos, 3.º.

**Grupo 2 (Vélez):**
- 10/02 Vélez 1-1 UA Maracaibo
- 25/02 Fénix 2-1 Vélez
- 09/03 Vélez 2-0 Once Caldas
- 17/03 Once Caldas 2-0 Vélez
- 06/04 Vélez 1-0 Fénix
- 22/04 UA Maracaibo 4-2 Vélez

**Grupo 5 (Independiente):**
- 12/02 Independiente 4-2 Cienciano
- 24/02 Nacional 0-0 Independiente
- 02/03 Independiente 2-0 El Nacional
- 16/03 El Nacional 1-0 Independiente
- 25/03 Independiente 1-1 Nacional
- 20/04 Cienciano 3-2 Independiente (en Arequipa)

**Grupo 6 (River):**
- 11/02 Deportivo Táchira 0-0 River
- 25/02 River 4-1 Libertad
- 11/03 Tolima 2-3 River
- 18/03 River 1-0 Tolima
- 07/04 Libertad 1-0 River
- 14/04 River 2-2 Táchira

**Grupo 8 (Boca):**
- 18/02 Bolívar 3-1 Boca
- 03/03 Boca 2-0 Colo Colo
- 10/03 Deportivo Cali 0-1 Boca
- 24/03 Boca 3-0 Deportivo Cali
- 08/04 Colo Colo 1-0 Boca
- 21/04 Boca 3-0 Bolívar

**Grupo 9 (Rosario Central):**
- 05/02 Olimpia 0-2 Rosario Central
- 26/02 Rosario Central 1-1 Sporting Cristal
- 04/03 Rosario Central 2-0 Coritiba
- 10/03 Coritiba 2-0 Rosario Central
- 23/03 Sporting Cristal 4-1 Rosario Central
- 13/04 Rosario Central 2-1 Olimpia

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Repechaje (partido único) | 28/04 | São Caetano | 2-2 | Independiente | Anacleto Campanella | São Caetano 4-2 |
| Octavos | 06/05 | Rosario Central | 1-0 | São Paulo | Arroyito | – |
| Octavos | 12/05 | São Paulo | 2-1 | Rosario Central | Morumbi | São Paulo 5-4 |
| Octavos | 04/05 | Santos Laguna | 0-1 | River | Corona, Torreón | – |
| Octavos | 11/05 | River | 1-2 | Santos Laguna | Monumental | River 4-2 |
| Octavos | 04/05 | Sporting Cristal | 2-3 | Boca | Nacional de Lima | – |
| Octavos | 12/05 | Boca | 2-1 | Sporting Cristal | Bombonera | – |
| Cuartos | 20/05 | River | 1-0 | Deportivo Cali | Monumental | – |
| Cuartos | 26/05 | Deportivo Cali | 1-3 | River | Pascual Guerrero | – |
| Cuartos | 20/05 | São Caetano | 0-0 | Boca | Anacleto Campanella | – |
| Cuartos | 25/05 | Boca | 1-1 | São Caetano | Presidente Perón, Avellaneda | Boca 4-3 |
| Semifinal | 10/06 | Boca | 1-0 | River | Bombonera | – |
| Semifinal | 17/06 | River | 2-1 | Boca | Monumental | Boca 5-4 |
| Final | 23/06 | Boca | 0-0 | Once Caldas | Bombonera | – |
| Final | 01/07 | Once Caldas | 1-1 | Boca | Palogrande, Manizales | Once Caldas 2-0 |

### 2005

Fuentes: RSSSF copa05 · es Copa_Libertadores_2005

**Clubes:**
- River Plate: semifinal.
- Boca Juniors: cuartos de final.
- Banfield: cuartos de final.
- Quilmes: pasó la fase previa; fase de grupos, 3.º.
- San Lorenzo: fase de grupos, 4.º.

**Fase previa (Quilmes):** 01/02 Quilmes 0-0 Colo-Colo; 08/02 Colo-Colo 2-2 Quilmes. Pasó Quilmes por goles de visitante.

**Grupo 3 (Quilmes):**
- 22/02 Universidad de Chile 3-2 Quilmes
- 10/03 Quilmes 1-0 The Strongest
- 16/03 Quilmes 2-2 São Paulo
- 13/04 São Paulo 3-1 Quilmes
- 28/04 The Strongest 2-1 Quilmes
- 11/05 Quilmes 1-1 Universidad de Chile

**Grupo 5 (River):**
- 23/02 Olmedo 2-3 River
- 03/03 River 1-0 Nacional
- 17/03 Junior 0-2 River
- 07/04 River 2-1 Junior
- 21/04 Nacional 1-3 River
- 03/05 River 1-1 Olmedo

**Grupo 6 (Banfield):**
- 17/02 Caracas 1-1 Banfield
- 23/02 Banfield 3-2 Alianza Lima
- 15/03 Tigres 2-2 Banfield
- 06/04 Banfield 0-3 Tigres
- 12/04 Alianza 0-1 Banfield
- 03/05 Banfield 3-1 Caracas

**Grupo 7 (San Lorenzo):**
- 24/02 Once Caldas 0-0 San Lorenzo
- 09/03 San Lorenzo 0-0 Cobreloa
- 23/03 Guadalajara 2-1 San Lorenzo
- 05/04 San Lorenzo 0-0 Guadalajara
- 26/04 Cobreloa 2-0 San Lorenzo
- 05/05 San Lorenzo 0-1 Once Caldas

**Grupo 8 (Boca):**
- 17/02 Deportivo Cuenca 0-0 Boca
- 02/03 Boca 3-0 Sporting Cristal
- 16/03 Pachuca 3-1 Boca
- 06/04 Boca 4-0 Pachuca
- 27/04 Sporting Cristal 0-3 Boca
- 04/05 Boca 3-0 Cuenca

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio |
|---|---|---|---|---|---|
| Octavos | 17/05 | LDU | 2-1 | River | Casa Blanca |
| Octavos | 26/05 | River | 4-2 | LDU | Monumental |
| Octavos | 18/05 | Banfield | 3-0 | Independiente Medellín | Florencio Sola |
| Octavos | 24/05 | Independiente Medellín | 0-2 | Banfield | Atanasio Girardot |
| Octavos | 17/05 | Junior | 3-3 | Boca | Metropolitano |
| Octavos | 26/05 | Boca | 4-0 | Junior | Bombonera |
| Cuartos | 02/06 | Banfield | 1-1 | River | Florencio Sola |
| Cuartos | 16/06 | River | 3-2 | Banfield | Monumental |
| Cuartos | 02/06 | Guadalajara | 4-0 | Boca | Jalisco |
| Cuartos | 14/06 | Boca | 0-0 | Guadalajara | Bombonera |
| Semifinal | 22/06 | São Paulo | 2-0 | River | Morumbi |
| Semifinal | 29/06 | River | 2-3 | São Paulo | Monumental |

La vuelta Boca–Guadalajara se suspendió en el minuto 79 por incidentes y el resultado quedó firme (RSSSF).

### 2006

Fuentes: RSSSF copa06 · es Copa_Libertadores_2006

**Clubes:**
- Vélez Sarsfield: cuartos de final.
- Estudiantes de La Plata: cuartos de final.
- River Plate: pasó la fase previa; cuartos de final.
- Newell's Old Boys: octavos.
- Rosario Central: fase de grupos, 4.º.

**Fase previa (River):** 26/01 River 6-0 Oriente Petrolero; 02/02 Oriente 0-2 River.

**Grupo 2 (Estudiantes; sus partidos de local, en el estadio de Quilmes):**
- 07/02 Bolívar 1-0 Estudiantes
- 21/02 Estudiantes 4-3 Sporting Cristal
- 09/03 Independiente Santa Fe 3-1 Estudiantes
- 21/03 Estudiantes 1-0 Independiente Santa Fe
- 04/04 Sporting Cristal 2-2 Estudiantes
- 13/04 Estudiantes 2-1 Bolívar

**Grupo 3 (Newell's):**
- 09/02 The Strongest 3-2 Newell's
- 21/02 Newell's 2-0 Unión Española
- 15/03 Goiás 3-0 Newell's
- 22/03 Newell's 0-0 Goiás
- 11/04 Unión Española 1-1 Newell's
- 19/04 Newell's 2-0 The Strongest

**Grupo 5 (Vélez):**
- 07/02 LDU 1-3 Vélez
- 14/02 Vélez 3-0 Rocha
- 07/03 Universitario 0-1 Vélez
- 14/03 Vélez 4-3 Universitario
- 11/04 Rocha 0-5 Vélez (en Maldonado)
- 18/04 Vélez 2-2 LDU

**Grupo 7 (Rosario Central):**
- 09/02 Atlético Nacional 1-0 Rosario Central
- 23/02 Rosario Central 0-2 Cerro Porteño
- 15/03 Palmeiras 0-0 Rosario Central
- 23/03 Rosario Central 2-2 Palmeiras
- 06/04 Cerro Porteño 1-3 Rosario Central
- 13/04 Rosario Central 1-2 Atlético Nacional

**Grupo 8 (River):**
- 16/02 Libertad 2-0 River
- 08/03 River 4-3 El Nacional
- 16/03 River 4-1 Paulista
- 05/04 Paulista 2-1 River
- 12/04 El Nacional 2-0 River
- 20/04 River 1-0 Libertad

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio | Penales |
|---|---|---|---|---|---|---|
| Octavos | 27/04 | Newell's | 2-4 | Vélez | Coloso del Parque | – |
| Octavos | 03/05 | Vélez | 2-2 | Newell's | Amalfitani | – |
| Octavos | 25/04 | Estudiantes | 2-0 | Goiás | Centenario de Quilmes | – |
| Octavos | 04/05 | Goiás | 3-1 | Estudiantes | Serra Dourada | – |
| Octavos | 26/04 | River | 3-2 | Corinthians | Monumental | – |
| Octavos | 04/05 | Corinthians | 1-3 | River | Pacaembú | – |
| Cuartos | 09/05 | Guadalajara | 0-0 | Vélez | Jalisco | – |
| Cuartos | 20/07 | Vélez | 1-2 | Guadalajara | Amalfitani | – |
| Cuartos | 10/05 | Estudiantes | 1-0 | São Paulo | Quilmes | – |
| Cuartos | 19/07 | São Paulo | 1-0 | Estudiantes | Morumbi | São Paulo 4-3 |
| Cuartos | 11/05 | River | 2-2 | Libertad | Monumental | – |
| Cuartos | 18/07 | Libertad | 3-1 | River | Defensores del Chaco | – |

Notas de las eliminatorias:
- Estudiantes pasó a Goiás por goles de visitante (global 3-3).
- Corinthians–River se suspendió en el minuto 83 y el resultado quedó firme (RSSSF).
- Libertad–River se suspendió en el minuto 87 y el resultado quedó firme (RSSSF).

### 2007

Fuentes: RSSSF copa07 · es Copa_Libertadores_2007 · en 2007_Copa_Libertadores

**Clubes:**
- Boca Juniors: campeón.
- Vélez Sarsfield: pasó la fase previa; octavos.
- Banfield: fase de grupos, 3.º.
- Gimnasia y Esgrima La Plata: fase de grupos, 3.º.
- River Plate: fase de grupos, 4.º.

**Fase previa (Vélez):** 30/01 Vélez 3-0 Danubio; 06/02 Danubio 1-2 Vélez (en el estadio de Nacional).

**Grupo 1 (Banfield):**
- 20/02 Libertad 1-0 Banfield
- 27/02 Banfield 4-1 El Nacional
- 07/03 América (México) 4-0 Banfield
- 21/03 Banfield 3-1 América (México)
- 03/04 El Nacional 0-1 Banfield
- 18/04 Banfield 0-1 Libertad

**Grupo 4 (Vélez):**
- 13/02 Emelec 0-1 Vélez
- 28/02 Vélez 1-1 Nacional
- 14/03 Vélez 3-0 Internacional
- 28/03 Internacional 0-0 Vélez
- 12/04 Nacional 2-0 Vélez
- 19/04 Vélez 1-0 Emelec

**Grupo 6 (River):**
- 22/02 Colo Colo 1-2 River
- 08/03 River 0-1 Caracas
- 15/03 LDU 1-1 River
- 29/03 River 0-0 LDU
- 05/04 Caracas 3-1 River (en Cúcuta)
- 25/04 River 1-0 Colo Colo

**Grupo 7 (Boca):**
- 14/02 Bolívar 0-0 Boca
- 01/03 Boca 1-0 Cienciano (en el estadio de San Lorenzo)
- 14/03 Toluca 2-0 Boca
- 22/03 Boca 3-0 Toluca (en el estadio de Vélez)
- 04/04 Cienciano 3-0 Boca
- 26/04 Boca 7-0 Bolívar (en el estadio de Vélez)

**Grupo 8 (Gimnasia):**
- 13/02 Defensor Sporting 3-0 Gimnasia
- 06/03 Gimnasia 3-2 Deportivo Pasto
- 14/03 Santos 3-0 Gimnasia
- 22/03 Gimnasia 1-2 Santos
- 05/04 Pasto 0-2 Gimnasia
- 19/04 Gimnasia 3-0 Defensor Sporting

**Eliminatorias:**

| Instancia | Fecha | Local | Resultado | Visita | Estadio |
|---|---|---|---|---|---|
| Octavos | 02/05 | Boca | 3-0 | Vélez | Bombonera |
| Octavos | 09/05 | Vélez | 3-1 | Boca | Amalfitani |
| Cuartos | 17/05 | Boca | 1-1 | Libertad | Bombonera |
| Cuartos | 24/05 | Libertad | 0-2 | Boca | Defensores del Chaco |
| Semifinal | 31/05 | Cúcuta Deportivo | 3-1 | Boca | General Santander |
| Semifinal | 07/06 | Boca | 3-0 | Cúcuta Deportivo | Bombonera |
| Final | 13/06 | Boca | 3-0 | Grêmio | La Bombonera (RSSSF: "Alberto J. Armando") |
| Final | 20/06 | Grêmio | 0-2 | Boca | Olímpico Monumental, Porto Alegre |

## Resumen de finales con clubes argentinos

Fuente: es.wikipedia, sección "Final" de cada edición. Formato: ida · vuelta · desenlace.

**Ganadas:**
- **1994 Vélez vs São Paulo:** 24/08 Vélez 1-0 en el José Amalfitani · 31/08 São Paulo 1-0 en el Morumbi · Vélez campeón por penales, 5-3.
- **1996 River vs América de Cali:** 19/06 América 1-0 en el Pascual Guerrero · 26/06 River 2-0 en el Monumental · River campeón.
- **2000 Boca vs Palmeiras:** 14/06 2-2 en la Bombonera · 21/06 0-0 en el Morumbi · Boca campeón por penales, 4-2.
- **2001 Boca vs Cruz Azul:** 20/06 Cruz Azul 0-1 en el Azteca · 28/06 Boca 0-1 en la Bombonera · Boca campeón por penales, 3-1.
- **2003 Boca vs Santos:** 25/06 Boca 2-0 en la Bombonera · 02/07 Santos 1-3 en el Morumbi · Boca campeón.
- **2007 Boca vs Grêmio:** 13/06 Boca 3-0 en la Bombonera · 20/06 Grêmio 0-2 en el Olímpico Monumental · Boca campeón.

**Perdidas:**
- **1992 Newell's vs São Paulo:** 10/06 Newell's 1-0 en el Gigante de Arroyito · 17/06 São Paulo 1-0 en el Morumbi · São Paulo campeón por penales, 3-2.
- **2004 Boca vs Once Caldas:** 23/06 0-0 en la Bombonera · 01/07 1-1 en el Palogrande · Once Caldas campeón por penales, 2-0.

**Sin finalista argentino:** 1990, 1991, 1993, 1995, 1997, 1998, 1999, 2002, 2005 y 2006.

## Cobertura de cada fuente

**RSSSF:**
- Tiene todos los partidos de grupos de 1990 a 2007 con fecha (día y mes), resultado y goleadores.
- En las eliminatorias da las fechas de la ronda y notas con las excepciones. El estadio solo aparece en algunas finales y en notas sueltas.

**es.wikipedia:**
- Tiene las eliminatorias con fecha, estadio, ciudad, asistencia y penales: unos 30 partidos por edición.
- Los partidos de grupos no van en plantillas {{Partido}}; si allí figuran con fecha queda NO VERIFICADO.

**yorobot/cache.wfb.txt:**
- Clonado en `/tmp/claude-0/s/477615853797/scratchpad/lib1990/wfb`. La API `gh api` de este repo está bloqueada en esta sesión (403); el clon git anónimo sí funcionó.
- Tiene archivos `copa.l.txt` para todos los años: 1990–1999 en `archive/1990s/YYYY/copa.l.txt` y 2000–2007 en `YYYY/copa.l.txt`.
- Incluye fecha de cada partido (`[Wed Mar/2]`), con hora en los 2000, resultado y resultado del primer tiempo.
- Los penales vienen como `4-2 pen. 0-0 a.e.t. (0-0)`. La etiqueta "a.e.t." aparece incluso sin alargue, así que no hay que interpretarla literalmente.
- No incluye estadio.
- Cantidad de partidos de la edición completa:
  - 1990: 82
  - 1991: 91
  - 1992: 99
  - 1993–1999: 90–102
  - 2000–2007: 138
  - 2004: 142; además el encabezado dice 37 equipos e inicio el 21/01, cosa que no se explica sin ronda previa (NO VERIFICADO).
- Los nombres de equipo llevan el código de país: `Vélez Sarsfield (ARG)`.
- Contraste con RSSSF: en el caso de 1994 que revisé (Vélez–Defensor) coincide.

## Discrepancias y NO VERIFICADO

- **1994, octavos Vélez–Defensor:** penales 4-2 según RSSSF y wfb, 4-3 según es.wikipedia.
- **1991, semifinal Boca–Colo-Colo:** ida el 16/05 según es.wikipedia; RSSSF pone "May 17 & 22".
- **Que no hubiera alargue:** NO VERIFICADO.
- **Uso del nombre Toyota en la edición 1997:** NO VERIFICADO.
- **Estadio de la ida Racing–River 1997:** NO VERIFICADO.
- **Títulos en en.wikipedia** fuera de los años que comprobé: NO VERIFICADO (el patrón sí es fijo).

## Para guardar en memoria

No usé memoria del usuario; no había notas. Dos datos operativos que aprendí en esta sesión:
- Las URLs de RSSSF usan dos dígitos (`copa94.html`).
- `gh api` sobre yorobot/cache.wfb.txt no está habilitado aquí, pero el clon git anónimo funciona.
