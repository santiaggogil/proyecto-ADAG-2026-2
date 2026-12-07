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
    Heurística (tres pasos):
      1. Voraz por ganancia neta; se detiene si ninguna unidad aumenta U.
         Ganancia neta de i: O(1 + d_i)        -> O(B·(N + |E|))
      2. Mejor nodo individual: todo el presupuesto posible, min(c_i, B), a un
         solo nodo (sin vecinos con presupuesto, no hay castigo). Se toma el
         mejor entre este y el voraz, con la misma idea de Khuller et al. (1999)
         para la Variante 1. Evaluar los N candidatos: O(N).
      3. Búsqueda local desde el mejor inicio: trasladar una unidad i -> j
         mientras U aumente; cada traslado se evalúa en O(d_max) con las sumas
         s_k = Σ_{l∈N(k)} x_l, y cada pasada revisa O(N²) pares -> O(I·N²·d_max).
    Total: O(B·(N + |E|) + I·N²·d_max). Sin garantía de aproximación.
    El paso 2 corrige el caso de la profesora (variante_3, competencia): el
    voraz reparte 2 unidades a N10 (U = 16) y el óptimo las da a N09 (U = 18);
    trasladar una sola unidad no basta para pasar de uno a otro.

Utilidades por nodo: coef[i] puede ser a_i (modelo de la base, u_i(x) = a_i·ln(1+x))
o una TABLA [u_i(0), ..., u_i(c_i)] (casos de casos/variantes/). Igual para h:
por defecto h(x) = ln(1+x), o una tabla [h(0), h(1), ...].
"""
from __future__ import annotations

import math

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
# Utilidad de un nodo: logarítmica (a_i) o en tabla
def _u(c, x: int) -> float:
    """u_i(x): c es a_i (u = a_i·ln(1+x)) o la tabla [u_i(0), ..., u_i(c_i)]."""
    return float(c[x]) if isinstance(c, (list, tuple)) else modelo.utilidad_nodo(c, x)


def _du(c, x: int) -> float:
    """Ganancia marginal u_i(x+1) - u_i(x)."""
    return float(c[x + 1] - c[x]) if isinstance(c, (list, tuple)) else modelo.ganancia_marginal_nodo(c, x)


# ---------------------------------------------------------------------------
# Caso aditivo
def h(x: int, tabla=None) -> float:
    return float(tabla[x]) if tabla is not None else math.log1p(x)


def utilidad_aditiva(x, coef, vecinos, gamma, h_tabla=None) -> float:
    """U(x) evaluada en la forma ORIGINAL (sin agrupar), para verificar la agrupación."""
    total = 0.0
    for i in range(len(x)):
        total += _u(coef[i], x[i]) + gamma * sum(h(x[j], h_tabla) for j in vecinos[i])
    return total


def ganancia_aditiva(a, d: int, gamma: float, x: int, h_tabla=None) -> float:
    """Δũ(x) = Δu(x) + γ·d·Δh(x)."""
    return _du(a, x) + gamma * d * (h(x + 1, h_tabla) - h(x, h_tabla))


def reparto_aditivo(coef, grados, gamma, topes, B, h_tabla=None):
    """Voraz con montículo de la Parte 1 sobre las utilidades agrupadas ũ_j. Óptimo."""
    g = lambda i, x: ganancia_aditiva(coef[i], grados[i], gamma, x, h_tabla)
    return reparto.voraz_monticulo(g, topes, B)


# ---------------------------------------------------------------------------
# Caso competitivo
def utilidad_competitiva(x, coef, vecinos, gamma, B) -> float:
    """U(x) = Σ_i u_i(x_i)·(1 - γ·Σ_{j∈N(i)} x_j / B). Costo O(N + |E|)."""
    if B == 0:
        return 0.0
    return sum(_u(coef[i], x[i]) * (1.0 - gamma * sum(x[j] for j in vecinos[i]) / B)
               for i in range(len(x)))


def _termino(a, xk, sk, gamma, B):
    return _u(a, xk) * (1.0 - gamma * sk / B)


def ganancia_neta(i, x, s, coef, vecinos, gamma, B) -> float:
    """U(x + e_i) - U(x) en O(1 + d_i): cambia el término de i y, por s, el de sus vecinos."""
    propio = _du(coef[i], x[i]) * (1.0 - gamma * s[i] / B)
    castigo = gamma / B * sum(_u(coef[j], x[j]) for j in vecinos[i])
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

    # Regla 1: pasar una unidad de un nodo a un vecino si sube la utilidad total
    mejoro = True
    while mejoro:
        mejoro = False
        mejor_mejora, mejor_par = TOL, None
        for i in range(n):
            for j in vecinos[i]:
                if x[i] > 0 and x[j] < topes[j]:
                    mejora = delta_traslado(i, j, x, s, coef, vecinos, gamma, B)
                    if mejora > mejor_mejora:
                        mejor_mejora, mejor_par = mejora, (i, j)
        if mejor_par is not None:
            i, j = mejor_par
            x[i] -= 1
            x[j] += 1
            for k in vecinos[i]:
                s[k] -= 1
            for k in vecinos[j]:
                s[k] += 1
            mejoro = True
            traza.append({"unidad": "regla 1", "ganancias_netas": {}, "nodo": j, "ganancia_neta": mejor_mejora})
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


def mejor_individual(coef, topes, B):
    """
    Paso 2: el nodo i que más aporta recibiendo él solo min(c_i, B) unidades.
    Sin vecinos con presupuesto no hay castigo: U = u_i(min(c_i, B)). O(N).
    Devuelve (i, U) o (None, 0) si ningún nodo puede recibir presupuesto.
    """
    mejor_i, mejor_u = None, 0.0
    for i in range(len(coef)):
        m = min(topes[i], B)
        if m >= 1 and _u(coef[i], m) > mejor_u + TOL:
            mejor_i, mejor_u = i, _u(coef[i], m)
    return mejor_i, mejor_u


def heuristica_competitiva(coef, vecinos, gamma, topes, B, max_pasadas: int = 100):
    """
    Voraz por ganancia neta, mejor nodo individual y búsqueda local desde el
    mejor de los dos inicios. Devuelve un dict con los resultados de cada paso.
    """
    n = len(coef)
    x0, s0, traza = voraz_competitivo(coef, vecinos, gamma, topes, B)
    u0 = utilidad_competitiva(x0, coef, vecinos, gamma, B)
    i_ind, u_ind = mejor_individual(coef, topes, B)
    inicio, x_ini, s_ini = "voraz", x0, s0
    if i_ind is not None and u_ind > u0 + TOL:
        x_ini = [0] * n
        x_ini[i_ind] = min(topes[i_ind], B)
        s_ini = [sum(x_ini[j] for j in vecinos[k]) for k in range(n)]
        inicio = "mejor_individual"
    x1, movs, pasadas = busqueda_local(x_ini, s_ini, coef, vecinos, gamma, topes, B, max_pasadas)
    u1 = utilidad_competitiva(x1, coef, vecinos, gamma, B)
    return {"x_voraz": x0, "U_voraz": u0,
            "mejor_individual": i_ind, "U_mejor_individual": u_ind,
            "inicio_busqueda_local": inicio, "x": x1, "U": u1,
            "traza_voraz": traza, "movimientos": movs, "pasadas": pasadas}


def fuerza_bruta_reparto(utilidad, topes, B):
    """
    Óptimo exacto (verificador): recorre todas las asignaciones enteras con
    0 <= x_i <= c_i y Σ x_i <= B (enumeración recursiva que solo genera las
    factibles). Solo instancias pequeñas. Devuelve (x_opt, U_opt, revisadas).
    """
    n = len(topes)
    mejor = {"x": None, "u": -math.inf, "revisadas": 0}
    x = [0] * n

    def rec(i, queda):
        if i == n:
            mejor["revisadas"] += 1
            u = utilidad(x)
            if u > mejor["u"] + TOL:
                mejor["x"], mejor["u"] = list(x), u
            return
        for v in range(min(topes[i], queda) + 1):
            x[i] = v
            rec(i + 1, queda - v)
        x[i] = 0

    rec(0, B)
    return mejor["x"], mejor["u"], mejor["revisadas"]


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

def ejecutar_caso(caso, verificar: bool = True):
    """
    Ejecuta un CasoGrafo (lector.py) con utilidades en tabla. No hay selección
    previa (el archivo no trae k): el presupuesto B se reparte entre todos los
    nodos del grafo. Verifica contra el óptimo exacto.
    """
    ids, n = caso.ids, caso.N
    if caso.tipo == "aditivo":
        grados = [len(v) for v in caso.vecinos]
        x, u, traza = reparto_aditivo(caso.tablas, grados, caso.gamma, caso.topes, caso.B, caso.h)
        res = {"grados": dict(zip(ids, grados)), "reparto": dict(zip(ids, x)),
               "utilidad_agrupada": u,
               "utilidad_forma_original": utilidad_aditiva(x, caso.tablas, caso.vecinos, caso.gamma, caso.h),
               "traza_reparto": [{"unidad": p["unidad"], "nodo": ids[p["nodo"]],
                                  "ganancia_marginal": p["ganancia_marginal"],
                                  "unidades_del_nodo": p["unidades_del_nodo"],
                                  "utilidad_acumulada": p["utilidad_acumulada"]} for p in traza],
               "hipotesis": {"tablas u crecientes y cóncavas": caso.tablas_crecientes_y_concavas,
                             "h creciente y cóncava": caso.h_creciente_y_concava}}
        if verificar:
            g = lambda i, z: ganancia_aditiva(caso.tablas[i], grados[i], caso.gamma, z, caso.h)
            v_dp, _ = reparto.dp_exacto(g, caso.topes, caso.B)
            res["utilidad_dp"] = v_dp
            res["voraz_igual_dp"] = abs(v_dp - u) <= 1e-9 * max(1.0, abs(v_dp))
        res["restricciones"] = {"sum x <= B": sum(x) <= caso.B,
                                "x <= tope": all(a <= c for a, c in zip(x, caso.topes))}
    else:
        het = heuristica_competitiva(caso.tablas, caso.vecinos, caso.gamma, caso.topes, caso.B)
        res = {"reparto_voraz": dict(zip(ids, het["x_voraz"])), "U_voraz": het["U_voraz"],
               "mejor_individual": None if het["mejor_individual"] is None else ids[het["mejor_individual"]],
               "U_mejor_individual": het["U_mejor_individual"],
               "inicio_busqueda_local": het["inicio_busqueda_local"],
               "reparto_heuristica": dict(zip(ids, het["x"])), "U_heuristica": het["U"],
               "traslados": [{"pasada": m["pasada"], "de": ids[m["de"]], "a": ids[m["a"]], "mejora": m["mejora"]}
                             for m in het["movimientos"]],
               "traza_voraz": [{"unidad": t["unidad"], "nodo": ids[t["nodo"]],
                                "ganancia_neta": t["ganancia_neta"],
                                "ganancias_netas": {ids[i]: g for i, g in t["ganancias_netas"].items()}}
                               for t in het["traza_voraz"]]}
        if verificar:
            x_opt, u_opt, rev = fuerza_bruta_reparto(
                lambda y: utilidad_competitiva(y, caso.tablas, caso.vecinos, caso.gamma, caso.B),
                caso.topes, caso.B)
            res["optimo"] = {"reparto": dict(zip(ids, x_opt)), "U": u_opt, "asignaciones_revisadas": rev,
                             "razon_heuristica": het["U"] / u_opt if u_opt > 0 else 1.0,
                             "razon_voraz": het["U_voraz"] / u_opt if u_opt > 0 else 1.0}
        res["restricciones"] = {"sum x <= B": sum(het["x"]) <= caso.B,
                                "x <= tope": all(a <= c for a, c in zip(het["x"], caso.topes))}
    return {"variante": f"3 - grafo ({caso.tipo})", "caso": caso.nombre, "N": n,
            "aristas": caso.num_aristas, "B": caso.B, "gamma": caso.gamma, **res,
            "todas_cumplen": all(res["restricciones"].values())
                             and res.get("voraz_igual_dp", True)}


def casos_desde_instancia(inst, gamma: float = 0.5):
    """
    Variante 3 sobre un archivo con el formato de la base (por ejemplo, el caso de
    15 nodos): primero la selección voraz de la base elige los k participantes;
    luego se construyen los dos casos de grafo con u_i(x) = a_i·ln(1+x) en tabla
    y h(x) = ln(1+x). Los nodos no seleccionados quedan con tope 0 (no reciben
    presupuesto) pero siguen en el grafo: en el caso aditivo también se benefician
    de sus vecinos, por eso los grados son los de todo G.
    """
    from .lector import CasoGrafo, es_concava, es_creciente
    estado = modelo.CoberturaProbabilistica(inst.coef, inst.p)
    S, _ = seleccion.voraz(estado, list(range(inst.N)), inst.k)
    topes = [inst.tope[i] if i in S else 0 for i in range(inst.N)]
    tablas = [[modelo.utilidad_nodo(inst.coef[i], x) for x in range(topes[i] + 1)] for i in range(inst.N)]
    h_tab = [math.log1p(x) for x in range(max(topes) + 1)]
    vec = vecinos_desde_p(inst.p)
    comun = dict(ids=inst.ids, B=inst.B, gamma=gamma, topes=topes, tablas=tablas, vecinos=vec,
                 tablas_crecientes_y_concavas=all(es_creciente(t) and es_concava(t) for t in tablas))
    return [CasoGrafo(nombre=f"{inst.nombre}_v3_aditivo", tipo="aditivo", h=h_tab,
                      h_creciente_y_concava=True, **comun),
            CasoGrafo(nombre=f"{inst.nombre}_v3_competencia", tipo="competencia", **comun)]