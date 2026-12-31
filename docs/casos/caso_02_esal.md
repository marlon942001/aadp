# Caso 02 (Proyecto B) — Cálculo del ESAL: reglas, golden y contraste

Documento único del ESAL. El resumen de la fórmula para programar está en
`docs/02_contrato_datos.md` (§Cálculo del ESAL); aquí están el detalle por fuente, el
golden y lo que se aprendió del Excel de macros.

**Resultado:** la memoria del Proyecto B declara 228,586 EE sin mostrar la fórmula. Se
reproduce exactamente (**228,586.24**) con los datos del estudio de tráfico y los factores
por peso de eje de la plantilla del área, en modo flexible.

## 1. Reglas vigentes

| Tema | Regla |
|---|---|
| Qué ESAL se usa | **Si el estudio lo trae, el del estudio; Python lo recalcula siempre** y registra la diferencia como observación para G1. Si no lo trae, el valor de diseño es el de Python. |
| Cuándo se pide el dato | Solo si faltan el IMDA por tipo o las tasas. La falta de la sección de EE no bloquea. |
| Modo | Estabilización y adoquín → flexible. Rígido → concreto. |
| Período `n` | 10 años en estabilización. |
| `Fd×Fc` | 0.50 (1 calzada, 2 sentidos, 1 carril por sentido; MTC 2014, Cuadro 6.1). Si el IMDA ya viene por sentido, no se aplica `Fd`. |
| `Fp` | 1.0, salvo que el estudio traiga la presión de neumáticos o su propio `Fp`. |
| Tasas `r` | Las del estudio, por grupo: ligeros (incluye Pick Up) y pesados. |
| `Fvp` | Por peso de eje. Sin censo de cargas se usan los valores por defecto y se registra `supuesto_fvp`. |
| IMDA inconsistente | `imda_diseno = max(publicado, recalculado)`; se registra `discrepancia_imda` si difieren más de 1 veh/día o 1 %. |
| Fechas distintas | Se usa la más reciente y se registra la otra. No afecta el cálculo. |

## 2. Fórmula

```text
EE_i  = IMDA_i × 365 × Fd × Fc × Fp × Fvp_i × Fca_grupo(i)
Fca   = ((1 + r)^n − 1) / r
Fvp_i = Σ_ejes (P_eje / denominador)^exponente
ESAL  = Σ EE_i
```

| Eje | Flexible | Concreto |
|---|---|---|
| Simple, rueda simple `S1` | (P/6.6)^4 | (P/6.6)^4.1 |
| Simple, rueda doble `S2` | (P/8.2)^4 | (P/8.2)^4.1 |
| Tándem `TA1` | (P/14.8)^4 | (P/13.0)^4.1 |
| Tándem `TA2` | (P/15.1)^4 | (P/13.3)^4.1 |
| Trídem `TR1` | (P/20.7)^3.9 | (P/16.6)^4.0 |
| Trídem `TR2` | (P/21.8)^3.9 | (P/17.5)^4.0 |

Valores por defecto en modo flexible, sin censo de cargas:

| Código | Vehículo | Pesos (t) | `Fvp` |
|---|---|---|---:|
| `N2` | Pick Up | 2 + 2 | 0.0169 (se redondea a 4 decimales) |
| `C2` | Camión 2E | 7 (S1) + 11 (S2) | 4.503654 |
| `C3` | Camión 3E | 7 (S1) + 18 (TA2) | 3.284580 |

## 3. Dónde está cada dato en el estudio del Proyecto B

| Dato | Valor | Ubicación |
|---|---|---|
| IMDA E-01 publicado (tramo crítico) | Pick Up 26, C2 23, C3 4 = 53 | Cuadro 10, pág. 17 |
| IMDA E-02 publicado | 13, 12, 4 = 29 | Cuadro 11, pág. 18 |
| Conteo crudo E-01 (7 días) | 175, 139, 18 | Cuadros 06 y 07, págs. 14–15 |
| Factor estacional | ligero 1.026477; pesado 1.114546 | págs. 12 y 17 |
| IMDA E-01 recalculado | 25.66, 22.13, 2.87 = 50.66 | conteo ÷ 7 × factor estacional |
| Tasas | ligeros 0.12 %; pesados 1.48 % | Cuadros 27 y 28, págs. 31–32 |
| Proyección | 2024–2034 (10 años) | Cuadro 32, pág. 35 |
| Censo de cargas y ESAL | no existen | todo el documento |

**Observaciones para G1 (no bloquean):**
- El IMDA publicado (53) no sale del conteo propio (50.66 → 51). Se usa 53.
- El Cuadro 09 de E-02 (pág. 16) repite el Cuadro 06 de E-01 (pág. 14).
- El Cuadro 04 (pág. 10) fecha el conteo el 15–21/01/2024; el texto (pág. 12) y la tabla
  (pág. 14), el 10–16/06/2024. Se usa junio.

## 4. Golden del Proyecto B (E-01)

| Tipo | IMDA | `Fvp` | Tasa | `Fca` | EE |
|---|---:|---:|---:|---:|---:|
| Pick Up (N2) | 26 | 0.0169 | 0.12 % | 10.054173 | 806.25 |
| Camión 2E (C2) | 23 | 4.503654 | 1.48 % | 10.692978 | 202,140.98 |
| Camión 3E (C3) | 4 | 3.284580 | 1.48 % | 10.692978 | 25,639.02 |
| **Total** | **53** | | | | **228,586.24 → 228,586** |

Valores que **no** son el golden y sirven para reconocer un error:

| Si sale… | Es porque… |
|---:|---|
| 227,736.37 | Se usó la tabla simplificada MTC (Pick Up 0, C2 4.5, C3 3.3) |
| 213,387.75 | Se usó el IMDA recalculado y redondeado (26, 22, 3) |
| ≈ 244,450–244,500 | Se calculó en modo concreto |
| ≈ 251,445 | Se aplicó `Fp` = 1.1 |

## 5. Contraste preliminar del Proyecto A

El estudio del Proyecto A sí trae el ESAL, así que **el valor de diseño es 373,823**. Con
sus propios datos se puede contrastar la parte de camiones:

| Dato | Valor | Ubicación (página PDF) |
|---|---|---|
| IMDA E-01 sin proyecto | C2 27, C3 6 (total 222) | 19 y 66 |
| IMDA E-01 con proyecto | C2 32, C3 7 (total 257) | 66 y 68 |
| Tasas | ligeros 3.05 %; pesados 1.45 % | 68 |
| `Fp` del estudio | 1.1 en camiones, 1.0 en ligeros | 56 |

| Camiones C2 + C3 | EE | Frente al estudio |
|---|---:|---:|
| Estudio (309,229 + 52,757) | 361,986 | — |
| Python, IMDA con proyecto, `Fp` 1.1 | 358,229 | −1.0 % |
| Python, IMDA con proyecto, `Fp` 1.0 | 325,663 | −10.0 % |
| Python, IMDA sin proyecto, `Fp` 1.0 | 275,378 | −23.9 % |

Lectura: el estudio usa el tráfico **con proyecto** y `Fp` = 1.1; con esos dos datos la
fórmula propia queda a 1 %. Falta el `Fvp` por defecto de la combi (11,479 EE en el estudio)
para contrastar el total. Quedan dos preguntas para G1:

- **T-01:** ¿el recálculo debe usar el IMDA con proyecto (incluye tráfico generado) cuando
  el estudio lo trae? En el Proyecto B se usó el IMDA base.
- **T-02:** ¿qué diferencia se acepta entre el estudio y el recálculo antes de detener el
  diseño? Hoy solo se registra.

## 6. El Excel de macros como contraste

`Diseño_final_mod_8 (ESAL CORREGIDO).xlsm` es una plantilla genérica: no contiene datos del
Proyecto B y no forma parte del pipeline. Para repetir el contraste a mano:

| Paso | Celda |
|---|---|
| Tipo de diseño = `ASFALTO` | `INICIO!C13` |
| Período = 10 | `DISEÑO!G6` |
| IMDA: Pick Up, C2, C3 | `EE!D28`, `EE!D46`, `EE!D48` |
| Tasa de ligeros y Pick Up; tasa de camiones | `MATRIZ EE!C`, `MATRIZ EE!F` |
| Resultado | suma de `MATRIZ EE!J4:AE4` |

- El estado guardado (concreto, 20 años, 2.5 %, 5,558,306.18 EE) es residuo de otra corrida.
- `EE!L16:L79` son valores fijos que escribe la macro «Calcular EE»; si no se ejecuta, el
  total queda desactualizado.
- La columna `D` («CAMIONETAS») de `MATRIZ EE` no la usa ninguna fórmula.
- Si el Excel guardado y el estudio difieren, manda el estudio.

## 7. Pendiente con el área técnica

1. ¿Los pesos por defecto valen para todo proyecto sin censo de cargas?
2. ¿Existe la tabla diaria real de E-02?
3. T-01 y T-02 (§5).

**Fuentes:** memoria del Proyecto B, págs. 2, 4 y 5; estudio de tráfico del Proyecto B,
págs. 10–18, 21 y 31–35; estudio de tráfico del Proyecto A, págs. 19, 56–62 y 66–68; Manual
de Carreteras MTC 2014 (Suelos y Pavimentos), Cuadros 6.1 y 6.2, págs. 62–73.
