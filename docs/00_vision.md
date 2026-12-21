# 00 — Visión

## Problema

Diseñar un pavimento toma hoy 1–1.5 días por proyecto: hay que leer dos
estudios largos (47–650 páginas el de suelos, 40–83 el de tráfico), copiar
datos a mano, validar el resumen contra certificados y calcular con la
herramienta que corresponde. Los documentos traen inconsistencias y datos
faltantes, y lo aprendido en diseños anteriores está disperso en Excel sueltos.
En estabilización de suelos, además, la decisión de reutilizar el suelo
existente o reemplazarlo por material de cantera se hace hoy de forma empírica.

## Usuarios y gates

| Actor | Rol en el sistema |
|---|---|
| Prospector | Define la solución que quiere la entidad y envía los estudios por el sistema interno de solicitudes (suelos, tráfico y, cuando se pide, canteras). |
| Analista de ingeniería | Valida datos extraídos y observaciones (**gate G1**). |
| Jefe de ingeniería de pavimentos | Aprueba diseño, cantera/reemplazo y paquete (**gate G2**). Sus correcciones enseñan al sistema. |
| Cliente (entidad/consultora) | Recibe el informe. No interactúa con el agente. |

## Alcance v1 — foco: estabilización de suelos

Decisión de alcance (16/12/2026): primero se resuelven **todas las casuísticas
de estabilización / mejoramiento de suelos**; los demás tipos de pavimento se
agregan después, cuando esta base esté sólida.

- Extraer y validar `estudio_suelos`, `estudio_trafico` y
  `estudio_canteras` (3er documento condicional), con procedencia por registro.
- Validar el contenido como parte de la extracción (esquema, evidencia,
  conteos, ΣEE = total).
- Clasificar cada calicata: CBR95 ≥ 6 % → apta; CBR95 < 6 % → requiere
  mejoramiento.
- Para CBR95 < 6 %, decidir de forma determinista si el suelo propio cumple
  reúso (IP < 20, pasa #200 < 35, clasificación AASHTO) o si requiere cantera.
- Resolver las tres situaciones: mejorable con suelo propio, requiere cantera
  disponible en el estudio/expediente, o requiere cantera sin datos (alerta al
  especialista + solicitud de `estudio_canteras` al prospector).
- Validar que la cantera cumpla los criterios; registrar la aprobación humana.
- Preparar el cálculo de estabilización con WinDepav (modo manual) y redactar
  memoria/presupuesto para revisión (G2).
- Guardar memoria reutilizable por zona, tipo de suelo y solución.

## Fase posterior (no v1)

- Otros tipos de pavimento: rígido (AASHTO 93 con Excel/macros), flexible,
  adoquinado y la comparativa entre alternativas.
- Presupuesto general y comparativas de costo de ciclo de vida.
- Se incorporarán cuando el módulo de estabilización de suelos esté completo y
  probado, reutilizando el mismo contrato JSON y la misma arquitectura.

## Fuera de alcance

- Elegir la solución comercial (la define el prospector).
- Firmar o asumir responsabilidad técnica.
- Reemplazar ensayos de laboratorio (la dosificación final y la resistencia se
  confirman en laboratorio).
- Replicar OptiPave (metodología propietaria, modo manual).

## Criterio de éxito (metas a validar)

- Exactitud por campo ≥ 95 % contra el golden set.
- Recall de faltantes e inconsistencias ≥ 90 %.
- 0 casos con CBR95 < 6 % sin decisión de reúso/cantera registrada.
- Tiempo de revisión del ingeniero < 0.5 día.
- 0 entregas sin aprobación G2.
