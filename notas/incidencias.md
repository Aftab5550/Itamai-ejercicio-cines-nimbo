# Incidencias del robot

Lo apunta quien lo arregla. Lo más reciente, arriba.

## Lunes 16 de noviembre · importes mal leídos, sin ningún error

- **Qué pasó:** el martes 17 la cadena nos preguntó por qué el informe de la semana anterior daba tan pocos ingresos. Butaquia había empezado a escribir los importes con punto de miles («1.234,50 €» en lugar de «1234,50 €») y el robot se quedaba solo con lo que iba detrás del punto: leía «1.234,50 €» como 234,50 €. El robot no dio ningún error.
- **Datos afectados:** del 9 al 15 de noviembre. El informe del lunes 16 salió mal.
- **Arreglo:** `parse_euros()` quita ahora los puntos de miles. Volvimos a descargar esa semana y reenviamos el informe el martes 17 por la tarde.

## Lunes 2 de noviembre · el robot no encontró ninguna página

- **Qué pasó:** Butaquia cambió el formato de la fecha en sus direcciones (de `fecha=01/11/2026` a `fecha=2026-11-01`). Todas las páginas daban «no encontrada» y el robot se paró.
- **Cómo nos enteramos:** a las 9:40, al ver que no había informe.
- **Arreglo:** cambiado el formato de la fecha en `fetch_page()`. El informe salió a las 10:40.
