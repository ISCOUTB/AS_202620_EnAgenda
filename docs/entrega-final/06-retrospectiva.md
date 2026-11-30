# Retrospectiva

## Gabriela Morales

**Qué funcionó:** el cambio de presentación quedó aislado en la plantilla y el
CSS, así que la suite de 83 pruebas siguió en verde sin tocar la lógica. Trabajar
por turnos sobre `master` evitó conflictos entre mi parte y la de mi compañera.

**Qué no funcionó:** al pegar el CSS borré por accidente la regla
`.guest-link input`; las pruebas existentes no lo detectan porque no validan
estilos y solo lo vi al comparar contra el original. También encontré marcadores
de conflicto de Git sin resolver en `08-conceptos-transversales.md`, que llevaban
semanas en la rama principal sin que nadie los revisara.

**Qué haría distinto:** revisaría el `git diff` antes de cada commit en lugar de
confiar en que la página «se ve bien», y agregaría una comprobación en el CI que
falle si un archivo contiene marcadores de conflicto.

**Lección:** una suite de pruebas verde no demuestra que la interfaz esté
completa; los cambios visuales necesitan una revisión explícita del diff.

## Jeimy Méndez

**Qué funcionó:** considero que EnAgenda logró reunir en una misma aplicación
los aspectos principales de organizar un evento: invitados, respuestas, tareas,
agenda y presupuesto. La separación por módulos facilitó agregar funciones, y
PostgreSQL permitió conservar los datos al reiniciar la aplicación. Las pruebas
nos ayudaron a comprobar reglas y detectar errores durante los cambios.

**Qué no funcionó:** hubo dificultades al integrar nuestros cambios con Git y al
mantener el entorno desplegado actualizado. Una función podía funcionar en local
y fallar en Dokploy si no se había aplicado la migración correspondiente. También
dejamos funciones importantes, como editar las fechas de un evento, para el final,
y parte de la documentación C4 quedó atrás respecto al código.

**Qué haría distinto:** definiría desde el principio el ciclo completo del evento:
crearlo, editarlo, gestionar sus invitados y cerrarlo. Incluiría una revisión del
código y de la documentación antes de integrar cambios, y un procedimiento de
despliegue que contemple respaldo, migraciones y comprobación de las funciones.
También revisaría explícitamente la interfaz, porque las pruebas de lógica no
aseguran que los estilos y tamaños se vean como esperamos.

**Lección:** editar una fecha implica pensar qué sucede con las invitaciones ya
compartidas y las respuestas existentes. Prefiero conservar sus enlaces y
respuestas, mostrar los datos actualizados y explicar que ampliar el plazo puede
habilitar nuevamente la confirmación. Aprendí que el funcionamiento de la app
depende tanto del código como de la base de datos, la documentación y el despliegue.
