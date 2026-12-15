# AADP — Agente de Apoyo al Diseño de Pavimentos

Carpeta madre del proyecto. Aquí se trabaja el código en `D:\utec_agentes_ia\aadp`.

> Estado inicial: solo estructura, documentos base y datos. **Todavía no hay código `.py`.**
> El código lo escribe Marlon paso a paso (ver `docs/03_roadmap_curso.md`).

## Qué es

Sistema de apoyo al diseño de pavimentos con validación humana:

1. Recibe el pedido del prospector + estudio de suelos + estudio de tráfico.
2. Extrae y valida datos con procedencia (documento, página, confianza).
3. Detecta si la solución debe ser mixta (algún CBR95 < 6 %).
4. Prepara el cálculo con la herramienta que corresponde (WinDepav, AASHTO 93, OptiPave).
5. Compara alternativas (incluido asfalto) y redacta memoria y presupuesto.
6. Deja memoria reutilizable para el siguiente proyecto.
7. Se detiene en los gates humanos **G1** (analista de ingeniería) y **G2** (jefe de ingeniería de pavimentos).

**Principio rector:** el LLM orquesta y explica; los cálculos son deterministas; el humano decide.

## Estructura

```text
aadp/
  docs/            visión, arquitectura, contrato de datos, roadmap, ADR y corridas
  config/prompts/  prompts versionados por tipo de agente (los completa Marlon)
  data/
    processed/     datos ya transcritos/validados (proyecto_a.json)
    raw/           PDFs y entradas originales (no versionar)
    historical/    diseños históricos (interno, no versionar ni compartir)
  src/aadp/        código fuente: domain, io, agents, memory, evaluation
  scripts/         puntos de entrada CLI (los crea Marlon)
  tests/           pruebas del núcleo determinista y offline
```

## Archivos base ya dejados

| Archivo | Para qué |
|---|---|
| `.env.example` | Plantilla de variables. Copiar a `.env` y completar ahí, nunca en el repo. |
| `.gitignore` | Ignora `.venv/`, `.env`, datos crudos e históricos, caché y salidas. |
| `requirements.txt` | Dependencias del curso (LangChain 1.x + LangGraph + Gemini). |
| `pyproject.toml` | Metadatos del proyecto y configuración mínima. |
| `docs/00_vision.md` | Problema, usuarios, alcance y criterio de éxito. |
| `docs/01_arquitectura.md` | Capas y módulos objetivo. |
| `docs/02_contrato_datos.md` | Campos por calicata y trazabilidad (anexo D). |
| `docs/03_roadmap_curso.md` | Fases del proyecto durante todo el curso y primer corte. |
| `CONTEXTO_GENERAL.md` | Contexto general y reglas de workspace (D: código / G: documentos). Leer primero. |
| `GUIA_PASO_A_PASO.md` | Guía de ejecución clase por clase: esquema, tareas de código y checklist de avance. |
| `data/processed/proyecto_a.json` | Datos verificados del Proyecto A (anexos A–C). |

## Primer paso de trabajo (lo hace Marlon)

```powershell
cd D:\utec_agentes_ia\aadp
git init
C:\Users\user\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
Copy-Item .env.example .env
```

Luego sigue `GUIA_PASO_A_PASO.md` en orden: Fase 0 (setup y primer commit) → Fase 1.0
(diseño de extracción: inventario, contrato JSON, salida dorada, ADR) → Fase 1.1–1.2
(modelos y loader) y, con el núcleo determinista en verde, los agentes.

**Rutas de las clases:** el material de las sesiones S1–S11 está en
`C:\Users\user\OneDrive - Universidad Peruana de Ciencias\_utec_agentes_ia\` (detalle por
sesión en `CONTEXTO_GENERAL.md` §6 y en la sección “Rutas de las clases” de la guía).
No se copia al repo ni a `G:`.

## Fuentes del caso

Los documentos fuente y entregables documentales del caso viven en la carpeta
compartida del proyecto (ver `_LEEME_orden.md` allá). Esta carpeta en `D:` es
el repo de trabajo de código: no duplica los PDFs de `caso_01/` ni los diseños
históricos completos.
