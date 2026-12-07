# Traza: 2 - T rondas con fallas

Caso: `variante_2`

T = 6, k = 12, B = 127; fallas: fijadas en el archivo
Tablas de utilidad crecientes y cóncavas: True
Lectura de la utilidad adoptada: por_ronda (se reporta también la acumulada)

## Resumen por política

| Política | Lectura | Utilidad del reparto | Presupuesto usado | Sin usar |
|---|---|---|---|---|
| concentrada | por_ronda | 4198.0000 | 243 | 0 |
| uniforme | por_ronda | 3760.0000 | 126 | 117 |
| adaptativa | por_ronda | 4697.0000 | 169 | 74 |
| concentrada | acumulada | 4198.0000 | 243 | 0 |
| uniforme | acumulada | 2809.0000 | 111 | 132 |
| adaptativa | acumulada | 3514.0000 | 173 | 70 |

## Política concentrada (lectura por_ronda)

### Ronda 1

Fallaron: N44, N45, N46, N47, N48, N49, N50; disponibles: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N24, N25, N26, N27, N28, N29, N30, N31, N32, N33, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N02 (+10.0000), paso 3: N03 (+10.0000), paso 4: N04 (+10.0000), paso 5: N05 (+10.0000), paso 6: N06 (+10.0000), paso 7: N07 (+10.0000), paso 8: N08 (+10.0000), paso 9: N09 (+10.0000), paso 10: N10 (+10.0000), paso 11: N11 (+10.0000), paso 12: N12 (+10.0000), paso regla 1: N29 (+398.0000), paso regla 1: N30 (+578.0000), paso regla 1: N37 (+753.0000), paso regla 1: N16 (+921.0000), paso regla 1: N40 (+1062.0000), paso regla 1: N38 (+1198.0000), paso regla 1: N34 (+1331.0000), paso regla 1: N20 (+1445.0000), paso regla 1: N26 (+1554.0000), paso regla 1: N25 (+1645.0000), paso regla 1: N19 (+1734.0000), paso regla 1: N13 (+1816.0000)
f(S) = 55.0000 elementos cubiertos

Topes de la política: {'N29': 9, 'N30': 10, 'N37': 9, 'N16': 9, 'N40': 8, 'N38': 9, 'N34': 10, 'N20': 8, 'N26': 6, 'N25': 8, 'N19': 8, 'N13': 7}
Reparto: {'N29': 9, 'N30': 10, 'N37': 9, 'N16': 9, 'N40': 8, 'N38': 9, 'N34': 10, 'N20': 8, 'N26': 6, 'N25': 8, 'N19': 8, 'N13': 7}  →  utilidad 1816.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N15, N16, N20, N28, N42, N46; disponibles: N14, N17, N18, N21, N22, N23, N24, N27, N31, N32, N33, N35, N36, N39, N41, N43, N44, N45, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N17 (+9.0000), paso 2: N36 (+9.0000), paso 3: N32 (+8.0000), paso 4: N39 (+8.0000), paso 5: N49 (+8.0000), paso 6: N22 (+7.0000), paso 7: N33 (+5.0000), paso 8: N48 (+5.0000), paso 9: N31 (+4.0000), paso 10: N35 (+4.0000), paso 11: N44 (+3.0000), paso 12: N14 (+2.0000), paso regla 1: N47 (+1067.0000), paso regla 1: N50 (+1144.0000), paso regla 1: N24 (+1193.0000), paso regla 1: N45 (+1225.0000)
f(S) = 65.0000 elementos cubiertos

Topes de la política: {'N36': 4, 'N39': 6, 'N49': 7, 'N22': 4, 'N33': 7, 'N31': 3, 'N44': 5, 'N14': 5, 'N47': 7, 'N50': 6, 'N24': 6, 'N45': 5}
Reparto: {'N36': 4, 'N39': 6, 'N49': 7, 'N22': 4, 'N33': 7, 'N31': 3, 'N44': 5, 'N14': 5, 'N47': 7, 'N50': 6, 'N24': 6, 'N45': 5}  →  utilidad 1225.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N24, N40; disponibles: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N27, N28, N32, N35, N41, N42, N43, N46, N48

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N02 (+10.0000), paso 3: N03 (+10.0000), paso 4: N04 (+10.0000), paso 5: N05 (+10.0000), paso 6: N06 (+10.0000), paso 7: N07 (+10.0000), paso 8: N08 (+10.0000), paso 9: N09 (+10.0000), paso 10: N10 (+10.0000), paso 11: N11 (+10.0000), paso 12: N12 (+10.0000), paso regla 1: N46 (+341.0000), paso regla 1: N42 (+433.0000), paso regla 1: N32 (+502.0000), paso regla 1: N28 (+563.0000), paso regla 1: N48 (+610.0000), paso regla 1: N41 (+653.0000), paso regla 1: N43 (+696.0000), paso regla 1: N27 (+730.0000), paso regla 1: N35 (+758.0000)
f(S) = 84.0000 elementos cubiertos

Topes de la política: {'N05': 1, 'N08': 1, 'N10': 1, 'N46': 10, 'N42': 6, 'N32': 4, 'N28': 4, 'N48': 6, 'N41': 5, 'N43': 3, 'N27': 3, 'N35': 5}
Reparto: {'N05': 1, 'N08': 1, 'N10': 1, 'N46': 10, 'N42': 6, 'N32': 4, 'N28': 4, 'N48': 6, 'N41': 5, 'N43': 3, 'N27': 3, 'N35': 5}  →  utilidad 758.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 4

Fallaron: N01, N03, N05, N07, N09, N11, N26, N27, N28, N29, N30, N31, N32, N33; disponibles: N02, N04, N06, N12, N15, N17, N18, N21, N23

Selección (voraz por cobertura): paso 1: N02 (+12.0000), paso 2: N04 (+10.0000), paso 3: N06 (+10.0000), paso 4: N12 (+10.0000), paso 5: N17 (+9.0000), paso 6: N18 (+7.0000), paso 7: N15 (+6.0000), paso 8: N21 (+4.0000), paso 9: N23 (+2.0000)
f(S) = 70.0000 elementos cubiertos

Topes de la política: {'N02': 1, 'N04': 1, 'N06': 1, 'N12': 1, 'N17': 4, 'N18': 4, 'N15': 3, 'N21': 4, 'N23': 4}
Reparto: {'N02': 1, 'N04': 1, 'N06': 1, 'N12': 1, 'N17': 4, 'N18': 4, 'N15': 3, 'N21': 4, 'N23': 4}  →  utilidad 325.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 5

Fallaron: N13, N16, N20, N24, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43; disponibles: N01, N03, N07, N09, N11

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N03 (+10.0000), paso 3: N07 (+10.0000), paso 4: N09 (+10.0000), paso 5: N11 (+10.0000)
f(S) = 52.0000 elementos cubiertos

Topes de la política: {'N01': 1, 'N03': 1, 'N07': 1, 'N09': 1, 'N11': 1}
Reparto: {'N01': 1, 'N03': 1, 'N07': 1, 'N09': 1, 'N11': 1}  →  utilidad 74.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 6

Fallaron: N01, N02, N05, N06, N09, N10, N17, N18, N21, N25, N30, N31, N44, N45, N46, N47; disponibles: 

Selección (voraz por cobertura): 
f(S) = 0.0000 elementos cubiertos

Topes de la política: {}
Reparto: {}  →  utilidad 0.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 1, 'N02': 1, 'N03': 1, 'N04': 1, 'N05': 1, 'N06': 1, 'N07': 1, 'N08': 1, 'N09': 1, 'N10': 1, 'N11': 1, 'N12': 1, 'N13': 7, 'N14': 5, 'N15': 3, 'N16': 9, 'N17': 4, 'N18': 4, 'N19': 8, 'N20': 8, 'N21': 4, 'N22': 4, 'N23': 4, 'N24': 6, 'N25': 8, 'N26': 6, 'N27': 3, 'N28': 4, 'N29': 9, 'N30': 10, 'N31': 3, 'N32': 4, 'N33': 7, 'N34': 10, 'N35': 5, 'N36': 4, 'N37': 9, 'N38': 9, 'N39': 6, 'N40': 8, 'N41': 5, 'N42': 6, 'N43': 3, 'N44': 5, 'N45': 5, 'N46': 10, 'N47': 7, 'N48': 6, 'N49': 7, 'N50': 6} (topes totales respetados: True)

## Política uniforme (lectura por_ronda)

### Ronda 1

Fallaron: N44, N45, N46, N47, N48, N49, N50; disponibles: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N24, N25, N26, N27, N28, N29, N30, N31, N32, N33, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N02 (+10.0000), paso 3: N03 (+10.0000), paso 4: N04 (+10.0000), paso 5: N05 (+10.0000), paso 6: N06 (+10.0000), paso 7: N07 (+10.0000), paso 8: N08 (+10.0000), paso 9: N09 (+10.0000), paso 10: N10 (+10.0000), paso 11: N11 (+10.0000), paso 12: N12 (+10.0000), paso regla 1: N16 (+279.0000), paso regla 1: N13 (+340.0000), paso regla 1: N37 (+398.0000), paso regla 1: N30 (+452.0000), paso regla 1: N34 (+497.0000), paso regla 1: N29 (+539.0000), paso regla 1: N38 (+580.0000), paso regla 1: N40 (+619.0000), paso regla 1: N25 (+654.0000), paso regla 1: N20 (+679.0000), paso regla 1: N19 (+697.0000), paso regla 1: N33 (+706.0000)
f(S) = 60.0000 elementos cubiertos

Topes de la política: {'N16': 2, 'N13': 2, 'N37': 2, 'N30': 2, 'N34': 2, 'N29': 2, 'N38': 2, 'N40': 2, 'N25': 2, 'N20': 2, 'N19': 2, 'N33': 2}
Reparto: {'N16': 2, 'N13': 2, 'N37': 2, 'N30': 2, 'N34': 2, 'N29': 2, 'N38': 2, 'N40': 2, 'N25': 2, 'N20': 2, 'N19': 2, 'N33': 2}  →  utilidad 706.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N15, N16, N20, N28, N42, N46; disponibles: N13, N14, N17, N18, N19, N21, N22, N23, N24, N25, N26, N27, N29, N30, N31, N32, N33, N34, N35, N36, N37, N38, N39, N40, N41, N43, N44, N45, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N17 (+9.0000), paso 2: N36 (+9.0000), paso 3: N13 (+8.0000), paso 4: N32 (+8.0000), paso 5: N39 (+8.0000), paso 6: N40 (+7.0000), paso 7: N22 (+5.0000), paso 8: N33 (+5.0000), paso 9: N48 (+5.0000), paso 10: N25 (+4.0000), paso 11: N35 (+4.0000), paso 12: N38 (+4.0000), paso regla 1: N37 (+511.0000), paso regla 1: N30 (+554.0000), paso regla 1: N49 (+597.0000), paso regla 1: N34 (+630.0000), paso regla 1: N29 (+661.0000), paso regla 1: N47 (+689.0000), paso regla 1: N19 (+706.0000)
f(S) = 59.0000 elementos cubiertos

Topes de la política: {'N13': 2, 'N40': 2, 'N33': 2, 'N25': 2, 'N38': 2, 'N37': 2, 'N30': 2, 'N49': 2, 'N34': 2, 'N29': 2, 'N47': 2, 'N19': 2}
Reparto: {'N13': 2, 'N40': 2, 'N33': 2, 'N25': 2, 'N38': 2, 'N37': 2, 'N30': 2, 'N49': 2, 'N34': 2, 'N29': 2, 'N47': 2, 'N19': 2}  →  utilidad 706.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N24, N40; disponibles: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N25, N26, N27, N28, N29, N30, N31, N32, N33, N34, N35, N36, N37, N38, N39, N41, N42, N43, N44, N45, N46, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N02 (+10.0000), paso 3: N03 (+10.0000), paso 4: N04 (+10.0000), paso 5: N05 (+10.0000), paso 6: N06 (+10.0000), paso 7: N07 (+10.0000), paso 8: N08 (+10.0000), paso 9: N09 (+10.0000), paso 10: N10 (+10.0000), paso 11: N11 (+10.0000), paso 12: N12 (+10.0000), paso regla 1: N37 (+277.0000), paso regla 1: N30 (+335.0000), paso regla 1: N49 (+391.0000), paso regla 1: N34 (+444.0000), paso regla 1: N29 (+488.0000), paso regla 1: N38 (+529.0000), paso regla 1: N47 (+569.0000), paso regla 1: N25 (+605.0000), paso regla 1: N33 (+624.0000), paso regla 1: N46 (+634.0000), paso regla 1: N26 (+638.0000), paso regla 1: N50 (+641.0000)
f(S) = 62.0000 elementos cubiertos

Topes de la política: {'N37': 2, 'N30': 2, 'N49': 2, 'N34': 2, 'N29': 2, 'N38': 2, 'N47': 2, 'N25': 2, 'N33': 2, 'N46': 2, 'N26': 1, 'N50': 1}
Reparto: {'N37': 2, 'N30': 2, 'N49': 2, 'N34': 2, 'N29': 2, 'N38': 2, 'N47': 2, 'N25': 2, 'N33': 2, 'N46': 2, 'N26': 1, 'N50': 1}  →  utilidad 641.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 4

Fallaron: N01, N03, N05, N07, N09, N11, N26, N27, N28, N29, N30, N31, N32, N33; disponibles: N02, N04, N06, N08, N10, N12, N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N24, N25, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43, N44, N45, N46, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N02 (+12.0000), paso 2: N04 (+10.0000), paso 3: N06 (+10.0000), paso 4: N08 (+10.0000), paso 5: N10 (+10.0000), paso 6: N12 (+10.0000), paso 7: N17 (+9.0000), paso 8: N36 (+9.0000), paso 9: N13 (+8.0000), paso 10: N39 (+8.0000), paso 11: N40 (+8.0000), paso 12: N38 (+7.0000), paso regla 1: N16 (+439.0000), paso regla 1: N37 (+497.0000), paso regla 1: N49 (+541.0000), paso regla 1: N34 (+584.0000), paso regla 1: N47 (+623.0000), paso regla 1: N25 (+651.0000), paso regla 1: N20 (+676.0000), paso regla 1: N19 (+695.0000), paso regla 1: N46 (+703.0000)
f(S) = 51.0000 elementos cubiertos

Topes de la política: {'N13': 2, 'N40': 2, 'N38': 2, 'N16': 2, 'N37': 2, 'N49': 2, 'N34': 2, 'N47': 2, 'N25': 2, 'N20': 2, 'N19': 2, 'N46': 2}
Reparto: {'N13': 2, 'N40': 2, 'N38': 2, 'N16': 2, 'N37': 2, 'N49': 2, 'N34': 2, 'N47': 2, 'N25': 2, 'N20': 2, 'N19': 2, 'N46': 2}  →  utilidad 703.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 5

Fallaron: N13, N16, N20, N24, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43; disponibles: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N14, N15, N17, N18, N19, N21, N22, N23, N26, N27, N28, N29, N30, N31, N32, N33, N44, N45, N46, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N02 (+10.0000), paso 3: N03 (+10.0000), paso 4: N04 (+10.0000), paso 5: N05 (+10.0000), paso 6: N06 (+10.0000), paso 7: N07 (+10.0000), paso 8: N08 (+10.0000), paso 9: N09 (+10.0000), paso 10: N10 (+10.0000), paso 11: N11 (+10.0000), paso 12: N12 (+10.0000), paso regla 1: N30 (+275.0000), paso regla 1: N29 (+331.0000), paso regla 1: N19 (+373.0000), paso regla 1: N46 (+404.0000), paso regla 1: N23 (+422.0000), paso regla 1: N26 (+438.0000), paso regla 1: N49 (+454.0000), paso regla 1: N50 (+468.0000), paso regla 1: N31 (+480.0000), paso regla 1: N14 (+483.0000), paso regla 1: N45 (+485.0000)
f(S) = 68.0000 elementos cubiertos

Topes de la política: {'N08': 1, 'N30': 2, 'N29': 2, 'N19': 2, 'N46': 2, 'N23': 1, 'N26': 1, 'N49': 1, 'N50': 1, 'N31': 1, 'N14': 1, 'N45': 1}
Reparto: {'N08': 1, 'N30': 2, 'N29': 2, 'N19': 2, 'N46': 2, 'N23': 1, 'N26': 1, 'N49': 1, 'N50': 1, 'N31': 1, 'N14': 1, 'N45': 1}  →  utilidad 485.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 6

Fallaron: N01, N02, N05, N06, N09, N10, N17, N18, N21, N25, N30, N31, N44, N45, N46, N47; disponibles: N03, N04, N07, N11, N12, N13, N14, N15, N16, N20, N22, N23, N24, N26, N27, N28, N29, N32, N33, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43, N48, N50

Selección (voraz por cobertura): paso 1: N03 (+12.0000), paso 2: N04 (+10.0000), paso 3: N07 (+10.0000), paso 4: N11 (+10.0000), paso 5: N12 (+10.0000), paso 6: N32 (+9.0000), paso 7: N35 (+9.0000), paso 8: N36 (+9.0000), paso 9: N33 (+8.0000), paso 10: N13 (+7.0000), paso 11: N40 (+7.0000), paso 12: N39 (+6.0000), paso regla 1: N16 (+351.0000), paso regla 1: N34 (+408.0000), paso regla 1: N20 (+456.0000), paso regla 1: N23 (+471.0000), paso regla 1: N26 (+485.0000), paso regla 1: N50 (+498.0000), paso regla 1: N37 (+509.0000), paso regla 1: N38 (+514.0000), paso regla 1: N43 (+518.0000), paso regla 1: N14 (+519.0000)
f(S) = 48.0000 elementos cubiertos

Topes de la política: {'N13': 1, 'N40': 2, 'N16': 2, 'N34': 2, 'N20': 2, 'N23': 1, 'N26': 1, 'N50': 1, 'N37': 1, 'N38': 1, 'N43': 1, 'N14': 1}
Reparto: {'N13': 1, 'N40': 2, 'N16': 2, 'N34': 2, 'N20': 2, 'N23': 1, 'N26': 1, 'N50': 1, 'N37': 1, 'N38': 1, 'N43': 1, 'N14': 1}  →  utilidad 519.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 1, 'N09': 0, 'N10': 0, 'N11': 0, 'N12': 0, 'N13': 7, 'N14': 2, 'N15': 0, 'N16': 6, 'N17': 0, 'N18': 0, 'N19': 8, 'N20': 6, 'N21': 0, 'N22': 0, 'N23': 2, 'N24': 0, 'N25': 8, 'N26': 3, 'N27': 0, 'N28': 0, 'N29': 8, 'N30': 8, 'N31': 1, 'N32': 0, 'N33': 6, 'N34': 10, 'N35': 0, 'N36': 0, 'N37': 9, 'N38': 9, 'N39': 0, 'N40': 8, 'N41': 0, 'N42': 0, 'N43': 1, 'N44': 0, 'N45': 1, 'N46': 6, 'N47': 6, 'N48': 0, 'N49': 7, 'N50': 3} (topes totales respetados: True)

## Política adaptativa (lectura por_ronda)

### Ronda 1

Fallaron: N44, N45, N46, N47, N48, N49, N50; disponibles: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N24, N25, N26, N27, N28, N29, N30, N31, N32, N33, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N02 (+10.0000), paso 3: N03 (+10.0000), paso 4: N04 (+10.0000), paso 5: N05 (+10.0000), paso 6: N06 (+10.0000), paso 7: N07 (+10.0000), paso 8: N08 (+10.0000), paso 9: N09 (+10.0000), paso 10: N10 (+10.0000), paso 11: N11 (+10.0000), paso 12: N12 (+10.0000), paso regla 1: N16 (+279.0000), paso regla 1: N13 (+340.0000), paso regla 1: N37 (+398.0000), paso regla 1: N30 (+452.0000), paso regla 1: N34 (+497.0000), paso regla 1: N29 (+539.0000), paso regla 1: N38 (+580.0000), paso regla 1: N40 (+619.0000), paso regla 1: N25 (+654.0000), paso regla 1: N20 (+679.0000), paso regla 1: N19 (+697.0000), paso regla 1: N33 (+706.0000)
f(S) = 60.0000 elementos cubiertos

Topes de la política: {'N16': 2, 'N13': 2, 'N37': 2, 'N30': 2, 'N34': 2, 'N29': 2, 'N38': 2, 'N40': 2, 'N25': 2, 'N20': 2, 'N19': 2, 'N33': 2}
Reparto: {'N16': 2, 'N13': 2, 'N37': 2, 'N30': 2, 'N34': 2, 'N29': 2, 'N38': 2, 'N40': 2, 'N25': 2, 'N20': 2, 'N19': 2, 'N33': 2}  →  utilidad 706.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 2

Fallaron: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N15, N16, N20, N28, N42, N46; disponibles: N13, N14, N17, N18, N19, N21, N22, N23, N24, N25, N26, N27, N29, N30, N31, N32, N33, N34, N35, N36, N37, N38, N39, N40, N41, N43, N44, N45, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N17 (+9.0000), paso 2: N36 (+9.0000), paso 3: N13 (+8.0000), paso 4: N32 (+8.0000), paso 5: N39 (+8.0000), paso 6: N40 (+7.0000), paso 7: N22 (+5.0000), paso 8: N33 (+5.0000), paso 9: N48 (+5.0000), paso 10: N25 (+4.0000), paso 11: N35 (+4.0000), paso 12: N38 (+4.0000), paso regla 1: N26 (+506.0000), paso regla 1: N50 (+554.0000), paso regla 1: N37 (+596.0000), paso regla 1: N30 (+629.0000), paso regla 1: N49 (+661.0000), paso regla 1: N34 (+691.0000), paso regla 1: N29 (+718.0000), paso regla 1: N24 (+743.0000), paso regla 1: N47 (+747.0000)
f(S) = 55.0000 elementos cubiertos

Topes de la política: {'N40': 2, 'N25': 2, 'N38': 2, 'N26': 2, 'N50': 2, 'N37': 2, 'N30': 2, 'N49': 2, 'N34': 2, 'N29': 2, 'N24': 2, 'N47': 2}
Reparto: {'N40': 2, 'N25': 2, 'N38': 2, 'N26': 2, 'N50': 2, 'N37': 2, 'N30': 2, 'N49': 2, 'N34': 2, 'N29': 2, 'N24': 2, 'N47': 2}  →  utilidad 747.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 3

Fallaron: N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N24, N40; disponibles: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N25, N26, N27, N28, N29, N30, N31, N32, N33, N34, N35, N36, N37, N38, N39, N41, N42, N43, N44, N45, N46, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N02 (+10.0000), paso 3: N03 (+10.0000), paso 4: N04 (+10.0000), paso 5: N05 (+10.0000), paso 6: N06 (+10.0000), paso 7: N07 (+10.0000), paso 8: N08 (+10.0000), paso 9: N09 (+10.0000), paso 10: N10 (+10.0000), paso 11: N11 (+10.0000), paso 12: N12 (+10.0000), paso regla 1: N37 (+277.0000), paso regla 1: N45 (+336.0000), paso regla 1: N30 (+392.0000), paso regla 1: N49 (+446.0000), paso regla 1: N34 (+491.0000), paso regla 1: N29 (+533.0000), paso regla 1: N44 (+575.0000), paso regla 1: N38 (+614.0000), paso regla 1: N47 (+651.0000), paso regla 1: N46 (+678.0000), paso regla 1: N39 (+702.0000), paso regla 1: N42 (+723.0000)
f(S) = 67.0000 elementos cubiertos

Topes de la política: {'N37': 2, 'N45': 2, 'N30': 2, 'N49': 2, 'N34': 2, 'N29': 2, 'N44': 2, 'N38': 2, 'N47': 2, 'N46': 3, 'N39': 2, 'N42': 2}
Reparto: {'N37': 2, 'N45': 2, 'N30': 2, 'N49': 2, 'N34': 2, 'N29': 2, 'N44': 2, 'N38': 2, 'N47': 2, 'N46': 3, 'N39': 2, 'N42': 2}  →  utilidad 723.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 4

Fallaron: N01, N03, N05, N07, N09, N11, N26, N27, N28, N29, N30, N31, N32, N33; disponibles: N02, N04, N06, N08, N10, N12, N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N24, N25, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43, N44, N45, N46, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N02 (+12.0000), paso 2: N04 (+10.0000), paso 3: N06 (+10.0000), paso 4: N08 (+10.0000), paso 5: N10 (+10.0000), paso 6: N12 (+10.0000), paso 7: N17 (+9.0000), paso 8: N36 (+9.0000), paso 9: N13 (+8.0000), paso 10: N39 (+8.0000), paso 11: N40 (+8.0000), paso 12: N38 (+7.0000), paso regla 1: N16 (+503.0000), paso regla 1: N50 (+564.0000), paso regla 1: N23 (+608.0000), paso regla 1: N34 (+651.0000), paso regla 1: N22 (+681.0000), paso regla 1: N24 (+710.0000), paso regla 1: N14 (+735.0000), paso regla 1: N25 (+758.0000), paso regla 1: N46 (+760.0000)
f(S) = 61.0000 elementos cubiertos

Topes de la política: {'N13': 2, 'N39': 2, 'N40': 2, 'N16': 3, 'N50': 2, 'N23': 2, 'N34': 2, 'N22': 2, 'N24': 2, 'N14': 2, 'N25': 2, 'N46': 3}
Reparto: {'N13': 2, 'N39': 2, 'N40': 2, 'N16': 3, 'N50': 2, 'N23': 2, 'N34': 2, 'N22': 2, 'N24': 2, 'N14': 2, 'N25': 2, 'N46': 3}  →  utilidad 760.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 5

Fallaron: N13, N16, N20, N24, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43; disponibles: N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N14, N15, N17, N18, N19, N21, N22, N23, N25, N26, N27, N28, N29, N30, N31, N32, N33, N44, N45, N46, N47, N48, N49, N50

Selección (voraz por cobertura): paso 1: N01 (+12.0000), paso 2: N02 (+10.0000), paso 3: N03 (+10.0000), paso 4: N04 (+10.0000), paso 5: N05 (+10.0000), paso 6: N06 (+10.0000), paso 7: N07 (+10.0000), paso 8: N08 (+10.0000), paso 9: N09 (+10.0000), paso 10: N10 (+10.0000), paso 11: N11 (+10.0000), paso 12: N12 (+10.0000), paso regla 1: N19 (+283.0000), paso regla 1: N26 (+347.0000), paso regla 1: N45 (+404.0000), paso regla 1: N30 (+458.0000), paso regla 1: N31 (+504.0000), paso regla 1: N49 (+548.0000), paso regla 1: N29 (+590.0000), paso regla 1: N44 (+630.0000), paso regla 1: N32 (+667.0000), paso regla 1: N47 (+696.0000), paso regla 1: N14 (+722.0000), paso regla 1: N33 (+745.0000)
f(S) = 56.0000 elementos cubiertos

Topes de la política: {'N19': 3, 'N26': 2, 'N45': 2, 'N30': 2, 'N31': 2, 'N49': 2, 'N29': 2, 'N44': 2, 'N32': 2, 'N47': 2, 'N14': 2, 'N33': 3}
Reparto: {'N19': 3, 'N26': 2, 'N45': 2, 'N30': 2, 'N31': 2, 'N49': 2, 'N29': 2, 'N44': 2, 'N32': 2, 'N47': 2, 'N14': 2, 'N33': 3}  →  utilidad 745.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

### Ronda 6

Fallaron: N01, N02, N05, N06, N09, N10, N17, N18, N21, N25, N30, N31, N44, N45, N46, N47; disponibles: N03, N04, N07, N08, N11, N12, N13, N14, N15, N16, N19, N20, N22, N23, N24, N26, N27, N28, N29, N32, N33, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43, N48, N49, N50

Selección (voraz por cobertura): paso 1: N03 (+12.0000), paso 2: N04 (+10.0000), paso 3: N07 (+10.0000), paso 4: N08 (+10.0000), paso 5: N11 (+10.0000), paso 6: N12 (+10.0000), paso 7: N32 (+9.0000), paso 8: N35 (+9.0000), paso 9: N36 (+9.0000), paso 10: N33 (+8.0000), paso 11: N49 (+8.0000), paso 12: N40 (+7.0000), paso regla 1: N16 (+535.0000), paso regla 1: N20 (+651.0000), paso regla 1: N37 (+737.0000), paso regla 1: N42 (+805.0000), paso regla 1: N13 (+867.0000), paso regla 1: N38 (+919.0000), paso regla 1: N19 (+955.0000), paso regla 1: N28 (+984.0000), paso regla 1: N26 (+1003.0000), paso regla 1: N50 (+1012.0000), paso regla 1: N48 (+1016.0000)
f(S) = 54.0000 elementos cubiertos

Topes de la política: {'N36': 4, 'N16': 4, 'N20': 6, 'N37': 3, 'N42': 4, 'N13': 3, 'N38': 3, 'N19': 3, 'N28': 4, 'N26': 2, 'N50': 2, 'N48': 6}
Reparto: {'N36': 4, 'N16': 4, 'N20': 6, 'N37': 3, 'N42': 4, 'N13': 3, 'N38': 3, 'N19': 3, 'N28': 4, 'N26': 2, 'N50': 2, 'N48': 6}  →  utilidad 1016.0000

- ✅ |S| <= k
- ✅ S sin fallidos
- ✅ sum x <= B
- ✅ x <= tope de la politica

Recibido en total por nodo: {'N01': 0, 'N02': 0, 'N03': 0, 'N04': 0, 'N05': 0, 'N06': 0, 'N07': 0, 'N08': 0, 'N09': 0, 'N10': 0, 'N11': 0, 'N12': 0, 'N13': 7, 'N14': 4, 'N15': 0, 'N16': 9, 'N17': 0, 'N18': 0, 'N19': 8, 'N20': 8, 'N21': 0, 'N22': 2, 'N23': 2, 'N24': 4, 'N25': 6, 'N26': 6, 'N27': 0, 'N28': 4, 'N29': 8, 'N30': 8, 'N31': 2, 'N32': 2, 'N33': 5, 'N34': 8, 'N35': 0, 'N36': 4, 'N37': 9, 'N38': 9, 'N39': 4, 'N40': 6, 'N41': 0, 'N42': 6, 'N43': 0, 'N44': 4, 'N45': 4, 'N46': 6, 'N47': 6, 'N48': 6, 'N49': 6, 'N50': 6} (topes totales respetados: True)

Tiempo del algoritmo (sin verificación): mediana 2539.5621 ms de 5 repeticiones (time.perf_counter).

**Todas las verificaciones cumplen: True**
