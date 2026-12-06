# Traza: 1 - costos de participación (Khuller et al., 1999)

Caso: `entrada_G2_red_15_nodos_v1`

Presupuesto de participación: 24

## Ronda 1

### Voraz por razón ganancia/costo (Khuller, parte A)

| Paso | Candidato | Ganancia | Costo | Razón | ¿Cabe? | Gasto acum. | Utilidad acum. |
|---|---|---|---|---|---|---|---|
| 1 | N05 | 82.6000 | 2 | 41.3000 | sí | 2 | 82.6000 |
| 2 | N09 | 37.9502 | 3 | 12.6501 | sí | 5 | 120.5503 |
| 3 | N14 | 14.3046 | 3 | 4.7682 | sí | 8 | 134.8548 |
| 4 | N11 | 6.3467 | 4 | 1.5867 | sí | 12 | 141.2015 |
| 5 | N15 | 3.9040 | 6 | 0.6507 | sí | 18 | 145.1056 |
| 6 | N01 | 0.8855 | 3 | 0.2952 | sí | 21 | 145.9911 |
| 7 | N13 | 1.2797 | 7 | 0.1828 | no (se descarta) | 21 | 145.9911 |
| 8 | N07 | 0.5927 | 4 | 0.1482 | no (se descarta) | 21 | 145.9911 |
| 9 | N12 | 0.6847 | 5 | 0.1369 | no (se descarta) | 21 | 145.9911 |
| 10 | N03 | 0.5430 | 4 | 0.1358 | no (se descarta) | 21 | 145.9911 |
| 11 | N08 | 0.5646 | 5 | 0.1129 | no (se descarta) | 21 | 145.9911 |
| 12 | N02 | 0.5525 | 5 | 0.1105 | no (se descarta) | 21 | 145.9911 |
| 13 | N10 | 0.6162 | 6 | 0.1027 | no (se descarta) | 21 | 145.9911 |
| 14 | N04 | 0.5491 | 6 | 0.0915 | no (se descarta) | 21 | 145.9911 |
| 15 | N06 | 0.5717 | 7 | 0.0817 | no (se descarta) | 21 | 145.9911 |

Parte A (voraz por razón): f = 145.9911
Parte B (mejor nodo individual): N11 con f = 103.4900
**Resultado de Khuller (voraz_por_razon):** S = {N05, N09, N14, N11, N15, N01}, f = 145.9911, costo = 21

Enumeración parcial (garantía 1−1/e, 455 inicios de 3 nodos): {N05, N09, N12, N14, N11, N15}, f = 146.2714, costo = 23

Reparto de B (voraz de la Parte 1): {'N05': 4, 'N09': 6, 'N14': 6, 'N11': 4, 'N15': 5, 'N01': 5}  →  utilidad 95.9552

Óptimo por fuerza bruta (4501 subconjuntos factibles): {N05, N09, N11, N12, N14, N15}, f = 146.2714; razón = 0.9981 (cota ½(1−1/e) = 0.3161); razón de la enumeración parcial = 1.0000 (cota 1−1/e = 0.6321)

### Verificación

- ✅ costo <= P
- ✅ sin repetidos y elegibles
- ✅ sum x <= B
- ✅ x_i <= restante
- ✅ enumeración parcial: costo <= P
- ✅ razon >= ½(1-1/e)
- ✅ enumeración: razón >= 1-1/e

Tiempo del algoritmo (sin verificación): mediana 0.4227 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
