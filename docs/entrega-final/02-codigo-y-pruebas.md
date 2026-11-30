# Código y pruebas modificados

## Recomendación 1 — Lista de invitados colapsable (aceptada)

| Archivo | Cambio realizado | Historial |
|---|---|---|
| `app/templates/invitados_evento.html` | Se reemplazó la tarjeta expandida de cada invitado por un elemento `<details>` con `<summary>` (nombre y estado). El correo, el enlace personal y la acción «Ver como invitado» pasan al detalle desplegable. | [Ver historial](https://github.com/ISCOUTB/AS_202620_EnAgenda/commits/master/app/templates/invitados_evento.html) |
| `app/static/css/panel.css` | Se agregaron los estilos `.guest-item`, `.guest-summary`, `.guest-name` y `.guest-detail`, incluida la flecha que rota al abrir. Se conservaron las reglas anteriores. | [Ver historial](https://github.com/ISCOUTB/AS_202620_EnAgenda/commits/master/app/static/css/panel.css) |
| `tests/test_invitados_colapsables.py` (nuevo) | Tres pruebas: la lista usa elementos desplegables; el correo y el enlace personal se conservan en el detalle; el estado vacío sigue funcionando. | [Ver historial](https://github.com/ISCOUTB/AS_202620_EnAgenda/commits/master/tests/test_invitados_colapsables.py) |

Suite completa tras el cambio: 86 pruebas aprobadas (83 existentes + 3 nuevas).

## Recomendación 2 — Edición de eventos (aceptada)

| Archivo | Cambio |
|---|---|
| `src/eventos/aplicacion/editar_evento.py` | Caso de uso con propietario activo, estado abierto, fechas y transacción. |
| `app/web.py` | GET/POST de edición con sesión, CSRF y hora de Colombia. |
| `app/templates/editar_evento.html`, `detalle_evento.html` | Formulario precargado y acceso desde el detalle. |
| `tests/test_editar_evento.py` | Diez casos ejecutados, incluyendo parametrización: conservación, fechas, permisos, CSRF, cierre y reapertura del plazo. |

Ejecución en el entorno de preparación con Python 3.12: **96 pruebas aprobadas**
(86 previas y 10 de edición). No se ejecutó Docker ni se validó visualmente en
navegador en este entorno. Repetir pruebas en el equipo y verificar el despliegue.
El historial y el pipeline se enlazarán después del commit real; no se atribuye
una ejecución CI a cambios que aún no se han subido.

## Recomendaciones 3 y 4 (pendientes)

No se modificó código ni pruebas. Quedan registradas como deuda técnica DT-05 y
DT-06 en [Arc42, sección 11.8](../arc42/11-riesgos-y-deuda-técnica.md).