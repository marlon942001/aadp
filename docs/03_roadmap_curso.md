# 03 — Roadmap

Fases del proyecto y sus dependencias. La numeración coincide con las fases de
`GUIA_PASO_A_PASO.md`; el estado y el orden de trabajo, con `CONTEXTO_GENERAL.md`.

| Fase | Objetivo | Depende de | Clase | Evidencia |
|---|---|---|---|---|
| 0 Entorno | Repo, `.venv`, `.env` ignorado y primer commit | — | S8 | Hecho |
| 1.0 Diseño de la extracción | Contrato de datos y golden del Proyecto A | — | S4, S5, S9 | Hecho (falta ADR) |
| 1 Núcleo determinista (1.1–1.6) | Modelos, loader, reglas, ESAL, discrepancias y tests | 1.0 | S5, S7 | `pytest` en verde sin API |
| 1.7 Extracción (1.7.0–1.7.C) | Verificación de entradas, índice, extracción y Tabla 01 | 1.0; 1.1–1.2 para 1.7.B | S4–S7, S9 | Manifiesto, índice y tabla en `docs/runs/` |
| 2 Agente 01 · Simple reflex | Clasificador de calicata y reúso | 1 | S6, S10 | Corridas en `docs/runs/` |
| 3 Agente 02 · Model-based | Validador del expediente | 1, 2 | S9, S10 | Corridas y `expediente.json` en `docs/runs/` |
| 4 Memoria completa | Corto y largo plazo, dreaming | 3 | S9 | Comparación de estrategias, lecciones y ADR |
| 5 Agente 03 · Goal-based | Diseñador de estabilización con WinDepav | 2, 3 y corridas de WinDepav | S6, S10 | `reporte_diseno.md` |
| 5B Paquete de entrega | Memoria de cálculo (PDF) y presupuesto (Excel) | 5 + plantillas y precios vigentes | S5, S7, S8 | Paquete del Proyecto A comparado con la referencia |
| 6 Agente 04 · Utility-based | Comparador suelo propio vs. cantera | 5 + costos | S10 | Comparativa en `docs/runs/` |
| 7 Agente 05 · Learning | Aprende de las correcciones de G2 | 3, 4 y correcciones | S9, S10 | Store episódico y demo |
| 8 Evaluación | Golden set y métricas | 1–3 | S4, S9 | `docs/runs/eval_*.md` |
| 9 Colaboración | Validador → diseñador por archivos; A2A como extensión | 2 (documento); 5 (demo) | S11 | Documento + demo |
| v2 · Ingesta desde la fuente | El modelo recibe todo, clasifica y extrae; valida solo el jefe | v1 completa y metas de exactitud | S7, S10 | Manifiesto automático igual al del analista en A, B y C |
| Fase posterior · Otros pavimentos | Rígido, flexible, adoquinado, optimizado, mixta y comparativa | v1 completa | S10, S11 | Módulos + casos resueltos |

**Corte académico mínimo:** Fases 1 + 2 + documento de la Fase 9. No necesita 1.7, porque los
agentes leen el golden `data/processed/proyecto_a.json`.

**Primer uso laboral:** Fases 1 + 1.7 sobre los Proyectos A, B y C, con la Tabla 01 y las
observaciones revisadas en G1.

**v1 completa:** Fases 1 + 1.7 + 2 + 3 + 5 + 5B, es decir, núcleo, extracción, validador,
diseñador con WinDepav, y memoria y presupuesto aprobados en G2.
