# Traza: 3 - grafo (aditivo)

Caso: `propio_v3_grafo_8_nodos_aditivo`

N = 8, aristas = 7, B = 5, γ = 0.5

## Caso aditivo: voraz sobre las utilidades agrupadas ũ_j = u_j + γ·d_j·h

Grados: {'N01': 3, 'N02': 1, 'N03': 2, 'N04': 0, 'N05': 3, 'N06': 2, 'N07': 3, 'N08': 0}
Hipótesis: {'tablas u crecientes y cóncavas': True, 'h creciente y cóncava': True}

| Unidad | Nodo | Ganancia marginal | Unidades del nodo | Utilidad acum. |
|---|---|---|---|---|
| 1 | N06 | 33.0000 | 1 | 33.0000 |
| 2 | N01 | 31.5000 | 1 | 64.5000 |
| 3 | N05 | 30.5000 | 1 | 95.0000 |
| 4 | N05 | 30.5000 | 2 | 125.5000 |
| 5 | N04 | 29.0000 | 1 | 154.5000 |

Reparto: {'N01': 1, 'N02': 0, 'N03': 0, 'N04': 1, 'N05': 2, 'N06': 1, 'N07': 0, 'N08': 0}
U agrupada = 154.5000; U en la forma original = 154.5000; óptimo por DP = 154.5000

### Verificación

- ✅ sum x <= B
- ✅ x <= tope

Tiempo del algoritmo (sin verificación): mediana 0.0479 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
