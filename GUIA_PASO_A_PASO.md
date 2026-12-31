# Guía paso a paso — AADP

Pasos ejecutables, con su verificación y la clase que se aplica en cada uno. El estado, las
decisiones y el orden de trabajo están en `CONTEXTO_GENERAL.md` (§2 a §4); los esquemas, en
`docs/02_contrato_datos.md`.

## Cómo usarla

- Un paso = escribir un archivo → verificarlo → recién avanzar. Marcar `- [x]` al cerrar.
- Cada fase trae **Repaso** (qué clase aplica), **Por qué así** (qué se rompe si se hace
  distinto) y **Autoevaluación**. Si no puedes responderla, el paso no está cerrado.
- Tú escribes los `.py`. La guía dice qué debe contener cada uno y cómo comprobarlo.
- Commit solo en hitos verificados.
- Terminal: abrir `D:\utec_agentes_ia\aadp` en VS Code y activar el entorno con
  `.\.venv\Scripts\Activate.ps1`. Debe verse `(.venv)` en el prompt.

## Mapa: clase → proyecto → evidencia

| Sesión | Concepto central | Dónde se aplica | Evidencia |
|---|---|---|---|
| S4 Evaluación | Golden set y métricas | Fases 1.0, 1.7.A y 8 | Exactitud, recall |
| S5 Prompts funcionales | Salida estructurada, contrato | Fases 1.0, 1.1, 1.7 y 5B | JSON validado con procedencia |
| S6 Razonamiento | ReAct: pensar → actuar → observar | Fases 2 a 6 | Traza de tools en `docs/runs/` |
| S7 Modularización | Workflow o agente, gates | Fases 1, 1.7 y 5B | G1 y G2 en el flujo; memoria y presupuesto |
| **S8 Arquitectura** | Profile Card → system prompt, dimensiones, guardrails, HITL | Fases 2 y 3 | Profile Card (tareas S9 y S10) |
| **S9 Memoria** | Contexto, prompt por variables, corto y largo plazo, dreaming | Fases 3, 4 y 7 | Profile Card con memoria (tarea S9) |
| **S10 Reflexivos** | Cinco tipos de agente | Fases 2, 3, 5, 6 y 7 | Scripts 01–05 (tarea S10) |
| **S11 Cooperación** | Archivos, reporte markdown, A2A | Fase 9 | Documento + demo (tarea S11) |

El detalle de cómo se aplica S8–S11 está en `docs/01_arquitectura.md`.

## Ruta mínima para entregar S9, S10 y S11

Las tres tareas están pendientes. Esta ruta usa el golden `data/processed/proyecto_a.json`, por
lo que **no necesita la extracción (1.7)** ni WinDepav.

| # | Paso | Fase | Cierra |
|---|---|---|---|
| 1 | Confirmar en Classroom si aceptan entregas tardías y el formato | — | — |
| 2 | Modelos, loader, reglas, ESAL, discrepancias y tests | 1.1–1.6 | Base de S10 |
| 3 | Agente 01 con corrida guardada | 2 | S10 |
| 4 | Agente 02 con estado, checkpointer y corrida guardada | 3 | S9 y S10 |
| 5 | Preparar la entrega de la Profile Card (contenido ya alineado a la v1 en `01_ProfileCard_AADP.md` de G:) | — | **S9**: tarjeta como imagen. **S10**: tarjeta + código |
| 6 | Documento de colaboración | 9, pasos 1–3 | **S11** |

- Para S10 el profesor acepta PDF o Google Doc y no pide repositorio: el documento lleva la
  tarjeta, el código de 01 y 02 y una corrida de cada uno.
- 03, 04 y 05 suman a S10 si hay tiempo. No se simulan con datos inventados: si falta el insumo,
  se declara.

---

## Fase 0 — Entorno (S8) · Hecha

Repositorio, `.venv`, `.env` ignorado y primer commit. Para recrear el entorno, ver `README.md`.

- `python -m pip install -e .` instala el paquete propio `aadp`; sin eso falla con
  `ModuleNotFoundError: aadp`.
- Antes de cada commit: `git status --short` no debe mostrar `.env`, `.venv/` ni `data/raw/`.

**Autoevaluación S8:** ¿por qué `.venv` y `.env` no se versionan y cómo lo compruebas?

## Fase 1.0 — Diseño de la extracción (S4, S5, S9) · Hecho

Primero se diseñó el contrato y la salida dorada; después se escribe el código. Resultado:

| Decisión | Dónde quedó |
|---|---|
| Fuentes y su rol (`input/` datos, `output/` referencia) | `CONTEXTO_GENERAL.md` §2 |
| Inventario de entradas | Manifiesto de la ingesta (Fase 1.7.0) |
| Esquema JSON | `docs/02_contrato_datos.md` |
| Salida dorada | `data/processed/proyecto_a.json` |
| Método: dos pasadas, locator barato y extractor fuerte | Fase 1.7 |

- **Contexto (S9):** el PDF completo nunca llega al modelo fuerte; el índice elige las páginas.
- **Evaluación (S4):** el dorado se declara antes de extraer. Sin él, cualquier salida parece
  correcta.
- **Errores de lectura:** se asumen. La defensa es confianza por registro → validadores → resumen
  contra certificado → diff contra el dorado → G1. Una lectura dudosa se observa, no se redondea
  a un valor creíble.
- **Evidencia:** aguas abajo solo viaja el JSON con procedencia; el PDF, su hash, el manifiesto y
  el candidato se conservan.

- [ ] Pendiente: registrar en `docs/adr/` la decisión de dos pasadas.

**Autoevaluación S4/S5:** ¿por qué se declara el dorado antes de construir el extractor?

---

## Fase 1 — Núcleo determinista, sin LLM (S5 contratos + S7/S8 tools) · Paso a paso

*Repaso S5 (carpeta `S5 Ingeniería de prompts funcionales`): contrato de datos (anexo D).
Repaso S7 (carpeta `S7 Modularización de prompts en agentes`): lo que es regla va en código determinista.*
*Objetivo: que las reglas del Proyecto A funcionen y se prueben sin gastar ni un token.*
*No necesita la extracción: trabaja sobre `proyecto_a.json`. A su vez, 1.7.B necesita 1.1 y 1.2 para cerrar.*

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
- **1.3b ESAL en Python:** el valor de diseño es el del estudio, pero el recálculo detecta un
  estudio mal hecho. Si no se comparan, un error de tráfico llega intacto al espesor.
- **1.4 discrepancias comparando documentos entre sí:** ninguna discrepancia vive dentro de
  un solo archivo (“32 vs 51”, APU 15 cm vs resumen 20 cm, E 633 vs 857.6). Detectarlas exige
  comparar fuentes: por eso es una función aparte y no un `print` suelto en el loader.
- **1.5 tests antes que agentes (S4 en miniatura):** los tests son tu golden set mínimo del
  Proyecto A. Fijan los números esperados (15 aptas, C-03/C-05 requieren cantera, Sinchao apta,
  3 + 3 discrepancias, escenario y decisión) para que la Fase 2 (donde entra un LLM impredecible)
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
      `Calicata` (calicata, capa [`subrasante` | `capa_rodadura`, default `subrasante`], muestra/estrato opcionales, ll, ip, pasa_200, sucs, aashto, mds, och, cbr_95, provenance) →
      `Cantera` (registro de muestra de cantera: cantera, muestra, ll, ip, pasa_200, sucs, aashto, mds, och, cbr_95, `cbr_100` opcional, provenance; `sucs` puede ser `None`) →
      `Observacion` (calicata/muestra o tipo, detalle) →
      `Discrepancia` (tipo, severidad, detalle) →
      `Documento` y `Proyecto` (cabecera `proyecto`, `caso_id`, `solucion_pedida`… + bloques del JSON: documentos, calicatas, canteras [opcional, default lista vacía], trafico, windepav) →
      `Trafico` y `ResultadoEsal` (campos en el contrato; `imda[]`, `tasas` y `censo_cargas` opcionales, porque el golden A aún no los trae) →
      `Decision` (decision, motivo) y, si quieres tiparlo, `Escenario` (los 4 valores de la regla: las 3 situaciones + 1b `reutiliza_material_existente_capa`).
      *Decisión tuya (se registra en 1.6):* Pydantic (`BaseModel`) o `@dataclass`. Lo importante:
      un campo clave ausente debe notarse (None o error al validar), nunca inventarse solo.
      Nota: `progresiva`, coordenadas o profundidad **no** vienen en `proyecto_a.json` (mira las
      claves reales en 1.2); si las agregas al modelo, decláralas opcionales con `None` por defecto.
      En `calicatas[]` el golden trae `capa: "subrasante"` en los 17 registros (en B/C puede haber
      `capa: "capa_rodadura"` y varios `estrato`); la identidad es `(capa, calicata, muestra, estrato)`.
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
      (en canteras `sucs` puede ser `None`); si `trafico.esal` no es `null`, la suma de `trafico.detalle[].ee` coincide con él
      (373823; un estudio sin sección de EE es válido) — y 4) si algo no cuadra, lanza un error con mensaje claro (qué campo,
      qué calicata/muestra), nunca un `None` silencioso.
- [ ] **Verificación parcial (sin test todavía):** crea una comprobación rápida en terminal:
  ```powershell
  python -c "from aadp.io.loader import load_proyecto; p=load_proyecto('data/processed/proyecto_a.json'); print(len(p.calicatas), p.calicatas[0].calicata, p.calicatas[0].cbr_95, len(p.canteras), p.canteras[0].muestra)"
  ```
  **Qué debes ver:** `17 C-03 5.73 9 C-01`. Errores típicos aquí: `ModuleNotFoundError: aadp` →
  olvidaste `pip install -e .` (Fase 0.2) o no tienes `(.venv)` activo en esta terminal.
- [ ] Commit de hito intermedio (opcional pero recomendado): `git add src/aadp/domain/models.py src/aadp/io/loader.py`
      + commit `"F1.1-2: modelos y loader del Proyecto A"`.

### 1.3 Crear `src/aadp/domain/rules.py` (CBR, reúso, cantera y escenario)

- [ ] New File `rules.py` en `domain/`. Funciones deterministas, en este orden. Lógica que debes implementar tú:
  - `clasificar_calicata(calicata)`: revisa campos críticos; si falta alguno → clase `observacion`
    + acción `pedir_dato` (no asumas el dato). Si `cbr_95 >= 6.0` → clase `apta`
    (suelo propio sirve, no requiere mejoramiento). Si `cbr_95 < 6.0` → clase
    `requiere_mejoramiento` (motivo con el número real, ej. `CBR95=5.73 < 6.0`).
    No fijes “2 % cemento / CBR 10 %” como verdad automática: la dosificación se confirma en laboratorio.
  - `evaluar_reuso_suelo_propio(calicata)`: para registros con `capa == "subrasante"`, solo
    tiene sentido si la anterior dijo `requiere_mejoramiento`. Si `ip < 20.0` **y** `pasa_200 < 35.0`
    **y** la clasificación AASHTO es aceptable → `apto_reuso` (mejorable con su propio suelo). Si
    falla algo → `requiere_cantera`, citando los valores reales y qué criterio falló
    (ej. `IP=23.22 >= 20.0; pasa_200=69.2 >= 35.0`). La lista de grupos AASHTO aceptados va en una
    constante con nombre (`GRUPOS_AASHTO_APTOS`) y se confirma con el especialista; deja explícito
    qué grupos observas en el Proyecto A (C-03 A-6(7), C-05 A-2-4(0), cantera Sinchao A-1-b(0)).
  - `evaluar_reuso_capa_rodadura(registro)`: para registros con `capa == "capa_rodadura"`
    (material existente de la superficie de la vía), evalúa los **mismos** criterios de reúso
    (`ip < 20.0`, `pasa_200 < 35.0`, AASHTO aceptable); el CBR alto suma, no reemplaza los
    criterios. Devuelve `reutilizable` / `no_reutilizable` + motivo con valores reales. Si alguna
    muestra cumple y la subrasante no cumple reúso → situación 1b (aprueba el especialista; si la
    memoria contradice al EMS, se registra discrepancia para G1/G2).
  - `evaluar_cantera(cantera)`: evalúa cada muestra de cantera con los mismos criterios
    (`ip < 20.0`, `pasa_200 < 35.0`, AASHTO aceptable) y CBR suficiente (confirma con el especialista
    si se exige `cbr_95 >= 6.0`); devuelve `apta` / `no_apta` + motivo con valores reales.
  - `determinar_escenario(proyecto)`: recorre calicatas (subrasante y `capa_rodadura`) y canteras y
    devuelve uno de los **4** valores:
    `mejorable_suelo_propio` (ninguna calicata de subrasante requiere cantera) ·
    `reutiliza_material_existente_capa` (situación 1b: alguna de subrasante requiere cantera, pero
    hay al menos una muestra `capa_rodadura` reutilizable; aprueba el especialista) ·
    `requiere_cantera_en_estudio` (alguna requiere cantera y hay datos de cantera en los estudios
    de entrada y una muestra apta) ·
    `requiere_cantera_sin_estudio` (alguna requiere cantera y no hay datos de cantera; si hay datos
    pero ninguna muestra cumple, devuelve este escenario con observación “cantera no apta / buscar
    otra o pedir dato”).
  - `decidir_expediente(proyecto, revisado)`: prioridad `pedir_dato` (falta un dato crítico o el
    escenario es `requiere_cantera_sin_estudio` → solicitar `estudio_canteras`/dato al prospector)
    > `resolver_discrepancias` (discrepancias abiertas) > `paso_a_diseno`.
- [ ] Umbrales como constantes con nombre al inicio del archivo (`UMBRAL_CBR = 6.0`,
      `UMBRAL_IP = 20.0`, `UMBRAL_PASA_200 = 35.0`, `GRUPOS_AASHTO_APTOS`, etc.):
      jamás números sueltos escondidos dentro de un `if` tres líneas después.
- [ ] **Verificación parcial:** aún sin test formal, pídele a Python la clasificación y reúso de C-03,
      C-05 y C-07 en una línea (como en 1.2) y confirma a ojo: C-03 y C-05 → `requiere_mejoramiento`
      y `requiere_cantera`; C-07 → `apta`; Sinchao C-01 → cantera `apta`; escenario del Proyecto A →
      `requiere_cantera_en_estudio`; decisión → `resolver_discrepancias`.

### 1.3b Crear `src/aadp/domain/esal.py` (estudio + contraste)

- [ ] `calcular_fvp(ejes, modo)`: suma por eje según la tabla de `docs/casos/caso_02_esal.md` §2.
      Pick Up se redondea a 4 decimales.
- [ ] `calcular_esal(imda, tasas, modo, n=10, fd_fc=0.5, fp=1.0, censo=None)`: devuelve total y
      desglose por vehículo, con los supuestos usados. `Fp` es parámetro porque el estudio puede
      traer el suyo.
- [ ] `resolver_esal(trafico)`: aplica la tabla «Qué valor se usa en el diseño» del contrato.
      **Nunca reemplaza en silencio el ESAL del estudio**; la diferencia es una observación.
- [ ] **Verificación parcial:** IMDA 26/23/4, tasas 0.0012 y 0.0148 → `228586.24`. Si sale otro
      número, la tabla de errores de `caso_02_esal.md` §4 dice qué se usó mal.

### 1.4 Crear `src/aadp/domain/discrepancies.py` (comparar documentos entre sí)

- [ ] New File `discrepancies.py` en `domain/`, con dos funciones que devuelven una lista:
      `discrepancias_estudios(proyecto)` (1–3, antes de diseñar) y
      `discrepancias_entregables(proyecto)` (4–6, antes de G2). Por qué dos: en un proyecto nuevo la
      memoria y el presupuesto todavía no existen cuando se validan los estudios.
      Las de estudios corren **antes** de las reglas de 1.3: el analista elige el valor válido en G1
      y las reglas usan los datos saneados. Agrega `resolver_discrepancia(...)`, que guarda valor
      elegido, motivo, rol y fecha sin borrar los valores originales.
      Las claves exactas están en `data/processed/proyecto_a.json`:
  1) `documentos.estudio_suelos`: `frase_declarada` ("treinta y dos (51)") vs `calicatas_en_texto` (32) vs `calicatas_declaradas` (51);
  2) `documentos.estudio_suelos.ubicacion_mencionada` (reservorio en otra provincia/región) vs la ubicación del proyecto;
  3) `documentos.estudio_suelos.calicatas_con_datos` (17) vs `calicatas_declaradas` (51);
  4) y 5) cada elemento de `documentos.presupuesto.hojas_apu[]` (2 hojas) vs `hoja_resumen`:
     espesor 15/17 vs 20 cm, cemento GU vs MH, equipo motoniveladora vs recicladora, aditivo líquido vs `null`;
  6) `windepav.entrada.E_subrasante` (633) vs `windepav.resultados.E_subrasante_mostrada` (857.6).
      Cada hallazgo = un `Discrepancia(tipo, severidad, detalle)` con los dos valores comparados en el detalle.
      (Los puntos 4 y 5 son dos hojas distintas, por eso cuentan como dos: 3 + 3 = 6.)
- [ ] **Observación adicional (no es una de las 6 discrepancias):** `documentos.estudio_canteras`
      tiene `adjunto: true` (informe formal en `input/`, 18 pág.; Tabla 03 de la memoria = contraste
      de Sinchao). Registra como observación las inconsistencias internas del estudio de canteras
      (conclusión pág. 13 con CBR 100 % como requisito; La Samaná 27.64/27.60 no cuadra con la tabla
      de pág. 10) y que la memoria solo use Sinchao habiendo 3 canteras; no las sumes al conteo de 6.
- [ ] **Verificación parcial:** imprime la lista en una línea de terminal; debes contar 3 y 3, y leer ambos valores de cada par.

### 1.5 Tests: `test_rules.py`, `test_esal.py` y `test_discrepancies.py` (tu red de seguridad)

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
| Cantera Sinchao (3 muestras) | `apta`: IP 6.16/5.87/6.20 < 20; pasa 200 7.48/9.26/8.21 < 35; AASHTO A-1-b(0); CBR95 44.00/47.02/40.40 |
| Canteras del `estudio_canteras` | 9 muestras de 3 canteras × 3; Sinchao 3/3 coincide con la Tabla 03 de la memoria (contraste); La Samaná C-01 es A-2-4(0) (aptitud según lista AASHTO a confirmar) |
| Datos faltantes en las 17 | 0 |
| Discrepancias de estudios | 3 (conteo «treinta y dos (51)», texto reservorio, 17 vs 51) |
| Discrepancias de entregables | 3 (2 hojas APU ajenas 15/17 cm cemento GU, WinDepav E 633 vs 857.6) |
| Escenario Proyecto A | `requiere_cantera_en_estudio` (situación 2; `estudio_canteras` en `input/`, págs. 9–12; la memoria usa Sinchao) |
| Reúso de capa de rodadura (sintético) | muestra `capa: "capa_rodadura"` con IP < 20, pasa 200 < 35 y AASHTO apto, con subrasante que no cumple → escenario `reutiliza_material_existente_capa` (situación 1b; aprueba el especialista) |
| Observación documental | Inconsistencias internas del estudio de canteras (conclusión pág. 13: CBR 100 % como requisito; La Samaná 27.64/27.60 no cuadra con la tabla) y 2 canteras no usadas por la memoria (no suma a las 6) |
| ESAL Proyecto B (IMDA 26/23/4; 0.12 % y 1.48 %) | 228,586.24; desglose 806.25 / 202,140.98 / 25,639.02 |
| ESAL Proyecto A | `esal_diseno` 373,823, origen `estudio`; sin `imda[]` en el golden → observación «no se pudo contrastar» |
| ESAL del estudio distinto al recálculo (sintético) | se mantiene el del estudio + observación con la diferencia |
| Sin ESAL y sin IMDA (sintético) | `esal_diseno` `null` + `pedir_dato` |
| Decisión de expediente | `resolver_discrepancias` (no pasa a diseño mientras estén abiertas) |

- [ ] Agrega **casos sintéticos** en `tests/test_rules.py` para cubrir las casuísticas de suelos:
      calicata CBR < 6 con IP 15 y pasa 200 25 y AASHTO apto → `mejorable_suelo_propio`;
      proyecto con esa calicata → escenario `mejorable_suelo_propio`;
      calicata con `capa: "capa_rodadura"` que cumple reúso + subrasante que no cumple →
      escenario `reutiliza_material_existente_capa` (situación 1b);
      proyecto con C-03 y `canteras: []` → escenario `requiere_cantera_sin_estudio` y decisión `pedir_dato`;
      cantera con IP ≥ 20 o pasa 200 ≥ 35 → `no_apta`; dato crítico faltante → `observacion` + `pedir_dato`.

### 1.6 Cerrar la fase (ADR + commit de hito)

- [ ] En `docs/adr/` crea tu primer ADR (un `.md` corto): título, contexto (qué debías decidir),
      decisión (Pydantic o dataclasses), consecuencias (qué ganas/pierdes). Es tu primera decisión registrada.
- [ ] Corre la suite completa **sin clave de API** (desactiva `.env` renombrándolo momentáneamente si quieres probar de verdad):
  ```powershell
  python -m pytest -q
  ```
  **Verificación:** todo en verde **sin API key**. Si esto falla, no sigas a agentes: la Fase 2 se apoya en que esto ya funciona.
- [ ] Commit de cierre: `git add src/aadp tests docs/adr` + `git commit -m "F1: dominio determinista OK (sin LLM)"`.

## Fase 1.7 — Extracción: workflow con tools LLM (S5, S6, S7)

```text
1.7.0 ingesta → 1.7.A índice → [G1] → 1.7.B extracción → 1.7.C Tabla 01 → [G1]
```

**Por qué así:** los pasos son fijos y auditables, así que es un **workflow**, no un agente (S7).
El código hace lo mecánico (hash, páginas, recorte, validación, diff); el LLM solo interpreta
páginas; el humano decide lo dudoso. Lo agéntico del proyecto son los agentes 01–05, que consumen
el JSON validado.

- 1.7.0 y 1.7.A no dependen del núcleo. 1.7.B sí: cierra con los modelos y el loader (1.1–1.2).
- El candidato nunca se escribe sobre el dorado. Se promueve solo tras G1.
- Variante posible, a decidir en un ADR: dar las mismas tools a `create_agent` para que el modelo
  elija qué páginas releer, con tope de iteraciones y sin saltarse la validación.
- Costo orientativo a 50 proyectos al mes: de menos de 1 a unos 43 dólares, según cuánto venga
  escaneado y qué modelo se use. Medir con una muestra antes de fijarlo.

### 1.7.0 — Paso 0: ingesta del analista y verificación

*Repaso S7 (gates): es el primer control del workflow. Repaso S8 y S9: el manifiesto es un artefacto
auditable y el mapa de lo que verá el modelo.*

**Por qué así:** en la v1 el analista elige los documentos y los sube por casilla; es quien mejor
sabe cuál es la versión correcta. Python solo comprueba que estén, que se puedan leer y que no sea
el mismo archivo en dos casillas. Descomprimir `.rar`, convertir `.docx`, detectar duplicados entre
archivos y clasificar queda para la **v2**, cuando el sistema se conecte a la fuente. El esquema
del manifiesto ya contempla esos casos (`docs/02_contrato_datos.md`, §Entradas del caso e ingesta).

- [ ] **Paso 0.1 — Subir los PDF del Proyecto A.** Copia los tres PDF de `casos/caso_01/input/` a
  `data/raw/caso_01/` (al 22/12/2026 están sueltos en `data/raw/`). No copies `output/`.
- [ ] **Paso 0.2 — Escribir `scripts/00_ingesta_entradas.py`** (sin API). CLI propuesto:
  ```powershell
  python scripts/00_ingesta_entradas.py --caso-id caso_01 --proyecto "Proyecto A" `
    --suelos "<ruta.pdf>" --trafico "<ruta.pdf>" --canteras "<ruta.pdf>"
  ```
  Debe hacer las cinco verificaciones del contrato y escribir
  `docs/runs/<caso_id>_manifiesto_entradas.json` (UTF-8, `ensure_ascii=False`). `--canteras` es
  opcional.
- [ ] **Paso 0.3 — Correr y revisar.** Esperado en `caso_01`: E01 suelos 47 pág., E02 tráfico
  83 pág., E03 canteras 18 pág.; los tres `principal` e `inline`; `faltantes: []`;
  `bloques_a_buscar`: suelos `[calicatas_resumen, calicatas_anexo, canteras]`, tráfico
  `[trafico_imda_tasas, trafico_ee]`, canteras `[canteras]`.
- [ ] **Paso 0.4 — Probar los rechazos:** sin `--trafico` → `pedir_dato`; un `.docx` → rechazado con
  motivo; el mismo PDF en dos casillas → rechazado.

**Para los Proyectos B y C** el analista prepara los PDF a mano:
- **B:** sube el EMS de 158 pág. (32 MB, va por Files API), no el escaneo de 866 MB.
- **C:** descomprime el `.rar`, sube el EMS de 216 pág. (25 MB, Files API) y exporta a PDF el estudio
  de tráfico `.docx`. Comprobar que la imagen con el ESAL se vea en el PDF.

**Verificación (1.7.0):** el manifiesto es válido, no incluye `output/` y `git status --short` no
muestra nada dentro de `data/raw/`.

**Autoevaluación S7/S8/S9:** ¿por qué esta verificación es código y no LLM? ¿Qué cambia en la v2 y
qué se mantiene igual?

### 1.7.A — Índice de páginas con el modelo barato

*Repaso de clases (rutas exactas en la tabla “Rutas de las clases”):*
- **S9** (`S9 Agentes con memoria contextual`): el índice es el **mapa de contexto**; primero ubicas dónde está la información y después cargas solo esas páginas en la memoria de trabajo (context engineering).
- **S5** (`S5 Ingeniería de prompts funcionales`): **salida estructurada** con esquema JSON; un prompt = una tarea (ubicar páginas, **no** extraer valores numéricos).
- **S6** (`S6 Razonamiento mediante prompts`): el modelo observa el PDF y decide dónde mirar; estrategia en dos pasadas (modelo barato localiza → modelo fuerte extrae).
- **S7** (`S7 Modularización de prompts en agentes`, ejercicios `e2-contrato-y-gate`, `e5-hitl`, `v3-pipeline-dos-gates`): el índice es el **contrato** entre locator y extractor; es un paso de workflow con validación/gate, no un texto libre.
- **S8** (`S8 Arquitectura de un agente`): el índice se guarda como **artefacto de estado** (`data/raw/caso_01/indice_proyecto_a.json` candidato; `data/processed/indice_proyecto_a.json` golden), auditable y reutilizable por el extractor.
- **S4** (`S4 Evaluación de modelos LLM`): se mide el **recall** del locator (¿encontró todos los rangos relevantes?) contra la referencia conocida y G1. Los casos B y C amplían la evaluación después.

**Por qué así:** el modelo barato (`gemini-3.5-flash-lite`, pensamiento mínimo) lee cada PDF **principal** que eligió la ingesta y devuelve solo `rangos` y `no_encontrado`; el script arma el envoltorio `indice_v2` (metadatos de la entrada del manifiesto) y el modelo fuerte nunca ve el PDF entero, solo los rangos elegidos. Buscamos **todas** las apariciones de calicatas —tabla resumen y anexos/certificados— porque la consistencia se verifica comparando ambas: si difieren, **manda el anexo** y se registra la observación. Lo mismo para tráfico (IMDA y tasas, para recalcular el ESAL, y sección de ejes equivalentes) y canteras (si el estudio las trae). El locator **no llena el JSON final**: solo dice dónde mirar; el contrato completo está en `docs/02_contrato_datos.md` (“Contrato del índice de páginas”).

**Decisiones cerradas:**

- **Envoltorio:** el **script** fija `caso_id`, `proyecto`, `esquema_version: "indice_v2"`,
  `documento`, `entrada_id`, `archivo`, `archivo_original`, `formato_original`,
  `soporte` y `total_paginas` (conteo real con `pypdf` del PDF indexado); el modelo
  solo devuelve `rangos[]` y `no_encontrado[]` por PDF principal. El script no confía
  en el orden ni en los `id` del modelo: ordena los rangos por página y **regenera los
  `id`** como `{suelos|trafico|canteras}_{bloque}_{NN}` (NN de 2 dígitos desde `01`
  por documento+bloque).
- **Entradas del locator = manifiesto:** solo las entradas `principal` del
  `docs/runs/<caso_id>_manifiesto_entradas.json` (Fase 1.7.0). En la v1 son los PDF que subió
  el analista; `soporte` siempre es `"pdf"`.
- **Matriz estricta documento → bloques:** `estudio_suelos` → `calicatas_resumen`,
  `calicatas_anexo`, `canteras`; `estudio_trafico` → `trafico_imda_tasas`, `trafico_ee`; `estudio_canteras` →
  `canteras`. Cada bloque aplicable debe quedar en `rangos` o en `no_encontrado`; un
  bloque de otro documento es error estructural. `canteras` en `no_encontrado` del
  `estudio_suelos` es válido (en el Proyecto A está en el `estudio_canteras` aparte; en
  el Proyecto C esa sección está dentro de suelos y debe encontrarse). En el Proyecto A
  el `estudio_canteras` es un tercer documento principal: su bloque `canteras` debe
  encontrarse (tablas 9–12, conclusiones 13–14; potencia 7–8; el rango exacto lo fija
  G1).
- **`evidencia` se queda** como línea/subtítulo/oración literal corta para tu revisión
  manual (G1). El modelo sí lee PDFs escaneados porque recibe el PDF nativo (con visión);
  **no** se contrasta la cita contra `pypdf` en el flujo: la capa de texto no existe en
  escaneados y daría falsos negativos. Un tester futuro podría informarlo, pero no bloquea.
- **Chequeo estructural mínimo en flujo** (sin LLM; salvaguarda antes de 1.7.B): JSON,
  tipos/enums con normalización básica, `id` únicos, páginas dentro del total, matriz,
  cobertura y coincidencia con el manifiesto (`documentos[]` = principales). No juzga
  contenido ni valores; si algo falla, no se pasa a 1.7.B.
- **Tamaño de envío:** `inline` solo si el PDF pesa ≤ 20 MB; si pesa más, Files API
  (o reducirlo antes de subir). En el Proyecto A los tres PDFs pesan 1,4 / 9,5 /
  0,9 MB → inline. Nunca mandar el escaneo duplicado de 866 MB de `caso_02`.
- **Crudos versionados:** `docs/runs/indice_<caso_id>_<documento>_raw.json` (p. ej.
  `indice_caso_01_estudio_suelos_raw.json`) con la respuesta cruda + metadatos
  (`caso_id`, `documento`, `archivo`, `modelo`, `fecha_utc`, `uso`, `respuesta_cruda`,
  `json_parseado`), sin API key. Como `.gitignore` solo ignora `docs/runs/*.log`, estos
  `.json` quedan en git como evidencia de auditoría.
- **Sin fallback silencioso:** el locator usa `gemini-3.5-flash-lite`; si la API falla
  (key inválida, modelo no disponible, cuota, parseo), se detiene con mensaje claro.

- [ ] **Paso 1 — Tomar los principales del manifiesto de `caso_01`.** Requiere la Fase
  1.7.0 hecha: `docs/runs/caso_01_manifiesto_entradas.json` con E01 suelos
  (`INFORME  DE SUELOS-samana ok.pdf`, 47 pág.), E02 tráfico (`2. ESTUDIO DE TRAFICO.pdf`,
  83 pág.) y E03 canteras (`dCANTERAS PARA SUBBASE Y BASE SEMENTERIO LA SAMNA.pdf`,
  18 pág.), los tres en `data/raw/caso_01/` y con `modo_envio: "inline"`.
  `memoria_calculo` y `presupuesto` están en `output/` y **no** entran: el resumen
  Sinchao de la Tabla 03 (memoria pág. 8) se usa después como contraste, sin sembrarlo
  en el prompt. (La sección de canteras del Proyecto C es otro caso: va dentro de su
  `estudio_suelos`.)
- [ ] **Paso 2 — Revisar el prompt del locator** en `config/prompts/locator_indice.md`
  (actualizado por el asistente). Modelo `gemini-3.5-flash-lite`; PDF nativo como entrada
  (el principal del manifiesto); salida **solo JSON** (sin
  Markdown) con el **fragmento** `{"rangos":[...], "no_encontrado":[...]}`. Campos de
  cada rango: `bloque`, `pagina_inicio`, `pagina_fin` (enteros 1-based inclusive),
  `descripcion`, `evidencia` (literal corta), `confianza` (0–1) y `muestras` (opcional,
  IDs visibles; no valores). El prompt no lleva páginas del Proyecto A ni pide `id`,
  `documento`, `archivo`, `total_paginas`, CBR ni ESAL; define cada bloque (incluida la
  capa de rodadura en `calicatas_resumen`, las canteras embebidas en suelos y
  `trafico_ee` ausente → `no_encontrado`). El script agrega un mensaje corto con
  `documento` y `bloques_a_buscar` (la matriz de arriba); el modelo debe buscar solo esos
  bloques.
- [ ] **Paso 3 — Completar `scripts/00_indice_locator.py` y correrlo.** Ya existe un borrador, con
  `indice_v1` y rutas planas: pásalo a `indice_v2` y al manifiesto. El script
  debe, en este orden:
  1. Cargar `.env` con `python-dotenv` y verificar `GOOGLE_API_KEY`. Si la API responde
     `400 API key not valid`, `404` modelo no disponible o `429` cuota, mostrar mensaje claro
     y detenerse.
  2. Leer `docs/runs/caso_01_manifiesto_entradas.json` (o `--manifiesto`), quedarse con
     las entradas `estado == "principal"`, y para cada una resolver la ruta del PDF
     indexado en `data/raw/caso_01/`. Obtener `total_paginas` con
     `pypdf.PdfReader` y comprobar que coincide con `paginas_pdf` del manifiesto.
  3. Una llamada por PDF principal a `gemini-3.5-flash-lite` con `google-genai` directo
     (`genai.Client`; si usas LangChain, el nombre es `google_genai:gemini-3.5-flash-lite`;
     luego se integra a `src/aadp/io/` en 1.7): si pesa ≤ 20 MB, PDF nativo inline
     (`types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf")`); si pesa más,
     Files API (no implementado aún en el Proyecto A). + texto de
     `config/prompts/locator_indice.md` + mensaje con `documento` y `bloques_a_buscar`;
     temperatura baja/0 y salida JSON (`response_mime_type="application/json"` si el SDK
     lo permite). Antes de `json.loads`, quitar fences Markdown (` ```json `) si el modelo
     las agrega; si no parsea, guardar el crudo, explicar el error y **no** escribir
     candidato.
  4. Guardar la respuesta cruda por documento en
     `docs/runs/indice_caso_01_<documento>_raw.json` (p. ej.
     `indice_caso_01_estudio_suelos_raw.json`) con `caso_id`, `documento`, `archivo`,
     `modelo`, `fecha_utc`, `uso` (si la API lo devuelve), `respuesta_cruda` (texto tal
     cual) y `json_parseado` (o `null`).
  5. Normalizar el fragmento: quitar fences si quedaron, convertir páginas/confianza que
     lleguen como texto (`"7"` → `7`, `"0.9"` → `0.9`), `muestras` ausente o `null` → `[]`,
     recortar espacios. Ordenar `rangos` por `pagina_inicio` (y `pagina_fin`) y regenerar
     `id` por (documento, bloque). Armar cada entrada de `documentos[]` con los metadatos
     de la entrada `principal` del manifiesto (`entrada_id`, `documento`, `archivo`,
     `archivo_original`, `formato_original`, `soporte`, `total_paginas`) y
     `rangos`/`no_encontrado` del modelo.
  6. Escribir el candidato combinado en `data/raw/caso_01/indice_proyecto_a.json`
     (UTF-8, indent 2, `ensure_ascii=False`) con `caso_id: "caso_01"`,
     `proyecto: "Proyecto A"` y `esquema_version: "indice_v2"`. Nunca escribir sobre
     `data/processed/proyecto_a.json` (dorado de datos) ni sobre
     `data/processed/indice_proyecto_a.json` (golden del índice).
  Verificación: `git status --short` no muestra `data/raw/caso_01/indice_proyecto_a.json`
  (está ignorado) y sí muestra los crudos nuevos en `docs/runs/`; abres el candidato y
  ves **tres** documentos (suelos, tráfico y canteras) con `rangos` y `no_encontrado`.
- [ ] **Paso 4 — Escribir `scripts/00b_validar_indice.py` (sin API) y correrlo.** Uso:
  ```powershell
  .\.venv\Scripts\python.exe scripts\00b_validar_indice.py data/raw/caso_01/indice_proyecto_a.json --caso-dir data/raw/caso_01 --manifiesto docs/runs/caso_01_manifiesto_entradas.json
  ```
  Debe aplicar el **chequeo estructural mínimo** (detalle en `docs/02_contrato_datos.md`),
  imprimir `[OK]`, `[WARN]`, `[ERROR]` legibles y salir con código ≠ 0 si hay errores:
  - **Errores:** JSON inválido; campo faltante, tipo incorrecto o **campo extra**; enum
    inválido; `esquema_version` distinto de `indice_v2`; `id` repetido;
    `1 <= inicio <= fin <= total_paginas`; rangos desordenados; bloque no aplicable al
    documento; `no_encontrado` con bloque inaplicable, duplicado o que también está en
    `rangos`; bloque aplicable sin declarar (no está ni en `rangos` ni en
    `no_encontrado`); `descripcion` o `evidencia` vacías; `total_paginas` distinto del
    conteo real del PDF con `--caso-dir`; `documentos[]` distinto de los `principal` del
    manifiesto con `--manifiesto` (faltante/sobrante, `archivo`, `formato_original` o
    `soporte` incoherentes).
  - **Advertencias (`[WARN]`, no bloquean; van a G1):** suelos sin `calicatas_resumen` o
    sin `calicatas_anexo` (en `no_encontrado`), tráfico sin `trafico_imda_tasas` (no se podría contrastar el ESAL) o sin `trafico_ee` (esperada en
    el Proyecto B, donde el estudio no trae EE). `canteras` en `no_encontrado` del
    estudio de suelos no es advertencia si hay un `estudio_canteras` aparte.
  - **No hace:** verificación de `evidencia` contra la capa de texto, ni juicio de contenido.
  - Opcional `--comparar data/processed/indice_proyecto_a.json`: cuando exista golden, calcula
    por `(documento, bloque)` `recall = |G∩P|/|G|`, `precision = |G∩P|/|P|` y
    `exacto = (P == G)` usando el **conjunto de páginas** (7–7 + 8–8 ≡ 7–8).
  Si el chequeo da errores, corrige el script/prompt y vuelve a correr; no pases a G1 con
  errores estructurales.
- [ ] **Paso 5 — Validación manual de Marlon (G1) y construcción del golden del índice (S4):**
  Marlon revisa el candidato `data/raw/caso_01/indice_proyecto_a.json` (y el reporte del
  validador) y dice si los rangos tienen sentido. Referencia del Proyecto A (para evaluar,
  **no** para el prompt): el `estudio_suelos` (47 pág.) no trae una sola tabla
  resumen: la Tabla 01 de la memoria se arma uniendo los «Cuadros de clasificación
  de suelos» (**págs. 13–16**: LL, IP, pasa 200, SUCS, AASHTO; 45 calicatas
  C-01..C-12 y C-19..C-51) y el CBR/Proctor (**págs. 42–43**: MDS, OCH, CBR 95 y
  100 %; C-49 en pág. 43) → 17 filas. Las descripciones por calicata están en
  **págs. 17–37** (`calicatas_anexo`); las págs. 7–8 son mapas/geología y las
  44–45 sales solubles. `canteras` en el estudio de suelos debe quedar
  `no_encontrado` (la cantera está en el `estudio_canteras` del input). En tráfico,
  la sección de **ejes equivalentes / ESAL** está alrededor de **páginas 56–59**
  (Tablas 44–50, `2.4 EJES EQUIVALENTES`, `1.1.13 Estimación del ESAL`, E.E totales
  373,823 en pág. 56); `trafico_imda_tasas` debe cubrir al menos las págs. 19 (IMDA de E-01),
  45 (resumen) y 66–68 (proyección y tasas). En el `estudio_canteras` (18 pág.), el bloque `canteras`
  debe cubrir las tablas de caracterización (Sinchao p9, La Samaná p10,
  Castorcancha p11) y las conclusiones (13–14); la potencia/rendimiento está en
  7–8 y **tú fijas el rango golden** (p. ej. 9–14 o 7–14). Detalle en
  `docs/casos/caso_01_ancla.md` §3.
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
  `docs/runs/indice_proyecto_a_validacion.md`. El golden del índice queda como la única
  entrada de 1.7.B. (Detalle en `docs/02_contrato_datos.md`, “Golden set del índice”.)
  Después, cuando Marlon lo marque, se repite la ingesta + 1.7.A en los Proyectos B y C
  (cada uno con su manifiesto y su golden en `data/processed/indice_proyecto_b.json` y
  `indice_proyecto_c.json`).
- [ ] **Ojo con la API:** si la llamada devuelve `API key not valid` (400), revisa que
  `GOOGLE_API_KEY` en `.env` sea una clave vigente; la que está actualmente en `.env` fue
  rechazada en una prueba de lectura de imagen (16/12/2026).

**Verificación (1.7.A):** existe `data/processed/indice_proyecto_a.json` (golden aprobado por
G1) con `estudio_suelos`, `estudio_trafico` y `estudio_canteras`; `scripts/00b_validar_indice.py`
pasa sin errores (puede haber advertencias justificadas en G1); `total_paginas` coincide con
los PDFs indexados; suelos trae `calicatas_resumen` y `calicatas_anexo`; tráfico trae
`trafico_imda_tasas` y `trafico_ee`; `canteras` en suelos va en `no_encontrado` y en `estudio_canteras` está
presente; los crudos están en `docs/runs/indice_caso_01_<documento>_raw.json`; las
correcciones (si hubo) están registradas y el recall/precision contra el golden es 1.0.

**Autoevaluación S9/S5/S7 (1.7.A):** ¿por qué el índice no debe traer valores numéricos, por
qué conviene ubicar también los anexos aunque la tabla resumen ya esté localizada y por qué
el script —y no el modelo— fija los metadatos y los `id`?

### 1.7.B — Extracción de los rangos seleccionados

*Repaso de clases:* **S5** (salida estructurada contra el contrato final), **S6** (el extractor fuerte interpreta tablas/imágenes solo en lo seleccionado), **S7** (contrato y gate; el extractor no se salta la validación), **S9** (solo entran a la ventana las páginas elegidas; cada dato conserva procedencia).

**Por qué así:** ya sabemos dónde mirar; ahora se recorta cada rango con `pypdf` (o se le
indica al modelo solo esas páginas) y se envía al modelo fuerte (`gemini-3.8-flash` o
`gemini-4-hydrogen`) con el esquema final. Así el modelo fuerte no gasta contexto en las 148
páginas del expediente y la extracción es auditable por bloque.

- [ ] **Entrada:** `data/processed/indice_proyecto_a.json` (golden del índice aprobado por G1)
      + PDFs. Recortar por rango con `pypdf` (`PdfReader`, `PdfWriter`, `add_page`, `write`)
      a un PDF pequeño por bloque.
- [ ] **Extracción por bloque:**
  - `calicatas_resumen` → `calicatas[]` (Tabla 01: calicata, LL, IP, pasa 200, SUCS, AASHTO,
    MDS, OCH, CBR95) con `provenance` (`documento`, `pagina`, `metodo`, `confianza` y
    `fuentes[]` por grupo de campos cuando la fila une clasificación + Proctor/CBR, como en
    el Proyecto A: págs. 13–16 y 42–43).
  - `calicatas_anexo` → valores de anexos/certificados por calicata para **verificar
    consistencia** contra el resumen: si difieren, **manda el anexo/certificado**, se registra
    la observación y se actualiza `coincide_certificado` (`true`/`false`/`null`).
  - `canteras` → `canteras[]` si el bloque existe (mismo esquema que calicatas, más `cantera`,
    `muestra`, `sucs` puede ser `null`). Si `no_encontrado`, no se inventa: observación y,
    según el escenario, solicitud de `estudio_canteras` al prospector.
  - `trafico_ee` → `trafico` (`esal`, `tipo_calculado`, `detalle[]` por vehículo con FC/FD/FP/EE);
    validar ΣEE = `trafico.esal`. Si está en `no_encontrado`, `esal: null` y `detalle: []`.
  - `trafico_imda_tasas` → `trafico.imda[]`, `tasas`, `ambos_sentidos` y `censo_cargas`. Con esto
    `resolver_esal` (1.3b) contrasta o calcula el ESAL.
- [ ] **Cierre:** loader/validadores (1.2) + diff contra el dorado + G1. El
      **JSON base de la extracción es `resultados_ems`** (filas de la Tabla EMS con
      `provenance`); candidato en `data/raw/caso_01/resultados_ems_candidato.json`, promovido
      solo tras G1. Las decisiones
      (reúso, escenario, CBR de diseño) no se guardan aquí: se calculan en `rules.py`.

**Autoevaluación S5/S7/S9 (1.7.B):** ¿por qué el extractor fuerte recibe solo el rango y no el PDF completo, y qué manda si el resumen y el anexo no coinciden?

### 1.7.C — Tabla EMS de la memoria (vista del JSON base `resultados_ems`)

*Repaso de clases:* **S5** (salida estructurada y render determinista desde el contrato), **S7** (gate: la tabla se valida contra la salida de referencia y las preguntas G1), **S9** (solo se muestran los campos que la memoria usa; procedencia conservada).

**Por qué así:** **los Resultados EMS son el JSON base de la extracción**
(`resultados_ems`); a partir de ellos se toman las decisiones (reglas), nunca al
revés. La memoria de cálculo muestra como primera tabla la **«Tabla 01. Resultados
de EMS - Subrasante»** (pie “Fuente: Resultados de EMS del cliente”): es la vista
renderizada de `resultados_ems`. Antes de redactar memoria/presupuesto, la
herramienta debe reproducir esa tabla. En el Proyecto A no es copiar una tabla del
EMS: se arma uniendo los cuadros de clasificación (págs. 13–16) y los de
CBR/Proctor (págs. 42–43) y tomando las 17 calicatas con ambos datos. La memoria
(output) es la referencia de formato; si una celda difiere, se pregunta (C-05 SUCS:
EMS `SC` vs memoria `CL`). Regla y tabla reconstruida: `docs/casos/caso_01_ancla.md`.

- [ ] **Script (lo escribes tú):** `scripts/00c_tabla_ems.py` (sin API) que lee
  `data/processed/proyecto_a.json` (o el candidato G1), aplica la regla de filas
  del Proyecto A (clasificación ∩ Proctor/CBR numéricos, orden ascendente), arma
  las columnas de la Tabla 01 y escribe `docs/runs/caso_01_tabla_ems.md` (o CSV)
  con la misma cabecera, orden, unidades, redondeo y pie de la memoria; marca
  celdas con diferencia contra la salida de referencia y lista las preguntas
  abiertas (`docs/casos/caso_01_preguntas.md`, bloque A).
- [ ] **Cierre:** G1 revisa la tabla y responde las preguntas A (y C cuando
  apliquen); con eso la tabla queda congelada como golden de salida del caso
  ancla. Recién después se pasa a memoria/presupuesto y al Proyecto B.

**Verificación (1.7.C):** `docs/runs/caso_01_tabla_ems.md` tiene 17 filas y las 9
columnas de la memoria; 135/136 celdas de datos coinciden con la imagen de la
memoria y la única diferencia (C-05 SUCS) está marcada con su pregunta; los
conteos 17/28/3/3 suman 51 y hay una nota de trazabilidad a págs. 13–16 y 42–43.

**Autoevaluación S5/S7/S9 (1.7.C):** ¿por qué la tabla se arma desde el EMS y no
copiando la imagen de la memoria? ¿Qué haces si la memoria y el EMS difieren en una
celda? ¿Por qué la tabla no incluye las 51 calicatas declaradas?

## Fase 2 — Agente 01 · Simple reflex (S10 tipo 1 + S6 ReAct)

*Repaso S10 (carpeta `S10 Agentes reflexivos`): reglas condición-acción, sin memoria. Repaso S6 (carpeta `S6 Razonamiento mediante prompts`): el LLM elige tool, observa y responde.*

**Por qué así (S10 tipo 1 + S6 ReAct):** se implementa primero porque es el contraste útil
para todo lo demás: aquí el agente *no debe* recordar nada. La clasificación la devuelve la
tool (regla de Fase 1) y el LLM solo orquesta y explica; el resumen de conteos lo cierra el
dominio, no el texto del modelo. Si este agente “recordara” calicatas anteriores, habría
contaminado la comparación con el model-based de la Fase 3.

- [ ] **De la Profile Card al system prompt (S8):** completa `config/prompts/simple_reflex.md` con
      rol, objetivo, tools permitidas, límites y formato de salida, usando las mismas palabras que
      la tarjeta. No copies las reglas CBR/reúso: están en la Fase 1.
- [ ] `agents/state.py`: nada que persistir para este tipo (sin checkpointer, cada `invoke` aislado).
- [ ] `agents/tools.py` (parte 01): `listar_calicatas`, `clasificar_calicata`,
      `evaluar_reuso_suelo_propio`, `registrar_observacion`
      — cada tool **llama al dominio**, no calcula por su cuenta.
- [ ] `agents/simple_reflex.py`: `create_agent(modelo Gemini, tools, system_prompt=...)` (ver factories en Fase 3 si prefieres centralizar).
- [ ] `scripts/01_simple_reflex.py` con argparse: `--offline` (solo motor de reglas) y modo LLM por defecto.
- [ ] Al cerrar, imprimir **resumen verificado por el dominio**
      (aptas / requieren mejoramiento / aptas para reúso / requieren cantera / faltantes),
      no solo el texto del LLM.
- [ ] Guardar corrida LLM en `docs/runs/01_simple_reflex_*.txt`.
- [ ] `tests/test_tools_offline.py` (subconjunto 01): llamar la tool de clasificación con un registro falso.

**Verificación:** offline y Gemini coinciden: 15 aptas; C-03 y C-05 requieren mejoramiento y no son aptas para reúso con suelo propio → requieren cantera; con el `estudio_canteras` del `input/` (Sinchao disponible, 3 muestras) el escenario es `requiere_cantera_en_estudio`.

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
- [ ] **Checkpointer (S9):** `InMemorySaver` con `thread_id` = proyecto. Prueba dos cosas: con el
      mismo `thread_id` retoma donde quedó; con otro, empieza vacío.
- [ ] **Guardrails (S8):** tope de iteraciones; no puede declarar `paso_a_diseno` si el dominio no
      lo permite; el texto de los documentos es dato, nunca instrucción.
- [ ] Tools que mutan estado devuelven `Command(update={...})` + `ToolMessage`:
      `registrar_documento`, `revisar_calicata` / `revisar_todas`, `revisar_cantera` (si existe),
      `contrastar_esal`, `discrepancias_estudios_tool`, `determinar_escenario_tool`, `decidir_paso`,
      `resumen_expediente` (solo lectura).
- [ ] **Prompt por variables (S9):** completar la plantilla `config/prompts/model_based.md` y el `@dynamic_prompt` que inyecta en cada paso:
      documentos registrados, calicatas n/N, canteras n/N, nº de observaciones/discrepancias,
      escenario y decisión actual.
- [ ] `agents/model_based.py`: `create_agent(..., state_schema=EstadoExpediente, middleware=[prompt dinámico])`.
- [ ] `scripts/02_model_based.py` con `--simular` (mismo recorrido sin LLM) y modo LLM.
- [ ] Al final, imprimir el **detalle desde el estado** (observaciones y discrepancias literales),
      nunca lo que el LLM recuerde de su propio texto.
- [ ] Al cerrar, escribir `docs/runs/<caso_id>/expediente.json` (esquema en el contrato). Es lo que
      recibe el agente diseñador en S11.
- [ ] Tests offline del estado: tras la simulación, escenario `requiere_cantera_en_estudio`,
      decisión `resolver_discrepancias`, 3 discrepancias de estudios y la observación de las inconsistencias
      del estudio de canteras.
- [ ] Guardar corrida LLM en `docs/runs/02_model_based_*.txt`.

**Verificación:** simulación y Gemini terminan en la misma decisión; el prompt dinámico refleja el avance paso a paso.

**Autoevaluación S9/S10-2:** ¿qué diferencia hay entre «historial del chat» y «modelo interno del expediente»?

## Fase 4 — Memoria completa (S9)

*Repaso S9: `SES9_M4_AgenticMemory.pdf` y `repaso\Guia_S8_S9_Agentes_y_Memoria.pdf`. El diseño de
esta fase va en la Profile Card de S9; el código puede venir después.*

**Por qué así:** el checkpointer guarda **un proyecto** y el store guarda **lo que sirve entre
proyectos**. Si se mezclan, un dato de un proyecto aparece en otro. Y nada pasa a memoria
permanente sin aprobación humana: si no, el sistema aprende sus propios errores.

### 4.1 Corto plazo: el proyecto

- [ ] Estado (`EstadoExpediente`) + checkpointer con `thread_id` = proyecto. En el curso,
      `InMemorySaver`; en producción, uno persistente.
- [ ] Compara las cuatro estrategias de la clase con la misma conversación de 20 turnos:

| Estrategia | Qué hace | Uso en AADP |
|---|---|---|
| `full` | Manda todo | Solo pruebas cortas |
| `trim_count` | Conserva los últimos N mensajes | No: puede borrar una observación antigua |
| `trim_tokens` | Recorta lo que ve el modelo y conserva el historial completo | **Elegida** para el chat del copiloto |
| `summary` | Resume lo viejo con otra llamada | No para datos: un resumen puede alterar un número |

  Anota tokens usados y si el agente todavía responde por qué C-03 requiere cantera. Debe poder,
  porque ese dato vive en el **estado**, no en el chat.

### 4.2 Largo plazo: entre proyectos

- [ ] Store (`InMemoryStore` en la demo) con namespaces separados:

| Tipo | Qué guarda | Namespace o lugar |
|---|---|---|
| Semántica | Normas y criterios aprobados | `("normas", solución)` |
| Episódica | Casos resueltos y correcciones de G2 | `("lecciones", solución, zona, tipo_suelo)` |
| Procedimental | Prompts y reglas | git: `config/prompts/` y `domain/` |
| Preferencias | Cómo quiere ver el resultado cada analista | `("usuario", user_id)` |

- [ ] Prueba de aislamiento: una lección de una zona no aparece al consultar otra.

### 4.3 Dreaming

- [ ] Al cerrar el Proyecto A, recorre el ciclo: corrida (transcript) → notas → 3 a 5 lecciones con
      etiquetas (representaciones) → contexto breve inyectado en un caso similar.
      Ejemplo: «si el estudio usa IMDA con proyecto, el recálculo debe usar el mismo».
- [ ] Toda lección nace `pendiente_g2`. Solo las aprobadas entran al store.
- [ ] ADR: qué se guarda, dónde, cuánto tiempo, qué se olvida y qué **no** se guarda (precios
      internos, datos personales).

### 4.4 Ciclo de vida de un proyecto

- Mientras está abierto, todo es borrador editable y se retoma con su `thread_id`.
- El cierre lo pide una persona de forma explícita y solo procede con G2 aprobado y sin faltantes
  críticos. Congela una copia final y promueve las lecciones aprobadas.
- Reabrir crea una revisión nueva; la copia cerrada no se modifica.

**Verificación:** puedes responder sin releer documentos: ¿dónde quedamos?, ¿qué falta?, ¿qué
corrigió el jefe de ingeniería?

**Autoevaluación S9:** ¿qué va en el checkpointer y qué en el store? ¿Por qué `summary` es
riesgoso para un expediente técnico?

### Interacción por usuario (para el producto)

| Usuario | Qué hace | Qué no hace |
|---|---|---|
| Prospector | Envía los estudios (en la v2, los toma el sistema de su fuente), recibe avisos de faltantes y el paquete final | Ver costos internos |
| Analista (G1) | Elige y sube los PDF, revisa la tabla con procedencia, resuelve observaciones, corre WinDepav | Copiar datos a mano |
| Jefe de ingeniería (G2) | Aprueba o corrige; su corrección alimenta la memoria | Revisar página por página |
| Cliente | Recibe el paquete final | Usar el sistema |

Toda acción con efecto (cerrar, aprobar, entregar) es un botón o comando con registro, no una frase
en el chat.

## Fase 5 — Agente 03 · Goal-based (S10 tipo 3 + S6 planificación)

*Repaso S10 (carpeta `S10 Agentes reflexivos`): simular estados futuros hasta cumplir una meta. Aquí la meta la fija el método, no el LLM.*

**Por qué así (S10 tipo 3 + S6 planificación):** este es el primer tipo que *busca* en vez de
solo reaccionar: prueba un espesor de estabilización, la tool lo evalúa contra la meta (daño ≤ 1
o EE de diseño) y recién ahí decide si sube el espesor. La meta y la evaluación viven en la
tool/método porque son normalizadas (WinDepav en v1); si el LLM estimara los daños “a ojo”, la
búsqueda sería ficción. Por eso el bloqueante real de esta fase no es el prompt: es conseguir
resultados reales. *(La ruta AASHTO 93 / otros pavimentos queda diferida a la fase posterior de otros pavimentos.)*

- [ ] **Insumo (bloqueante para iterar):** corridas CSV de WinDepav con varios espesores. El agente
      arma la hoja de corrida, el analista corre y exporta, y la tool `leer_resultados_windepav` lee
      el archivo. Con una sola corrida (20 cm) solo se puede verificar, no buscar.
- [ ] **Entrada:** `expediente.json` del agente 02. Si la decisión no es `paso_a_diseno` o falta G1,
      termina sin diseñar.
- [ ] `agents/goal_based.py`: meta = daño ≤ 1 (fatiga y compresión) con el ESAL de diseño
      (373,823 en el Proyecto A) y el espesor/alternativa de estabilización; validar si el
      candidato es suelo propio estabilizado o reemplazo con cantera según el escenario de 1.3.
- [ ] Tool determinista de evaluación por espesor candidato; el agente itera 18 → 20 → 22 → 24 cm (ejemplo)
      **solo con resultados reales de la tool**, nunca con daños estimados por el LLM.
- [ ] `scripts/03_goal_based.py` con `--offline` usando la corrida real de 20 cm (daños 0.092 / 0.060).
- [ ] Escribir `docs/runs/<caso_id>/reporte_diseno.md` con la tabla de candidatos (salida de S11).

**Verificación:** con la corrida real, 20 cm cumple (ambos daños ≤ 1); cada número citado viene de la tool/CSV.

**Autoevaluación S10-3:** ¿en qué se diferencia «planificar» de «elegir al azar»? ¿Dónde está simulada la meta?

## Fase 5B — Paquete de entrega: memoria y presupuesto (S5 + S7 + S8)

*Repaso S5 (prompt por plantilla), S7 (separar código de LLM) y S8 (aprobación humana).*

**Por qué así:** estos son los entregables que recibe el cliente; `expediente.json` y
`reporte_diseno.md` son internos. Las cifras las llena Python para que coincidan siempre con el
diseño. El LLM solo redacta. Las hojas de otros espesores que quedaron en el presupuesto del
Proyecto A muestran el error que se quiere evitar al reutilizar una plantilla.

- [ ] **Insumos (bloqueantes):** plantillas vigentes de memoria y presupuesto, responsable de los
      precios, área (m²), dosis de cemento y resistencia meta. Plantillas y precios se guardan en
      `data/raw/_plantillas/` (no se versiona).
- [ ] **Paso 1 — Memoria.** Llenar la plantilla con el expediente y el reporte: resumen ejecutivo,
      tráfico, Tabla 01, CBR, resultado de WinDepav, cantera y conclusiones. Exportar a PDF.
- [ ] **Paso 2 — Textos.** El LLM redacta los párrafos a partir de los datos ya validados. Un
      chequeo rechaza el texto si trae un número que no está en ellos.
- [ ] **Paso 3 — Presupuesto.** Llenar resumen, insumos y APU solo del diseño elegido. Sin LLM.
- [ ] **Paso 4 — Control.** Correr `discrepancias_entregables`; si hay una abierta, no pasa a G2.
- [ ] **Paso 5 — G2.** El jefe de ingeniería aprueba o corrige. Sin aprobación no hay entrega.

**Verificación (Proyecto A):** la memoria generada tiene las mismas secciones que la de referencia y
los mismos valores base (373,823 EE; 20 cm; 3.5 % MH); el presupuesto no tiene hojas de otros
espesores. Toda diferencia con la referencia queda explicada.

**Autoevaluación:** ¿por qué el LLM no llena las cifras ni ve los precios?

## Fase 6 — Agente 04 · Utility-based (S10 tipo 4)

*Repaso S10 (carpeta `S10 Agentes reflexivos`): comparar opciones con función de utilidad y elegir la de mayor score.*

**Por qué así (S10 tipo 4):** hasta aquí cada agente respondía una pregunta (“¿cumple?”);
este responde “¿cuál conviene más?”. En v1 las alternativas son de estabilización: usar el
**suelo propio** (cuando cumple reúso) vs. **reemplazar con material de cantera** (cuando
cumple), con costo por m², acarreo, mantenimiento y vida útil. Para eso necesita una función
de utilidad explícita fuera del LLM: si el score lo inventara el modelo, la comparativa no sería
auditable. Por eso los costos supuestos se marcan como supuestos y el script se niega a decidir
sin ellos — la limitación clásica de este tipo es una función de utilidad mal definida, no un
prompt débil. *(La comparativa con concreto/asfalto/adoquinado queda para la fase posterior de otros pavimentos.)*

- [ ] **Decisión de costos (bloqueante):** fuente interna de precio/m², acarreo/mantenimiento y
      vida útil para estabilización con suelo propio vs cantera, **o** autorización expresa de
      supuestos marcados como tales en el código/docs.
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
      e inconsistencias, acierto de escenario de estabilización (3 situaciones + 1b), tiempo de ciclo y
      retrabajo. *(La igualdad Python AASHTO 93 vs. Excel se mide en la fase posterior de otros pavimentos.)*
- [ ] `scripts/eval.py`: corre el golden set offline y escribe un resumen en `docs/runs/eval_*.md`.
- [ ] Metas del Profile Card como umbrales, no como promesa: ≥ 95 % exactitud, ≥ 90 % recall,
      revisión < 0.5 día, 0 entregas sin G2. Reporta el valor medido aunque no llegue.

**Verificación:** el eval corre sin API con los datos del Proyecto A y produce la tabla de discrepancias esperada (3 de estudios + 3 de entregables), 17/17 calicatas, 9/9 muestras de canteras (3 canteras × 3), el escenario `requiere_cantera_en_estudio` y el ESAL de los Proyectos A (373,823) y B (228,586.24).

**Autoevaluación S4:** ¿por qué el golden set vive en `data/historical/` (local) y al grupo solo se le reportan las métricas? ¿Qué mide exactitud por campo y qué mide recall?

## Fase 9 — Colaboración (S11): validador → diseñador

*Repaso S11 (carpeta `S11 Agentes que cooperan`): cuándo cooperar, colaboración por archivos y A2A.
Repo de clase: `alzamoralabs/Sesion11_A2A`.*

**Qué pide la tarea:** analizar y sustentar si aplican agentes colaborativos, proponer un esquema
por medios externos y ver su posible extensión a A2A. El criterio que dio el profesor: si hay más
de un rol con objetivos distintos, corresponde más de un agente; si no aplica, hay que explicar por
qué.

**Por qué así:** validar datos y diseñar son roles distintos, con metas y aprobadores distintos. Un
solo agente con ambas metas tiende a «acomodar» un dato para que el diseño cierre. Separarlos con
un archivo de por medio hace visible y auditable cada entrega.

### Para la entrega (documento)

- [ ] **Paso 1 — Sustento.** Los dos roles, sus objetivos y por qué no basta uno solo. Parte de la
      tabla de `docs/01_arquitectura.md` (§S11).
- [ ] **Paso 2 — Esquema por archivos.** Diagrama `expediente.json` → `reporte_diseno.md`, quién
      escribe, quién lee, dónde están G1 y G2 y qué pasa cuando se rechaza.
- [ ] **Paso 3 — Alternativas y extensión a A2A:**

| Opción | Cuándo conviene | En AADP |
|---|---|---|
| Un agente como tool de otro | El segundo solo responde una consulta corta | No: el diseñador tiene su propia meta y su aprobador |
| **Archivos** | Mismo equipo y proceso; importa auditar | **v1** |
| API entre servicios | Despliegues separados, un solo dueño | Producto |
| A2A | Agentes independientes que se descubren y negocian tareas | Solución mixta: mejoramiento ↔ pavimento |

- [ ] Incluir una Agent Card conceptual del módulo de mejoramiento (nombre, descripción, skills,
      entrada, salida) y los estados de la tarea: enviada, en proceso, requiere datos, completada,
      rechazada.

### Para la demo

- [ ] **Paso 4 — Orquestador** `scripts/09_colaboracion.py`: corre 02, comprueba que existe
      `expediente.json` y luego corre 03. Cada agente con su propio prompt, tools y `thread_id`.
- [ ] **Paso 5 — Dos corridas del Proyecto A:**
      1. Tal como está: hay 3 discrepancias de estudios abiertas, así que el diseñador responde «no se diseña»
         y enumera lo que falta.
      2. Con una aprobación G1 **simulada y marcada como tal**: el diseñador verifica 20 cm con la
         corrida real (daños 0.092 y 0.060) y escribe el reporte.
- [ ] **Paso 6 — Observabilidad:** muestra los eventos con el streaming de LangChain. Las trazas con
      OpenTelemetry quedan para el producto.

**Verificación:** si borras `expediente.json`, el diseñador falla con un mensaje claro; ningún
número del reporte falta en el expediente o en la corrida de WinDepav.

**Autoevaluación S11:** ¿por qué dos agentes y no uno con dos prompts? ¿Qué ganarías y qué
complicarías si hoy usaras A2A?

## Cierre de cada hito

- [ ] `pytest` en verde y corridas en `docs/runs/`.
- [ ] Commit que diga qué fase cierra y qué evidencia deja.
- [ ] Actualizar el estado en `CONTEXTO_GENERAL.md` §3 y el registro de avance de abajo.
- [ ] Si hay entregable, exportarlo a G: según las reglas de `CONTEXTO_GENERAL.md` §6.

## Errores frecuentes

- [ ] Reglas de negocio en el prompt en vez de en `domain/`.
- [ ] El LLM «calcula» CBR, EE, daños o espesores sin una tool.
- [ ] Reemplazar en silencio el ESAL del estudio por el recalculado, o no recalcularlo.
- [ ] Usar `output/` como si fuera `input/`, o una cantera que solo está en la memoria.
- [ ] Subir un duplicado o un escaneo gigante en vez de la versión con texto.
- [ ] Completar con datos inventados (progresivas, curvas de daño, costos) en vez de declarar el
      insumo faltante.
- [ ] Guardar en el chat lo que debe vivir en el estado.
- [ ] Copiar a G: `.env`, `.venv/` o históricos.

## Registro de avance

| Fase | Estado | Evidencia |
|---|---|---|
| 0 Entorno | [x] | commits `277ebaa` y `0743f15` |
| 1.0 Diseño de la extracción | [x] | contrato y `proyecto_a.json` (falta el ADR) |
| 1.1–1.6 Núcleo | [ ] | `pytest -q` en verde |
| 1.7.0 Ingesta | [ ] | `docs/runs/caso_01_manifiesto_entradas.json` |
| 1.7.A Índice | [ ] | `data/processed/indice_proyecto_a.json` |
| 1.7.B Extracción | [ ] | candidato + diff + G1 |
| 1.7.C Tabla 01 | [ ] | `docs/runs/caso_01_tabla_ems.md` |
| 2 Agente 01 | [ ] | `docs/runs/01_*.txt` |
| 3 Agente 02 | [ ] | `docs/runs/02_*.txt`, `expediente.json` |
| 4 Memoria | [ ] | comparación de estrategias, lecciones, ADR |
| 5 Agente 03 | [ ] | `reporte_diseno.md` |
| 5B Paquete de entrega | [ ] | memoria y presupuesto del Proyecto A |
| 6 Agente 04 | [ ] | comparativa |
| 7 Agente 05 | [ ] | store episódico y demo |
| 8 Evaluación | [ ] | `docs/runs/eval_*.md` |
| 9 Colaboración | [ ] | documento y demo |
| Entrega S9 | [ ] | Profile Card |
| Entrega S10 | [ ] | Profile Card + código de 01 y 02 |
| Entrega S11 | [ ] | documento de colaboración |
