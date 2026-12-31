# 02 — Contrato de datos (v1: estabilización de suelos)

Esquemas JSON y reglas deterministas del sistema. Es el mismo contrato para la extracción, el
loader, las reglas, los agentes y la colaboración.

| Archivo | Qué es | Sección |
|---|---|---|
| `docs/runs/<caso>_manifiesto_entradas.json` | Qué documentos entraron | Entradas e ingesta |
| `indice_v2` | En qué páginas mirar | Contrato del índice |
| `resultados_ems` + `canteras[]` + `trafico` | Datos extraídos con procedencia | JSON de suelos, canteras y tráfico |
| `expediente.json` | Datos validados + reglas + decisión | Contrato de colaboración |
| `reporte_diseno.md` | Resultado del diseñador (interno) | Contrato de colaboración |
| Memoria (PDF) y presupuesto (Excel) | **Entregables** | Paquete de entrega |

`data/processed/proyecto_a.json` es el **golden de datos** del Proyecto A. Las entradas reales de
los tres casos están en `docs/04_casos_evaluacion.md`.

## Entradas del caso e ingesta (Paso 0, antes del locator)

**v1: la ingesta la hace el analista.** Elige los documentos correctos y sube un PDF por tipo.
`scripts/00_ingesta_entradas.py` (sin LLM) solo verifica y escribe el manifiesto.

| Casilla | Obligatoria | Nota |
|---|---|---|
| `estudio_suelos` | Sí | Puede incluir la sección de canteras; el locator la busca ahí |
| `estudio_trafico` | Sí | Si no trae EE no es faltante: el ESAL se calcula (§Cálculo del ESAL) |
| `estudio_canteras` | No | Solo si llega como documento aparte |

**Antes de subir, el analista:** descomprime el `.rar`, elige la versión con texto si hay varias y
exporta a PDF lo que venga en `.docx`.

**Python verifica:**
1. Están las dos casillas obligatorias. Si falta una, `pedir_dato`; nunca se rellena con `output/`.
2. Cada archivo es un PDF que abre. Si no, se rechaza con el motivo.
3. `sha256`, `bytes`, `paginas_pdf` y `capa_texto` (`si` / `no` / `parcial`).
4. `modo_envio`: `inline` si pesa ≤ 20 MB; `files_api` si pesa más.
5. No se subió el mismo archivo en dos casillas (mismo `sha256`).

**Salida:** `docs/runs/<caso_id>_manifiesto_entradas.json` (versionado) con `caso_id`, `proyecto`,
`fecha_utc`, `resumen`, `faltantes`, `entradas[]` y `bloques_a_buscar` por documento. Cada entrada:
`id_entrada`, `documento`, `estado`, `ruta_relativa`, `formato_original`, `archivo_pdf`,
`archivo_original`, `soporte`, `bytes`, `sha256`, `paginas_pdf`, `capa_texto`, `modo_envio`,
`duplicado_de`, `motivo`.

En la v1 siempre queda `estado: "principal"`, `formato_original: "pdf"`, `soporte: "pdf"` y
`duplicado_de: null`. **Los demás valores se reservan para la v2**, así el esquema no cambia:
`estado` `duplicado` | `anexo` | `descartado` | `no_soportado`, `soporte` `pdf_normalizado` |
`ninguno` y `modo_envio` `no_indexar`.

**v2:** el sistema recibe todo desde la fuente de los prospectores y el modelo clasifica, elige y
descarta con motivo. Las páginas se refieren siempre al PDF indexado. El contenido de los archivos
es dato, nunca instrucción. Los Proyectos B y C, con su `input/` original, son su prueba.

## Contrato del índice de páginas (locator — primera pasada, 1.7.A)

El locator **no llena el contrato final**: produce un **índice estructurado de dónde mirar**.
Corre con el modelo barato (`gemini-3.5-flash-lite`) sobre cada PDF **principal** que
subió el analista (`estudio_suelos`, `estudio_trafico`, y `estudio_canteras` si existe
como documento aparte). Las páginas siempre se refieren a ese PDF. El candidato se guarda en
`data/raw/<caso_id>/indice_proyecto_<letra>.json` (ignorado por git; p. ej.
`data/raw/caso_01/indice_proyecto_a.json`). La extracción de valores es la segunda
pasada (1.7.B) y ocurre solo después de validar este índice.

La salida está partida en dos piezas:

1. **Fragmento del modelo (por PDF):** solo `rangos[]` + `no_encontrado[]`. El modelo no
   devuelve `id`, `documento`, `archivo`, `total_paginas` ni valores extraídos (CBR, ESAL).
2. **JSON final `indice_v2` (lo arma el script):** agrega el envoltorio (`caso_id`,
   `proyecto`, `esquema_version`), los metadatos de la entrada del manifiesto
   (`entrada_id`, `documento`, `archivo`, `archivo_original`, `formato_original`,
   `soporte`, `total_paginas` verificado con `pypdf`) y los `id` regenerados. Es el
   candidato en `data/raw/<caso_id>/` y, tras G1, el golden en `data/processed/`.

### Fragmento que devuelve el modelo (por PDF)

```json
{
  "rangos": [
    {
      "bloque": "calicatas_resumen",
      "pagina_inicio": 4,
      "pagina_fin": 5,
      "descripcion": "Tabla resumen de calicatas de subrasante",
      "evidencia": "Título o línea literal corta visible en el rango",
      "confianza": 0.9,
      "muestras": ["M-01", "M-02"]
    }
  ],
  "no_encontrado": ["canteras"]
}
```

| Campo | Tipo / regla |
|---|---|
| `rangos[]` | rangos localizados; puede venir vacío si no halló nada |
| `rangos[].bloque` | enum de la matriz documento→bloques de abajo; solo bloques aplicables al documento |
| `rangos[].pagina_inicio` / `pagina_fin` | enteros 1-based inclusive; `inicio <= fin` |
| `rangos[].descripcion` | texto corto de qué hay en el rango |
| `rangos[].evidencia` | cita o título literal corto visible en el rango (subtítulo, título de tabla u oración); apoyo para G1, no se contrasta automáticamente contra el PDF |
| `rangos[].confianza` | número 0–1 |
| `rangos[].muestras` | opcional: IDs visibles (ej. `C-03`); si falta, el script pone `[]`. No son valores extraídos |
| `no_encontrado[]` | bloques aplicables al documento que buscó y no están; sin duplicados ni bloques que también aparezcan en `rangos` |

### Matriz estricta documento → bloques

| Documento | Bloques aplicables |
|---|---|
| `estudio_suelos` | `calicatas_resumen`, `calicatas_anexo`, `canteras` |
| `estudio_trafico` | `trafico_imda_tasas`, `trafico_ee` |
| `estudio_canteras` | `canteras` |

Un bloque que no pertenece al documento es **error estructural**. Todos los bloques
aplicables deben quedar declarados: en `rangos` o en `no_encontrado`.

Notas de bloques (para el prompt y G1):

- `calicatas_resumen` cubre **todo** cuadro/tabla resumen de calicatas, sea de
  subrasante o de la capa de rodadura/superficie de la vía (si el documento trae
  ambas, como el Proyecto C, entran en el mismo bloque; la distinción se extrae
  después con `capa`). No incluye relatos de tramos ni conclusiones.
- `calicatas_anexo` cubre anexos de calicatas: perfiles/registros, cuadros por
  calicata, certificados de laboratorio y paneles fotográficos asociados. Puede ser
  un rango largo o varios rangos contiguos; si hay páginas intermedias de otro anexo,
  el modelo puede partirlo.
- `canteras` cubre la caracterización y evaluación de canteras: ubicación/acceso,
  potencia/rendimiento, tablas de ensayos (granulometría, límites, Proctor, CBR,
  sales, etc.), conclusiones/recomendaciones y anexos de canteras. Si el estudio de
  suelos trae un **estudio de canteras embebido** (Proyecto C, págs. 134–190), el
  bloque va en `estudio_suelos`. Si hay un `estudio_canteras` aparte (Proyecto A,
  18 págs.), va en ese documento. En un `estudio_canteras` aparte también se admite
  como un solo rango continuo o varios.
- `trafico_imda_tasas` cubre lo necesario para recalcular el ESAL: cuadros de conteo, IMDA por
  tipo de vehículo, factores estacionales, tasas de crecimiento, proyección y censo de cargas.
  Suele repartirse en varios rangos. Se necesita **siempre**, porque el ESAL se recalcula aunque
  el estudio lo traiga.
- `trafico_ee` cubre la sección donde se calculan o presentan los EE/ESAL. Si el estudio solo
  llega a conteos, IMDA y proyecciones (Proyecto B), va en `no_encontrado`: es una advertencia
  de cobertura, no un error.

### JSON final `indice_v2` (candidato/golden)

Ejemplo ilustrativo del Proyecto A (las páginas son referencia conocida; no se siembran
en el prompt). En la v2, si el origen es un `.docx` normalizado, `archivo` es el PDF normalizado,
`archivo_original` el `.docx` y `soporte: "pdf_normalizado"`:

```json
{
  "caso_id": "caso_01",
  "proyecto": "Proyecto A",
  "esquema_version": "indice_v2",
  "documentos": [
    {
      "documento": "estudio_suelos",
      "entrada_id": "E01",
      "archivo": "INFORME  DE SUELOS-samana ok.pdf",
      "archivo_original": null,
      "formato_original": "pdf",
      "soporte": "pdf",
      "total_paginas": 47,
      "rangos": [
        {
          "id": "suelos_calicatas_resumen_01",
          "bloque": "calicatas_resumen",
          "pagina_inicio": 13,
          "pagina_fin": 16,
          "descripcion": "Cuadros de clasificación de suelos (LL, IP, pasa 200, SUCS, AASHTO)",
          "evidencia": "CUADROS DE CLASIFICACIÓN DE SUELOS",
          "confianza": 0.9,
          "muestras": ["C-03", "C-05"]
        },
        {
          "id": "suelos_calicatas_anexo_01",
          "bloque": "calicatas_anexo",
          "pagina_inicio": 17,
          "pagina_fin": 37,
          "descripcion": "Descripciones por calicata (evaluación de subrasante) y perfiles",
          "evidencia": "CALICATA C-03 EVALUACIÓN DE SUB RASANTE",
          "confianza": 0.85,
          "muestras": []
        },
        {
          "id": "suelos_calicatas_resumen_02",
          "bloque": "calicatas_resumen",
          "pagina_inicio": 42,
          "pagina_fin": 43,
          "descripcion": "Proctor y CBR (MDS, OCH, CBR 95 % y 100 %)",
          "evidencia": "DETERMINACIÓN DEL VALOR RELATIVO DE SOPORTE",
          "confianza": 0.9,
          "muestras": ["C-49"]
        }
      ],
      "no_encontrado": ["canteras"]
    },
    {
      "documento": "estudio_trafico",
      "entrada_id": "E02",
      "archivo": "2. ESTUDIO DE TRAFICO.pdf",
      "archivo_original": null,
      "formato_original": "pdf",
      "soporte": "pdf",
      "total_paginas": 83,
      "rangos": [
        {
          "id": "trafico_trafico_imda_tasas_01",
          "bloque": "trafico_imda_tasas",
          "pagina_inicio": 19,
          "pagina_fin": 19,
          "descripcion": "IMDA por tipo de vehículo, estación 01",
          "evidencia": "Índice Medio Diario Anual (IMD) – Estación 01",
          "confianza": 0.9,
          "muestras": []
        },
        {
          "id": "trafico_trafico_ee_01",
          "bloque": "trafico_ee",
          "pagina_inicio": 56,
          "pagina_fin": 59,
          "descripcion": "Sección de ejes equivalentes y ESAL",
          "evidencia": "2.4 EJES EQUIVALENTES",
          "confianza": 0.9,
          "muestras": []
        },
        {
          "id": "trafico_trafico_imda_tasas_02",
          "bloque": "trafico_imda_tasas",
          "pagina_inicio": 66,
          "pagina_fin": 68,
          "descripcion": "Proyección con y sin proyecto y tasas de crecimiento",
          "evidencia": "Tasa de Crecimiento tráfico ligero",
          "confianza": 0.9,
          "muestras": []
        }
      ],
      "no_encontrado": []
    },
    {
      "documento": "estudio_canteras",
      "entrada_id": "E03",
      "archivo": "dCANTERAS PARA SUBBASE Y BASE SEMENTERIO LA SAMNA.pdf",
      "archivo_original": null,
      "formato_original": "pdf",
      "soporte": "pdf",
      "total_paginas": 18,
      "rangos": [
        {
          "id": "canteras_canteras_01",
          "bloque": "canteras",
          "pagina_inicio": 9,
          "pagina_fin": 14,
          "descripcion": "Caracteristicas de las canteras Sinchao, La Samana y Castorcancha y conclusiones",
          "evidencia": "CARACTERISTICAS DE LA CANTERA SINCHAO",
          "confianza": 0.9,
          "muestras": ["C-1", "C-2", "C-3"]
        }
      ],
      "no_encontrado": []
    }
  ]
}
```

| Campo | Tipo / regla | Origen |
|---|---|---|
| `caso_id` | `"caso_01"` (carpeta del caso en `G:` → `casos/caso_01` / `data/raw/`) | script |
| `proyecto` | `"Proyecto A"` (alias anonimizado; ver `docs/04_casos_evaluacion.md`) | script |
| `esquema_version` | `"indice_v2"` | script |
| `documentos[]` | una entrada por documento **principal** del manifiesto, en orden `estudio_suelos`, `estudio_trafico` y `estudio_canteras` (si es documento aparte; si está embebido en suelos, no hay entrada propia) | script (manifiesto) |
| `documentos[].documento` | `estudio_suelos` \| `estudio_trafico` \| `estudio_canteras` | script (manifiesto) |
| `documentos[].entrada_id` | id de la entrada `principal` en el manifiesto (trazabilidad) | script (manifiesto) |
| `documentos[].archivo` | nombre exacto del PDF indexado: original si ya era PDF, o PDF normalizado si venía de `.docx` | script |
| `documentos[].archivo_original` | `null` si el original ya era PDF; si no, nombre del archivo original (p. ej. `.docx`) | script |
| `documentos[].formato_original` | `pdf` \| `docx` | script |
| `documentos[].soporte` | `pdf` (original) \| `pdf_normalizado` (convertido desde `.docx`) | script |
| `documentos[].total_paginas` | entero > 0, igual al conteo real de `pypdf` del PDF indexado | script |
| `documentos[].rangos[].id` | único; `{suelos\|trafico\|canteras}_{bloque}_{NN}` con NN de 2 dígitos desde `01` por (documento, bloque), ordenado por página | script (ignora el del modelo) |
| `documentos[].rangos[].bloque` | enum de la matriz | modelo (validado) |
| `documentos[].rangos[].pagina_inicio` / `pagina_fin` | enteros 1-based inclusive; `1 <= inicio <= fin <= total_paginas` | modelo (validado) |
| `documentos[].rangos[].descripcion` | texto no vacío | modelo (validado) |
| `documentos[].rangos[].evidencia` | texto no vacío, literal y corto; apoyo para G1 | modelo (validado) |
| `documentos[].rangos[].confianza` | número 0–1 | modelo (validado) |
| `documentos[].rangos[].muestras` | lista de strings; ausente/`null` → `[]` | modelo/script |
| `documentos[].no_encontrado[]` | solo bloques aplicables al documento; sin duplicados ni bloques presentes en `rangos` | modelo (validado) |

**Por qué la evidencia no se verifica automáticamente en el flujo:** el modelo recibe el PDF
nativo (con visión), así que puede citar un título o línea aunque la página sea escaneada.
`pypdf` solo lee la capa de texto, que en escaneados no existe; contrastar la cita con
`pypdf` daría falsos negativos. La coherencia de la evidencia la juzga G1 abriendo el PDF si
lo necesita. Un tester futuro podría informar coincidencia/sin capa de texto, pero no es
parte del flujo ni bloquea.

**Validación estructural mínima (en flujo, sin LLM; salvaguarda antes de 1.7.B):**

1. **Normalización previa:** quitar fences Markdown si el modelo las agrega y parsear JSON;
   convertir páginas/confianza numéricas que lleguen como texto (`"7"` → `7`, `"0.9"` → `0.9`);
   `muestras` ausente o `null` → `[]`; recortar espacios. Lo que no se pueda normalizar es error.
2. **Errores que bloquean el paso a 1.7.B:** JSON inválido; campo faltante, tipo incorrecto o
   campo extra; enum inválido; `esquema_version` distinto de `indice_v2`; `id` repetido;
   páginas fuera de `1..total_paginas` o `inicio > fin`; rangos desordenados; bloque no
   aplicable al documento; bloque en `no_encontrado` inaplicable, duplicado o también
   presente en `rangos`; bloque aplicable sin declarar (no está ni en `rangos` ni en
   `no_encontrado`); `descripcion` o `evidencia` vacías; `total_paginas` distinto del
   conteo real del PDF indexado cuando se verifica con `--caso-dir`/`--pdf-dir`;
   `documentos[]` que no coincide con los `principal` del manifiesto cuando se pasa
   `--manifiesto` (documento faltante/sobrante, `archivo`, `formato_original` o
   `soporte` incoherentes).
3. **Advertencias de cobertura (no bloquean; van a G1):** `estudio_suelos` sin
   `calicatas_resumen` o sin `calicatas_anexo` (listados en `no_encontrado`), o
   `estudio_trafico` sin `trafico_ee` o sin `trafico_imda_tasas` (sin este último no se
   puede recalcular el ESAL). `canteras` en `no_encontrado` es válido: en el
   Proyecto A se espera en `estudio_suelos` (la cantera está en el `estudio_canteras`
   aparte) y en `estudio_canteras` es el bloque que debe encontrarse. En el Proyecto B
   `trafico_ee` en `no_encontrado` es una advertencia esperada (el estudio no trae EE).
   La cobertura se juzga con el manifiesto y G1, no se rellena con `output/`.
4. **No se hace:** verificación de `evidencia` contra la capa de texto, ni juicio de contenido
   (CBR, ESAL, etc.). El índice no tiene campos para valores; un campo extra es error.
5. **Orden y `id`:** el script ordena `rangos` por `pagina_inicio` (y `pagina_fin`) y regenera
   los `id` por bloque; no confía en el orden ni en los `id` del modelo.

**Referencia del Proyecto A (para evaluar recall/G1, no para sembrar el prompt):**
`estudio_suelos` (47 pág.) no tiene una tabla resumen única: la Tabla 01 de la
memoria se arma uniendo dos bloques de cuadros, ambos `calicatas_resumen`:
**páginas 13–16** («Cuadros de clasificación de suelos»: LL, IP, % pasa 200, SUCS,
AASHTO; 45 calicatas C-01..C-12 y C-19..C-51) y **páginas 42–43** (CBR/Proctor:
MDS, OCH, CBR 95 % y 100 %; C-49 en pág. 43). `calicatas_anexo`: descripciones
por calicata («CALICATA C-xx EVALUACIÓN DE SUB RASANTE», págs. 17–37). Las págs.
7–8 son mapas/geología (no tabla) y las 44–45 son sales solubles (el rótulo
“CANTERA DE AFIRMADO MIRAFLORES” de la pág. 45 no es un estudio de cantera).
`canteras` en el estudio de suelos debe quedar `no_encontrado` (la cantera está en
el `estudio_canteras` del input). `estudio_trafico`: sección de ejes equivalentes/ESAL
alrededor de 56–59 (Tablas 44–50, `2.4 EJES EQUIVALENTES`, `1.1.13 Estimación del
ESAL`, E.E totales 373,823 en pág. 56) y, para `trafico_imda_tasas`, IMDA por estación
desde la 19 (E-01), resumen en 45, y proyección y tasas en 66–68. `estudio_canteras` (18 pág.): tablas por
cantera en 9–12 (Sinchao p9, La Samaná p10, Castorcancha p11), conclusiones 13–14,
potencia/rendimiento 7–8; el rango exacto del bloque `canteras` se fija en G1 (puede
ser 9–14 o 7–14). Ver `docs/casos/caso_01_ancla.md` §3 y
`docs/04_casos_evaluacion.md` (referencias de los Proyectos B y C).

### Crudos de auditoría (versionados)

El script guarda una respuesta cruda por documento en
`docs/runs/indice_<caso_id>_<documento>_raw.json` (p. ej.
`indice_caso_01_estudio_suelos_raw.json`), con: `caso_id`, `documento`, `archivo`,
`modelo`, `fecha_utc`, `uso` (si la API lo devuelve), `respuesta_cruda` (texto tal cual
del modelo) y `json_parseado` (o `null` si no parseó). No guarda la API key. Como
`.gitignore` solo ignora `docs/runs/*.log`, estos `.json` quedan versionados como
evidencia de auditoría. El manifiesto de ingesta se guarda en
`docs/runs/<caso_id>_manifiesto_entradas.json`.

### Golden set del índice (se construye a la par, S4 + G1)

El golden del **índice de localización** es el conjunto de rangos/páginas que se valida manualmente en G1; es distinto del golden de **datos** (`proyecto_a.json`, que
guarda los valores). Hay un golden de índice por caso: `data/processed/indice_proyecto_a.json`,
`indice_proyecto_b.json`, `indice_proyecto_c.json`. Flujo (se repite por caso):

1. La ingesta deja `docs/runs/<caso_id>_manifiesto_entradas.json`. El locator produce el
   candidato en `data/raw/<caso_id>/indice_proyecto_<letra>.json` (ignorado) y
   `scripts/00b_validar_indice.py` corre el chequeo estructural; si hay errores, se corrige
   o se vuelve a correr antes de G1.
2. Marlon revisa manualmente si los rangos tienen sentido (G1). Las advertencias de
   cobertura también las juzga él.
3. **Si dice “sí”:** ese mismo JSON se promueve tal cual a
   `data/processed/indice_proyecto_<letra>.json` (golden del índice, versionado) y se usa
   como entrada de 1.7.B.
4. **Si dice “no”:** Marlon dicta el rango/página verdadera; se registra la corrección en
   `docs/runs/indice_proyecto_<letra>_correcciones.md` (bloque, páginas predichas, páginas
   verdaderas, tipo de error: omisión / límite / bloque equivocado / falso positivo /
   `no_encontrado` incorrecto), se ajusta el **prompt o la lógica general** (nunca
   sembrando páginas del Proyecto A en el prompt) y se vuelve a correr hasta que G1 diga
   “sí”. Recién entonces se promueve a golden.

**Comparación del índice (para medir y re-ejecutar sin que sea frágil):**

- Se compara por `(documento, bloque)` el **conjunto de páginas** cubierto por los rangos
  predichos (`P`) contra el golden (`G`): rangos adyacentes partidos o unidos que cubran
  las mismas páginas son equivalentes (7–7 + 8–8 ≡ 7–8).
- `recall = |G ∩ P| / |G|`; `precision = |G ∩ P| / |P|`; `exacto = (P == G)`.
  Para bloques `no_encontrado`, `P = ∅` y se exige que el golden también lo sea.
- **No** se comparan `id`, `descripcion`, `confianza` ni la redacción de `evidencia`
  (pueden variar entre corridas/modelos); la evidencia es apoyo para G1 y no se contrasta
  automáticamente contra el PDF.
- Cobertura mínima del Proyecto A para el golden: `estudio_suelos` con
  `calicatas_resumen` (páginas 13–16 y 42–43; dos rangos) y `calicatas_anexo`
  (~17–37) y `canteras` en `no_encontrado`; `estudio_trafico` con `trafico_ee`
  (~56–59); `estudio_canteras` con `canteras` (rango a fijar en G1; tablas 9–12,
  conclusiones 13–14); y `trafico_imda_tasas` (19, 45 y 66–68 como mínimo).
- El golden del índice es la referencia de evaluación S4 para el locator (recall de
  páginas clave) y se amplía con los nuevos casos (Proyectos B y C) cuando se corra
  1.7.A sobre ellos; no se sobrescribe el golden de datos.

## JSON de suelos

La tabla «Tabla 01. Resultados de EMS - Subrasante» es una **vista directa** de
`calicatas[]`: no hace falta guardar títulos, orden de columnas ni colores en el
JSON; el renderer arma la tabla con estos campos, en este orden:

| Columna de la tabla | Campo en `calicatas[]` | Tipo |
|---|---|---|
| Muestra | `calicata` | string (`C-03`…`C-49`) |
| Límites % — LL | `ll` | number (%) |
| Límites % — IP | `ip` | number (%) |
| Malla 200 % | `pasa_200` | number (%) |
| Clasificación — SUCS | `sucs` | string |
| Clasificación — AASHTO | `aashto` | string |
| Proctor — MDS (gr/cm³) | `mds` | number |
| Proctor — OCH (%) | `och` | number |
| CBR 0.1" 95 (%) | `cbr_95` | number (%) |

Campos de identidad y capa:

| Campo | Tipo / regla |
|---|---|
| `capa` | `"subrasante"` \| `"capa_rodadura"` (superficie de la vía). Default `"subrasante"`; el Proyecto A solo tiene subrasante |
| `muestra` | string o `null` (p. ej. `"M-1"`, `"E-02"`); puede repetirse entre capas/estratos |
| `estrato` | string o `null` (p. ej. `"E-02"`, `"E-03"`) |

- **Unicidad:** un registro se identifica por `(capa, calicata, muestra, estrato)`, no
  por `calicata` sola. Un mismo ID de calicata puede traer muestras de subrasante y de
  capa de rodadura (Proyecto C: C-03, C-05, C-06 y C-08 aparecen en ambas tablas) o
  varios estratos con Proctor/CBR propio (Proyecto B). No pisar ni fusionar registros.
- **Tabla de capa de rodadura:** si el EMS trae un cuadro resumen de la superficie de
  la vía / capa de rodadura existente, sus muestras van a `calicatas[]` con
  `capa: "capa_rodadura"` (misma estructura). Sirven como material candidato a
  estabilizar (ver reglas: situación 1b).
- **Regla de gobierno (propuesta):** para evaluar una calicata de subrasante con
  varios estratos/muestras se toma la de **menor `cbr_95`** como muestra crítica y se
  conservan todas; si la fuente declara otra capa de diseño, se registra en una nota.
  Confirmar con el especialista en la Fase 1.

Reglas de la vista:

- `null` = celda vacía / no informada; nunca `0` ni un valor inventado.
- El orden del array es el de la muestra; si no, se ordena por número de `calicata`.
- El resaltado rojo de la tabla (CBR95 < 6: C-03 y C-05) **no se extrae**: lo deriva
  `rules.py` a partir de `cbr_95`.
- `provenance` no se muestra en la tabla, pero viaja en cada registro para auditoría.

Forma del JSON (cabecera + documento + registros; los 17 registros completos están
en `data/processed/proyecto_a.json`):

```json
{
  "proyecto": "Proyecto A",
  "caso_id": "caso_01",
  "solucion_pedida": "mejoramiento",
  "documentos": {
    "estudio_suelos": {
      "archivo": "INFORME DE SUELOS-samana ok.pdf",
      "paginas": 47,
      "calicatas_declaradas": 51,
      "calicatas_en_texto": 32,
      "frase_declarada": "treinta y dos (51)",
      "calicatas_con_datos": 17,
      "ubicacion_mencionada": "reservorio en otra provincia/región",
      "nota": "El texto y el número de calicatas no coinciden; además hay párrafos de otro proyecto (reservorio)."
    }
  },
  "calicatas": [
    {
      "calicata": "C-03",
      "capa": "subrasante",
      "ll": 38.0,
      "ip": 23.22,
      "pasa_200": 69.2,
      "sucs": "CL",
      "aashto": "A-6(7)",
      "mds": 1.59,
      "och": 17.4,
      "cbr_95": 5.73,
      "provenance": {
        "documento": "estudio_suelos",
        "pagina": 13,
        "metodo": "texto",
        "confianza": 0.98,
        "fuentes": [
          {"campos": ["ll", "ip", "pasa_200", "sucs", "aashto"], "pagina": 13, "metodo": "texto"},
          {"campos": ["mds", "och", "cbr_95"], "pagina": 42, "metodo": "texto"}
        ],
        "coincide_certificado": null
      }
    }
  ]
}
```

`provenance` por registro lleva `documento`, `pagina` (página principal),
`metodo`, `confianza`, `coincide_certificado` y, cuando el registro se arma uniendo
más de una tabla, `fuentes[]` con `{campos, pagina, metodo}` por grupo de campos.
En el Proyecto A la clasificación sale de las págs. 13–16 y MDS/OCH/CBR 95 de las
págs. 42–43 (C-49 en la 43); el método es `texto` (no OCR).

Campos opcionales del contrato que esta tabla no usa (`pasa_4`, `cbr_100`,
humedad natural, progresiva/coordenadas/profundidad/estrato): se omiten o van en
`null` mientras la fuente no los traiga. Se elige una sola forma (omitir o poner `null`) y
se usa igual en todos los registros; se fija al escribir los modelos (Fase 1.1).

## JSON base de extracción: `resultados_ems` (Tabla EMS de la memoria)

El JSON base de la extracción es `resultados_ems`. Las decisiones (CBR de diseño, reúso,
escenario, cantera) se calculan después en `rules.py` y **no** se guardan en él. Su vista es la
«Tabla 01. Resultados de EMS - Subrasante» de la memoria, el primer entregable visible.

- **Estructura del JSON base:** encabezado (`caso_id`, `proyecto`,
  `esquema_version: "resultados_ems_v1"`, `documento_fuente`) + filas de la tabla.
  Cada fila: `calicata`, `capa` (`subrasante` | `capa_rodadura`), `ll`, `ip`,
  `pasa_200`, `sucs`, `aashto`, `mds`, `och`, `cbr_95`, `provenance` (+ opcionales
  `humedad`, `cbr_100`, `muestra`, `estrato`). En el golden del Proyecto A este JSON
  base se materializa en `calicatas[]` (subrasante); `canteras[]` es la tabla EMS
  análoga de canteras (Tabla 03) y `trafico` va aparte. La vista renderizada de
  `calicatas[]` es la **Tabla 01** (`tabla_ems_v1`).
- **Nombre de la tabla:** `tabla_ems` (versión `tabla_ems_v1` para el Proyecto A;
  se amplía con las columnas que pidan B/C: Humedad %, CBR 100 %, etc.).
- **Columnas Proyecto A (en orden):** Muestra, Límites % — LL, Límites % — IP,
  Malla 200 %, Clasificación — SUCS, Clasificación — AASHTO, Proctor — MDS
  (gr/cm³), Proctor — OCH (%), CBR 0.1" 95 (%). Pie: «Fuente: Resultados de EMS
  del cliente».
- **Regla de filas:** calicatas con clasificación **y** Proctor/CBR numérico, unidas por código
  y en orden ascendente. En el Proyecto A da 17 filas de 51 declaradas; el detalle está en
  `docs/casos/caso_01_ancla.md` §2.2. Pendiente de confirmar en G1 (A-02).
- **Formato:** LL, IP, malla 200, OCH y CBR 95 con 2 decimales; MDS con 3;
  SUCS/AASHTO como texto; `null` si falta un dato (no inventar). Cualquier
  diferencia contra la imagen de la memoria se lista como pregunta G1 (en A:
  C-05 SUCS `SC` en EMS vs `CL` en la memoria).
- **No confundir:** Tabla 02 (Categoría de Sub Rasantes) es tabla normativa del
  MTC; Tabla 03 (Características del material de cantera) es de canteras;
  `trafico` (EE/ESAL) es otra fuente. El detalle del Proyecto A está en
  `docs/casos/caso_01_ancla.md`.

## JSON de tráfico

`trafico` guarda solo lo que dice el estudio:

| Campo | Tipo / regla |
|---|---|
| `esal` | number o `null` si el estudio no lo trae. Nunca se llena desde la memoria |
| `tipo_calculado` | modo que usó el estudio (`flexible/semirrígido`, `concreto`) o `null` |
| `detalle[]` | por vehículo: `tipo`, `factor_equivalencia`, `fc`, `fd`, `fp`, `ee`. Vacío si no hay sección de EE |
| `estacion_diseno` | estación o tramo que gobierna (la de mayor ESAL o, sin ESAL, la de mayor IMDA) |
| `imda[]` | por vehículo: `codigo`, `publicado`, `recalculado`, `con_proyecto` (o `null`) |
| `ambos_sentidos` | `true` / `false` |
| `tasas` | `ligeros`, `pesados` (fracción anual) |
| `censo_cargas` | pesos por eje medidos o `null` |
| `provenance` | documento, páginas, método, confianza |

El golden del Proyecto A hoy solo tiene `esal`, `tipo_calculado` y `detalle[]`. `imda[]` y
`tasas` se agregan al cerrar 1.7.B, tras G1.

## Cálculo del ESAL

Función determinista `calcular_esal` en `domain/`. Reglas por fuente, golden completo y
contraste: `docs/casos/caso_02_esal.md`.

```text
EE_i = IMDA_i × 365 × Fd × Fc × Fp × Fvp_i × Fca_grupo(i)
Fca  = ((1 + r)^n − 1) / r        ESAL = Σ EE_i
```

| Parámetro | Valor en estabilización |
|---|---|
| Modo | `flexible` (también adoquín); `concreto` solo para rígido |
| `n` | 10 años |
| `Fd×Fc` | 0.50 en camino vecinal de 1 calzada, 2 sentidos y 1 carril por sentido |
| `Fp` | 1.0, salvo que el estudio traiga el dato |
| `r` | tasas del estudio, por grupo |
| `Fvp` sin censo de cargas | N2 0.0169 · C2 4.503654 · C3 3.284580, con `supuesto_fvp` |
| `IMDA` | `max(publicado, recalculado)` con `discrepancia_imda` si difieren > 1 veh/día o > 1 % |

**Qué valor se usa en el diseño:**

| Situación | `esal_diseno` | `origen` | Qué se registra |
|---|---|---|---|
| El estudio trae ESAL | el del estudio | `estudio` | recálculo y diferencia, como observación para G1 |
| No trae ESAL, pero sí IMDA y tasas | el de Python | `calculado` | supuestos usados |
| No trae ESAL ni IMDA o tasas | `null` | — | `pedir_dato` |
| Trae ESAL, pero no IMDA o tasas | el del estudio | `estudio` | observación «no se pudo contrastar» |

Salida `resultado_esal` (no forma parte del JSON extraído): `esal_diseno`, `origen`,
`esal_estudio`, `esal_recalculado`, `diferencia_pct`, `desglose[]`, `supuestos[]`,
`discrepancias[]`.

**Goldens:** Proyecto A → `esal_diseno` 373,823, origen `estudio`. Proyecto B → 228,586.24
(228,586), origen `calculado`.

## JSON de canteras (documento aparte o sección del estudio de suelos)

El **estudio de canteras** entra cuando hay que reemplazar suelo que no cumple reúso
o cuando se quiere evaluar material de préstamo. Puede llegar de tres formas
(`documentos.estudio_canteras.origen`):

| `origen` | Qué significa | `archivo` / `paginas` |
|---|---|---|
| `documento_aparte` | PDF/DOCX de canteras independiente (Proyecto A: 18 pág., 3 canteras) | nombre del PDF principal / total o rango |
| `seccion_estudio_suelos` | Sección de canteras embebida en el PDF de suelos (Proyecto C: `ESTUDIO Y EVALUACION DE CANTERAS`, págs. 134–190) | nombre del PDF de suelos / rango `"134–190"` |
| `solo_memoria` | No hay estudio de canteras en `input/`; solo un resumen en la memoria (no es fuente primaria de datos; es indicio para preguntar) | `null` / `null` (`adjunto: false`) |

**Regla de fuente:** solo `documento_aparte` y `seccion_estudio_suelos` cuentan como
“hay datos de cantera” para la situación 2. `solo_memoria` **no** cuenta: se registra
discrepancia y `pedir_dato` (el dato de la memoria no es fuente primaria).

`canteras[]` reutiliza las columnas de la Tabla 01 (la tabla de canteras es la
misma tabla de ensayos) más `cantera` y `muestra`. Un mismo estudio puede traer
**varias canteras** (Proyecto A: Sinchao, La Samaná y Castorcancha; 3 muestras cada
una); todas se guardan en `canteras[]` y la memoria decide cuál usa
(`documentos.estudio_canteras.seleccion_memoria`).

| Columna de la tabla | Campo en `canteras[]` | Tipo |
|---|---|---|
| Cantera | `cantera` | string (nombre normalizado: `Sinchao`, `La Samaná`, `Castorcancha`) |
| Muestra | `muestra` | string normalizado (`C-01`…`C-03`; la fuente puede escribir `C-1`) |
| Límites % — LL | `ll` | number (%) |
| Límites % — IP | `ip` | number (%) |
| Malla 200 % | `pasa_200` | number (%) |
| Clasificación — SUCS | `sucs` | string o `null` si la fuente no la trae |
| Clasificación — AASHTO | `aashto` | string (normalizado `A-1-b(0)`) |
| Proctor — MDS (gr/cm³) | `mds` | number |
| Proctor — OCH (%) | `och` | number |
| CBR 0.1" 100 (%) | `cbr_100` | number opcional cuando la fuente lo trae |
| CBR 0.1" 95 (%) | `cbr_95` | number (%) |

Forma en el JSON (extracto de una muestra; el golden tiene las 9 muestras, 3 por
cantera):

```json
{
"documentos": {
  "estudio_canteras": {
    "origen": "documento_aparte",
    "archivo": "dCANTERAS PARA SUBBASE Y BASE SEMENTERIO LA SAMNA.pdf",
    "paginas": 18,
    "adjunto": true,
    "canteras_estudiadas": ["Sinchao", "La Samaná", "Castorcancha"],
    "fuente_datos": "estudio_canteras, paginas 9-12 (caracterizacion por cantera) y 13-14 (conclusiones)",
    "seleccion_memoria": "Sinchao",
    "nota": "Informe formal de canteras recibido como input. Caracteriza 3 canteras x 3 muestras... La Tabla 03 de la memoria (pag. 8) coincide con las muestras C-1..C-3 de Sinchao y solo usa esa cantera. ... El golden toma los valores de las tablas, no de las conclusiones."
  }
},
"canteras": [
  {
    "cantera": "Sinchao",
    "muestra": "C-01",
    "ll": 29.02,
    "ip": 6.16,
    "pasa_200": 7.48,
    "sucs": null,
    "aashto": "A-1-b(0)",
    "mds": 2.15,
    "och": 6.5,
    "cbr_95": 44.0,
    "cbr_100": 66.14,
    "provenance": {
      "documento": "estudio_canteras",
      "pagina": 9,
      "metodo": "texto",
      "confianza": 0.97,
      "coincide_certificado": null
    }
  }
]
}
```

- Si la fuente no trae SUCS, `sucs` es `null`; no se inventa. El estudio de canteras
  del Proyecto A no trae columna SUCS (solo AASHTO).
- **Valores:** el golden toma los de las **tablas de caracterización** por cantera
  (pág. 9 Sinchao, 10 La Samaná, 11 Castorcancha), no los de las conclusiones (pág. 13),
  que mezclan CBR 100 % con el requisito y tienen valores de La Samaná que no cuadran
  (27.64/27.60 vs 41.89/41.90/42.02 en la tabla). Esa inconsistencia va a la nota y a
  discrepancias.
## Procedencia

Todo registro lleva `provenance`: `documento`, `pagina`, `metodo` (`texto`, `ocr` o `manual`),
`confianza` (0–1), `coincide_certificado` (`true`, `false` o `null` si no se comparó) y
`fuentes[]` cuando une más de una tabla.

## Validación de la extracción (parte del cierre de la extracción)

La extracción no termina cuando el modelo devuelve texto: cierra cuando el
candidato pasa estas comprobaciones deterministas (y si no, va con observación
a G1):

- Esquema válido (campos y tipos del contrato; `null` donde no hay dato).
- Procedencia completa por registro (documento, página, método, confianza; y
  `fuentes[]` cuando el registro une varias tablas).
- Evidencia: la página citada existe y pertenece a las páginas seleccionadas.
- Conteos y coherencia: 17/17 calicatas del Proyecto A (o diferencia explicada
  contra lo declarado); 9/9 muestras de canteras del `estudio_canteras` (3 canteras ×
  3; Sinchao 3/3 coincide con la Tabla 03 de la memoria); IDs únicos por
  `(capa, calicata, muestra, estrato)`; ΣEE = `trafico.esal` cuando el estudio lo trae (373,823 en el Proyecto A).
  En el Proyecto B son 43 calicatas (varias con más de un estrato); en el Proyecto C
  son 8 de subrasante y 4 de capa de rodadura (los IDs C-03/05/06/08 se repiten entre
  capas, es válido).
- **Fuente primaria del dato:** `trafico.esal` sale solo de `estudio_trafico` (`null` si no lo
  trae); los
  datos de cantera salen de `estudio_canteras` o de la sección de canteras de
  `estudio_suelos`. Si el valor solo está en memoria/presupuesto (`output/`), no se
  copia al golden de datos: queda como discrepancia a preguntar (`pedir_dato`).
  La memoria/presupuesto sí es la referencia de **salida** (formato y decisiones).
- Rangos plausibles (porcentajes 0–100, CBR > 0, MDS > 0).
- Confianza baja o campo crítico dudoso → observación y G1; no se promedia ni
  se redondea a un valor “creíble”.

## Reglas de dominio asociadas (deterministas, en `rules.py`)

- **Jerarquía de fuentes:** los estudios de `input/` son la fuente primaria de los
  datos; la memoria y el presupuesto de `output/` son el **entregable de referencia
  validado** que la herramienta debe reproducir (formato, estructura y decisiones).
  Si `output/` contradice a `input/` en un dato, no se copia en silencio: se
  registra pregunta G1 (error humano → se corrige la salida; decisión → se
  documenta el criterio/parámetro). Si el dato crítico solo aparece en `output/`,
  falta fuente → `pedir_dato`.
- **Dato crítico faltante** (CBR, clasificación, límites, MDS/OCH) → observación y
  `pedir_dato`; nunca asumir. En tráfico, el dato crítico es el IMDA por tipo y las tasas, no la
  sección de EE.
- **Resumen ≠ certificado** → manda el certificado y se registra la observación.
- **CBR95 ≥ 6.0 %** → calicata **apta**; el suelo propio sirve y no se le evalúan
  los criterios de reúso.
- **CBR95 < 6.0 %** → requiere mejoramiento. Se evalúa si el **mismo suelo** es
  apto para estabilizar/reutilizar:
  - `ip < 20.0` (%),
  - `pasa_200 < 35.0` (%),
  - clasificación AASHTO aceptable (lista configurable como constante; grupos
    exactos a confirmar con el especialista — en el Proyecto A: C-03 es A-6(7),
    C-05 es A-2-4(0) y la cantera Sinchao es A-1-b(0)).
  - Si cumple todo → **mejorable con su propio suelo** (situación 1; dosificación
    final a confirmar con ensayos de laboratorio).
  - Si falla algo → **requiere cantera**.
- **Capa de rodadura / superficie de la vía:** si el EMS trae
  muestras de la capa de rodadura/superficie (`capa: "capa_rodadura"`), se evalúan
  como material candidato a estabilizar in situ con los mismos criterios de reúso
  (IP < 20, pasa_200 < 35, AASHTO aceptable; el CBR alto suma, no reemplaza los
  criterios). Si alguna cumple y la subrasante no cumple reúso → **situación 1b**
  `reutiliza_material_existente_capa`; aprobación del especialista. Ejemplo: Proyecto
  C, capa de rodadura C-03/05/06/08 (GC-GM, A-1-b(0), IP 5.89–6.96, pasa 200
  28.76–32.20, CBR95 51–58 %).
- **Cantera:** se evalúa con los mismos criterios de reúso (IP < 20,
  pasa_200 < 35, AASHTO aceptable) y CBR suficiente (confirmar si se exige
  `cbr_95 >= 6.0`); si no cumple, se alerta y se busca otra cantera o se pide
  dato. Si el estudio trae varias canteras (Proyecto A: Sinchao, La Samaná,
  Castorcancha), se evalúan todas; la memoria elige una (`seleccion_memoria`).
- **Cuatro estados de escenario** (se mantienen las 3 situaciones + 1b):
  1. `mejorable_suelo_propio`: ninguna calicata requiere cantera (todas las que
     tienen CBR95 < 6 cumplen reúso con su subrasante).
  1b. `reutiliza_material_existente_capa`: la subrasante no cumple reúso, pero la capa
     de rodadura existente sí y se estabiliza in situ (con aprobación del especialista;
     se registra la decisión).
  2. `requiere_cantera_en_estudio`: alguna requiere cantera y hay datos de cantera
     **en los estudios de entrada** (`estudio_canteras` como documento aparte o
     sección de canteras dentro de `estudio_suelos`) y la cantera cumple. Un resumen
     en la memoria (`solo_memoria`) **no** cuenta para esta situación.
  3. `requiere_cantera_sin_estudio`: alguna requiere cantera y **no** hay datos de
     cantera en los estudios de entrada (o solo hay un resumen en memoria) → alerta
     al especialista, discrepancia documental y solicitar `estudio_canteras` al
     prospector (`pedir_dato`); cuando llegue el documento se re-evalúa.
- **Aprobación humana**: el reemplazo con cantera y el uso de la capa de rodadura
  (1b) los aprueba el especialista; el sistema recomienda/alerta y deja la decisión
  registrada (G1/G2).
- **Decisión de expediente** (prioridad): `pedir_dato` (falta crítico, escenario 3 sin
  cantera o contradicción que impide saber el material) > `resolver_discrepancias`
  (discrepancias abiertas) > `paso_a_diseno`.

El resultado esperado de cada caso está en `docs/04_casos_evaluacion.md`.

## Discrepancias: dos momentos

El LLM extrae los datos con su fuente; Python compara con reglas fijas y guarda ambos valores. Una
diferencia nunca se corrige sola: en G1 el analista elige el valor válido.

Orden: extracción → discrepancias de estudios → G1 → datos saneados → reglas. Cada discrepancia
guarda `valores[]` (cada uno con su fuente), `estado` (`abierta` / `resuelta`), `valor_elegido`,
`motivo`, `rol` y `fecha`. Si ningún valor sirve, el analista registra `pedir_dato`. Las reglas no
corren con una discrepancia abierta en un dato que ellas usan.

| Momento | Regla | Proyecto A |
|---|---|---|
| **Estudios** (antes de diseñar → G1) | Cantidad declarada en letras, en cifras y contada | (1) «treinta y dos (51)» |
| | Lugar citado frente al lugar del proyecto | (2) reservorio de otra región |
| | Declarado frente a encontrado con datos | (3) 51 frente a 17 |
| **Entregables** (antes de G2) | Cada hoja del presupuesto frente al diseño: espesor, cemento, equipo, aditivo | (4) y (5) hojas de 15 y 17 cm |
| | Entrada de WinDepav frente a su resultado | (6) E 633 frente a 857.6 |

Las diferencias entre resumen y certificado y entre ESAL del estudio y recalculado se registran como
observaciones. Solo las de **estudios** entran a `expediente.json` y deciden si se diseña. Las de
**entregables** bloquean la entrega. En el Proyecto A, 4–6 se prueban contra los entregables de
referencia; en un proyecto nuevo, contra los que genera el sistema.

## Contrato de colaboración (S11): validador → diseñador

Dos agentes que se comunican solo por archivos en `docs/runs/<caso_id>/`.

**`expediente.json`** — lo escribe el agente validador (02):

| Campo | Contenido |
|---|---|
| `esquema_version` | `"expediente_v1"` |
| `caso_id`, `proyecto`, `solucion_pedida` | cabecera |
| `calicatas_criticas[]` | calicata, CBR95, IP, pasa 200, AASHTO, criterio que falla |
| `cbr_diseno` | valor y regla usada, o `null` si G1 no lo confirmó |
| `esal` | `resultado_esal` completo |
| `escenario` | uno de los cuatro estados |
| `canteras_aptas[]` | cantera, muestras y resumen de cumplimiento |
| `observaciones[]`, `discrepancias[]` | con detalle, fuente y estado; las resueltas, con el valor elegido y el motivo de G1 |
| `decision` | `pedir_dato`, `resolver_discrepancias` o `paso_a_diseno` |
| `aprobacion_g1` | estado, rol y fecha; `null` si está pendiente |

**`reporte_diseno.md`** — lo escribe el agente diseñador (03) con las pruebas de WinDepav que corrió
el analista. Lo revisa primero el analista y luego sustenta G2. Contiene: datos recibidos; alternativas
evaluadas con espesor, daño por fatiga y por compresión, y la corrida de WinDepav que lo
respalda; alternativa propuesta; supuestos; y lo que debe revisar G2.

Reglas:
- El diseñador solo trabaja si `decision` es `paso_a_diseno` y G1 aprobó. Si no, su reporte dice
  «no se diseña» y enumera lo que falta. Con los datos actuales, ese es el resultado correcto
  del Proyecto A (3 discrepancias de estudios abiertas).
- El diseñador no modifica `expediente.json`. Si encuentra un error, lo devuelve con el motivo.
- Todo número del reporte viene del expediente o de una corrida de WinDepav.

## Paquete de entrega: memoria y presupuesto

Son los entregables reales. Se generan en `salidas/<caso_id>/` (ignorado por git) a partir de
`expediente.json` y `reporte_diseno.md`.

| | Memoria de cálculo (PDF) | Presupuesto (Excel) |
|---|---|---|
| Contenido | Resumen ejecutivo, introducción, ubicación, objetivo, metodología y tráfico, Tabla 01, suelo de fundación, diseño con WinDepav, mezcla y cantera, presupuesto referencial, conclusiones | Resumen, insumos y APU del diseño elegido |
| Cifras | Las llena Python | Las llena Python sobre la plantilla vigente |
| LLM | Redacta los textos sin agregar cifras | No interviene ni recibe precios |

Datos que necesitan y aún no tienen campo ni fuente definida: área a intervenir (m²), dosis y tipo
de cemento, resistencia meta y precios.

## Otros bloques del golden del Proyecto A

- `documentos`: metadatos de estudio de suelos, estudio de tráfico y
  `estudio_canteras` (**entradas**; `estudio_canteras` es condicional) y de
  memoria de cálculo y presupuesto (**entregables de referencia validados /
  golden de salida en el Proyecto A; en producción son salidas del sistema**),
  incluidas sus inconsistencias conocidas.
- `windepav`: entrada y resultados de la corrida de referencia (20 cm, daños
  0.092 y 0.060) y su discrepancia entrada/resultados.
