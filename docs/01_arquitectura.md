# 01 — Arquitectura objetivo

No son scripts sueltos por clase. Es un proyecto con un núcleo de dominio y
adaptadores por tipo de agente.

## Capas

| Capa | Responsabilidad | Depende de |
|---|---|---|
| `src/aadp/domain/` | Modelos, reglas CBR/cemento y detector de discrepancias. Python puro, testeable sin API. | Nada de LangChain |
| `src/aadp/io/` | Cargar y validar datos; persistir estado del proyecto. | Dominio |
| `src/aadp/agents/` | Tools finas + fábrica de agentes + una clase por tipo de agente reflexivo. | Dominio, io, LangChain |
| `src/aadp/memory/` | Memoria por capas: working, semántica, episódica, procedimental. | Dominio, io |
| `src/aadp/evaluation/` | Métricas y golden set por tipo de solución. | Dominio |
| `scripts/` | Entrypoints CLI finos (argumentos `--offline/--simular` y modo LLM). | Agents |
| `tests/` | Pruebas del dominio y de tools offline, sin gastar tokens. | Dominio, agents |

## Mapa de tipos de agente sobre el mismo dominio

| Tipo | Componente AADP | Memoria |
|---|---|---|
| Simple reflex | Clasificador de calicata (CBR < 6 → mixta; falta dato → observación) | Ninguna |
| Model-based reflex | Validador del expediente (estado: documentos, calicatas, discrepancias, decisión) | Corto plazo |
| Goal-based | Diseñador por tipo (espesor que cumple el método) | Corto plazo + procedimental |
| Utility-based | Comparador de alternativas (precio/m² y vida útil) | Semántica |
| Learning | Crítico = jefe de ingeniería (feedback G2 y dreaming) | Episódica + dreaming |

## Reglas de diseño

- Las reglas de negocio viven en `domain/`, nunca solo en el prompt.
- Las tools llaman al dominio; el LLM orquesta y explica, no calcula.
- El prompt versionado dice qué tools usar y en qué orden, no cargas de reglas.
- Modelos: familia Gemini vía `langchain-google-genai`; orquestación LangChain 1.x `create_agent` + LangGraph.
- Flujo de referencia: correo del sistema interno → extracción → validación **[G1]** → ¿CBR < 6? → mixta → router por tipo → cálculo → comparativa → memoria → **[G2]** → entrega → dreaming.

## Decisiones

Registrar en `docs/adr/` cada decisión relevante (formato: contexto, decisión,
consecuencias). Ejemplos pendientes: Pydantic vs dataclasses, persistencia
JSON/SQLite/Postgres, modelo ligero vs de razonamiento por tarea.
