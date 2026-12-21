# Guía paso a paso — Esquema del proyecto AADP

**Para qué sirve este documento (un solo tiro, tres pájaros):**

1. **Repaso de clases:** cada paso indica qué sesión revisitar y qué concepto aplicar.
2. **Esquema del proyecto:** cómo se ordenan las piezas (dominio, agentes, memoria, evals, colaboración).
3. **Avance con tareas de código:** lista ejecutable en orden, con verificación en cada paso,
   hasta dejar listo el corte entregable y seguir hacia S11.

**Cómo usarla:** avanza en orden y marca `- [ ]`. No saltes a los agentes sin tener el
núcleo determinista en verde: el LLM orquesta, el dominio calcula.

> **Convención de esta guía (siempre, en cada paso):** ningún paso va solo con la
> instrucción. Cada fase trae dos ayudas obligatorias para que ejecutes *y* consolides:
> - **Concepto de clase:** la sesión e idea que estás aplicando (ej. S9: working memory).
>   Léela *antes* de codificar, en 2 minutos.
> - **Por qué así:** la consecuencia práctica de hacerlo de esa forma y qué se rompe
>   si lo haces distinto. Léela *durante* el paso, para decidir bien cuando dudes.
> - **Autoevaluación:** una pregunta al cerrar el paso. Respóndela en voz alta o por
>   escrito antes de marcar el checkbox: si no la sabes responder, el paso no está cerrado.
> Si un paso no trae su “Por qué así”, trátalo como incompleto y vuelve a esta convención.

> **Modo de trabajo vigente (16/12/2026):** Marlon marca la ruta paso a paso; el
> asistente garantiza que cada paso use como referencia la sesión/clase que corresponde
> (carpeta y material de la tabla “Rutas de las clases”), recomienda según lo visto en
> clase y mantiene guía, docs y contrato. No adelanta fases ni escribe `.py`.
>
> **Estado y alcance:** Fase 0 completada (`277ebaa` + `0743f15`). La **v1 se enfoca en
> estabilización / mejoramiento de suelos** (reúso del suelo propio vs. cantera y las
> tres situaciones); los demás pavimentos quedan para una fase posterior. El JSON
> dorado ya incluye `canteras[]` (cantera Sinchao, Tabla 03 de la memoria pág. 8).

### Antes de empezar: cómo se trabaja aquí si nunca lo hiciste con estructura

No necesitas abrir todas las carpetas. Trabaja siempre con este ciclo, paso por paso:

1. **Abre una sola carpeta en VS Code:** `D:\utec_agentes_ia\aadp` (File > Open Folder).
   Todo lo demás queda cerrado. En el explorador, colapsa las carpetas que no uses
   (click en las flechitas) para ver solo en qué estás trabajando.
2. **Usa la terminal integrada de VS Code** (Terminal > New Terminal). Ahí vienen los
   comandos de esta guía. No necesitas abrir PowerShell aparte.
3. **Un paso = escribir un archivo → correr una verificación → recién avanzar.**
   Cada paso trae: *Concepto de clase · Por qué así · Hacer (comando o clic exacto) ·
   Qué debes ver · Si algo sale mal*. Lee el concepto y el porqué antes de escribir;
   no sigas si no puedes explicarlos. Si la verificación no da lo esperado, tampoco sigas:
   anota el error exacto y corrígelo ahí (o tráelo a la sesión para revisarlo).
4. **Pestañas abiertas = 2 o 3 como máximo:** el archivo que escribes, el dato o doc
   que consultas, y opcionalmente el test. Para saltar a un archivo sin navegar
   carpetas, usa `Ctrl+P` y escribe su nombre (`rules`, `proyecto_a`, etc.).
5. **Commit solo en hitos verificados** (no en cada guardado): cuando un paso dice
   “verificación en verde”, ahí recién `git add` + `git commit`. Si algo se rompe
   después, git es tu lugar seguro para volver (ver `CONTEXTO_GENERAL.md` y la
   explicación de git en la sesión).
6. **Tú escribes cada `.py`.** Esta guía solo te dice: qué archivo crear, qué debe
   contener en orden (firmas y lógica en palabras), cómo verificarlo y qué error
   es típico. Si un día quieres que solo revise, me pegas tu archivo o el error.

> **Ruta actual (16/12/2026, marcada por Marlon):** ejecutar primero el **Paso 1.7.A —
> índice de páginas con el modelo barato** (ver Fase 1.7.A) sobre `estudio_suelos` y
> `estudio_trafico` (y `estudio_canteras` si existe): el locator genera
> `data/raw/indice_proyecto_a.json`, `scripts/00b_validar_indice.py` hace el chequeo
> estructural mínimo y Marlon valida en G1; si dice “sí”, se promueve a
> `data/processed/indice_proyecto_a.json` (golden del índice). El siguiente tramo es
> **1.7.B — extracción de los rangos seleccionados**. El núcleo 1.1–1.6 y la Fase 1.0
> (inventario/ADR) se retoman cuando Marlon marque la ruta; no se adelantan fases por
> cuenta propia.

**Contexto previo obligatorio:** `CONTEXTO_GENERAL.md` (reglas D:/G:, datos del Proyecto A,
acuerdo de trabajo, rutas de las clases en §6). Este proyecto vive en `D:\utec_agentes_ia\aadp`;
los documentos fuente y entregables viven en
`G:\Unidades compartidas\data_proyectos\_proyectos_en_desarrollo\_agente_diseño_pavimentos`
(ver `_LEEME_orden.md` allá).

---

## 0. Mapa en una página: clase → proyecto → evidencia

| Sesión (nombre exacto de la carpeta) | Concepto central | Dónde vive en AADP | Evidencia / entregable |
|---|---|---|---|
| S4 · Evaluación de modelos LLM | Golden set, métricas, comparación | `src/aadp/evaluation/`, `data/historical/` (interno) | Métricas por campo y recall de observaciones |
| S5 · Ingeniería de prompts funcionales | Extracción estructurada, contratos | `docs/02_contrato_datos.md`, `domain/models.py` | JSON validado por calicata con procedencia |
| S6 · Razonamiento mediante prompts | ReAct: pensar → actuar → observar | Loop de `create_agent` en cada agente | Traza tool a tool en `docs/runs/` |
| S7 · Modularización de prompts en agentes | Workflow vs. agente, roles, gates | `agents/` (un componente por rol) + G1/G2 | Flujo con gates en el Profile Card |
| S8 · Arquitectura de un agente | Loop, tools, estado, Profile Card, HITL | Todo el repo; `ProfileCard_AADP` en G: | Profile Card (entregable S9) |
| S9 · Agentes con memoria contextual | Working / semántica / episódica / procedimental + dreaming | `agents/state.py`, `memory/` | Estado del proyecto + lecciones al cerrar |
| S10 · Agentes reflexivos | 5 tipos IBM (simple → learning) | `agents/simple_reflex.py` … `learning.py` | Scripts 01–05 (entregable S10) |
| S11 · Agentes que cooperan | Multiagente, archivos, A2A/MCP | Solución mixta: mejoramiento ↔ pavimento | Esquema de colaboración (tarea S11) |

*(S1 · Introducción a agentes inteligentes orquestables, S2 · Bases para agentes LLM y
S3 · Arquitectura funcional para agentes LLM son la base del curso; no tienen fase propia
en esta guía, pero conviene tenerlas a mano para el vocabulario: agente orquestable, tool,
loop, estado.)*

### Rutas de las clases (material local en OneDrive)

El material de las sesiones está en este equipo, fuera del repo y fuera de `G:`:

```powershell
$CLASES = "C:\Users\user\OneDrive - Universidad Peruana de Ciencias\_utec_agentes_ia"
dir $CLASES                                              # lista las 11 carpetas S1..S11
explorer "$CLASES\S10 Agentes reflexivos"                # abrir una sesión (comillas obligatorias por los espacios)
```

| Sesión | Carpeta dentro de `$CLASES` | Material clave |
|---|---|---|
| S1 | `S1 Introducción a agentes inteligentes orquestables` | `S01 - AI Agents - Sábado.pdf`, `transcripcion.txt` |
| S2 | `S2 Bases para agentes LLM` | `_taller_1_LLMs_fundamentals.pdf` |
| S3 | `S3 Arquitectura funcional para agentes LLM` | `Guia_S3_Arquitectura_Agentes_LLM.pdf`, `2_hello_world_agent.ipynb` |
| S4 | `S4 Evaluación de modelos LLM` | `_taller_5_LLMs_evaluation.pdf` |
| S5 | `S5 Ingeniería de prompts funcionales` | `20261117_Exportacion.PDF`, `Ejercicios\e6-integrador-extraccion-legal\` |
| S6 | `S6 Razonamiento mediante prompts` | PDF de la sesión, `ejercicios 2\ejercicios 2\` y `ejercicios 3\ejercicios 3\` |
| S7 | `S7 Modularización de prompts en agentes` | PDF de la sesión, `ejercicios 4\ejercicios 4\` (`e2-contrato-y-gate`, `e5-hitl`, `v3-pipeline-dos-gates`) |
| S8 | `S8 Arquitectura de un agente` | `SES8_M4_AgenticArchitecture.pdf`, `AGENTS.md` |
| S9 | `S9 Agentes con memoria contextual` | `SES9_M4_AgenticMemory.pdf`, `repaso\Guia_S8_S9_Agentes_y_Memoria.pdf`, papers |
| S10 | `S10 Agentes reflexivos` | `SES10_M4_ReflexAgents.pdf`, `tarea09_12.png`, `referencias.txt` (repo `alzamoralabs/agents26_m4s10`) |
| S11 | `S11 Agentes que cooperan` | `SES11_M4_CollaborativeAgents.pdf`, `transcripcion.txt` |

No las copies al repo ni a `G:`: son material de consulta. El detalle por sesión (qué leer
antes de cada fase) está en `CONTEXTO_GENERAL.md` §6. Cada fase de esta guía repite la
carpeta que le corresponde en su línea de `Repaso`.

**Esquema del sistema (flujo v1 — estabilización de suelos):**

```text
Prospector sube pedido + estudio_suelos + estudio_trafico
        (+ estudio_canteras condicional, o segmento de canteras en suelos)
        │
        ▼
Clasificación de documentos (tipo detectado + confianza; escaneado ⇒ OCR/visual; sin confirmar ⇒ G1)
        │
        ▼
Extracción en dos pasadas: locator barato → índice validado → recorte (pypdf)
        → extractor fuerte sobre páginas elegidas → JSON candidato con procedencia
        │
        ▼
Validación de contenido (parte de la extracción: esquema, evidencia, conteos, ΣEE)
        ──► [G1 · Analista]  faltantes / discrepancias se observan, no se asumen
        │
        ▼
¿Algún CBR95 < 6? ──No──► aptas (suelo propio sirve) ──► diseño de estabilización / paso a diseño
        │ Sí
        ▼
¿El suelo cumple reúso? (IP < 20, pasa 200 < 35, AASHTO)
        ├─ sí ──► mejorable con su propio suelo (situación 1)
        └─ no ──► requiere cantera
                    ├─ hay datos de cantera y cumple ──► situación 2 (con aprobación del especialista)
                    └─ no hay datos de cantera ──► situación 3: alerta + solicitar
                                                    estudio_canteras al prospector
        │
        ▼
Diseño de estabilización (WinDepav manual; el dominio valida) ──► [G2 · Jefe] aprueba o corrige
        │
        ▼
Memoria de cálculo + presupuesto → entrega → registro de lecciones (memory / dreaming)
```

*(Los otros tipos de pavimento —rígido AASHTO 93, flexible, adoquinado y la comparativa—
quedan en la fase posterior; ver `docs/03_roadmap_curso.md`.)*

**Capas del repo (recordatorio de `docs/01_arquitectura.md`):**
`domain/` (reglas puras, sin LangChain) · `io/` (carga/persistencia) ·
`agents/` (tools + 5 tipos) · `memory/` (4 capas) · `evaluation/` (métricas) ·
`scripts/` entrypoints finos · `tests/` todo verificable sin API.

**¿Cuál es la parte agéntica? (para la sustentación)**
- **Núcleo agéntico — entregable S10:** los 5 agentes de `src/aadp/agents/`
  (`simple_reflex.py`, `model_based.py`, `goal_based.py`, `utility_based.py`, `learning.py`)
  construidos con `create_agent`: el LLM decide qué tool llamar, observa y responde (ReAct); desde
  02 además hay estado (`AgentState`) y prompt dinámico. Se ejecutan con
  `scripts/01_…` a `05_…` en modo LLM por defecto (`--offline`/`--simular` son solo pruebas).
- **Extracción agéntica (1.7, recomendada si la consigna pide agente en todo el flujo):**
  `agents/extractor.py` con `create_agent` + tools (`indice_documento`, `leer_paginas`,
  `validar_candidato`): el LLM decide qué páginas mirar o re-leer.
- **Colaboración (S11):** módulos mejoramiento ↔ pavimento con handoff explícito (archivos/A2A).
- **Lo que NO es agente, a propósito:** reglas CBR, reúso con suelo propio (IP/pasa 200/AASHTO),
  evaluación de cantera, escenario, loader, detector de discrepancias, sumas de EE, lectura de
  WinDepav y diff contra el dorado → dominio/tools deterministas que **los agentes llaman**.
  Los gates G1/G2 son humanos. (Los otros pavimentos, AASHTO 93 incluido, son fase posterior.)
- **Estado actual:** diseñado y prototipado en el bosquejo de `G:` (`codigo_s10/`, 01–02 con
  `create_agent` + Gemini); en `D:` aún no hay `.py`: la primera pieza agéntica se escribe en la
  Fase 2 (`simple_reflex.py`) y la segunda en la Fase 3 (`model_based.py`).

---

## Hito S9 + S10 (entrega declarada 12/12/2026): ruta mínima defendible

> **Nota de estado (15/12/2026):** en Classroom la fecha declarada era **12/12/2026**
> (la diapositiva de S10 decía 09/12). Antes de seguir, confirma en Classroom si la
> entrega ya quedó registrada o si hay fecha nueva; el orden de trabajo no cambia.

Si el tiempo aprieta, el entregable queda defendido con **Fases 0–3 + cierre**:

- [ ] Profile Card vigente en G: (`ProfileCard_AADP.pdf`) revisado contra `CONTEXTO_GENERAL.md` §3.
- [ ] Scripts **01** (simple reflex) y **02** (model-based) corren en modo offline/simular.
- [ ] Una corrida con Gemini de cada uno, guardada en `docs/runs/`.
- [ ] `pytest` en verde (dominio sin API) y conteos correctos del Proyecto A.
- [ ] Confirmar en Classroom el formato exacto de subida de S10 (Profile Card + código).

Fases 4–9 construyen S11 y la evolución del proyecto; no bloquean el corte S9 + S10.

---

## Fase 0 — Setup en D: (S8 · entorno y estructura) · Paso a paso desde cero

*Repaso S8: un agente vive en un repo reproducible; el entorno no se comparte.*
*Objetivo de la fase: que tu PC pueda correr el proyecto y que git fotografie la estructura inicial.*

**Por qué así (Fase 0 completa — concepto S8: reproducibilidad):** un proyecto que solo
“corre en mi máquina” no es defendible ni sostenible en equipo. Por eso el orden es fijo:
- **0.1 git antes que código:** primero creas el historial vacío; cada paso posterior tendrá
  un lugar seguro al que volver. Si lo hicieras al revés, tendrías que reconstruir qué cambió.
- **0.2 `.venv` separado y `pip install -e .`:** el entorno aísla versiones (otro proyecto puede
  usar otro LangChain sin romper este). El `-e .` instala *tu* paquete `aadp`: sin eso, tus
  futuros `import aadp...` fallan aunque el archivo exista — error típico de principiante, no de lógica.
- **0.3 `.env` local e ignorado:** la clave es un secreto; git guarda historial para siempre,
  así que debe poder comprobarse *antes* del primer commit que quedó fuera (`check-ignore`).
- **0.4 verificar el dato antes de programar:** si el JSON no cargara, cualquier error posterior
  parecería de tu código. Separar “el dato está bien” de “mi lógica está bien” es depurar por capas.
- **0.5 commit revisando la lista:** la foto inicial es tu línea base. Revisar `git status` antes
  de commitear es el hábito que evita meter por accidente un secreto o 93 MB de entorno.

### 0.1 Abrir el proyecto y crear el repo local

- [ ] En VS Code: **File > Open Folder** → elige `D:\utec_agentes_ia\aadp`. Debes ver a la
      izquierda `README.md`, `CONTEXTO_GENERAL.md`, `docs/`, `src/`, etc. (es la carpeta madre, sin `.py`).
- [ ] Terminal integrada (`Ctrl+ñ` o Terminal > New Terminal). El prompt debe decir algo como
      `PS D:\utec_agentes_ia\aadp>`. Si dice otra ruta, escribe: `cd D:\utec_agentes_ia\aadp`
- [ ] Inicializa git y mira qué ve (todavía sin entorno creado):
  ```powershell
  git init
  git status --short
  ```
  **Qué debes ver:** aparece `.git/` (oculta) y `git status` lista archivos con `??`
  (nuevos, sin foto aún): los `.md`, `data/processed/proyecto_a.json`, etc. **No** debe salir
  `.env` ni carpeta `.venv` (todavía no existen; en 0.3–0.4 los crearás y el `.gitignore` debe ocultarlos).

### 0.2 Crear y activar el entorno virtual (`.venv` = tu caja de herramientas Python)

- [ ] Crea el entorno con el Python 3.12 de tu equipo (una sola vez):
  ```powershell
  C:\Users\user\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv
  ```
  **Qué debes ver:** no imprime nada y aparece la carpeta `.venv/` en el explorador. Tarda un poco; es normal.
- [ ] Actívalo (debes hacerlo en cada terminal nueva que abras):
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
  **Qué debes ver:** el prompt cambia a `(.venv) PS D:\utec_agentes_ia\aadp>`. Ese `(.venv)` significa
  “los `python`/`pip` de aquí adentro son los de este proyecto”.
  **Si sale mal:** si PowerShell bloquea el script por política de ejecución, ábrelo con
  `powershell -ExecutionPolicy Bypass` en esa sesión, o avísame con el mensaje exacto y lo resolvemos ahí.
- [ ] Instala lo necesario (dependencias del curso + tu propio paquete en modo editable):
  ```powershell
  python -m pip install -r requirements.txt
  python -m pip install -e .
  ```
  **Qué debes ver:** líneas `Successfully installed ...` al final. La segunda instala tu paquete
  `aadp` (definido en `pyproject.toml`, carpeta `src/`) para poder hacer `import aadp...` después,
  y crea la carpeta `src/aadp.egg-info/` (metadatos de la instalación editable): es normal y ya está
  ignorada por git.

  **¿Para qué sirve `python -m pip install -e .`? (en palabras simples)**
  - `pip install -r requirements.txt` instala **librerías de otros** (LangChain, pytest…).
    `pip install -e .` instala **tu propio proyecto**, el paquete `aadp` definido en `pyproject.toml`.
  - El punto `.` significa “este directorio”: ejecútalo parado en `D:\utec_agentes_ia\aadp`
    (donde está `pyproject.toml`). La `-e` significa *editable*: pip no copia tu código; registra
    en el `.venv` un enlace a `src/aadp/`, así que cada cambio que guardes en tus archivos se usa
    al instante, sin reinstalar.
  - **Sin ese paso:** cuando llegues a la Fase 1.2 y corras
    `python -c "from aadp.io.loader import load_proyecto; ..."` (o los scripts de `scripts/` o
    `pytest`), Python buscará `aadp` dentro de las librerías del `.venv`, no lo encontrará y dirá
    `ModuleNotFoundError: No module named 'aadp'`, porque tu código vive en `src/aadp/` y no en la
    carpeta raíz.
  - **“Pero si mi código está en local, ¿por qué lo llamaría con import?”** Porque `import`
    no es solo para librerías externas: es la forma en que **un archivo tuyo usa otro archivo
    tuyo**. En la Fase 1.2 tu `loader.py` hará `from aadp.domain.models import Proyecto`;
    en 1.5 tus tests harán `from aadp.domain.rules import clasificar_calicata`; y en la Fase 2
    `scripts/01_simple_reflex.py` hará `from aadp.agents.simple_reflex import ...`. Todos son
    imports de tu propio código.
  - **¿Y por qué no lo encuentra Python sin instalar nada?** Porque al ejecutar
    `python scripts/01_simple_reflex.py`, Python busca los módulos en la carpeta del script
    (`scripts/`), no en `src/`. El `pip install -e .` solo le dice al `.venv`: “el paquete
    `aadp` vive en `D:\utec_agentes_ia\aadp\src\aadp`”. Sigue siendo 100 % local y offline:
    no copia tu código a ningún lado ni lo sube a internet; crea un enlace dentro de `.venv`.
  - **Cuándo repetirlo:** una vez por `.venv`. Solo hace falta de nuevo si borras/recreas el
    `.venv` o si añades dependencias nuevas a `pyproject.toml`.
  - **Cómo comprobar que quedó:** `python -m pip show aadp` debe mostrar `Name: aadp` y
    `Editable project location: D:\utec_agentes_ia\aadp`. `src/aadp.egg-info/` es normal.

### 0.3 Crear tu `.env` local (la clave vive SOLO aquí)

- [ ] En el explorador de VS Code, clic derecho en `.env.example` → **Copy** → **Paste** y renombra la copia a `.env`.
      (O en terminal: `Copy-Item .env.example .env`)
- [ ] Abre `.env` y reemplaza el valor de ejemplo por tu `GOOGLE_API_KEY` real. Guarda (`Ctrl+G`).
      Si tu equipo ya tiene la variable `GEMINI_API_KEY`, el código de Fases 2–3 la reutilizará; igual deja el `.env` creado.
- [ ] **Comprobación de seguridad (obligatoria antes del primer commit):**
  ```powershell
  git status --short
  git check-ignore -v .env
  ```
  **Qué debes ver:** `.env` **no** aparece en `git status`, y `check-ignore` responde algo como
  `.gitignore:2:.env`. Si `.env` apareciera en el status, **detente**: no hagas commit y avísame.

### 0.4 Verificar que los datos base cargan (todavía sin escribir código tuyo)

- [ ] En la terminal (con `(.venv)` activo) comprueba el JSON con una sola línea — no es un archivo tuyo, es solo chequeo:
  ```powershell
  python -c "import json; d=json.load(open('data/processed/proyecto_a.json', encoding='utf-8')); print(len(d['calicatas']), d['calicatas'][0]['calicata'], d['calicatas'][0]['cbr_95'])"
  ```
  **Qué debes ver:** `17 C-03 5.73`. Si dice otro número o error de ruta, revisa que estés en la carpeta del repo.

### 0.5 Primer commit: la foto inicial

- [ ] Marca todo lo versionable y **revisa la lista antes de fotografiar**:
  ```powershell
  git add .
  git status --short
  ```
  **Qué debes ver:** letras `A` (added) en archivos como `README.md`, `docs/...`, `src/aadp/.../.gitkeep`,
  `data/processed/proyecto_a.json`. **No** deben aparecer `.venv/` ni `.env`. Si aparece algo raro, no commitees.
- [ ] Crea la foto inicial:
  ```powershell
  git commit -m "F0: estructura inicial AADP en D"
  git log --oneline
  ```
  **Qué debes ver:** `git log` muestra 1 commit con ese mensaje. Desde aquí, cada hito verificado = un commit.
  **Si sale mal (`Author identity unknown` / “Please tell me who you are”):** git solo pide tu
  identidad para firmar los commits (se configura una vez por equipo, es local, no envía nada):
  ```powershell
  git config --global user.name "Marlon Chocce"
  git config --global user.email "tu_correo@ejemplo.com"
  git commit -m "F0: estructura inicial AADP en D"
  ```
  Usa tu correo real (si luego subes a GitHub, conviene el mismo de tu cuenta). Los archivos
  siguen en `A`; solo hay que repetir el `git commit`.

**Verificación de la fase:** `git status` limpio tras el commit; `.venv/` y `.env` existen en disco
pero `git check-ignore` confirma que están ignorados. Recién aquí sigues a la Fase 1.

**Autoevaluación S8:** ¿por qué `.venv` y `.env` no se versionan, y cómo compruebas que git los está ignorando antes de tu primer commit?

## Fase 1.0 — Extracción: de los PDFs al JSON de salida (diseño, antes de codificar)

*Repaso (carpetas `S4 Evaluación de modelos LLM` → `S5 Ingeniería de prompts funcionales` → `S6 Razonamiento mediante prompts` → `S7 Modularización de prompts en agentes` → `S8 Arquitectura de un agente` → `S9 Agentes con memoria contextual`): hilo S4 → S5 → S6 → S7 → S8 → S9, preparando S10/S11 (detalle en la tabla puente, más abajo).*

> **Alcance v1 (decidido el 16/12/2026): foco estabilización de suelos.** Primero se
> resuelven todas las casuísticas de mejoramiento/estabilización de suelos; los otros
> tipos de pavimento se agregan después. Entradas: `estudio_suelos` y `estudio_trafico`
> (base) + `estudio_canteras` (3er documento condicional; también puede venir como
> segmento del estudio de suelos o como resumen en la memoria, con procedencia).
> `memoria_calculo` y `presupuesto` siguen siendo **contraste/legado** (en producción
> son salidas del sistema). La extracción se hace en **dos pasadas** (locator barato →
> índice validado → recorte → extractor fuerte) y la **validación de contenido es parte
> de su cierre**.

**Por qué así:** todo lo demás (reglas, agentes, memoria) se alimenta de esta salida. Si el
JSON nace sin esquema, cada fase posterior inventa su propio formato y hay que rehacer todo.
Por eso el orden correcto es: **primero diseñas el contrato y tu salida dorada, después
codificas modelos/loader (Fases 1.1–1.2), y recién entonces el extractor que produce ese JSON.**
Tu idea “primero extracción” es correcta como *diseño*; como *orden de código*, el loader va
antes que el extractor, porque el extractor se prueba contra el loader.

**Hilo conductor con las clases (no pierdas este horizonte):** la extracción es el primer
workflow del sistema y conecta las sesiones en orden — **S4** te enseña a declarar la salida
dorada y las métricas *antes* de construir; **S5** te da la salida estructurada con esquema;
**S6** te hace elegir la estrategia según lo que observas en cada página (texto, OCR o visual);
**S7** lo parte en módulos con contratos y gates (quién produce, quién valida, quién aprueba);
**S8** lo integra como tools dentro del loop del agente con supervisión HITL; **S9** convierte
el resultado en memoria de trabajo con procedencia, seleccionando contexto en vez de meter el
PDF entero. Recién sobre ese JSON validado entran **S10** (los agentes reflexivos lo consumen
como estado) y **S11** (el mismo contrato sirve como payload de colaboración). Si en algún
subpaso dudas de para qué sirve, vuelve a esta cadena: cada paso de 1.0 existe por una de esas sesiones.

**Concepto S5:** extraer no es “leer un PDF y ver qué sale”. Es producir salida estructurada
conforme a un esquema fijo (campos, tipos, nulos permitidos) validable por máquina. El prompt
o la tool de extracción pide; **el contrato valida**.

**Puente con las clases — dónde se vio cada cosa de esta fase:**

| Subpaso | Clase / concepto | Qué consolidas al hacerlo |
|---|---|---|
| 1.0.1 Inventariar y acotar fuentes | **S9 contexto + context window** (contexto real/documentado/del usuario) | El PDF completo nunca entra a la ventana: se seleccionan páginas por calicata/tema. Acotar el corte es definir el contexto útil, no leer “todo”. |
| 1.0.2 Esquema JSON de salida | **S5 prompts funcionales** (salida estructurada) + **S7 modularización** (contratos) | El JSON es el contrato entre módulos: el extractor lo produce, el loader lo valida, los agentes lo consumen — sin que ninguno dependa del formato interno del otro. |
| 1.0.3 Salida dorada declarada antes | **S4 evaluación** (golden set y métricas) | Defines “correcto” *antes* de construir: exactitud por campo y recall de faltantes se miden contra el dorado, no contra tu impresión. |
| 1.0.4 Método por documento | **S6 razonamiento con prompts** (observar y elegir estrategia) + **S9 provenance en working memory** | Texto seleccionable, OCR o multimodal se elige según el percepto (tipo de página); cada dato guarda documento/página/método/confianza: eso es memoria de trabajo con fuente, no texto suelto en el chat. |
| 1.0.5 / 1.7 Candidato → loader → diff → G1 | **S7 workflow vs. agente + gates** · **S8 loop/tool/HITL** | Lo fijo (validar esquema, contar, comparar) es workflow determinista; el juicio (extraer una tabla dudosa) pasa por el gate humano G1. El estado que queda es el `working memory` que consumirán los agentes reflexivos de S10. |
| (hereda a S11) El mismo JSON como payload | **S11 colaboración por archivos / A2A** | Un contrato JSON versionado entre el módulo de mejoramiento y el de pavimento es, en chico, el mismo patrón que luego se anuncia con Agent Card: quién pide, qué entrega, con qué esquema. |

### 1.0.1 Inventariar las fuentes y acotar el primer corte (sin leer todo)

*Concepto S9: inventariar es construir el índice —las fichas— antes de leer los libros.*
*No abras los PDFs de 47–650 páginas a leer en secuencia. Trabaja con metadatos, documentos ya
destilados y búsquedas dirigidas, en este orden:*

- [ ] **Paso A — Parte de lo ya destilado (no de los PDFs crudos).** Abre en este orden, y solo
      para copiar nombres/objeto/páginas conocidas, no para leer el caso entero:
  1) `Contexto_caso_AADP.pdf` en G: (§8 “el caso piloto” y anexos A–D: ya dice qué documento
  aporta qué bloque del JSON y cuántas páginas tiene),
  2) el bloque «ESTADO VIGENTE» de `CONTEXTO_PROPUESTA_AGENTE_ESTABILIZACION.md` en G:,
  3) las claves de `data/processed/proyecto_a.json` (qué bloques existen: `documentos`, `calicatas`, `trafico`, `windepav`).
  **Por qué así:** ese material ya leyó y resumió las fuentes una vez (reunión + anexos).
  Releer los PDFs para inventariarlos sería pagar dos veces el mismo costo.
- [ ] **Paso B — Ficha mínima por archivo (solo metadatos, 30 segundos por archivo).**
      En el Explorador de Windows, sobre cada archivo de `G:\...\caso_01` (solo lectura):
      nombre exacto, tipo (PDF/Excel), tamaño y página(s) si el panel de detalles las muestra.
      No abras el contenido en este paso.
      **Advertencia:** el nombre del archivo es solo una *pista débil* (alguien pudo nombrarlo mal,
      y un escaneado no trae metadatos útiles). Jamás lo uses como clasificación: el tipo se
      detecta en el Paso C a partir del contenido, con evidencia y confianza.
- [ ] **Paso C — Clasificar el documento *antes* de extraer (funciona escaneado o con texto).**
      Nadie le “dice” al agente qué es el archivo de antemano: el tipo se **detecta del contenido**,
      con evidencia y confianza, y lo confirma una persona. En este primer corte tú eres el clasificador
      humano (el extractor automático de 1.7 hará lo mismo con tools); el procedimiento es idéntico:
  1) **Sonda de capa de texto (por página muestreada):** intenta seleccionar/copiar texto o usa la búsqueda
     del visor (`Ctrl+F`) en portada, índice y una página de tabla. Si no hay texto, eso prueba solo
     *“página-imagen”*, no el tipo de estudio: márcala `sin_capa_texto` y clasifica por la vía visual del punto 2.
  2) **Evidencia visual/OCR de muestra:** mira miniaturas y abre solo portada, índice y 1–2 páginas de tabla.
     Clasifica por señales de contenido, no por el nombre del archivo. **Ojo con qué es entrada y
     qué no:** el prospector sube **dos tipos base** —`estudio_suelos` (títulos/tablas con
     `calicata`, `CBR`, ensayos, `Proctor`, `SUCS/AASHTO`, perfiles) y `estudio_trafico` (`IMD`,
     `estación de conteo`, `ejes equivalentes/ESAL`, vehículos)— más proyecto y solución pedida.
     Existe un **tercer tipo condicional: `estudio_canteras`** (tabla de calicatas de cantera:
     `cantera`, `muestra`, `LL/IP`, `pasa 200`, `AASHTO`, `Proctor`, `CBR`), que entra cuando hay
     que reemplazar suelo que no cumple reúso o cuando el estudio de suelos trae un anexo/segmento
     de canteras; puede venir como documento aparte o como sección dentro del estudio de suelos.
     `memoria_calculo` (diseño, espesores, cemento, `WinDepav`) y `presupuesto` (`partida`, `APU`,
     precios) **no los sube el prospector: son salidas que produce el sistema** con sus tools
     (Fases 5–6) y que se revisan en G2. Si aparecen en el expediente del caso (como en el Proyecto
     A) son **documentos de contraste/legado** para auditar o comparar, no insumos de entrada; en
     el Proyecto A la memoria (pág. 8, Tabla 03) trae además el **resumen de la cantera Sinchao**,
     que se usa como dato de cantera con procedencia `memoria_calculo` y la salvedad de que el
     informe formal de cantera no está en `caso_01` (el prospector lo pasó por otro medio).
     En un escaneado, esta lectura visual (o el OCR de esas 2–3 páginas en 1.7) reemplaza al `Ctrl+F`.
  3) **Registra la detección, no una certeza:** `tipo_detectado` (suelos/trafico/canteras/memoria/presupuesto/desconocido),
     `confianza` (alta/media/baja), `evidencia` (páginas y señal concreta: título, encabezado de tabla, keywords),
     y si el archivo parece un **compuesto** (varias cosas cosidas), anota los rangos de páginas por segmento
     en vez de forzarlo a un solo tipo.
  4) **Quién manda cuando hay conflicto:** si el nombre/casilla de subida dice una cosa y el contenido
     otra, o la confianza es baja, el documento queda `por_clasificar` y **no se enruta a ningún extractor**:
     lo resuelve G1 (tú/analista) mirando la evidencia. Recién con tipo confirmado se aplica el Paso E.
  **Criterio de parada (timebox ~25 min):** paras cuando cada archivo tiene tipo detectado + evidencia
  (o quedó `por_clasificar` a propósito) y cada campo del esquema (1.0.2) tiene página candidata
  *o* está marcado “no localizado en muestreo”. La lectura detallada recién ocurre en 1.7, y solo
  sobre las páginas/segmentos que este inventario ya eligió y tipificó.
- [ ] **Paso D — El inventario queda escrito (no en tu cabeza).** Crea `docs/inventario_fuentes.md`
      con una fila por documento y estas columnas: `Archivo | Páginas | Tipo declarado (casilla de subida/nombre)
      | Tipo detectado + confianza + evidencia | Bloque JSON que alimenta | Páginas/segmentos candidatos
      | Rol en el corte | Método probable (texto/OCR/visual) | Confirmado por G1 (sí/no)`.
      Ejemplo de cómo se llena (tú verificas páginas con tu búsqueda, no copies estas de memoria):
  `INFORME DE SUELOS…pdf | 47 | calicatas[] + documents.estudio_suelos | las que devuelva "CBR/calicata" | ENTRA (fuente) | mixto: texto + tabla-imagen`
  `2. ESTUDIO DE TRAFICO.pdf | 83 | trafico[] + documents.estudio_trafico | las que devuelva "ejes equivalentes" | ENTRA (fuente) | texto/tabla`
  `(si existe) ESTUDIO DE CANTERAS…pdf | N | canteras[] + documents.estudio_canteras | tabla de calicatas de cantera | ENTRA condicional (3er documento) | texto/OCR/visual según página`
  `MC Estabilización…pdf | 10 | windepav + contraste de calicatas; pág. 8 Tabla 03 = resumen de cantera Sinchao | tabla de calicatas / EE / canteras | CONTRASTE (y resumen de canteras del Proyecto A) | imagen (tabla)`
  `Presupuesto…xlsx | hojas | documentos (solo inconsistencias) | hoja resumen | CONTRASTE mínimo | no aplica`
- [ ] **Paso E — Acota con una regla, no con criterio suelto.**
      `ENTRA` si su tipo fue **detectado y confirmado** (Paso C), alimenta un campo del esquema 1.0.2
      **y** es del Proyecto A — el nombre del archivo solo nunca habilita entrada; `POR_CLASIFICAR`
      (cuarentena, sin extractor) si hay conflicto o confianza baja; `CONTRASTE` si solo
      valida otro documento; `FUERA` si es de otro proyecto, histórico o detalle de presupuesto que
      el esquema no pide. `estudio_canteras` es **ENTRA condicional**: entra cuando se requiere
      cantera o cuando el estudio de suelos trae un anexo/segmento de canteras (mismo criterio de
      confirmación). Corte v1 resultante: **suelos y tráfico son las entradas base**;
      **`estudio_canteras` es el 3er documento condicional** (también puede ser segmento del estudio
      de suelos); la memoria de cálculo y el presupuesto del caso son documentos de
      contraste/legado (en producción, memoria y presupuesto los genera el sistema con las tools de
      las Fases 5–6 y se aprueban en G2). En el Proyecto A la cantera **Sinchao** solo existe como
      resumen en la **Tabla 03 de la memoria (pág. 8, imagen)**: se usa como dato de cantera con
      procedencia `memoria_calculo` pág. 8 y queda la observación de solicitar el informe formal al
      prospector (no está en `caso_01`). Del presupuesto del caso solo se usan metadatos para las
      inconsistencias.
  *(Por qué: un extractor que abarca todo a la vez no se puede verificar; uno acotado sí —
  y coincide con los anexos A–C ya transcritos. Acotar es la primera decisión de contexto de S9:
  eliges qué entra a tu ventana de trabajo y qué queda fuera a propósito.)*

#### Modo de ingreso recomendado: carga guiada + verificación (así trabajan los agentes reales)

La forma normal **no** es soltar PDFs sueltos y esperar que el agente adivine. Es un ingreso
guiado con una intervención humana puntual al subir, más verificación automática del contenido:

1. **Al subir, el humano clasifica en 20 segundos:** el prospector elige la casilla del documento
   que envía —**dos tipos base: `estudio_suelos` o `estudio_trafico`**, y **`estudio_canteras`
   como tercer tipo condicional** cuando se requiere reemplazar suelo o cuando el estudio de suelos
   trae un anexo/segmento de canteras—, más proyecto y solución pedida. Eso queda registrado como
   **tipo declarado** en un manifiesto (quién, cuándo, hash del archivo, nº de páginas).
   (`memoria_calculo` y `presupuesto` **no** pasan por esa casilla: son salidas del sistema
   —Fases 5–6—, no insumos de subida; si existe una memoria o un presupuesto previo del caso, entra
   como documento de contraste/legado y se le aplica la misma verificación.) En el sistema interno
   real, esa casilla debería ser un campo obligatorio del formulario de subida (requisito de diseño
   a confirmar contra Kukla, no un hecho asumido); en el demo del curso, ese manifiesto es un
   registro simple que tú llenas al inventariar (Paso D). El correo-aviso solo dispara el flujo.
2. **El sistema verifica, no cree ciegamente:** la detección del Paso C contrasta lo declarado
   contra el contenido (títulos, encabezados de tabla, keywords tras OCR/visual si es escaneado).
   Coincidencia → se enruta solo. Conflicto o confianza baja → cuarentena `por_clasificar` para G1.
   *(El caso real lo prueba: en el expediente aparecieron hojas de presupuesto de otros proyectos
   mezcladas con las de este — un humano también se equivoca, por eso se verifica.)*
3. **La intervención humana es puntual, en 3 momentos y ninguno es “leer todo”:**
   clasificar al subir (segundos), resolver la cuarentena/confianza baja (excepciones),
   y aprobar en los gates G1 (datos) y G2 (diseño). Todo lo demás lo hacen las capas de abajo.

**Quién hace qué en el resto del pipeline (mezcla local + IA, el patrón habitual):**

| Capa | Hace | Ejemplos en AADP |
|---|---|---|
| **Código local determinista** | Lo mecánico, repetible y medible | Contar páginas, hash, sonda de capa de texto, renderizar páginas, validar el esquema JSON, sumar EE, reglas CBR, conteos |
| **OCR / visión local o en nube** | Convertir imagen a texto cuando no hay capa de texto | OCR de páginas escaneadas; lectura de tablas-imagen con confianza |
| **IA (LLM/multimodal) como tool** | Lo ambiguo: clasificar cuando las reglas no alcanzan, extraer tablas con layout raro a JSON con esquema, explicar discrepancias | Clasificador de respaldo con evidencia; extractor de tabla-imagen con `provenance` |
| **Humano (HITL)** | Solo los 3 momentos puntuales de arriba | Declarar al subir, resolver cuarentena, aprobar G1/G2 |

El agente (orquestador, S8) no “lee el PDF entero”: **llama a estas tools en orden** —
sonda → (OCR si imagen) → clasificar/verificar → enrutar por tipo confirmado → extraer al JSON
del contrato → validar. Si un paso falla o la confianza es baja, se detiene y deriva al humano,
que es exactamente el comportamiento de revisión-por-excepción del Profile Card.

*Alternativa descartada como modo principal:* carpeta libre sin clasificar (todo entra como
anónimo y el sistema adivina). Solo se justifica si el volumen de ingreso hiciera imposible la
casilla; en AADP el prospector ya sabe qué envía, así que exigirle 20 segundos de clasificación
al subir elimina la mayor fuente de error aguas abajo a costo casi cero.

### 1.0.2 Congelar el esquema del JSON de salida (tu contrato)

- [ ] Lee `docs/02_contrato_datos.md` y escribe en `docs/02_contrato_datos.md` (o su ADR si prefieres)
      la forma exacta de salida, bloque por bloque:
      - cabecera: proyecto, solución pedida, documentos fuente (nombre + páginas), fecha/método de extracción, versión del esquema;
      - `calicatas[]`: identificación, clasificación (SUCS/AASHTO), LL/IP/pasa #200, MDS/OCH, CBR95 — y `null`
        explícito en progresiva/coordenadas/profundidad/estrato mientras la fuente no los traiga (**nunca inventar**);
        debe permitir armar la **Tabla 01** de la imagen (Muestra, LL, IP, Malla 200, SUCS, AASHTO, MDS, OCH, CBR 95);
      - `canteras[]` (3er documento condicional): `cantera`, `muestra`, LL, IP, pasa 200, SUCS (puede ser `null`),
        AASHTO, MDS, OCH, CBR95 + `provenance`; en el Proyecto A son 3 muestras de Sinchao desde la Tabla 03
        de la memoria (pág. 8, imagen) con `provenance.documento = "memoria_calculo"`;
        `documentos.estudio_canteras` registra si el informe formal está adjunto o solo hay resumen;
      - `provenance` por registro (y por campo si la fuente lo permite): documento, página, método (`texto`/`ocr`/`manual`),
        confianza 0–1, `coincide_certificado` (true/false/null);
      - `trafico`: detalle por vehículo (factor, FC/FD/FP, EE) + total; `documentos`: metadatos y las inconsistencias
        conocidas tal cual vienen (ej. “treinta y dos (51)” se registra, no se corrige en silencio);
      - `windepav`: entrada y resultados de la corrida de referencia (contraste/legado en v1);
      - la **validación de contenido** es parte del contrato de extracción: esquema, procedencia/evidencia,
        conteos (17/17 calicatas, 3/3 canteras cuando aplica), rangos y ΣEE = `trafico.esal`.
- [ ] Toma **un registro de ejemplo** del anexo D (C-03) y verifica a mano que tu esquema lo puede representar
      sin agregar campos raros ni perder la procedencia. Repite con una muestra de cantera (`C-01` Sinchao).
  **Por qué así (S7 contratos):** este JSON es el contrato entre la extracción y todo lo demás.
  Si mañana cambias el extractor (de texto a OCR o a un modelo multimodal), el resto del sistema
  no se entera, porque el contrato no cambió.

### 1.0.3 Declarar tu salida dorada (golden) antes de extraer nada

- [ ] Declara que `data/processed/proyecto_a.json` (**17 calicatas**, ESAL **373823**, **3 muestras de cantera Sinchao**, corrida 20 cm) es tu
      **salida dorada esperada** para el Proyecto A: el extractor estará bien si produce *eso* (salvo
      diferencias justificadas y registradas), no si “produce algo parecido”.
- [ ] Define la comparación: igualdad campo a campo en numéricos (con tolerancia solo si el OCR lo exige,
      y anótala), mismos conteos (17/17 calicatas, ΣEE = total, 3/3 canteras cuando se pide), campos
      ausentes = `null` + observación, nunca relleno. En el Proyecto A la cantera tiene **salvedad
      documental**: los datos vienen del resumen OCR de la memoria pág. 8 (`confianza` 0.85, `sucs: null`),
      no de un informe formal adjunto; se compara como dato de cantera y se registra que el informe
      formal debe solicitarse al prospector.
  **Por qué así (S4 en miniatura):** sin una salida dorada declarada antes, cualquier salida del
  extractor “parecerá correcta”. Con dorado, extraer se vuelve medible: exactitud por campo y recall de faltantes.

### 1.0.4 Decidir el método de extracción por tipo de documento (y registrarlo)

- [ ] Con el tipo ya **detectado y confirmado** en 1.0.1 (nunca por el nombre), elige método por
      tipo detectado *y* por capa de texto real de sus páginas (un mismo PDF puede mezclar ambas):
  - texto seleccionable → extracción de texto por página (intermedio local en `data/raw/`, ignorado por git);
  - página-imagen sin capa de texto → OCR o lectura visual/multimodal de esa página (con confianza);
    un documento `por_clasificar` no recibe extractor: primero se resuelve su tipo (muestra OCR/visual + G1).
  - tabla como imagen / escaneada (caso real de las tablas del Proyecto A) → OCR o modelo multimodal
    con nivel de confianza por registro; transcripción manual solo como *baseline* de comparación;
  - `estudio_canteras` (3er documento condicional) → mismo método por página: locator sobre el PDF de
    canteras, recorte y extractor fuerte → `canteras[]`; si la tabla de canteras está dentro del
    estudio de suelos, se trata como segmento `canteras` de ese PDF;
  - memoria de cálculo → úsala como fuente de contraste (resumen), nunca como verdad sobre los certificados;
    en el Proyecto A su **pág. 8, Tabla 03** es una imagen con el resumen de la cantera Sinchao
    (`canteras[]`, 3 muestras) → se lee con OCR/visual y se registra procedencia `memoria_calculo` pág. 8,
    con la observación de que el informe formal de cantera no está en `caso_01`.
- [ ] Registra la decisión en `docs/adr/` (método por documento, qué se descarta y por qué; extracción en dos pasadas locator barato → extractor fuerte, y rol del extractor).
  **Por qué así:** el método cambia por tipo detectado y por página, no por proyecto ni por nombre
  de archivo. Decidirlo antes evita el error típico de aplicar OCR a todo (lento y ruidoso), de
  asumir que todo el PDF es texto copiable, y el peor: enrutar un estudio de suelos al extractor
  de tráfico porque el archivo se llamaba parecido.

#### OCR en este proyecto: alcance, velocidad y qué pasa si detecta mal

**El código local determinista es rápido; el OCR es el cuello de botella.** Contar páginas,
hallar la capa de texto, validar un JSON o sumar EE toma segundos aun en 600 páginas. Lo caro
es renderizar + OCRear páginas-imagen. Con un motor tipo Tesseract en una CPU de 8 núcleos,
el orden de magnitud típico es ~1–5 s por página compleja en un hilo (tablas, inclinación y
preprocesado lo suben; texto simple lo baja): 600 páginas en secuencia serían **decenas de
minutos a más de una hora**, y paralelizado por páginas baja a minutos, a costa de CPU/memoria.
No tomes un número exacto como promesa: depende del motor, la resolución, el idioma y la página.
Por eso **nunca se OCRea el documento entero por defecto**:

1. Primero sonda/locator barato: metadatos, marcadores, miniaturas, headers/footers y muestra
   OCR/visual de portada-índice para **localizar** las páginas que alimentan cada campo del contrato.
2. OCR/render solo de esas páginas candidatas (en un estudio de suelos: cuadro de calicatas y
   certificados CBR, no las 650 páginas con fotos y anexos irrelevantes). Cada página OCR-eada se
   cachea por hash: re-correr el extractor no la repite.
3. Si hiciera falta throughput o mejor lectura de tablas, la alternativa es OCR/visión en nube
   (paralela, de pago por página, con datos saliendo de tu disco): decisión de costo/privacidad a
   registrar en ADR en 1.7, no un supuesto. En el primer corte basta selección + muestra; el motor
   concreto se elige midiendo contra la salida dorada (1.0.3).

**¿Vale la pena complicarse con la eficiencia? No a este volumen (~50 diseños/mes).**
La eficiencia que importa no es exprimir el OCR, es **no enviar páginas que no alimentan el
contrato**. Con selección de páginas relevantes y rutas por modelo, el orden de magnitud es:

| Escenario por diseño | Tokens/proyecto (supuesto explícito) | Gemini 3.8 Flash intro 2026* | Hydrogen o 3.8 desde 2027* |
|---|---|---|---|
| PDFs con texto: extracción local + LLM solo para validar/clasificar | ~5k in / 2k out | ≈ $0.56/mes (50 proy.) | ≈ $1.12/mes |
| Escaneado selectivo: ~20 págs. imagen a multimodal | ~60k in / 16k out | ≈ $5.25/mes | ≈ $10.50/mes |
| Escaneado pesado: ~60 págs. a multimodal | ~210k in / 72k out | ≈ $21.38/mes | ≈ $42.75/mes |

\* Tarifas oficiales Standard de la API: 3.8 Flash $0.75/$3.75 por 1M tokens hasta 31-12-2026 y
$1.50/$7.50 desde el 01-01-2027 (igual que Hydrogen); la salida incluye tokens de pensamiento.
Batch ≈ 50% menos. Incluso el escenario pesado son céntimos por proyecto frente a 1–1.5 días
de trabajo humano: **no construyas una granja OCR ni optimices paralelismo antes de medir**;
primero texto local donde haya, imagen solo donde haga falta, y modelo barato (Flash/Lite)
para el grueso, reservando un modelo mayor para páginas dudosas. Lo que sí debes cuidar no es
el precio del token sino la confidencialidad del tier gratuito y el retrabajo por mala extracción.

**Lectura inicial en dos pasadas (así se acota el gasto grande):**
1. **Locator barato primero — y gratis donde se pueda:** metadatos, marcadores, capa de texto
   y búsqueda local cuestan 0 tokens. Solo las páginas ambiguas o sin texto (miniatura/OCR de
   encabezado) van a un modelo liviano para decidir *tipo + relevancia + confianza*. El actual
   recomendado para esto es **Gemini 3.5 Flash-Lite** ($0.30/$2.50 por 1M, thinking `minimal` por
   defecto, pensado para clasificación/enrutamiento/extracción JSON simple de alto volumen).
   3.1 Flash-Lite es previo y más barato ($0.25/$1.50); 2.5 Flash-Lite ($0.10/$0.40) no se recomienda
   para proyectos nuevos (Google limita su acceso y deriva a 3.5 Flash-Lite o 3.8 Flash).
   Aun mandándole 600 págs. de muestra a 3.5 Flash-Lite serían ~$16.50/mes en 50 proyectos;
   muestreando 100 págs. relevantes, ~$2.75/mes: el ahorro real viene de **no enviar irrelevantes
   al extractor fuerte**, no de exprimir el locator.
2. **Extractor fuerte solo sobre las páginas válidas ya tipificadas:** en 2026 conviene 3.8 Flash
   (introductorio $0.75/$3.75); desde 2027 cuesta igual que Hydrogen ($1.50/$7.50), así que ahí la
   elección ya no es por precio sino por calidad medida en tu salida dorada (precisión de campo,
   JSON válido, omisiones) con thinking bajo. Hydrogen trae `high` por defecto (y `xhigh`): para
   extracción JSON simple eso puede quemar tokens de pensamiento sin mejorar nada; evalúa ambos
   en una muestra y deja fijo el que pase el golden set más barato en total, no el de mejor marketing.
3. **Qué se borra tras el JSON base:** del *contexto de trabajo* de los agentes siguientes, todo
   (texto crudo, OCR intermedio, imágenes) — aguas abajo solo viajan el JSON + procedencia.
   **No** se borra la evidencia: el PDF fuente (en G:/`data/raw/` según gobierno de datos), su hash,
   el manifiesto de clasificación y el JSON candidato se conservan para auditar, re-extraer o
   resolver una observación G1. Borrar el rastro destruiría la trazabilidad que pide el Profile Card.

**Decisión de partida (a confirmar en tu ADR tras medir una muestra):** no construir un esquema
OCR masivo a ciegas. La base es el JSON dorado + extracción local donde haya texto y un extractor
híbrido: tools deterministas para localizar/leer la capa de texto y una tool LLM/multimodal con
esquema para interpretar las páginas candidatas (ver 1.7). El OCR (local o visual del modelo) entra
solo sobre páginas candidatas que el locator ya eligió, y se acepta solo si pasa loader + diff
contra el dorado o va a G1 con confianza baja. Si una muestra real demuestra que las tablas-imagen
no se dejan leer así, recién ahí se complica el esquema — con evidencia medida, no por anticipado.

**Qué hace el OCR — y qué no hace:** el OCR **no estructura el PDF**. Solo produce texto con
cajas de palabras y confianza por palabra. Estructurar es la etapa siguiente: orden de lectura,
segmentación de tabla (filas/columnas), mapeo semántico a los campos del contrato (hecho por
parser determinista o por tool multimodal con esquema JSON) y validación. Quien salta directo
de “imagen” a “JSON” con un solo modelo está fusionando 3 etapas sin poder auditar cuál falló.

**Si detecta mal, sí: hay riesgo real de error — y se diseña asumiéndolo, no negándolo.**
Fallos típicos: no encontrar una página relevante (pérdida/recall), confundir un dígito
(5.73 → 5.13), cruzar columnas, partir una tabla entre páginas, leer una página rotada o con
sello, duplicar un encabezado. Ningún OCR garantiza cero error. La defensa es en capas:
confianza por página/campo → validadores (rangos plausibles, ΣEE, conteos contra lo declarado
—ej. 51 calicatas—, IDs duplicados) → contraste resumen vs. certificado → diff contra la salida
dorada → todo lo dudoso a la cola G1 con la imagen de la página para corregir en segundos.
La regla de oro: **una extracción con baja confianza se observa, no se promedia ni se “redondea”
a un valor creíble.** El error no se elimina del sistema; se vuelve visible, acotado y subsanable.

### 1.0.5 Recién ahora sí: codifica en orden (esto conecta con 1.1–1.7)

- [ ] **Primero** modelos + loader (Fases 1.1–1.2): son el validador de tu contrato.
- [ ] **Después** el extractor (cuando llegues, como paso 1.7 tras los tests de reglas):
      lee las fuentes de 1.0.4, escribe primero a un archivo *candidato* en `data/raw/` (ignorado),
      nunca directo sobre el dorado; tu verificación es “el loader lo acepta” + “el diff contra el
      dorado solo muestra diferencias justificadas y registradas”.
- [ ] Solo tras revisión humana (gate G1) un candidato se promueve a `data/processed/`.
      Las discrepancias detectadas se **conservan** como observaciones con procedencia; no se “arreglan”
      editando el JSON a mano sin dejar rastro.
- [ ] Cierre de esta subfase de diseño: esquema + dorado + ADR de método commiteados
      (`git commit -m "F1.0: contrato JSON de extraccion y salida dorada"`).

**Autoevaluación S4/S5/S9:** ¿cuál es tu salida dorada y por qué se declara *antes* de construir el extractor? ¿Qué parte del PDF se descarta tras el JSON base y cuál se conserva como evidencia?

---

## Fase 1 — Núcleo determinista, sin LLM (S5 contratos + S7/S8 tools) · Paso a paso

*Repaso S5 (carpeta `S5 Ingeniería de prompts funcionales`): contrato de datos (anexo D).
Repaso S7 (carpeta `S7 Modularización de prompts en agentes`): lo que es regla va en código determinista.*
*Objetivo: que las reglas del Proyecto A funcionen y se prueben sin gastar ni un token.*
*Orden de trabajo: diseño de extracción 1.0 (contrato + dorado) → 1.1 modelos → 1.2 loader → 1.3 reglas → 1.4 discrepancias → 1.5 tests → 1.7 extractor contra el loader. No reordenes el núcleo 1.1–1.5.*

**Por qué así (Fase 1 completa — conceptos S5 contrato + S7 modularización):**
- **1.1 modelos antes que lógica (S5: contrato de datos):** defines *qué forma tiene un dato*
  antes de decidir qué hacer con él. Si inviertes el orden, las reglas terminan asumiendo
  campos que el estudio no trae (ej. progresivas inventadas).
- **1.2 loader que valida y falla claro:** es la frontera entre “el dato crudo” y “tu código”.
  Validar en la entrada (campos críticos de calicatas y canteras, suma de EE) significa que un
  error del estudio se detecta aquí con nombre y calicata/muestra, no diez funciones después
  como un resultado raro.
- **1.3 reglas puras y constantes con nombre (S7: lo determinista va en código):** CBR < 6 →
  requiere mejoramiento; reúso con suelo propio (IP < 20, pasa 200 < 35, AASHTO) → suelo propio
  o cantera; escenario del proyecto → es una norma, no una opinión del LLM. Como funciones puras
  se prueban con C-03, C-07 y las muestras Sinchao en milisegundos, sin API. Las constantes
  (`UMBRAL_CBR`, `UMBRAL_IP`, `UMBRAL_PASA_200`, grupos AASHTO) hacen visible la norma.
- **1.4 discrepancias comparando documentos entre sí:** ninguna discrepancia vive dentro de
  un solo archivo (“32 vs 51”, APU 15 cm vs resumen 20 cm, E 633 vs 857.6). Detectarlas exige
  comparar fuentes: por eso es una función aparte y no un `print` suelto en el loader.
- **1.5 tests antes que agentes (S4 en miniatura):** los tests son tu golden set mínimo del
  Proyecto A. Fijan los números esperados (15 aptas, C-03/C-05 requieren cantera, Sinchao apta,
  6 discrepancias, escenario y decisión) para que la Fase 2 (donde entra un LLM impredecible)
  se mida contra algo estable, no contra tu impresión.
- **1.6 ADR + commit:** el ADR deja el *por qué* de Pydantic/dataclasses para la sustentación;
  el commit deja la última foto verde antes de que el LLM entre en escena y todo se vuelva menos determinista.

### 1.1 Crear `src/aadp/domain/models.py` (primero los tipos, sin lógica)

- [ ] Antes de los modelos, crea los `__init__.py` vacíos (New File en cada carpeta, o
      `New-Item src/aadp/__init__.py, src/aadp/domain/__init__.py, src/aadp/io/__init__.py, src/aadp/agents/__init__.py, src/aadp/memory/__init__.py, src/aadp/evaluation/__init__.py`).
      Son la mínima línea de código que convierte cada carpeta en un paquete Python estándar;
      sin ellos suele funcionar como *namespace package*, pero no lo dejes a la suerte. No llevan lógica.
- [ ] En VS Code, abre la carpeta `src/aadp/domain/` en el explorador → botón **New File** →
      nómbralo `models.py`. (O en terminal: `New-Item src/aadp/domain/models.py`.) Ábrelo: debes tener 2 pestañas (este y el JSON en 1.2).
- [ ] Escribe **solo estos tipos**, en este orden, con los campos de `docs/02_contrato_datos.md`:
      `Provenance` (documento, pagina, metodo, confianza, coincide_certificado) →
      `Calicata` (calicata, ll, ip, pasa_200, sucs, aashto, mds, och, cbr_95, provenance) →
      `Cantera` (registro de muestra de cantera: cantera, muestra, ll, ip, pasa_200, sucs, aashto, mds, och, cbr_95, provenance; `sucs` puede ser `None`) →
      `Observacion` (calicata/muestra o tipo, detalle) →
      `Discrepancia` (tipo, severidad, detalle) →
      `Documento` y `Proyecto` (bloques del JSON: documentos, calicatas, canteras [opcional, default lista vacía], trafico, windepav) →
      `Decision` (decision, motivo) y, si quieres tiparlo, `Escenario` (los 3 valores de la regla).
      *Decisión tuya (regístrala en 1.6):* Pydantic (`BaseModel`) o `@dataclass`. Lo importante:
      un campo clave ausente debe notarse (None o error al validar), nunca inventarse solo.
      Nota: `progresiva`, coordenadas o profundidad **no** vienen en `proyecto_a.json` (mira las
      claves reales en 1.2); si las agregas al modelo, decláralas opcionales con `None` por defecto.
      `canteras[]` puede faltar en proyectos sin cantera: el modelo debe aceptar el bloque ausente
      como lista vacía o `None`.
- [ ] **Qué NO poner aquí:** nada de `import langchain`, nada de Gemini, nada de rutas de archivos.
      Si al revisar tus imports ves algo de eso, bórralo: los modelos solo describen datos.
- [ ] Guarda (`Ctrl+G`). Todavía no hay nada que ejecutar en este paso: solo tipos.

### 1.2 Crear `src/aadp/io/loader.py` (leer el JSON y validar que cuadra)

- [ ] New File `loader.py` dentro de `src/aadp/io/`. Abre al lado `data/processed/proyecto_a.json`
      (solo para mirar las claves reales: `calicatas`, `canteras`, `trafico.detalle[].ee`, `windepav.entrada.E_subrasante`, etc.).
- [ ] Escribe UNA función con este contrato: `load_proyecto(path) -> Proyecto` que:
      1) abre el JSON con UTF-8, 2) lo convierte a tus modelos de 1.1,
      3) valida lo mínimo que promete el contrato — cada calicata tiene los campos críticos de
      `docs/02_contrato_datos.md`; cada cantera (si existe el bloque) tiene sus campos críticos
      (en canteras `sucs` puede ser `None`); la suma de `trafico.detalle[].ee` coincide con el total
      `trafico.esal` (373823) — y 4) si algo no cuadra, lanza un error con mensaje claro (qué campo,
      qué calicata/muestra), nunca un `None` silencioso.
- [ ] **Verificación parcial (sin test todavía):** crea una comprobación rápida en terminal:
  ```powershell
  python -c "from aadp.io.loader import load_proyecto; p=load_proyecto('data/processed/proyecto_a.json'); print(len(p.calicatas), p.calicatas[0].calicata, p.calicatas[0].cbr_95, len(p.canteras), p.canteras[0].muestra)"
  ```
  **Qué debes ver:** `17 C-03 5.73 3 C-01`. Errores típicos aquí: `ModuleNotFoundError: aadp` →
  olvidaste `pip install -e .` (Fase 0.2) o no tienes `(.venv)` activo en esta terminal.
- [ ] Commit de hito intermedio (opcional pero recomendado): `git add src/aadp/domain/models.py src/aadp/io/loader.py`
      + commit `"F1.1-2: modelos y loader del Proyecto A"`.

### 1.3 Crear `src/aadp/domain/rules.py` (CBR, reúso, cantera y escenario)

- [ ] New File `rules.py` en `domain/`. Funciones deterministas, en este orden. Lógica que debes implementar tú:
  - `clasificar_calicata(calicata)`: revisa campos críticos; si falta alguno → clase `observacion`
    + acción `pedir_dato_al_prospector` (no asumas el dato). Si `cbr_95 >= 6.0` → clase `apta`
    (suelo propio sirve, no requiere mejoramiento). Si `cbr_95 < 6.0` → clase
    `requiere_mejoramiento` (motivo con el número real, ej. `CBR95=5.73 < 6.0`).
    No fijes “2 % cemento / CBR 10 %” como verdad automática: la dosificación se confirma en laboratorio.
  - `evaluar_reuso_suelo_propio(calicata)`: solo tiene sentido si la anterior dijo
    `requiere_mejoramiento`. Si `ip < 20.0` **y** `pasa_200 < 35.0` **y** la clasificación AASHTO
    es aceptable → `apto_reuso` (mejorable con su propio suelo). Si falla algo →
    `requiere_cantera`, citando los valores reales y qué criterio falló
    (ej. `IP=23.22 >= 20.0; pasa_200=69.2 >= 35.0`). La lista de grupos AASHTO aceptados va en una
    constante con nombre (`GRUPOS_AASHTO_APTOS`) y se confirma con el especialista; deja explícito
    qué grupos observas en el Proyecto A (C-03 A-6(7), C-05 A-2-4(0), cantera Sinchao A-1-b(0)).
  - `evaluar_cantera(cantera)`: evalúa cada muestra de cantera con los mismos criterios
    (`ip < 20.0`, `pasa_200 < 35.0`, AASHTO aceptable) y CBR suficiente (confirma con el especialista
    si se exige `cbr_95 >= 6.0`); devuelve `apta` / `no_apta` + motivo con valores reales.
  - `determinar_escenario(proyecto)`: recorre calicatas y canteras y devuelve uno de:
    `mejorable_suelo_propio` (ninguna requiere cantera) ·
    `requiere_cantera_en_estudio` (alguna requiere cantera y hay una cantera con muestra apta) ·
    `requiere_cantera_sin_estudio` (alguna requiere cantera y no hay datos de cantera; si hay datos
    pero ninguna muestra cumple, devuelve este escenario con observación “cantera no apta / buscar
    otra o pedir dato”).
  - `decidir_expediente(proyecto, revisado)`: prioridad `pedir_dato` (falta un dato crítico o el
    escenario es `requiere_cantera_sin_estudio` → solicitar `estudio_canteras`/dato al prospector)
    > `resolver_discrepancias` (discrepancias abiertas) > `pasar_a_diseno`.
- [ ] Umbrales como constantes con nombre al inicio del archivo (`UMBRAL_CBR = 6.0`,
      `UMBRAL_IP = 20.0`, `UMBRAL_PASA_200 = 35.0`, `GRUPOS_AASHTO_APTOS`, etc.):
      jamás números sueltos escondidos dentro de un `if` tres líneas después.
- [ ] **Verificación parcial:** aún sin test formal, pídele a Python la clasificación y reúso de C-03,
      C-05 y C-07 en una línea (como en 1.2) y confirma a ojo: C-03 y C-05 → `requiere_mejoramiento`
      y `requiere_cantera`; C-07 → `apta`; Sinchao C-01 → cantera `apta`; escenario del Proyecto A →
      `requiere_cantera_en_estudio`; decisión → `resolver_discrepancias`.

### 1.4 Crear `src/aadp/domain/discrepancies.py` (comparar documentos entre sí)

- [ ] New File `discrepancies.py` en `domain/`. Una función `detectar_discrepancias(proyecto)`
      que recorre estas 6 comparaciones (una por bloque, en este orden) y acumula una lista.
      Las claves exactas están en `data/processed/proyecto_a.json`:
  1) `documentos.estudio_suelos`: `frase_declarada` ("treinta y dos (51)") vs `calicatas_en_texto` (32) vs `calicatas_declaradas` (51);
  2) `documentos.estudio_suelos.ubicacion_mencionada` (reservorio en otra provincia/región) vs la ubicación del proyecto;
  3) `documentos.estudio_suelos.calicatas_con_datos` (17) vs `calicatas_declaradas` (51);
  4) y 5) cada elemento de `documentos.presupuesto.hojas_apu[]` (2 hojas) vs `hoja_resumen`:
     espesor 15/17 vs 20 cm, cemento GU vs MH, equipo motoniveladora vs recicladora, aditivo líquido vs `null`;
  6) `windepav.entrada.E_subrasante` (633) vs `windepav.resultados.E_subresante_mostrada` (857.6).
      Cada hallazgo = un `Discrepancia(tipo, severidad, detalle)` con los dos valores comparados en el detalle.
      (Los puntos 4 y 5 son dos hojas distintas, por eso cuentan como dos discrepancias: en total 6.)
- [ ] **Observación adicional (no es una de las 6 discrepancias):** `documentos.estudio_canteras`
      tiene `adjunto: false` y `archivo: null` porque el informe formal de cantera Sinchao no está en
      `caso_01` (solo el resumen OCR de la memoria pág. 8). Regístrala como observación/acción
      “solicitar informe formal de cantera al prospector”; no la sumes al conteo de 6.
- [ ] **Verificación parcial:** imprime la lista en una línea de terminal; debes contar 6 y leer ambos números de cada par.

### 1.5 Tests: `tests/test_rules.py` y `tests/test_discrepancies.py` (tu red de seguridad)

- [ ] New File en `tests/`. Cada test es una función `test_*` que **afirma un solo esperado** de la tabla siguiente.
      Empieza por los más simples y ejecútalos de a uno antes de escribir el resto:
  ```powershell
  python -m pytest tests/test_rules.py -v
  ```
  **Qué debes ver:** cada test en verde (`PASSED`). Si uno falla, el mensaje te dice esperado vs. obtenido:
  corrige la *regla* (1.3/1.4), no el test — salvo que descubras que tu esperado estaba mal contra el anexo.
- [ ] Tabla de resultados esperados (tu contrato de verdad para esta fase):

| Chequeo | Esperado |
|---|---|
| Calicatas aptas (CBR95 ≥ 6) | 15 |
| Requieren mejoramiento (CBR95 < 6) | C-03 (5.73), C-05 (5.93) |
| Reúso con suelo propio: C-03 | `requiere_cantera` — IP 23.22 ≥ 20 y pasa 200 69.2 ≥ 35 (AASHTO A-6(7)) |
| Reúso con suelo propio: C-05 | `requiere_cantera` — IP 20.23 ≥ 20; pasa 200 32.92 cumple (AASHTO A-2-4(0)) |
| Cantera Sinchao (3 muestras) | `apta`: IP 6.16/5.87/6.20 < 20; pasa 200 7.48/9.26/8.21 < 35; AASHTO A-1-b(0); CBR 44.00/47.02/40.40 |
| Datos faltantes en las 17 | 0 |
| Discrepancias del expediente | 6 (conteo «treinta y dos (51)», texto reservorio, 17 vs 51, 2 hojas APU ajenas 15/17 cm cemento GU, WinDepav E 633 vs 857.6) |
| Escenario Proyecto A | `requiere_cantera_en_estudio` (situación 2; datos de Sinchao en memoria pág. 8) |
| Observación documental | `estudio_canteras.adjunto = false`: solicitar informe formal de cantera al prospector (no suma a las 6) |
| Decisión de expediente | `resolver_discrepancias` (no pasa a diseño mientras estén abiertas) |

- [ ] Agrega en `rules.py` la *decisión de expediente*: `decidir_expediente(proyecto, revisado)` devuelve
      `pedir_dato` / `resolver_discrepancias` / `pasar_a_diseno` con esta prioridad: primero faltantes
      críticos o escenario `requiere_cantera_sin_estudio` (pedir `estudio_canteras`/dato al prospector),
      luego discrepancias abiertas, y solo si no hay nada de lo anterior pasa a diseño.
- [ ] Agrega **casos sintéticos** en `tests/test_rules.py` para cubrir las casuísticas de suelos:
      calicata CBR < 6 con IP 15 y pasa 200 25 y AASHTO apto → `mejorable_suelo_propio`;
      proyecto con esa calicata → escenario `mejorable_suelo_propio`;
      proyecto con C-03 y `canteras: []` → escenario `requiere_cantera_sin_estudio` y decisión `pedir_dato`;
      cantera con IP ≥ 20 o pasa 200 ≥ 35 → `no_apta`; dato crítico faltante → `observacion` + `pedir_dato_al_prospector`.

### 1.6 Cerrar la fase (ADR + commit de hito)

- [ ] En `docs/adr/` crea tu primer ADR (un `.md` corto): título, contexto (qué debías decidir),
      decisión (Pydantic o dataclasses), consecuencias (qué ganas/pierdes). Es tu primera decisión registrada.
- [ ] Corre la suite completa **sin clave de API** (desactiva `.env` renombrándolo momentáneamente si quieres probar de verdad):
  ```powershell
  python -m pytest -q
  ```
  **Verificación:** todo en verde **sin API key**. Si esto falla, no sigas a agentes: la Fase 2 se apoya en que esto ya funciona.
- [ ] Commit de cierre: `git add src/aadp tests docs/adr` + `git commit -m "F1: dominio determinista OK (sin LLM)"`.

### 1.7 Recién aquí: el extractor que produce el JSON (implementación tuya)

*Concepto S5/S7: el extractor es un productor tras un contrato; el loader es su juez.*

**¿Cómo “subes” el PDF al extractor?** En el demo no hay formulario web: “subir” es dejar los
archivos locales donde el extractor los lea y registrarlos en `docs/inventario_fuentes.md`
(tipo declarado/detectado, hash, páginas). Hay dos opciones de entrada:
(a) el extractor lee directo de `G:\...\caso_01\` (solo lectura; los originales no se tocan), o
(b) copias los PDFs a `D:\utec_agentes_ia\aadp\data\raw\` (git los ignora, salvo `.gitkeep`) y el
extractor lee de ahí. Para el test se recomienda (b): el experimento queda autocontenido en `D:`
y el original en `G:` sigue siendo la fuente intacta:
```powershell
Copy-Item "G:\Unidades compartidas\data_proyectos\_proyectos_en_desarrollo\_agente_diseño_pavimentos\caso_01\*.pdf" "D:\utec_agentes_ia\aadp\data\raw\"
```
El extractor recibe la ruta del PDF por argumento (o desde el inventario), escribe el candidato en
`data/raw/proyecto_a_extraido.json` y recién ahí lo comparas contra el dorado. En el producto real,
“subir” será el formulario del sistema interno (Kukla); en el curso, copiar a `data/raw/` +
registrar en el inventario es su equivalente.

**¿Extractor determinista o agente? Híbrido — no un parser determinista puro.** Un `pypdf` + regex
que “adivina” columnas sería un ETL frágil: cada consultora arma sus tablas distinto, y en este
caso las tablas de calicatas vienen como imagen; mapear casuísticas a mano no escala ni demuestra
uso de agentes. Para un curso de agentes IA lo recomendable es combinar capas:
1. **Tools deterministas (locales, 0 tokens):** hash, nº de páginas, capa de texto por página
   (`pypdf`), búsqueda de keywords/páginas candidatas, caché por hash. Localizan y preparan el
   terreno; no “entienden” tablas.
2. **Tool LLM/multimodal con salida estructurada (el extractor “inteligente”):** recibe solo las
   páginas candidatas (texto y/o imagen) + el esquema del contrato y devuelve campos, procedencia y
   confianza. Ahí aporta el LLM: interpreta tablas con layout raro, encabezados partidos, escaneos;
   si no está seguro devuelve confianza baja en vez de inventar. Para el Proyecto A:
   `gemini-3.5-flash-lite` para clasificar/enrutar páginas y `gemini-3.8-flash` (o Hydrogen) para
   extraer las páginas válidas (costos en 1.0.4). Puedes hacerlo con `create_agent` + tools o con
   una llamada de salida estructurada; la decisión va al ADR.
3. **Validación determinista (tu dominio):** loader 1.2 + validadores (rangos, ΣEE, 17/17) +
   diff contra el dorado 1.0.3. El LLM propone; el código y el humano disponen.
**Baseline determinista opcional (útil para S4):** un extractor 100 % local sobre el texto
seleccionable sirve para comparar contra el híbrido en el golden set (exactitud, recall); es una
medición, no la arquitectura final. Regla práctica: determinista para lo mecánico y verificable;
LLM/tool para lo ambiguo del lenguaje y el layout; humano en G1.

**Flujo concreto de dos pasadas (locator barato → extractor fuerte):**
1. **Índice con modelo barato (`gemini-3.5-flash-lite`):** le pasas el PDF (o, si es enorme,
   primero un prefiltro local de metadatos/índice/búsqueda de keywords) y le pides un **índice
   estructurado por página/segmento**, no el JSON final: por ejemplo
   `[{pagina, tipo_documento, relevante (sí/no), bloque_contrato, evidencia (cita corta), confianza}]`.
   Valida ese índice con código (esquema del índice, que las páginas citadas existan y que la
   cita aparezca en esa página). A 50 proyectos/mes, mandar ~130 páginas a Flash-Lite cuesta
   céntimos por proyecto (orden de ~130k tokens de entrada → ~$0.04; ver 1.0.4); el prefiltro
   local es opcional para PDFs gigantes, no una obligación.
2. **Extracción fuerte solo con lo seleccionado (`gemini-3.8-flash` o `gemini-4-hydrogen`):**
   a esas páginas/segmentos les pasas el esquema del contrato (1.0.2) y, si la tabla es imagen,
   la **imagen de la página** (no solo texto). Devuelve el JSON candidato con procedencia y
   confianza por registro/campo: bloques `documentos`, `calicatas[]`, `trafico` y, si aplica,
   `canteras[]`; instrucción explícita de `null`/confianza baja si no está seguro.
3. **Cierre determinista (la validación es parte de la extracción):** loader 1.2 + validadores
   (esquema, evidencia, conteos, rangos, ΣEE) + diff contra el dorado 1.0.3; lo dudoso a G1.

El índice del modelo barato es una **hipótesis de dónde mirar**, no verdad: si omite una página
relevante, el diff contra el dorado lo delata (17/17, ΣEE, campos nulos) y se corrige el locator o
la muestra. Elige 3.8 Flash vs Hydrogen midiendo calidad/JSON válido/costo en el golden set, con
thinking bajo; desde 2027 cuestan igual.

**¿Cuánto código para mandar imagen/texto? Muy poco si Gemini lee el PDF nativo** (él pagina y ve
texto + imágenes por su cuenta; no tienes que hacer OCR ni renderizar por tu cuenta):
- **Locator:** pásale el PDF completo (o las primeras páginas si es enorme) y pide solo el índice
  JSON de la pauta anterior.
- **Extractor fuerte:** en vez de recortar imágenes a mano, recorta las páginas elegidas a un PDF
  pequeño con `pypdf` (~6 líneas: `PdfReader`, `PdfWriter`, `add_page`, `write`) y mándale ese
  subconjunto + el esquema del contrato. Conserva tanto el texto como las tablas-imagen de la página.
  *Alternativa sin recortar:* mandar el mismo PDF indicando “extrae solo de las páginas X–Y” y luego
  validar que toda `provenance.pagina` caiga en ese rango y que la cita exista ahí; a este volumen el
  costo extra es despreciable, pero el subconjunto reduce distracción del modelo.
- **Si lo haces como agente con tools (S6/S8):** una tool `leer_paginas(pdf, [7, 8])` hace ese
  recorte y el LLM decide cuándo llamarla; para 1.7 basta el workflow fijo
  locator → recorte → extractor → loader/diff → G1. Ojo: “que la IA decida” aplica a *qué páginas
  mirar o cómo interpretarlas*, nunca a saltarse la validación determinista ni el gate G1.

**¿Se parece más a un workflow que a un agente? Y eso, ¿es malo?** No. S7 (mira
`S7 Modularización de prompts en agentes\ejercicios 4\ejercicios 4\e3-workflow-vs-agent\`) enseña
que el workflow es lo correcto cuando los pasos son fijos, auditables y ya sabes cuáles son; el
agente se reserva para cuando hay que decidir sobre la marcha. En AADP lo agentic está en los
5 agentes reflexivos de S10 (`create_agent` + tools + estado), que consumen el JSON validado; la
extracción es un subproceso con tools LLM dentro de ese sistema. En el Profile Card / arquitectura
eso se defiende así: “pipeline de extracción = workflow con tools; agentes 01–05 = agentes”.

**Ojo con qué pide la tarea S10:** la diapositiva de la tarea pide “implementación en Python
conforme ejemplos” y el repo de clase (`alzamoralabs/agents26_m4s10`) tiene **un script por tipo de
agente reflexivo con `create_agent`**. Eso lo cumplen los scripts **01–05** de las Fases 2–7
(simple, model-based, goal-based, utility, learning), no el extractor. La extracción es el
trabajo previo de S5–S9 (contrato + tools) y no es lo que se evalúa como “agente” en S10.

Dicho eso, **si quieres que la extracción también sea un agente** (o si tu lectura de la consigna
pide que no haya workflows en la parte que presentes como “el agente”), esta es la ruta a
implementar y el cambio es pequeño: en vez de que tu código llame a las tools en orden, se las
entregas a `create_agent` y el modelo decide cuál llamar:
- `indice_documento(pdf)` → internamente usa 3.5 Flash-Lite y devuelve el índice validado;
- `leer_paginas(pdf, [n])` → recorta y devuelve las páginas;
- `extraer_con_esquema(paginas, esquema)` → extrae y devuelve el candidato parcial;
- `validar_candidato(candidato)` → loader + conteos + diff (determinista).
Con estado (`paginas_leidas`, `candidato`, `confianza`), condición de parada (todos los campos
llenos o no quedan páginas por revisar → G1) y un tope de iteraciones. Guardrail: el agente no
cierra hasta que `validar_candidato` pase; si no pasa, deriva a G1. Es más código y más llamadas,
pero es un agente ReAct de verdad (S6: pensar → tool → observar). Elige una de las dos rutas y
justifícala en el ADR: para el corte S9/S10 no bloquea; los scripts 01–02 usan el JSON dorado.

- [ ] Crea el extractor **después** de que 1.1–1.5 estén en verde: tools de lectura en `src/aadp/io/`
      y, si usas agente/LLM con tools, el agente en `src/aadp/agents/` (o un módulo
      `io/extractor.py` que llame al modelo con salida estructurada). Entrada: las fuentes
      PDF/texto de 1.0.4. Salida: un JSON *candidato* en `data/raw/proyecto_a_extraido.json`
      (ignorado por git), jamás sobre el dorado.
- [ ] El candidato debe pasar, en orden: 1) tu loader sin errores, 2) diff contra la salida dorada
      de 1.0.3 (campos iguales, `null` donde la fuente no trae el dato, procedencia completa),
      3) conteos: 17/17 calicatas, ΣEE = 373823 y 3/3 muestras de cantera Sinchao cuando se pide
      la extracción de la Tabla 03. Toda diferencia se explica por escrito o es un defecto.
- [ ] Registra las discrepancias detectadas como observaciones (no las corrijas en silencio):
      el JSON candidato conserva, por ejemplo, el “treinta y dos (51)” en `documentos` como señal
      para G1; y en `documentos.estudio_canteras` deja `adjunto: false` / la observación de solicitar
      el informe formal de cantera (solo existe el resumen OCR de la memoria pág. 8).
- [ ] Solo tras el gate G1 (revisión humana) promueves un candidato a `data/processed/`
      y commiteas ese cambio como hito separado, con el diff resumido en el mensaje de commit.

**Autoevaluación S5/S7:** ¿qué va en el prompt y qué va en código? (Regla: negocio en dominio; prompt solo orquesta.) ¿Y qué va en el contrato? (Todo lo que otro componente necesita para confiar en este JSON sin abrir el PDF.)

#### Paso 1.7.A — Índice de páginas con el modelo barato (primer tramo, lo que haremos ahora)

*Repaso de clases (rutas exactas en la tabla “Rutas de las clases”):*
- **S9** (`S9 Agentes con memoria contextual`): el índice es el **mapa de contexto**; primero ubicas dónde está la información y después cargas solo esas páginas en la memoria de trabajo (context engineering).
- **S5** (`S5 Ingeniería de prompts funcionales`): **salida estructurada** con esquema JSON; un prompt = una tarea (ubicar páginas, **no** extraer valores numéricos).
- **S6** (`S6 Razonamiento mediante prompts`): el modelo observa el PDF y decide dónde mirar; estrategia en dos pasadas (modelo barato localiza → modelo fuerte extrae).
- **S7** (`S7 Modularización de prompts en agentes`, ejercicios `e2-contrato-y-gate`, `e5-hitl`, `v3-pipeline-dos-gates`): el índice es el **contrato** entre locator y extractor; es un paso de workflow con validación/gate, no un texto libre.
- **S8** (`S8 Arquitectura de un agente`): el índice se guarda como **artefacto de estado** (`data/raw/indice_proyecto_a.json`), auditable y reutilizable por el extractor.
- **S4** (`S4 Evaluación de modelos LLM`): se mide el **recall** del locator (¿encontró todos los rangos relevantes?) contra la referencia conocida y G1.

**Por qué así:** el modelo barato (`gemini-3.5-flash-lite`, pensamiento mínimo) lee el PDF completo y devuelve solo `rangos` y `no_encontrado`; el script arma el envoltorio y el modelo fuerte nunca ve el PDF entero, solo los rangos elegidos. Buscamos **todas** las apariciones de calicatas —tabla resumen y anexos/certificados— porque la consistencia se verifica comparando ambas: si difieren, **manda el anexo** y se registra la observación. Lo mismo para tráfico (sección de ejes equivalentes) y canteras (si el estudio las trae). El locator **no llena el JSON final**: solo dice dónde mirar; el contrato completo está en `docs/02_contrato_datos.md` (“Contrato del índice de páginas (locator)”).

**Decisiones cerradas (16/12/2026):**

- **Envoltorio:** el **script** fija `proyecto`, `esquema_version`, `documento`, `archivo` y
  `total_paginas` (conteo real con `pypdf`); el modelo solo devuelve `rangos[]` y
  `no_encontrado[]` por PDF. El script tampoco confía en el orden ni en los `id` del modelo:
  ordena los rangos por página y **regenera los `id`** como
  `{suelos|trafico|canteras}_{bloque}_{NN}` (NN de 2 dígitos desde `01` por documento+bloque).
- **Matriz estricta documento → bloques:** `estudio_suelos` → `calicatas_resumen`,
  `calicatas_anexo`, `canteras`; `estudio_trafico` → `trafico_ee`; `estudio_canteras` →
  `canteras`. Cada bloque aplicable debe quedar en `rangos` o en `no_encontrado`; un bloque
  de otro documento es error estructural. `canteras` en `no_encontrado` es válido (en el
  Proyecto A es lo esperado en suelos).
- **`evidencia` se queda** como línea/subtítulo/oración literal corta para tu revisión
  manual (G1). El modelo sí lee PDFs escaneados porque recibe el PDF nativo (con visión);
  **no** se contrasta la cita contra `pypdf` en el flujo: la capa de texto no existe en
  escaneados y daría falsos negativos. Un tester futuro podría informarlo, pero no bloquea.
- **Chequeo estructural mínimo en flujo** (sin LLM; salvaguarda antes de 1.7.B): JSON,
  tipos/enums con normalización básica, `id` únicos, páginas dentro del total, matriz y
  cobertura. No juzga contenido ni valores; si algo falla, no se pasa a 1.7.B.
- **Crudos versionados:** `docs/runs/indice_<documento>_raw.json` con la respuesta cruda +
  metadatos (`documento`, `archivo`, `modelo`, `fecha_utc`, `uso`, `respuesta_cruda`,
  `json_parseado`), sin API key. Como `.gitignore` solo ignora `docs/runs/*.log`, estos
  `.json` quedan en git como evidencia de auditoría.
- **Sin fallback silencioso:** el locator usa `gemini-3.5-flash-lite`; si la API falla
  (key inválida, modelo no disponible, cuota, parseo), se detiene con mensaje claro.

- [ ] **Paso 1 — Preparar entradas.** Copia solo los PDFs de entrada de `caso_01` a `data/raw/` (o lee directo de `G:` en solo lectura):
  ```powershell
  $origen = "G:\Unidades compartidas\data_proyectos\_proyectos_en_desarrollo\_agente_diseño_pavimentos\caso_01"
  Copy-Item "$origen\INFORME  DE SUELOS-samana ok.pdf" "D:\utec_agentes_ia\aadp\data\raw\"
  Copy-Item "$origen\2. ESTUDIO DE TRAFICO.pdf" "D:\utec_agentes_ia\aadp\data\raw\"
  ```
  Para esta pasada entran `estudio_suelos` (`INFORME  DE SUELOS-samana ok.pdf`, 47 pág.) y
  `estudio_trafico` (`2. ESTUDIO DE TRAFICO.pdf`, 83 pág.); si existiera un PDF separado de
  `estudio_canteras`, sería el tercero y también se copia. `memoria_calculo` (`MC
  Estabilización - CA-893 v.pdf`) y `presupuesto` **no** entran en esta pasada (son
  contraste; en el Proyecto A la Tabla 03 de cantera Sinchao está en la memoria pág. 8 y se
  maneja aparte, sin sembrarla en el prompt).
- [ ] **Paso 2 — Revisar el prompt del locator** en `config/prompts/locator_indice.md`
  (ya creado por el asistente). Modelo `gemini-3.5-flash-lite`; PDF nativo como entrada;
  salida **solo JSON** (sin Markdown) con el **fragmento** `{"rangos":[...],
  "no_encontrado":[...]}`. Campos de cada rango: `bloque`, `pagina_inicio`, `pagina_fin`
  (enteros 1-based inclusive), `descripcion`, `evidencia` (literal corta), `confianza`
  (0–1) y `muestras` (opcional, IDs visibles; no valores). El prompt no lleva páginas del
  Proyecto A ni pide `id`, `documento`, `archivo`, `total_paginas`, CBR ni ESAL. El script
  agrega al prompt un mensaje corto con `documento` y `bloques_a_buscar` (la matriz de
  arriba); el modelo debe buscar solo esos bloques.
- [ ] **Paso 3 — Escribir `scripts/00_indice_locator.py` y correrlo.** El script (lo escribes tú)
  debe, en este orden:
  1. Cargar `.env` con `python-dotenv` y verificar `GOOGLE_API_KEY`. Si la API responde
     `400 API key not valid`, `404` modelo no disponible o `429` cuota, mostrar mensaje claro
     y detenerse.
  2. Definir la lista de entrada: `estudio_suelos` → `INFORME  DE SUELOS-samana ok.pdf`;
     `estudio_trafico` → `2. ESTUDIO DE TRAFICO.pdf` (+ `estudio_canteras` si existe un PDF
     aparte), en `data/raw/`. Obtener `total_paginas` con `pypdf.PdfReader`.
  3. Una llamada por PDF a `gemini-3.5-flash-lite` con `google-genai` directo (`genai.Client`;
     si usas LangChain, el nombre es `google_genai:gemini-3.5-flash-lite`; luego se integra a
     `src/aadp/io/` en 1.7): PDF nativo (`types.Part.from_bytes(data=pdf_bytes,
     mime_type="application/pdf")`) + texto de `config/prompts/locator_indice.md` + mensaje
     con `documento` y `bloques_a_buscar`; temperatura baja/0 y salida JSON
     (`response_mime_type="application/json"` si el SDK lo permite). Antes de `json.loads`,
     quitar fences Markdown (` ```json `) si el modelo las agrega; si no parsea, guardar el
     crudo, explicar el error y **no** escribir candidato.
  4. Guardar la respuesta cruda por documento en `docs/runs/indice_<documento>_raw.json`
     (por ejemplo `indice_estudio_suelos_raw.json`) con `documento`, `archivo`, `modelo`,
     `fecha_utc`, `uso` (si la API lo devuelve), `respuesta_cruda` (texto tal cual) y
     `json_parseado` (o `null`).
  5. Normalizar el fragmento: quitar fences si quedaron, convertir páginas/confianza que
     lleguen como texto (`"7"` → `7`, `"0.9"` → `0.9`), `muestras` ausente o `null` → `[]`,
     recortar espacios. Ordenar `rangos` por `pagina_inicio` (y `pagina_fin`) y regenerar
     `id` por (documento, bloque). Armar cada entrada de `documentos[]` con
     `documento`, `archivo`, `total_paginas` fijos y `rangos`/`no_encontrado` del modelo.
  6. Escribir el candidato combinado en `data/raw/indice_proyecto_a.json` (UTF-8, indent 2,
     `ensure_ascii=False`) con `proyecto: "Proyecto A"` y `esquema_version: "indice_v1"`.
     Nunca escribir sobre `data/processed/proyecto_a.json` (dorado de datos) ni sobre
     `data/processed/indice_proyecto_a.json` (golden del índice).
  Verificación: `git status --short` no muestra `data/raw/indice_proyecto_a.json` (está
  ignorado) y sí muestra los crudos nuevos en `docs/runs/`; abres el candidato y ves dos
  documentos (suelos y tráfico) con `rangos` y `no_encontrado`.
- [ ] **Paso 4 — Escribir `scripts/00b_validar_indice.py` (sin API) y correrlo.** Uso:
  ```powershell
  .\.venv\Scripts\python.exe scripts\00b_validar_indice.py data/raw/indice_proyecto_a.json --pdf-dir data/raw
  ```
  Debe aplicar el **chequeo estructural mínimo** (detalle en `docs/02_contrato_datos.md`),
  imprimir `[OK]`, `[WARN]`, `[ERROR]` legibles y salir con código ≠ 0 si hay errores:
  - **Errores:** JSON inválido; campo faltante, tipo incorrecto o **campo extra**; enum
    inválido; `id` repetido; `1 <= inicio <= fin <= total_paginas`; rangos desordenados;
    bloque no aplicable al documento; `no_encontrado` con bloque inaplicable, duplicado o
    que también está en `rangos`; bloque aplicable sin declarar (no está ni en `rangos` ni
    en `no_encontrado`); `descripcion` o `evidencia` vacías; `total_paginas` distinto del
    conteo real del PDF con `--pdf-dir`.
  - **Advertencias (`[WARN]`, no bloquean; van a G1):** suelos sin `calicatas_resumen` o sin
    `calicatas_anexo` (en `no_encontrado`), o tráfico sin `trafico_ee`. `canteras` en
    `no_encontrado` no es advertencia.
  - **No hace:** verificación de `evidencia` contra la capa de texto, ni juicio de contenido.
  - Opcional `--comparar data/processed/indice_proyecto_a.json`: cuando exista golden, calcula
    por `(documento, bloque)` `recall = |G∩P|/|G|`, `precision = |G∩P|/|P|` y
    `exacto = (P == G)` usando el **conjunto de páginas** (7–7 + 8–8 ≡ 7–8).
  Si el chequeo da errores, corrige el script/prompt y vuelve a correr; no pases a G1 con
  errores estructurales.
- [ ] **Paso 5 — Validación manual de Marlon (G1) y construcción del golden del índice (S4):**
  Marlon revisa el candidato `data/raw/indice_proyecto_a.json` (y el reporte del validador) y
  dice si los rangos tienen sentido. Referencia del Proyecto A (para evaluar, **no** para el
  prompt): tabla resumen de calicatas en **páginas 7–8** (imagen, `ocr`); anexos/cuadros de
  clasificación y certificados desde **~pág. 13** (puede devolver uno o varios rangos);
  `canteras` en el estudio de suelos debe quedar `no_encontrado` (el resumen Sinchao está en
  la memoria pág. 8); en tráfico la sección de **ejes equivalentes / ESAL** está alrededor de
  **páginas 56–59** (Tablas 44–50, `2.4 EJES EQUIVALENTES`, `1.1.13 Estimación del ESAL`,
  E.E totales 373,823 en pág. 56).
  - **Si Marlon dice “sí”:** ese mismo JSON se promueve tal cual a
    `data/processed/indice_proyecto_a.json` (golden del índice, versionado) y es la entrada
    de 1.7.B.
  - **Si Marlon dice “no”:** anota en `docs/runs/indice_proyecto_a_correcciones.md` el bloque,
    las páginas predichas y las páginas verdaderas que dicta Marlon, con el tipo de error
    (omisión / límite / bloque equivocado / falso positivo / `no_encontrado` incorrecto);
    ajusta el **prompt o la lógica general** (nunca sembrando páginas del Proyecto A en el
    prompt) y vuelve a correr hasta que G1 diga “sí”. Recién entonces se promueve a golden.
- [ ] **Paso 6 — Medir y guardar evidencia.** Compara candidato vs golden por
  `(documento, bloque)` usando el **conjunto de páginas** cubierto por los rangos (rangos
  adyacentes partidos/unidos equivalentes: 7–7 + 8–8 ≡ 7–8): `recall = |G∩P|/|G|`,
  `precision = |G∩P|/|P|`, `exacto = (P == G)`; bloques `no_encontrado` exigen `P = ∅`.
  No se comparan `id`, `descripcion`, `confianza` ni la redacción de `evidencia` (la evidencia
  es apoyo para G1, no se contrasta contra el PDF). Guarda el resumen de validación/G1 en
  `docs/runs/` (por ejemplo `indice_proyecto_a_validacion.md`). El golden del índice queda
  como la única entrada de 1.7.B. (Detalle en `docs/02_contrato_datos.md`, “Golden set del
  índice”.)
- [ ] **Ojo con la API:** si la llamada devuelve `API key not valid` (400), revisa que
  `GOOGLE_API_KEY` en `.env` sea una clave vigente; la que está actualmente en `.env` fue
  rechazada en una prueba de lectura de imagen (16/12/2026).

**Verificación (1.7.A):** existe `data/processed/indice_proyecto_a.json` (golden aprobado por
G1) con `estudio_suelos` y `estudio_trafico`; `scripts/00b_validar_indice.py` pasa sin
errores (puede haber advertencias justificadas en G1); `total_paginas` coincide con los PDFs;
suelos trae `calicatas_resumen` y `calicatas_anexo`; tráfico trae `trafico_ee`; `canteras`
en suelos va en `no_encontrado`; los crudos están en `docs/runs/indice_<documento>_raw.json`;
las correcciones (si hubo) están registradas y el recall/precision contra el golden es 1.0.

**Autoevaluación S9/S5/S7 (1.7.A):** ¿por qué el índice no debe traer valores numéricos, por
qué conviene ubicar también los anexos aunque la tabla resumen ya esté localizada y por qué
el script —y no el modelo— fija los metadatos y los `id`?

#### Paso 1.7.B — Extracción de los rangos seleccionados (siguiente tramo)

*Repaso de clases:* **S5** (salida estructurada contra el contrato final), **S6** (el extractor fuerte interpreta tablas/imágenes solo en lo seleccionado), **S7** (contrato y gate; el extractor no se salta la validación), **S9** (solo entran a la ventana las páginas elegidas; cada dato conserva procedencia).

**Por qué así:** ya sabemos dónde mirar; ahora se recorta cada rango con `pypdf` (o se le
indica al modelo solo esas páginas) y se envía al modelo fuerte (`gemini-3.8-flash` o
`gemini-4-hydrogen`) con el esquema final. Así el modelo fuerte no gasta contexto en las 130
páginas y la extracción es auditable por bloque.

- [ ] **Entrada:** `data/processed/indice_proyecto_a.json` (golden del índice aprobado por G1)
      + PDFs. Recortar por rango con `pypdf` (`PdfReader`, `PdfWriter`, `add_page`, `write`)
      a un PDF pequeño por bloque.
- [ ] **Extracción por bloque:**
  - `calicatas_resumen` → `calicatas[]` (Tabla 01: calicata, LL, IP, pasa 200, SUCS, AASHTO,
    MDS, OCH, CBR95) con `provenance` (`documento`, `pagina`, `metodo`, `confianza`).
  - `calicatas_anexo` → valores de anexos/certificados por calicata para **verificar
    consistencia** contra el resumen: si difieren, **manda el anexo/certificado**, se registra
    la observación y se actualiza `coincide_certificado` (`true`/`false`/`null`).
  - `canteras` → `canteras[]` si el bloque existe (mismo esquema que calicatas, más `cantera`,
    `muestra`, `sucs` puede ser `null`). Si `no_encontrado`, no se inventa: observación y,
    según el escenario, solicitud de `estudio_canteras` al prospector.
  - `trafico_ee` → `trafico` (`esal`, `tipo_calculado`, `detalle[]` por vehículo con FC/FD/FP/EE);
    validar ΣEE = `trafico.esal`.
- [ ] **Cierre:** loader/validadores (1.2) + diff contra el dorado (1.0.3) + G1; el candidato
      se guarda en `data/raw/proyecto_a_extraido.json` y solo se promueve tras G1 (1.7).

**Autoevaluación S5/S7/S9 (1.7.B):** ¿por qué el extractor fuerte recibe solo el rango y no el PDF completo, y qué manda si el resumen y el anexo no coinciden?

## Fase 2 — Agente 01 · Simple reflex (S10 tipo 1 + S6 ReAct)

*Repaso S10 (carpeta `S10 Agentes reflexivos`): reglas condición-acción, sin memoria. Repaso S6 (carpeta `S6 Razonamiento mediante prompts`): el LLM elige tool, observa y responde.*

**Por qué así (S10 tipo 1 + S6 ReAct):** se implementa primero porque es el contraste útil
para todo lo demás: aquí el agente *no debe* recordar nada. La clasificación la devuelve la
tool (regla de Fase 1) y el LLM solo orquesta y explica; el resumen de conteos lo cierra el
dominio, no el texto del modelo. Si este agente “recordara” calicatas anteriores, habría
contaminado la comparación con el model-based de la Fase 3.

- [ ] `agents/state.py`: nada que persistir para este tipo (sin checkpointer, cada `invoke` aislado).
- [ ] `agents/tools.py` (parte 01): `listar_calicatas`, `clasificar_calicata`,
      `evaluar_reuso_suelo_propio`, `registrar_observacion`
      — cada tool **llama al dominio**, no calcula por su cuenta.
- [ ] Completar `config/prompts/simple_reflex.md`: orden obligatorio y formato de respuesta.
      No copies las reglas CBR/reúso al prompt: están en Fase 1.
- [ ] `agents/simple_reflex.py`: `create_agent(modelo Gemini, tools, system_prompt=...)` (ver factories en Fase 3 si prefieres centralizar).
- [ ] `scripts/01_simple_reflex.py` con argparse: `--offline` (solo motor de reglas) y modo LLM por defecto.
- [ ] Al cerrar, imprimir **resumen verificado por el dominio**
      (aptas / requieren mejoramiento / aptas para reúso / requieren cantera / faltantes),
      no solo el texto del LLM.
- [ ] Guardar corrida LLM en `docs/runs/01_simple_reflex_*.txt`.
- [ ] `tests/test_tools_offline.py` (subconjunto 01): llamar la tool de clasificación con un registro falso.

**Verificación:** offline y Gemini coinciden: 15 aptas; C-03 y C-05 requieren mejoramiento y no son aptas para reúso con suelo propio → requieren cantera; con la cantera Sinchao disponible (situación 2, con salvedad documental) el escenario es `requiere_cantera_en_estudio`.

**Autoevaluación S10-1:** ¿por qué este agente no necesita estado? ¿Qué error repetiría siempre?

## Fase 3 — Agente 02 · Model-based (S10 tipo 2 + S9 working memory)

*Repaso S9 (carpeta `S9 Agentes con memoria contextual`): memoria de corto plazo = estado del proyecto, no historial de chat.*
*Repaso S10 (carpeta `S10 Agentes reflexivos`): modelo interno del mundo que se actualiza con cada percepción.*

**Por qué así (S9 working memory + S10 tipo 2):** el “mundo” aquí no es el chat, es el expediente:
qué documentos entraron, qué calicatas ya se revisaron, qué falta. Guardar ese estado en
`EstadoExpediente` (y no en la ventana de contexto) es lo que permite retomar un proyecto
observado sin releer 650 páginas y decidir “pedir dato vs. pasar a diseño” con contexto.
Por eso las tools devuelven `Command` que actualiza el estado y el prompt dinámico lo inyecta
en cada paso: sin eso, el agente repetiría trabajo o decidiría a ciegas.

- [ ] `agents/state.py`: `EstadoExpediente(AgentState)` con reducers:
      `documentos` (dict), `calicatas_revisadas` (lista única), `canteras_revisadas` (lista única),
      `observaciones` y `discrepancias` (acumulación sin duplicados), `escenario` y `decision`
      (último valor). Guarda IDs y estados, no PDFs.
- [ ] Tools que mutan estado devuelven `Command(update={...})` + `ToolMessage`:
      `registrar_documento`, `revisar_calicata` / `revisar_todas`, `revisar_cantera` (si existe),
      `detectar_discrepancias_tool`, `determinar_escenario_tool`, `decidir_paso`,
      `resumen_expediente` (solo lectura).
- [ ] Completar `config/prompts/model_based.md` y el `@dynamic_prompt` que inyecta en cada paso:
      documentos registrados, calicatas n/N, canteras n/N, nº de observaciones/discrepancias,
      escenario y decisión actual.
- [ ] `agents/model_based.py`: `create_agent(..., state_schema=EstadoExpediente, middleware=[prompt dinámico])`.
- [ ] `scripts/02_model_based.py` con `--simular` (mismo recorrido sin LLM) y modo LLM.
- [ ] Al final, imprimir el **detalle desde el estado** (observaciones y discrepancias literales),
      nunca lo que el LLM recuerde de su propio texto.
- [ ] Tests offline del estado: tras la simulación, escenario `requiere_cantera_en_estudio`,
      decisión `resolver_discrepancias`, 6 discrepancias y la observación del informe formal de cantera.
- [ ] Guardar corrida LLM en `docs/runs/02_model_based_*.txt`.

**Verificación:** simulación y Gemini terminan en la misma decisión; el prompt dinámico refleja el avance paso a paso.

**Autoevaluación S9/S10-2:** ¿qué diferencia hay entre «historial del chat» y «modelo interno del expediente»?

## Fase 4 — Memoria completa (S9): de working a reutilizable

*Repaso S9 (carpeta `S9 Agentes con memoria contextual`, incluida `repaso\Guia_S8_S9_Agentes_y_Memoria.pdf`): las 4 capas y dreaming. Esta fase no bloquea el corte S9+S10; deja el diseño listo para S11.*

**Por qué así (S9 completa):** la Fase 3 ya dejó la memoria de corto plazo funcionando; esta
fase la ordena en las 4 capas para que sea reutilizable y no un estado desechable. La regla
que la gobierna es la promoción con aprobación: nada pasa de “lección candidata” (dreaming)
a memoria permanente sin el OK del gate humano. Sin esa frontera, el sistema terminaría
“aprendiendo” errores del propio LLM y guardando precios internos en vistas de cliente.

- [ ] **Working** (ya hecho en Fase 3): estado por proyecto, reanudable con `thread_id` = proyecto.
  **Ciclo de vida por proyecto (esto es lo que “ambiente por proyecto” significa en la práctica):**
  cada proyecto vive en su propio espacio aislado (`thread_id` = proyecto, su JSON candidato,
  sus observaciones y su etapa). El analista entra y sale las veces que sea —cierra la sesión,
  vuelve mañana o dentro de un mes— y reingresa en exactamente el estado donde quedó, porque el
  estado de trabajo se persiste de forma continua (checkpointer), no solo al final.
  - **Mientras no se cierre:** todo lo guardado es *trabajo en curso* (borrador/candidato):
    extracciones, correcciones y decisiones parciales viven en working memory, editables,
    **sin** promoverse a memoria de largo plazo ni a entregable final.
  - **El cierre lo pide el humano “textualmente”** (un comando/botón “Cerrar proyecto”, no que el
    agente lo infiera de un comentario suelto): el sistema responde con un resumen-checklist —
    documentos y versiones congeladas, observaciones críticas abiertas, estado de G1/G2 — y
    **solo si el checklist pasa** (G2 aprobado, sin faltantes críticos abiertos) sella el proyecto:
    congela una *snapshot final inmutable* + paquete entregable, promueve a episódica/dreaming
    lo aprobado, y el proyecto pasa a `archivado`.
  - **Si el checklist no pasa**, el proyecto sigue abierto tal cual (el “cerrar” queda como
    intención registrada, no como hecho): decir “terminé” sin G2 no archiva nada por la puerta trasera.
  - **Reabrir un archivado** no muta la snapshot final: crea una *nueva revisión de trabajo* sobre
    ella, versionada. La foto cerrada nunca se reescribe en silencio.
  *(Concepto S9/S8: esto es exactamente la frontera working ↔ episódica con checkpointer por
  `thread_id`; y de S7: el cierre es un gate más, con condición verificable, no una frase libre.)*
- [ ] **Procedimental:** prompts por etapa/tipo en `config/prompts/` + reglas en `domain/` (versionados en git).
- [ ] **Semántica:** normas y plantilla por tipo — por ahora como documentos en `docs/`; Postgres/pgvector cuando el volumen lo pida.
- [ ] **Episódica:** namespace por (solución, zona, tipo de suelo) en `memory/`; históricos reales solo en `data/historical/` (local, ignorado).
- [ ] **Dreaming (ejercicio):** al cerrar el Proyecto A, escribe 3–5 lecciones candidatas
      (ej. «resumen ≠ certificado → observar», «SM en sierra: vigilar pasa #200») y márcalas
      *pendientes de aprobación G2*. Nada pasa a memoria permanente sin aprobación humana.
- [ ] Documenta en `docs/adr/` qué se guarda, dónde, retención y qué **no** se guarda (precios internos en vistas cliente, datos personales).

**Verificación:** puedes responder sin releer nada: ¿dónde quedamos?, ¿qué falta?, ¿qué corrigió el jefe?, ¿qué versión es?

**Autoevaluación S9:** ¿qué diferencia hay entre memoria de trabajo y memoria episódica, y qué condición humana exige pasar una lección de “candidata” a permanente?

### Cómo interactúa cada usuario — y cuánto cuesta usarlo

*(Conceptos S8 HITL/autonomía · S7 gates y revisión por excepción · S9 working memory por proyecto.
Esto diseña la interacción ahora; la interfaz web recién se construye en la Fase-producto, F5 del roadmap.
En el demo del curso, el “workspace” es la CLI/scripts + estos mismos pasos en archivos.)*

| Usuario | Interactúa así (puntual, por excepción) | Qué NO hace |
|---|---|---|
| **Prospector** | Sube el pedido por el sistema interno: entidad, solución pedida y documentos en su casilla (suelos / tráfico; y `estudio_canteras` cuando se le solicita). Recibe avisos de faltantes (incluido el informe de cantera) y el paquete final para sustentar. | No opera el agente ni ve costos internos. |
| **Analista (usuario principal)** | Abre su proyecto y ve etapa, checklist y pendientes. Confirma la clasificación dudosa, revisa la tabla extraída *con procedencia y confianza*, resuelve observaciones, sube el CSV de WinDepav cuando corre la tool manual, pide el cierre. Puede preguntar al copiloto (“¿por qué C-03 requiere cantera?”) — la respuesta cita el JSON y la página, no re-lee el PDF. | No copia datos a mano ni decide cálculos que corresponden a la tool. |
| **Jefe de ingeniería (G2)** | Recibe solo el paquete en estado de revisión: diffs contra la propuesta, discrepancias restantes y el checklist de cierre. Aprueba o corrige; su corrección es la señal que alimenta la memoria (Fase 7). | No revisa el trabajo interno página por página. |
| **Cliente/entidad** | No interactúa con el sistema. Recibe el paquete entregable ya sellado. | Nunca ve precios internos ni históricos. |

El patrón es **formularios + bandeja por proyecto + revisión de tablas**, con un chat copiloto
accesorio para explicar — nunca un chat libre del que dependa el cálculo: toda acción con efecto
(cerrar, promover memoria, entregar) es un botón/comando con gate, auditable en el estado del proyecto.

**Costo de uso (a 50 proyectos/mes, sin contar construirlo):**
- **Tokens de IA:** céntimos por proyecto si el contexto es el JSON validado y no el PDF —
  preguntas de seguimiento sobre ~9 KB de JSON cuestan milésimas de dólar; la extracción ya se
  presupuestó en 1.0.4 (≈ $0.56–$42.75/mes según cuánto venga escaneado y qué modelo produzca).
- **Infraestructura:** a este volumen, un servidor/VM chico o el equipo local basta; sin bases
  vectoriales ni clústeres hasta que el volumen o la concurrencia lo exijan de verdad.
- **Licencias de terceros:** WinDepav es gratuito; OptiPave ya es un costo existente de la empresa
  (no del agente); OCR local (Tesseract) es $0, OCR/visión en nube se paga por página.
- **El costo dominante no es el sistema: es construirlo** (semanas de desarrollo de workspace,
  permisos por rol, integración con el sistema interno y correo) y el tiempo humano de revisión
  por excepción, que es justo lo que se busca bajar de 1–1.5 días a horas de revisión.

## Fase 5 — Agente 03 · Goal-based (S10 tipo 3 + S6 planificación)

*Repaso S10 (carpeta `S10 Agentes reflexivos`): simular estados futuros hasta cumplir una meta. Aquí la meta la fija el método, no el LLM.*

**Por qué así (S10 tipo 3 + S6 planificación):** este es el primer tipo que *busca* en vez de
solo reaccionar: prueba un espesor de estabilización, la tool lo evalúa contra la meta (daño ≤ 1
o EE de diseño) y recién ahí decide si sube el espesor. La meta y la evaluación viven en la
tool/método porque son normalizadas (WinDepav en v1); si el LLM estimara los daños “a ojo”, la
búsqueda sería ficción. Por eso el bloqueante real de esta fase no es el prompt: es conseguir
resultados reales. *(La ruta AASHTO 93 / otros pavimentos queda diferida a F6.)*

Decisión previa (elige una ruta y regístrala en ADR):

- [ ] **Ruta WinDepav (v1):** el agente arma la hoja de corrida (anexo C); el analista corre
      WinDepav y exporta CSV; la tool `leer_resultados_windepav` lee ese CSV/manual.
- [ ] **Ruta AASHTO 93 (fase posterior F6):** cuando llegue el Excel con macros, replicar el
      método en `tools/aashto93.py` y validar contra históricos (mismos espesores).

- [ ] `agents/goal_based.py`: meta = daño ≤ 1 (fatiga y compresión) con el ESAL de diseño
      (373,823 en el Proyecto A) y el espesor/alternativa de estabilización; validar si el
      candidato es suelo propio estabilizado o reemplazo con cantera según el escenario de 1.3.
- [ ] Tool determinista de evaluación por espesor candidato; el agente itera 18 → 20 → 22 → 24 cm (ejemplo)
      **solo con resultados reales de la tool**, nunca con daños estimados por el LLM.
- [ ] `scripts/03_goal_based.py` con `--offline` usando la corrida real de 20 cm (daños 0.092 / 0.060).
- [ ] Guardar tabla de candidatos evaluados en `docs/runs/`.

**Verificación:** con la corrida real, 20 cm cumple (ambos daños ≤ 1); cada número citado viene de la tool/CSV.

**Autoevaluación S10-3:** ¿en qué se diferencia «planificar» de «elegir al azar»? ¿Dónde está simulada la meta?

## Fase 6 — Agente 04 · Utility-based (S10 tipo 4)

*Repaso S10 (carpeta `S10 Agentes reflexivos`): comparar opciones con función de utilidad y elegir la de mayor score.*

**Por qué así (S10 tipo 4):** hasta aquí cada agente respondía una pregunta (“¿cumple?”);
este responde “¿cuál conviene más?”. En v1 las alternativas son de estabilización: usar el
**suelo propio** (cuando cumple reúso) vs. **reemplazar con material de cantera** (cuando
cumple), con costo por m², acarreo, mantenimiento y vida útil. Para eso necesita una función
de utilidad explícita fuera del LLM: si el score lo inventara el modelo, la comparativa no sería
auditable. Por eso los costos supuestos se marcan como supuestos y el script se niega a decidir
sin ellos — la limitación clásica de este tipo es una función de utilidad mal definida, no un
prompt débil. *(La comparativa con concreto/asfalto/adoquinado queda para F6.)*

- [ ] **Decisión de costos (bloqueante):** fuente interna de precio/m², acarreo/mantenimiento y
      vida útil para estabilización con suelo propio vs cantera, **o** autorización expresa de
      supuestos marcados como tales en el código/docs.
- [ ] Ojo tráfico: en v1 el ESAL de diseño (373,823) es el del estudio para flexible/semirrígido
      y aplica a WinDepav; si más adelante comparas con concreto, recalcula los EE (no los copies).
- [ ] `tools/costos.py`: costo por m² + mantenimiento × vida útil por alternativa de estabilización
      (suelo propio vs cantera). Supuestos visibles y editables, jamás ocultos en el prompt.
- [ ] `agents/utility_based.py`: tool `evaluar_alternativa()` con score ponderado; el prompt exige
      comparar **todas** las alternativas válidas del escenario antes de decidir. Manda el precio/m²;
      el argumento de la cantera es vida útil/acarreo frente al reúso.
- [ ] `scripts/04_utility.py` + salida comparativa en `docs/runs/` (tabla con costo inicial y costo de ciclo de vida).

**Verificación:** cambiando un costo supuesto, el ranking cambia de forma explicable; sin costos, el script se niega a decidir.

**Autoevaluación S10-4:** ¿qué pasa si tu función de utilidad está mal definida? (Es la gran limitación de este tipo.)

## Fase 7 — Agente 05 · Learning (S10 tipo 5 + S9 episódica/dreaming)

*Repaso S10 (carpeta `S10 Agentes reflexivos`) y S9 (carpeta `S9 Agentes con memoria contextual`): el crítico observa el resultado y entrega feedback (recompensa/penalidad); el agente actualiza su política.*

**Por qué así (S10 tipo 5 + S9 episódica/dreaming):** es el único tipo que cambia su conducta
con el tiempo, y el cambio lo provoca una señal externa: la corrección del jefe en G2. Por
eso el crítico no es otro LLM opinando, sino el humano responsable, y el feedback se guarda
en memoria episódica consultable por (solución, zona, suelo) en vez de quedar en el chat.
Sin ese store persistente, “aprender de correcciones” sería solo una frase del prompt.

- [ ] `memory/episodic.py` + store local JSON (patrón `05_learning_store.json` del repo de clase):
      cada caso guarda inputs, propuesta y corrección, por (solución, zona, suelo).
- [ ] `agents/learning.py`: tools `leer_lecciones`, `registrar_correccion_jefe` (feedback G2 = señal),
      `sugerir_ajuste`. El «crítico» es el jefe de ingeniería, no el LLM. Aprende de correcciones
      de estabilización: excepciones de reúso con suelo propio aprobadas por el especialista,
      selección de cantera, criterios AASHTO y dosificación.
- [ ] Empezar con correcciones **simuladas y marcadas como tales**; reemplazar por reales de históricos cuando estén en `data/historical/`.
- [ ] `scripts/05_learning.py`: procesar N correcciones y mostrar qué sugerencia cambia para un caso nuevo similar.
- [ ] Conectar con Fase 4: lo aprobado alimenta dreaming; lo corregido baja el score de esa rama.

**Verificación:** un caso repetido tras aprender recibe una sugerencia distinta y justificada por el store, no por memoria del chat.

**Autoevaluación S10-5:** ¿quién da la recompensa? ¿Qué datos necesita para aprender de verdad?

## Fase 8 — Evaluación (S4): que el proyecto se pueda defender con números

*Repaso S4 (carpeta `S4 Evaluación de modelos LLM`): sin golden set no hay mejora demostrable. Los históricos son internos: métricas al grupo, datos nunca.*

**Por qué así (S4 evaluación):** los tests de la Fase 1 verifican *lógica* (¿la regla está bien
escrita?); la evaluación verifica *desempeño* contra casos reales ya resueltos (¿el sistema
acierta en proyectos que no inventé para el demo?). Por eso el golden set vive local en
`data/historical/`: se comparte el número (exactitud, recall), nunca el dato interno.
Reportar el valor medido aunque no alcance la meta es justamente lo que hace defendible el proyecto.

- [ ] `evaluation/golden_set/`: casos resueltos de estabilización de suelos (fuente: Proyecto A y
      históricos en `data/historical/`, local).
- [ ] `evaluation/metrics.py`: exactitud por campo (calicatas/tráfico/canteras), recall de faltantes
      e inconsistencias, acierto de escenario de estabilización (3 situaciones), tiempo de ciclo y
      retrabajo. *(La igualdad Python AASHTO 93 vs. Excel se mide en F6, otros pavimentos.)*
- [ ] `scripts/eval.py`: corre el golden set offline y escribe un resumen en `docs/runs/eval_*.md`.
- [ ] Metas del Profile Card como umbrales, no como promesa: ≥ 95 % exactitud, ≥ 90 % recall,
      revisión < 0.5 día, 0 entregas sin G2. Reporta el valor medido aunque no llegue.

**Verificación:** el eval corre sin API con los datos del Proyecto A y produce la tabla de discrepancias esperada (6), 17/17 calicatas, 3/3 canteras y el escenario `requiere_cantera_en_estudio` (situación 2).

**Autoevaluación S4:** ¿por qué el golden set vive en `data/historical/` (local) y al grupo solo se le reportan las métricas? ¿Qué mide exactitud por campo y qué mide recall?

## Fase 9 — Colaboración (S11): la mixta como dos módulos que se hablan

*Repaso S11 (carpeta `S11 Agentes que cooperan`): cuándo cooperar de verdad (roles naturales) vs. simplificar. Candidato real: A2A.*

**Por qué así (S11 colaboración):** no toda tarea necesita varios agentes; cooperar suma
complejidad y solo se justifica cuando hay roles naturales que se necesitan mutuamente.
En AADP ese caso real es la solución mixta: el módulo de pavimento no puede cerrar su diseño
sin que el de mejoramiento le diga cómo levantar el suelo débil. Por eso el handoff se diseña
como contrato explícito por archivos (y luego, si aplica, Agent Cards A2A), en vez de compartir
estado en memoria entre módulos: un contrato se puede probar, versionar y fallar de forma visible.

- [ ] Escribe el análisis: ¿por qué la solución mixta **sí** es colaboración?
      (el módulo de pavimento necesita «cómo levanto este suelo» del módulo de mejoramiento;
      en v1 se construye el módulo de estabilización y el de pavimento queda como socio de S11).
- [ ] Contrato por archivos (primera versión, sin red): JSON versionado que el módulo de
      mejoramiento le entrega al de pavimento (calicatas débiles, escenario de reúso/cantera,
      mejora aplicada, CBR resultante, procedencia).
- [ ] Esquema A2A en `docs/`: Agent Card conceptual de cada módulo (nombre, skills, endpoint futuro)
      y qué se necesitaría para pasar de archivos a A2A de verdad.
- [ ] Demo mínima: un script orquestador que encadena 01 → 02 → (03 si existe) leyendo/escribiendo esos JSON.
- [ ] Confirma fecha y formato de la tarea S11 en Classroom antes de cerrar esta fase.

**Verificación:** el handoff por archivos funciona sin compartir estado en memoria entre módulos.

**Autoevaluación S11:** ¿por qué la solución mixta sí justifica cooperación entre módulos y por qué el contrato por archivos es preferible a compartir estado en memoria?

## Cierre de cada hito (hábito, todas las fases)

- [ ] `pytest` en verde y corridas guardadas en `docs/runs/`.
- [ ] Commit con mensaje que diga qué fase cierra y qué evidencia deja.
- [ ] Si hay entregable documental: exportarlo a `G:` (R6) y actualizar el bloque «ESTADO VIGENTE»
      de `CONTEXTO_PROPUESTA_AGENTE_ESTABILIZACION.md`.
- [ ] Checklist §2 de `CONTEXTO_GENERAL.md` antes de copiar algo a `G:` (sin `.env`, sin venv, sin históricos).

---

## Repaso exprés (10 minutos por clase, con autoevaluación)

| Sesión | Idea en una línea | Pregúntate |
|---|---|---|
| S4 | Sin golden set no sabes si mejoraste | ¿Cuál es mi golden set y mi métrica? |
| S5 | El prompt pide; el contrato valida | ¿Mi salida es JSON con procedencia o texto suelto? |
| S6 | ReAct: decidir → tool → observar | ¿El LLM está calculando algo que debería hacer una tool? |
| S7 | Workflow por defecto; agente solo donde hay criterio | ¿Este paso es fijo (workflow) o requiere juicio (agente)? |
| S8 | Loop + tools + estado + HITL | ¿Dónde están mis gates G1/G2 en el flujo? |
| S9 | Memoria ≠ historial: working/semántica/episódica/procedimental | ¿Qué se guarda, dónde, cuánto tiempo y para qué? |
| S10 | 5 tipos: regla → estado → meta → utilidad → aprendizaje | ¿Qué tipo es cada componente mío y qué le falta? |
| S11 | Cooperar cuando hay roles naturales; A2A si aplica | ¿Mi handoff es contrato explícito o estado compartido implícito? |

## Errores frecuentes (revisar antes de entregar)

- [ ] Reglas de negocio metidas en el prompt en vez de en `domain/`.
- [ ] El LLM «calcula» CBR, EE, daños o espesores sin pasar por una tool.
- [ ] Copiar al repo datos que el anexo no trae (progresivas/coordenadas inventadas).
- [ ] Ejecutar todo solo con LLM: sin modo offline ni tests, cualquier cambio rompe en silencio.
- [ ] Dejar `.env`, `.venv/` o históricos en `G:` (ver `CONTEXTO_GENERAL.md` §2).
- [ ] Crear 03–05 con datos inventados (curvas de daño o costos) en vez de marcar el insumo faltante.
- [ ] Olvidar que los EE del estudio son para flexible/semirrígido y deben recalcularse para concreto (tema de F6, otros pavimentos).
- [ ] Tratar `memoria_calculo`/`presupuesto` como entradas del prospector, o reclamar que la cantera Sinchao “no existe” cuando solo está el resumen de la memoria pág. 8 sin informe formal adjunto.
- [ ] Escribir reglas de reúso/cantera solo en el prompt en vez de en `domain/rules.py` con constantes y tests.

## Registro de avance (rellena a mano)

| Fase | Estado | Evidencia (ruta) | Fecha |
|---|---|---|---|
| 0 Setup D: | [x] | `git log` (`277ebaa`, `0743f15`) | 15/12/2026 |
| Docs foco v1 (estabilización, canteras) | [x] | docs + `data/processed/proyecto_a.json` con `canteras[]` | 16/12/2026 |
| 1.7.A Índice locator (modelo barato) | [ ] | `data/processed/indice_proyecto_a.json` (golden G1) + validación en `docs/runs/` | |
| 1.7.B Extracción de rangos seleccionados | [ ] | `data/raw/proyecto_a_extraido.json` + diff/G1 | |
| 1 Dominio | [ ] | `pytest -q` en verde | |
| 2 Simple reflex (01) | [ ] | `docs/runs/01_*.txt` | |
| 3 Model-based (02) | [ ] | `docs/runs/02_*.txt` | |
| 4 Memoria | [ ] | ADR + lecciones dreaming | |
| 5 Goal-based (03) | [ ] | `docs/runs/` tabla de espesores | |
| 6 Utility (04) | [ ] | `docs/runs/` comparativa | |
| 7 Learning (05) | [ ] | store episódico + demo | |
| 8 Evaluación | [ ] | `docs/runs/eval_*.md` | |
| 9 Colaboración S11 | [ ] | esquema en `docs/` | |
| Hito S9+S10 (entrega 12/12/2026) | [ ] | Profile Card en G: + scripts 01–02 | |

---

*Referencias de clase: repo `alzamoralabs/agents26_m4s10` (un script por tipo de agente,
LangChain `create_agent`); IBM, tipos de agentes de IA. Datos: anexos A–D de
`Contexto_caso_AADP.pdf` (carpeta compartida en G:). Reglas de workspace: `CONTEXTO_GENERAL.md`.*
