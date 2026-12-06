# Traza: 1 - costos de participación (Khuller et al., 1999)

Caso: `variante_1`

Presupuesto de participación: 12

### Voraz por razón ganancia/costo (Khuller, parte A)

| Paso | Candidato | Ganancia | Costo | Razón | ¿Cabe? | Gasto acum. | Utilidad acum. |
|---|---|---|---|---|---|---|---|
| 1 | N01 | 3.0000 | 2 | 1.5000 | sí | 2 | 3.0000 |
| 2 | N08 | 3.0000 | 2 | 1.5000 | sí | 4 | 6.0000 |
| 3 | N05 | 4.0000 | 5 | 0.8000 | sí | 9 | 10.0000 |
| 4 | N02 | 2.0000 | 3 | 0.6667 | sí | 12 | 12.0000 |
| 5 | N03 | 0.0000 | 4 | 0.0000 | no (se descarta) | 12 | 12.0000 |
| 6 | N04 | 0.0000 | 1 | 0.0000 | no (se descarta) | 12 | 12.0000 |
| 7 | N06 | 0.0000 | 3 | 0.0000 | no (se descarta) | 12 | 12.0000 |
| 8 | N07 | 0.0000 | 6 | 0.0000 | no (se descarta) | 12 | 12.0000 |
| 9 | N09 | 0.0000 | 4 | 0.0000 | no (se descarta) | 12 | 12.0000 |
| 10 | N10 | 0.0000 | 5 | 0.0000 | no (se descarta) | 12 | 12.0000 |

Parte A (voraz por razón): f = 12.0000
Parte B (mejor nodo individual): N05 con f = 4.0000
**Resultado de Khuller (voraz_por_razon):** S = {N01, N08, N05, N02}, f = 12.0000, costo = 12

Enumeración parcial (garantía 1−1/e, 96 inicios de 3 nodos): {N01, N02, N05, N08}, f = 12.0000, costo = 12

Óptimo por fuerza bruta (215 subconjuntos factibles): {N01, N02, N05, N08}, f = 12; razón = 1.0000 (cota ½(1−1/e) = 0.3161); razón de la enumeración parcial = 1.0000 (cota 1−1/e = 0.6321)

### Verificación

- ✅ costo <= W
- ✅ sin repetidos
- ✅ enumeración parcial: costo <= W
- ✅ razon >= ½(1-1/e)
- ✅ enumeración: razón >= 1-1/e

Tiempo del algoritmo (sin verificación): mediana 0.0671 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
