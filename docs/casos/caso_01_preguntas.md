# Caso 01 (Proyecto A) — preguntas para cerrar criterios

**Para qué:** cada respuesta define un criterio que el agente debe reproducir o una
regla que debe aplicar. No son preguntas retóricas: si la respuesta es **“fue
decisión”**, se convierte en regla/parámetro documentado; si es **“error humano”**,
se corrige la salida y queda la observación.

**Cómo usarlas:** llevarlas a G1 con el analista que armó la memoria (o con el
especialista). Marcar `[ ]` cuando se responda y anotar la respuesta al lado. Las
preguntas A son bloqueantes para cerrar la Tabla 01; las B definen decisiones de
diseño; las C son contradicciones; las D son de política; las T son de tráfico.

Contexto y tabla reconstruida: `docs/casos/caso_01_ancla.md`.

## A. Tabla 01. Resultados de EMS - Subrasante (datos y construcción)

- [ ] **A-01 · C-05 SUCS: ¿`SC` o `CL`?**
  El EMS (cuadros de clasificación, pág. 13) dice **SC** para C-05; la Tabla 01 de
  la memoria imprimió **CL**. Todo lo demás de la fila coincide.
  *Qué define:* si `CL` es error de transcripción (se corrige la salida y se
  registra) o una decisión (¿con qué criterio se cambió la clasificación?).
  *Prioridad:* alta.

- [ ] **A-02 · ¿Cuál es el criterio oficial de filas de la Tabla 01?**
  La reconstrucción da 17 filas = calicatas con **clasificación** (págs. 13–16) **y**
  **Proctor/CBR numérico** (págs. 42–43), unidas por código. Quedan fuera:
  28 solo con clasificación (5 de ellas en `ROCA`: C-09, C-11, C-31, C-33, C-35),
  3 solo con Proctor/CBR (C-13, C-15, C-17) y 3 sin ningún dato (C-14, C-16, C-18).
  *Qué define:* regla de selección/unión, y qué hacer con las excluidas: ¿se
  muestran como “sin dato / roca” en una nota, se piden al prospector o se
  descartan sin más? ¿Se pide completar C-13..C-18?

- [ ] **A-03 · 51 declaradas vs “treinta y dos (51)” vs 17 filas.**
  El EMS declara 51 calicatas (y escribe «treinta y dos (51)», ya registrado como
  discrepancia) y la Tabla 01 trae 17. ¿El número válido es 51 con solo 17
  utilizables? ¿Qué texto debe mostrar la salida: “17 de 51”?
  *Qué define:* mensaje/observación de cobertura de la tabla y del expediente.

- [ ] **A-04 · ¿Plantilla fija de columnas o plantilla por caso?**
  La Tabla 01 del Proyecto A tiene 9 columnas (sin Humedad natural ni CBR 100 %).
  Las de los Proyectos B y C agregan **Humedad %** y **CBR 100 %** (y B muestra 43
  filas). ¿Cuál es la plantilla oficial: la de A, la más completa de B/C, o se
  configura por proyecto?
  *Qué define:* esquema de la tabla entregable y columnas obligatorias/opcionales.

- [ ] **A-05 · ¿Por qué la tabla de subrasante usa CBR 95 % y no 100 %?**
  El EMS trae CBR 95 % y 100 % (págs. 42–43); la memoria usa 95 % para subrasante.
  ¿Es criterio normativo (MTC Suelos y Pavimentos: CBR al 95 % de la MDS) y el
  100 % queda solo como referencia? ¿La tabla debe mostrar también CBR 100 %?
  *Qué define:* columna usada por las reglas (CBR95 ≥ 6) y si se conserva CBR100
  como dato de apoyo.

- [ ] **A-06 · ¿Qué va en la columna “Muestra”: `C-03` o `M-1`?**
  La memoria escribe el código de calicata (`C-03`…`C-49`); el EMS etiqueta la
  muestra como `M-1`. Confirmar que el encabezado “Muestra” es el código de
  calicata y que `M-1` no se muestra.
  *Qué define:* identidad visible de fila (y la clave interna `(capa, calicata,
  muestra, estrato)`).

- [ ] **A-07 · Formato exacto de la tabla entregable.**
  ¿Se entrega como tabla real (Word/Excel) o imagen como en la memoria? ¿Mismos
  encabezados (“Límites % — LL/IP”, “Malla 200 %”, “Proctor — MDS (gr/cm³) / OCH
  (%)”, “CBR 0.1" 95 (%)”), mismo orden y redondeo (2 decimales; MDS 3), mismo pie
  “Fuente: Resultados de EMS del cliente”?
  *Qué define:* renderer de la tabla (`tabla_ems_v1`) y su comparación visual.

## B. Decisiones de diseño y criterios (por qué se decidió)

- [ ] **B-01 · ¿De dónde sale el “CBR de la subrasante: 8.13 %”?**
  Se verificó que **8.13 = promedio de los 17 CBR 95 % reemplazando C-03 (5.73) y
  C-05 (5.93) por 10.00 cada uno** (138.17 / 17 = 8.1276). El promedio sin mejora
  es 7.64. ¿Confirmas que ese es el cálculo oficial y que se redondea a 2
  decimales? ¿Se usa como CBR de diseño de la subrasante en WinDepav?
  *Qué define:* regla determinista de `CBR_diseño` (y si se documenta en la tabla
  o solo en la memoria).

- [ ] **B-02 · Mejora de C-03 y C-05: ¿de dónde salen 2 % MH y CBR final 10 %?**
  La memoria (pág. 6) dice “dosis mínima de cemento MH (2 %)” y “CBR final 10 %”
  en C-03/C-05. ¿Es norma, experiencia de la empresa o decisión del especialista?
  ¿Se aplica a 20 cm de subrasante con el suelo propio in situ o con material de
  cantera? La memoria (pág. 8–9) también dice base 20 cm **100 % cantera Sinchao**
  colocada sobre la subrasante: ¿ambas cosas van juntas (mejora de subrasante en
  zonas críticas + base de cantera) y el presupuesto lo refleja?
  *Qué define:* regla de mejoramiento (dosis, espesor, CBR esperado) y la
  situación del proyecto (¿situación 2 con mejora local?).

- [ ] **B-03 · ¿Por qué se elige la cantera Sinchao si el estudio trae 3 canteras?**
  El `estudio_canteras` caracteriza Sinchao, La Samaná y Castorcancha (3 muestras
  cada una); las tres cumplen IP < 20, pasa 200 < 35 y CBR alto. La memoria solo
  usa Sinchao (Tabla 03). ¿Fue decisión por potencia/rendimiento, distancia,
  disponibilidad, propiedad o calidad? ¿Se debe evaluar y mostrar las 3 y que el
  analista elija, o hay una regla de selección?
  *Qué define:* regla para múltiples canteras y por qué la Tabla 03 muestra solo
  una.

- [ ] **B-04 · Tráfico: ¿por qué 373,823 EE?**
  El estudio tiene 7 estaciones: 373,823 (E-01), 373,330, 362,637, 337,465,
  325,636, 352,588 y 352,845. La memoria pág. 4 dice que “se decidió considerar el
  valor más crítico”. ¿Es criterio normativo o decisión? ¿Se toma el máximo de
  estaciones, el promedio u otra regla? ¿Se recalcula algo al pasar a diseño?
  *Qué define:* regla `trafico.esal` (máximo de estaciones vs otro criterio).

- [ ] **B-05 · Criterio de aceptación de la cantera como base.**
  El estudio de canteras compara CBR **100 %** de Sinchao (66.14/66.89/65.89)
  contra “40 % mínimo” (sección 402, subbase granular EG-2013) y concluye que
  sirve como base; la norma EG-2013 para base granular pide CBR ≥ 80 % al 100 %.
  La memoria, en cambio, usa CBR **95 %** (44.00/47.02/40.40). ¿Qué criterio
  manda: EG-2013 granular (80 % / 100 %), requisito de subbase (40 %), o el
  criterio de reúso de estabilización (CBR95 ≥ 6 %, IP < 20, pasa 200 < 35)?
  ¿Se acepta Sinchao como base por ir estabilizada con cemento?
  *Qué define:* umbral de aceptación de cantera y qué columna de CBR se usa.

- [ ] **B-06 · Capa de rodadura: ¿no existía o no se tuvo información?**
  La memoria pág. 8 dice “no se tiene información del material existente en la
  capa de rodadura”. ¿El prospector no la envió, no existía en el tramo o se
  decidió no usarla? En otros casos (p. ej. Proyecto C) sí hay tabla de capa de
  rodadura que cumple reúso.
  *Qué define:* cuándo aplica la situación 1b y qué se pide al prospector.

- [ ] **B-07 · Supuestos del diseño teórico.**
  ¿E = 40,000 kg/cm² para la base, coeficientes k1..k5, Poisson 0.2/0.45 y
  presión 4.912 kg/cm² son supuestos estándar de la empresa o decisiones por
  proyecto? (No bloquea la tabla; sí el diseño de la Fase 5.)
  *Qué define:* catálogo de supuestos de diseño y su justificación.

## C. Contradicciones: ¿error humano o decisión?

- [ ] **C-01 · Las 6 discrepancias conocidas del Proyecto A.**
  Las 1–3 están en los estudios; las 4–6, en los entregables de referencia.
  Para cada una, confirmar si es error humano (se corrige en la salida) o decisión:
  1. la frase «treinta y dos (51)» calicatas;
  2. párrafos de otro proyecto en el EMS (un reservorio en otra región);
  3. 17 calicatas con datos frente a 51 declaradas;
  4. hoja APU de otro proyecto: 15 cm, cemento GU, motoniveladora, aditivo líquido;
  5. hoja APU de otro proyecto: 17 cm, cemento GU, motoniveladora, aditivo líquido;
  6. E de subrasante en WinDepav: 633 en la entrada y 857.6 kg/cm² en los resultados.
  La hoja resumen del presupuesto dice 20 cm, MH, recicladora y sin aditivo.
  *Qué define:* si la salida reproduce la memoria tal cual o la versión corregida, y qué queda
  como observación.

- [ ] **C-02 · Inconsistencias del estudio de canteras (input).**
  En la pág. 13 (conclusiones) se cita CBR 100 % como requisito de 40 %; en La
  Samaná figuran 27.64/27.60, que no coinciden con su tabla de pág. 10 (CBR 95 %
  41.89/41.90/42.02; 100 % 65.29/66.08/67.62); hay erratas de nombre (`PLA
  SAMNA`, `SEMENTERIO LA SAMNA`). ¿Son errores del proveedor (se toman las tablas
  y se pide fe de errata al prospector) o hubo una decisión?
  *Qué define:* regla “tabla manda sobre conclusión” y tratamiento de errores en
  inputs.

- [ ] **C-03 · Rótulo “CANTERA DE AFIRMADO MIRAFLORES” en la pág. 45 del EMS.**
  La página es del anexo de sales solubles y solo tiene sales de C-31..C-48 (suelo
  de subrasante), sin LL/IP/AASHTO/Proctor/CBR; “Sinchao” no aparece en el EMS.
  ¿El título “Miraflores” es un rótulo copiado de otro informe (error) o existió
  una cantera Miraflores que se quiso evaluar?
  *Qué define:* no confundir esa mención con un estudio de cantera; si es error,
  se documenta.

- [ ] **C-04 · ¿“Material orgánico” en el Proyecto A?**
  La memoria pág. 10 justifica usar cantera “al no contar con información
  suficiente del material existente y considerando que existe material orgánico en
  gran parte del tramo”. ¿El EMS reporta material orgánico en algún tramo? ¿De
  dónde sale esa afirmación?
  *Qué define:* sustento de la decisión de cantera y si hay que citar fuente.

- [ ] **C-05 · Redacción “catalogado de insuficiente” (pág. 6).**
  El rango 5.73–19.79 % incluye suelos de 6 a 20 % (regular/bueno según el manual);
  la frase dice que todo el material “está catalogado de insuficiente”. ¿Es solo
  redacción o hay un criterio distinto?
  *Qué define:* texto de la memoria (no afecta la tabla).

- [ ] **C-06 · Presupuesto: ¿qué versión es la válida?**
  La hoja resumen y el nombre del archivo dicen “con recicladora”, 20 cm, MH, sin
  aditivo; dos APUs son de otros proyectos. ¿La salida debe reproducir la hoja
  resumen y corregir las APUs ajenas, o se considera válido todo el libro tal como
  está?
  *Qué define:* política de reproducción del presupuesto y ubicación de
  observaciones.

## D. Política de reproducción (input vs output)

- [ ] **D-01 · Cuando `input/` y `output/` difieren, ¿cuál manda?**
  Propuesta: en **datos** manda el `input/` (fuente primaria); en **formato,
  estructura y decisiones** manda el `output/` (entregable validado). Toda
  diferencia se convierte en pregunta G1: si es error humano se corrige la salida
  y se registra; si es decisión se documenta la regla. ¿De acuerdo?

- [ ] **D-02 · ¿La herramienta reproduce errores de la salida?**
  Propuesta: no. Reproduce la versión **validada/corregida** (con la respuesta del
  analista) y deja la observación trazable; no copia al golden un valor que
  contradice la fuente.

- [ ] **D-03 · Nombres de tablas y numeración.**
  ¿“Tabla 01”, “Tabla 02”, “Tabla 03” son numeración fija de la plantilla de
  memoria (subrasante, categoría de subrasante, canteras) o cambia por caso? En B
  y C la numeración de Tabla 03 es la de cantera; en A también.
  *Qué define:* plantilla de la memoria y del renderer de tablas.

## E. Tráfico: estudio frente a recálculo

- [ ] **T-01 · ¿IMDA con proyecto o sin proyecto?** El ESAL del estudio se reproduce a 1 % (en
  camiones) con el IMDA **con proyecto** (257) y `Fp` 1.1. En el Proyecto B se usó el IMDA base.
  *Qué define:* qué IMDA usa el recálculo cuando el estudio trae ambos.
- [ ] **T-02 · ¿Qué diferencia se acepta** entre el ESAL del estudio y el recálculo antes de
  detener el diseño? Hoy solo se registra.

Detalle: `docs/casos/caso_02_esal.md` §5.

## F. Ya verificado contra el input

- La Tabla 01 es la unión de clasificación (págs. 13–16) y Proctor/CBR (págs. 42–43): 17 filas.
- 8.13 % = promedio de los 17 CBR95 con C-03 y C-05 en 10.00.
- 373,823 EE es el máximo de las 7 estaciones.
- La Tabla 03 de la memoria coincide 3/3 con las muestras de Sinchao del `estudio_canteras`.
- La pág. 45 del EMS («MIRAFLORES») solo trae sales solubles; no es una cantera.
