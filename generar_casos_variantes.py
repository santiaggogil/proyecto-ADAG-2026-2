"""
generar_casos_variantes.py — Genera casos sintéticos de las tres variantes en el
MISMO formato que los casos de variantes de la profesora (casos/variantes/),
con semilla fija (reproducible). Sirven para comprobar que la solución corre
con cualquier caso de ese formato y para los experimentos de tiempo.

Uso:
    python generar_casos_variantes.py            # genera los casos propios en casos/variantes/
    python generar_casos_variantes.py --variante costos --N 30 --semilla 5 --salida casos/variantes/x.json

Utilidades: tablas crecientes y cóncavas (ganancias marginales enteras no
crecientes). Cobertura: cada nodo cubre entre 1 y 5 elementos de un universo.
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

RAIZ = Path(__file__).resolve().parent


def tabla_concava(c: int, rng: random.Random, maximo: int = 30) -> list[int]:
    """[u(0), ..., u(c)] con u(0) = 0, creciente y cóncava."""
    difs = sorted((rng.randint(1, maximo) for _ in range(c)), reverse=True)
    t = [0]
    for d in difs:
        t.append(t[-1] + d)
    return t


def _ids(N: int) -> list[str]:
    return [f"N{i:02d}" for i in range(1, N + 1)]


def _cubre(rng: random.Random, universo: int) -> list[str]:
    return [f"e{e}" for e in sorted(rng.sample(range(1, universo + 1), rng.randint(1, min(5, universo))))]


def generar_costos(N: int, semilla: int) -> dict:
    rng = random.Random(semilla)
    universo = max(5, 2 * N)
    nodos = [{"id": i, "costo_participacion": rng.randint(1, 6), "cubre": _cubre(rng, universo)} for i in _ids(N)]
    W = max(1, round(sum(n["costo_participacion"] for n in nodos) * 0.3))
    return {"caso": f"propio_v1_costos_{N}_nodos",
            "parametros": {"numero_nodos": N, "presupuesto_participacion_W": W,
                           "variante": "costos_participacion"},
            "nodos": nodos}


def generar_fallas(N: int, T: int, k: int, B: int, q: float, semilla: int, fijadas: bool) -> dict:
    rng = random.Random(semilla)
    universo = max(5, 2 * N)
    nodos = []
    for i in _ids(N):
        c = rng.randint(1, 4)
        nodos.append({"id": i, "presupuesto_total_nodo": c, "utilidad": tabla_concava(c, rng),
                      "cubre": _cubre(rng, universo)})
    if fijadas:
        ids = _ids(N)
        fallas = {"modo": "fijadas", "por_ronda": [[v for v in ids if rng.random() < q] for _ in range(T)]}
    else:
        fallas = {"modo": "aleatorias", "q": q, "semilla": semilla}
    return {"caso": f"propio_v2_fallas_{N}_nodos",
            "parametros": {"numero_nodos": N, "numero_rondas": T, "cupo_participantes_por_ronda_k": k,
                           "presupuesto_ruido_B": B, "variante": "rondas_con_fallas"},
            "fallas": fallas, "nodos": nodos}


def generar_grafo(N: int, B: int, gamma: float, densidad: float, semilla: int) -> dict:
    """Un archivo con las dos secciones (aditivo y competencia), como variante_3.json."""
    rng = random.Random(semilla)
    ids = _ids(N)
    aristas = [{"u": ids[a], "v": ids[b]} for a in range(N) for b in range(a + 1, N) if rng.random() < densidad]
    nodos = []
    for i in ids:
        c = rng.randint(1, 3)
        nodos.append({"id": i, "presupuesto_total_nodo": c, "utilidad": tabla_concava(c, rng)})
    h = tabla_concava(max(n["presupuesto_total_nodo"] for n in nodos), rng, maximo=6)
    seccion = lambda var, extra: {"parametros": {"numero_nodos": N, "presupuesto_ruido_B": B,
                                                 "gamma": gamma, "variante": var},
                                  **extra, "nodos": nodos, "grafo": aristas}
    return {"caso": f"propio_v3_grafo_{N}_nodos",
            "aditivo": seccion("grafo_aditivo", {"h": h}),
            "competencia": seccion("grafo_competencia", {})}


CASOS_PROPIOS = [
    ("propio_v1_costos_16_nodos.json", lambda: generar_costos(16, 2026)),
    ("propio_v2_fallas_12_nodos.json", lambda: generar_fallas(12, 4, 3, 8, 0.25, 2026, fijadas=False)),
    ("propio_v3_grafo_8_nodos.json", lambda: generar_grafo(8, 5, 0.5, 0.35, 2026)),
]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Genera casos sintéticos de las variantes (formato casos/variantes).")
    ap.add_argument("--variante", choices=["costos", "fallas", "grafo"])
    ap.add_argument("--N", type=int, default=20)
    ap.add_argument("--T", type=int, default=3)
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--B", type=int, default=10)
    ap.add_argument("--q", type=float, default=0.2)
    ap.add_argument("--gamma", type=float, default=0.5)
    ap.add_argument("--densidad", type=float, default=0.3)
    ap.add_argument("--fijadas", action="store_true", help="fallas fijadas en el archivo (variante fallas)")
    ap.add_argument("--semilla", type=int, default=2026)
    ap.add_argument("--salida")
    a = ap.parse_args(argv)
    if a.variante is None:
        carpeta = RAIZ / "casos" / "variantes"
        carpeta.mkdir(parents=True, exist_ok=True)
        for nombre, fabricar in CASOS_PROPIOS:
            (carpeta / nombre).write_text(json.dumps(fabricar(), ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"Generado: casos/variantes/{nombre}")
        return 0
    if a.variante == "costos":
        datos = generar_costos(a.N, a.semilla)
    elif a.variante == "fallas":
        datos = generar_fallas(a.N, a.T, a.k, a.B, a.q, a.semilla, a.fijadas)
    else:
        datos = generar_grafo(a.N, a.B, a.gamma, a.densidad, a.semilla)
    ruta = Path(a.salida) if a.salida else RAIZ / "casos" / "variantes" / f"{datos['caso']}.json"
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generado: {ruta}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())