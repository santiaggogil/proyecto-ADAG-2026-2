# Traza: 2 - T rondas con fallas

Caso: `entrada_G2_red_15_nodos_v2`

T = 3, k = 5, B = 30; fallas: aleatorias (q = 0.2, semilla = 2026)
Tablas de utilidad crecientes y cóncavas: True
Lectura de la utilidad adoptada: por_ronda (se reporta también la acumulada)

## Resumen por política

| Política | Lectura | Utilidad del reparto | Presupuesto usado | Sin usar |
|---|---|---|---|---|
| concentrada | por_ronda | 274.6725 | 90 | 180 |
| uniforme | por_ronda | 273.9841 | 90 | 180 |
| adaptativa | por_ronda | 275.0132 | 90 | 180 |
| concentrada | acumulada | 156.2162 | 90 | 180 |
| uniforme | acumulada | 154.4579 | 90 | 180 |
| adaptativa | acumulada | 156.2162 | 90 | 180 |

## Política concentrada (lectura por_ronda)

### Ronda 1

Fallaron: N01, N05; disponibles: N02, N03, N04, N06, N07, N08, N09, N10, N11, N12, N13, N14, N15

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N15 (+5.5306), paso 5: N13 (+2.3479)
f(S) = 145.5795 elementos cubiertos

Topes de la política: {'N11': 18, 'N14': 18, 'N09': 18, 'N15': 18, 'N13': 18}
Reparto: {'N11': 5, 'N14': 7, 'N09': 7, 'N15': 6, 'N13': 5}  →  utilidad 88.5640

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N02, N15; disponibles: N01, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N13, N14

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N13 (+4.1325), paso 5: N12 (+2.7628)
f(S) = 144.5963 elementos cubiertos

Topes de la política: {'N11': 13, 'N14': 11, 'N09': 11, 'N13': 13, 'N12': 18}
Reparto: {'N11': 5, 'N14': 6, 'N09': 6, 'N13': 5, 'N12': 8}  →  utilidad 93.3344

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N08, N15; disponibles: N01, N02, N03, N04, N05, N06, N07, N09, N10, N11, N12, N13, N14

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N13 (+4.1325), paso 5: N12 (+2.7628)
f(S) = 144.5963 elementos cubiertos

Topes de la política: {'N11': 8, 'N14': 5, 'N09': 5, 'N13': 8, 'N12': 10}
Reparto: {'N11': 5, 'N14': 5, 'N09': 5, 'N13': 6, 'N12': 9}  →  utilidad 92.7741

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 18, 'N10': 0, 'N11': 15, 'N12': 17, 'N13': 16, 'N14': 18, 'N15': 6} (topes totales respetados: True)

## Política uniforme (lectura por_ronda)

### Ronda 1

Fallaron: N01, N05; disponibles: N02, N03, N04, N06, N07, N08, N09, N10, N11, N12, N13, N14, N15

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N15 (+5.5306), paso 5: N13 (+2.3479)
f(S) = 145.5795 elementos cubiertos

Topes de la política: {'N11': 6, 'N14': 6, 'N09': 6, 'N15': 6, 'N13': 6}
Reparto: {'N11': 6, 'N14': 6, 'N09': 6, 'N15': 6, 'N13': 6}  →  utilidad 88.3443

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N02, N15; disponibles: N01, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N13, N14

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N13 (+4.1325), paso 5: N12 (+2.7628)
f(S) = 144.5963 elementos cubiertos

Topes de la política: {'N11': 6, 'N14': 6, 'N09': 6, 'N13': 6, 'N12': 6}
Reparto: {'N11': 6, 'N14': 6, 'N09': 6, 'N13': 6, 'N12': 6}  →  utilidad 92.8199

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N08, N15; disponibles: N01, N02, N03, N04, N05, N06, N07, N09, N10, N11, N12, N13, N14

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N13 (+4.1325), paso 5: N12 (+2.7628)
f(S) = 144.5963 elementos cubiertos

Topes de la política: {'N11': 6, 'N14': 6, 'N09': 6, 'N13': 6, 'N12': 6}
Reparto: {'N11': 6, 'N14': 6, 'N09': 6, 'N13': 6, 'N12': 6}  →  utilidad 92.8199

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 18, 'N10': 0, 'N11': 18, 'N12': 12, 'N13': 18, 'N14': 18, 'N15': 6} (topes totales respetados: True)

## Política adaptativa (lectura por_ronda)

### Ronda 1

Fallaron: N01, N05; disponibles: N02, N03, N04, N06, N07, N08, N09, N10, N11, N12, N13, N14, N15

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N15 (+5.5306), paso 5: N13 (+2.3479)
f(S) = 145.5795 elementos cubiertos

Topes de la política: {'N11': 6, 'N14': 6, 'N09': 6, 'N15': 6, 'N13': 6}
Reparto: {'N11': 6, 'N14': 6, 'N09': 6, 'N15': 6, 'N13': 6}  →  utilidad 88.3443

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N02, N15; disponibles: N01, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N13, N14

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N13 (+4.1325), paso 5: N12 (+2.7628)
f(S) = 144.5963 elementos cubiertos

Topes de la política: {'N11': 6, 'N14': 6, 'N09': 6, 'N13': 6, 'N12': 9}
Reparto: {'N11': 5, 'N14': 6, 'N09': 6, 'N13': 5, 'N12': 8}  →  utilidad 93.3344

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N08, N15; disponibles: N01, N02, N03, N04, N05, N06, N07, N09, N10, N11, N12, N13, N14

Selección (voraz por cobertura): paso 1: N11 (+103.4900), paso 2: N14 (+24.2782), paso 3: N09 (+9.9327), paso 4: N13 (+4.1325), paso 5: N12 (+2.7628)
f(S) = 144.5963 elementos cubiertos

Topes de la política: {'N11': 7, 'N14': 6, 'N09': 6, 'N13': 7, 'N12': 10}
Reparto: {'N11': 5, 'N14': 6, 'N09': 6, 'N13': 5, 'N12': 8}  →  utilidad 93.3344

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 18, 'N10': 0, 'N11': 16, 'N12': 16, 'N13': 16, 'N14': 18, 'N15': 6} (topes totales respetados: True)

Tiempo del algoritmo (sin verificación): mediana 3.8862 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
