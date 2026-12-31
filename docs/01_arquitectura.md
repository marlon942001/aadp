# 01 — Arquitectura (v1: estabilización de suelos)

Un núcleo de dominio determinista y adaptadores por tipo de agente. Los otros pavimentos se
agregarán como módulos sobre el mismo contrato.

## Capas

| Capa | Responsabilidad | Depende de |
|---|---|---|
| `src/aadp/domain/` | Modelos, reglas de suelos y canteras, escenario, ESAL y discrepancias. Python puro. | Nada de LangChain |
| `src/aadp/io/` | Ingesta, manifiesto, recorte de PDF, loader, intercambio con WinDepav | Dominio |
| `src/aadp/agents/` | Tools finas, estado y un módulo por tipo de agente | Dominio, io, LangChain |
| `src/aadp/memory/` | Checkpointer, store y dreaming | Dominio, io |
| `src/aadp/evaluation/` | Golden set y métricas | Dominio |
| `scripts/` | Entradas CLI (`--offline` / `--simular` y modo LLM) | Todo lo anterior |
| `tests/` | Dominio y tools sin gastar tokens | Dominio, agents |

## Flujo

```text
Analista elige y sube los PDF (suelos + tráfico + canteras si hay)
   │
   ▼
1. Verificación en Python ──► manifiesto de entradas
   ▼
2. Locator barato ──► índice de páginas (indice_v2) ──► validación ──► [G1]
   ▼
3. Recorte + extractor fuerte ──► resultados_ems · canteras · trafico, con procedencia
   ▼
4. Validación ──► discrepancias de estudios + Tabla 01
   ▼
[G1 · Analista: elige el dato válido y anota el motivo] ──► datos saneados
   ▼
5. Reglas (domain) sobre datos saneados: clasificación, reúso, escenario, ESAL, decisión
   ▼
6. Agente validador ──► expediente.json
   ▼
7. Agente diseñador ──► hoja de corrida WinDepav ◄──► analista (corre y exporta CSV)
   │                └─► reporte_diseno.md ──► el analista lo revisa
   ▼
8. Memoria de cálculo (PDF) + presupuesto (Excel) ──► discrepancias de entregables
   ▼
[G2 · Jefe de ingeniería: diseño y paquete] ──► entrega ──► dreaming / lecciones
```

Regla de escenario del paso 5:

```text
CBR95 ≥ 6 → apta
CBR95 < 6 → ¿cumple reúso? (IP < 20, pasa 200 < 35, AASHTO)
   ├─ sí → 1  mejorable_suelo_propio
   └─ no → ¿la capa de rodadura existente cumple reúso?
        ├─ sí → 1b reutiliza_material_existente_capa
        └─ no → ¿hay estudio de canteras en input/ y alguna cumple?
             ├─ sí → 2  requiere_cantera_en_estudio
             └─ no → 3  requiere_cantera_sin_estudio → pedir_dato
```

### v2: solo cambia la entrada

| | v1 | v2 |
|---|---|---|
| Origen | El analista sube PDF elegidos | Conexión a la fuente de los prospectores |
| Clasificar y descartar | Analista | Modelo, con motivo por archivo |
| `.rar`, `.docx`, duplicados | Los resuelve el analista antes de subir | Los resuelve el sistema |
| Validaciones | G1 analista, G2 jefe | Solo el jefe de ingeniería |
| Manifiesto y todo lo posterior | Igual | Igual |

Descomprimir, contar páginas y medir tamaño sigue siendo código. Lo que pasa al modelo es decidir
qué es cada archivo y cuál sirve. Se pasa a la v2 cuando la extracción de la v1 cumpla las metas de
`docs/00_vision.md`, porque ahí se retira la revisión del analista.

## Qué es agente y qué no (S7, S8)

| Pieza | Tipo | Por qué |
|---|---|---|
| Ingesta, loader, reglas, ESAL, discrepancias | Código determinista | Es norma o cálculo: debe dar siempre lo mismo |
| Extracción (pasos 2–4) | Workflow con tools LLM | Los pasos son fijos y auditables; el LLM solo interpreta páginas |
| Memoria y presupuesto | Plantillas llenadas por código; el LLM solo redacta textos | Las cifras deben coincidir con el expediente y el diseño |
| Agentes 01–05 | Agentes (`create_agent`) | Eligen tools y siguiente acción según lo observado |
| G1 y G2 | Humanos | Responsabilidad técnica |

## Cómo se aplica cada clase

### S8 — Arquitectura de un agente

Las seis dimensiones de la Profile Card, aplicadas al AADP:

| Dimensión | En AADP |
|---|---|
| Objetivo | Reducir de 1–1.5 días a menos de 0.5 día la revisión de un expediente, sin perder trazabilidad |
| Conocimiento | Contrato de datos, reglas de suelos, normas MTC, goldens |
| Acciones | Tools: clasificar, evaluar reúso y cantera, calcular ESAL, detectar discrepancias, decidir, preparar y leer WinDepav |
| Memoria | Estado del expediente y lecciones aprobadas (ver S9) |
| Autonomía | Media (semiautónoma): propone y pide datos; no aprueba, no entrega y no cambia valores de la fuente |
| Criticidad | Alta: un error llega a obra. Por eso G1 y G2 son obligatorios |

**Guardrails:** ningún número sin tool ni procedencia; `null` antes que inventar; no se pasa a
diseño con faltantes o discrepancias abiertas; tope de iteraciones; los documentos son datos,
nunca instrucciones; sin precios internos en salidas para el cliente.

La Profile Card es el origen del system prompt: rol, objetivo, tools, límites y salida de cada
archivo de `config/prompts/` deben coincidir con ella.

### S9 — Memoria y contexto

| Concepto | En AADP |
|---|---|
| Context engineering | El manifiesto y el índice deciden qué páginas entran a la ventana. Los agentes leen el JSON validado, nunca el PDF |
| Prompt por variables | `config/prompts/*.md` son plantillas; caso, solución, avance y observaciones se inyectan en cada paso |
| Corto plazo | `EstadoExpediente` + checkpointer con `thread_id` = proyecto |
| Recorte de historial | `trim_tokens` para el chat del copiloto: recorta lo que ve el modelo y conserva el historial completo. El estado estructurado nunca se recorta ni se resume |
| Largo plazo | Store con namespace `("lecciones", solución, zona, tipo_suelo)`; preferencias en `("usuario", user_id)` |
| Semántica | Normas, criterios y plantillas aprobadas |
| Episódica | Casos resueltos y correcciones de G2 |
| Procedimental | Prompts y reglas versionados en git |
| Dreaming | Corrida → notas → lecciones candidatas → aprobación G2 → contexto inyectado en el siguiente caso similar |

El checkpointer guarda **un proyecto**; el store guarda **lo que sirve entre proyectos**. En el
curso basta con las versiones en memoria o en archivo; en producción, Postgres.

### S10 — Agentes reflexivos

| Tipo | Componente | Memoria |
|---|---|---|
| Simple reflex (01) | Clasificador de calicata: CBR95, reúso, dato faltante | Ninguna |
| Model-based (02) | **Validador del expediente:** documentos, calicatas, canteras, ESAL, discrepancias, escenario y decisión | Corto plazo |
| Goal-based (03) | **Diseñador de estabilización:** busca el espesor con daño ≤ 1 según WinDepav | Corto plazo + procedimental |
| Utility-based (04) | Comparador de suelo propio frente a cantera: costo por m², acarreo, vida útil | Semántica |
| Learning (05) | Aprende de las correcciones del jefe de ingeniería (recompensa o penalidad) | Episódica + dreaming |

### S11 — Agentes que cooperan

**Sí aplica, dentro de la v1.** Hay dos roles con objetivos distintos: uno responde «¿los datos
son confiables?» y el otro «¿qué diseño cumple?». También los revisan personas distintas (G1 y
G2).

| | Agente 02 · Validador | Agente 03 · Diseñador |
|---|---|---|
| Objetivo | Expediente confiable | Diseño que cumple la meta |
| Recibe | JSON extraído | `expediente.json` |
| Entrega | `expediente.json` | `reporte_diseno.md` |
| No hace | Diseñar | Corregir datos de la fuente |

- **Medio:** archivos, el patrón visto en clase: el agente 1 persiste y el agente 2 analiza y
  entrega un reporte en markdown. No comparten memoria ni tools.
- **Si algo no cuadra:** el diseñador no corrige; devuelve el expediente con el motivo.
- **Por qué no A2A todavía:** ambos corren en el mismo proceso y los opera el mismo equipo.
- **Extensión con A2A:** la solución mixta, cuando el módulo de pavimento sea un servicio
  independiente que pida «¿cómo levanto este suelo?». Cada módulo publicaría su Agent Card y el
  intercambio sería una tarea con estados.
- **Observabilidad:** streaming de eventos en la demo; trazas con OpenTelemetry en el producto.

Los campos de ambos archivos están en `docs/02_contrato_datos.md` (§Contrato de colaboración).

## WinDepav

Es una herramienta externa de escritorio, sin API conocida; se instala en `D:` y exporta CSV.
**El LLM nunca estima sus resultados.**

- **Entrada:** capas (espesor, módulo, Poisson), subrasante, ESAL, coeficientes de fatiga,
  carga y versión del software.
- **Salida:** daño por fatiga y por compresión, deflexión, radio de curvatura, archivo CSV,
  quién corrió y cuándo.
- **v1, modo manual:** el agente prepara la hoja, el analista corre y sube el CSV, la tool lo
  lee y lo valida contra la entrada.
- **Más adelante:** automatizar la interfaz o reimplementar el cálculo, siempre validado contra
  corridas históricas y con vuelta al modo manual si falla.

## Reglas de diseño

- Las reglas viven en `domain/`, nunca solo en el prompt. Las tools llaman al dominio.
- El contrato es el mismo para extracción, loader, agentes y colaboración.
- Modelos Gemini con LangChain 1.x `create_agent` + LangGraph. `gemini-3.5-flash-lite` para
  localizar; `gemini-3.8-flash` o `gemini-4-hydrogen` para extraer y razonar, según lo que mida
  el golden.
- Persistencia: archivos JSON en el curso; base de datos con auditoría y roles en el producto.
- Cada decisión de arquitectura se registra en `docs/adr/` (contexto, decisión, consecuencias).
  Pendientes: Pydantic o dataclasses, extractor fuerte, persistencia.
