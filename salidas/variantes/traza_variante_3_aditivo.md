# Traza: 3 - grafo (aditivo)

Caso: `variante_3_aditivo`

N = 10, aristas = 14, B = 8, γ = 1.0

## Caso aditivo: voraz sobre las utilidades agrupadas ũ_j = u_j + γ·d_j·h

Grados: {'N01': 2, 'N02': 3, 'N03': 3, 'N04': 3, 'N05': 4, 'N06': 3, 'N07': 3, 'N08': 3, 'N09': 3, 'N10': 1}
Hipótesis: {'tablas u crecientes y cóncavas': True, 'h creciente y cóncava': True}

| Unidad | Nodo | Ganancia marginal | Unidades del nodo | Utilidad acum. |
|---|---|---|---|---|
| 1 | N05 | 20.0000 | 1 | 20.0000 |
| 2 | N03 | 16.0000 | 1 | 36.0000 |
| 3 | N07 | 15.0000 | 1 | 51.0000 |
| 4 | N02 | 14.0000 | 1 | 65.0000 |
| 5 | N08 | 14.0000 | 1 | 79.0000 |
| 6 | N04 | 13.0000 | 1 | 92.0000 |
| 7 | N05 | 13.0000 | 2 | 105.0000 |
| 8 | N09 | 13.0000 | 1 | 118.0000 |

Reparto: {'N01': 0, 'N02': 1, 'N03': 1, 'N04': 1, 'N05': 2, 'N06': 0, 'N07': 1, 'N08': 1, 'N09': 1, 'N10': 0}
U agrupada = 118.0000; U en la forma original = 118.0000; óptimo por DP = 118.0000

### Verificación

- ✅ sum x <= B
- ✅ x <= tope

Tiempo del algoritmo (sin verificación): mediana 0.0587 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
