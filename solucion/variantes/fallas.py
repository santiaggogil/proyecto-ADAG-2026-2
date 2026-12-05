"""
fallas.py — Variante 2: repetición en T rondas con fallas
(Proyecto-2026B, Sec 3.4, segunda viñeta; informe, Sec 8.2).

En cada ronda t, cada nodo falla de forma independiente con probabilidad q y no
puede participar. El presupuesto c_i de cada nodo es TOTAL para las T rondas:
        Σ_t x_{i,t} <= c_i.
Se comparan dos políticas de gasto del presupuesto de cada nodo a lo largo de
las rondas (informe, Sec 8.2.4 y 8.2.5):
  * "concentrada": en cada ronda el nodo puede recibir todo su presupuesto
    restante (es lo que hace la solución base);
  * "uniforme":    en cada ronda el nodo puede recibir como máximo ⌈c_i / T⌉
    (y nunca más de lo que le queda).

Ronda t (para cualquier política):
  1. muestrear las fallas                       O(N)
  2. disponibles = no fallaron y restante >= 1  O(N)
  3. selección voraz de min(k, |disponibles|)   O(N·k·τ)
  4. reparto voraz con los topes de la política O(N + B log N)
  5. actualizar presupuestos                    O(k)
Costo total: O(T · (N·k·τ + N + B log N)), la expresión exigida por el documento.

Para comparar las políticas con justicia se usan NÚMEROS ALEATORIOS COMUNES:
con una misma semilla, las dos políticas ven exactamente las mismas fallas.
"""
from __future__ import annotations

import math
import random

from .. import modelo, reparto, seleccion

POLITICAS = ("concentrada", "uniforme")


def muestrear_fallas(N: int, T: int, q: float, semilla: int) -> list[list[bool]]:
    """fallo[t][i] = True si el nodo i falla en la ronda t. O(T·N)."""
    rng = random.Random(semilla)
    return [[rng.random() < q for _ in range(N)] for _ in range(T)]


def tope_ronda(politica: str, c_i: int, restante_i: int, T: int) -> int:
    """Máximo de unidades que el nodo puede recibir en esta ronda según la política."""
    if politica == "concentrada":
        return restante_i
    if politica == "uniforme":
        return min(restante_i, math.ceil(c_i / T))
    raise ValueError(f"Política desconocida: {politica}")


def simular(coef, p, tope, k: int, B: int, T: int, fallo, politica: str):
    """
    Ejecuta las T rondas con un patrón de fallas dado y una política.
    Devuelve un dict con la utilidad de selección y de reparto por ronda y total.
    """
    N = len(coef)
    restante = list(tope)
    rondas = []
    for t in range(T):
        disponibles = [i for i in range(N) if not fallo[t][i] and restante[i] >= 1]
        estado = modelo.CoberturaProbabilistica(coef, p)
        S, _ = seleccion.voraz(estado, disponibles, min(k, len(disponibles)))
        topes = [tope_ronda(politica, tope[i], restante[i], T) for i in S]
        ganancia = lambda idx, x, S=S: modelo.ganancia_marginal_nodo(coef[S[idx]], x)
        x, util_rep, _ = reparto.voraz_monticulo(ganancia, topes, B)
        for idx, i in enumerate(S):
            restante[i] -= x[idx]
        rondas.append({"ronda": t + 1, "fallaron": [i for i in range(N) if fallo[t][i]],
                       "disponibles": disponibles, "S": S, "x": x,
                       "f_S": estado.valor, "utilidad_reparto": util_rep,
                       "presupuesto_usado": sum(x)})
    return {"politica": politica, "rondas": rondas,
            "utilidad_conjunta_total": sum(r["f_S"] for r in rondas),
            "utilidad_reparto_total": sum(r["utilidad_reparto"] for r in rondas),
            "presupuesto_usado_total": sum(r["presupuesto_usado"] for r in rondas),
            "topes_respetados": all(v >= 0 for v in restante),
            "presupuesto_sin_usar": sum(restante)}


def comparar_politicas(inst, q: float, semillas):
    """
    Para cada semilla, simula las dos políticas con LAS MISMAS fallas.
    Devuelve una lista de filas {semilla, q, politica, utilidades...}.
    """
    filas = []
    for s in semillas:
        fallo = muestrear_fallas(inst.N, inst.T, q, s)
        for pol in POLITICAS:
            r = simular(inst.coef, inst.p, inst.tope, inst.k, inst.B, inst.T, fallo, pol)
            filas.append({"semilla": s, "q": q, "politica": pol,
                          "utilidad_reparto_total": r["utilidad_reparto_total"],
                          "utilidad_conjunta_total": r["utilidad_conjunta_total"],
                          "presupuesto_usado_total": r["presupuesto_usado_total"],
                          "presupuesto_sin_usar": r["presupuesto_sin_usar"],
                          "topes_respetados": r["topes_respetados"]})
    return filas