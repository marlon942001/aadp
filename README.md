# AADP — Agente de Apoyo al Diseño de Pavimentos

Sistema de apoyo al diseño de pavimentos con validación humana. La v1 resuelve
**estabilización / mejoramiento de suelos**: lee los estudios de suelos, tráfico y canteras,
valida los datos con su fuente, aplica reglas deterministas, prepara el diseño y redacta la
memoria y el presupuesto para que un ingeniero los apruebe.

**Empezar por [`CONTEXTO_GENERAL.md`](CONTEXTO_GENERAL.md)**: decisiones, estado, próximos
pasos y mapa de documentos. La ejecución está en [`GUIA_PASO_A_PASO.md`](GUIA_PASO_A_PASO.md).

## Estructura

```text
aadp/
  CONTEXTO_GENERAL.md   único contexto vigente
  GUIA_PASO_A_PASO.md   pasos, verificación y clase que se aplica
  docs/                 visión, arquitectura, contrato, roadmap y casos
    adr/  runs/         decisiones registradas y evidencia de corridas
  config/prompts/       prompts versionados
  data/processed/       goldens validados
  data/raw/             copias locales por caso (no se versiona)
  data/historical/      diseños históricos (interno, no se versiona)
  src/aadp/             domain, io, agents, memory, evaluation
  scripts/              puntos de entrada CLI
  tests/                pruebas sin API
```

## Entorno

```powershell
cd D:\utec_agentes_ia\aadp
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
```

Copiar `.env.example` a `.env` y completar `GOOGLE_API_KEY`. `.env` y `.venv/` nunca se versionan.
