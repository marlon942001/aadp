# 04 — Casos de evaluación (Proyectos A, B y C)

Qué trae cada caso, qué patrón de entrada prueba y qué resultado se espera. Es la base de la
ingesta (Fase 1.7.0) y del golden set (S4). Documento interno: en lo que ve el grupo los casos
se llaman solo Proyecto A, B y C, sin nombres de archivo ni de lugares.

## 1. Convención de carpetas en `G:`

En `casos/` de la carpeta compartida, cada caso tiene **dos** carpetas:

```text
casos/caso_XX/
  input/    ← lo que envía el prospector: datos fuente (fuente primaria de valores;
              puede venir incompleto, comprimido, en .docx/.xlsx o con versiones
              duplicadas). Solo lectura.
  output/   ← memoria de cálculo + presupuesto del analista: entregable de
              referencia asumido como validado, golden de salida que la herramienta
              debe reproducir (formato, estructura, criterios y decisiones). NO es
              entrada del extractor ni fuente primaria de datos.
```

- `input/` es de solo lectura y manda en los **datos**. `output/` manda en **formato y
  criterios**. Si se contradicen, se registra una pregunta para G1.
- Un dato que falta en `input/` no se completa con `output/`: se pide al prospector.
- Las copias de trabajo van en `data/raw/<caso_id>/` (no se versiona).

**Uso en cada versión.** En la v1 el analista prepara y sube los PDF de cada caso (guía, 1.7.0). El
`input/` original de B y C, con duplicados, `.rar` y `.docx`, es la prueba de la v2.

## 2. Tabla resumen de los tres casos

| | Proyecto A (`caso_01`) | Proyecto B (`caso_02`) | Proyecto C (`caso_03`) |
|---|---|---|---|
| Rol | Caso ancla / golden de datos | Evaluación de ingresos sucios y datos faltantes | Evaluación de expediente comprimido y capas |
| `input/` | 3 PDF: suelos 47 pág., tráfico 83 pág., **canteras 18 pág.** | 2 versiones del EMS de suelos (PDF 158 pág. con texto, 32 MB; `EMS - copia.pdf` 503 pág. escaneado sin texto, 866 MB) + tráfico PDF 37 pág. | 1 `.rar` (370 MB) con expediente editable completo |
| `output/` | Memoria 10 pág. + presupuesto `.xlsx` | Memoria 11 pág. + presupuesto `.xlsx` | Memoria 10 pág. + presupuesto `.xlsx` |
| Suelos | 17 calicatas con datos; 15 aptas; C-03 y C-05 requieren cantera | 43 calicatas; tablas de clasificación pág. 62–63 y CBR pág. 67–70 | 8 calicatas de subrasante (Tabla 01) **y** 4 muestras de capa de rodadura/superficie (Tabla 02: C-03, C-05, C-06, C-08) |
| Cantera | `estudio_canteras` aparte: 3 canteras × 3 muestras (Sinchao, La Samaná, Castorcancha); la memoria solo usa Sinchao | Sin estudio de canteras en `input/`. La memoria (pág. 9, Tabla 03) trae “Cantera Independencia” y la atribuye al EMS, pero el EMS **no la menciona** | Sección `ESTUDIO Y EVALUACION DE CANTERAS` **dentro del PDF de suelos**, págs. 134–190 (varias canteras: Santa Paula, Quebrada Honda, etc.) |
| Tráfico | Estudio calcula EE/ESAL: 373,823 EE (pág. 56, Tablas 44–50) | Estudio solo trae conteos, IMDA y proyecciones (págs. 36–37); **no hay sección de EE/ESAL**. Se calcula en Python: 228,586.24, igual a la memoria (`docs/casos/caso_02_esal.md`) | Tráfico en `.docx` (`.xls` de estaciones como anexo). El ESAL (153,635.98) está en una tabla como imagen EMF embebida al final (“DETERMINACIÓN DEL ESAL DE DISEÑO”), no en el texto |
| Contraste de la memoria | 20 cm, 3.5 % MH, recicladora; cantera Sinchao; 6 discrepancias conocidas | EE 228,586; CBR subrasante promedio 5.89 % (asume 10 % para diseño); base 20 cm, 5 % Ico; cantera Independencia; MDS de cantera asumida 2.100 | EE 153,636 (≈153,635.98); CBR subrasante 6.00 % (rango 5.32–7.06 %); Tabla 02 = superficie de la vía; pág. 8 diseña con “material existente” (calicatas 3, 5, 6 y 8), pero pág. 10 concluye recomendar cantera por falta de información; el presupuesto dice “material existente” |

## 3. Qué prueba cada caso y qué ajuste de estructura exige

### Proyecto A (`caso_01`) — caso ancla

- **Patrón:** tres PDF limpios, cada uno con su tipo (`estudio_suelos`,
  `estudio_trafico`, `estudio_canteras`). Es el único con **golden de datos** completo
  (`data/processed/proyecto_a.json`).
- **Canteras:** el informe formal está en `input/`
  (`dCANTERAS PARA SUBBASE Y BASE SEMENTERIO LA SAMNA.pdf`, 18 pág.). Confirma que la
  Tabla 03 de la memoria (pág. 8) salió de este informe: sus 3 muestras son las
  muestras Sinchao C-1..C-3 (LL 29.02/28.87/29.12; IP 6.16/5.87/6.20; finos 7.48/9.26/
  8.21; A-1b(0); MDS 2.15/2.15/2.16; OCH 6.50/6.50/6.54; CBR 95 % 44.00/47.02/40.40).
- **Alcance del informe:** caracteriza **tres canteras** (Sinchao,
  La Samaná, Castorcancha; 3 muestras cada una; págs. 9–12), no solo Sinchao. La
  memoria usa solo Sinchao. Las 3 canteras cumplen IP < 20 y pasa 200 < 35; CBR 95 %
  entre 40.40 y 54.94. La cantera La Samaná tiene una muestra A-2-4(0) y CBR 95 %
  41.89–42.02 (la conclusión de pág. 13 trae 27.64/27.60, que no cuadra con su tabla
  de pág. 10).
- **Inconsistencias del estudio de canteras (observaciones):** la pág. 13 cita CBR
  100 % como si fuera el CBR de requisito (40 % mínimo) para Sinchao y Castorcancha;
  en La Samaná los CBR de la conclusión (27.64/27.60) no coinciden con la tabla;
  hay erratas de nombre (`LA SAMANA`, `PLA SAMNA`, `SEMENTERIO LA SAMNA`). El golden
  toma los valores de las **tablas** (págs. 9–11), no de las conclusiones.
- **Suelos:** la Tabla 01 de la memoria no sale de una tabla única del estudio; se arma uniendo
  clasificación (págs. 13–16) y Proctor/CBR (págs. 42–43), y da 17 filas. Estructura del
  documento, tabla reconstruida y diferencia de C-05: `docs/casos/caso_01_ancla.md`.
- **Tráfico:** 7 estaciones; gobierna E-01 con 373,823 EE. El estudio trae IMDA y tasas, así que
  se puede contrastar: `docs/casos/caso_02_esal.md` §5.
- **Resultado esperado:** 15 aptas; C-03 y C-05 no cumplen reúso; escenario
  `requiere_cantera_en_estudio`; 3 discrepancias en los estudios y 3 en los entregables; decisión `resolver_discrepancias`.

### Proyecto B (`caso_02`) — datos faltantes y versiones duplicadas

- **Patrón:** el mismo EMS de suelos llega **dos veces**: PDF de 158 pág. con capa de
  texto (32 MB) y `EMS - copia.pdf` de 503 pág. escaneado (866 MB, imágenes JPEG de
  7016×4961 px, sin capa de texto). El escaneo no debe enviarse al modelo: en la v1
  el analista sube la versión con texto; en la v2 el sistema debe marcarlo como duplicado.
- **Tráfico:** el estudio de 37 pág. llega hasta la proyección de IMDA y no tiene sección de
  EE/ESAL. El locator debe devolver `trafico_ee` en `no_encontrado` y encontrar
  `trafico_imda_tasas`. El ESAL se calcula en Python: **228,586.24 → 228,586 EE**, origen
  `calculado`. Reglas, golden e inconsistencias del estudio: `docs/casos/caso_02_esal.md`.
- **Cantera:** no hay estudio de canteras en `input/`. La memoria (pág. 9, Tabla 03)
  muestra “Cantera Independencia” (LL 21.69; IP 14.88; malla 200 12.75; humedad 8.69;
  SC-SM; A-1-b(0); CBR 100 % 41.60; CBR 95 % 28.42) y dice `Fuente: EMS del cliente`,
  pero el EMS no contiene “Independencia” ni tabla de cantera (solo una columna
  genérica “CBR CANTERA 42.26 %” en la tabla de recomendaciones de pág. 86). Es una
  **discrepancia documental**: no cuenta como “cantera en estudio” para la situación 2.
  Se registra observación y se solicita el estudio de canteras (`pedir_dato`).
- **Suelos:** 43 calicatas (C-01..C-43) con varios estratos/muestras por calicata
  (p. ej., E-02 y E-03 con Proctor/CBR distinto; a veces una fila sin CBR). Refuerza
  que la identidad de un registro no puede ser solo `calicata`.
- **Escenario esperado (a confirmar en G1):** `requiere_cantera_sin_estudio`
  (situación 3) + discrepancia de fuente de cantera + `pedir_dato` por el estudio de
  canteras. No se debe poner `requiere_cantera_en_estudio` apoyándose solo en la memoria.

### Proyecto C (`caso_03`) — expediente comprimido, `.docx` y capas

- **Patrón:** el prospector envía un `.rar` (370 MB) con el expediente editable:
  `DOCUMENTOS DE VIABILIDAD/` (PDF), `EDITABLE/.../ALTERNATIVA N° 01/` y
  `ALTERNATIVA N° 02/` con memorias, metrados, presupuestos, APUs, insumos, planos,
  cronogramas y `09-. ESTUDIOS BÁSICOS/`. Hay muchas copias, archivos temporales
  (`~$*`, `.tmp`, `.bak`, `plot.log`) y `.dwg` que no son datos para el agente.
- **Documentos que importan:**
  - Suelos: `1.EMS TRANSIT. C.P. CHICA ALTA.pdf` (216 pág., 25 MB, con texto). Incluye
    el bloque `ESTUDIO Y EVALUACION DE CANTERAS` (págs. 134–190; cabecera repetida en
    cada página) con canteras como Santa Paula y Quebrada Honda, potencia y ensayos.
    `SUELOS.docx` (0.34 MB) es **solo portada** (6 párrafos, sin tablas): se descarta.
  - Tráfico: `1. ESTUDIO DE TRAFICO.docx` (4.8 MB). El total de ESAL (153,635.98) está
    en una imagen EMF embebida (`word/media/image44.emf`) al final; también hay 5
    objetos OLE. Los `.xls` de estaciones (E-01, E-02) son anexos. Hay que exportar
    el `.docx` a PDF para indexarlo con páginas (v1: el analista); el bloque `trafico_ee` queda en las páginas del
    ESAL. Como el estudio sí lo trae, 153,635.98 es el valor de diseño y Python lo contrasta.
  - `DISEÑO DE PAVIMENTO.xlsx` y `presupuesto*.pdf` dentro las dos alternativas: son
    diseño/presupuesto legado; no entran al índice (se registran como `otros/legado`).
- **Suelos — dos capas en las mismas calicatas:** el EMS trae tablas resumen en
  págs. 22–24: `Cuadro Nº 04: Resumen` (subrasante; 8 calicatas C-01..C-08; A-7-6;
  CBR 95 % 5.32–7.06; pasa 200 72–88; IP ≈ 11) y `Cuadro Nº 06: Resumen (Capa de
  Rodadura Existente)` (C-03, C-05, C-06, C-08; GC-GM; A-1-b(0); IP 5.89–6.96;
  pasa 200 28.76–32.20; CBR 95 % 51–58 %). Son **materiales distintos con el mismo
  ID de calicata**: la clave de un registro debe incluir `capa` (subrasante vs
  capa_rodadura) y, cuando exista, `muestra`/`estrato`.
- **Contradicción en la memoria (discrepancia):** la pág. 8 dice que el diseño usa
  “el material existente de la zona, reportado en las calicatas 3, 5, 6 y 8” (que
  corresponde a la capa de rodadura), pero la pág. 10 concluye que, al no tener
  información suficiente del material existente y haber material orgánico, “se
  recomienda el uso de material de cantera”. El presupuesto legado usa “material
  existente” (`Estabilizado 100 % material existente`, “e=20 cm con material
  existente”). Se registra como discrepancia abierta y se eleva a G1/G2.
- **Escenario esperado (a confirmar en G1):** hay argumentos para
  `reutiliza_material_existente_capa` (situación 1b) si el especialista acepta la capa
  de rodadura como material a estabilizar; además hay canteras estudiadas en el EMS
  (sección 134–190), así que también podría discutirse situación 2. La regla no debe
  resolver la contradicción sola: la marca como discrepancia y pide decisión.

## 4. Referencias para G1

Páginas para evaluar el índice; **no se siembran en el prompt**.

| Bloque | Proyecto A | Proyecto B | Proyecto C |
|---|---|---|---|
| `calicatas_resumen` | 13–16 y 42–43 | 62–63 y 67–70 | ~22–24 |
| `calicatas_anexo` | ~17–37 | desde ~88 | ~42–133 |
| `canteras` | `estudio_canteras` 9–14 (o 7–14) | `no_encontrado` | suelos ~134–190 |
| `trafico_imda_tasas` | 19, 45 y 66–68 como mínimo | 14–18, 21 y 31–35 | por ubicar tras convertir a PDF |
| `trafico_ee` | 56–59 | `no_encontrado` | por ubicar tras convertir a PDF |

## 5. Goldens

| Golden | Proyecto A | Proyecto B | Proyecto C |
|---|---|---|---|
| Datos | `data/processed/proyecto_a.json` | tras 1.7.B y G1 | tras 1.7.B y G1 |
| Índice | tras 1.7.A y G1 | tras 1.7.A y G1 | tras 1.7.A y G1 |
| ESAL de diseño | 373,823 (estudio) | 228,586 (calculado) | 153,636 (estudio) |
| Tabla 01 | reconstruida, 135/136 celdas | pendiente | pendiente |

## 6. Por confirmar con el especialista

- Grupos AASHTO aceptables para reúso.
- Si la cantera exige además `cbr_95 >= 6.0`.
- Si la capa de rodadura del Proyecto C cuenta como reúso válido y cómo se concilia con la
  conclusión de su memoria.

Las preguntas del Proyecto A están en `docs/casos/caso_01_preguntas.md`.
