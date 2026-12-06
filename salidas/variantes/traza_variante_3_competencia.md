# Traza: 3 - grafo (competencia)

Caso: `variante_3_competencia`

N = 10, aristas = 14, B = 2, γ = 1.0

## Caso de competencia: heurística

### Paso 1: voraz por ganancia neta

| Unidad | Nodo elegido | Ganancia neta |
|---|---|---|
| 1 | N10 | 12.0000 |
| 2 | N10 | 4.0000 |

Voraz: {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 0, 'N10': 2}  →  U = 16.0000

### Paso 2: mejor nodo individual: N09  →  U = 18.0000

### Paso 3: búsqueda local desde «mejor_individual»: 0 traslados


**Heurística:** {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 2, 'N10': 0}  →  U = 18.0000

Óptimo por fuerza bruta (66 asignaciones): {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 2, 'N10': 0}  →  U = 18.0000; razón heurística = 1.0000, razón voraz = 0.8889

### Verificación

- ✅ sum x <= B
- ✅ x <= tope

Tiempo del algoritmo (sin verificación): mediana 0.1707 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
