# AADP — Agente de Apoyo al Diseño de Pavimentos

Carpeta madre del proyecto. Aquí se trabaja el código en `D:\utec_agentes_ia\aadp`.

> Estado: Fase 0 completada; docs y contrato actualizados al **foco v1: estabilización
> de suelos**. Todavía no hay código `.py`: lo escribe Marlon paso a paso
> (ver `GUIA_PASO_A_PASO.md` y `docs/03_roadmap_curso.md`).

## Qué es (v1 — estabilización de suelos)

Sistema de apoyo al diseño de pavimentos con validación humana, enfocado primero
en resolver todos los casos de **estabilización / mejoramiento de suelos**:

1. Recibe el pedido del prospector + `estudio_suelos` + `estudio_trafico`
   (+ `estudio_canteras`, tercer documento condicional).
2. Extrae y valida datos con procedencia (documento, página, método, confianza)
   en dos pasadas: locator barato → índice validado → extractor fuerte sobre
   páginas recortadas. La validación de contenido es parte del cierre.
3. Reglas deterministas: CBR95 ≥ 6 % → apta; CBR95 < 6 % → requiere mejoramiento
   y se evalúa reúso con suelo propio (IP < 20, pasa #200 < 35, AASHTO).
4. Tres situaciones: mejorable con suelo propio; requiere cantera y hay datos de
   cantera que cumple; o requiere cantera sin datos → alerta al especialista y
   solicitud de `estudio_canteras` al prospector.
5. Prepara el cálculo de estabilización (WinDepav, modo manual), memoria y
   presupuesto; se detiene en los gates humanos **G1** (analista) y **G2** (jefe
   de ingeniería).
6. Deja memoria reutilizable para el siguiente proyecto.

Los demás tipos de pavimento (rígido AASHTO 93, flexible, adoquinado y
comparativa) se agregan en una fase posterior sobre el mismo contrato.

**Principio rector:** el LLM orquesta y explica; las reglas y cálculos son
deterministas; el humano decide.

## Estructura

```text
aadp/
  docs/            visión, arquitectura, contrato de datos, roadmap, ADR y corridas
  config/prompts/  prompts versionados por tipo de agente (los completa Marlon)
  data/
    processed/     datos ya transcritos/validados (proyecto_a.json, incluye canteras[])
    raw/           PDFs y entradas originales (no versionar)
    historical/    diseños históricos (interno, no versionar ni compartir)
  src/aadp/        código fuente: domain, io, agents, memory, evaluation
  scripts/         puntos de entrada CLI (los crea Marlon)
  tests/           pruebas del núcleo determinista y offline
```

## Archivos base

| Archivo | Para qué |
|---|---|
| `.env.example` | Plantilla de variables. Copiar a `.env` y completar ahí, nunca en el repo. |
| `.gitignore` | Ignora `.venv/`, `.env`, datos crudos e históricos, caché y salidas. |
| `requirements.txt` | Dependencias del curso (LangChain 1.x + LangGraph + Gemini + pypdf/pytest/pydantic). |
| `pyproject.toml` | Metadatos del proyecto y configuración mínima. |
| `docs/00_vision.md` | Problema, usuarios, alcance v1 (estabilización) y criterio de éxito. |
| `docs/01_arquitectura.md` | Capas, flujo v1 y tipos de agente. |
| `docs/02_contrato_datos.md` | Contrato JSON: calicatas, tráfico, canteras y reglas asociadas. |
| `docs/03_roadmap_curso.md` | Fases del proyecto y pendientes. |
| `config/prompts/locator_indice.md` | Prompt del locator barato (1.7.A): devuelve solo `rangos` y `no_encontrado` por PDF. |
| `CONTEXTO_GENERAL.md` | Contexto general y reglas de workspace (D: código / G: documentos). Leer primero. |
| `GUIA_PASO_A_PASO.md` | Guía de ejecución clase por clase: pasos, verificación y referencias de clase. |
| `data/processed/proyecto_a.json` | Salida dorada del Proyecto A (17 calicatas, 3 muestras de cantera Sinchao, ESAL 373,823). |

## Siguiente paso

Fase 0 ya está hecha (`.venv`, `.env`, commit inicial). Ruta actual marcada por Marlon:
**Paso 1.7.A** (índice de páginas con el modelo barato → `data/raw/indice_proyecto_a.json`;
chequeo estructural con `scripts/00b_validar_indice.py` y G1; si Marlon aprueba, se promueve
a `data/processed/indice_proyecto_a.json`) y luego **Paso 1.7.B** (extracción de los rangos
seleccionados). El detalle con referencias de clase está en `GUIA_PASO_A_PASO.md` (Fase
1.7.A/1.7.B). El núcleo 1.1–1.6, la Fase 1.0 y los agentes 01–05 se retoman cuando Marlon
marque la ruta.

**Rutas de las clases:** el material de las sesiones S1–S11 está en
`C:\Users\user\OneDrive - Universidad Peruana de Ciencias\_utec_agentes_ia\` (detalle por
sesión en `CONTEXTO_GENERAL.md` §6 y en la sección “Rutas de las clases” de la guía).
No se copia al repo ni a `G:`.

## Fuentes del caso

Los documentos fuente y entregables documentales del caso viven en la carpeta
compartida del proyecto (ver `_LEEME_orden.md` allá). Esta carpeta en `D:` es
el repo de trabajo de código: no duplica los PDFs de `caso_01/` ni los diseños
históricos completos.
