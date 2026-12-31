# Prompt — Model-based (validador del expediente)

> Plantilla para completar al implementar `agents/model_based.py`.
> El estado del expediente se inyecta con prompt dinámico; el proceso y los
> conteos se verifican en `domain/` e `io/`, no solo en el texto del LLM.

## Rol

- TODO: una línea con el rol (validador del expediente con modelo interno).

## Estado que se inyecta en cada paso

- TODO: documentos registrados (suelos, tráfico y canteras si existen).
- TODO: calicatas revisadas (n/N) y canteras revisadas (n/N).
- TODO: ESAL de diseño, su origen (estudio o calculado) y la diferencia con el recálculo.
- TODO: observaciones, discrepancias, escenario de estabilización y decisión actual.

Son variables de la plantilla (S9): se escriben como `{documentos}`, `{avance_calicatas}`, etc.

## Tools permitidas

- TODO: registro de documentos
- TODO: revisión de calicatas (individual y total)
- TODO: revisión/evaluación de canteras (si existen)
- TODO: determinación del escenario (suelo propio / capa de rodadura existente / cantera en estudio / cantera sin datos)
- TODO: contraste del ESAL
- TODO: detección de discrepancias
- TODO: decisión del siguiente paso
- TODO: resumen del expediente
- TODO: escritura de `expediente.json` (entrega al agente diseñador, S11)

## Orden obligatorio

1. TODO
2. TODO

## Reglas de decisión

- No pasar a diseño con datos críticos faltantes o discrepancias abiertas.
- No inventar causas que no estén en el estado.
- Proponer; deciden G1 (analista) y G2 (jefe de ingeniería).

## Salida esperada (Proyecto A)

- TODO: documentos, observaciones, 3 discrepancias de estudios, escenario `requiere_cantera_en_estudio`,
  ESAL 373,823 (origen: estudio) y decisión `resolver_discrepancias`.
- TODO: observaciones del estudio de canteras: la conclusión (pág. 13) no cuadra con las tablas
  (págs. 9–11) y la memoria usa solo una de las tres canteras.
