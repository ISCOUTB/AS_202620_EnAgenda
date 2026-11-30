# Código y pruebas modificados

## Recomendación 1 — Lista de invitados colapsable (aceptada)

| Archivo | Cambio realizado | Historial |
|---|---|---|
| `app/templates/invitados_evento.html` | Se reemplazó la tarjeta expandida de cada invitado por un elemento `<details>` con `<summary>` (nombre y estado). El correo, el enlace personal y la acción «Ver como invitado» pasan al detalle desplegable. | [Ver historial](https://github.com/ISCOUTB/AS_202620_EnAgenda/commits/master/app/templates/invitados_evento.html) |
| `app/static/css/panel.css` | Se agregaron los estilos `.guest-item`, `.guest-summary`, `.guest-name` y `.guest-detail`, incluida la flecha que rota al abrir. Se conservaron las reglas anteriores. | [Ver historial](https://github.com/ISCOUTB/AS_202620_EnAgenda/commits/master/app/static/css/panel.css) |
| `tests/test_invitados_colapsables.py` (nuevo) | Tres pruebas: la lista usa elementos desplegables; el correo y el enlace personal se conservan en el detalle; el estado vacío sigue funcionando. | [Ver historial](https://github.com/ISCOUTB/AS_202620_EnAgenda/commits/master/tests/test_invitados_colapsables.py) |

Suite completa tras el cambio: 86 pruebas aprobadas (83 existentes + 3 nuevas).

## Recomendación 2 — Edición de eventos (aceptada)

> Sección a cargo de la persona que implementa la edición: archivos modificados,
> descripción del cambio, pruebas agregadas y enlaces de historial.

## Recomendaciones 3 y 4 (pendientes)

No se modificó código ni pruebas. Quedan registradas como deuda técnica DT-05 y
DT-06 en [Arc42, sección 11.8](../arc42/11-riesgos-y-deuda-técnica.md).