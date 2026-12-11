Clubes argentinos en la Copa Libertadores 2008–2026

Lo principal: hay 931 partidos de clubes argentinos en las 19 ediciones (52, 42, 36, 38, 44, 42, 50, 54, 54, 56, 62, 55, 48, 52, 52, 47, 40, 54 y 53). ESPN, es.wikipedia y yorobot (2008–2024) dan el mismo número de partidos en todos los años. Los resultados también coinciden, salvo las excepciones de la sección 7. Todo lo que figura aquí está confirmado al menos en una fuente, salvo lo marcado como NO VERIFICADO (puntos 7.6 y 7.7). No modifiqué el repositorio.

Todo lo descargado está en /tmp/claude-0/s/477615853797/scratchpad/lib2008/:
- /tmp/claude-0/s/477615853797/scratchpad/lib2008/espn_arg_partidos.csv: los 931 partidos con edición, fase, fecha en UTC, local, visita, resultado, estado, estadio, ciudad e id de ESPN.
- /tmp/claude-0/s/477615853797/scratchpad/lib2008/ko_listado.md: la lista de eliminatorias del punto 5.
- /tmp/claude-0/s/477615853797/scratchpad/lib2008/eswiki_partidos.json y /tmp/claude-0/s/477615853797/scratchpad/lib2008/eswiki_tablas.json: lo extraído de Wikipedia.
- /tmp/claude-0/s/477615853797/scratchpad/lib2008/wfb_arg.json: lo extraído de yorobot.
- Las descargas originales están en las subcarpetas /tmp/claude-0/s/477615853797/scratchpad/lib2008/espn/, /tmp/claude-0/s/477615853797/scratchpad/lib2008/eswiki/, /tmp/claude-0/s/477615853797/scratchpad/lib2008/wfb/ y /tmp/claude-0/s/477615853797/scratchpad/lib2008/rsssf/.
- Los scripts están en /tmp/claude-0/s/477615853797/scratchpad/scripts/.

Fuentes (sustituye AAAA por el año):
- [W] es.wikipedia: https://es.wikipedia.org/wiki/Copa_Libertadores_AAAA (texto crudo: https://es.wikipedia.org/w/index.php?title=Copa_Libertadores_AAAA&action=raw).
- [E] ESPN: https://site.api.espn.com/apis/site/v2/sports/soccer/conmebol.libertadores/scoreboard?dates=AAAA&limit=500
- [Y] yorobot: https://raw.githubusercontent.com/yorobot/cache.wfb.txt/master/AAAA/copa.l.txt
- [R] RSSSF: https://www.rsssf.org/sacups/copa08.html, …/copa09.html y …/copaAAAA.html para 2010–2024.

## 1. Fuentes: qué cubre cada una

**ESPN**
- La consulta `scoreboard?dates=AAAAMMDD` devuelve un solo día.
- Los rangos `AAAAMMDD-AAAAMMDD` dan error 400.
- Lo que funciona es `dates=AAAA&limit=500`: con eso cubre todas las ediciones de 2008 a 2026 completas, con hora UTC, estadio y ciudad en todos los partidos argentinos.
- Total de eventos por año: 138 (2008–2016), 156 (2017–2018) y 155 (2019–2026).
- Detalles:
  - En 2008–2015, `season.year` vale el año anterior: por ejemplo, la edición 2008 figura como 2007.
  - La edición 2020 se parte: 150 partidos en `dates=2020` y 5 en `dates=2021` (semifinales y final, de enero de 2021).
  - En 2009 aparecen 4 eventos fantasma (estados SCHEDULED y POSTPONED) de los octavos con clubes mexicanos que no se jugaron. Hay que filtrar por estado.
  - Para identificar clubes hay que usar el id de equipo: hay dos "River Plate", el 16 (argentino) y el 5498 (uruguayo, 2016).
  - Las horas están en UTC. Ejemplo: la semifinal Boca-Fluminense de 2008 figura a las 00:50Z del día siguiente, que son las 21:50 en Argentina.

**es.wikipedia**
- Las eliminatorias desde octavos traen fecha, hora local con su huso, estadio, ciudad y penales, para 2008–2026.
- Los grupos están en tablas con día y mes (sin año), ciudad, local, resultado y visita: las 96 filas por edición en los 19 años.
- La fase previa está en cuadros con fechas de ida y vuelta y los dos resultados.

**RSSSF**
- Existe para 2008–2024. Para 2025 y 2026 da error 404.
- Los grupos tienen fecha, sin hora ni estadio. La fase previa trae solo el par de fechas.

**Respuesta a la pregunta de la fase de grupos:** la fuente con todos los partidos y su fecha es ESPN, desde 2008 y con hora UTC y estadio. Wikipedia también los tiene desde 2008, pero sin año, hora ni estadio. RSSSF los tiene de 2008 a 2024.

Contrasté los 614 partidos de grupos de Wikipedia con ESPN (misma fecha ±1 día y mismo resultado). Solo hay dos diferencias reales, ambas partidos con resultado administrativo (punto 7). Las otras tres son fallos de mi lectura del wikitexto.

**yorobot/cache.wfb.txt (`copa.l`)**
- Existe para 2008–2024. Para 2025 y 2026 da error 404.
- El acceso por la API de GitHub está bloqueado en esta sesión, pero raw.githubusercontent.com funciona.
- Las horas son locales.
- Errores encontrados:
  - (a) En 2016, River argentino figura como "River Plate (URU)", mezclado con River de Montevideo. River argentino es el del Gruppe 1 y los octavos; el uruguayo, el de la Round 1 y el Gruppe 2.
  - (b) En 2019, los dos partidos Talleres–Palestino de la fase 3 están mal: dice 1-2 y 2-2. Lo correcto es 2-2 en Córdoba y 2-1 para Palestino en Santiago, según W, E y R.
  - (c) El archivo de 2024 se corta: las semifinales de River aparecen sin resultado y falta la final.
  - (d) Marca "a.e.t." (prórroga) en llaves que no son finales entre 2008 y 2013, y eso es falso: según W solo hubo prórroga en las finales, y ESPN las da como STATUS_FINAL_PEN.

Comparé con ESPN los 791 partidos argentinos con resultado normal de yorobot. Las únicas diferencias son las de la sección 7.

## 2. Formato

**2008–2016**
- Unos 38 equipos (40 en 2010, por los dos mexicanos de 2009 que entraron directo a octavos).
- Primera fase: 12 equipos en 6 llaves de ida y vuelta.
- Fase de grupos: 8 grupos de 4.
- Octavos, cuartos, semifinales y final, todo a ida y vuelta.

**2017–2026**
- 47 equipos.
- Fase 1 (6 equipos), Fase 2 (16) y Fase 3 (8), todas a ida y vuelta.
- Grupos: 8 de 4.
- Octavos, cuartos y semifinales a ida y vuelta.
- Desde 2017 el torneo dura de enero a noviembre.

**Gol de visitante**
- Rigió en las eliminatorias hasta 2021, pero no en la final (W 2017: "en la final no se aplicó la regla del gol de visitante").
- Se eliminó desde 2022 (W 2022: "Desde esta edición, Conmebol eliminó la regla del gol de visitante").

**Desempate y prórroga**
- En las llaves que no son finales se va directo a penales, sin prórroga.
- La final tiene prórroga y después penales: 2008, 2013, 2018, 2021 y 2023 aparecen con "prórroga = sí" en W.

**Final**
- Ida y vuelta hasta 2018. W 2018: "La final de esta edición fue la última que se desarrolló en partidos de ida y vuelta".
- Partido único en sede neutral desde 2019:
  - 2019: Lima (originalmente iba a ser en Santiago).
  - 2020: Maracaná, jugada el 30 de enero de 2021.
  - 2021: Centenario de Montevideo.
  - 2022: Monumental de Guayaquil.
  - 2023: Maracaná.
  - 2024: Monumental de Buenos Aires.
  - 2025: Lima.
  - 2026: Centenario de Montevideo.
- Fuente: W de cada año.

## 3. Nombre comercial por año (W, sección de introducción)
- 2008–2012: "Copa Santander Libertadores AAAA".
- 2013–2016: "Copa Bridgestone Libertadores AAAA".
- 2017: W lo da como "Copa Conmebol Libertadores-Bridgestone 2017" (el logo y el nombre nuevos con Bridgestone). La forma exacta del nombre está confirmada solo en W.
- 2018–2026: "Copa Conmebol Libertadores AAAA", es decir, "CONMEBOL Libertadores", sin patrocinador en el nombre.

## 4. Clubes argentinos por edición e instancia alcanzada

Fuente: E (`espn_arg_partidos.csv`), coincidente con W y Y. Abreviaturas: P = fase previa (P2 y P3 son las fases 2 y 3); G = fase de grupos.

| Edición | Clubes e instancia alcanzada |
|---|---|
| 2008 | Boca: semifinal. San Lorenzo: cuartos. River, Estudiantes y Lanús: octavos (Lanús entró por la primera fase). Arsenal: grupos (entró por la primera fase). |
| 2009 | **Estudiantes: campeón** (entró por la primera fase). Boca: octavos. River, San Lorenzo y Lanús: grupos. |
| 2010 | Estudiantes: cuartos. Vélez y Banfield: octavos. Lanús: grupos. Colón y Newell's: primera fase. |
| 2011 | Vélez: semifinal. Estudiantes: octavos. Argentinos, Godoy Cruz e Independiente: grupos (Independiente entró por la primera fase). |
| 2012 | **Boca: subcampeón.** Vélez: cuartos. Lanús: octavos. Arsenal (entró por la primera fase) y Godoy Cruz: grupos. |
| 2013 | Newell's: semifinal. Boca: cuartos. Vélez y Tigre: octavos (Tigre entró por la primera fase). Arsenal: grupos. |
| 2014 | **San Lorenzo: campeón.** Lanús (entró por la primera fase) y Arsenal: cuartos. Vélez: octavos. Newell's: grupos. |
| 2015 | **River: campeón.** Racing: cuartos. Boca y Estudiantes: octavos (Estudiantes entró por la primera fase). Huracán (entró por la primera fase) y San Lorenzo: grupos. |
| 2016 | Boca: semifinal. Rosario Central: cuartos. River, Racing y Huracán: octavos (Racing y Huracán entraron por la primera fase). San Lorenzo: grupos. |
| 2017 | **Lanús: subcampeón.** River: semifinal. San Lorenzo: cuartos. Godoy Cruz: octavos. Estudiantes y Atlético Tucumán: grupos (Tucumán pasó las fases 2 y 3). |
| 2018 | **River: campeón. Boca: subcampeón.** Independiente y Atlético Tucumán: cuartos. Racing y Estudiantes: octavos. Banfield: fase 3. |
| 2019 | **River: subcampeón.** Boca: semifinal. San Lorenzo y Godoy Cruz: octavos. Rosario Central y Huracán: grupos. Talleres: fase 3. |
| 2020 | Boca y River: semifinal. Racing: cuartos. Defensa y Justicia y Tigre: grupos. Atlético Tucumán: fase 3. |
| 2021 | River: cuartos. Boca, Racing, Vélez, Defensa y Justicia y Argentinos: octavos. San Lorenzo: fase 3. |
| 2022 | Vélez: semifinal. Estudiantes (pasó las fases 2 y 3) y Talleres: cuartos. Boca, River y Colón: octavos. |
| 2023 | **Boca: subcampeón.** Racing: cuartos. River y Argentinos: octavos. Patronato: grupos. Huracán: fase 3. |
| 2024 | River: semifinal. San Lorenzo y Talleres: octavos. Estudiantes y Rosario Central: grupos. Godoy Cruz: fase 2. |
| 2025 | Racing: semifinal. River, Estudiantes y Vélez: cuartos. Talleres y Central Córdoba: grupos. Boca: fase 2 (eliminado por Alianza Lima). |
| 2026 | **Estudiantes: subcampeón.** Platense: cuartos. Rosario Central e Independiente Rivadavia: octavos. Boca y Lanús: grupos. Argentinos: fase 2 (eliminado por Barcelona). |

## 5. Eliminatorias: lista completa de partidos argentinos

Formato: fase | fecha y hora local (W) | local, resultado (descanso), visita | estadio, ciudad. Todos los resultados están cotejados con ESPN (257 partidos de octavos en adelante, con 4 diferencias explicadas en la sección 7). Las fases previas usan la fecha UTC de ESPN.

### 2008
Fase previa: 29/01 Arsenal 2-0 Mineros; 31/01 Olmedo 1-0 Lanús; 05/02 Lanús 3-0 Olmedo; 06/02 (UTC) Mineros 2-1 Arsenal.
- 8vos 29/4 20:10 Lanús 0-1 Atlas | Ciudad de Lanús; 6/5 Atlas 2-2 Lanús | Jalisco, Guadalajara
- 8vos 30/4 Boca 2-1 Cruzeiro | La Bombonera; 7/5 Cruzeiro 1-2 Boca | Mineirão
- 8vos 30/4 San Lorenzo 2-1 River | Pedro Bidegain; 8/5 River 2-2 San Lorenzo | Monumental
- 8vos 29/4 LDU 2-0 Estudiantes | Casa Blanca, Quito; 6/5 Estudiantes 2-1 LDU | Ciudad de La Plata
- 4tos 14/5 Boca 2-2 Atlas | **José Amalfitani**; 21/5 Atlas 0-3 Boca | Jalisco
- 4tos 15/5 San Lorenzo 1-1 LDU | Pedro Bidegain; 22/5 LDU 1-1 San Lorenzo (pen 5-3) | Casa Blanca
- SF 28/5 21:50 Boca 2-2 Fluminense | **El Cilindro, Avellaneda**; 4/6 21:50 Fluminense 3-1 Boca | Maracaná

### 2009
Fase previa: 29/01 Sporting Cristal 2-1 Estudiantes; 04/02 Estudiantes 1-0 Sporting Cristal.
- 8vos 14/5 Defensor 2-2 Boca | Centenario, Montevideo; 21/5 Boca 0-1 Defensor | La Bombonera
- 8vos 7/5 Estudiantes 3-0 Libertad | Ciudad de La Plata; 14/5 Libertad 0-0 Estudiantes | Feliciano Cáceres, Luque
- 4tos 28/5 Defensor 0-1 Estudiantes | Centenario; 18/6 Estudiantes 1-0 Defensor | Ciudad de La Plata
- SF 25/6 19:40 Estudiantes 1-0 Nacional (Uruguay) | Ciudad de La Plata; 1/7 21:15 Nacional 1-2 Estudiantes | Centenario, Montevideo
- **F ida 8/7/2009 21:50 (UTC-3): Estudiantes 0-0 Cruzeiro | Estadio Ciudad de La Plata**
- **F vuelta 15/7/2009 21:50: Cruzeiro 1-2 Estudiantes (descanso 0-0) | Mineirão, Belo Horizonte. Estudiantes campeón, global 2-1.**
- Fuentes: W, E (ids 261094 y 261095) y Y.

### 2010
Fase previa: 26/01 Colón 3-2 U. Católica; 27/01 Newell's 0-0 Emelec; 09/02 U. Católica 3-2 Colón (pen 5-3); 11/02 (UTC) Emelec 2-1 Newell's.
- 8vos 27/4 Guadalajara 3-0 Vélez | Jalisco; 4/5 Vélez 2-0 Guadalajara | José Amalfitani
- 8vos 27/4 San Luis 0-1 Estudiantes | Alfonso Lastras, San Luis Potosí; 5/5 Estudiantes 3-1 San Luis | Centenario, **Quilmes**
- 8vos 28/4 Banfield 3-1 Internacional | Florencio Sola; 6/5 Internacional 2-0 Banfield | Beira-Rio
- 4tos 13/5 Internacional 1-0 Estudiantes | Beira-Rio; 20/5 Estudiantes 2-1 Internacional | Centenario, Quilmes

### 2011
Fase previa: 26/01 (UTC) Independiente 2-0 Deportivo Quito; 02/02 Deportivo Quito 1-0 Independiente.
- 8vos 27/4 Estudiantes 0-0 Cerro Porteño | Ciudad de La Plata; 5/5 Cerro 0-0 Estudiantes (pen 5-3) | General Pablo Rojas
- 8vos 26/4 Vélez 3-0 LDU | Amalfitani; 5/5 LDU 0-2 Vélez | Casa Blanca
- 4tos 12/5 Vélez 3-0 Libertad | **La Bombonera**; 18/5 Libertad 2-4 Vélez | Defensores del Chaco
- SF 26/5 Peñarol 1-0 Vélez | Centenario; 2/6 Vélez 2-1 Peñarol | José Amalfitani

### 2012
Fase previa: 24/01 Arsenal 3-0 Sport Huancayo; 01/02 Sport Huancayo 1-1 Arsenal.
- 8vos 2/5 Boca 2-1 Unión Española | La Bombonera; 9/5 Unión Española 2-3 Boca | Santa Laura
- 8vos 2/5 Vasco 2-1 Lanús | São Januário; 9/5 Lanús 2-1 Vasco (pen 4-5) | Ciudad de Lanús
- 8vos 1/5 Atlético Nacional 0-1 Vélez | Atanasio Girardot; 8/5 Vélez 1-1 Atlético Nacional | Amalfitani
- 4tos 17/5 Boca 1-0 Fluminense | La Bombonera; 23/5 Fluminense 1-1 Boca | João Havelange
- 4tos 17/5 Vélez 1-0 Santos | Amalfitani; 24/5 Santos 1-0 Vélez (pen 4-2) | Urbano Caldeira
- SF 14/6 Boca 2-0 U. de Chile | La Bombonera; 21/6 U. de Chile 0-0 Boca | Estadio Nacional, Santiago
- **F ida 27/6/2012 21:50: Boca 1-1 Corinthians | La Bombonera**
- **F vuelta 4/7/2012 21:50: Corinthians 2-0 Boca | Pacaembú, São Paulo. Corinthians campeón.**
- Fuentes: W, E (ids 335652 y 335653) y Y.

### 2013
Fase previa: 22/01 Tigre 2-1 Anzoátegui; 29/01 Anzoátegui 0-3 Tigre.
- 8vos 1/5 Boca 1-0 Corinthians | La Bombonera; 15/5 Corinthians 1-1 Boca | Pacaembú
- 8vos 24/4 Newell's 0-1 Vélez | Marcelo Bielsa; 15/5 Vélez 1-2 Newell's | Amalfitani
- 8vos 30/4 Tigre 2-1 Olimpia | José Dellagiovanna, Victoria; 16/5 Olimpia 2-0 Tigre | Defensores del Chaco
- 4tos 23/5 Boca 0-0 Newell's | La Bombonera; 29/5 Newell's 0-0 Boca (pen 10-9) | Marcelo Bielsa
- SF 3/7 Newell's 2-0 Atlético Mineiro | Marcelo Bielsa; 10/7 Atlético Mineiro 2-0 Newell's (pen 3-2) | Independência, Belo Horizonte

### 2014
Fase previa: 31/01 Caracas 0-2 Lanús; 07/02 Lanús 1-0 Caracas.
- 8vos 23/4 Nacional (Paraguay) 1-0 Vélez | Defensores del Chaco; 29/4 Vélez 2-2 Nacional | Amalfitani
- 8vos 24/4 Arsenal 0-0 Unión Española | Julio Grondona, Sarandí; 30/4 Unión Española 0-1 Arsenal | Santa Laura
- 8vos 23/4 San Lorenzo 1-0 Grêmio | Pedro Bidegain; 30/4 Grêmio 1-0 San Lorenzo (pen 2-4) | Arena do Grêmio
- 8vos 16/4 Lanús 2-1 Santos Laguna | Ciudad de Lanús; 23/4 Santos Laguna 0-2 Lanús | Corona, Torreón
- 4tos 7/5 Nacional 1-0 Arsenal | Defensores del Chaco; 14/5 Arsenal 0-0 Nacional | Sarandí
- 4tos 7/5 San Lorenzo 1-0 Cruzeiro | Pedro Bidegain; 14/5 Cruzeiro 1-1 San Lorenzo | Mineirão
- 4tos 8/5 Lanús 1-1 Bolívar | Ciudad de Lanús; 15/5 Bolívar 1-0 Lanús | Hernando Siles
- SF 23/7 19:45 San Lorenzo 5-0 Bolívar | Pedro Bidegain; 30/7 20:15 Bolívar 1-0 San Lorenzo | Hernando Siles, La Paz
- **F ida 6/8/2014 20:15: Nacional 1-1 San Lorenzo | Defensores del Chaco, Asunción**
- **F vuelta 13/8/2014 21:15: San Lorenzo 1-0 Nacional | Pedro Bidegain (Nuevo Gasómetro). San Lorenzo campeón.**

### 2015
Fase previa: 04/02 (UTC) Alianza 0-4 Huracán; 06/02 Independiente del Valle 1-0 Estudiantes; 10/02 Huracán 0-0 Alianza; 13/02 (UTC) Estudiantes 4-0 Independiente del Valle.
- 8vos 7/5 River 1-0 Boca | Monumental; 14/5 Boca 0-0 River, **suspendido en el entretiempo** | La Bombonera (punto 7)
- 8vos 7/5 Montevideo Wanderers 1-1 Racing | Gran Parque Central; 14/5 Racing 2-1 Wanderers | Presidente Perón
- 8vos 5/5 Estudiantes 2-1 Santa Fe | Ciudad de La Plata; 12/5 Santa Fe 2-0 Estudiantes | El Campín
- 4tos 21/5 River 0-1 Cruzeiro | Monumental; 27/5 Cruzeiro 0-3 River | Mineirão
- 4tos 21/5 Guaraní 1-0 Racing | Defensores del Chaco; 28/5 Racing 0-0 Guaraní | Presidente Perón
- SF 14/7 21:00 River 2-0 Guaraní | Monumental; 21/7 20:00 Guaraní 1-1 River | Defensores del Chaco
- **F ida 29/7/2015 20:00 (UTC-5): Tigres 0-0 River | Estadio Universitario, Monterrey (San Nicolás de los Garza)**
- **F vuelta 5/8/2015 22:00: River 3-0 Tigres (descanso 1-0) | Monumental. River campeón.**
- Fuentes: W, E (ids 431453 y 431452) y Y.

### 2016
Fase previa: 02/02 Huracán 1-0 Caracas; 04/02 Puebla 2-2 Racing; 10/02 Caracas 2-1 Huracán; 11/02 Racing 1-0 Puebla.
- 8vos 26/4 Huracán 0-0 Atlético Nacional | Ducó; 3/5 Atlético Nacional 4-2 Huracán | Atanasio Girardot
- 8vos 27/4 Grêmio 0-1 Rosario Central | Arena do Grêmio; 5/5 Central 3-0 Grêmio | Gigante de Arroyito
- 8vos 27/4 Racing 0-0 Atlético Mineiro | Presidente Perón; 4/5 Atlético Mineiro 2-1 Racing | Independência
- 8vos 28/4 Independiente del Valle 2-0 River | Atahualpa, Quito; 4/5 River 1-0 Independiente del Valle | Monumental
- 8vos 28/4 Cerro 1-2 Boca | Defensores del Chaco; 5/5 Boca 3-1 Cerro | La Bombonera
- 4tos 12/5 Central 1-0 Atlético Nacional | Arroyito; 19/5 Atlético Nacional 3-1 Central | Atanasio Girardot
- 4tos 12/5 Nacional (Uruguay) 1-1 Boca | Gran Parque Central; 19/5 Boca 1-1 Nacional (pen 4-3) | La Bombonera
- SF 7/7 Independiente del Valle 2-1 Boca | Atahualpa; 14/7 Boca 2-3 Independiente del Valle | La Bombonera

### 2017
Fase 2: 01/02 (UTC) Atlético Tucumán 2-2 El Nacional; 08/02 El Nacional 0-1 Tucumán.
Fase 3: 16/02 Junior 1-0 Tucumán; 23/02 Tucumán 3-1 Junior.
- 8vos 4/7 Guaraní 0-2 River | Defensores del Chaco; 8/8 River 1-1 Guaraní | Monumental
- 8vos 6/7 Emelec 0-1 San Lorenzo | Capwell; 10/8 San Lorenzo 0-1 Emelec (pen 5-4) | Pedro Bidegain
- 8vos 6/7 The Strongest 1-1 Lanús | Hernando Siles; 8/8 Lanús 1-0 The Strongest | Ciudad de Lanús
- 8vos 4/7 Godoy Cruz 0-1 Grêmio | Malvinas Argentinas; 9/8 Grêmio 2-1 Godoy Cruz | Arena do Grêmio
- 4tos 14/9 Wilstermann 3-0 River | Félix Capriles; 21/9 River 8-0 Wilstermann | Monumental
- 4tos 13/9 San Lorenzo 2-0 Lanús | Pedro Bidegain; 21/9 Lanús 2-0 San Lorenzo (pen 4-3) | Ciudad de Lanús
- SF 24/10/2017 19:15 River 1-0 Lanús | Monumental; 31/10 21:15 Lanús 4-2 River (descanso 1-2) | Ciudad de Lanús
- **F ida 22/11/2017 21:45 (hora local de Porto Alegre): Grêmio 1-0 Lanús | Arena do Grêmio**
- **F vuelta 29/11/2017 20:45: Lanús 1-2 Grêmio (descanso 0-2) | Estadio Ciudad de Lanús. Grêmio campeón.**
- Fuentes: W, E (ids 498269 y 498268) y Y.

### 2018
Fase 2: 31/01 Banfield 1-1 Independiente del Valle; 07/02 Independiente del Valle 2-2 Banfield.
Fase 3: 14/02 Banfield 2-2 Nacional; 22/02 Nacional 1-0 Banfield.
- 8vos 9/8 Racing 0-0 River | El Cilindro; 29/8 River 3-0 Racing | Monumental
- 8vos 21/8 Independiente 3-0 Santos (**0-0 en cancha, ganado por resolución**) | Libertadores de América; 28/8 Santos 0-0 Independiente (**suspendido al minuto 81**) | Pacaembú
- 8vos 7/8 Estudiantes 2-1 Grêmio | Centenario, **Quilmes**; 28/8 Grêmio 2-1 Estudiantes (pen 5-3) | Arena do Grêmio
- 8vos 9/8 Atlético Tucumán 2-0 Atlético Nacional | Monumental José Fierro; 28/8 Atlético Nacional 1-0 Tucumán | Atanasio Girardot
- 8vos 8/8 Boca 2-0 Libertad | La Bombonera; 30/8 Libertad 2-4 Boca | Defensores del Chaco
- 4tos 19/9 Independiente 0-0 River | Libertadores de América; 2/10 River 3-1 Independiente | Monumental
- 4tos 18/9 Tucumán 0-2 Grêmio | José Fierro; 2/10 Grêmio 4-0 Tucumán | Arena do Grêmio
- 4tos 19/9 Boca 2-0 Cruzeiro | La Bombonera; 4/10 Cruzeiro 1-1 Boca | Mineirão
- SF 23/10 21:45 River 0-1 Grêmio | Monumental; 30/10 21:45 Grêmio 1-2 River | Arena do Grêmio
- SF 24/10 21:45 Boca 2-0 Palmeiras | La Bombonera; 31/10 21:45 Palmeiras 2-2 Boca | Allianz Parque
- **F ida 11/11/2018 16:00 (UTC-3; ESPN 19:00Z): Boca 2-2 River (descanso 2-1) | La Bombonera.** Estaba programada para el sábado 10/11 a las 17:00 y se pasó al día siguiente por lluvia.
- **F vuelta 9/12/2018 20:30 hora de Madrid (ESPN 19:30Z): River 3-1 Boca, en prórroga (1-1 a los 90 minutos; descanso 0-1) | Estadio Santiago Bernabéu, Madrid, sede neutral. River campeón, global 5-3.** Estaba programada para el 24/11 en el Monumental y se suspendió por la agresión al micro de Boca.
- Fuentes: W, https://es.wikipedia.org/wiki/Final_de_la_Copa_Libertadores_2018, E (ids 528145 y 528144; estado STATUS_FINAL_AET, estadio "Estadio Bernabéu") y Y.

### 2019
Fase 2: 06/02 Talleres 2-0 São Paulo; 13/02 São Paulo 0-0 Talleres.
Fase 3: 20/02 Talleres 2-2 Palestino; 27/02 Palestino 2-1 Talleres.
- 8vos 23/7 River 0-0 Cruzeiro | Monumental; 30/7 Cruzeiro 0-0 River (pen 2-4) | Mineirão
- 8vos 24/7 San Lorenzo 0-0 Cerro | Nuevo Gasómetro; 31/7 Cerro 2-1 San Lorenzo | General Pablo Rojas
- 8vos 24/7 Athletico Paranaense 0-1 Boca | Arena da Baixada; 31/7 Boca 2-0 Athletico | La Bombonera
- 8vos 23/7 Godoy Cruz 2-2 Palmeiras | Malvinas Argentinas; 30/7 Palmeiras 4-0 Godoy Cruz | Allianz Parque
- 4tos 22/8 River 2-0 Cerro | Monumental; 29/8 Cerro 1-1 River | General Pablo Rojas
- 4tos 21/8 LDU 0-3 Boca | Rodrigo Paz Delgado; 28/8 Boca 0-0 LDU | La Bombonera
- SF 1/10/2019 21:30 River 2-0 Boca | Monumental; 22/10 21:30 Boca 1-0 River | La Bombonera
- **F 23/11/2019 15:00 (UTC-5; ESPN 20:00Z): Flamengo 2-1 River (descanso 0-1) | Estadio Monumental "U", Lima, partido único.** La sede original era Santiago.
- Fuentes: W, E (id 558754) y Y.

### 2020
Fase 2: 06/02 The Strongest 2-0 Atlético Tucumán; 13/02 Tucumán 2-0 The Strongest (pen 6-5).
Fase 3: 19/02 Medellín 1-0 Tucumán; 26/02 Tucumán 1-0 Medellín (pen 2-4).
- River jugó de local en el **Estadio Libertadores de América**.
- 8vos 24/11 Athletico 1-1 River | Arena da Baixada; 1/12 River 1-0 Athletico | Libertadores de América
- 8vos 2/12 Internacional 0-1 Boca | Beira-Rio; 9/12 Boca 0-1 Internacional (pen 5-4) | La Bombonera
- 8vos 24/11 Racing 1-1 Flamengo | Presidente Perón; 1/12 Flamengo 1-1 Racing (pen 3-5) | Maracaná
- 4tos 10/12 River 2-0 Nacional | Libertadores de América; 17/12 Nacional 2-6 River | Gran Parque Central
- 4tos 16/12 Racing 1-0 Boca | Presidente Perón; 23/12 Boca 2-0 Racing | La Bombonera
- SF 5/1/2021 21:30 River 0-3 Palmeiras | Libertadores de América; 12/1/2021 Palmeiras 0-2 River | Allianz Parque
- SF 6/1/2021 19:15 Boca 0-0 Santos | La Bombonera; 13/1/2021 Santos 3-0 Boca | Vila Belmiro

### 2021
Fase 2: 11/03 (UTC) U. de Chile 1-1 San Lorenzo; 18/03 San Lorenzo 2-0 U. de Chile.
Fase 3: 07/04 San Lorenzo 1-3 Santos; 14/04 Santos 2-2 San Lorenzo.
- 8vos 13/7 Boca 0-0 Atlético Mineiro | La Bombonera; 20/7 Atlético Mineiro 0-0 Boca (pen 3-1) | Mineirão
- 8vos 13/7 São Paulo 1-1 Racing | Morumbi; 20/7 Racing 1-3 São Paulo | El Cilindro
- 8vos 14/7 Vélez 1-0 Barcelona | Amalfitani; 21/7 Barcelona 3-1 Vélez | Monumental, Guayaquil
- 8vos 14/7 Defensa 0-1 Flamengo | Norberto Tomaghello; 21/7 Flamengo 4-1 Defensa | Mané Garrincha, Brasilia
- 8vos 14/7 River 1-1 Argentinos | Monumental; 21/7 Argentinos 0-2 River | Diego Armando Maradona
- 4tos 11/8 River 0-1 Atlético Mineiro | Monumental; 18/8 Atlético Mineiro 3-0 River | Mineirão

### 2022
Fase 2: 24/02 Audax 1-0 Estudiantes; 03/03 Estudiantes 2-0 Audax.
Fase 3: 09/03 Everton 0-1 Estudiantes; 16/03 Estudiantes 1-0 Everton.
- 8vos 30/6 Fortaleza 1-1 Estudiantes | Castelão; 7/7 Estudiantes 3-0 Fortaleza | Jorge Luis Hirschi
- 8vos 28/6 Corinthians 0-0 Boca | Neo Química Arena; 5/7 Boca 0-0 Corinthians (pen 5-6) | La Bombonera
- 8vos 29/6 Vélez 1-0 River | Amalfitani; 6/7 River 0-0 Vélez | Monumental
- 8vos 29/6 Talleres 1-1 Colón | Kempes; 6/7 Colón 0-2 Talleres | Brigadier López
- 4tos 3/8 Vélez 3-2 Talleres | Amalfitani; 10/8 Talleres 0-1 Vélez | Kempes
- 4tos 4/8 Athletico 0-0 Estudiantes | Arena da Baixada; 11/8 Estudiantes 0-1 Athletico | Hirschi
- SF 31/8 Vélez 0-4 Flamengo | Amalfitani; 7/9 Flamengo 2-1 Vélez | Maracaná

### 2023
Fase 2: 23/02 (UTC) Boston River 0-0 Huracán; 01/03 Huracán 1-0 Boston River.
Fase 3: 10/03 Huracán 0-0 Sporting Cristal; 17/03 Sporting Cristal 1-0 Huracán.
- 8vos 3/8 Atlético Nacional 4-2 Racing | Atanasio Girardot; 10/8 Racing 3-0 Atlético Nacional | Presidente Perón
- 8vos 1/8 Argentinos 1-1 Fluminense | Diego Armando Maradona; 8/8 Fluminense 2-0 Argentinos | Maracaná
- 8vos 1/8 River 2-1 Internacional | Monumental; 8/8 Internacional 2-1 River (pen 9-8) | Beira-Rio
- 8vos 2/8 Nacional 0-0 Boca | Gran Parque Central; 9/8 Boca 2-2 Nacional (pen 4-2) | La Bombonera
- 4tos 23/8 Boca 0-0 Racing | La Bombonera; 30/8 Racing 0-0 Boca (pen 1-4) | Presidente Perón
- SF 28/9/2023 21:30 Boca 0-0 Palmeiras | La Bombonera; 5/10 21:30 Palmeiras 1-1 Boca (pen 2-4) | Allianz Parque
- **F 4/11/2023 17:00 (UTC-3; ESPN 20:00Z): Boca 1-2 Fluminense, en prórroga (1-1 a los 90 minutos) | Maracaná, Río de Janeiro, partido único.**
- Fuentes: W, E (id 688946; estado STATUS_FINAL_AET) y Y.

### 2024
Fase 2: 23/02 Godoy Cruz 0-1 Colo-Colo; 01/03 Colo-Colo 0-0 Godoy Cruz.
- 8vos 13/8 San Lorenzo 1-1 Atlético Mineiro | Pedro Bidegain; 20/8 Atlético Mineiro 1-0 San Lorenzo | Arena MRV
- 8vos 14/8 Talleres 0-1 River | Kempes; 21/8 River 2-1 Talleres | Monumental
- 4tos 17/9 Colo-Colo 1-1 River | Monumental, Santiago; 24/9 River 1-0 Colo-Colo | Monumental
- **SF 22/10/2024 21:30 (UTC-3): Atlético Mineiro 3-0 River | Arena MRV, Belo Horizonte**
- **SF 29/10/2024 21:30: River 0-0 Atlético Mineiro | Monumental**
- No hubo final con club argentino: Atlético Mineiro 1-3 Botafogo, 30/11, Monumental de Buenos Aires.
- Fuentes: W y E (ids 721537 y 721538). Y no trae estos resultados.

### 2025
Fase 2: 19/02 (UTC) Alianza Lima 1-0 Boca | Alejandro Villanueva; 26/02 (UTC) Boca 2-1 Alianza (pen 4-5) | La Bombonera. Confirmado en E y W.
- 8vos 12/8 Fortaleza 0-0 Vélez | Castelão; 19/8 Vélez 2-0 Fortaleza | Amalfitani
- 8vos 12/8 Peñarol 1-0 Racing | Campeón del Siglo; 19/8 Racing 3-1 Peñarol | El Cilindro
- 8vos 13/8 Cerro 0-1 Estudiantes | General Pablo Rojas; 20/8 Estudiantes 0-0 Cerro | Hirschi
- 8vos 14/8 Libertad 0-0 River | La Huerta; 21/8 River 1-1 Libertad (pen 3-1) | Monumental
- 4tos 16/9 Vélez 0-1 Racing | Amalfitani; 23/9 Racing 1-0 Vélez | El Cilindro
- 4tos 17/9 River 1-2 Palmeiras | Monumental; 24/9 Palmeiras 3-1 River | Allianz Parque
- 4tos 18/9 Flamengo 2-1 Estudiantes | Maracaná; 25/9 Estudiantes 1-0 Flamengo (pen 2-4) | Hirschi
- **SF 22/10/2025 21:30 (UTC-3): Flamengo 1-0 Racing | Maracaná**
- **SF 29/10/2025 21:30: Racing 0-0 Flamengo | El Cilindro.** ESPN da 00:50Z, es decir 21:50 hora argentina.
- No hubo final con club argentino: Palmeiras 0-1 Flamengo, 29/11, Lima.
- Fuentes: W y E (ids 759126 y 759128).

### 2026
Fase 2: 19/02 (UTC) Barcelona 0-1 Argentinos; 26/02 (UTC) Argentinos 0-1 Barcelona (pen 4-5) | Diego Armando Maradona. Las sedes no están confirmadas (punto 7.7).
- 8vos 11/8 Estudiantes 1-1 U. Católica (Chile) | Hirschi; 18/8 U. Católica 0-3 Estudiantes | Claro Arena, Santiago
- 8vos 13/8 Rosario Central 0-0 Corinthians | Arroyito; 20/8 Corinthians 1-0 Central | Neo Química Arena
- 8vos 12/8 Platense 1-1 Coquimbo Unido | Ciudad de Vicente López; 19/8 Coquimbo 0-0 Platense (pen 6-7) | Francisco Sánchez Rumoroso
- 8vos 11/8 Fluminense 0-0 Independiente Rivadavia | Maracaná; 18/8 Rivadavia 1-1 Fluminense (pen 4-5) | Malvinas Argentinas, Mendoza
- 4tos 9/9 Estudiantes 1-1 Corinthians | Hirschi; 16/9 Corinthians 0-1 Estudiantes | Neo Química Arena
- 4tos 8/9 Fluminense 2-0 Platense | Maracaná; 15/9 Platense 2-1 Fluminense | Ciudad de Vicente López
- **SF 15/10/2026 21:30 (UTC-3): Estudiantes 0-0 Flamengo | Estadio Jorge Luis Hirschi, La Plata**
- **SF 22/10/2026 21:30: Flamengo 0-0 Estudiantes (pen 2-3) | Maracaná**
- **F 28/11/2026 17:00 (UTC-3; ESPN 20:00Z): Palmeiras 1-0 Estudiantes (descanso 0-0; gol de Ramón Sosa a los 52 minutos) | Estadio Centenario, Montevideo, partido único. Estudiantes subcampeón.**
- Fuentes: W y E (ids 401912523, 401912521 y 401912519). Es posterior a mi fecha de corte, así que solo lo confirman W y E, que coinciden.

## 6. yorobot y ESPN, en resumen
- **yorobot `copa.l`:** sirve para 2008–2024 con fases previa, grupos y eliminatorias. No tiene 2025 ni 2026, y la final de 2024 falta (sin club argentino). Hay que corregir la etiqueta de River en 2016 y los partidos Talleres–Palestino de 2019, e ignorar las marcas "a.e.t." de las llaves que no son finales.
- **ESPN:** cubre todas las ediciones, de 2008 a 2026. Fechas en UTC.

## 7. Diferencias entre fuentes y casos especiales
1. **2015, Boca–River de octavos (vuelta, 14/5).** Se suspendió en el entretiempo, 0-0, por la agresión a los jugadores visitantes, y la Conmebol descalificó a Boca. Cada fuente lo registra distinto: W "0:0 (w/o.)", E STATUS_CANCELED 0-0 e Y "0-3 [awarded]".
2. **2018, Independiente 3-0 Santos (ida de octavos).** En cancha fue 0-0 (así lo da E) y se le dio ganado a Independiente (W e Y). La vuelta, Santos 0-0 Independiente, se suspendió al minuto 81.
3. **2017, grupos.** Chapecoense le ganó 2-1 a Lanús (así lo da E, que pone a Lanús como local) y el partido se le dio a Lanús 3-0 por mala inclusión de un jugador (W e Y).
4. **2016, cuartos.** ESPN tiene mal tres resultados: da 0-0 en Central–Atlético Nacional (fue 1-0), 0-0 en Atlético Nacional–Central (fue 3-1) y 0-0 en Boca–Nacional (fue 1-1, pen 4-3). Lo correcto lo confirman W e Y.
5. **Nombres y sedes en ESPN.** ESPN usa nombres de estadio actuales con patrocinio ("Mâs Monumental", "ueno Defensores del Chaco") también en años anteriores, y tiene errores de sede. Por ejemplo, la semifinal de 2013 en Belo Horizonte figura como "Estadio Independencia, Estelí". Conviene tomar el estadio de W y la hora de E.
6. **NO VERIFICADO: 2017.** La forma exacta del nombre "Copa Conmebol Libertadores-Bridgestone" está solo en W.
7. **NO VERIFICADO: 2026, sedes de Barcelona–Argentinos.** ESPN pone la ida en "Estadio Banco Pichincha, Quito", lo que parece un error de ciudad (Barcelona es de Guayaquil), y W no da el estadio. El orden de localías (ida en Ecuador) y los resultados sí coinciden en W y E.

No consulté en.wikipedia porque no hizo falta. Las peticiones a es.wikipedia fueron unas 21, con 2–3 segundos de pausa entre cada una, y no hubo errores 429.

## Para la memoria
No hay nada nuevo sobre el usuario. Del repositorio, que leí pero no modifiqué: data/sources.json ya declara `copa.l` como `onlyChilean: true` para 2000–2024.