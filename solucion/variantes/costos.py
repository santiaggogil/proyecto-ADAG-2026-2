"""
costos.py — Variante 1: nodos con costos de participación distintos
(Proyecto-2026B, Sec 3.4, primera viñeta).

En lugar del cupo fijo k, cada nodo v tiene un costo c_v y la ronda tiene un
presupuesto de participación P:
        max f(S)   s.a.   Σ_{v∈S} c_v <= P
(cobertura máxima con presupuesto, "budgeted maximum coverage").

El voraz simple ya no garantiza (1 - 1/e). Se implementa la versión de
Khuller, Moss y Naor (1999): se calcula
  A) el voraz por razón ganancia/costo (cada candidato se revisa una vez: si
     cabe en lo que queda del presupuesto se agrega, si no, se descarta), y
  B) el mejor nodo individual que cabe en el presupuesto,
y se devuelve el mejor de los dos. Garantía: f(S) >= ½(1 - 1/e)·OPT ≈ 0,316·OPT.

Se implementa además la versión con ENUMERACIÓN PARCIAL (Khuller et al., 1999;
análisis de Sviridenko, 2004), que el documento ofrece como alternativa:
  * todos los subconjuntos factibles de 1 y 2 nodos son candidatos;
  * cada subconjunto factible G de 3 nodos se completa con el voraz por razón;
  * se devuelve el mejor candidato.  Garantía: f(S) >= (1 - 1/e)·OPT.
Costo: C(N,3) = O(N³) inicios × completar con el voraz O(N²·τ) = O(N⁵·τ)
(O(N⁶) con la cobertura probabilística). Mejor garantía a un costo mucho mayor;
la comparación experimental está en experimentos_variantes.py.

Función de eficiencia (τ = costo de una ganancia marginal = O(N)):
  A) cada iteración descarta o agrega un candidato  -> a lo sumo N iteraciones;
     cada iteración evalúa la ganancia de los restantes -> a lo sumo N·τ.
     Total O(N²·τ).
  B) N evaluaciones de f({v}) -> O(N·τ).
  T(N) = O(N²·τ) = O(N³) con la cobertura probabilística.
"""
from __future__ import annotations

import math
from itertools import combinations

from .. import modelo, reparto
from ..seleccion import TOLERANCIA

COTA_KHULLER = 0.5 * (1.0 - 1.0 / math.e)   # ≈ 0.3161
COTA_ENUMERACION = 1.0 - 1.0 / math.e       # ≈ 0.6321


def _razon(g: float, c: int) -> float:
    """Ganancia por unidad de costo. Un nodo de costo 0 se prefiere siempre (razón infinita)."""
    return math.inf if c == 0 else g / c


def voraz_por_razon(crear_estado, candidatos: list[int], costos: list[int], P: int, inicial=()):
    """
    Parte A de Khuller. crear_estado() devuelve un estado vacío con
    ganancia(v), agregar(v) y valor (por ejemplo, modelo.CoberturaProbabilistica).
    inicial: nodos que ya están en la solución (los usa la enumeración parcial).
    Devuelve (S, valor, gasto, traza).
    """
    estado = crear_estado()
    S, gasto = [], 0
    for v in inicial:
        estado.agregar(v)
        S.append(v)
        gasto += costos[v]
    restantes = [v for v in candidatos if v not in set(inicial) and gasto + costos[v] <= P]
    traza = []
    paso = 0
    while restantes:                                         # <= N iteraciones
        paso += 1
        ganancias = {v: estado.ganancia(v) for v in restantes}   # <= N·τ
        mejor_v, mejor_r = None, -math.inf
        for v in restantes:
            r = _razon(ganancias[v], costos[v])
            if r > mejor_r + TOLERANCIA:
                mejor_v, mejor_r = v, r
        restantes.remove(mejor_v)
        cabe = gasto + costos[mejor_v] <= P
        if cabe:
            estado.agregar(mejor_v)
            S.append(mejor_v)
            gasto += costos[mejor_v]
        traza.append({"paso": paso, "ganancias_marginales": ganancias,
                      "candidato": mejor_v, "razon": mejor_r, "costo": costos[mejor_v],
                      "agregado": cabe, "gasto_acumulado": gasto,
                      "utilidad_acumulada": estado.valor})
    return S, estado.valor, gasto, traza


def mejor_individual(crear_estado, candidatos: list[int], costos: list[int], P: int):
    """Parte B de Khuller: el nodo v con c_v <= P de mayor f({v}). Devuelve (v, valor)."""
    mejor_v, mejor_val = None, -math.inf
    for v in candidatos:
        if costos[v] <= P:
            val = crear_estado().ganancia(v)                 # f({v}) = ganancia sobre ∅
            if val > mejor_val + TOLERANCIA:
                mejor_v, mejor_val = v, val
    return mejor_v, (mejor_val if mejor_v is not None else 0.0)


def khuller(crear_estado, candidatos: list[int], costos: list[int], P: int):
    """
    Algoritmo de Khuller et al. (1999): el mejor entre A (voraz por razón) y B
    (mejor nodo individual). Devuelve un dict con la selección y la traza.
    """
    S_a, val_a, gasto_a, traza = voraz_por_razon(crear_estado, candidatos, costos, P)
    v_b, val_b = mejor_individual(crear_estado, candidatos, costos, P)
    if v_b is not None and val_b > val_a + TOLERANCIA:
        S, val, gasto, origen = [v_b], val_b, costos[v_b], "mejor_individual"
    else:
        S, val, gasto, origen = S_a, val_a, gasto_a, "voraz_por_razon"
    return {"S": S, "valor": val, "gasto": gasto, "origen": origen,
            "valor_voraz_razon": val_a, "S_voraz_razon": S_a,
            "mejor_individual": v_b, "valor_mejor_individual": val_b,
            "traza": traza}


def enumeracion_parcial(crear_estado, candidatos: list[int], costos: list[int], P: int):
    """
    Khuller et al. (1999) con enumeración parcial: garantía (1 - 1/e)·OPT.
    Devuelve dict con S, valor, gasto y cuántos inicios de 3 nodos se completaron.
    """
    def valor(S):
        e = crear_estado()
        for v in S:
            e.agregar(v)
        return e.valor

    mejor_S, mejor_val, inicios = [], 0.0, 0
    for tam in (1, 2):                                       # candidatos pequeños, tal cual
        for G in combinations(candidatos, tam):
            if sum(costos[v] for v in G) <= P:
                val = valor(G)
                if val > mejor_val + TOLERANCIA:
                    mejor_S, mejor_val = list(G), val
    for G in combinations(candidatos, 3):                    # O(N³) inicios
        if sum(costos[v] for v in G) > P:
            continue
        inicios += 1
        S, val, _, _ = voraz_por_razon(crear_estado, candidatos, costos, P, inicial=G)   # O(N²·τ)
        if val > mejor_val + TOLERANCIA:
            mejor_S, mejor_val = S, val
    return {"S": mejor_S, "valor": mejor_val, "gasto": sum(costos[v] for v in mejor_S),
            "inicios_de_3": inicios}


def fuerza_bruta_presupuesto(evaluar_f, candidatos: list[int], costos: list[int], P: int):
    """
    Óptimo exacto (verificador): revisa todos los subconjuntos factibles.
    Costo O(2^N · N²) en el peor caso; solo para instancias pequeñas.
    Devuelve (S_opt, valor_opt, revisados).
    """
    mejor_S, mejor_val, revisados = [], 0.0, 0
    n = len(candidatos)
    for tam in range(1, n + 1):
        for S in combinations(candidatos, tam):
            if sum(costos[v] for v in S) > P:
                continue
            revisados += 1
            val = evaluar_f(S)
            if val > mejor_val + TOLERANCIA:
                mejor_S, mejor_val = list(S), val
    return mejor_S, mejor_val, revisados


def ejecutar_rondas(inst, P: int | None = None, verificar: bool = True, num_rondas: int = 1):
    """
    Solución con la Variante 1. Por defecto se resuelve UNA ronda, como en las
    Partes 1 y 2 del enunciado: la selección se hace con Khuller bajo el
    presupuesto de participación P (por defecto, el del archivo) y luego el
    reparto voraz de la Parte 1. Con num_rondas > 1 se repite el proceso con
    presupuesto acumulado por nodo (elegibles = restante >= 1), como en la
    Variante 2 sin fallas.
    """
    P = inst.presupuesto_costos if P is None else P
    if P is None:
        raise ValueError("La instancia no trae presupuesto de costos de participación.")
    crear = lambda: modelo.CoberturaProbabilistica(inst.coef, inst.p)
    evaluar = lambda S: modelo.utilidad_conjunta(S, inst.coef, inst.p)
    restante = list(inst.tope)
    rondas = []
    for t in range(1, num_rondas + 1):
        elegibles = [i for i in range(inst.N) if restante[i] >= 1]
        sel = khuller(crear, elegibles, inst.costo, P)
        S = sel["S"]
        ganancia = lambda idx, x, S=S: modelo.ganancia_marginal_nodo(inst.coef[S[idx]], x)
        x, util_rep, _ = reparto.voraz_monticulo(ganancia, [restante[i] for i in S], inst.B)
        antes = list(restante)
        for idx, i in enumerate(S):
            restante[i] -= x[idx]
        r = {"ronda": t, "seleccion": [inst.ids[i] for i in S], "origen": sel["origen"],
             "f_S": sel["valor"], "costo": sel["gasto"], "P": P,
             "valor_voraz_razon": sel["valor_voraz_razon"],
             "mejor_individual": None if sel["mejor_individual"] is None else inst.ids[sel["mejor_individual"]],
             "valor_mejor_individual": sel["valor_mejor_individual"],
             "traza": [{"paso": p["paso"], "candidato": inst.ids[p["candidato"]],
                        "ganancia": p["ganancias_marginales"][p["candidato"]],
                        "costo": p["costo"], "razon": p["razon"], "agregado": p["agregado"],
                        "gasto_acumulado": p["gasto_acumulado"],
                        "utilidad_acumulada": p["utilidad_acumulada"]} for p in sel["traza"]],
             "reparto": {inst.ids[i]: xi for i, xi in zip(S, x)},
             "utilidad_reparto": util_rep,
             "verificacion": {
                 "costo <= P": sel["gasto"] <= P,
                 "sin repetidos y elegibles": len(set(S)) == len(S) and set(S) <= set(elegibles),
                 "sum x <= B": sum(x) <= inst.B,
                 "x_i <= restante": all(0 <= xi <= antes[i] for xi, i in zip(x, S))}}
        if verificar and len(elegibles) <= 40:
            enum = enumeracion_parcial(crear, elegibles, inst.costo, P)
            r["enumeracion_parcial"] = {"S": [inst.ids[i] for i in enum["S"]], "f": enum["valor"],
                                        "costo": enum["gasto"], "inicios_de_3": enum["inicios_de_3"]}
            r["verificacion"]["enumeración parcial: costo <= P"] = enum["gasto"] <= P
        if verificar and len(elegibles) <= 20:
            S_opt, f_opt, rev = fuerza_bruta_presupuesto(evaluar, elegibles, inst.costo, P)
            razon = sel["valor"] / f_opt if f_opt > 0 else 1.0
            r["optimo"] = {"S_optimo": [inst.ids[i] for i in S_opt], "f_optimo": f_opt,
                           "subconjuntos_factibles": rev, "razon": razon,
                           "cota_khuller": COTA_KHULLER}
            r["verificacion"]["razon >= ½(1-1/e)"] = razon >= COTA_KHULLER - 1e-9
            if "enumeracion_parcial" in r:
                re_ = r["enumeracion_parcial"]["f"] / f_opt if f_opt > 0 else 1.0
                r["optimo"]["razon_enumeracion"] = re_
                r["verificacion"]["enumeración: razón >= 1-1/e"] = re_ >= COTA_ENUMERACION - 1e-9
        rondas.append(r)
    return {"variante": "1 - costos de participación (Khuller et al., 1999)",
            "caso": inst.nombre, "P": P, "rondas": rondas,
            "utilidad_conjunta_total": sum(r["f_S"] for r in rondas),
            "utilidad_reparto_total": sum(r["utilidad_reparto"] for r in rondas),
            "topes_respetados": all(v >= 0 for v in restante),
            "todas_cumplen": all(all(r["verificacion"].values()) for r in rondas)
                             and all(v >= 0 for v in restante)}

def ejecutar_caso(caso, verificar: bool = True):
    """
    Ejecuta un CasoCostos (lector.py): f(S) = |∪_{i∈S} cubre_i| (Cobertura Máxima
    con presupuesto W). Khuller + verificación contra el óptimo por fuerza bruta.
    """
    crear = lambda: modelo.CoberturaConjuntos(caso.conjuntos)
    evaluar = lambda S: len(set().union(*(caso.conjuntos[i] for i in S))) if S else 0
    ids = caso.ids
    sel = khuller(crear, list(range(caso.N)), caso.costos, caso.W)
    res = {"variante": "1 - costos de participación (Khuller et al., 1999)", "caso": caso.nombre,
           "N": caso.N, "W": caso.W,
           "seleccion": [ids[i] for i in sel["S"]], "f_S (elementos cubiertos)": sel["valor"],
           "costo": sel["gasto"], "origen": sel["origen"],
           "voraz_por_razon": {"S": [ids[i] for i in sel["S_voraz_razon"]], "f": sel["valor_voraz_razon"]},
           "mejor_individual": {"nodo": None if sel["mejor_individual"] is None else ids[sel["mejor_individual"]],
                                "f": sel["valor_mejor_individual"]},
           "traza": [{"paso": p["paso"], "candidato": ids[p["candidato"]],
                      "ganancias_marginales": {ids[i]: g for i, g in p["ganancias_marginales"].items()},
                      "ganancia": p["ganancias_marginales"][p["candidato"]], "costo": p["costo"],
                      "razon": p["razon"], "agregado": p["agregado"],
                      "gasto_acumulado": p["gasto_acumulado"],
                      "utilidad_acumulada": p["utilidad_acumulada"]} for p in sel["traza"]],
           "verificacion": {"costo <= W": sel["gasto"] <= caso.W,
                            "sin repetidos": len(set(sel["S"])) == len(sel["S"])}}
    if verificar and caso.N <= 40:
        enum = enumeracion_parcial(crear, list(range(caso.N)), caso.costos, caso.W)
        res["enumeracion_parcial"] = {"S": [ids[i] for i in enum["S"]], "f": enum["valor"],
                                      "costo": enum["gasto"], "inicios_de_3": enum["inicios_de_3"]}
        res["verificacion"]["enumeración parcial: costo <= W"] = enum["gasto"] <= caso.W
    if verificar and caso.N <= 20:
        S_opt, f_opt, rev = fuerza_bruta_presupuesto(evaluar, list(range(caso.N)), caso.costos, caso.W)
        razon = sel["valor"] / f_opt if f_opt > 0 else 1.0
        res["optimo"] = {"S_optimo": [ids[i] for i in S_opt], "f_optimo": f_opt,
                         "subconjuntos_factibles": rev, "razon": razon, "cota_khuller": COTA_KHULLER}
        res["verificacion"]["razon >= ½(1-1/e)"] = razon >= COTA_KHULLER - 1e-9
        if "enumeracion_parcial" in res:
            re_ = res["enumeracion_parcial"]["f"] / f_opt if f_opt > 0 else 1.0
            res["optimo"]["razon_enumeracion"] = re_
            res["verificacion"]["enumeración: razón >= 1-1/e"] = re_ >= COTA_ENUMERACION - 1e-9
    res["todas_cumplen"] = all(res["verificacion"].values())
    return res