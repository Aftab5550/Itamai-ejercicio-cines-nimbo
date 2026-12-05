# Mis respuestas

Frases cortas. Mejor concreto que largo.

## Parte 1 · La semana que viene (media página como máximo)

Es la tercera vez este mes que el robot se rompe de forma parecida.

**¿Parche rápido o arreglo de fondo? (elige uno):** Arreglo de fondo.

**Qué harías, en concreto:**
1. **Alertas automáticas cada noche:** Si la descarga falla o falta alguno de los 10 cines, enviar un aviso inmediato (correo o Slack) guardando el HTML que falló. Así se detecta el problema al día siguiente y no el lunes, justo antes de enviar el informe semanal.
2. **Validaciones contra fallos silenciosos:** Validar de forma estricta el formato de entradas e importes antes de guardarlos y comprobar reglas básicas de coherencia (por ejemplo, que el precio medio por entrada esté dentro de un rango lógico respecto al precio normal de cada cine). Esto habría frenado el error del 16 de noviembre antes de enviar el informe.
3. **Reducir la dependencia del HTML:** Hablar con Butaquia (a través de Cines Nimbo) para pedir una API o exportación diaria en CSV/JSON. Si no disponen de ello, solicitar al menos un canal de aviso ante cambios en la web y preparar tests automáticos con ejemplos reales de sus plantillas HTML.

**Cuánto tiempo te llevaría:** Una jornada de trabajo (6–8 horas) para implementar las alertas, las validaciones de datos y las pruebas con HTML reales. La gestión con Butaquia requiere solo un correo o reunión inicial; integrar una futura API sería una tarea aparte si confirman que existe.

**¿Merece la pena ese tiempo? (sí o no, y por qué):** Sí. En un solo mes van tres incidencias que ya han provocado un informe erróneo detectado por el propio cliente (16 de noviembre) y un retraso de 40 minutos en la entrega (2 de noviembre). Además de ahorrar horas de urgencias cada lunes, dedicar un día ahora protege la confianza de Cines Nimbo, que es mucho más cara de recuperar si vuelve a salir un dato incorrecto.

## Parte 2 · La petición que elegiste

**Elijo (escribe solo una letra: A, B o C):** A

**Por qué esta (3–5 líneas):**
Lo más prioritario es que las cifras del informe sean fiables y cuadren con la realidad de caja. El correo de Administración avisa de que el descuadre viene de hace semanas y que dirección ya preguntó por ello el viernes; después del informe erróneo del 16 de noviembre, no podemos permitirnos seguir enviando datos incorrectos. Además, tanto B como C dependen directamente de estos números: analizar el coste real de una promoción o enseñar gráficos al comité con ventas infladas llevaría a malas decisiones.

**Por qué no las otras dos (una línea cada una):**
- **B:** Sin corregir antes las ventas netas, el análisis de lo que cuesta realmente el Martes Nimbo podría basarse en datos desviados si alguna sesión cancelada cae en martes.
- **C:** Presentar un informe más visual en el comité del jueves con totales que contradicen el cierre de Administración dañaría aún más la credibilidad.

**Qué has construido y cómo has comprobado que está bien:**
En `robot.py`, dentro de `download_day()`, he añadido la lectura de los campos `id="entradas-reembolsadas"` e `id="reembolsos"` de la tabla resumen de Butaquia mediante `read_field()`. Cuando existen en la página, los convierto y los resto de las entradas y los ingresos brutos (redondeando los euros a 2 decimales) antes de guardar los valores netos en la tabla `sales` de SQLite, sin necesidad de modificar `schema.sql` ni `report.py`.

Para comprobarlo, primero localicé en Butaquia las cuatro sesiones canceladas de la semana (en Nimbo Puerto, Nimbo Arenal y Nimbo Alameda) y verifiqué que sumaban exactamente la diferencia detectada (255 entradas y 2.185,80 €). Después ejecuté `python3 run.py` y contrasté `salida/informe_semanal.txt` cine por cine contra el cierre de Administración: los 10 cines y el total (66.909 entradas y 511.043,00 €) cuadran al céntimo.

**Si has elegido B: ¿qué significa para ti «lo que cuesta»? (una frase):** N/A

**Qué queda pendiente:**
- Verificar que los 3 cines con la nueva plantilla HTML (Ribera, Plaza Nueva y Los Olivos) usan los mismos `id` cuando se produzca una cancelación allí, ya que esta semana no tuvieron ninguna.
- Confirmar con Administración si necesitan reprocesar y reenviar los informes de las semanas anteriores afectadas.
- En una siguiente iteración, guardar ventas brutas y reembolsos en columnas separadas en `schema.sql` para no perder trazabilidad.
- Una vez estabilizados los datos, abordar las peticiones B y C.

## Parte 3 · Una idea de producto (5–10 líneas)

**Para quién:** Dirección general y los gerentes de cada uno de los 10 cines.

**Qué problema le resuelve:** El informe semanal en texto solo ofrece una foto aislada de siete días en forma de tablas, lo que dificulta ver tendencias, comparar semanas entre sí o detectar rápido qué cines rinden mejor o peor sin revisar varios correos anteriores.

**La versión más pequeña que harías primero:** Un panel visual sencillo (por ejemplo, una página HTML generada automáticamente cada lunes desde `cines.db`) sin modelos predictivos ni módulos avanzados todavía. Mostraría entradas e ingresos netos por día, semana y mes de cada cine, con una comparativa directa entre cines y frente a la semana anterior.

**Cómo sabrías que ha funcionado:** Si dirección lo utiliza directamente en el comité de los jueves en lugar del `.txt`, si la mayoría de los gerentes lo consultan cada lunes durante el primer mes y si dejan de pedir por correo comparativas manuales o gráficos puntuales.

## Notas

**Qué se rompió:**

**Cómo lo comprobaste:**

**Qué harías después:**

**Qué hizo la IA y qué hiciste tú:**

**Algo en lo que la IA se equivocó o que tuviste que corregirle, y cómo te diste cuenta** (si no hubo nada, dilo tal cual):

**Algo que decidiste distinto de lo que te proponía la IA, y por qué** (si no hubo nada, dilo tal cual):

**Cuánto tardaste en cada parte:**

| Parte | Minutos |
|---|---|
| Parte 1 | |
| Parte 2 | |
| Parte 3 | |
| Notas | |
