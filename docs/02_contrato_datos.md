# 02 — Contrato de datos (v1 · foco estabilización de suelos)

Alcance v1: **resolver los casos de estabilización / mejoramiento de suelos**.
Los demás tipos de pavimento (rígido AASHTO 93, flexible, adoquinado y la
comparativa) quedan como fase posterior.

Campos que el agente debe devolver por calicata y por muestra de cantera,
validados y con procedencia. Sale del anexo D del contexto del caso.
`data/processed/proyecto_a.json` es la **salida dorada** y ya incluye los datos
disponibles de los anexos A–D más la Tabla 03 de canteras de la memoria (pág. 8).

## Contrato del índice de páginas (locator — primera pasada, 1.7.A)

El locator **no llena el contrato final**: produce un **índice estructurado de dónde mirar**.
Corre con el modelo barato (`gemini-3.5-flash-lite`) sobre cada PDF de entrada
(`estudio_suelos`, `estudio_trafico`, y `estudio_canteras` si existe como documento aparte),
y su candidato se guarda en `data/raw/indice_proyecto_a.json` (ignorado por git).
La extracción de valores es la segunda pasada (1.7.B) y ocurre solo después de validar este índice.

La salida está partida en dos piezas:

1. **Fragmento del modelo (por PDF):** solo `rangos[]` + `no_encontrado[]`. El modelo no
   devuelve `id`, `documento`, `archivo`, `total_paginas` ni valores extraídos (CBR, ESAL).
2. **JSON final `indice_v1` (lo arma el script):** agrega el envoltorio, los metadatos
   verificados con `pypdf` y los `id` regenerados. Es el candidato en `data/raw/` y, tras
   G1, el golden en `data/processed/`.

### Fragmento que devuelve el modelo (por PDF)

```json
{
  "rangos": [
    {
      "bloque": "calicatas_resumen",
      "pagina_inicio": 7,
      "pagina_fin": 8,
      "descripcion": "Tabla resumen de calicatas de subrasante",
      "evidencia": "Tabla 01. Resultados de EMS - Subrasante",
      "confianza": 0.9,
      "muestras": ["C-03", "C-05"]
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
| `estudio_trafico` | `trafico_ee` |
| `estudio_canteras` | `canteras` |

Un bloque que no pertenece al documento es **error estructural**. Todos los bloques
aplicables deben quedar declarados: en `rangos` o en `no_encontrado`.

### JSON final `indice_v1` (candidato/golden)

Ejemplo ilustrativo (las páginas son referencia conocida del Proyecto A; no se siembran en el prompt):

```json
{
  "proyecto": "Proyecto A",
  "esquema_version": "indice_v1",
  "documentos": [
    {
      "documento": "estudio_suelos",
      "archivo": "INFORME  DE SUELOS-samana ok.pdf",
      "total_paginas": 47,
      "rangos": [
        {
          "id": "suelos_calicatas_resumen_01",
          "bloque": "calicatas_resumen",
          "pagina_inicio": 7,
          "pagina_fin": 8,
          "descripcion": "Tabla resumen de calicatas de subrasante",
          "evidencia": "Tabla 01. Resultados de EMS - Subrasante",
          "confianza": 0.9,
          "muestras": ["C-03", "C-05"]
        },
        {
          "id": "suelos_calicatas_anexo_01",
          "bloque": "calicatas_anexo",
          "pagina_inicio": 13,
          "pagina_fin": 46,
          "descripcion": "Anexo: cuadros de clasificación y certificados por calicata",
          "evidencia": "CALICATA C-01",
          "confianza": 0.85,
          "muestras": []
        }
      ],
      "no_encontrado": ["canteras"]
    },
    {
      "documento": "estudio_trafico",
      "archivo": "2. ESTUDIO DE TRAFICO.pdf",
      "total_paginas": 83,
      "rangos": [
        {
          "id": "trafico_trafico_ee_01",
          "bloque": "trafico_ee",
          "pagina_inicio": 56,
          "pagina_fin": 59,
          "descripcion": "Sección de ejes equivalentes y ESAL",
          "evidencia": "2.4 EJES EQUIVALENTES",
          "confianza": 0.9,
          "muestras": []
        }
      ],
      "no_encontrado": []
    }
  ]
}
```

| Campo | Tipo / regla | Origen |
|---|---|---|
| `proyecto` | `"Proyecto A"` | script |
| `esquema_version` | `"indice_v1"` | script |
| `documentos[]` | una entrada por PDF procesado, en orden `estudio_suelos`, `estudio_trafico` (y `estudio_canteras` si existe) | script |
| `documentos[].documento` | `estudio_suelos` \| `estudio_trafico` \| `estudio_canteras` | script (mapa de entrada) |
| `documentos[].archivo` | nombre exacto del PDF | script |
| `documentos[].total_paginas` | entero > 0, igual al conteo real de `pypdf` | script |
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
   campo extra; enum inválido; `id` repetido; páginas fuera de `1..total_paginas` o
   `inicio > fin`; rangos desordenados; bloque no aplicable al documento; bloque en
   `no_encontrado` inaplicable, duplicado o también presente en `rangos`; bloque aplicable sin
   declarar (no está ni en `rangos` ni en `no_encontrado`); `descripcion` o `evidencia` vacías;
   `total_paginas` distinto del conteo real del PDF cuando se verifica con `--pdf-dir`.
3. **Advertencias de cobertura (no bloquean; van a G1):** `estudio_suelos` sin
   `calicatas_resumen` o sin `calicatas_anexo` (listados en `no_encontrado`), o
   `estudio_trafico` sin `trafico_ee`. `canteras` en `no_encontrado` es válido (en el
   Proyecto A es lo esperado en el estudio de suelos).
4. **No se hace:** verificación de `evidencia` contra la capa de texto, ni juicio de contenido
   (CBR, ESAL, etc.). El índice no tiene campos para valores; un campo extra es error.
5. **Orden y `id`:** el script ordena `rangos` por `pagina_inicio` (y `pagina_fin`) y regenera
   los `id` por bloque; no confía en el orden ni en los `id` del modelo.

**Referencia del Proyecto A (para evaluar recall/G1, no para sembrar el prompt):** resumen
de calicatas en páginas 7–8 (imagen, `ocr`); anexos/cuadros de clasificación y certificados
desde ~13 (puede devolver uno o varios rangos); `canteras` en el estudio de suelos debe quedar
`no_encontrado` (el resumen Sinchao está en la memoria pág. 8, contraste); en tráfico la
sección de ejes equivalentes/ESAL está alrededor de 56–59 (Tablas 44–50, `2.4 EJES
EQUIVALENTES`, `1.1.13 Estimación del ESAL`, E.E totales 373,823 en pág. 56).

### Crudos de auditoría (versionados)

El script guarda una respuesta cruda por documento en
`docs/runs/indice_<documento>_raw.json` (p. ej. `indice_estudio_suelos_raw.json`), con:
`documento`, `archivo`, `modelo`, `fecha_utc`, `uso` (si la API lo devuelve), `respuesta_cruda`
(texto tal cual del modelo) y `json_parseado` (o `null` si no parseó). No guarda la API key.
Como `.gitignore` solo ignora `docs/runs/*.log`, estos `.json` quedan versionados como
evidencia de auditoría.

### Golden set del índice (se construye a la par, S4 + G1)

El golden del **índice de localización** es el conjunto de rangos/páginas que Marlon
valida manualmente en G1; es distinto del golden de **datos** (`proyecto_a.json`, que
guarda los valores). Flujo:

1. El locator produce el candidato en `data/raw/indice_proyecto_a.json` (ignorado) y
   `scripts/00b_validar_indice.py` corre el chequeo estructural; si hay errores, se corrige
   o se vuelve a correr antes de G1.
2. Marlon revisa manualmente si los rangos tienen sentido (G1). Las advertencias de
   cobertura también las juzga él.
3. **Si dice “sí”:** ese mismo JSON se promueve tal cual a
   `data/processed/indice_proyecto_a.json` (golden del índice, versionado) y se usa como
   entrada de 1.7.B.
4. **Si dice “no”:** Marlon dicta el rango/página verdadera; se registra la corrección en
   `docs/runs/indice_proyecto_a_correcciones.md` (bloque, páginas predichas, páginas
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
  `calicatas_resumen` (páginas 7–8) y `calicatas_anexo` (anexos/certificados desde ~13),
  `canteras` en `no_encontrado`; `estudio_trafico` con `trafico_ee` (~56–59).
- El golden del índice es la referencia de evaluación S4 para el locator (recall de
  páginas clave) y se amplía con nuevos casos cuando existan; no se sobrescribe el golden
  de datos.

## JSON propuesto para suelos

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
        "pagina": 7,
        "metodo": "ocr",
        "confianza": 0.94,
        "coincide_certificado": null
      }
    }
  ]
}
```

Campos opcionales del contrato que esta tabla no usa (`pasa_4`, `cbr_100`,
humedad natural, progresiva/coordenadas/profundidad/estrato): se omiten o van en
`null` mientras la fuente no los traiga; congela en 1.0.2 cuál de las dos formas
usarás en todos los registros.

## JSON propuesto para canteras (3er documento condicional)

El **estudio de canteras** es el tercer tipo de entrada, condicional: entra cuando
hay que reemplazar suelo que no cumple reúso, o cuando el estudio de suelos trae
un anexo/segmento de canteras. Puede venir como documento aparte
(`estudio_canteras`) o como tabla dentro del estudio de suelos; la tabla resumen
también puede estar en la memoria, como en el Proyecto A.

`canteras[]` reutiliza las columnas de la Tabla 01 (la tabla de canteras es la
misma tabla de ensayos) más `cantera` y `muestra`:

| Columna de la tabla | Campo en `canteras[]` | Tipo |
|---|---|---|
| Cantera | `cantera` | string (`Sinchao`) |
| Muestra | `muestra` | string (`C-01`…`C-03`) |
| Límites % — LL | `ll` | number (%) |
| Límites % — IP | `ip` | number (%) |
| Malla 200 % | `pasa_200` | number (%) |
| Clasificación — SUCS | `sucs` | string o `null` si la fuente no la trae |
| Clasificación — AASHTO | `aashto` | string |
| Proctor — MDS (gr/cm³) | `mds` | number |
| Proctor — OCH (%) | `och` | number |
| CBR 0.1" 95 (%) | `cbr_95` | number (%) |

Forma en el JSON:

```json
"documentos": {
  "estudio_canteras": {
    "archivo": null,
    "adjunto": false,
    "cantera": "Sinchao",
    "fuente_resumen": "memoria_calculo, página 8, Tabla 03 «Características Material Cantera Sinchao»",
    "nota": "El informe formal de cantera no está en caso_01 (el prospector lo pasó por otro medio). Los datos de canteras provienen de la tabla resumen en imagen de la memoria (OCR, pendiente de verificación visual en G1); solicitar el informe formal al prospector."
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
    "provenance": {
      "documento": "memoria_calculo",
      "pagina": 8,
      "metodo": "ocr",
      "confianza": 0.85,
      "coincide_certificado": null
    }
  }
]
```

- Si el estudio de canteras llega como documento formal, `documentos.estudio_canteras`
  registra `archivo`, `paginas` y el resto de metadatos del documento; `archivo: null`
  y `adjunto: false` significan “no adjunto / solo resumen en la memoria”.
- Si la fuente no trae SUCS, `sucs` es `null`; no se inventa.
- La tabla de canteras del Proyecto A está en `memoria_calculo`, pág. 8, como
  imagen; el informe formal de cantera **no está en `caso_01`** (el prospector lo
  pasó por otro medio). Se registra como observación a solicitar, sin inventar
  certificados.

## Por calicata

### Identificación

- `calicata` (ej. `C-03`)
- `progresiva`, coordenadas norte/este, profundidad desde–hasta, estrato
  *(no presentes en el anexo A: no inventar; null hasta tenerlos en la fuente)*

### Clasificación

- `sucs`, `aashto`
- `ll` (límite líquido, %), `ip` (índice de plasticidad, %)
- `pasa_200` (% pasante malla #200) y `pasa_4` cuando exista

### Compactación y resistencia

- humedad natural, `mds` (g/cm³), `och` (%)
- `cbr_95` (%) y `cbr_100` cuando exista

### Trazabilidad (por campo o por registro, según la fuente)

- `provenance.documento`
- `provenance.pagina`
- `provenance.metodo` (`texto`, `ocr` o `manual`)
- `provenance.confianza` (0–1)
- `provenance.coincide_certificado` (`true`/`false`/`null` si aún no se comparó)

## Validación de la extracción (parte del cierre de la extracción)

La extracción no termina cuando el modelo devuelve texto: cierra cuando el
candidato pasa estas comprobaciones deterministas (y si no, va con observación
a G1):

- Esquema válido (campos y tipos del contrato; `null` donde no hay dato).
- Procedencia completa por registro (documento, página, método, confianza).
- Evidencia: la página citada existe y pertenece a las páginas seleccionadas.
- Conteos y coherencia: 17/17 calicatas del Proyecto A (o diferencia explicada
  contra lo declarado), 3/3 muestras de cantera Sinchao si se pide, IDs sin
  duplicar, ΣEE = `trafico.esal` (373,823).
- Rangos plausibles (porcentajes 0–100, CBR > 0, MDS > 0).
- Confianza baja o campo crítico dudoso → observación y G1; no se promedia ni
  se redondea a un valor “creíble”.

## Reglas de dominio asociadas (deterministas, en `rules.py`)

- **Dato crítico faltante** (CBR, clasificación, límites, MDS/OCH) → observación
  y `pedir_dato_al_prospector`; nunca asumir.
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
- **Cantera**: se evalúa con los mismos criterios de reúso (IP < 20,
  pasa_200 < 35, AASHTO aceptable) y CBR suficiente (confirmar si se exige
  `cbr_95 >= 6.0`); si no cumple, se alerta y se busca otra cantera o se pide
  dato.
- **Tres situaciones del proyecto** (escenario técnico):
  1. `mejorable_suelo_propio`: ninguna calicata requiere cantera.
  2. `requiere_cantera_en_estudio`: alguna requiere cantera y hay datos de
     cantera (en el estudio de suelos, en `estudio_canteras` o, como en el
     Proyecto A, en la Tabla 03 de la memoria) y la cantera cumple.
  3. `requiere_cantera_sin_estudio`: alguna requiere cantera y **no** hay datos
     de cantera → alerta al especialista y solicitar `estudio_canteras` al
     prospector; cuando llegue el 3er documento se re-evalúa.
- **Aprobación humana**: el reemplazo con cantera lo aprueba el especialista;
  el sistema recomienda/alerta y deja la decisión registrada (G1/G2).
- **Decisión de expediente** (prioridad): `pedir_dato` (falta crítico o
  escenario 3 sin cantera) > `resolver_discrepancias` (discrepancias abiertas)
  > `pasar_a_diseno`.

### Proyecto A con estas reglas

- 15 calicatas con CBR95 ≥ 6 → **aptas**.
- **C-03** (CBR 5.73; IP 23.22 ≥ 20; pasa 200 69.2 ≥ 35; AASHTO A-6(7)) y
  **C-05** (CBR 5.93; IP 20.23 ≥ 20; pasa 200 32.92 cumple; AASHTO A-2-4(0)):
  requieren mejoramiento y **no cumplen reúso con suelo propio** → requieren
  cantera.
- **Cantera Sinchao** (Tabla 03, memoria pág. 8): 3 muestras aptas — IP
  5.87–6.20 < 20, pasa 200 7.48–9.26 < 35, AASHTO A-1-b(0), CBR 44.00 / 47.02 /
  40.40 %.
- **Escenario técnico:** `requiere_cantera_en_estudio` (situación 2) porque los
  datos de Sinchao están en la memoria; **salvedad documental:** el informe
  formal de cantera no está en `caso_01` → observación para solicitarlo al
  prospector. Sin la Tabla 03 sería situación 3.
- **Decisión de expediente:** `resolver_discrepancias` (6 discrepancias
  abiertas), con la observación de solicitar el informe formal de cantera.

## Otros bloques del JSON del Proyecto A

- `documentos`: metadatos de estudio de suelos, estudio de tráfico y
  `estudio_canteras` (**entradas**; `estudio_canteras` es condicional) y de
  memoria de cálculo y presupuesto (**documentos de contraste/legado en el
  Proyecto A; en producción son salidas del sistema**), incluidas sus
  inconsistencias conocidas.
- `trafico`: ejes equivalentes por tipo de vehículo y total (ESAL 373,823;
  calculado para flexible/semirrígido).
- `windepav`: entrada y resultados de la corrida de referencia (20 cm, daños
  0.092 y 0.060) y su discrepancia entrada/resultados.
- `canteras`: muestras de la cantera Sinchao con su procedencia (resumen OCR de
  la memoria pág. 8; `sucs` null porque la tabla no lo trae).
