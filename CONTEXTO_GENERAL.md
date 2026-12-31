# Contexto general — AADP

**Único documento de contexto vigente** (actualizado 30/12/2026). Leer primero en cada
sesión. Aquí viven el estado, las decisiones y los próximos pasos; los demás documentos
no los repiten. Si otro documento contradice a este, manda este y se corrige el otro.

| Necesito… | Documento |
|---|---|
| Problema, usuarios, alcance y criterio de éxito | `docs/00_vision.md` |
| Capas, flujo, tipos de agente y cómo se aplica cada clase | `docs/01_arquitectura.md` |
| Esquemas JSON y reglas deterministas | `docs/02_contrato_datos.md` |
| Fases y dependencias | `docs/03_roadmap_curso.md` |
| Entradas reales de los Proyectos A, B y C | `docs/04_casos_evaluacion.md` |
| Tabla 01 del Proyecto A y preguntas para G1 | `docs/casos/caso_01_ancla.md`, `caso_01_preguntas.md` |
| Cálculo del ESAL y golden del Proyecto B | `docs/casos/caso_02_esal.md` |
| Qué hacer paso a paso | `GUIA_PASO_A_PASO.md` |

## 1. Qué es y para qué

**AADP — Agente de Apoyo al Diseño de Pavimentos.** Tiene dos fines que comparten el
mismo código: aplicar lo enseñado en el curso (sobre todo S8–S11) y servir en el trabajo.

- **Alcance v1:** estabilización / mejoramiento de suelos.
- **v2:** conexión directa a la fuente donde los prospectores suben la información (decisión 15).
- **Fase posterior:** rígido, flexible, adoquinado, optimizado, solución mixta y comparativa.
- **Principio rector:** el LLM orquesta y explica; las reglas y los cálculos son
  deterministas; el humano decide. Ningún número sin fuente.
- **Entregables al cliente:** memoria de cálculo (PDF) y presupuesto (Excel). `expediente.json` y
  `reporte_diseno.md` son archivos internos.
- **Roles:** Prospector (define la solución y envía los estudios) · Analista de ingeniería
  (hace la ingesta y **G1**: valida datos) · Jefe de ingeniería de pavimentos (**G2**: aprueba diseño y paquete).

## 2. Decisiones vigentes

### Datos
1. `input/` = datos fuente y manda en los valores. `output/` (memoria + presupuesto) =
   entregable de referencia a reproducir; manda en formato y criterios. Si se contradicen,
   se registra una pregunta para G1 (error humano o decisión).
2. **La ingesta de la v1 la hace el analista:** elige y sube un PDF por tipo (suelos, tráfico y
   canteras si hay). Python solo verifica y escribe el manifiesto. No hay `.rar`, conversión de
   `.docx` ni detección de duplicados entre archivos en la v1 (el analista elige la versión
   correcta; Python solo rechaza el mismo archivo subido en dos casillas).
3. Extracción en dos pasadas: locator barato → `indice_v2` validado → extractor fuerte
   sobre páginas recortadas.
4. El JSON base de la extracción es `resultados_ems` (vista: Tabla 01). Las decisiones se
   calculan después en `rules.py` y no se guardan en él.
5. Dato faltante = `null` + observación. Si difieren el resumen y el certificado, manda el
   certificado.

### Suelos
6. CBR95 ≥ 6 % → apta. CBR95 < 6 % → requiere mejoramiento y se evalúa el reúso:
   IP < 20, pasa 200 < 35 y AASHTO aceptable.
7. Escenarios: (1) `mejorable_suelo_propio`, (1b) `reutiliza_material_existente_capa`,
   (2) `requiere_cantera_en_estudio`, (3) `requiere_cantera_sin_estudio` → `pedir_dato`.
   Una cantera que solo aparece en la memoria no cuenta como estudio.

### Tráfico (ESAL)
8. **Si el estudio trae el ESAL, ese es el valor de diseño. Python lo recalcula siempre** y
   registra la diferencia como observación para G1; nunca reemplaza el valor en silencio.
9. Si el estudio no trae el ESAL pero sí IMDA y tasas, el valor de diseño es el de Python.
   Solo se pide el dato si tampoco hay IMDA o tasas.
10. Modo de cálculo: estabilización y adoquín → flexible; rígido → concreto. La fórmula vive
    en el dominio; el Excel de macros es solo contraste.

### Agentes
11. Los cinco tipos de agente reflexivo de S10 se aplican a estabilización de suelos.
12. **S11 dentro de la v1:** el agente validador entrega `expediente.json` al agente
    diseñador, que devuelve `reporte_diseno.md`. La solución mixta (mejoramiento ↔ pavimento)
    es la extensión futura con A2A.
13. La extracción es un workflow con tools LLM; los agentes son 01–05.

### Discrepancias, entrega y v2
14. Las discrepancias se revisan en dos momentos: **en los estudios** (antes de diseñar, G1) y **en
    los entregables** (memoria, presupuesto y WinDepav, antes de G2). El LLM extrae; Python compara.
    **En G1 el analista ve los valores en conflicto, elige el válido y anota el motivo. Las reglas
    (CBR, reúso, cantera, ESAL) corren solo con los datos ya saneados.** Se conservan los valores
    originales.
15. **v2 — ingesta desde la fuente:** el modelo recibe todo lo que subió el prospector, incluidos
    `.rar`, y clasifica, descarta, ubica páginas y extrae. Solo pide validaciones al jefe de
    ingeniería. Llena el mismo manifiesto, para no cambiar lo que viene después.

## 3. Estado al 30/12/2026

- **Hecho:** entorno y repo, contrato, golden de datos del Proyecto A (17 calicatas, 9
  muestras de canteras, ESAL 373,823), Tabla 01 reconstruida (135/136 celdas), ESAL del
  Proyecto B conciliado (228,586.24 → 228,586 EE).
- **Carpeta compartida (G:):** raíz con `00_LEEME.md`, `01_ProfileCard_AADP.md`,
  `02_Contexto_caso_AADP.md` y la carpeta `casos/` con los tres casos. Entregables en
  Markdown alineados a la v1; la transcripción de la reunión se retiró (su contenido útil
  quedó incorporado en el contexto).
- **Código:** solo existe el borrador `scripts/00_indice_locator.py` (sin lógica, aún con
  `indice_v1` y rutas planas). No hay nada en `src/aadp/` ni en `tests/`.
- **API:** la `GOOGLE_API_KEY` de `.env` fue rechazada el 16/12/2026 (400). Hay que
  reemplazarla antes de llamar a Gemini.
- **Bosquejo previo (S10):** retirado de G:; queda archivado fuera del repo en
  `D:\utec_agentes_ia\_archivo\codigo_s10_bosquejo` (agentes 01 y 02 probados con Gemini).
  Es solo consulta: usa la regla antigua «CBR95 < 6 → mixta».

### Entregas del curso (ninguna entregada)

| Tarea (grupal) | Qué pide | Fecha dicha en clase | Qué falta |
|---|---|---|---|
| S9 | Profile Card con contexto y memoria | Abierta | Subir la tarjeta como imagen (contenido ya alineado a la v1 en G:) |
| S10 | Profile Card con memoria y tipos de agente + Python según los ejemplos | 16/12 (vencida) | Agentes 01 y 02 como mínimo; el profesor pide PDF o Google Doc, no repo |
| S11 | Sustentar si aplica la colaboración + esquema por medios externos y posible A2A | 18/12 (vencida) | Documento con el esquema validador → diseñador |

Las fechas salen de la transcripción de S11 (min. 3:20); confirmar en Classroom si se
aceptan entregas tardías. Las tareas valen el 50 % de la nota y el proyecto final el otro 50 %.

**Entregables de G: alineados a la v1 (30/12/2026).** `01_ProfileCard_AADP.md` y
`02_Contexto_caso_AADP.md` ya reflejan las decisiones de §2 (reúso/cantera, ESAL de la
decisión 8, canteras como entrada, S11 validador → diseñador) y están en Markdown en la raíz
de la carpeta compartida.

## 4. Próximos pasos

Orden de trabajo. El núcleo va primero porque lo usan las entregas y la extracción, y no necesita
la API.

1. **Núcleo** (1.1–1.6): modelos, loader, reglas, ESAL, discrepancias y tests.
2. **Entregas del curso:** agentes 01 y 02 con corridas guardadas (Fases 2 y 3), Profile Card
   ya alineada a la v1 en G: (falta preparar la entrega) y documento de colaboración (Fase 9)
   → S9, S10 y S11. Usan el golden `proyecto_a.json`.
3. **Extracción** (1.7.0 → 1.7.A → 1.7.B → 1.7.C) con el Proyecto A y luego con B y C.
4. **Agente diseñador** (Fase 5) con WinDepav.
5. **Paquete de entrega** (Fase 5B): memoria de cálculo y presupuesto → G2.
6. **Agentes 04 y 05, memoria completa y evaluación** (Fases 4, 6, 7 y 8).
7. **v2** y otros pavimentos. El orden entre ambos se decide al cerrar la v1.

Antes del paso 3 conviene llenar a mano una muestra de los Proyectos B y C con el contrato, para
detectar cambios de esquema a tiempo.

En paralelo: llevar `docs/casos/caso_01_preguntas.md` al analista. Bloquean la Tabla 01:
A-01, A-02 y A-04. Bloquean criterios de diseño: B-01, B-02, B-03 y B-05. Del ESAL: T-01 y T-02.

### Insumos pendientes
- Clave vigente de Gemini.
- Lista de grupos AASHTO aceptables y si la cantera exige además un CBR mínimo.
- Plantillas vigentes de memoria y presupuesto, y quién mantiene los precios (Fase 5B).
- Origen del área a intervenir (m²), la dosis de cemento y la resistencia meta: los usan los
  entregables y aún no están en el contrato.
- Corridas CSV de WinDepav con varios espesores (agente 03).
- Costo por m², acarreo, mantenimiento y vida útil de suelo propio vs. cantera, o
  autorización para usar supuestos marcados (agente 04).
- Correcciones reales del jefe de ingeniería, o simuladas y marcadas (agente 05).
- Para la fase posterior: casos resueltos por tipo y saber si OptiPave exporta a archivo.
- Para la v2: ¿la fuente donde suben los prospectores tiene API o acceso a archivos?

## 5. Datos de referencia del Proyecto A

- **Suelos:** 17 muestras de 51 calicatas declaradas; CBR95 de 5.73 a 19.79 %. 15 aptas.
  **C-03** (CBR95 5.73; IP 23.22; pasa 200 69.20; A-6(7)) y **C-05** (5.93; 20.23; 32.92;
  A-2-4(0)) no cumplen reúso → requieren cantera.
- **Canteras:** Sinchao, La Samaná y Castorcancha, 3 muestras cada una; todas cumplen
  IP < 20 y pasa 200 < 35. La memoria usa solo Sinchao.
- **Tráfico:** 373,823 EE en 10 años (estación E-01, la mayor de 7).
- **Diseño de referencia:** base de 20 cm, 3.5 % de cemento MH, material Sinchao; daños
  WinDepav 0.092 (fatiga) y 0.060 (compresión). CBR de diseño 8.13 %.
- **Resultado esperado:** escenario `requiere_cantera_en_estudio`, 3 discrepancias en
  los estudios, 3 en los entregables de referencia y decisión `resolver_discrepancias`.
- **Las 6 discrepancias** (1–3 en los estudios, 4–6 en los entregables): (1) «treinta y dos (51)» calicatas; (2) texto de un reservorio de
  otra región; (3) 17 muestras con datos frente a 51 declaradas; (4) y (5) dos hojas APU de
  otros proyectos; (6) E de subrasante 633 frente a 857.6 kg/cm² en WinDepav.

## 6. Reglas de trabajo

**Acuerdo humano – IA**
- Marlon escribe el código y marca la ruta. El asistente no crea `.py` salvo pedido
  expreso: guía, propone contratos, revisa y mantiene los docs.
- Cada paso se apoya en la sesión de clase que le corresponde.
- Primero dominio y tests en verde sin API; después los agentes.

**Dónde va cada cosa**

| | `D:\utec_agentes_ia\aadp` | `G:\…\_agente_diseño_pavimentos` |
|---|---|---|
| Rol | Código, docs de trabajo, datos procesados | Fuentes de los casos y entregables documentales |
| Contiene | `.py`, `.venv`, `.git`, `.env`, tests, corridas | `00_LEEME.md`, `01_ProfileCard_AADP.md`, `02_Contexto_caso_AADP.md`, `casos/caso_01..03/{input,output}` |

- Nunca en G: entornos, cachés, claves, históricos, precios internos ni correcciones
  identificables. `input/` es de solo lectura.
- A G: se exporta solo al cerrar un hito, con el nombre vigente y sin sufijos `_v1/_v2`.
- `data/raw/<caso_id>/` guarda copias locales y no se versiona.

**Documentos para el grupo:** casos como Proyecto A/B/C; roles sin nombres; sin empresa,
precios internos, nombre del sistema interno ni ubicación exacta. Profile Card y contexto en
Markdown (`.md`). Los diseños históricos nunca se muestran: solo sus métricas.

## 7. Material de clase

`$CLASES = "C:\Users\user\OneDrive - Universidad Peruana de Ciencias\_utec_agentes_ia"`
(no se copia al repo ni a G:).

| Sesión | Material clave | Se usa en |
|---|---|---|
| S4 Evaluación de modelos LLM | `_taller_5_LLMs_evaluation.pdf` | Fases 1.0 y 8 |
| S5 Ingeniería de prompts funcionales | `20261117_Exportacion.PDF`, `Ejercicios\e6-integrador-extraccion-legal\` | Fases 1.0 y 1.7 |
| S6 Razonamiento mediante prompts | PDF de la sesión, `ejercicios 2\`, `ejercicios 3\` | Fases 2 y 1.7 |
| S7 Modularización de prompts en agentes | PDF de la sesión, `ejercicios 4\` (gates y HITL) | Fases 1 y 1.7 |
| **S8 Arquitectura de un agente** | `SES8_M4_AgenticArchitecture.pdf`, `AGENTS.md` | Todo el repo, Profile Card |
| **S9 Agentes con memoria contextual** | `SES9_M4_AgenticMemory.pdf`, `repaso\Guia_S8_S9_Agentes_y_Memoria.pdf` | Fases 3 y 4 |
| **S10 Agentes reflexivos** | `SES10_M4_ReflexAgents.pdf`; repo `alzamoralabs/agents26_m4s10` | Fases 2, 3, 5, 6 y 7 |
| **S11 Agentes que cooperan** | `SES11_M4_CollaborativeAgents.pdf`; repo `alzamoralabs/Sesion11_A2A` | Fase 9 |

S1–S3 son la base de vocabulario. Cómo se aplica S8–S11: `docs/01_arquitectura.md`.

## 8. Trampas conocidas

- **Proyecto A:** las págs. 7–8 del estudio de suelos son mapas. La clasificación está en
  13–16 y el Proctor/CBR en 42–43. El rótulo «Miraflores» (pág. 45) no es una cantera.
- **Proyecto B:** no enviar `EMS - copia.pdf` (503 pág., 866 MB); usar el de 158 pág. El
  estudio de tráfico no trae ESAL y la cantera Independencia solo está en la memoria.
- **Proyecto C:** el tráfico es `.docx` con el ESAL en una imagen embebida; las canteras
  están dentro del PDF de suelos (págs. 134–190); `SUELOS.docx` es solo portada.
- **Excel de macros:** su estado guardado (concreto, 20 años, 2.5 %, 5.56 M EE) no es dato
  de ningún proyecto.
