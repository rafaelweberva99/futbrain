# Licencia de los datos de partidos

- `rhinoah-*.csv`: derivados de [rhinoah/futbol-argentino-data](https://github.com/rhinoah/futbol-argentino-data)
  (commit `1be1ef5`, 11-12-2026), que a su vez sale de Wikipedia en español y de RSSSF.
  Licencia **CC BY-SA 4.0** (https://creativecommons.org/licenses/by-sa/4.0/deed.es).
  La columna `source_ref` conserva la URL de origen de cada fila. Los resultados tomados de RSSSF
  se reconocen a sus autores (Osvaldo Gorgazzi y colaboradores de RSSSF).
- `rsssf-*.csv`: convertidos de las páginas de la segunda división argentina de la
  [RSSSF](https://www.rsssf.org/) (`tablesa/arg2-91.html` … `arg2-07.html`, URL en `source_ref`), preparadas
  por Pablo Ciullini, Javier Roimiser, Juan Pablo Andrés y Gurgen Mahari. RSSSF permite copiarlas
  «provided that proper acknowledgement is given to the author»: los autores se citan aquí y en la
  atribución del sitio. Al combinarse con los datos CC BY-SA, se publican bajo la misma licencia.
- `rsssf-supercopa-libertadores.csv` y `rsssf-copas-master-oro.csv`: páginas `sacups/` de RSSSF, preparadas por
  Julio Bovi Diogo, Pablo Ciullini, Juan Pablo Andrés, Miguel Alvim Gonzalez, José Luis Pierrend, Erik Garin y
  Osvaldo José Gorgazzi (URL en `source_ref`). Mismas condiciones que las demás páginas de RSSSF.
- `wikipedia-copa-*.csv`: convertidos desde el wikitexto de cada edición en Wikipedia en español
  (autores en el historial de cada artículo, URL en `source_ref`), con dos finales completadas desde RSSSF.
- `wikipedia-*.csv`: armados a mano desde Wikipedia y RSSSF (URL en `source_ref`). Se publican bajo la
  misma licencia CC BY-SA 4.0.
- `../goals/1-wikipedia.csv` (goleadores): sacados de los recuadros de partido (`football box`, `Partido`) de
  Wikipedia en español (artículos de cada Copa y anexos de temporada de clubes) y en inglés (temporadas de clubes,
  fases de las copas Conmebol, Copa Argentina y Copa de la Liga), URL del
  artículo en `source_ref`. Licencia CC BY-SA 4.0; autores en el historial de cada artículo.
- `../goals/2-rsssf.csv` (goleadores): de las páginas de RSSSF de Primera, segunda división y copas
  sudamericanas (URL en `source_ref`), con los mismos autores y condiciones que los partidos de RSSSF de arriba
  (Osvaldo Gorgazzi, Pablo Ciullini, Javier Roimiser, Juan Pablo Andrés, Gurgen Mahari, Julio Bovi Diogo y
  colaboradores). Se publican bajo CC BY-SA 4.0 junto con el resto.
- `../goals/3-promiedos.csv` (goleadores 2010-2026): del gamecenter de [Promiedos](https://www.promiedos.com.ar/)
  (id del partido en `source_ref`). Sus términos (página «Legal», leída el 14-12-2026) dicen: «La información
  contenida en Promiedos puede ser compartida libremente, incluyendo "capturas de pantalla", siempre y cuando sea
  citada su fuente». Se cita a Promiedos aquí y en la página de fuentes del sitio. Son hechos (jugador, minuto,
  tipo de gol), sin textos ni imágenes del sitio.
- `../verified.csv`: solo ids de partidos de esta base y el nombre del testigo que los confirma (ESPN,
  RSSSF o Promiedos); no copia datos de esos sitios.
- `promiedos-*.csv` (si existe): resultados de Promiedos, con las mismas condiciones que `../goals/3-promiedos.csv` (citar la fuente).

**Atribución que debe mostrar el sitio** (pie de página o página "Fuentes"). Ya está en el sitio: con
`SITE_COUNTRY=ar` (o `DATA_DIR=data/ar`) el pie de página y `/datos` la muestran, desde `src/lib/site.ts`:

> Datos de partidos: [rhinoah/futbol-argentino-data](https://github.com/rhinoah/futbol-argentino-data),
> Wikipedia en español e inglés y RSSSF (Pablo Ciullini, Javier Roimiser, Juan Pablo Andrés, Gurgen Mahari, Julio Bovi Diogo,
> Miguel Alvim Gonzalez, José Luis Pierrend,
> Osvaldo Gorgazzi y colaboradores) y Promiedos (goleadores 2010-2026), bajo licencia CC BY-SA 4.0.

Cualquier versión modificada de estos datos que se publique va con la misma licencia.
