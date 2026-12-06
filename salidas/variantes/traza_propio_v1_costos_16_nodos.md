# Traza: 1 - costos de participación (Khuller et al., 1999)

Caso: `propio_v1_costos_16_nodos`

Presupuesto de participación: 17

### Voraz por razón ganancia/costo (Khuller, parte A)

| Paso | Candidato | Ganancia | Costo | Razón | ¿Cabe? | Gasto acum. | Utilidad acum. |
|---|---|---|---|---|---|---|---|
| 1 | N06 | 5.0000 | 1 | 5.0000 | sí | 1 | 5.0000 |
| 2 | N08 | 4.0000 | 1 | 4.0000 | sí | 2 | 9.0000 |
| 3 | N01 | 3.0000 | 1 | 3.0000 | sí | 3 | 12.0000 |
| 4 | N03 | 2.0000 | 1 | 2.0000 | sí | 4 | 14.0000 |
| 5 | N12 | 2.0000 | 1 | 2.0000 | sí | 5 | 16.0000 |
| 6 | N05 | 3.0000 | 3 | 1.0000 | sí | 8 | 19.0000 |
| 7 | N15 | 2.0000 | 2 | 1.0000 | sí | 10 | 21.0000 |
| 8 | N02 | 2.0000 | 5 | 0.4000 | sí | 15 | 23.0000 |
| 9 | N10 | 2.0000 | 5 | 0.4000 | no (se descarta) | 15 | 23.0000 |
| 10 | N04 | 2.0000 | 6 | 0.3333 | no (se descarta) | 15 | 23.0000 |
| 11 | N14 | 1.0000 | 3 | 0.3333 | no (se descarta) | 15 | 23.0000 |
| 12 | N16 | 1.0000 | 6 | 0.1667 | no (se descarta) | 15 | 23.0000 |
| 13 | N07 | 0.0000 | 6 | 0.0000 | no (se descarta) | 15 | 23.0000 |
| 14 | N09 | 0.0000 | 5 | 0.0000 | no (se descarta) | 15 | 23.0000 |
| 15 | N11 | 0.0000 | 6 | 0.0000 | no (se descarta) | 15 | 23.0000 |
| 16 | N13 | 0.0000 | 5 | 0.0000 | no (se descarta) | 15 | 23.0000 |

Parte A (voraz por razón): f = 23.0000
Parte B (mejor nodo individual): N02 con f = 5.0000
**Resultado de Khuller (voraz_por_razon):** S = {N06, N08, N01, N03, N12, N05, N15, N02}, f = 23.0000, costo = 15

Enumeración parcial (garantía 1−1/e, 556 inicios de 3 nodos): {N01, N02, N05, N06, N08, N12, N15, N14}, f = 24.0000, costo = 17

Óptimo por fuerza bruta (6095 subconjuntos factibles): {N01, N02, N05, N06, N08, N12, N14, N15}, f = 24; razón = 0.9583 (cota ½(1−1/e) = 0.3161); razón de la enumeración parcial = 1.0000 (cota 1−1/e = 0.6321)

### Verificación

- ✅ costo <= W
- ✅ sin repetidos
- ✅ enumeración parcial: costo <= W
- ✅ razon >= ½(1-1/e)
- ✅ enumeración: razón >= 1-1/e

Tiempo del algoritmo (sin verificación): mediana 0.1758 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
