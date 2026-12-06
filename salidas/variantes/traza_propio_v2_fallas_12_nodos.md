# Traza: 2 - T rondas con fallas

Caso: `propio_v2_fallas_12_nodos`

T = 4, k = 3, B = 8; fallas: aleatorias (q = 0.25, semilla = 2026)
Tablas de utilidad crecientes y cóncavas: True
Lectura de la utilidad adoptada: por_ronda (se reporta también la acumulada)

## Resumen por política

| Política | Lectura | Utilidad del reparto | Presupuesto usado | Sin usar |
|---|---|---|---|---|
| concentrada | por_ronda | 522.0000 | 25 | 8 |
| uniforme | por_ronda | 323.0000 | 12 | 21 |
| adaptativa | por_ronda | 406.0000 | 16 | 17 |
| concentrada | acumulada | 467.0000 | 25 | 8 |
| uniforme | acumulada | 267.0000 | 12 | 21 |
| adaptativa | acumulada | 310.0000 | 16 | 17 |

## Política concentrada (lectura por_ronda)

### Ronda 1

Fallaron: N01, N05, N06; disponibles: N02, N03, N04, N07, N08, N09, N10, N11, N12

Selección (voraz por cobertura): paso 1: N07 (+5.0000), paso 2: N11 (+5.0000), paso 3: N02 (+4.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N07': 4, 'N11': 4, 'N02': 4}
Reparto: {'N07': 2, 'N11': 3, 'N02': 3}  →  utilidad 195.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N03, N05, N11; disponibles: N01, N02, N04, N06, N07, N08, N09, N10, N12

Selección (voraz por cobertura): paso 1: N01 (+5.0000), paso 2: N06 (+5.0000), paso 3: N10 (+3.0000)
f(S) = 13.0000 elementos cubiertos

Topes de la política: {'N01': 1, 'N06': 3, 'N10': 1}
Reparto: {'N01': 1, 'N06': 3, 'N10': 1}  →  utilidad 83.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N06; disponibles: N02, N03, N04, N05, N07, N08, N09, N11, N12

Selección (voraz por cobertura): paso 1: N07 (+5.0000), paso 2: N11 (+5.0000), paso 3: N02 (+4.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N07': 2, 'N11': 1, 'N02': 1}
Reparto: {'N07': 2, 'N11': 1, 'N02': 1}  →  utilidad 105.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 4

Fallaron: N02, N09; disponibles: N03, N04, N05, N08, N12

Selección (voraz por cobertura): paso 1: N08 (+4.0000), paso 2: N04 (+3.0000), paso 3: N05 (+3.0000)
f(S) = 10.0000 elementos cubiertos

Topes de la política: {'N08': 4, 'N04': 4, 'N05': 1}
Reparto: {'N08': 4, 'N04': 3, 'N05': 1}  →  utilidad 139.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 1, 'N02': 4, 'N03': 0, 'N04': 3, 'N05': 1, 'N06': 3, 'N07': 4, 'N08': 4, 'N09': 0, 'N10': 1, 'N11': 4, 'N12': 0} (topes totales respetados: True)

## Política uniforme (lectura por_ronda)

### Ronda 1

Fallaron: N01, N05, N06; disponibles: N02, N03, N04, N07, N08, N09, N10, N11, N12

Selección (voraz por cobertura): paso 1: N07 (+5.0000), paso 2: N11 (+5.0000), paso 3: N02 (+4.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N07': 1, 'N11': 1, 'N02': 1}
Reparto: {'N07': 1, 'N11': 1, 'N02': 1}  →  utilidad 86.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N03, N05, N11; disponibles: N01, N02, N04, N06, N07, N08, N09, N10, N12

Selección (voraz por cobertura): paso 1: N01 (+5.0000), paso 2: N06 (+5.0000), paso 3: N10 (+3.0000)
f(S) = 13.0000 elementos cubiertos

Topes de la política: {'N01': 1, 'N06': 1, 'N10': 1}
Reparto: {'N01': 1, 'N06': 1, 'N10': 1}  →  utilidad 63.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N06; disponibles: N02, N03, N04, N05, N07, N08, N09, N11, N12

Selección (voraz por cobertura): paso 1: N07 (+5.0000), paso 2: N11 (+5.0000), paso 3: N02 (+4.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N07': 1, 'N11': 1, 'N02': 1}
Reparto: {'N07': 1, 'N11': 1, 'N02': 1}  →  utilidad 86.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 4

Fallaron: N02, N09; disponibles: N03, N04, N05, N06, N07, N08, N11, N12

Selección (voraz por cobertura): paso 1: N06 (+5.0000), paso 2: N07 (+5.0000), paso 3: N11 (+4.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N06': 1, 'N07': 1, 'N11': 1}
Reparto: {'N06': 1, 'N07': 1, 'N11': 1}  →  utilidad 88.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 1, 'N02': 2, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 2, 'N07': 3, 'N08': 0, 'N09': 0, 'N10': 1, 'N11': 3, 'N12': 0} (topes totales respetados: True)

## Política adaptativa (lectura por_ronda)

### Ronda 1

Fallaron: N01, N05, N06; disponibles: N02, N03, N04, N07, N08, N09, N10, N11, N12

Selección (voraz por cobertura): paso 1: N07 (+5.0000), paso 2: N11 (+5.0000), paso 3: N02 (+4.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N07': 1, 'N11': 1, 'N02': 1}
Reparto: {'N07': 1, 'N11': 1, 'N02': 1}  →  utilidad 86.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N03, N05, N11; disponibles: N01, N02, N04, N06, N07, N08, N09, N10, N12

Selección (voraz por cobertura): paso 1: N01 (+5.0000), paso 2: N06 (+5.0000), paso 3: N10 (+3.0000)
f(S) = 13.0000 elementos cubiertos

Topes de la política: {'N01': 1, 'N06': 1, 'N10': 1}
Reparto: {'N01': 1, 'N06': 1, 'N10': 1}  →  utilidad 63.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N06; disponibles: N02, N03, N04, N05, N07, N08, N09, N11, N12

Selección (voraz por cobertura): paso 1: N07 (+5.0000), paso 2: N11 (+5.0000), paso 3: N02 (+4.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N07': 2, 'N11': 2, 'N02': 2}
Reparto: {'N07': 2, 'N11': 2, 'N02': 2}  →  utilidad 154.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 4

Fallaron: N02, N09; disponibles: N03, N04, N05, N06, N07, N08, N11, N12

Selección (voraz por cobertura): paso 1: N06 (+5.0000), paso 2: N07 (+5.0000), paso 3: N11 (+4.0000)
f(S) = 14.0000 elementos cubiertos

Topes de la política: {'N06': 2, 'N07': 1, 'N11': 1}
Reparto: {'N06': 2, 'N07': 1, 'N11': 1}  →  utilidad 103.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 1, 'N02': 3, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 3, 'N07': 4, 'N08': 0, 'N09': 0, 'N10': 1, 'N11': 4, 'N12': 0} (topes totales respetados: True)

Tiempo del algoritmo (sin verificación): mediana 1.1116 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
