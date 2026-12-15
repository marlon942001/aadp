# Prompt — Model-based (validador del expediente)

> Plantilla para completar al implementar `agents/model_based.py`.
> El estado del expediente se inyecta con prompt dinámico; el proceso y los
> conteos se verifican en `domain/` e `io/`, no solo en el texto del LLM.

## Rol

- TODO: una línea con el rol (validador del expediente con modelo interno).

## Estado que se inyecta en cada paso

- TODO: documentos registrados.
- TODO: calicatas revisadas (n/N).
- TODO: observaciones, discrepancias y decisión actual.

## Tools permitidas

- TODO: registro de documentos
- TODO: revisión de calicatas (individual y total)
- TODO: detección de discrepancias
- TODO: decisión del siguiente paso
- TODO: resumen del expediente

## Orden obligatorio

1. TODO
2. TODO

## Reglas de decisión

- No pasar a diseño con datos críticos faltantes o discrepancias abiertas.
- No inventar causas que no estén en el estado.
- Proponer; deciden G1 (analista) y G2 (jefe de ingeniería).

## Salida esperada (Proyecto A)

- TODO: documentos, observaciones, discrepancias y decisión.
