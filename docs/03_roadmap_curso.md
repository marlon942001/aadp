# 03 — Roadmap del curso

El proyecto se construye por fases durante todo el curso. La S10 no es la
entrega final: es el corte en que el núcleo ya tiene agentes reflexivos.

| Fase | Objetivo | Evidencia |
|---|---|---|
| F0 — Fundaciones | Repo en `D:`, visión, arquitectura, contrato de datos, entorno | Esta carpeta madre |
| F1 - Núcleo determinista | Diseño de extracción (contrato, salida dorada, ADR) + modelos, loader, reglas CBR/cemento, detector de discrepancias | Docs de diseño + `pytest` verde, sin API |
| F2 — Agentes 01–02 | Simple reflex (calicatas) y model-based (expediente) con Gemini | `scripts/` + salidas en `docs/runs/` |
| F3 — Agentes 03–05 | Goal-based, utility-based y learning con insumos reales | Scripts + evidencia |
| F4 — Colaboración (S11) | Solución mixta como colaboración entre módulos; esquema por archivos y posible A2A | Documento + demo |
| F5 — Producto | Persistencia, memoria por capas, evals continuas, interfaz mínima | MVP usable |

## Primer corte (orden de trabajo para Marlon)

1. Fase 0: `git init`, `.venv`, dependencias, `.env` local y primer commit (ver `GUIA_PASO_A_PASO.md`).
2. Fase 1.0 (diseño, sin código): `docs/inventario_fuentes.md`, contrato JSON congelado, salida dorada declarada y ADR del método de extracción.
3. `__init__.py` de los paquetes y modelos de dominio en `src/aadp/domain/models.py`.
4. Loader en `src/aadp/io/loader.py` sobre `data/processed/proyecto_a.json`.
5. Reglas en `src/aadp/domain/rules.py` y discrepancias en `src/aadp/domain/discrepancies.py`.
6. Tests del núcleo en `tests/` (resultados esperados del Proyecto A: 15 aptas, C-03 y C-05 mixtas, 2 alertas de cemento, 6 discrepancias).
7. Recién después: extractor contra el loader (1.7), estado, tools, prompts y agentes 01-02.

## Insumos que faltan para F3

- Excel con macros (convencional, adoquinado, asfalto) para replicar AASHTO 93.
- Corridas CSV de WinDepav con varios espesores, o confirmación de export.
- Fuente de costo por m², mantenimiento y vida útil por alternativa (o autorización de supuestos marcados).
- Diseños históricos y correcciones reales del jefe para el agente learning.
