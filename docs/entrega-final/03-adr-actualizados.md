# ADR actualizados

## Recomendación 1 — sin ADR nuevo

El cambio es de presentación (elementos `<details>` en la plantilla y CSS). No
altera la estructura de módulos, la propiedad de datos ni los atributos de
calidad que justifican las decisiones vigentes, y se revierte quitando la
plantilla. Por eso no cumple el criterio para un ADR y se documenta en
[Arc42, sección 8.7](../arc42/08-conceptos-transversales.md).

## Recomendación 2 — edición de eventos

Se incorpora [ADR-0006](../adr/0006-editar-eventos-conservar-invitaciones.md):
actualizar el evento en una transacción, conservar enlaces y respuestas y
consultar sus fechas actuales desde la invitación.

## Decisiones vigentes que no cambian

- [ADR-0001 — Usar monolito modular](../adr/0001-usar-monolito-modular.md)
- [ADR-0005 — Mantener Invitaciones en el monolito](../adr/0005-mantener-invitaciones-en-monolito.md)

Ninguna recomendación aceptada contradice estas decisiones, por lo que no se
marca ningún ADR como *superseded*.