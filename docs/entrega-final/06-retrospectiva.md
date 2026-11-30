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

*(Completar: qué funcionó, qué no, qué haría distinto y una lección sobre la edición de eventos.)*
