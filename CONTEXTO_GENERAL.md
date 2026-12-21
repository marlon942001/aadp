# Contexto general — AADP

**Documento de contexto del proyecto.** Leer primero en cada sesión nueva.
Complementa `docs/00_vision.md` (alcance), `docs/01_arquitectura.md` (capas),
`docs/02_contrato_datos.md` (datos) y `docs/03_roadmap_curso.md` (fases).
El contexto maestro del caso (con el bloque «ESTADO VIGENTE») sigue en la
carpeta compartida de `G:`; ver el mapa de archivos más abajo.

- **Proyecto:** AADP — Agente de Apoyo al Diseño de Pavimentos.
- **Alcance v1 (16/12/2026):** foco en **estabilización / mejoramiento de suelos**
  (reúso del suelo propio vs. cantera y las tres situaciones). Otros tipos de pavimento
  (rígido AASHTO 93, flexible, adoquinado y comparativa) quedan para una fase posterior.
- **Caso:** Proyecto A (CA-893 anonimizado), camino vecinal rural, sierra norte.
- **Estado al 16/12/2026:** docs, contrato y golden actualizados al foco v1; el JSON
  dorado ya incluye `canteras[]` (3 muestras de la cantera Sinchao, Tabla 03 de la
  memoria pág. 8). Fase 0 completada (commits `277ebaa` y `0743f15`); sigue **sin
  código `.py`**: el código lo escribe Marlon desde la Fase 1.0 de `GUIA_PASO_A_PASO.md`.

---

## 1. Qué es el sistema (resumen)

Sistema de apoyo al diseño de pavimentos con validación humana. En la **v1** se
enfoca en **estabilización / mejoramiento de suelos**: recibe el pedido del
prospector + `estudio_suelos` + `estudio_trafico` (+ `estudio_canteras`, tercer
documento condicional); extrae en dos pasadas (locator barato → índice validado →
extractor fuerte sobre páginas recortadas) y valida el contenido con procedencia;
aplica reglas deterministas:

- CBR95 ≥ 6 % → calicata apta (suelo propio sirve).
- CBR95 < 6 % → requiere mejoramiento; evalúa reúso con suelo propio
  (`ip < 20`, `pasa_200 < 35`, clasificación AASHTO) → **mejorable con suelo
  propio** o **requiere cantera**.
- Tres situaciones: (1) mejorable con suelo propio; (2) requiere cantera y hay
  datos de cantera que cumple; (3) requiere cantera y no hay datos → alerta al
  especialista + solicitud de `estudio_canteras` al prospector.
- Prepara el cálculo de estabilización con WinDepav (modo manual), redacta
  memoria/presupuesto y deja memoria reutilizable. Otros pavimentos y la
  comparativa quedan para la fase posterior.

- **Prospector:** define la solución que quiere la entidad; envía los estudios.
- **Gate G1 — Analista de ingeniería:** valida los datos extraídos.
- **Gate G2 — Jefe de ingeniería de pavimentos:** aprueba diseño y paquete.
- **Principio rector:** el LLM orquesta y explica; los cálculos son
  deterministas (dominio/tools); el humano decide. Ningún número sin fuente.

## 2. Reglas de workspace: D: para código, G: para documentos

Esta es la regla operativa central del proyecto. Comprobado en este equipo
(10/12/2026): `G:` es Google Drive montado (proceso `GoogleDriveFS`, sistema
de archivos reportado FAT32) y `D:` es disco local NTFS.

| | `D:\utec_agentes_ia\aadp` | `G:\...\_agente_diseño_pavimentos` |
|---|---|---|
| Rol | **Taller de código** | **Fuentes del caso y entregables documentales** |
| Ruta | 23 caracteres, sin espacios ni `ñ` | 89 caracteres, con espacios y `ñ` |
| Lectura de prueba (JSON ×20) | 37 ms | 211 ms |
| Visibilidad | Solo este equipo | Toda persona con acceso a la carpeta compartida |

### Reglas

- **R1 — Código solo en `D:`.** En `D:\utec_agentes_ia\aadp` viven el código
  fuente (cuando Marlon lo escriba), `.venv`, `.git`, `.env`, tests y salidas.
  Ahí se itera el 90 % del tiempo.
- **R2 — `G:` solo guarda documentos.** Fuentes originales (`caso_01/`:
  estudios y memoria), transcripción de reunión, documento maestro de contexto,
  entregables vigentes (`ProfileCard_AADP.*`, `Contexto_caso_AADP.pdf`) y
  `_generadores_docs/` (scripts que regeneran esos documentos, no el agente).
  El mapa completo está en `_LEEME_orden.md` de esa carpeta.
- **R3 — Prohibido en `G:`:** `.venv/`, `.git/`, `__pycache__/`, cachés de IDE
  y cualquier entorno de Python. Son miles de archivos pequeños que Drive
  sincroniza en vano (el `.venv` anterior ocupó 93 MB compartidos y fue
  eliminado; se recrea en `D:` con `pip install -r requirements.txt`).
- **R4 — Secretos e interno nunca a `G:`:** la API key (`.env`), los diseños
  históricos completos, los precios/costos internos y las correcciones del
  jefe quedan solo en `D:` (y en `data/historical/`, ignorado por git). Nada
  de eso se muestra en entregables para el grupo.
- **R5 — El puente entre discos es mínimo y explícito:** los datos ya
  transcritos viven en `D:\utec_agentes_ia\aadp\data\processed\proyecto_a.json`
  (copia de los anexos A–C). Los PDFs originales no se duplican en el repo:
  `data/raw/` es solo para copias locales temporales e ignorada por git.
- **R6 — Exportar a `G:` solo al cerrar un hito:** Profile Card, contexto del
  caso o salidas validadas se copian/exportan a `G:` con su nombre vigente
  (sin sufijos `_v1/_v2`: se sobrescribe el vigente). Nunca se trabaja el
  borrador diario en `G:`.
- **R7 — Rutas de código cortas y ASCII.** Nada de código bajo rutas con
  espacios o `ñ`: rompen comillas, codificación de consola y herramientas
  (pip/git lo sufren con rutas profundas de entorno). Por eso el repo vive en
  `D:\utec_agentes_ia\aadp` y no bajo la ruta compartida de `G:`.
- **R8 — Una cosa en cada lugar.** Si un archivo es código, entorno o secreto
  → `D:`. Si es fuente del caso o entregable documental → `G:`. Ante la duda,
  no copiar a `G:` hasta cerrar el hito (R6).

### Checklist antes de copiar algo de D: a G:

1. ¿Es un `.py` de trabajo, una carpeta `.venv/.git` o un caché? → No va. (§R3)
2. ¿Contiene claves, URLs con token o la `.env`? → No va. (§R4)
3. ¿Contiene históricos, precios internos o correcciones identificables? → No va. (§R4)
4. ¿Es todavía un borrador sin validar? → Se queda en `D:` hasta cerrar hito. (§R6)

## 3. Datos verificados del Proyecto A (snapshot)

- **Suelos:** 17 muestras de subrasante con datos (de 51 calicatas declaradas);
  CBR95 entre 5.73 % y 19.79 %. **15 aptas** (CBR95 ≥ 6 %). **C-03 (5.73)** y
  **C-05 (5.93)** requieren mejoramiento y **no cumplen reúso con suelo propio**:
  C-03 tiene IP 23.22 (≥ 20), pasa 200 69.2 (≥ 35) y AASHTO A-6(7); C-05 tiene
  IP 20.23 (≥ 20), pasa 200 32.92 (cumple) y AASHTO A-2-4(0) → ambas **requieren
  cantera**.
- **Tráfico:** 373,823 EE en 10 años (estación crítica), calculados para
  flexible/semirrígido; para concreto se recalculan.
- **Cantera Sinchao:** Tabla 03 de la memoria de cálculo (pág. 8, imagen), 3
  muestras C-01/C-02/C-03: LL 29.02/28.87/29.12; IP 6.16/5.87/6.20 (todas < 20);
  pasa 200 7.48/9.26/8.21 (todas < 35); AASHTO A-1-b(0); MDS 2.150/2.150/2.160
  g/cm³; OCH 6.50/6.50/6.54 %; CBR95 44.00/47.02/40.40 %; SUCS no aparece en la
  tabla (`null`). **Cumple** los criterios de reúso. El **informe formal de
  cantera no está en `caso_01`** (el prospector lo pasó por otro medio; solo está
  el resumen de la memoria) → observación/solicitud al prospector. Escenario
  técnico del Proyecto A: `requiere_cantera_en_estudio` (situación 2) con esa
  salvedad documental.
- **Diseño de referencia:** 20 cm de base estabilizada al 3.5 % MH con 100 % de
  material de cantera Sinchao; daños WinDepav 0.092 (fatiga) y 0.060
  (compresión), ambos ≤ 1. La memoria legada también menciona mejoramiento de
  20 cm con 2 % MH en las zonas de C-03 y C-05 (a confirmar con el especialista
  si usó suelo propio como excepción o material de cantera).
- **6 discrepancias conocidas** que el validador debe detectar: «treinta y dos
  (51)» calicatas; texto de otro proyecto (reservorio) en el estudio de suelos;
  17 muestras resumidas vs 51 declaradas; dos hojas APU de otros proyectos
  (15 cm y 17 cm, cemento GU, aditivo líquido, motoniveladora); capturas
  WinDepav con E de subrasante 633 vs 857.6 kg/cm² (corridas distintas).
- Detalle completo: anexos A–D de `Contexto_caso_AADP.pdf` en `G:` y el JSON
  procesado en `D:` (`data/processed/proyecto_a.json`, ahora con bloque `canteras`).

## 4. Acuerdo de trabajo (humano – IA)

- **Modo paso a paso (16/12/2026):** Marlon marca la ruta de cada paso; el
  asistente garantiza que cada paso use como referencia la sesión/clase que
  corresponde (carpeta y material de `$CLASES`, ver §6), recomienda según lo
  visto en clase y mantiene guía, docs y contrato. No adelanta fases ni escribe
  `.py`.
- **Marlon escribe el código.** El asistente no crea archivos `.py` salvo
  pedido expreso; guía con el paso a paso, propone contratos y revisa lo que
  Marlon avance.
- Primero el núcleo determinista (`src/aadp/domain/` + `tests/` en verde sin
  API); recién después los agentes. Los conteos y decisiones que salen en la
  evidencia los verifica el dominio, no solo el texto del LLM.
- Las reglas de negocio viven en el dominio, nunca solo en el prompt.
- Nada sensible (claves, históricos, costos internos) se escribe en archivos
  compartidos ni se pega en entregables del grupo.

## 5. Siguiente paso

**Fase 0 completada** (commits `277ebaa` y `0743f15`). Los docs se actualizaron
al foco v1 (estabilización de suelos) y el JSON dorado incorpora `canteras[]` y
`documentos.estudio_canteras`. Primero commitea esta actualización (revisa
`git status --short`; deben aparecer solo docs/JSON, nunca `.env` ni `.venv/`):

```powershell
cd D:\utec_agentes_ia\aadp
git add CONTEXTO_GENERAL.md README.md GUIA_PASO_A_PASO.md docs data/processed/proyecto_a.json
git commit -m "Docs: foco v1 estabilizacion de suelos, canteras y extraccion en dos pasadas"
git status --short
```

**Ruta actual marcada por Marlon (16/12/2026):** ejecutar primero el **Paso 1.7.A**
(índice de páginas con el modelo barato `gemini-3.5-flash-lite` sobre `estudio_suelos` y
`estudio_trafico`, más `estudio_canteras` si existe; el script arma el `indice_v1` en
`data/raw/indice_proyecto_a.json`, `scripts/00b_validar_indice.py` hace el chequeo
estructural mínimo y G1 lo revisa; si Marlon dice “sí”, se promueve a
`data/processed/indice_proyecto_a.json`) y después el **Paso 1.7.B** (extracción de los
rangos seleccionados con el modelo fuerte). El prompt del locator es
`config/prompts/locator_indice.md`; el detalle con referencias de clase está en
`GUIA_PASO_A_PASO.md` (Fase 1.7.A y 1.7.B). El núcleo 1.1–1.6, la Fase 1.0 y los agentes se
retoman cuando Marlon marque la ruta; el orden general está en `docs/03_roadmap_curso.md`.

## 6. Rutas de las clases (material local)

Todo el material del curso está en tu OneDrive local de la universidad, **fuera del repo
y fuera de `G:`** (no hay que copiarlo ni versionarlo):

```powershell
$CLASES = "C:\Users\user\OneDrive - Universidad Peruana de Ciencias\_utec_agentes_ia"
dir $CLASES                                        # 11 carpetas: S1 .. S11
explorer "$CLASES\S10 Agentes reflexivos"          # abrir una sesión (comillas por los espacios)
```

| Sesión | Carpeta dentro de `$CLASES` | Material clave | Para qué la usas en AADP |
|---|---|---|---|
| S1 | `S1 Introducción a agentes inteligentes orquestables` | `S01 - AI Agents - Sábado.pdf`, `transcripcion.txt` | Vocabulario base: agente orquestable, autonomía. |
| S2 | `S2 Bases para agentes LLM` | `_taller_1_LLMs_fundamentals.pdf` | LLM, contexto, herramientas. |
| S3 | `S3 Arquitectura funcional para agentes LLM` | `Guia_S3_Arquitectura_Agentes_LLM.pdf`, `2_hello_world_agent.ipynb` | Primer agente y loop; base de `create_agent`. |
| S4 | `S4 Evaluación de modelos LLM` | `_taller_5_LLMs_evaluation.pdf` | Fases 1.0.3 y 8: golden set, métricas, comparación de modelos. |
| S5 | `S5 Ingeniería de prompts funcionales` | `20261117_Exportacion.PDF`, `Ejercicios\e6-integrador-extraccion-legal\` | Fases 1.0 y 1: salida estructurada, contrato JSON, esquema. |
| S6 | `S6 Razonamiento mediante prompts` | PDF de la sesión, `ejercicios 2\ejercicios 2\` y `ejercicios 3\ejercicios 3\` | Fases 1.0.4 y 2: ReAct, elegir estrategia por observación. |
| S7 | `S7 Modularización de prompts en agentes` | PDF de la sesión, `ejercicios 4\ejercicios 4\` (`e2-contrato-y-gate`, `e5-hitl`, `v3-pipeline-dos-gates`), `MARLON_CHOCCE-integrador-extraccion-legal.md` | Fases 1.0 y 1: workflow vs. agente, gates, HITL, contratos. |
| S8 | `S8 Arquitectura de un agente` | `SES8_M4_AgenticArchitecture.pdf`, `AGENTS.md` | Fases 0, 2 y 3: loop, tools, estado, Profile Card, HITL. |
| S9 | `S9 Agentes con memoria contextual` | `SES9_M4_AgenticMemory.pdf`, `repaso\Guia_S8_S9_Agentes_y_Memoria.pdf`, papers, `tarea04dic.png` | Fases 1.0, 3 y 4: working memory, 4 capas, dreaming, procedencia. |
| S10 | `S10 Agentes reflexivos` | `SES10_M4_ReflexAgents.pdf`, `tarea09_12.png`, `referencias.txt` (repo `alzamoralabs/agents26_m4s10`), `transcripcion.txt` | Fases 2–7: 5 tipos de agente reflexivo y scripts 01–05. |
| S11 | `S11 Agentes que cooperan` | `SES11_M4_CollaborativeAgents.pdf`, `transcripcion.txt` | Fase 9: colaboración por archivos, A2A, roles naturales. |

Notas:

- Las transcripciones (`transcripcion.txt`) son útiles para revisar qué pidió el profesor
  o cómo explicó un concepto; el PDF de la sesión es la referencia corta.
- La tarea de S10 pide actualizar el Profile Card (memoria + tipos de agentes reflexivos)
  e implementar en Python **conforme a los ejemplos** (`create_agent` de LangChain 1.x).
- El repo de clase (`alzamoralabs/agents26_m4s10`) usa un script autocontenido por tipo de
  agente; en AADP los mismos 5 tipos viven en `src/aadp/agents/` y los entrypoints en
  `scripts/01_…` a `05_…`. El bosquejo probado está en
  `G:\...\_agente_diseño_pavimentos\codigo_s10\` (solo consulta; el código bueno se
  reescribe en `D:`).
- La tarea de S11 (analizar y sustentar colaboración + esquema por archivos/A2A) tiene
  fecha y formato por confirmar en Classroom.
