# Caso 01 (Proyecto A) — Tabla 01 (Resultados de EMS)

Caso ancla: se cierra primero; los Proyectos B y C solo ajustan los scripts si traen una
casuística nueva. Esta tabla es la vista de `resultados_ems`, el JSON base de la extracción.
Roles de `input/` y `output/`: `CONTEXTO_GENERAL.md` §2.

## 2. «Tabla 01. Resultados de EMS - Subrasante»

En la memoria del Proyecto A (pág. 5) aparece como imagen, con el pie
`Fuente: Resultados de EMS del cliente`. Es la tabla que alimenta el análisis de
subrasante y las reglas de mejoramiento; **es el primer entregable visible antes de
la memoria/presupuesto**.

### 2.1 Tabla reconstruida desde el `input/` (estudio de suelos)

Se reproduce con los valores de las tablas del EMS (no con la imagen de la
memoria). La única diferencia contra la imagen de la memoria está marcada: **C-05
SUCS: el EMS dice `SC`; la memoria imprimió `CL`** (ver A-01).

| Muestra | LL (%) | IP (%) | Malla 200 (%) | SUCS | AASHTO | MDS (g/cm³) | OCH (%) | CBR 0.1" 95 (%) |
|---|---:|---:|---:|---|---|---:|---:|---:|
| C-03 | 38.00 | 23.22 | 69.20 | CL | A-6(7) | 1.590 | 17.40 | 5.73 |
| C-05 | 30.96 | 20.23 | 32.92 | **SC** | A-2-4(0) | 1.650 | 16.00 | 5.93 |
| C-07 | 25.17 | 18.50 | 35.45 | SM | A-2-6(1) | 1.680 | 15.00 | 6.05 |
| C-19 | 35.19 | 23.15 | 49.00 | SM | A-2-6(3) | 1.630 | 14.65 | 6.14 |
| C-21 | 33.79 | 26.18 | 55.80 | SM | A-2-4(0) | 1.700 | 12.40 | 6.20 |
| C-23 | 35.06 | 26.92 | 55.60 | SM | A-2-4(0) | 1.560 | 14.80 | 6.02 |
| C-25 | 26.00 | 21.78 | 61.85 | SM | A-2-4(1) | 1.770 | 12.10 | 6.73 |
| C-27 | 37.96 | 29.99 | 40.00 | SM | A-2-4(0) | 1.740 | 12.40 | 6.25 |
| C-29 | 37.36 | 26.41 | 31.73 | SM | A-2-6(1) | 1.710 | 13.30 | 6.16 |
| C-34 | 28.54 | 20.14 | 24.80 | GC | A-2-4(0) | 2.060 | 7.20 | 19.79 |
| C-37 | 37.36 | 26.41 | 22.29 | SC | A-2-6(1) | 1.680 | 15.20 | 6.05 |
| C-39 | 45.50 | 32.18 | 35.30 | SM | A-4(2) | 1.700 | 15.00 | 6.23 |
| C-41 | 22.86 | 16.06 | 22.45 | SM | A-2-4(0) | 1.720 | 10.00 | 11.69 |
| C-43 | 21.17 | 15.05 | 54.60 | SM | A-2-4(0) | 1.900 | 12.40 | 8.09 |
| C-45 | 26.88 | 15.25 | 30.50 | SC | A-2-6(1) | 1.720 | 14.30 | 8.70 |
| C-47 | 26.72 | 21.29 | 63.92 | SM | A-2-4(1) | 1.900 | 9.50 | 7.52 |
| C-49 | 26.93 | 20.79 | 58.58 | SM | A-2-4(1) | 1.770 | 11.00 | 6.55 |

*Fuente: estudio de suelos (input), «Cuadros de clasificación de suelos» (LL, IP,
malla 200, SUCS, AASHTO) y «Determinación del valor relativo de soporte… CBR»
(MDS, OCH, CBR 95 %).*

### 2.2 Cómo se construye (regla propuesta; se confirma en A-02)

1. **Fuente de clasificación:** `estudio_suelos`, «Cuadros de clasificación de
   suelos», páginas PDF **13–16** (LL, IP, % pasa 200, SUCS, AASHTO). Tienen
   **45 calicatas**: C-01..C-12 y C-19..C-51. **Faltan C-13 a C-18** en esas
   tablas.
2. **Fuente de Proctor/CBR:** `estudio_suelos`, «Determinación del valor relativo
   de soporte…», páginas PDF **42–43** (MDS, OCH, CBR 95 % y 100 %). Lista **25
   calicatas**; **5 no tienen CBR numérico** (dicen `ROCA`: C-09, C-11, C-31,
   C-33, C-35). Quedan **20 con Proctor/CBR numérico**; C-49 está en la pág. 43.
3. **Join por código de calicata** (solo donde ambas fuentes tienen dato
   numérico):
   - `17` = clasificación ∩ Proctor/CBR numérico → **las 17 filas de la tabla**;
   - `28` = solo clasificación (incluye las 5 `ROCA` sin CBR);
   - `3` = solo Proctor/CBR: **C-13, C-15 y C-17** (tienen MDS/OCH/CBR, pero no
     clasificación en el EMS);
   - `3` = ni una ni otra: **C-14, C-16 y C-18**.
   - Total declarado en el EMS: **51** (17 + 28 + 3 + 3). El texto «treinta y dos
     (51)» del EMS es una de las discrepancias conocidas.
4. **Orden:** ascendente por número de calicata (como la memoria).
5. **Formato:** LL, IP, malla 200, OCH y CBR 95 con 2 decimales; MDS con 3
   decimales; SUCS/AASHTO como texto; encabezados y pie de la memoria («Tabla 01.
   Resultados de EMS - Subrasante» / «Fuente: Resultados de EMS del cliente»).
6. **No entran** en esta tabla: las 28 solo-clasificación, las 3 solo-Proctor/CBR,
   las 3 sin datos, la capa de rodadura (en el Proyecto A la memoria pág. 8 dice que
   no hay información de material existente en la capa de rodadura) ni las
   canteras (esas van en la Tabla 03, otro entregable).

### 2.3 Comparación con la memoria (output)

- **Set de filas y orden:** idénticos (17 filas, mismo orden).
- **Celdas de datos (17 × 8 = 136):** **135 coinciden exactamente**; 1 difiere:
  **C-05 SUCS** → EMS `SC` vs memoria `CL` (A-01).
- **Columnas:** la memoria no muestra Humedad natural ni CBR 100 %, aunque el EMS
  sí trae CBR 100 % en la pág. 42–43 (A-04 y A-05).
- **Derivación reproducible (verificada):** el «CBR de la subrasante: 8.13 %» de
  la memoria (pág. 2) es el promedio de los 17 CBR 95 % reemplazando C-03 (5.73) y
  C-05 (5.93) por **10.00** cada uno: (129.83 − 5.73 − 5.93 + 10 + 10) / 17 =
  138.17 / 17 = **8.1276 → 8.13**. El promedio sin mejora es 7.64. La procedencia
  del 10 % y del 2 % MH está en B-01 y B-02.

### 2.4 Qué NO es esta tabla

- No es la tabla de canteras (Tabla 03: Sinchao; va aparte).
- No es la Tabla 02 (Categoría de Sub Rasantes: tabla normativa del MTC).
- No es la tabla de tráfico (EE/ESAL: otra fuente, `estudio_trafico`).
- No es la “tabla de anexos/certificados”: los cuadros de clasificación y CBR del
  EMS son la fuente; las descripciones por calicata (págs. 17–37) sirven para
  contraste/evidencia.

## 3. Estructura del estudio de suelos (47 pág.)

| Páginas PDF | Contenido | Bloque del índice |
|---|---|---|
| 1–12 | portada, índice, memoria descriptiva, mapas, sismicidad (incluye texto de otro proyecto: reservorio) | fuera |
| **13–16** | «Cuadros de clasificación de suelos» (LL, IP, pasa 200, AASHTO, SUCS) | **`calicatas_resumen`** |
| **17–37** | descripciones por calicata («CALICATA C-xx EVALUACIÓN DE SUB RASANTE»), perfiles, CBR narrado | **`calicatas_anexo`** |
| 38–41 | análisis de cimentación/estribos | fuera |
| **42–43** | CBR/Proctor (MDS, OCH, CBR 95 y 100 %; C-49 en pág. 43) + inicio de sales | **`calicatas_resumen`** |
| 44–45 | sales solubles (pág. 45 se titula “CANTERA DE AFIRMADO MIRAFLORES”, pero solo trae sales de C-31..C-48; no es cantera) | fuera |
| 46–47 | conclusiones / cierre | fuera |

- `calicatas_resumen` se espera como **dos rangos**; el locator puede devolverlos por separado.
- `canteras` queda en `no_encontrado` en este documento: está en el `estudio_canteras` (tablas
  9–12, conclusiones 13–14, potencia 7–8). El rango del golden se fija en G1.
- La procedencia de cada calicata apunta a la página de clasificación y a la de Proctor/CBR,
  con método `texto`.
