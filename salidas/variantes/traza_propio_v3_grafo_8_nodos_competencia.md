# Traza: 3 - grafo (competencia)

Caso: `propio_v3_grafo_8_nodos_competencia`

N = 8, aristas = 7, B = 5, γ = 0.5

## Caso de competencia: heurística

### Paso 1: voraz por ganancia neta

| Unidad | Nodo elegido | Ganancia neta |
|---|---|---|
| 1 | N04 | 29.0000 |
| 2 | N06 | 28.0000 |
| 3 | N01 | 18.8000 |
| 4 | N05 | 17.9000 |
| 5 | N05 | 17.9000 |

Voraz: {'N01': 1, 'N02': 0, 'N03': 0, 'N04': 1, 'N05': 2, 'N06': 1, 'N07': 0, 'N08': 0}  →  U = 111.6000

### Paso 2: mejor nodo individual: N05  →  U = 65.0000

### Paso 3: búsqueda local desde «voraz»: 1 traslados

- pasada 1: una unidad de N06 a N01 (mejora 8.4000)

**Heurística:** {'N01': 2, 'N02': 0, 'N03': 0, 'N04': 1, 'N05': 2, 'N06': 0, 'N07': 0, 'N08': 0}  →  U = 120.0000

Óptimo por fuerza bruta (954 asignaciones): {'N01': 2, 'N02': 0, 'N03': 0, 'N04': 1, 'N05': 2, 'N06': 0, 'N07': 0, 'N08': 0}  →  U = 120.0000; razón heurística = 1.0000, razón voraz = 0.9300

### Verificación

- ✅ sum x <= B
- ✅ x <= tope

Tiempo del algoritmo (sin verificación): mediana 0.5132 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
