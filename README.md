# Ejercicio: el robot de taquilla

Gracias por dedicarle tu tiempo. Todo lo que hay aquí es inventado: la cadena de cines, la web de entradas, los datos y las personas. Tu trabajo no se usará para nada más que para conocerte.

## Las reglas

- **Está pensado para unos 80 minutos.** No hace falta terminarlo todo: si algo se queda a medias, cuenta en las notas dónde te quedaste.
- **Puedes usar IA, y te animamos a hacerlo** (Claude, ChatGPT, Copilot, Cursor, la que uses). Guarda la conversación completa, sin recortar: nos la envías al final.
- **Entrega solo lo que entiendas.** Si sigues adelante, en la entrevista final (una videollamada) nos explicarás tu código con tus palabras, sin IA, y harás un pequeño cambio en directo. Valoramos que entiendas lo que entregas y puedas explicar cada decisión, no que la IA lo resuelva todo.
- **Las funciones extra no suman puntos.** Preferimos poco, comprobado y bien explicado.
- **Nada que instalar.** Solo Python 3.9 o más reciente y su librería estándar, sin internet. Tu código tiene que funcionar en nuestro ordenador con el mismo comando.
- **Haz commit a medida que avanzas**, cada vez que termines algo, aunque sea pequeño. El historial nos ayuda a ver cómo has trabajado; no hace falta que sea bonito:

  ```
  git add -A
  git commit -m "Lo que has hecho"
  ```

  Si no tienes git, instálalo antes de empezar. Si no puedes, trabaja igual y cuéntalo en las notas.

## La historia

Cines Nimbo es una cadena de 10 cines. Vende sus entradas a través de Butaquia, una web de venta de entradas que no es nuestra. Cada noche, nuestro robot entra en Butaquia, descarga las ventas del día anterior de cada cine y las guarda en una base de datos. Cada lunes a las 10:00 mandamos a la cadena un informe semanal: entradas e ingresos por cine, y lo que cuesta el Martes Nimbo (los martes, todas las entradas a 4,90 €).

## Cómo se ejecuta

```
python3 run.py        (Mac y Linux)
py run.py             (Windows)
```

Como esto es una simulación, el comando empieza con la base de datos vacía, arranca la web de Butaquia en tu ordenador, pasa el robot por las 7 noches de la semana (del lunes 23 al domingo 29 de noviembre) y genera el informe en `salida/informe_semanal.txt`.

Para ver la web de Butaquia en tu navegador: `python3 butaquia_web/server.py` (en Windows, `py butaquia_web/server.py`) y abre la dirección que aparece.

## Qué hay en la carpeta

| | |
|---|---|
| `run.py` | El comando de arriba. |
| `robot.py` | El robot: descarga las páginas de Butaquia y guarda las ventas. |
| `report.py` | El informe semanal. |
| `db.py`, `schema.sql` | La base de datos (SQLite, en el fichero `cines.db`). |
| `data/cinemas.csv` | Los 10 cines y su precio normal, tal como nos los dio la cadena. |
| `butaquia_web/` | Simula la web de Butaquia. **No es nuestra:** no la cambies ni leas sus datos directamente. En la vida real solo veríamos sus páginas. |
| `correo/` | El correo que ha mandado la cadena esta mañana. |
| `notas/incidencias.md` | Lo que le ha pasado al robot este mes. |
| `RESPUESTAS.md` | Donde escribes tus respuestas. |
| `ia/` | Donde guardas tu conversación con la IA. |
| `entregar.py` | Prepara el zip para la entrega. |

## Parte 1 · La emergencia de las 08:30 (unos 35 minutos)

Son las 08:30 del lunes 30 de noviembre. El robot falló anoche y el informe tiene que salir a las 10:00. Es la tercera vez este mes que se rompe de forma parecida.

1. Consigue que el informe de esta semana salga bien.
2. En `RESPUESTAS.md`, media página como máximo: qué harías la semana que viene para que esto deje de pasar, y si merece la pena el tiempo.

## Parte 2 · Tres peticiones, tiempo para una (unos 30 minutos)

Esta mañana han llegado tres peticiones de la cadena. Esta semana solo hay tiempo para una.

- **A.** Administración dice que nuestros totales salen más altos que los suyos (te han mandado su cierre de la semana, está en `correo/`). Creen que estamos contando como ventas los reembolsos de las sesiones canceladas.
- **B.** Marketing quiere saber cuánto les cuesta de verdad el Martes Nimbo en cada cine, para decidir si lo mantienen.
- **C.** El director general quiere un informe más bonito, con un gráfico, para enseñarlo en el comité del jueves.

Elige una, constrúyela y explica en `RESPUESTAS.md` por qué esa.

## Parte 3 · Una idea de producto (unos 10 minutos)

Con estos datos, ¿qué construirías que a la cadena le encantaría? ¿Para quién, qué problema le resuelve, cuál es la versión más pequeña que harías primero y cómo sabrías que ha funcionado? Entre 5 y 10 líneas, en `RESPUESTAS.md`.

## Notas (unos 5 minutos)

Al final de `RESPUESTAS.md`: qué se rompió, cómo lo comprobaste, qué harías después, qué hizo la IA y qué hiciste tú, dónde se equivocó la IA, qué decidiste distinto de lo que te proponía, y cuánto tardaste en cada parte.

## Qué nos envías

1. Haz un último commit.
2. Ejecuta `python3 entregar.py` (en Windows, `py entregar.py`). Crea `entrega.zip` al lado de esta carpeta, con tu código, su historial de git, `RESPUESTAS.md` y la carpeta `ia/`.
3. Responde al correo en el que te llegó el ejercicio, con `entrega.zip` adjunto, antes del **lunes 7 de diciembre a las 10:00**.

Tu conversación con la IA puede ir en cualquier formato: exportada, copiada y pegada en un `.txt` o un `.md`, o capturas de pantalla. Si usaste varias herramientas, incluye todas. La queremos completa, también las partes que no salieron bien.

¿Alguna duda, o algo no arranca en tu ordenador? Responde al correo y te ayudamos.
