# Traza: 3 - grafo (competencia)

Caso: `entrada_G2_red_15_nodos_v3_competencia`

N = 15, aristas = 105, B = 30, γ = 0.5

## Caso de competencia: heurística

### Paso 1: voraz por ganancia neta

| Unidad | Nodo elegido | Ganancia neta |
|---|---|---|
| 1 | N14 | 7.0008 |
| 2 | N09 | 6.6311 |
| 3 | N15 | 6.1344 |
| 4 | N13 | 5.1247 |
| 5 | N11 | 4.4800 |
| 6 | N14 | 3.4144 |
| 7 | N09 | 3.2012 |
| 8 | N15 | 2.9168 |
| 9 | N13 | 2.3448 |
| 10 | N11 | 1.9785 |
| 11 | N14 | 1.8718 |
| 12 | N09 | 1.7224 |
| 13 | N15 | 1.5243 |
| 14 | N14 | 1.1388 |
| 15 | N13 | 1.0519 |
| 16 | N09 | 0.9459 |
| 17 | N15 | 0.7932 |
| 18 | N11 | 0.6567 |
| 19 | N14 | 0.5240 |
| 20 | N09 | 0.4299 |
| 21 | N15 | 0.3056 |
| 22 | N13 | 0.2399 |
| 23 | N14 | 0.1382 |
| 24 | N09 | 0.0588 |

Voraz: {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 6, 'N10': 0, 'N11': 3, 'N12': 0, 'N13': 4, 'N14': 6, 'N15': 5}  →  U = 54.6281

### Paso 2: mejor nodo individual: N14  →  U = 29.7388

### Paso 3: búsqueda local desde «voraz»: 0 traslados


**Heurística:** {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 6, 'N10': 0, 'N11': 3, 'N12': 0, 'N13': 4, 'N14': 6, 'N15': 5}  →  U = 54.6281

Óptimo por fuerza bruta (302792 asignaciones): {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 6, 'N10': 0, 'N11': 3, 'N12': 0, 'N13': 4, 'N14': 6, 'N15': 5}  →  U = 54.6281; razón heurística = 1.0000, razón voraz = 1.0000

### Verificación

- ✅ sum x <= B
- ✅ x <= tope

Tiempo del algoritmo (sin verificación): mediana 0.9166 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
