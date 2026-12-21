# 03 — Roadmap del curso (v1 · foco estabilización de suelos)

El proyecto se construye por fases durante todo el curso. La S10 no es la
entrega final: es el corte en que el núcleo ya tiene agentes reflexivos.

**Decisión de alcance (16/12/2026):** la v1 resuelve primero todas las
casuísticas de **estabilización / mejoramiento de suelos** (reúso del suelo
propio vs cantera y las tres situaciones). Los demás tipos de pavimento se
agregan después, cuando la base de suelos esté sólida.

| Fase | Objetivo | Evidencia |
|---|---|---|
| F0 — Fundaciones | Repo en `D:`, visión, arquitectura, contrato de datos, entorno | Esta carpeta madre |
| F1 — Núcleo determinista | Diseño de extracción (contrato, salida dorada, ADR) + modelos, loader, reglas CBR / reúso / cantera / escenarios, detector de discrepancias | Docs de diseño + `pytest` verde, sin API |
| F2 — Agentes 01–02 | Simple reflex (calicatas: apta / requiere mejoramiento / cantera) y model-based (expediente con escenario y decisión) con Gemini | `scripts/` + salidas en `docs/runs/` |
| F3 — Agentes 03–05 | Goal-based (diseño de estabilización con WinDepav), utility-based (suelo propio vs cantera) y learning (correcciones del especialista) con insumos reales | Scripts + evidencia |
| F4 — Colaboración (S11) | Solución mixta como colaboración entre módulos (mejoramiento ↔ pavimento); esquema por archivos y posible A2A | Documento + demo |
| F5 — Producto | Persistencia, memoria por capas, evals continuas, interfaz mínima | MVP usable |
| F6 — Otros pavimentos (posterior) | Rígido AASHTO 93, flexible, adoquinado y comparativa, sobre el mismo contrato | Módulos + casos resueltos |

## Primer corte (orden de trabajo para Marlon)

1. Fase 0: `git init`, `.venv`, dependencias, `.env` local y commits base (ver `GUIA_PASO_A_PASO.md`).
2. Fase 1.0 (diseño, sin código): `docs/inventario_fuentes.md`, contrato JSON congelado (con `canteras[]`), salida dorada declarada y ADR del método de extracción (dos pasadas).
3. `__init__.py` de los paquetes y modelos de dominio en `src/aadp/domain/models.py` (incluye `Cantera`).
4. Loader en `src/aadp/io/loader.py` sobre `data/processed/proyecto_a.json` (valida calicatas, tráfico y canteras).
5. Reglas en `src/aadp/domain/rules.py` (CBR, reúso, cantera, escenario, decisión) y discrepancias en `src/aadp/domain/discrepancies.py`.
6. Tests del núcleo en `tests/`: 15 aptas; C-03 y C-05 requieren mejoramiento y no cumplen reúso → requieren cantera; cantera Sinchao (3 muestras) apta; escenario `requiere_cantera_en_estudio` (con salvedad documental); 6 discrepancias; decisión `resolver_discrepancias`; casos sintéticos de las 3 situaciones.
7. Recién después: extractor contra el loader (1.7), estado, tools, prompts y agentes 01–02.

## Insumos que faltan o quedan pendientes

- **Informe formal de cantera Sinchao** (el prospector lo pasó por otro medio; no está en `caso_01`). La Tabla 03 de la memoria (pág. 8) da el resumen; si llega el informe, se registra como `estudio_canteras` con su archivo, páginas y procedencia.
- Corridas CSV de WinDepav con varios espesores, o confirmación de export (para el agente 03).
- Fuente de costo por m², mantenimiento y vida útil para suelo propio vs cantera (o autorización de supuestos marcados) (para el agente 04).
- Diseños históricos y correcciones reales del jefe para el agente learning (o correcciones simuladas marcadas como tales).
- Para F6 (otros pavimentos): Excel con macros (convencional, adoquinado, asfalto) para replicar AASHTO 93 y casos resueltos por tipo.
