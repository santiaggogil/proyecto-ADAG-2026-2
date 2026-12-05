"""
grafo.py — Variante 3: nodos relacionados mediante un grafo
(Proyecto-2026B, Sec 3.4, tercera viñeta; informe, Sec 8.3).

Los nodos forman el grafo G = (V, E) del archivo (no dirigido; hay arista {i, j}
si p_ij > 0) y el presupuesto asignado a un nodo afecta a sus vecinos N(i).
Se resuelve UNA ronda: la selección de los k participantes es la de la base
(voraz submodular) y lo que cambia es el reparto del presupuesto B.

Caso aditivo (informe, Sec 8.3.3):
    U(x) = Σ_{i∈V} [ u_i(x_i) + γ Σ_{j∈N(i)} h(x_j) ],   h(x) = ln(1 + x)
    Agrupando términos, cada h(x_j) aparece d_j veces (d_j = grado de j en G):
    U(x) = Σ_j [ u_j(x_j) + γ d_j h(x_j) ] = Σ_j ũ_j(x_j),
    separable, y ũ_j es creciente y cóncava (suma de cóncavas con peso γ d_j >= 0).
    => el MISMO voraz con montículo de la Parte 1 es óptimo.
    Costo: O(N + |E|) para los grados + O(N + B log N) del voraz.

Caso competitivo (informe, Sec 8.3.4):
    U(x) = Σ_{i∈V} u_i(x_i) · (1 - γ Σ_{j∈N(i)} x_j / B)
    No es separable (productos u_i(x_i)·x_j): el voraz deja de ser óptimo
    (contraejemplo del informe: camino A–B–C, a = (10, 10, 6), γ = 0.5, B = 3).
    Heurística: voraz por ganancia neta + búsqueda local que traslada unidades.
      * Ganancia neta de i: O(1 + d_i)        -> voraz O(B·(N + |E|))
      * Traslado de una unidad i -> j: O(d_max) usando las sumas s_k = Σ_{l∈N(k)} x_l
      * Cada pasada revisa O(N²) pares           -> O(I·N²·d_max)
    Total: O(B·(N + |E|) + I·N²·d_max). Sin garantía de aproximación.
"""
from __future__ import annotations

import math
from itertools import product

from .. import modelo, reparto, seleccion

TOL = 1e-12


# ---------------------------------------------------------------------------
# Grafo
def vecinos_desde_p(p: list[list[float]]) -> list[list[int]]:
    """N(i) = {j != i : p_ij > 0}. O(N²) sobre la matriz (O(N + |E|) con listas)."""
    n = len(p)
    return [[j for j in range(n) if j != i and p[i][j] > 0] for i in range(n)]


def inducido(vecinos: list[list[int]], S: list[int]) -> list[list[int]]:
    """Vecindades restringidas a S, reindexadas 0..|S|-1 en el orden de S."""
    pos = {v: idx for idx, v in enumerate(S)}
    return [[pos[j] for j in vecinos[v] if j in pos] for v in S]


# ---------------------------------------------------------------------------
# Caso aditivo
def h(x: int) -> float:
    return math.log1p(x)


def utilidad_aditiva(x, coef, vecinos, gamma) -> float:
    """U(x) evaluada en la forma ORIGINAL (sin agrupar), para verificar la agrupación."""
    total = 0.0
    for i in range(len(x)):
        total += modelo.utilidad_nodo(coef[i], x[i]) + gamma * sum(h(x[j]) for j in vecinos[i])
    return total


def ganancia_aditiva(a: float, d: int, gamma: float, x: int) -> float:
    """Δũ(x) = Δu(x) + γ·d·Δh(x)."""
    return modelo.ganancia_marginal_nodo(a, x) + gamma * d * modelo.ganancia_marginal_nodo(1.0, x)


def reparto_aditivo(coef, grados, gamma, topes, B):
    """Voraz con montículo de la Parte 1 sobre las utilidades agrupadas ũ_j. Óptimo."""
    g = lambda i, x: ganancia_aditiva(coef[i], grados[i], gamma, x)
    return reparto.voraz_monticulo(g, topes, B)


# ---------------------------------------------------------------------------
# Caso competitivo
def utilidad_competitiva(x, coef, vecinos, gamma, B) -> float:
    """U(x) = Σ_i u_i(x_i)·(1 - γ·Σ_{j∈N(i)} x_j / B). Costo O(N + |E|)."""
    if B == 0:
        return 0.0
    return sum(modelo.utilidad_nodo(coef[i], x[i]) * (1.0 - gamma * sum(x[j] for j in vecinos[i]) / B)
               for i in range(len(x)))


def _termino(a, xk, sk, gamma, B):
    return modelo.utilidad_nodo(a, xk) * (1.0 - gamma * sk / B)


def ganancia_neta(i, x, s, coef, vecinos, gamma, B) -> float:
    """U(x + e_i) - U(x) en O(1 + d_i): cambia el término de i y, por s, el de sus vecinos."""
    propio = modelo.ganancia_marginal_nodo(coef[i], x[i]) * (1.0 - gamma * s[i] / B)
    castigo = gamma / B * sum(modelo.utilidad_nodo(coef[j], x[j]) for j in vecinos[i])
    return propio - castigo


def delta_traslado(i, j, x, s, coef, vecinos, gamma, B) -> float:
    """U(x - e_i + e_j) - U(x) en O(d_i + d_j) = O(d_max), evaluando solo los términos afectados."""
    afectados = {i, j, *vecinos[i], *vecinos[j]}
    nx = {k: x[k] for k in afectados}
    nx[i] -= 1
    nx[j] += 1
    ns = {k: s[k] for k in afectados}
    for k in vecinos[i]:
        ns[k] -= 1
    for k in vecinos[j]:
        ns[k] += 1
    return sum(_termino(coef[k], nx[k], ns[k], gamma, B) - _termino(coef[k], x[k], s[k], gamma, B)
               for k in afectados)


def voraz_competitivo(coef, vecinos, gamma, topes, B):
    """
    Paso 1 de la heurística: hasta B veces, una unidad al nodo de mayor ganancia
    neta; se detiene antes si ninguna ganancia neta es positiva (en el caso
    competitivo gastar más puede reducir U). O(B·(N+|E|)).
    """
    n = len(coef)
    x, s = [0] * n, [0] * n
    traza = []
    for unidad in range(1, B + 1):
        mejor_i, mejor_g = None, -math.inf
        ganancias = {}
        for i in range(n):
            if x[i] < topes[i]:
                g = ganancia_neta(i, x, s, coef, vecinos, gamma, B)
                ganancias[i] = g
                if g > mejor_g + TOL:
                    mejor_i, mejor_g = i, g
        if mejor_i is None or mejor_g <= TOL:
            break                       # dar otra unidad ya no aumenta U: se deja sin gastar
        x[mejor_i] += 1
        for k in vecinos[mejor_i]:
            s[k] += 1
        traza.append({"unidad": unidad, "ganancias_netas": ganancias,
                      "nodo": mejor_i, "ganancia_neta": mejor_g})
    return x, s, traza


def busqueda_local(x, s, coef, vecinos, gamma, topes, B, max_pasadas: int = 100):
    """Paso 2: trasladar una unidad i -> j mientras U aumente. O(I·N²·d_max)."""
    x, s = list(x), list(s)
    n = len(x)
    movimientos, pasadas = [], 0
    for pasadas in range(1, max_pasadas + 1):
        mejoro = False
        for i in range(n):
            for j in range(n):
                if i == j or x[i] == 0 or x[j] >= topes[j]:
                    continue
                d = delta_traslado(i, j, x, s, coef, vecinos, gamma, B)
                if d > 1e-12:
                    x[i] -= 1
                    x[j] += 1
                    for k in vecinos[i]:
                        s[k] -= 1
                    for k in vecinos[j]:
                        s[k] += 1
                    movimientos.append({"pasada": pasadas, "de": i, "a": j, "mejora": d})
                    mejoro = True
        if not mejoro:
            break
    return x, movimientos, pasadas


def heuristica_competitiva(coef, vecinos, gamma, topes, B, max_pasadas: int = 100):
    """Voraz por ganancia neta + búsqueda local. Devuelve un dict con ambos resultados."""
    x0, s0, traza = voraz_competitivo(coef, vecinos, gamma, topes, B)
    u0 = utilidad_competitiva(x0, coef, vecinos, gamma, B)
    x1, movs, pasadas = busqueda_local(x0, s0, coef, vecinos, gamma, topes, B, max_pasadas)
    u1 = utilidad_competitiva(x1, coef, vecinos, gamma, B)
    return {"x_voraz": x0, "U_voraz": u0, "x": x1, "U": u1,
            "traza_voraz": traza, "movimientos": movs, "pasadas": pasadas}


def fuerza_bruta_reparto(utilidad, topes, B):
    """
    Óptimo exacto (verificador): recorre todas las asignaciones enteras con
    0 <= x_i <= min(tope_i, B) y Σ x_i <= B. Solo instancias pequeñas.
    Devuelve (x_opt, U_opt, revisadas).
    """
    rangos = [range(min(t, B) + 1) for t in topes]
    mejor_x, mejor_u, revisadas = None, -math.inf, 0
    for x in product(*rangos):
        if sum(x) > B:
            continue
        revisadas += 1
        u = utilidad(x)
        if u > mejor_u + TOL:
            mejor_x, mejor_u = list(x), u
    return mejor_x, mejor_u, revisadas


# ---------------------------------------------------------------------------
def ejecutar(inst, gamma: float = 0.5, verificar: bool = True):
    """
    Una ronda con la Variante 3 en el caso dado: selección voraz de la base y
    reparto en los dos casos (aditivo y competitivo) con el factor γ.
    """
    vec = vecinos_desde_p(inst.p)
    estado = modelo.CoberturaProbabilistica(inst.coef, inst.p)
    S, _ = seleccion.voraz(estado, list(range(inst.N)), inst.k)
    coef_S = [inst.coef[i] for i in S]
    topes_S = [inst.tope[i] for i in S]
    ids = [inst.ids[i] for i in S]

    # Aditivo: grados en todo G (también los no participantes se benefician de sus vecinos)
    grados = [len(vec[i]) for i in S]
    x_a, u_a, _ = reparto_aditivo(coef_S, grados, gamma, topes_S, inst.B)
    aditivo = {"grados": dict(zip(ids, grados)), "reparto": dict(zip(ids, x_a)),
               "utilidad_agrupada": u_a,
               "utilidad_forma_original": utilidad_aditiva(
                   [dict(zip(S, x_a)).get(i, 0) for i in range(inst.N)], inst.coef, vec, gamma)}
    if verificar:
        g = lambda i, z: ganancia_aditiva(coef_S[i], grados[i], gamma, z)
        v_dp, _ = reparto.dp_exacto(g, topes_S, inst.B)
        aditivo["utilidad_dp"] = v_dp
        aditivo["voraz_igual_dp"] = abs(v_dp - u_a) <= 1e-9 * max(1.0, v_dp)

    # Competitivo: solo los participantes tienen x > 0, así que basta el grafo inducido en S
    vec_S = inducido(vec, S)
    het = heuristica_competitiva(coef_S, vec_S, gamma, topes_S, inst.B)
    competitivo = {"reparto_voraz": dict(zip(ids, het["x_voraz"])), "U_voraz": het["U_voraz"],
                   "reparto_heuristica": dict(zip(ids, het["x"])), "U_heuristica": het["U"],
                   "traslados": len(het["movimientos"]), "pasadas": het["pasadas"]}
    return {"variante": "3 - nodos relacionados mediante un grafo", "caso": inst.nombre,
            "gamma": gamma, "h(x)": "ln(1 + x)", "seleccion": ids,
            "aditivo": aditivo, "competitivo": competitivo,
            "restricciones": {"sum x aditivo <= B": sum(x_a) <= inst.B,
                              "sum x competitivo <= B": sum(het["x"]) <= inst.B,
                              "x <= tope": all(xa <= t and xc <= t for xa, xc, t in
                                               zip(x_a, het["x"], topes_S))}}