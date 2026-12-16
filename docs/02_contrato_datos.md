# 02 — Contrato de datos

Campos que el agente debe devolver por calicata, validados y con procedencia.
Sale del anexo D del contexto del caso. `data/processed/proyecto_a.json` ya
cumple esta forma para los campos disponibles en los anexos A–C.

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

## Reglas de validación asociadas

- Dato crítico faltante (CBR, clasificación, límites, MDS/OCH) → observación, nunca asumir.
- Resumen ≠ certificado → manda el certificado y se registra la observación.
- CBR95 < 6 % → solución mixta.
- Aptitud para cemento (criterio AASHTO): IP entre 5 y 20 y pasa #200 ≤ 35 %; fuera de eso, alerta para laboratorio.

## Otros bloques del JSON del Proyecto A

- `documentos`: metadatos de estudio de suelos y estudio de tráfico (**entradas del prospector**) y de memoria de cálculo y presupuesto (**documentos de contraste/legado en el Proyecto A; en producción son salidas del sistema**), incluidas sus inconsistencias conocidas.
- `trafico`: ejes equivalentes por tipo de vehículo y total (ESAL 373,823; calculado para flexible/semirrígido).
- `windepav`: entrada y resultados de la corrida de referencia (20 cm, daños 0.092 y 0.060) y su discrepancia entrada/resultados.
