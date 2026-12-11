Catálogo de clubes del fútbol argentino, Primera y B Nacional / Primera Nacional, 1990-91 a 2026

## 0. Fuentes y método

Cada dato lleva la clave de su fuente:

| Clave | URL | Qué aporta |
|---|---|---|
| [PBN] | https://es.wikipedia.org/w/index.php?title=Primera_B_Nacional&action=raw | Movilidad por temporada con Primera, B Metro y Argentino A/Federal A (1986-87 a 2027); temporadas en la categoría de los 116 clubes; equipos 2026; historia 2014-2026 |
| [ANX1] | https://es.wikipedia.org/w/index.php?title=Anexo:Equipos_participantes_de_la_Primera_División_de_Argentina&action=raw | Participaciones en Primera, última temporada, división actual, Primera 2026 |
| [RSSSF] | https://www.rsssf.org/tablesa/argclub.html | Nombre oficial, sede y niveles por temporada de cada club. Solo llega a 2022 |
| [CLA] | https://es.wikipedia.org/w/index.php?title=Anexo:Clásicos_del_fútbol_argentino&action=raw | Clásicos por provincia |
| [CLA2] | https://es.wikipedia.org/w/index.php?title=Clásicos_del_fútbol_argentino&action=raw | Clásicos principales y "otros clásicos destacados" |
| [T-año] | https://es.wikipedia.org/w/index.php?title=Campeonato_de_Primera_Nacional_2019-20&action=raw (lo mismo con _2021, _2023, _2024, _2025, _2026), Campeonato_de_Primera_B_Nacional_2014, _1996-97, _1997-98, Campeonato_Nacional_B_1994-95 | Zonas y formato de cada temporada |
| [ESPN1]/[ESPN2] | https://site.api.espn.com/apis/site/v2/sports/soccer/arg.1/teams y …/arg.2/teams | Nombres ESPN actuales: displayName, shortName, abreviatura, id |

- **Cómo armé la grilla.** Para 1990-91 a 2022 usé los niveles de [RSSSF]. Para 2023-2026 reconstruí los planteles hacia atrás desde las listas 2026 de [ANX1] y [PBN], aplicando las tablas de movilidad de [PBN].
- **Control.** El plantel de la Primera Nacional 2022 reconstruido (37 equipos) coincide exactamente con [RSSSF]. El conteo de temporadas por club también coincide con la tabla "Temporadas en la Primera B Nacional" de [PBN], contando las temporadas anteriores a 1990.
- **Errores de RSSSF que corregí con [PBN] o [T-año]:**
  - Unión jugó la B en 1992-93.
  - Argentinos jugó Primera en 2015 y 2016.
  - Racing (C) jugó la B en 1991-92 y 1992-93.
  - San Martín (SJ) jugó la Primera Nacional en 2020, 2021 y 2022.
  - Estudiantes (RC) jugó la Primera Nacional de 2019-20 a 2022.
  - Godoy Cruz ya estaba en la B en 1994-95: [T-1994-95] lo da como campeón del Torneo del Interior incorporado ese año, y RSSSF dice que llegó en 1995-96.
- **Cómo leer las tablas de movilidad de [PBN].**
  - En la tabla con Primera, la columna "Descendidos de Primera" de la fila X son los que juegan la B en la temporada X. "Ascendidos" son los que suben al terminar X.
  - En las tablas con la tercera categoría, "Ascendidos" entran en X y "Descendidos" bajan al final de X.
- **Temporada 2020.** Primera no tuvo liga (se jugó la Copa Diego Maradona). En la B hubo un torneo de transición.

Archivos en /tmp/claude-0/s/477615853797/scratchpad/clubes/:
- Fuentes descargadas: los .wiki de cada artículo, rsssf_argclub.html y espn_arg.1.json / espn_arg.2.json.
- Datos procesados:
  - grid.json: la grilla completa club × temporada, de 1990/91 a 2026.
  - parte1.txt: la historia de los 28 clubes.
  - clasicos_pairs.tsv: los 684 clásicos del anexo.
  - clasicos_temporadas.txt: las coincidencias de clásicos por temporada.
- Scripts en /tmp/claude-0/s/477615853797/scratchpad/scripts/.

---

## 1. Historia por categoría de los clubes grandes y tradicionales

Las temporadas van de 1990/91 a 2026. "Inferior" es la tercera categoría o menos (B Metro, Argentino A/Federal A, Argentino B). Fuentes: [RSSSF] y [PBN]; para 2023-26, [PBN] y [ANX1].

| Club | Primera | B Nac / PN | Inferior | Bajó al final de | Subió al final de |
|---|---|---|---|---|---|
| Boca Juniors | 1990/91–2026 (todas) | – | – | – | – |
| River Plate | 90/91–10/11, 12/13–2026 | 2011/12 | – | 2010/11 | 2011/12 |
| Racing Club | todas | – | – | – | – |
| Independiente | 90/91–12/13, 2014–2026 | 2013/14 | – | 2012/13 | 2013/14 |
| San Lorenzo | todas | – | – | – | – |
| Huracán | 90/91–98/99, 00/01–02/03, 07/08–10/11, 2015–2026 | 99/00, 03/04–06/07, 11/12–2014 | – | 98/99, 02/03, 10/11 | 99/00, 06/07, 2014 |
| Vélez Sarsfield | todas | – | – | – | – |
| Estudiantes (LP) | 90/91–93/94, 95/96–2026 | 1994/95 | – | 93/94 | 94/95 |
| Gimnasia (LP) | 90/91–10/11, 13/14–2026 | 11/12–12/13 | – | 10/11 | 12/13 |
| Newell's | todas | – | – | – | – |
| Rosario Central | 90/91–09/10, 13/14–2026 | 10/11–12/13 | – | 09/10 | 12/13 |
| Talleres (C) | 90/91–92/93, 94/95, 98/99–03/04, 16/17–2026 | 93/94, 95/96–97/98, 04/05–08/09, 13/14, 2016 | Argentino A / Federal A: 09/10–12/13, 2014–2015 | 92/93, 94/95, 03/04; a la 3.ª: 08/09, 13/14 | 93/94, 97/98, 16 (a Primera); a la B: 12/13, 2015 |
| Belgrano | 91/92–95/96, 98/99–01/02, 06/07, 11/12–18/19, 2023–26 | 90/91, 96/97–97/98, 02/03–05/06, 07/08–10/11, 19/20–2022 | – | 95/96, 01/02, 06/07, 18/19 | 90/91, 97/98, 05/06, 10/11, 2022 |
| Instituto | 99/00, 04/05–05/06, 2023–26 | 90/91–98/99, 00/01–03/04, 06/07–2022 | – | 99/00, 05/06 | 98/99, 03/04, 2022 |
| Colón | 95/96–13/14, 2015–2023 | 90/91–94/95, 2014, 2024–2026 | – | 13/14, 2023 | 94/95, 2014 |
| Unión | 90/91–91/92, 96/97–02/03, 11/12–12/13, 2015–26 | 92/93–95/96, 03/04–10/11, 13/14–2014 | – | 91/92, 02/03, 12/13 | 95/96, 10/11, 2014 |
| Lanús | 90/91, 92/93–2026 | 1991/92 | – | 90/91 | 91/92 |
| Banfield | 93/94–96/97, 01/02–11/12, 2014–26 | 90/91–92/93, 97/98–00/01, 12/13–13/14 | – | 96/97, 11/12 | 92/93, 00/01, 13/14 |
| Argentinos Jrs | 90/91–95/96, 97/98–01/02, 04/05–13/14, 2015–16, 17/18–2026 | 96/97, 02/03–03/04, 2014, 16/17 | – | 95/96, 01/02, 13/14, 2016 | 96/97, 03/04, 2014, 16/17 |
| Platense | 90/91–98/99, 2021–2026 | 99/00–01/02, 06/07–09/10, 18/19–2020 | B Metro: 02/03–05/06, 10/11–17/18 | 98/99; a B Metro: 01/02, 09/10 | a la B: 05/06, 17/18; a Primera: 2020 |
| Ferro Carril Oeste | 90/91–99/00 | 00/01, 03/04–2026 | B Metro: 01/02–02/03 | 99/00; a B Metro: 00/01 | 02/03 (a la B) |
| Chacarita | 99/00–03/04, 09/10, 17/18 | 94/95–98/99, 04/05–08/09, 10/11–11/12, 2015–16/17, 18/19–2026 | B Metro: 90/91–93/94, 12/13–2014 | 03/04, 09/10, 17/18; a B Metro: 11/12 | a la B: 93/94, 2014; a Primera: 98/99, 08/09, 16/17 |
| Quilmes | 91/92, 03/04–06/07, 10/11, 12/13–16/17 | 90/91, 92/93–02/03, 07/08–09/10, 11/12, 17/18–2026 | – | 91/92, 06/07, 10/11, 16/17 | 90/91, 02/03, 09/10, 11/12 |
| Atlético Tucumán | 09/10, 2016–2026 | 90/91–01/02, 08/09, 10/11–2015 | Argentino A: 02/03–07/08 | 09/10; a Arg. A: 01/02 | a la B: 07/08; a Primera: 08/09, 2015 |
| San Martín (T) | 92/93, 08/09, 18/19 | 90/91–91/92, 93/94–00/01, 06/07–07/08, 09/10–10/11, 16/17–17/18, 19/20–2026 | Arg. A 01/02 y 05/06; Arg. B 04/05; 02/03–03/04 sin dato en RSSSF (NO VERIFICADO); Arg. A/Fed. A 11/12–2016 | 92/93, 08/09, 18/19; a la 3.ª: 00/01, 10/11 | a la B: 05/06, 2016; a Primera: 91/92, 07/08, 17/18 |
| Godoy Cruz | 06/07, 08/09–2025 | 94/95–05/06, 07/08, 2026 | Liga mendocina / Torneo del Interior hasta 93/94 | 06/07, 2025 | 05/06, 07/08, 2026 (campeón PN 2026, juega Primera 2027) |
| Olimpo | 02/03–05/06, 07/08, 10/11–11/12, 13/14–17/18 | 96/97–01/02, 06/07, 08/09–09/10, 12/13, 18/19 | Regional hasta 94/95 (NO VERIFICADO el detalle); Arg. A 95/96; Federal A 19/20–2026 | 05/06, 07/08, 11/12, 17/18; a Fed. A: 18/19 | 01/02, 06/07, 09/10, 12/13 |
| Aldosivi | 2015–16/17, 18/19–2022, 2025–2026 | 96/97–99/00, 05/06–2014, 17/18, 2023–2024 | Arg. A 95/96, 00/01–04/05 | 16/17, 2022, 2026 (juega PN 2027); a Arg. A: 99/00 | 2014, 17/18, 2024 |

Notas:
- El detalle temporada por temporada de estos 28 clubes está en parte1.txt.
- Primera 2026, según [ANX1] y [PBN]: Boca, River, Racing, Independiente, San Lorenzo, Huracán, Vélez, Estudiantes (LP), Gimnasia (LP), Newell's, Central, Talleres, Belgrano, Instituto, Unión, Lanús, Banfield, Argentinos, Platense, Atlético Tucumán, Aldosivi, Tigre, Barracas, Defensa, Sarmiento (J), Central Córdoba (SdE), Riestra, Independiente Rivadavia, Gimnasia (M) y Estudiantes (RC).
- Bajan al final de 2026, según la fila "PN 2027" de [PBN]: Aldosivi y Estudiantes (RC).
- El segundo ascenso de la Primera Nacional 2026 (el ganador del reducido) todavía no figura en [PBN]: NO VERIFICADO.

---

## 2. Clubes que en 1990-91 a 2026 solo jugaron la B Nacional o Primera Nacional (nunca Primera)

Fuentes:
- Nombre oficial y sede: [RSSSF]. Para los clubes de 2023 en adelante: tabla "Equipos participantes" de [PBN].
- Temporadas: [RSSSF] y [PBN]. Todos los totales coinciden con la tabla de temporadas de [PBN].
- Variantes de nombre: [PBN], [RSSSF], [T-año] y [ESPN2].

**Directamente afiliados (AMBA, Rosario, provincia de Buenos Aires)**

| Nombre corto | Nombre oficial | Ciudad / estadio | Temporadas en la B (período) | Variantes de escritura |
|---|---|---|---|---|
| Almirante Brown | Club Almirante Brown | San Justo; cancha en Isidro Casanova | 90/91–97/98, 07/08, 10/11–13/14, 2021–2026 | "Alte Brown" [ESPN2]; Deportivo San Justo en 1952-55 [RSSSF] |
| Atlanta | Club Atlético Atlanta | CABA (Villa Crespo) | 90/91, 95/96–98/99, 11/12, 19/20–2026 | – |
| Brown (A) | Club Atlético Brown | Adrogué | 13/14, 2016–2024 | "Brown de Adrogué" [PBN]; "BROWN" [RSSSF] |
| Central Córdoba (R) | Club Atlético Central Córdoba | Rosario | 91/92–01/02 | – |
| Argentino (R) | Club Atlético Argentino | Rosario | 99/00 | – |
| Defensores de Belgrano | Club Atlético Defensores de Belgrano | CABA (Núñez) | 01/02–04/05, 18/19–2026 | "Defensores" [ESPN2] |
| Deportivo Laferrere | Club Social y Deportivo Laferrere | Gregorio de Laferrère | 90/91–94/95 | – |
| Deportivo Merlo | Club Social y Deportivo Merlo | Merlo (Parque San Martín) | 09/10–12/13 | – |
| Deportivo Morón | Club Deportivo Morón | Morón | 90/91–99/00, 17/18–2026 | "Morón" [ESPN2] |
| El Porvenir | Club El Porvenir | Gerli | 98/99–05/06 | – |
| Estudiantes (BA) | Club Atlético Estudiantes | Caseros | 96/97–98/99, 00/01, 19/20–2026 | "Estudiantes de Caseros"; "Estudiantes (Buenos Aires)" [ESPN2] |
| Flandria | Club Social y Deportivo Flandria | Jáuregui (Luján) | 16/17–17/18, 2022–2023 | – |
| Ituzaingó | Club Atlético Ituzaingó | Ituzaingó | 92/93–93/94 | – |
| Sacachispas | Sacachispas Fútbol Club | CABA | 2022 | – |
| San Miguel | Club Atlético San Miguel | San Miguel; cancha en Los Polvorines | 97/98–00/01, 2024–2026 | – |
| San Telmo | Club Atlético San Telmo | CABA; cancha en Dock Sud | 2021–2026 | – |
| Sportivo Italiano | Club Sportivo Italiano | Ciudad Evita | 90/91–94/95, 96/97–97/98, 09/10 | "Deportivo Italiano" (1978-2003) [RSSSF][PBN] |
| Talleres (RdE) | Club Atlético Talleres | Remedios de Escalada | 90/91–94/95, 2024–2025 | – |
| Tristán Suárez | Club Social y Deportivo Tristán Suárez | Tristán Suárez (Ezeiza) | 2021–2026 | "T. Suárez" [ESPN2] |
| Villa Dálmine | Club Villa Dálmine | Campana | 90/91–92/93, 2015–2023 | "Atlético Campana" (1995-2000) [RSSSF] |
| Villa San Carlos | Club Social y Deportivo Villa San Carlos | Berisso | 13/14 | – |
| Defensores Unidos | Club Atlético Defensores Unidos (de Zárate) | Zárate | 2023–2025 | "CADU" (NO VERIFICADO) |
| Colegiales | Club Atlético Colegiales | Munro | 2025–2026 | – |
| Acassuso | Club Atlético Acassuso | Boulogne (San Isidro) | 2026 | – |
| Ferrocarril Midland | Club Atlético Ferrocarril Midland | Libertad (Merlo) [PBN] | 2026 | "Midland" [ESPN2] |

**Indirectamente afiliados (interior)**

| Nombre corto | Nombre oficial | Ciudad | Temporadas en la B (período) | Variantes de escritura |
|---|---|---|---|---|
| Agropecuario | Club Agropecuario Argentino | Carlos Casares | 17/18–2026 | – |
| Almirante Brown (A) | Club Atlético Almirante Brown | Arrecifes | 97/98–02/03 | – |
| Alvarado | Club Atlético Alvarado | Mar del Plata | 19/20–2025 | – |
| Atlético Paraná | Club Atlético Paraná | Paraná | 2015–16/17 | – |
| Ben Hur | Club Sportivo Ben Hur | Rafaela | 05/06–07/08 | – |
| Boca Unidos | Club Atlético Boca Unidos | Corrientes | 09/10–17/18 | – |
| CAI | Comisión de Actividades Infantiles | Comodoro Rivadavia | 02/03–10/11 | – |
| Central Norte (S) | Club Atlético Central Norte | Salta | 2025–2026 | – |
| Chaco For Ever | Club Atlético Chaco For Ever | Resistencia | 91/92–93/94, 96/97–97/98, 2022–26 | No entra en esta lista: jugó Primera 1990/91 |
| Cipolletti | Club Atlético Cipolletti | Cipolletti | 90/91, 96/97–00/01 | – |
| Ciudad de Bolívar | [RSSSF] da "Club Círculo Italiano"; [PBN] enlaza "Club Ciudad de Bolívar" (NO VERIFICADO cuál es el oficial) | San Carlos de Bolívar | 2026 | "Ciudad Bolívar" [ESPN2] |
| Deportivo Madryn | Club Social y Deportivo Madryn | Puerto Madryn | 2022–2026 | "Dep. Madryn" |
| Deportivo Maipú | Club Deportivo Maipú | Maipú (Mendoza) | 90/91–91/92, 2021–2026 | "Maipú" [ESPN2] |
| Desamparados | Club Sportivo Desamparados | San Juan | 11/12 | – |
| Douglas Haig | Club Atlético Douglas Haig | Pergamino | 90/91–98/99, 12/13–16/17 | – |
| General Paz Juniors | Club Atlético General Paz Juniors | Córdoba | 00/01 | – |
| Gimnasia (CdU) | Club Gimnasia y Esgrima | Concepción del Uruguay | 96/97, 98/99–03/04 | "Gimnasia (ER)" en [T-1996-97] |
| Guaraní Antonio Franco | Club Deportivo Guaraní Antonio Franco | Posadas | 2014–2015 | – |
| Güemes | Club Atlético Güemes | Santiago del Estero | 2021–2026 | "Güemes (SdE)" [PBN] |
| Guillermo Brown | Club Atlético Almirante Guillermo Brown | Puerto Madryn | 11/12, 2015–2024 | – |
| Juventud Antoniana | Centro Juventud Antoniana | Salta | 96/97, 98/99–05/06 | – |
| Juventud Unida (G) | Club Atlético Juventud Unida | Gualeguaychú | 2015–17/18 | – |
| Juventud Unida Universitario | Club Atlético Juventud Unida Universitario | San Luis | 2016 | – |
| Mitre (SdE) | Club Atlético Mitre | Santiago del Estero | 17/18–2026 | "Mitre (SE)" [ESPN2] |
| Racing (C) | Club Atlético Racing | Córdoba (Nueva Italia) | 90/91–92/93, 99/00–01/02, 04/05, 2023–2026 | "Racing (Córdoba)" [ESPN2]. Su última temporada en Primera fue 1989-90 [ANX1] |
| Ramón Santamarina | Club y Biblioteca Ramón Santamarina | Tandil | 2014–2022 | "Deportivo Santamarina" (1998-2010) [RSSSF]; "Santamarina" |
| San Martín (M) | Club Atlético San Martín | San Martín (Mendoza) | 97/98–05/06 | – |
| Sportivo Belgrano | Club Sportivo Belgrano | San Francisco (Córdoba) | 13/14–2015 | – |
| Sportivo Estudiantes (SL) | Club Sportivo Estudiantes | San Luis | 2015–17/18 | "Estudiantes (SL)" [RSSSF] |
| Unión (MdP) | Club Atlético Unión | Mar del Plata | 2015 | – |
| Villa Mitre | Club Villa Mitre | Bahía Blanca | 99/00–01/02, 06/07 | – |

**Clubes de tu lista de ejemplo que no entran (sí jugaron Primera en el período), según [RSSSF], [PBN] y [ANX1]:**

| Club | Temporadas en Primera |
|---|---|
| Ferro | hasta 99/00 |
| Chacarita | 99/00–03/04, 09/10, 17/18 |
| Atlético de Rafaela | 03/04, 11/12–16/17 |
| All Boys | 10/11–13/14 |
| Nueva Chicago | 01/02–03/04, 06/07, 2015 |
| Crucero del Norte | 2015 |
| Los Andes | 00/01 |
| Almagro | 00/01, 04/05 |
| Temperley | 2015–17/18 |
| Huracán (TA) | 04/05 |
| Tiro Federal (R) | 05/06 |
| Gimnasia (J) | 94/95–99/00, 05/06–08/09 |
| Gimnasia y Tiro | 93/94, 97/98 |
| Deportivo Español | hasta 97/98 |
| Mandiyú | hasta 94/95 |
| Huracán Corrientes | 96/97 |
| Chaco For Ever | 90/91 |
| Riestra | desde 2024 |
| Independiente Rivadavia | desde 2024 |
| Gimnasia (M) | 2026 |
| Estudiantes (RC) | 2026 |
| Barracas | desde 2022 |

**Huracán Las Heras nunca jugó la B Nacional.** No figura entre los 116 clubes de la tabla de temporadas de [PBN]; según [RSSSF], solo llegó a la tercera categoría (2017/18–2022).

Bajan al final de 2026, según [PBN]:
- A la B Metro: Acassuso, San Miguel y Nueva Chicago.
- Al Federal A: Güemes.
- Suben a la Primera Nacional 2027: Excursionistas (de la B Metro) y San Martín (F) (del Federal A).

---

## 3. Homónimos y nombres que se confunden

Recomendación general: usar como clave el id interno más el nombre oficial y la ciudad, y mostrar al hincha el nombre corto con sufijo, que es la convención de [PBN] y [ANX1].

| Grupo | Clubes en Primera/B en el período | Forma recomendada de distinguirlos | Notas |
|---|---|---|---|
| Gimnasia y Esgrima | La Plata; Jujuy; Mendoza; Concepción del Uruguay | Gimnasia (LP) / (J) / (M) / (CdU) | ESPN: "Gimnasia La Plata", "Gimnasia y Esgrima (Jujuy)", "Gimnasia (Mendoza)". [T-1996-97] escribe "Gimnasia (ER)" para la de Concepción del Uruguay |
| Gimnasia y Tiro | Salta | Gimnasia y Tiro (S) | No es un "Gimnasia y Esgrima". ESPN: "Gimnasia y Tiro (Salta)", abreviatura GYT. Existe además Gimnasia y Tiro de Orán, que no jugó la B [CLA] |
| San Martín | San Juan; Tucumán; San Martín de Mendoza | San Martín (SJ) / (T) / (M) | Los tres se llaman "Club Atlético San Martín" [RSSSF]. ESPN usa la abreviatura SAN para San Martín (T), San Miguel y San Telmo, y SMSJ para San Juan. Hay además San Martín (F), que sube a la PN 2027 [PBN] |
| Central Córdoba | Santiago del Estero; Rosario | Central Córdoba (SdE) / (R) | El de Rosario solo jugó la B (91/92–01/02). ESPN: "Central Córdoba (Santiago del Estero)" |
| Instituto | Córdoba | Instituto (C) | Su nombre oficial también contiene "Central Córdoba": Instituto Atlético Central Córdoba [RSSSF] |
| Talleres | Córdoba; Remedios de Escalada | Talleres (C) / Talleres (RdE) | Ambos se llaman "Club Atlético Talleres". Otros Talleres (Perico, Frías) nunca jugaron la B |
| Racing | Racing Club (Avellaneda); Club Atlético Racing (Córdoba) | Racing Club / Racing (C) | ESPN: "Racing Club" y "Racing (Córdoba)" |
| Estudiantes | La Plata (Club Estudiantes de La Plata); Caseros (Club Atlético Estudiantes); Río Cuarto (Asociación Atlética Estudiantes); San Luis (Club Sportivo Estudiantes) | Estudiantes (LP) / (BA) / (RC) / Sportivo Estudiantes (SL) | ESPN usa la abreviatura EST para LP y BA a la vez |
| Brown | Brown de Adrogué (Club Atlético Brown); Guillermo Brown de Puerto Madryn (Club Atlético Almirante Guillermo Brown); Almirante Brown de San Justo; Almirante Brown de Arrecifes | Brown (A); Guillermo Brown (PM); Almirante Brown; Almirante Brown (A) | Cuidado: el nombre oficial del de Puerto Madryn empieza con "Almirante". En las fuentes "Brown (A)" es Adrogué y "Almirante Brown (A)" es Arrecifes. Recomiendo "Almirante Brown (Arr)" para el de Arrecifes. ESPN usa ALM para Almirante Brown y para Almagro |
| Belgrano | Belgrano (Córdoba); Defensores de Belgrano (CABA); Sportivo Belgrano (San Francisco) | Belgrano (C) / Defensores de Belgrano / Sportivo Belgrano | Existe también Defensores de Belgrano de Villa Ramallo, que jugó la tercera categoría desde 2011/12 y nunca la B [RSSSF][CLA]. Hay que distinguirlo del porteño |
| Quilmes | Quilmes Atlético Club; Argentino de Quilmes | Quilmes / Argentino de Quilmes | Argentino de Quilmes no jugó ni Primera ni la B en el período: tercera y cuarta categoría [RSSSF] |
| Argentino | Argentino (Rosario) jugó la B en 99/00 | Argentino (R) | Otros "Argentino" (Merlo, Quilmes) solo en categorías inferiores |
| Paraná | Patronato; Atlético Paraná | Patronato / Atlético Paraná | Coincidieron en la B 2015. Nombre oficial de Patronato: Club Atlético Patronato de la Juventud Católica |
| Deportivo Español | Club Deportivo Español de Buenos Aires | Deportivo Español | Primera hasta 97/98, B en 98/99–99/00 y 02/03 [RSSSF] |
| Sportivo Italiano | Club Sportivo Italiano | Sportivo Italiano | Se llamó "Deportivo Italiano" entre 1978 y 2003, nombre que usan [PBN] y [RSSSF] |
| Atlético / Sportivo / Deportivo | Atlético Tucumán, Atlético de Rafaela, Atlético Paraná; Sportivo Italiano, Sportivo Belgrano, Sportivo Estudiantes; Deportivo Morón, Maipú, Madryn, Merlo, Laferrere, Riestra, Español | Mantener el prefijo cuando forma parte del nombre corto habitual: Atlético Tucumán, Deportivo Morón | ESPN escribe "Atletico Rafaela" sin tilde y con shortName "Rafaela"; [PBN] escribe "Atlético de Rafaela". "Deportivo Maipú" y "Deportivo Morón" aparecen en ESPN como "Maipú" y "Morón" |
| Huracán | Huracán (CABA); Huracán (Tres Arroyos); Huracán Corrientes | Huracán / Huracán (TA) / Huracán Corrientes | Huracán Las Heras nunca jugó la B |
| Independiente | Independiente (Avellaneda); Independiente Rivadavia (Mendoza) | Independiente / Ind. Rivadavia | ESPN usa la abreviatura RIV para Ind. Rivadavia y para River |
| Unión | Unión (Santa Fe); Unión (Mar del Plata) | Unión (SF) / Unión (MdP) | – |
| Colón | Colón (Santa Fe) | Colón (SF) | ESPN usa COL para Colón y Colegiales |
| Ferro | Ferro Carril Oeste (CABA); Ferrocarril Midland | Ferro / Midland | En la B 1986-88 también estuvo Ferro Carril Oeste de General Pico, antes del período |
| Juventud Unida | Gualeguaychú; Universitario (San Luis) | Juventud Unida (G) / JUU (San Luis) | – |
| Mitre | Mitre (Santiago del Estero); Villa Mitre (Bahía Blanca) | Mitre (SdE) / Villa Mitre | Mitre de Salta jugó solo la cuarta categoría [RSSSF] |
| Sarmiento | Sarmiento (Junín) | Sarmiento (J) | Sarmiento de Resistencia y otros, solo en categorías inferiores |

Los nombres en ESPN son los de [ESPN1] y [ESPN2]. Sus ids sirven como clave externa: por ejemplo Boca 5, Atlanta 10146, Chacarita 6, Ferro 9743, Quilmes 2741, San Martín (T) 17814, San Martín (SJ) 7845, Racing (C) 19145, Midland 10109. La API solo devuelve los planteles actuales de arg.1 (30 equipos) y arg.2 (36 equipos).

---

## 4. Clásicos con partidos en Primera o B Nacional en el período

- **Cómo lo deduje.** Saqué las temporadas en que ambos clubes jugaron la misma categoría cruzando las grillas de [RSSSF], [PBN] y [ANX1].
- **Zonas.** Las temporadas de la B con zonas las revisé con [T-año]. "[zonas distintas]" significa que en la fase regular estaban en grupos diferentes, así que no hay partido de liga confirmado. Pudo haber cruces en finales o en el reducido: NO VERIFICADO.
- **Formatos de la B que afectan los cruces:**
  - 1996/97: cuatro zonas, más dos partidos interzonales "generalmente clásicos" según [T-1996-97]. No verifiqué cuáles.
  - 1997/98 a 2000/01: una zona metropolitana y otra del interior, todos contra todos [T-1997-98][PBN].
  - 2020: formato especial, zonas NO VERIFICADAS.
  - 2022: zona única.
- **Partidos concretos.** No verifiqué resultados ni fechas de partidos; las coincidencias de temporada son deducidas.

**Clásicos que figuran en [CLA] o [CLA2]**

| Clásico (denominación) | Fuente de la rivalidad | Coincidieron en Primera | Coincidieron en la B Nac / PN |
|---|---|---|---|
| Atlanta–Chacarita (de Villa Crespo) | [CLA][CLA2] | – | 95/96, 96/97 [zonas distintas], 97/98, 98/99, 11/12, 19/20 [zonas distintas], 2020, 2021, 2022, 2023, 2024 [zonas distintas], 2025 [zonas distintas], 2026 |
| Ferro–Vélez (del oeste) | [CLA][CLA2] | 90/91–99/00 | – |
| Banfield–Los Andes | [CLA] | – | 97/98, 98/99, 99/00 |
| Banfield–Lanús (del Sur) | [CLA][CLA2] | 93/94–96/97, 01/02–11/12, 2014–2026 | 91/92 |
| Los Andes–Temperley (de Lomas) | [CLA2] | – | 96/97 [zonas distintas], 99/00, 18/19, 2025 y 2026 [zonas distintas] |
| All Boys–Atlanta | [CLA2] | – | 95/96–98/99, 2020, 2022, 2025; en zonas distintas: 19/20, 2021, 2023, 2024, 2026 |
| All Boys–Nueva Chicago | [CLA][CLA2] | – | 93/94–95/96, 97/98–00/01, 2016, 16/17, 17/18, 2020, 2022, 2023; en zonas distintas: 96/97, 2014, 19/20, 2021, 2024, 2025, 2026 |
| Almagro–Estudiantes (BA) (de Tres de Febrero) | [CLA][CLA2] | – | 97/98, 98/99, 2020, 2022; en zonas distintas: 96/97, 19/20, 2021, 2023–2026 |
| Almirante Brown–Deportivo Morón (del oeste del GBA) | [CLA][CLA2] | – | 90/91–95/96, 97/98, 2022–2026; en zonas distintas: 96/97, 2021 |
| Argentinos–Platense | [CLA][CLA2] | 90/91–95/96, 97/98, 98/99, 2021–2026 | – (cuando Platense jugó la B, Argentinos estaba en Primera, y viceversa) |
| Platense–Tigre (de la Zona Norte) | [CLA][CLA2] | 2022–2026 | 99/00, 00/01, 01/02, 06/07, 2020; 19/20 [zonas distintas] |
| Arsenal–El Porvenir | [CLA] | – | 98/99–01/02 |
| Riestra–Sacachispas (malevo) | [CLA] | – | 2022 |
| Defensores Unidos–Villa Dálmine | [CLA] | – | 2023 [zonas distintas] |
| Huracán–San Lorenzo | [CLA][CLA2] | 90/91–98/99, 00/01–02/03, 07/08–10/11, 2015–2026 | Nunca: San Lorenzo jugó siempre en Primera |
| Instituto–Racing (C) | [CLA][CLA2] | – | 90/91, 00/01, 01/02. [CLA2] confirma que el último partido oficial fue en la B 2001-02. En 2023-26 Racing (C) está en la PN e Instituto en Primera |
| Belgrano–Talleres (C) (cordobés) | [CLA][CLA2] | 91/92, 92/93, 94/95, 98/99–01/02, 16/17–18/19, 2023–2026 | 96/97 [zonas distintas, posible interzonal: NO VERIFICADO], 97/98 (además jugaron la final del campeonato, según [PBN]), 04/05, 05/06, 07/08, 08/09 |
| Atlético Tucumán–San Martín (T) (tucumano) | [CLA][CLA2] | 18/19 | 90/91, 91/92, 93/94–95/96, 97/98–00/01, 10/11; 96/97 [zonas distintas] |
| Colón–Unión (santafesino) | [CLA][CLA2] | 96/97–02/03, 11/12, 12/13, 2015–2023 | 92/93, 93/94, 94/95; 2014 [zonas distintas: Colón en la A, Unión en la B, según T-2014] |
| Gimnasia (M)–Independiente Rivadavia (mendocino) | [CLA][CLA2] | 2026 | 2015, 18/19, 2020, 2022; en zonas distintas: 19/20, 2021, 2023 |
| Godoy Cruz–San Martín (SJ) (de Cuyo) | [CLA2] | 11/12, 12/13, 2015–18/19, 2025 | 94/95 [NO VERIFICADO: San Martín (SJ) no estaba en la B ese año según RSSSF], 95/96, 97/98–05/06; en zonas distintas: 96/97, 2026 |
| Deportivo Madryn–Guillermo Brown (de Puerto Madryn) | [CLA] | – | 2022; 2023 y 2024 [zonas distintas] |
| Estudiantes (LP)–Gimnasia (LP) (platense) | [CLA][CLA2] | todas menos 94/95, 11/12 y 12/13 | – |
| Newell's–Central (rosarino) | [CLA][CLA2] | todas menos 10/11–12/13 | – |
| Boca–River (Superclásico) | [CLA][CLA2] | todas menos 11/12 | – |
| Independiente–Racing (de Avellaneda) | [CLA][CLA2] | todas menos 13/14 | – |

**Clásicos de [CLA] que no se cruzaron en Primera ni en la B en el período**

| Clásico | Por qué no se cruzaron |
|---|---|
| Gimnasia (J)–Altos Hornos Zapla (clásico jujeño) [CLA] | Zapla no aparece entre los clubes que jugaron la B ([PBN]) |
| Deportivo Español–Sportivo Italiano (de las colectividades) [CLA] | Nunca coincidieron en la misma categoría entre Primera y la B |
| Central Norte–Juventud Antoniana (salteño) [CLA] | Central Norte jugó la B en 2025-26; Juventud Antoniana, en 1996-2006 |
| Central Córdoba (SdE)–Güemes (del oeste santiagueño) [CLA] | No coincidieron |
| Chaco For Ever–Sarmiento (chaqueño) [CLA] | Sarmiento de Resistencia nunca jugó la B |
| Defensores de Belgrano–Excursionistas (del Bajo) [CLA] | Excursionistas sube recién para la PN 2027 [PBN] |
| Quilmes–Argentino de Quilmes [CLA] | Argentino de Quilmes no jugó la B en el período |

**Rivalidades conocidas que no figuran en [CLA] ni en [CLA2]: la rivalidad está NO VERIFICADA (las temporadas en común sí salen de la grilla)**

| Par | Temporadas en común |
|---|---|
| Belgrano–Instituto | Primera 99/00 y 2023–26. B: 90/91, 97/98, 02/03, 03/04, 07/08–10/11, 2020, 2022; en zonas distintas: 96/97, 19/20, 2021 |
| Instituto–Talleres (C) | Primera 99/00 y 2023–26. B: 93/94, 95/96–97/98, 06/07–08/09, 13/14, 2016 |
| Racing (C)–Belgrano | B 90/91, 04/05 |
| Racing (C)–Talleres (C) | B 04/05 |
| Gimnasia y Tiro–Juventud Antoniana (Salta) | B 98/99, 99/00; 96/97 [zonas distintas] |
| Gimnasia y Tiro–Central Norte | PN 2025 y 2026 [zonas distintas] |
| Olimpo–Villa Mitre (Bahía Blanca) | B 99/00, 00/01, 01/02, 06/07 |
| Aldosivi–Alvarado (Mar del Plata) | PN 2023 y 2024 [zonas distintas] |
| Mitre–Güemes (Santiago del Estero) | PN 2022; en zonas distintas: 2021, 2023–2026 |
| Central Córdoba (SdE)–Mitre | B 18/19 |
| Patronato–Atlético Paraná | B 2015 |
| Atlético de Rafaela–Ben Hur | B 05/06–07/08 |
| Quilmes–Arsenal | Primera 03/04–06/07, 10/11, 12/13–16/17. B: 92/93–01/02, 18/19, 2024, 2025 |
| Chacarita–Platense | B 06/07–08/09, 18/19, 2020; 19/20 [zonas distintas] |

**Otras notas sobre tus ejemplos**
- Huracán–San Lorenzo nunca se cruzaron en la B.
- Colón y Unión sí coincidieron en la B: en 1992/93–1994/95, en zona única. En 2014 estaban en zonas distintas.
- Talleres y Belgrano coincidieron en la B en 1996/97–1997/98 y en 2004/05–2005/06 y 2007/08–2008/09.

---

## 5. Advertencias para el catálogo
1. [RSSSF] llega solo hasta 2022 y tiene errores puntuales, que corregí (ver sección 0). Para 2023-2026 dependo de una sola fuente, es.wikipedia ([PBN], [ANX1] y los artículos de temporada).
2. La lista de Primera 2026 reconstruida desde [ANX1] tiene 30 equipos. Las de 2023, 2024 y 2025 (28, 28 y 30) son deducidas con la tabla de movilidad de [PBN]. Cuadran con el plantel 2022 de [RSSSF].
3. Para San Martín (T) en 2002/03–2003/04, y para Olimpo, Godoy Cruz y Aldosivi antes de 1995, no hay dato de nivel: eran ligas regionales o el Argentino B, que [RSSSF] no cuenta. NO VERIFICADO.
4. El nombre oficial de Ciudad de Bolívar difiere entre [RSSSF] ("Club Círculo Italiano") y [PBN] ("Club Ciudad de Bolívar"): NO VERIFICADO.
5. Las abreviaturas de ESPN se repiten entre clubes (SAN, EST, ALM, COL, RIV). No conviene usarlas como clave única; usar el id de ESPN.

No guardé nada nuevo en la memoria del usuario. La memoria estaba vacía y no influyó en este trabajo.