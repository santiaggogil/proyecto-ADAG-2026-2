# ADAG 2026-B · Grupo 2 — Reparto de presupuesto y selección de participantes

Proyecto de Análisis y Diseño de Algoritmos (Universidad de Caldas): solución base y las tres variantes obligatorias.

En cada ronda, el programa toma dos decisiones:

1. **Parte II – Selección:** el algoritmo voraz submodular elige `k` participantes. Garantiza al menos `1 − 1/e ≈ 63,2 %` del óptimo (Nemhauser, Wolsey y Fisher, 1978) y cuesta `O(k·N²)`.
2. **Parte I – Reparto:** el algoritmo voraz con montículo reparte el presupuesto `B` entre los elegidos. Es óptimo exacto y cuesta `O(N + B log N)`.

La ronda 1 de la salida de `main.py` es la solución de las Partes 1 y 2. El programa repite además el proceso durante las `T` rondas del archivo, con el presupuesto total de cada nodo, lo que equivale a la variante 2 sin fallas.

Las variantes obligatorias están implementadas en `solucion/variantes/` y se ejecutan con `variantes.py`:

| Variante | Algoritmo | Garantía |
|---|---|---|
| 1. Costos de participación | Khuller, Moss y Naor (1999): voraz por razón + mejor nodo individual; y enumeración parcial | `½(1 − 1/e)` y `1 − 1/e` |
| 2. `T` rondas con fallas | Simulación con fallas fijadas o aleatorias; políticas concentrada, uniforme y adaptativa | La de cada ronda |
| 3. Nodos relacionados (grafo) | Aditivo: voraz con utilidades agrupadas. Competitivo: voraz + mejor nodo individual + búsqueda local | Exacto / heurística |


## Documentación

El informe técnico y el manual técnico se entregan aparte, en PDF:

- **Informe técnico:** formalización, prueba de NP-dificultad, deducción de las funciones de eficiencia, variantes, demostraciones y resultados experimentales.
- **Manual técnico:** implementación, estructura del código, formatos de entrada y salida, ejecución y limitaciones.


## Requisitos

- Python 3.10 o superior (probado con Python 3.13.7).
- La solución usa solo la biblioteca estándar de Python.
- `matplotlib` es opcional y solo se usa en `experimentos.py` y `experimentos_variantes.py` para dibujar las figuras.


## Obtener el proyecto

```
git clone https://github.com/santiaggogil/proyecto-ADAG-2026-2.git
cd proyecto-ADAG-2026-2
```

Todos los comandos de este README se ejecutan desde la carpeta raíz del proyecto, la que contiene `main.py`. Funcionan igual en CMD, PowerShell y la terminal de VS Code (Terminal → Nuevo terminal). En Linux o macOS, use `python3` en lugar de `python` y `/` en lugar de `\` en las rutas.


## Ejecución de la solución base

Ejecutar todos los casos de la carpeta `casos`:

```
python main.py
```

Ejecutar solo el caso de la profesora:

```
python main.py casos\entrada_G2_red_15_nodos.json
```

Ejecutar cualquier otro archivo con el mismo formato:

```
python main.py ruta\a\otro_caso.json
```

Ejecutar solo los algoritmos, sin calcular los óptimos exactos (fuerza bruta y programación dinámica):

```
python main.py --sin-verificacion
```

Usar más repeticiones para medir el tiempo (por defecto, 5):

```
python main.py --repeticiones 20
```

Para probar un caso suelto sin sobrescribir `salidas\tiempos.csv`, use otra carpeta de salida:

```
python main.py casos\entrada_G2_red_15_nodos.json --salida prueba
```

El programa termina con código 0 si todos los casos se leyeron bien y se cumplen todas las restricciones obligatorias.


## Ejecución de las variantes

Ejecutar todos los casos de variantes (`casos\variantes\*.json`) y el caso de 15 nodos:

```
python variantes.py
```

Ejecutar un caso de variantes. El tipo de variante se detecta solo, con el campo `"variante"` del archivo:

```
python variantes.py casos\variantes\variante_1.json
python variantes.py casos\variantes\variante_3.json --salida prueba
```

Ejecutar las tres variantes sobre un archivo con el formato de la base, indicando los parámetros que ese archivo no trae (`γ` de la variante 3; `q` y semilla de la variante 2):

```
python variantes.py casos\entrada_G2_red_15_nodos.json --gamma 0.5 --q 0.2 --semilla 2026
```

Opciones: `--salida CARPETA`, `--sin-verificacion` y `--repeticiones R`, igual que en `main.py`. El programa termina con código 0 si todos los archivos se leyeron bien y se cumplen todas las verificaciones.

Para guardar la salida de la consola en UTF-8 desde PowerShell, la redirección debe hacerla CMD:

```
cmd /c "python variantes.py > salidas\variantes_consola.txt"
```


## Salidas

La carpeta `salidas` se crea automáticamente al ejecutar.

`main.py` genera:

- `resultado_<caso>.json`: resultados completos. Incluye la selección, las ganancias marginales, el reparto, la verificación de restricciones, la comparación con el óptimo y los tiempos.
- `traza_<caso>.md`: la misma traza en formato legible, con tablas por ronda.
- `tiempos.csv`: una fila por caso, con el tiempo (mediana y mínimo de 5 repeticiones), las utilidades y el cumplimiento de restricciones.

`variantes.py` genera, en `salidas\variantes\`:

- `resultado_<caso>.json` y `traza_<caso>.md` de cada caso de variante: selección o reparto, traza paso a paso, comparación con el óptimo y verificaciones.
- `tiempos.csv`: una fila por caso de variante.


## Pruebas

```
python -m unittest -v
```

Debe terminar con `Ran 59 tests ... OK` (25 de la solución base y 34 de las variantes). Las pruebas comprueban que:

- las funciones de utilidad cumplen sus propiedades: concavidad, monotonía y submodularidad;
- el voraz de reparto coincide con una programación dinámica exacta en 300 instancias aleatorias;
- el voraz de selección respeta la cota `1 − 1/e` frente a la fuerza bruta;
- Khuller respeta `½(1 − 1/e)` y la enumeración parcial `1 − 1/e` frente a la fuerza bruta;
- con `q = 0`, la variante 2 reproduce exactamente la solución base;
- el reparto aditivo es óptimo y la heurística competitiva nunca es peor que el voraz;
- los casos de variantes de la profesora dan los resultados esperados;
- la lectura de la entrada valida correctamente los datos;
- todos los casos se resuelven de extremo a extremo.


## Validación experimental

Instalar la dependencia opcional para las figuras:

```
pip install matplotlib
```

Solución base: medir los tiempos frente al tamaño y verificar la optimalidad y la razón de aproximación (semilla fija 2026). Genera `salidas\experimentos\*.csv` y `salidas\figuras\*.png`:

```
python experimentos.py
python analisis_experimentos.py
```

Variantes: medir el tiempo de cada variante frente al tamaño, la calidad frente al óptimo y comparar las políticas de gasto con 200 semillas. Genera `salidas\experimentos_variantes\` y `salidas\figuras\fig_v*.png`:

```
python experimentos_variantes.py
```

Para medir tiempos confiables, ejecute con el cargador conectado, en modo de energía «Máximo rendimiento» y con los demás programas cerrados.


## Generar casos sintéticos

Solución base: regenerar los casos aleatorios propios 04 y 05, o crear uno nuevo:

```
python generar_casos.py
python generar_casos.py --N 40 --k 5 --B 30 --T 3 --densidad 0.3 --semilla 7 --salida casos\mi_caso.json
```

Los casos propios 01 a 03 se escribieron a mano para probar situaciones específicas.

Variantes: regenerar los tres casos propios de variantes, o crear uno nuevo con el mismo formato de los archivos de la profesora (`--variante costos`, `fallas` o `grafo`):

```
python generar_casos_variantes.py
python generar_casos_variantes.py --variante grafo --N 10 --B 6 --gamma 1 --semilla 7 --salida casos\variantes\mi_grafo.json
```


## Estructura del proyecto

```
main.py                       punto de entrada de la solución base
variantes.py                  punto de entrada de las variantes
experimentos.py               validación experimental de la base
experimentos_variantes.py     validación experimental de las variantes
analisis_experimentos.py      pendientes y R² de la base a partir de los CSV
generar_casos.py              casos sintéticos de la base (semilla fija)
generar_casos_variantes.py    casos sintéticos de las variantes (semilla fija)
requirements.txt              dependencias (solo matplotlib, opcional)
solucion/
    entrada.py                único módulo que conoce el formato del JSON de la base
    modelo.py                 fórmulas de utilidad u_i(x) y f(S)
    seleccion.py              Parte II: voraz submodular + fuerza bruta
    reparto.py                Parte I: voraz con montículo + programación dinámica
    rondas.py                 orquestación de las T rondas y verificación
    salida.py                 escritura de JSON, traza y tiempos
    variantes/
        lector.py             lectura y validación de los casos de variantes
        costos.py             variante 1: Khuller y enumeración parcial
        fallas.py             variante 2: rondas con fallas y políticas de gasto
        grafo.py              variante 3: caso aditivo y heurística competitiva
        salida_variantes.py   trazas, consola y tiempos de las variantes
casos/                        entrada de la profesora + 5 casos propios
    variantes/                variante_1, variante_2 y variante_3 de la profesora + 3 casos propios
tests/                        59 pruebas unitarias y de integración
salidas/                      resultados generados al ejecutar
```


## Estado del proyecto

- **Solución base: completa.** Selección, reparto, T rondas con presupuesto por nodo, verificación, traza y experimentos.
- **Variantes obligatorias: completas.** Costos de participación, rondas con fallas y nodos relacionados por grafo, con sus casos de prueba, trazas, tiempos y experimentos.


## Autor

Santiago Gil Marín  
Análisis y Diseño de Algoritmos, 2026-B  
Docente: Luz Enith Guerrero Mendieta
