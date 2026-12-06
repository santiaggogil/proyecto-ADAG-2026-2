# Traza: 2 - T rondas con fallas

Caso: `variante_2`

T = 3, k = 4, B = 15; fallas: fijadas en el archivo
Tablas de utilidad crecientes y cóncavas: True
Lectura de la utilidad adoptada: por_ronda (se reporta también la acumulada)

## Resumen por política

| Política | Lectura | Utilidad del reparto | Presupuesto usado | Sin usar |
|---|---|---|---|---|
| concentrada | por_ronda | 389.0000 | 22 | 0 |
| uniforme | por_ronda | 260.0000 | 12 | 10 |
| adaptativa | por_ronda | 404.0000 | 18 | 4 |
| concentrada | acumulada | 389.0000 | 22 | 0 |
| uniforme | acumulada | 241.0000 | 12 | 10 |
| adaptativa | acumulada | 368.0000 | 18 | 4 |

## Política concentrada (lectura por_ronda)

### Ronda 1

Fallaron: N09, N10; disponibles: N01, N02, N03, N04, N05, N06, N07, N08

Selección (voraz por cobertura): paso 1: N01 (+9.0000), paso 2: N02 (+8.0000), paso 3: N03 (+7.0000), paso 4: N04 (+6.0000)
f(S) = 30.0000 elementos cubiertos

Topes de la política: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1}
Reparto: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1}  →  utilidad 30.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N01, N02, N03, N04, N10; disponibles: N05, N06, N07, N08, N09

Selección (voraz por cobertura): paso 1: N05 (+5.0000), paso 2: N06 (+4.0000), paso 3: N07 (+3.0000), paso 4: N08 (+2.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N05': 3, 'N06': 3, 'N07': 3, 'N08': 3}
Reparto: {'N05': 3, 'N06': 3, 'N07': 3, 'N08': 3}  →  utilidad 232.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N01, N02, N03, N04; disponibles: N09, N10

Selección (voraz por cobertura): paso 1: N10 (+6.0000), paso 2: N09 (+1.0000)
f(S) = 7.0000 elementos cubiertos

Topes de la política: {'N10': 3, 'N09': 3}
Reparto: {'N10': 3, 'N09': 3}  →  utilidad 127.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1, 'N05': 3, 'N06': 3, 'N07': 3, 'N08': 3, 'N09': 3, 'N10': 3} (topes totales respetados: True)

## Política uniforme (lectura por_ronda)

### Ronda 1

Fallaron: N09, N10; disponibles: N01, N02, N03, N04, N05, N06, N07, N08

Selección (voraz por cobertura): paso 1: N01 (+9.0000), paso 2: N02 (+8.0000), paso 3: N03 (+7.0000), paso 4: N04 (+6.0000)
f(S) = 30.0000 elementos cubiertos

Topes de la política: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1}
Reparto: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1}  →  utilidad 30.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N01, N02, N03, N04, N10; disponibles: N05, N06, N07, N08, N09

Selección (voraz por cobertura): paso 1: N05 (+5.0000), paso 2: N06 (+4.0000), paso 3: N07 (+3.0000), paso 4: N08 (+2.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N05': 1, 'N06': 1, 'N07': 1, 'N08': 1}
Reparto: {'N05': 1, 'N06': 1, 'N07': 1, 'N08': 1}  →  utilidad 102.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N01, N02, N03, N04; disponibles: N05, N06, N07, N08, N09, N10

Selección (voraz por cobertura): paso 1: N10 (+6.0000), paso 2: N05 (+5.0000), paso 3: N06 (+4.0000), paso 4: N07 (+3.0000)
f(S) = 18.0000 elementos cubiertos

Topes de la política: {'N10': 1, 'N05': 1, 'N06': 1, 'N07': 1}
Reparto: {'N10': 1, 'N05': 1, 'N06': 1, 'N07': 1}  →  utilidad 128.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1, 'N05': 2, 'N06': 2, 'N07': 2, 'N08': 1, 'N09': 0, 'N10': 1} (topes totales respetados: True)

## Política adaptativa (lectura por_ronda)

### Ronda 1

Fallaron: N09, N10; disponibles: N01, N02, N03, N04, N05, N06, N07, N08

Selección (voraz por cobertura): paso 1: N01 (+9.0000), paso 2: N02 (+8.0000), paso 3: N03 (+7.0000), paso 4: N04 (+6.0000)
f(S) = 30.0000 elementos cubiertos

Topes de la política: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1}
Reparto: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1}  →  utilidad 30.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N01, N02, N03, N04, N10; disponibles: N05, N06, N07, N08, N09

Selección (voraz por cobertura): paso 1: N05 (+5.0000), paso 2: N06 (+4.0000), paso 3: N07 (+3.0000), paso 4: N08 (+2.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N05': 2, 'N06': 2, 'N07': 2, 'N08': 2}
Reparto: {'N05': 2, 'N06': 2, 'N07': 2, 'N08': 2}  →  utilidad 178.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N01, N02, N03, N04; disponibles: N05, N06, N07, N08, N09, N10

Selección (voraz por cobertura): paso 1: N10 (+6.0000), paso 2: N05 (+5.0000), paso 3: N06 (+4.0000), paso 4: N07 (+3.0000)
f(S) = 18.0000 elementos cubiertos

Topes de la política: {'N10': 3, 'N05': 1, 'N06': 1, 'N07': 1}
Reparto: {'N10': 3, 'N05': 1, 'N06': 1, 'N07': 1}  →  utilidad 196.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1, 'N05': 3, 'N06': 3, 'N07': 3, 'N08': 2, 'N09': 0, 'N10': 3} (topes totales respetados: True)

Tiempo del algoritmo (sin verificación): mediana 0.7078 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
