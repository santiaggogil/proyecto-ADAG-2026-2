"""
Variantes.

Cada variante vive en su propio módulo y REUTILIZA los algoritmos de la solución
base (modelo.py, reparto.py, seleccion.py) sin modificarlos:
  costos.py  — Variante 1: nodos con costos de participación distintos (Khuller et al., 1999).
  fallas.py  — Variante 2: T rondas con fallas independientes y políticas de gasto.
  grafo.py   — Variante 3: nodos relacionados por un grafo (caso aditivo y competitivo).
  lector.py  — lectura y validación de los casos de variantes (casos/variantes/*.json).
  salida_variantes.py — trazas Markdown, resumen de consola y tiempos de las variantes.
El ejecutable es variantes.py (raíz del repositorio).
"""