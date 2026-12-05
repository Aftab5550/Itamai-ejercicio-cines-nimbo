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

**Elijo (escribe solo una letra: A, B o C):**

**Por qué esta (3–5 líneas):**

**Por qué no las otras dos (una línea cada una):**

**Qué has construido y cómo has comprobado que está bien:**

**Si has elegido B: ¿qué significa para ti «lo que cuesta»? (una frase):**

**Qué queda pendiente:**


## Parte 3 · Una idea de producto (5–10 líneas)

**Para quién:**

**Qué problema le resuelve:**

**La versión más pequeña que harías primero:**

**Cómo sabrías que ha funcionado:**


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
