# Contexto general — AADP

**Documento de contexto del proyecto.** Leer primero en cada sesión nueva.
Complementa `docs/00_vision.md` (alcance), `docs/01_arquitectura.md` (capas),
`docs/02_contrato_datos.md` (datos) y `docs/03_roadmap_curso.md` (fases).
El contexto maestro del caso (con el bloque «ESTADO VIGENTE») sigue en la
carpeta compartida de `G:`; ver el mapa de archivos más abajo.

- **Proyecto:** AADP — Agente de Apoyo al Diseño de Pavimentos.
- **Caso:** Proyecto A (CA-893 anonimizado), camino vecinal rural, sierra norte.
- **Estado al 15/12/2026:** repo revisado y alineado con las rutas reales de las clases
  (ver §6); `requirements.txt` y `pyproject.toml` ya incluyen lo necesario para tests y
  lectura de PDF; `.gitignore` cubre `*.egg-info/`. Sigue **sin código `.py`**: el código
  lo escribe Marlon empezando por la Fase 0 de `GUIA_PASO_A_PASO.md`.

---

## 1. Qué es el sistema (resumen)

Sistema de apoyo al diseño de pavimentos con validación humana. Recibe el
pedido del prospector + estudio de suelos + estudio de tráfico; extrae y valida
datos con procedencia; detecta si la solución pasa a mixta (algún CBR95 < 6 %);
prepara el cálculo con la herramienta correcta (WinDepav, AASHTO 93, OptiPave);
compara alternativas (incluido asfalto); redacta memoria y presupuesto; y deja
memoria reutilizable por zona, tipo de suelo y solución.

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
  CBR95 entre 5.73 % y 19.79 %. Solo **C-03 (5.73)** y **C-05 (5.93)** bajan de
  6 % → disparan mejoramiento/solución mixta (2 % cemento, CBR asumido 10 %,
  a confirmar con laboratorio). Ambas traen alerta de cemento: IP y pasa #200
  fuera del criterio AASHTO (IP 5–20, pasa #200 ≤ 35 %).
- **Tráfico:** 373,823 EE en 10 años (estación crítica), calculados para
  flexible/semirrígido; para concreto se recalculan.
- **Diseño de referencia:** 20 cm de base estabilizada al 3.5 % MH; daños
  WinDepav 0.092 (fatiga) y 0.060 (compresión), ambos ≤ 1.
- **6 discrepancias conocidas** que el validador debe detectar: «treinta y dos
  (51)» calicatas; texto de otro proyecto (reservorio) en el estudio de suelos;
  17 muestras resumidas vs 51 declaradas; dos hojas APU de otros proyectos
  (15 cm y 17 cm, cemento GU, aditivo líquido, motoniveladora); capturas
  WinDepav con E de subrasante 633 vs 857.6 kg/cm² (corridas distintas).
- Detalle completo: anexos A–D de `Contexto_caso_AADP.pdf` en `G:` y el JSON
  procesado en `D:` (`data/processed/proyecto_a.json`).

## 4. Acuerdo de trabajo (humano – IA)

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

Sigue `GUIA_PASO_A_PASO.md` en orden: **Fase 0** (setup) → **Fase 1.0** (diseño de
extracción: inventario, contrato, salida dorada, ADR) → **Fase 1.1–1.2** (modelos y
loader). Resumen de la Fase 0 (el detalle y los “qué debes ver” están en la guía):

```powershell
cd D:\utec_agentes_ia\aadp
git init
C:\Users\user\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
Copy-Item .env.example .env      # y pega tu API key dentro de .env
git check-ignore -v .env         # debe responder .gitignore:2:.env
python -c "import json; d=json.load(open('data/processed/proyecto_a.json', encoding='utf-8')); print(len(d['calicatas']), d['calicatas'][0]['calicata'], d['calicatas'][0]['cbr_95'])"
```

Debe imprimir `17 C-03 5.73`. Luego el primer commit es el paso 0.5 de la guía.
Después sigue el orden de `docs/03_roadmap_curso.md` (F1 dominio → F2 agentes
01–02 → F3 agentes 03–05 con insumos reales → F4 colaboración S11).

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
