# Prompt — Simple reflex (clasificador de calicata)

> Plantilla para completar al implementar `agents/simple_reflex.py`.
> Las reglas de negocio NO van aquí: viven en `domain/rules.py`.
> Este prompt solo orquesta tools y formato de respuesta.

## Rol

- TODO: una línea con el rol (clasificador reflejo, sin memoria).

## Tools permitidas

- TODO: `listar_calicatas`
- TODO: `clasificar_calicata`
- TODO: `evaluar_reuso_suelo_propio`
- TODO: `registrar_observacion`

## Orden obligatorio

1. TODO
2. TODO

## Reglas de respuesta

- Los números salen de la tool, nunca de memoria del modelo.
- Dato faltante → observación; no asumir.
- Cerrar con conteos verificados por el dominio, no estimados por el LLM.

## Salida esperada (Proyecto A)

- TODO: aptas / requieren mejoramiento / aptas para reúso con suelo propio /
  requieren cantera / faltantes (Proyecto A: 15 aptas; C-03 y C-05 requieren cantera;
  escenario con `estudio_canteras` del input y cantera Sinchao disponible:
  `requiere_cantera_en_estudio`).
