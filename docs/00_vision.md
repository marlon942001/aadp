# 00 — Visión

## Problema

Diseñar un pavimento toma hoy 1–1.5 días por proyecto: hay que leer dos o tres estudios
largos (suelos: 47–650 páginas; tráfico: 37–83), copiar datos a mano, contrastar el resumen
con los certificados y calcular con la herramienta que corresponde. Los documentos traen
inconsistencias y datos faltantes, y lo aprendido en diseños anteriores está disperso en
Excel sueltos. En estabilización, además, la decisión de reutilizar el suelo existente o
traer material de cantera se toma de forma empírica.

## Usuarios

| Actor | Rol en el sistema |
|---|---|
| Prospector | Define la solución que quiere la entidad y envía los estudios por el sistema interno de solicitudes. |
| Analista de ingeniería | Usuario principal. Elige y sube los estudios (ingesta), y valida datos y observaciones (**G1**). |
| Jefe de ingeniería de pavimentos | Aprueba diseño, reemplazo con cantera y paquete (**G2**). Sus correcciones enseñan al sistema. |
| Cliente (entidad o consultora) | Recibe el informe. No interactúa con el agente. |

## Alcance v1: estabilización de suelos

- Recibir los PDF que elige el analista, verificarlos y dejar un manifiesto de entradas.
- Extraer y validar suelos, tráfico y canteras, con procedencia por registro.
- Reproducir la Tabla 01 (Resultados de EMS) de la memoria.
- Clasificar cada calicata y decidir entre suelo propio, capa de rodadura existente o cantera.
- Resolver el ESAL de diseño (el del estudio si existe; si no, calculado) y contrastarlo con
  un cálculo propio.
- Preparar la corrida de WinDepav (modo manual) y validar sus resultados.
- Generar los dos entregables para G2: **memoria de cálculo (PDF)** y **presupuesto (Excel)**.
- Guardar lecciones reutilizables por zona, tipo de suelo y solución.

## v2: ingesta desde la fuente

El sistema se conecta donde los prospectores suben la información y recibe todo sin filtrar
(`.rar`, `.docx`, versiones repetidas, planos). El modelo clasifica, descarta, ubica páginas,
selecciona y extrae; solo pide validaciones al jefe de ingeniería. El diseño y los entregables no
cambian.

## Fase posterior

Se incorpora sobre el mismo contrato cuando la v1 esté probada:

| Solución | Herramienta actual | En el agente |
|---|---|---|
| Rígido (AASHTO 93), adoquinado y asfalto | Excel con macros | Réplica en Python validada con casos históricos |
| Optimizado (losas cortas) | OptiPave (licencia de pago) | Modo manual; no se replica |
| Mixta (mejoramiento + pavimento encima) | WinDepav + la del pavimento | Dos módulos que colaboran |
| Comparativa, incluido asfalto | Las anteriores | Precio por m² y vida útil con los mismos datos |

## Fuera de alcance

- Elegir la solución comercial: la define el prospector.
- Firmar o asumir la responsabilidad técnica.
- Reemplazar ensayos de laboratorio: la dosificación final se confirma ahí.

## Criterio de éxito (metas por medir)

- Exactitud por campo ≥ 95 % contra el golden set.
- Recall de faltantes e inconsistencias ≥ 90 %.
- 0 calicatas con CBR95 < 6 % sin decisión de reúso o cantera.
- Revisión del ingeniero < 0.5 día.
- 0 entregas sin aprobación G2.
