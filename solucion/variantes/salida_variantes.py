"""
salida_variantes.py — Traza legible (Markdown), resumen de consola y tabla de
tiempos de las variantes. Recibe los dict que devuelven ejecutar_caso / ejecutar.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path


def guardar_json(res: dict, ruta: Path) -> None:
    ruta.write_text(json.dumps(res, ensure_ascii=False, indent=2, default=str), encoding="utf-8")


def _f(v) -> str:
    if isinstance(v, float):
        return "∞" if math.isinf(v) else f"{v:.4f}"
    return str(v)


def _verif(d: dict) -> list[str]:
    return [f"- {'✅' if ok else '❌'} {nombre}" for nombre, ok in d.items()]


# ---------------------------------------------------------------------------
def _traza_costos(res: dict) -> list[str]:
    L = [f"Presupuesto de participación: {res.get('W', res.get('P'))}", ""]
    rondas = res["rondas"] if "rondas" in res else [res]
    for r in rondas:
        if "ronda" in r:
            L += [f"## Ronda {r['ronda']}", ""]
        L += ["### Voraz por razón ganancia/costo (Khuller, parte A)", "",
              "| Paso | Candidato | Ganancia | Costo | Razón | ¿Cabe? | Gasto acum. | Utilidad acum. |",
              "|---|---|---|---|---|---|---|---|"]
        for p in r["traza"]:
            L.append(f"| {p['paso']} | {p['candidato']} | {_f(p['ganancia'])} | {p['costo']} | {_f(p['razon'])} | "
                     f"{'sí' if p['agregado'] else 'no (se descarta)'} | {p['gasto_acumulado']} | "
                     f"{_f(p['utilidad_acumulada'])} |")
        vr = r.get("voraz_por_razon", {"S": None, "f": r.get("valor_voraz_razon")})
        mi = r.get("mejor_individual")
        mi_txt = (f"{mi['nodo']} con f = {_f(mi['f'])}" if isinstance(mi, dict)
                  else f"{mi} con f = {_f(r.get('valor_mejor_individual'))}")
        sel = r.get("seleccion")
        f_s = r.get("f_S (elementos cubiertos)", r.get("f_S"))
        L += ["", f"Parte A (voraz por razón): f = {_f(vr['f'])}", f"Parte B (mejor nodo individual): {mi_txt}",
              f"**Resultado de Khuller ({r['origen']}):** S = {{{', '.join(sel)}}}, f = {_f(f_s)}, "
              f"costo = {r.get('costo')}", ""]
        if "enumeracion_parcial" in r:
            e = r["enumeracion_parcial"]
            L += [f"Enumeración parcial (garantía 1−1/e, {e['inicios_de_3']} inicios de 3 nodos): "
                  f"{{{', '.join(e['S'])}}}, f = {_f(e['f'])}, costo = {e['costo']}", ""]
        if "reparto" in r:
            L += [f"Reparto de B (voraz de la Parte 1): {r['reparto']}  →  utilidad {_f(r['utilidad_reparto'])}", ""]
        if "optimo" in r:
            o = r["optimo"]
            L += [f"Óptimo por fuerza bruta ({o['subconjuntos_factibles']} subconjuntos factibles): "
                  f"{{{', '.join(o['S_optimo'])}}}, f = {_f(o['f_optimo'])}; razón = {_f(o['razon'])} "
                  f"(cota ½(1−1/e) = {_f(o['cota_khuller'])})"
                  + (f"; razón de la enumeración parcial = {_f(o['razon_enumeracion'])} (cota 1−1/e = 0.6321)"
                     if "razon_enumeracion" in o else ""), ""]
        L += ["### Verificación", ""] + _verif(r["verificacion"]) + [""]
    return L


def _traza_fallas(res: dict) -> list[str]:
    L = [f"T = {res['T']}, k = {res['k']}, B = {res['B']}; fallas: {res['fallas']}",
         f"Tablas de utilidad crecientes y cóncavas: {res['tablas_crecientes_y_concavas']}",
         f"Lectura de la utilidad adoptada: {res['lectura_adoptada']} (se reporta también la acumulada)", "",
         "## Resumen por política", "", "| Política | Lectura | Utilidad del reparto | Presupuesto usado | Sin usar |",
         "|---|---|---|---|---|"]
    for v in res["resultados"].values():
        L.append(f"| {v['politica']} | {v['lectura']} | {_f(v['utilidad_reparto_total'])} | "
                 f"{v['presupuesto_usado_total']} | {v['presupuesto_sin_usar']} |")
    L.append("")
    for clave, v in res["resultados"].items():
        if v["lectura"] != res["lectura_adoptada"]:
            continue
        L += [f"## Política {v['politica']} (lectura {v['lectura']})", ""]
        for r in v["rondas"]:
            L += [f"### Ronda {r['ronda']}", "",
                  f"Fallaron: {', '.join(r['fallaron']) or 'ninguno'}; disponibles: {', '.join(r['disponibles'])}", "",
                  "Selección (voraz por cobertura): " + ", ".join(
                      f"paso {p['paso']}: {p['elegido']} (+{_f(p['ganancia'])})" for p in r["ganancias_seleccion"]),
                  f"f(S) = {_f(r['f_S (elementos cubiertos)'])} elementos cubiertos", "",
                  f"Topes de la política: {r['topes_politica']}",
                  f"Reparto: {r['reparto']}  →  utilidad {_f(r['utilidad_reparto'])}", ""] + _verif(r["verificacion"]) + [""]
        L += [f"Recibido en total por nodo: {v['recibido_por_nodo']} "
              f"(topes totales respetados: {v['topes_totales_respetados']})", ""]
    return L


def _traza_grafo(res: dict) -> list[str]:
    L = [f"N = {res['N']}, aristas = {res['aristas']}, B = {res['B']}, γ = {res['gamma']}", ""]
    if "utilidad_agrupada" in res and "traza_reparto" in res:
        L += ["## Caso aditivo: voraz sobre las utilidades agrupadas ũ_j = u_j + γ·d_j·h", "",
              f"Grados: {res['grados']}", f"Hipótesis: {res['hipotesis']}", "",
              "| Unidad | Nodo | Ganancia marginal | Unidades del nodo | Utilidad acum. |", "|---|---|---|---|---|"]
        for p in res["traza_reparto"]:
            L.append(f"| {p['unidad']} | {p['nodo']} | {_f(p['ganancia_marginal'])} | {p['unidades_del_nodo']} | "
                     f"{_f(p['utilidad_acumulada'])} |")
        L += ["", f"Reparto: {res['reparto']}",
              f"U agrupada = {_f(res['utilidad_agrupada'])}; U en la forma original = "
              f"{_f(res['utilidad_forma_original'])}; óptimo por DP = {_f(res.get('utilidad_dp', float('nan')))}", ""]
    if "U_heuristica" in res:
        L += ["## Caso de competencia: heurística", "", "### Paso 1: voraz por ganancia neta", "",
              "| Unidad | Nodo elegido | Ganancia neta |", "|---|---|---|"]
        for t in res["traza_voraz"]:
            L.append(f"| {t['unidad']} | {t['nodo']} | {_f(t['ganancia_neta'])} |")
        L += ["", f"Voraz: {res['reparto_voraz']}  →  U = {_f(res['U_voraz'])}", "",
              f"### Paso 2: mejor nodo individual: {res['mejor_individual']}  →  U = {_f(res['U_mejor_individual'])}", "",
              f"### Paso 3: búsqueda local desde «{res['inicio_busqueda_local']}»: "
              f"{len(res['traslados'])} traslados", ""]
        for m in res["traslados"]:
            L.append(f"- pasada {m['pasada']}: una unidad de {m['de']} a {m['a']} (mejora {_f(m['mejora'])})")
        L += ["", f"**Heurística:** {res['reparto_heuristica']}  →  U = {_f(res['U_heuristica'])}", ""]
        if "optimo" in res:
            o = res["optimo"]
            L += [f"Óptimo por fuerza bruta ({o['asignaciones_revisadas']} asignaciones): {o['reparto']}  →  "
                  f"U = {_f(o['U'])}; razón heurística = {_f(o['razon_heuristica'])}, "
                  f"razón voraz = {_f(o['razon_voraz'])}", ""]
    L += ["### Verificación", ""] + _verif(res["restricciones"]) + [""]
    return L


def traza_markdown(res: dict) -> str:
    L = [f"# Traza: {res['variante']}", "", f"Caso: `{res['caso']}`", ""]
    v = res["variante"]
    if v.startswith("1"):
        L += _traza_costos(res)
    elif v.startswith("2"):
        L += _traza_fallas(res)
    else:
        L += _traza_grafo(res)
    if "tiempo_ms" in res:
        t = res["tiempo_ms"]
        L += [f"Tiempo del algoritmo (sin verificación): mediana {t['mediana']:.4f} ms "
              f"de {t['repeticiones']} repeticiones (time.perf_counter).", ""]
    L.append(f"**Todas las verificaciones cumplen: {res['todas_cumplen']}**")
    return "\n".join(L) + "\n"


def resumen_consola(res: dict) -> str:
    v = res["variante"]
    linea = f"[{res['caso']}] Variante {v}"
    if v.startswith("1"):
        r = res["rondas"][0] if "rondas" in res else res
        f_s = r.get("f_S (elementos cubiertos)", r.get("f_S"))
        extra = f"S = {{{', '.join(r['seleccion'])}}}, f = {_f(f_s)}, costo = {r.get('costo')}"
        if "enumeracion_parcial" in r:
            extra += f", enumeración parcial = {_f(r['enumeracion_parcial']['f'])}"
        if "optimo" in r:
            extra += f", óptimo = {_f(r['optimo']['f_optimo'])} (razón {_f(r['optimo']['razon'])})"
    elif v.startswith("2"):
        extra = "; ".join(f"{x['politica']} = {_f(x['utilidad_reparto_total'])}"
                          for x in res["resultados"].values() if x["lectura"] == res["lectura_adoptada"])
        extra = f"utilidad por política ({res['lectura_adoptada']}): {extra}"
    else:
        if "U_heuristica" in res:
            extra = f"voraz U = {_f(res['U_voraz'])}, heurística U = {_f(res['U_heuristica'])}"
            if "optimo" in res:
                extra += f", óptimo U = {_f(res['optimo']['U'])}"
        else:
            extra = f"reparto {res['reparto']}, U = {_f(res['utilidad_agrupada'])}" + \
                    (f", DP = {_f(res['utilidad_dp'])}" if "utilidad_dp" in res else "")
    t = res.get("tiempo_ms", {}).get("mediana")
    return f"{linea}\n  {extra}\n  tiempo = {t:.4f} ms; verificaciones: {'OK' if res['todas_cumplen'] else 'FALLAN'}"


def guardar_tiempos(resultados: list[dict], ruta: Path) -> None:
    with ruta.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["caso", "variante", "N", "tiempo_mediana_ms", "repeticiones", "todas_cumplen"])
        for r in resultados:
            w.writerow([r["caso"], r["variante"], r.get("N", ""), f"{r['tiempo_ms']['mediana']:.4f}",
                        r["tiempo_ms"]["repeticiones"], r["todas_cumplen"]])