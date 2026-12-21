# 01 — Arquitectura objetivo (v1 · estabilización de suelos)

No son scripts sueltos por clase. Es un proyecto con un núcleo de dominio y
adaptadores por tipo de agente. El alcance v1 es **estabilización / mejoramiento
de suelos**; el contrato y las capas dejan puertas de extensión para agregar
otros pavimentos después sin romper lo existente.

## Capas

| Capa | Responsabilidad | Depende de |
|---|---|---|
| `src/aadp/domain/` | Modelos (calicata, cantera, tráfico, proyecto), reglas CBR / reúso de suelo propio / cantera / escenarios y detector de discrepancias. Python puro, testeable sin API. | Nada de LangChain |
| `src/aadp/io/` | Cargar y validar datos (`loader.py`); tools de extracción (hash, páginas, recorte con `pypdf`, validación de candidato); persistir estado del proyecto. | Dominio |
| `src/aadp/agents/` | Tools finas + fábrica de agentes + una clase por tipo de agente reflexivo. Incluye el extractor (workflow o agente con tools, según ADR de 1.7). | Dominio, io, LangChain |
| `src/aadp/memory/` | Memoria por capas: working, semántica, episódica, procedimental. | Dominio, io |
| `src/aadp/evaluation/` | Métricas y golden set (incluye calicatas, tráfico y canteras). | Dominio |
| `scripts/` | Entrypoints CLI finos (argumentos `--offline/--simular` y modo LLM). | Agents |
| `tests/` | Pruebas del dominio y de tools offline, sin gastar tokens. | Dominio, agents |

## Flujo v1 (estabilización de suelos)

```text
Prospector: pedido (proyecto + solución) + estudio_suelos + estudio_trafico
            (+ estudio_canteras condicional; o segmento de canteras en suelos)
        │
        ▼
Extracción híbrida en dos pasadas:
  1) locator barato (gemini-3.5-flash-lite) → índice estructurado de páginas
     (chequeo estructural por código: esquema, páginas, bloque del contrato y
      cobertura; la evidencia literal es apoyo para G1, no se contrasta contra el PDF)
  2) recorte de páginas candidatas (pypdf) → extractor fuerte
     (gemini-3.8-flash o gemini-4-hydrogen) → JSON candidato con procedencia
     y confianza; bloques: calicatas[], trafico, canteras[] y documentos
        │
        ▼
Validación de contenido (parte de la extracción): esquema + evidencia +
conteos + ΣEE = ESAL + rangos → observaciones → [G1 · Analista]
        │
        ▼
Reglas deterministas (domain/rules.py):
  CBR95 ≥ 6 → apta
  CBR95 < 6 → ¿cumple reúso? (IP < 20, pasa_200 < 35, AASHTO)
        ├─ sí → mejorable con su propio suelo (situación 1)
        └─ no → requiere cantera
                 ├─ cantera disponible y cumple → situación 2 (con aprobación)
                 └─ sin datos de cantera → situación 3:
                      alerta al especialista + solicitar estudio_canteras
                      al prospector (si llega, se re-evalúa)
        │
        ▼
Diseño de estabilización (WinDepav manual; el dominio valida) → [G2 · Jefe]
        │
        ▼
Memoria de cálculo + presupuesto → entrega → dreaming / lecciones
```

La **validación de contenido** se hace en el cierre de la extracción (no se
delega al LLM): si el candidato no pasa loader/validadores/diff contra el
dorado, no se promueve; lo dudoso va a G1. Las **discrepancias** del expediente
se conservan como observaciones (p. ej. «treinta y dos (51)»).

## Mapa de tipos de agente sobre el dominio de estabilización

| Tipo | Componente AADP | Memoria |
|---|---|---|
| Simple reflex | Clasificador de calicata (CBR < 6 → requiere mejoramiento; reúso → suelo propio o cantera; falta dato → observación) | Ninguna |
| Model-based reflex | Validador del expediente (estado: documentos, calicatas, canteras, discrepancias, escenario, decisión) | Corto plazo |
| Goal-based | Diseñador de estabilización (espesor / % cemento con WinDepav que cumple daño ≤ 1) | Corto plazo + procedimental |
| Utility-based | Comparador de alternativas de estabilización (suelo propio vs cantera: precio/m², vida útil) | Semántica |
| Learning | Crítico = jefe de ingeniería (feedback G2, excepciones aprobadas y dreaming) | Episódica + dreaming |

## Reglas de diseño

- Las reglas de negocio viven en `domain/`, nunca solo en el prompt.
- Las tools llaman al dominio; el LLM orquesta y explica, no calcula.
- El prompt versionado dice qué tools usar y en qué orden, no cargas de reglas.
- Modelos: familia Gemini vía `langchain-google-genai`; orquestación LangChain 1.x `create_agent` + LangGraph.
- El contrato (`docs/02_contrato_datos.md`) es el mismo entre extracción,
  loader, reglas, agentes y colaboración S11; `canteras[]` es opcional para no
  romper proyectos sin cantera.
- Los otros tipos de pavimento se incorporan como módulos/reglas nuevos sobre
  el mismo contrato; no se borra ni se condiciona el núcleo de estabilización.

## Decisiones

Registrar en `docs/adr/` cada decisión relevante (formato: contexto, decisión,
consecuencias). Ejemplos pendientes: Pydantic vs dataclasses, persistencia
JSON/SQLite/Postgres, modelo ligero vs de razonamiento por tarea, extractor
como workflow con tools vs agente ReAct.
