# GaleríaStats · versión argentina (datos)

Carpeta de datos de la versión argentina. **No afecta a la versión chilena.** Lo chileno sigue leyendo
`data/` y `data/galeriastats.db` con `npm run data:ingest`. Lo argentino se activa con `DATA_DIR=data/ar`.

```
data/ar/
  sources.json            fuente (id, país local = ARG, licencia)
  catalog/                clubes (+alias), competiciones, clásicos
  matches/*.csv           partidos en formato CSV canónico (uno o varios archivos)
  corrections.csv         correcciones con evidencia (opcional, mismo formato que data/corrections.csv)
  ejemplo-partidos.csv    ejemplo FICTICIO del formato (no se carga; los marcadores no son reales)
```

```bash
npm run data:ingest:ar   # crea data/ar/galeriastats-ar.db con catálogo + data/ar/matches/*.csv
```

El ingest muestra los errores por fila y la lista de clubes que no están en el catálogo. Esos clubes se
crean igual, pero conviene agregarlos o sumarles alias en `catalog/teams.json`.

## Formato CSV canónico

UTF-8, separado por comas, con una fila de cabecera. Una fila = un partido.

| Columna | Oblig. | Formato | Notas |
|---|---|---|---|
| `date` | sí | `yyyy-mm-dd` | Fecha local del partido |
| `competition` | sí | id de `catalog/competitions.json` | `primera-division`, `copa-argentina`, `copa-de-la-liga`, … |
| `home` | sí | texto | Nombre como venga en la fuente; se resuelve con nombre/alias del catálogo |
| `away` | sí | texto | Ídem |
| `season` | no | entero | Por defecto el año de `date`. Para temporadas europeas (2017-18) usar el año de inicio o el que decidamos |
| `tournament` | no | texto | `Apertura 2024`, `Copa de la Liga 2024`, `Superliga 2018-19`… |
| `stage` | no | texto | `Fecha 12`, `Octavos de final`, `Final`… |
| `home_goals`, `away_goals` | no | enteros ≥ 0 | Ambos o ninguno. Vacíos = partido sin resultado (se omite) |
| `home_pens`, `away_pens` | no | enteros ≥ 0 | Ambos o ninguno; solo con empate en el tiempo de juego |
| `home_country`, `away_country` | no | 3 letras (`BRA`, `URU`…) | Solo para clubes extranjeros (Libertadores, Sudamericana) |
| `is_final` | no | `1/0`, `si/no` | Cuenta para la sección "Finales" |
| `source_ref` | no | texto | Hoja y fila del Excel original, para trazabilidad (p.ej. `Hoja1!A2`) |

Validaciones: fecha real, competición conocida, local ≠ visita, goles enteros, penales solo con empate
y sin empate en penales. Si el mismo partido (fecha + local + visita) aparece dos veces, queda el último
y se avisa.

## Plantilla de mapeo del Excel (completar cuando llegue)

> Descartado (13-12-2026): el Excel de davooxeneize no se usa como fuente. Se deja la plantilla como referencia.

| Columna del Excel | → Columna canónica | Transformación |
|---|---|---|
| _por definir_ | `date` | p.ej. `dd/mm/aaaa` → `aaaa-mm-dd`; fechas seriales de Excel → ISO |
| _por definir_ | `home` / `away` | si viene "River 1-0 Boca" en una celda, separar |
| _por definir_ | `home_goals` / `away_goals` | si viene "1-0", separar; "(3-2 pen.)" → penales |
| _por definir_ | `competition` | tabla de equivalencias nombre → id |
| _por definir_ | `tournament` / `stage` | |
| _por definir_ | `is_final` | derivar de `stage` si no viene explícito |

## Pendiente

- Confirmar con quien aporta los datos la licencia/permiso para versionar los CSV en este repo.
- Completar el catálogo de clubes (hoy tiene 22 con alias) con todos los que aparezcan en el Excel.
- Textos de la interfaz que hoy dicen "fútbol chileno" y el formato de números `es-CL`.
- El README general describe la app como réplica de TribunaStats, que es un producto argentino:
  la versión argentina necesita nombre, diseño y textos propios.

Ver también [CATALOGO.md](CATALOGO.md): competiciones, torneos por temporada 1990–2026, reglas de casos especiales y plan de carga por fuente.

## Despliegue de la versión argentina (pasos para quien tenga acceso a Vercel)

Verificado el 14-12-2026: `next build` compila con estas variables y `/datos` lista las cinco fuentes
(rhinoah, Wikipedia en español e inglés, RSSSF y Promiedos).

1. En Vercel, un **proyecto nuevo** sobre este repositorio (no tocar el proyecto de Chile), con:
   `SITE_COUNTRY=ar`, `DATA_DIR=data/ar`, `DATABASE_PATH=data/ar/galeriastats-ar.db`.
2. Antes de desplegar, regenerar la base: `npm run data:ingest:ar` (la `.db` no se versiona: hay que
   generarla en el build, p. ej. con el comando de build `npm run data:ingest:ar && next build`).
3. Ojo: la base es SQLite en un archivo. En Vercel el sistema de archivos es de solo lectura, así que el registro
   de hinchas y las asistencias no se pueden guardar ahí; para eso hace falta una base persistente (Postgres/Neon,
   que solo cambia `src/lib/repo`) o un servidor con disco.
4. Dominio: el que corresponda a la versión argentina (TabloStats).
