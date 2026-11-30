# Evidencia de ausencia de regresiones

## Ejecución de pruebas

| Momento | Resultado |
|---|---|
| Antes de los cambios de entrega final | 83 pruebas aprobadas |
| Después de la lista de invitados colapsable | 86 pruebas aprobadas |
| Preparación del paquete de edición de eventos | 96 pruebas aprobadas en Python 3.12 |

La preparación del paquete se verificó con:

python -m pytest -q --tb=short

Las 96 pruebas incluyen las 86 anteriores y diez casos nuevos de edición:
conservación de invitaciones y respuestas, validación de fechas, autorización,
CSRF, eventos cerrados y ampliación del plazo de confirmación.

Esta ejecución corresponde al entorno de preparación del paquete. La
verificación después de integrar los cambios del repositorio debe registrarse
por separado.

## Pipeline del commit anterior a la edición de eventos

- Commit evaluado: [d8c56f3](https://github.com/ISCOUTB/AS_202620_EnAgenda/commit/d8c56f3716524b21435a14d140aabf78582b9ddc).
- Ejecución registrada: [CI / test](https://github.com/ISCOUTB/AS_202620_EnAgenda/actions/runs/46353269629/job/141631407937).
- Rama: master.

| Comprobación | Resultado registrado |
|---|---|
| CI / test | Aprobada |
| Auditoría de dependencias | Aprobada |
| Taller de mensajes y consistencia | Aprobada |
| Pages: build, deploy y report-build-status | Aprobadas |
| SonarCloud Code Analysis | No aprobada: Quality Gate fallido |

Estos resultados corresponden al commit indicado. No acreditan todavía el
pipeline de la edición de eventos.

## Verificación tras integrar la edición

Pendiente de registrar el hash del commit integrado, la ejecución de CI y sus
resultados después de subir los cambios.

## Alcance y limitaciones

Las pruebas aprobadas aportan evidencia sobre los comportamientos cubiertos;
no garantizan la ausencia de todos los errores.

El Quality Gate de SonarCloud del commit anterior falló. Su causa concreta
queda pendiente de revisar en el informe. No se afirma que todas las
comprobaciones estén aprobadas.

Las pruebas con SQLite no sustituyen pruebas de concurrencia real sobre
PostgreSQL, pruebas de carga ni comprobaciones del despliegue.

La revisión visual de la lista desplegable fue reportada por el equipo en
escritorio y móvil. La nueva pantalla de edición requiere su propia revisión
visual y funcional en el entorno desplegado.