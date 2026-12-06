"""
experimentos_variantes.py — Validación experimental de las variantes (semillas fijas).

Para cada variante mide el tiempo real con al menos 5 tamaños crecientes y lo
compara con su función de eficiencia teórica (constante de ajuste, R² y
pendiente log-log), y evalúa la calidad de las soluciones frente al óptimo:

  V1  Khuller (voraz por razón + mejor individual)  T(N) = O(N²·τ)
      Enumeración parcial                            T(N) = O(N⁵·τ)
      Razón frente al óptimo (fuerza bruta) de: voraz por razón solo, Khuller
      y enumeración parcial.
  V2  Costo frente a T: O(T·(N·k·τ + N + B log N)).
      Comparación de políticas (concentrada, uniforme, adaptativa) para varios q,
      con 200 semillas y números aleatorios comunes, en el caso de 15 nodos y en
      el caso variante_2 de la profesora con fallas aleatorias.
  V3  Aditivo: costo O(N + |E| + B log N).
      Competencia: costo de la heurística y razón frente al óptimo del voraz, del
      voraz + búsqueda local y de la heurística completa (con mejor individual).

Uso:    python experimentos_variantes.py        (matplotlib solo para las figuras)
Salida: salidas/experimentos_variantes/*.csv, analisis_ajuste.csv, resumen.txt
        y salidas/figuras/fig_v*.png
"""
from __future__ import annotations

import csv
import math
import random
import statistics
import time
from itertools import combinations
from pathlib import Path

from solucion import entrada, modelo
from solucion.variantes import costos, fallas, grafo, lector

RAIZ = Path(__file__).resolve().parent
DIR_CSV = RAIZ / "salidas" / "experimentos_variantes"
DIR_FIG = RAIZ / "salidas" / "figuras"
AZUL, NARANJA, VERDE, TINTA, GRIS = "#2a78d6", "#eb6834", "#2f9e6e", "#3d3d3a", "#d3d1c7"
SEMILLAS = range(200)
QS = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]


# ---------------------------------------------------------------------------
def mediana_tiempo(funcion, repeticiones):
    ts = []
    for _ in range(repeticiones):
        t0 = time.perf_counter()
        funcion()
        ts.append(time.perf_counter() - t0)
    return statistics.median(ts)


def instancia_probabilistica(N, densidad, rng):
    coef = [rng.uniform(7, 13) for _ in range(N)]
    p = [[0.0] * N for _ in range(N)]
    for i in range(N):
        p[i][i] = 1.0
        for j in range(i + 1, N):
            if rng.random() < densidad:
                p[i][j] = p[j][i] = rng.uniform(0.1, 0.9)
    return coef, p


def grafo_aleatorio(N, grado_medio, rng):
    prob = min(1.0, grado_medio / max(1, N - 1))
    vec = [[] for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            if rng.random() < prob:
                vec[i].append(j)
                vec[j].append(i)
    return vec


def tabla_concava(c, rng, maximo=20):
    difs = sorted((rng.randint(1, maximo) for _ in range(c)), reverse=True)
    t = [0]
    for d in difs:
        t.append(t[-1] + d)
    return t


def ajuste(xs, ts, gs):
    """Constante c (t ≈ c·g por el origen), R² de ese ajuste y pendiente log-log de t frente a x."""
    c = sum(t * g for t, g in zip(ts, gs)) / sum(g * g for g in gs)
    media = statistics.mean(ts)
    ss_tot = sum((t - media) ** 2 for t in ts)
    ss_res = sum((t - c * g) ** 2 for t, g in zip(ts, gs))
    lx, lt = [math.log(x) for x in xs], [math.log(t) for t in ts]
    mx, mt = statistics.mean(lx), statistics.mean(lt)
    pendiente = sum((a - mx) * (b - mt) for a, b in zip(lx, lt)) / sum((a - mx) ** 2 for a in lx)
    return c, (1 - ss_res / ss_tot) if ss_tot > 0 else 1.0, pendiente


def guardar_csv(nombre, filas):
    with (DIR_CSV / nombre).open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0].keys()))
        w.writeheader()
        w.writerows(filas)


# ---------------------------------------------------------------------------
# Variante 1
def _instancia_costos(N, rng):
    coef, p = instancia_probabilistica(N, 0.3, rng)
    c = [rng.randint(1, 6) for _ in range(N)]
    return coef, p, c


def exp_v1_khuller_tiempo(rng):
    filas = []
    for N in [20, 40, 80, 160, 240, 320]:
        coef, p, c = _instancia_costos(N, rng)
        P = sum(c)                       # presupuesto holgado: el voraz revisa los N candidatos
        crear = lambda: modelo.CoberturaProbabilistica(coef, p)
        t = mediana_tiempo(lambda: costos.khuller(crear, list(range(N)), c, P), 3)
        teorico = sum((N - s) * N for s in range(N)) + N * N   # Σ (candidatos)·τ + mejor individual
        filas.append({"N": N, "tiempo_ms": t * 1e3, "teorico": teorico})
    return filas


def exp_v1_enumeracion_tiempo(rng):
    filas = []
    for N in [8, 10, 12, 14, 16, 18, 20, 22]:
        coef, p, c = _instancia_costos(N, rng)
        P = sum(c)
        crear = lambda: modelo.CoberturaProbabilistica(coef, p)
        t = mediana_tiempo(lambda: costos.enumeracion_parcial(crear, list(range(N)), c, P), 3)
        teorico = math.comb(N, 3) * sum((N - 3 - s) * N for s in range(N - 3))
        filas.append({"N": N, "tiempo_ms": t * 1e3, "teorico": teorico})
    return filas


def exp_v1_calidad(rng):
    filas = []
    for n_inst in range(300):
        N = 12
        tipo = "probabilistica" if n_inst % 2 == 0 else "conjuntos"
        c = [rng.randint(1, 6) for _ in range(N)]
        P = rng.randint(4, 20)
        if tipo == "probabilistica":
            coef, p = instancia_probabilistica(N, 0.3, rng)
            crear = lambda: modelo.CoberturaProbabilistica(coef, p)
            ev = lambda S: modelo.utilidad_conjunta(S, coef, p)
        else:
            conj = [set(rng.sample(range(30), rng.randint(1, 6))) for _ in range(N)]
            crear = lambda: modelo.CoberturaConjuntos(conj)
            ev = lambda S: len(set().union(*(conj[i] for i in S))) if S else 0
        _, f_opt, _ = costos.fuerza_bruta_presupuesto(ev, list(range(N)), c, P)
        if f_opt <= 0:
            continue
        kh = costos.khuller(crear, list(range(N)), c, P)
        en = costos.enumeracion_parcial(crear, list(range(N)), c, P)
        filas.append({"instancia": n_inst, "tipo": tipo, "P": P,
                      "razon_voraz_por_razon": kh["valor_voraz_razon"] / f_opt,
                      "razon_khuller": kh["valor"] / f_opt,
                      "razon_enumeracion": en["valor"] / f_opt})
    return filas


# ---------------------------------------------------------------------------
# Variante 2
def exp_v2_tiempo_T(rng):
    N, k, B = 60, 6, 40
    coef, p = instancia_probabilistica(N, 0.2, rng)
    filas = []
    for T in [2, 4, 8, 16, 32, 64]:
        tope = [math.ceil(T * B / k)] * N
        fallo = fallas.muestrear_fallas(N, T, 0.2, 2026)
        t = mediana_tiempo(lambda: fallas.simular(coef, p, tope, k, B, T, fallo, "concentrada"), 3)
        teorico = T * (N * k * N + N + B * math.log2(N))
        filas.append({"T": T, "tiempo_ms": t * 1e3, "teorico": teorico})
    return filas


def _resumir_politicas(nombre_caso, filas_crudas):
    salida = []
    for q in QS:
        for lectura in fallas.LECTURAS:
            por_pol = {pol: [f["utilidad"] for f in filas_crudas
                             if f["q"] == q and f["lectura"] == lectura and f["politica"] == pol]
                       for pol in fallas.POLITICAS}
            mejor_por_semilla = [max(fallas.POLITICAS, key=lambda pol: (por_pol[pol][s], pol == "concentrada"))
                                 for s in range(len(SEMILLAS))]
            for pol, us in por_pol.items():
                media, de = statistics.mean(us), statistics.pstdev(us)
                salida.append({"caso": nombre_caso, "q": q, "lectura": lectura, "politica": pol,
                               "media": media, "desviacion": de,
                               "ic95_inf": media - 1.96 * de / math.sqrt(len(us)),
                               "ic95_sup": media + 1.96 * de / math.sqrt(len(us)),
                               "veces_mejor": sum(m == pol for m in mejor_por_semilla)})
    return salida


def exp_v2_politicas():
    crudas = []
    inst = entrada.cargar(RAIZ / "casos" / "entrada_G2_red_15_nodos.json")
    (prof,) = lector.cargar(RAIZ / "casos" / "variantes" / "variante_2.json")
    casos = [
        ("entrada_G2_red_15_nodos", inst.N, inst.T, inst.k, inst.B, inst.tope,
         lambda: modelo.CoberturaProbabilistica(inst.coef, inst.p),
         lambda i, x: modelo.ganancia_marginal_nodo(inst.coef[i], x)),
        ("variante_2 (fallas aleatorias)", prof.N, prof.T, prof.k, prof.B, prof.topes,
         lambda: modelo.CoberturaConjuntos(prof.conjuntos),
         lambda i, x: lector.ganancia_tabla(prof.tablas[i], x)),
    ]
    resumen = []
    for nombre, N, T, k, B, topes, crear, gan in casos:
        filas = []
        for q in QS:
            for s in SEMILLAS:
                fallo = fallas.muestrear_fallas(N, T, q, s)          # mismas fallas para todas las políticas
                for lectura in fallas.LECTURAS:
                    for pol in fallas.POLITICAS:
                        r = fallas.simular_general(N, crear, gan, topes, k, B, T, fallo, pol, lectura)
                        filas.append({"caso": nombre, "q": q, "semilla": s, "lectura": lectura,
                                      "politica": pol, "utilidad": r["utilidad_reparto_total"]})
        crudas += filas
        resumen += _resumir_politicas(nombre, filas)
    return crudas, resumen


# ---------------------------------------------------------------------------
# Variante 3
def exp_v3_aditivo_tiempo(rng):
    filas = []
    for N in [1000, 2000, 4000, 8000, 16000, 32000]:
        vec = grafo_aleatorio(N, 4, rng) if N <= 4000 else _grafo_disperso(N, 4, rng)
        coef = [rng.uniform(7, 13) for _ in range(N)]
        B, topes = 4 * N, [10] * N
        aristas = sum(len(v) for v in vec) // 2

        def correr():
            grados = [len(v) for v in vec]                      # O(N + |E|)
            grafo.reparto_aditivo(coef, grados, 0.5, topes, B)  # O(N + B log N)
        t = mediana_tiempo(correr, 5)
        filas.append({"N": N, "aristas": aristas, "B": B, "tiempo_ms": t * 1e3,
                      "teorico": N + aristas + B * math.log2(N)})
    return filas


def _grafo_disperso(N, grado_medio, rng):
    """Grafo aleatorio con ~N·grado_medio/2 aristas sin recorrer los N² pares."""
    vec = [set() for _ in range(N)]
    for _ in range(N * grado_medio // 2):
        a, b = rng.randrange(N), rng.randrange(N)
        if a != b:
            vec[a].add(b)
            vec[b].add(a)
    return [sorted(s) for s in vec]


def exp_v3_competencia_tiempo(rng):
    filas = []
    for N in [10, 20, 40, 80, 160, 320]:
        vec = grafo_aleatorio(N, 3, rng)
        topes = [3] * N
        tablas = [tabla_concava(3, rng) for _ in range(N)]
        B = N // 2
        aristas = sum(len(v) for v in vec) // 2
        dmax = max(1, max(len(v) for v in vec))
        res = {}

        def correr():
            res["r"] = grafo.heuristica_competitiva(tablas, vec, 0.5, topes, B)
        t = mediana_tiempo(correr, 3)
        I = res["r"]["pasadas"]
        filas.append({"N": N, "aristas": aristas, "B": B, "pasadas": I, "tiempo_ms": t * 1e3,
                      "teorico": B * (N + aristas) + I * N * N * dmax})
    return filas


def exp_v3_calidad(rng):
    filas = []
    for n_inst in range(300):
        N = rng.randint(4, 7)
        vec = grafo_aleatorio(N, 2.5, rng)
        topes = [rng.randint(1, 3) for _ in range(N)]
        tablas = [tabla_concava(c, rng) for c in topes]
        B, gamma = rng.randint(2, 6), rng.choice([0.5, 1.0])
        U = lambda x: grafo.utilidad_competitiva(x, tablas, vec, gamma, B)
        _, u_opt, _ = grafo.fuerza_bruta_reparto(U, topes, B)
        if u_opt <= 0:
            continue
        x0, s0, _ = grafo.voraz_competitivo(tablas, vec, gamma, topes, B)
        x_ls, _, _ = grafo.busqueda_local(x0, s0, tablas, vec, gamma, topes, B)
        het = grafo.heuristica_competitiva(tablas, vec, gamma, topes, B)
        filas.append({"instancia": n_inst, "N": N, "B": B, "gamma": gamma,
                      "razon_voraz": U(x0) / u_opt,
                      "razon_voraz_mas_busqueda_local": U(x_ls) / u_opt,
                      "razon_heuristica_completa": het["U"] / u_opt})
    return filas


# ---------------------------------------------------------------------------
# Figuras
def _estilo(ax, titulo, xlabel, ylabel):
    ax.set_title(titulo, loc="left", fontsize=11, color=TINTA)
    ax.set_xlabel(xlabel, color=TINTA)
    ax.set_ylabel(ylabel, color=TINTA)
    ax.grid(True, color=GRIS, linewidth=0.6)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color(GRIS)
    ax.tick_params(colors=TINTA)


def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def figura_escalamiento(filas, eje_x, titulo, xlabel, etiqueta, archivo, logx=False):
    plt = _plt()
    xs = [f[eje_x] for f in filas]
    ts = [f["tiempo_ms"] for f in filas]
    gs = [f["teorico"] for f in filas]
    c, _, _ = ajuste(xs, ts, gs)
    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=200)
    ax.plot(xs, [c * g for g in gs], color=NARANJA, linewidth=2, linestyle="--", label=f"Teórico: c · {etiqueta}")
    ax.plot(xs, ts, color=AZUL, linewidth=2, marker="o", markersize=6, label="Medido (mediana)")
    if logx:
        ax.set_xscale("log", base=2)
    _estilo(ax, titulo, xlabel, "Tiempo (ms)")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(DIR_FIG / archivo)
    plt.close(fig)


def figura_politicas(resumen, caso, archivo, titulo):
    plt = _plt()
    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=200)
    for pol, color in zip(fallas.POLITICAS, (AZUL, NARANJA, VERDE)):
        filas = [f for f in resumen if f["caso"] == caso and f["lectura"] == "por_ronda" and f["politica"] == pol]
        ax.errorbar([f["q"] for f in filas], [f["media"] for f in filas],
                    yerr=[f["media"] - f["ic95_inf"] for f in filas], color=color, marker="o",
                    linewidth=2, capsize=3, label=pol)
    _estilo(ax, titulo, "Probabilidad de falla q", "Utilidad total media (200 semillas)")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(DIR_FIG / archivo)
    plt.close(fig)


def figura_calidad(filas, columnas, nombres, titulo, archivo, cota=None, etiqueta_cota=""):
    """Barras: % de instancias en que se alcanza el óptimo; anotadas con la razón media y mínima."""
    plt = _plt()
    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=200)
    n = len(filas)
    pct = [100 * sum(f[c] > 1 - 1e-9 for f in filas) / n for c in columnas]
    barras = ax.bar(nombres, pct, color=(NARANJA, AZUL, VERDE)[:len(columnas)], alpha=0.8, width=0.55)
    for barra, c in zip(barras, columnas):
        rs = [f[c] for f in filas]
        ax.text(barra.get_x() + barra.get_width() / 2, barra.get_height() + 1.5,
                f"media {statistics.mean(rs):.4f}\nmín. {min(rs):.4f}", ha="center", fontsize=8, color=TINTA)
    ax.set_ylim(0, 118)
    nota = f" (cota garantizada {etiqueta_cota} = {cota:.3f})" if cota is not None else ""
    _estilo(ax, titulo, f"{n} instancias pequeñas{nota}", "% de instancias con el óptimo exacto")
    fig.tight_layout()
    fig.savefig(DIR_FIG / archivo)
    plt.close(fig)


# ---------------------------------------------------------------------------
def main():
    DIR_CSV.mkdir(parents=True, exist_ok=True)
    DIR_FIG.mkdir(parents=True, exist_ok=True)
    rng = random.Random(2026)
    t0 = time.perf_counter()

    v1k = exp_v1_khuller_tiempo(rng); guardar_csv("v1_khuller_variando_N.csv", v1k)
    v1e = exp_v1_enumeracion_tiempo(rng); guardar_csv("v1_enumeracion_variando_N.csv", v1e)
    v1c = exp_v1_calidad(rng); guardar_csv("v1_calidad.csv", v1c)
    v2t = exp_v2_tiempo_T(rng); guardar_csv("v2_variando_T.csv", v2t)
    v2crudo, v2res = exp_v2_politicas()
    guardar_csv("v2_politicas_crudo.csv", v2crudo); guardar_csv("v2_politicas_resumen.csv", v2res)
    v3a = exp_v3_aditivo_tiempo(rng); guardar_csv("v3_aditivo_variando_N.csv", v3a)
    v3h = exp_v3_competencia_tiempo(rng); guardar_csv("v3_competencia_variando_N.csv", v3h)
    v3c = exp_v3_calidad(rng); guardar_csv("v3_competencia_calidad.csv", v3c)

    escalas = [("V1 Khuller, variando N", v1k, "N", "O(N²·τ), τ = O(N)"),
               ("V1 enumeración parcial, variando N", v1e, "N", "O(N⁵·τ), τ = O(N)"),
               ("V2 rondas con fallas, variando T", v2t, "T", "O(T·(N k τ + N + B log N))"),
               ("V3 aditivo, variando N", v3a, "N", "O(N + |E| + B log N)"),
               ("V3 competencia (heurística), variando N", v3h, "N", "O(B(N+|E|) + I·N²·d_max)")]
    analisis = []
    for nombre, filas, eje, teoria in escalas:
        c, r2, pend = ajuste([f[eje] for f in filas], [f["tiempo_ms"] for f in filas], [f["teorico"] for f in filas])
        analisis.append({"experimento": nombre, "teoria": teoria, "tamanos": len(filas),
                         "c": c, "R2": r2, "pendiente_loglog": pend})
    guardar_csv("analisis_ajuste.csv", analisis)

    try:
        figura_escalamiento(v1k, "N", "V1: tiempo de Khuller al crecer N", "Número de nodos N",
                            "Σ (N−s)·N", "fig_v1_khuller_N.png")
        figura_escalamiento(v1e, "N", "V1: tiempo de la enumeración parcial al crecer N", "Número de nodos N",
                            "C(N,3)·Σ (N−3−s)·N", "fig_v1_enumeracion_N.png")
        figura_calidad(v1c, ["razon_voraz_por_razon", "razon_khuller", "razon_enumeracion"],
                       ["Voraz por razón", "Khuller", "Enumeración"],
                       "V1: calidad frente al óptimo (N = 12)", "fig_v1_calidad.png",
                       costos.COTA_ENUMERACION, "1 − 1/e")
        figura_escalamiento(v2t, "T", "V2: tiempo al crecer el número de rondas T", "Rondas T",
                            "T·(N k N + N + B log₂N)", "fig_v2_T.png")
        figura_politicas(v2res, "entrada_G2_red_15_nodos", "fig_v2_politicas_15_nodos.png",
                         "V2: políticas en el caso de 15 nodos")
        figura_politicas(v2res, "variante_2 (fallas aleatorias)", "fig_v2_politicas_variante_2.png",
                         "V2: políticas en variante_2 con fallas aleatorias")
        figura_escalamiento(v3a, "N", "V3 aditivo: tiempo al crecer N (grado medio 4, B = 4N)",
                            "Número de nodos N (escala log₂)", "(N + |E| + B log₂N)", "fig_v3_aditivo_N.png",
                            logx=True)
        figura_escalamiento(v3h, "N", "V3 competencia: tiempo de la heurística al crecer N",
                            "Número de nodos N", "B(N+|E|) + I·N²·d_max", "fig_v3_competencia_N.png")
        figura_calidad(v3c, ["razon_voraz", "razon_voraz_mas_busqueda_local", "razon_heuristica_completa"],
                       ["Voraz", "Voraz + búsqueda local", "Heurística completa"],
                       "V3 competencia: calidad frente al óptimo", "fig_v3_calidad.png")
    except ImportError:
        print("matplotlib no está instalado: se omiten las figuras (los CSV sí se generaron).")

    L = ["RESUMEN DE EXPERIMENTOS DE LAS VARIANTES (semilla 2026)", ""]
    L.append("Escalamiento (mediana de repeticiones; c, R² del ajuste t ≈ c·g y pendiente log-log):")
    for a in analisis:
        L.append(f"  {a['experimento']}: {a['tamanos']} tamaños, teoría {a['teoria']}, "
                 f"R² = {a['R2']:.4f}, pendiente = {a['pendiente_loglog']:.3f}")
    L.append("")
    for col, nombre in (("razon_voraz_por_razon", "voraz por razón solo"), ("razon_khuller", "Khuller"),
                        ("razon_enumeracion", "enumeración parcial")):
        rs = [f[col] for f in v1c]
        L.append(f"V1 {nombre}: razón mínima {min(rs):.4f}, media {statistics.mean(rs):.4f}, "
                 f"óptimo exacto en {sum(r > 1 - 1e-9 for r in rs)}/{len(rs)}")
    L.append("")
    for caso in ("entrada_G2_red_15_nodos", "variante_2 (fallas aleatorias)"):
        L.append(f"V2 políticas en {caso} (lectura por_ronda; media ± desviación; veces que es la mejor de 200):")
        for q in QS:
            partes = [f"{f['politica']} {f['media']:.2f}±{f['desviacion']:.2f} ({f['veces_mejor']})"
                      for f in v2res if f["caso"] == caso and f["q"] == q and f["lectura"] == "por_ronda"]
            L.append(f"  q = {q}: " + "; ".join(partes))
    L.append("")
    for col, nombre in (("razon_voraz", "voraz"), ("razon_voraz_mas_busqueda_local", "voraz + búsqueda local"),
                        ("razon_heuristica_completa", "heurística completa")):
        rs = [f[col] for f in v3c]
        L.append(f"V3 competencia, {nombre}: razón mínima {min(rs):.4f}, media {statistics.mean(rs):.4f}, "
                 f"óptimo exacto en {sum(r > 1 - 1e-9 for r in rs)}/{len(rs)}")
    L.append("")
    L.append(f"Tiempo total de los experimentos: {time.perf_counter() - t0:.1f} s")
    texto = "\n".join(L)
    (DIR_CSV / "resumen.txt").write_text(texto + "\n", encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()