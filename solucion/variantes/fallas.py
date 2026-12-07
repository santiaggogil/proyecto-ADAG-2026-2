"""
fallas.py — Variante 2: repetición en T rondas con fallas
(Proyecto-2026B, Sec 3.4, segunda viñeta; informe, Sec 8.2).

En cada ronda t, cada nodo falla de forma independiente con probabilidad q y no
puede participar. El presupuesto c_i de cada nodo es TOTAL para las T rondas:
        Σ_t x_{i,t} <= c_i.
Se comparan políticas de gasto del presupuesto de cada nodo a lo largo de
las rondas (informe, Sec 8.2.4 y 8.2.5):
  * "concentrada": en cada ronda el nodo puede recibir todo su presupuesto
    restante (es lo que hace la solución base);
  * "uniforme":    en cada ronda el nodo puede recibir como máximo ⌈c_i / T⌉
    (y nunca más de lo que le queda);
  * "adaptativa":  como máximo ⌈restante_i / rondas que faltan⌉ (incluida la
    actual). Reparte de forma pareja como la uniforme, pero si un nodo falló y
    no gastó, lo que le quedó se redistribuye en las rondas siguientes en vez
    de perderse. Es una política adicional propuesta por el equipo.

Utilidad de un nodo a lo largo de las rondas. El enunciado no fija si se mide
  * "por_ronda":  Σ_t u_i(x_{i,t})   (cada ronda tiene sus propios rendimientos
                  decrecientes; coherente con las Partes 1 y 2), o
  * "acumulada":  u_i(Σ_t x_{i,t})   (la utilidad depende del total recibido).
Se adopta "por_ronda" y se reporta también "acumulada". En ambos casos el
reparto de cada ronda sigue siendo el voraz de la Parte 1: en "acumulada" la
ganancia marginal se toma desde lo ya recibido, X_i + x, y sigue siendo
decreciente si u_i es cóncava.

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

POLITICAS = ("concentrada", "uniforme", "adaptativa")
LECTURAS = ("por_ronda", "acumulada")


def muestrear_fallas(N: int, T: int, q: float, semilla: int) -> list[list[bool]]:
    """fallo[t][i] = True si el nodo i falla en la ronda t. O(T·N)."""
    rng = random.Random(semilla)
    return [[rng.random() < q for _ in range(N)] for _ in range(T)]


def fallas_fijadas(N: int, por_ronda: list[set[int]]) -> list[list[bool]]:
    """Convierte las fallas fijadas del archivo (índices por ronda) en la matriz fallo[t][i]."""
    return [[i in conjunto for i in range(N)] for conjunto in por_ronda]


def tope_ronda(politica: str, c_i: int, restante_i: int, T: int, rondas_que_faltan: int = 1) -> int:
    """Máximo de unidades que el nodo puede recibir en esta ronda según la política."""
    if politica == "concentrada":
        return restante_i
    if politica == "uniforme":
        return min(restante_i, math.ceil(c_i / T))
    if politica == "adaptativa":
        return min(restante_i, math.ceil(restante_i / rondas_que_faltan))
    raise ValueError(f"Política desconocida: {politica}")


def simular_general(N: int, crear_estado, ganancia_nodo, tope, k: int, B: int, T: int,
                    fallo, politica: str, lectura: str = "por_ronda"):
    """
    Simulación de las T rondas para cualquier utilidad conjunta f (crear_estado()
    devuelve el estado del voraz de la Parte 2) y cualquier utilidad por nodo
    cóncava, dada por su ganancia marginal ganancia_nodo(i, x) = u_i(x+1) - u_i(x).
    lectura: "por_ronda" (Σ_t u_i(x_{i,t})) o "acumulada" (u_i(Σ_t x_{i,t})).
    """
    if lectura not in LECTURAS:
        raise ValueError(f"Lectura de utilidad desconocida: {lectura}")
    restante = list(tope)
    recibido = [0] * N
    rondas = []
    for t in range(T):
        disponibles = [i for i in range(N) if not fallo[t][i] and restante[i] >= 1]
        estado = crear_estado()
        S, traza_sel = seleccion.voraz(estado, disponibles, min(k, len(disponibles)))

        # Regla 1: cambiar un participante por otro disponible si sube la utilidad de la ronda
        def utilidad_ronda(grupo):
            topes_g = [tope_ronda(politica, tope[i], restante[i], T, T - t) for i in grupo]
            base = [recibido[i] if lectura == "acumulada" else 0 for i in grupo]
            gan = lambda idx, x: ganancia_nodo(grupo[idx], base[idx] + x)
            return reparto.voraz_monticulo(gan, topes_g, B)[1]

        mejoro = True
        while mejoro:
            mejoro = False
            mejor_S, mejor_u = S, utilidad_ronda(S)
            for sale in S:
                for entra in disponibles:
                    if entra not in S:
                        nuevo = [v for v in S if v != sale] + [entra]
                        u = utilidad_ronda(nuevo)
                        if u > mejor_u + seleccion.TOLERANCIA:
                            mejor_S, mejor_u, nodo_entra = nuevo, u, entra
            if mejor_S != S:
                S = mejor_S
                mejoro = True
                traza_sel.append({"paso": "regla 1", "elegido": nodo_entra, "ganancia_elegida": mejor_u})
        estado = crear_estado()
        for v in S:
            estado.agregar(v)

        topes = [tope_ronda(politica, tope[i], restante[i], T, T - t) for i in S]
        if lectura == "por_ronda":
            ganancia = lambda idx, x, S=S: ganancia_nodo(S[idx], x)
        else:
            base = [recibido[i] for i in S]
            ganancia = lambda idx, x, S=S, base=base: ganancia_nodo(S[idx], base[idx] + x)
        x, util_rep, traza_rep = reparto.voraz_monticulo(ganancia, topes, B)
        for idx, i in enumerate(S):
            restante[i] -= x[idx]
            recibido[i] += x[idx]
        rondas.append({"ronda": t + 1, "fallaron": [i for i in range(N) if fallo[t][i]],
                       "disponibles": disponibles, "S": S, "topes_politica": topes, "x": x,
                       "f_S": estado.valor, "utilidad_reparto": util_rep,
                       "presupuesto_usado": sum(x),
                       "traza_seleccion": traza_sel, "traza_reparto": traza_rep})
    return {"politica": politica, "lectura": lectura, "rondas": rondas,
            "utilidad_conjunta_total": sum(r["f_S"] for r in rondas),
            "utilidad_reparto_total": sum(r["utilidad_reparto"] for r in rondas),
            "presupuesto_usado_total": sum(r["presupuesto_usado"] for r in rondas),
            "topes_respetados": all(v >= 0 for v in restante),
            "presupuesto_sin_usar": sum(restante),
            "recibido_por_nodo": recibido}


def simular(coef, p, tope, k: int, B: int, T: int, fallo, politica: str, lectura: str = "por_ronda"):
    """Simulación con el modelo de la base: f = cobertura probabilística, u_i(x) = a_i·ln(1+x)."""
    return simular_general(len(coef), lambda: modelo.CoberturaProbabilistica(coef, p),
                           lambda i, x: modelo.ganancia_marginal_nodo(coef[i], x),
                           tope, k, B, T, fallo, politica, lectura)


def comparar_politicas(inst, q: float, semillas):
    """
    Para cada semilla, simula todas las políticas con LAS MISMAS fallas.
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

def _ejecutar(nombre, ids, T, k, B, topes, crear, gan, fallo, origen, hipotesis_ok):
    """Simula las tres políticas con las dos lecturas y arma el resultado con traza y verificación."""
    N = len(ids)
    resultados = {}
    for lectura in LECTURAS:
        for pol in POLITICAS:
            r = simular_general(N, crear, gan, topes, k, B, T, fallo, pol, lectura)
            rondas = []
            for ronda in r["rondas"]:
                S, x = ronda["S"], ronda["x"]
                rondas.append({
                    "ronda": ronda["ronda"],
                    "fallaron": [ids[i] for i in ronda["fallaron"]],
                    "disponibles": [ids[i] for i in ronda["disponibles"]],
                    "seleccion": [ids[i] for i in S],
                    "f_S (elementos cubiertos)": ronda["f_S"],
                    "ganancias_seleccion": [
                        {"paso": p["paso"], "elegido": ids[p["elegido"]],
                         "ganancia": p["ganancia_elegida"]} for p in ronda["traza_seleccion"]],
                    "topes_politica": dict(zip([ids[i] for i in S], ronda["topes_politica"])),
                    "reparto": dict(zip([ids[i] for i in S], x)),
                    "utilidad_reparto": ronda["utilidad_reparto"],
                    "verificacion": {
                        "|S| <= k": len(S) <= k,
                        "S sin fallidos": set(S).isdisjoint(ronda["fallaron"]),
                        "sum x <= B": sum(x) <= B,
                        "x <= tope de la politica": all(a <= b for a, b in zip(x, ronda["topes_politica"]))}})
            resultados[f"{pol}|{lectura}"] = {
                "politica": pol, "lectura": lectura, "rondas": rondas,
                "utilidad_reparto_total": r["utilidad_reparto_total"],
                "utilidad_conjunta_total": r["utilidad_conjunta_total"],
                "presupuesto_usado_total": r["presupuesto_usado_total"],
                "presupuesto_sin_usar": r["presupuesto_sin_usar"],
                "recibido_por_nodo": dict(zip(ids, r["recibido_por_nodo"])),
                "topes_totales_respetados": all(rec <= c for rec, c in zip(r["recibido_por_nodo"], topes))}
    todas = all(all(all(rd["verificacion"].values()) for rd in v["rondas"]) and v["topes_totales_respetados"]
                for v in resultados.values())
    return {"variante": "2 - T rondas con fallas", "caso": nombre, "N": N, "fallas": origen,
            "T": T, "k": k, "B": B, "tablas_crecientes_y_concavas": hipotesis_ok,
            "lectura_adoptada": "por_ronda", "resultados": resultados, "todas_cumplen": todas}


def ejecutar_caso(caso):
    """
    Ejecuta un CasoFallas (lector.py): f = |unión de 'cubre'|, utilidades en tabla.
    Simula las tres políticas con las dos lecturas de la utilidad y verifica las
    restricciones de cada ronda.
    """
    from .lector import ganancia_tabla          # import local: lector es independiente de fallas
    if caso.fallas is not None:
        fallo = fallas_fijadas(caso.N, caso.fallas)
        origen = "fijadas en el archivo"
    else:
        fallo = muestrear_fallas(caso.N, caso.T, caso.q, caso.semilla)
        origen = f"aleatorias (q = {caso.q}, semilla = {caso.semilla})"
    return _ejecutar(caso.nombre, caso.ids, caso.T, caso.k, caso.B, caso.topes,
                     lambda: modelo.CoberturaConjuntos(caso.conjuntos),
                     lambda i, x: ganancia_tabla(caso.tablas[i], x),
                     fallo, origen, caso.tablas_crecientes_y_concavas)


def ejecutar_instancia(inst, q: float, semilla: int = 2026):
    """
    Variante 2 sobre un archivo con el formato de la base (por ejemplo, el caso de
    15 nodos): u_i(x) = a_i·ln(1+x), f = cobertura probabilística, T y topes del
    archivo, y fallas aleatorias con probabilidad q (el archivo no trae q).
    """
    fallo = muestrear_fallas(inst.N, inst.T, q, semilla)
    return _ejecutar(f"{inst.nombre}_v2", inst.ids, inst.T, inst.k, inst.B, inst.tope,
                     lambda: modelo.CoberturaProbabilistica(inst.coef, inst.p),
                     lambda i, x: modelo.ganancia_marginal_nodo(inst.coef[i], x),
                     fallo, f"aleatorias (q = {q}, semilla = {semilla})", True)