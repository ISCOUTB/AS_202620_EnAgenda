# ADR-0006 — Editar el evento conservando sus invitaciones

Estado: aceptada para esta implementación.

## Contexto

El organizador necesita corregir datos y cambiar fechas sin crear otro evento ni
perder los enlaces que ya compartió. Las invitaciones persistentes referencian
el evento y su plazo común; no tienen una copia independiente de sus fechas.

## Decisión

Actualizar el evento propio y abierto en una transacción con bloqueo de fila.
Conservar identificador, tokens, respuestas, tareas, gastos y horarios de agenda.
La consulta pública lee las fechas actuales del evento. Exigir fecha de evento
futura y límite anterior al evento; un nuevo límite debe ser futuro. Un límite
vencido puede conservarse sin cambios al editar otros campos.

## Consecuencias y alternativas

Se evita duplicar fechas por invitación y se mantiene útil el enlace compartido.
Ampliar el plazo permite responder otra vez sin borrar la respuesta anterior.
No se implementa una revisión/versionado de confirmaciones ni avisos automáticos
al editar; el organizador debe comunicar cambios y revisar la agenda.
Recrear el evento perdería continuidad; copiar fechas a cada invitación añadiría
sincronización y riesgo de inconsistencias. Ambas alternativas se descartan.

## Evidencia

`tests/test_editar_evento.py`: edición pública coherente, conservación de token y
respuesta, permisos, cierre, fechas inválidas y ampliación de plazo vencido.
