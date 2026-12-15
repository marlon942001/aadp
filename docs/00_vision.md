# 00 — Visión

## Problema

Diseñar un pavimento toma hoy 1–1.5 días por proyecto: hay que leer dos
estudios largos (47–650 páginas el de suelos, 40–83 el de tráfico), copiar
datos a mano, validar el resumen contra certificados y calcular con la
herramienta que corresponde a cada solución. Los documentos traen
inconsistencias y datos faltantes, y lo aprendido en diseños anteriores está
disperso en Excel sueltos.

## Usuarios y gates

| Actor | Rol en el sistema |
|---|---|
| Prospector | Define la solución que quiere la entidad y envía los estudios por el sistema interno de solicitudes. |
| Analista de ingeniería | Valida datos extraídos y observaciones (**gate G1**). |
| Jefe de ingeniería de pavimentos | Aprueba diseño y paquete (**gate G2**). Sus correcciones enseñan al sistema. |
| Cliente (entidad/consultora) | Recibe el informe. No interactúa con el agente. |

## Alcance

- Extraer y validar suelos y tráfico con procedencia por campo.
- Detectar si la solución pasa a **mixta** (algún CBR95 < 6 %).
- Preparar el cálculo con la herramienta correcta y registrar su salida.
- Comparar alternativas (incluido asfalto) con los mismos datos de origen.
- Redactar memoria de cálculo y presupuesto para revisión humana.
- Guardar memoria reutilizable por zona, tipo de suelo y solución.

## Fuera de alcance

- Elegir la solución comercial (la define el prospector).
- Firmar o asumir responsabilidad técnica.
- Reemplazar ensayos de laboratorio.
- Replicar OptiPave (metodología propietaria, modo manual).

## Criterio de éxito (metas a validar)

- Exactitud por campo ≥ 95 % contra el golden set.
- Recall de faltantes e inconsistencias ≥ 90 %.
- Tiempo de revisión del ingeniero < 0.5 día.
- 0 entregas sin aprobación G2.
