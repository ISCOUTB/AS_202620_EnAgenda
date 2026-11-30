# Evidencia de ausencia de regresiones

Este documento acredita que los cambios aceptados en la entrega final no
introdujeron regresiones en el comportamiento existente del sistema.

## Ejecución local

| Momento | Comando | Resultado |
|---|---|---|
| Antes de los cambios (estado de `master`) | `python -m pytest -q` | 83 pruebas aprobadas |
| Después de la recomendación 1 | `python -m pytest -q` | 86 pruebas aprobadas |

Las 83 pruebas anteriores se mantienen aprobadas sin modificarlas. Las 3
pruebas nuevas (`tests/test_invitados_colapsables.py`) verifican el cambio de
la lista de invitados.

## Pipeline de integración continua

- Commit evaluado: [`d8c56f3`](https://github.com/ISCOUTB/AS_202620_EnAgenda/commit/d8c56f3716524b21435a14d140aabf78582b9ddc)
- Ejecución de `CI / test (push)` en verde: [ver run](https://github.com/ISCOUTB/AS_202620_EnAgenda/actions/runs/46353269629/job/141631407937)
- Rama: `master`

### Resultado de las comprobaciones del commit

| Comprobación | Resultado |
|---|---|
| CI / test (push) | Aprobada |
| Auditoría de dependencias / auditoría (push) | Aprobada |
| Taller mensajes y consistencia / experimento (push) | Aprobada |
| pages build and deployment (build, deploy y report-build-status) | Aprobadas |
| SonarCloud Code Analysis | **No aprobada** (Quality Gate fallido) |

La comprobación `CI / test` ejecuta la suite de pruebas del repositorio y es la
que acredita la ausencia de regresiones funcionales: fue aprobada tras los
cambios.

## Alcance y limitación declarada

El Quality Gate de SonarCloud falló en el análisis de este commit. SonarCloud
evalúa métricas de calidad estática del código nuevo (por ejemplo, cobertura,
duplicación y avisos de mantenibilidad o seguridad) y no mide si el sistema se
comporta correctamente, por lo que su fallo no contradice los resultados de la
suite de pruebas. No se analizó la causa concreta del fallo dentro de este
cierre, y no se afirma que el Quality Gate esté aprobado.

Se registra como pendiente de revisión: consultar el informe de SonarCloud,
identificar la condición incumplida y corregirla o justificarla en una
iteración posterior.

## Qué no demuestra esta evidencia

- No sustituye pruebas de carga ni de concurrencia real sobre PostgreSQL; las
  pruebas automatizadas usan SQLite para aislar los datos.
- Las pruebas no validan el aspecto visual de la lista desplegable; esa
  verificación se realizó manualmente en escritorio y en vista móvil.