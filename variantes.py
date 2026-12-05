"""
variantes.py — Punto de entrada de las variantes obligatorias (Proyecto-2026B, Sec 3.4).

Uso:
    python variantes.py                                   # casos/variantes/*.json y el caso de 15 nodos
    python variantes.py casos/variantes/variante_1.json   # uno o varios archivos
    python variantes.py casos/entrada_G2_red_15_nodos.json --gamma 0.5 --q 0.2
    python variantes.py --salida prueba                   # escribir en otra carpeta

Formatos que acepta (se detectan solos):
  * casos de variantes (campo parametros.variante, ver solucion/variantes/lector.py):
      costos_participacion -> Variante 1 (Khuller et al., 1999)
      rondas_con_fallas    -> Variante 2 (T rondas con fallas, 3 políticas)
      grafo_aditivo / grafo_competencia -> Variante 3
  * archivos con el formato de la base (solucion/entrada.py): se ejecutan las
    tres variantes sobre ese caso; los parámetros que el archivo no trae se
    indican con --gamma (Variante 3) y --q / --semilla (Variante 2).

Por cada caso escribe en salidas/variantes/:
    resultado_<caso>.json  y  traza_<caso>.md
y además salidas/variantes/tiempos.csv con el tiempo de cada caso (mediana de
--repeticiones ejecuciones del algoritmo, sin la verificación por fuerza bruta).
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from pathlib import Path

from solucion import entrada
from solucion.variantes import costos, fallas, grafo, lector, salida_variantes as sv

RAIZ = Path(__file__).resolve().parent


def _medir(fn, repeticiones: int) -> dict:
    dur = []
    for _ in range(max(1, repeticiones)):
        t0 = time.perf_counter()
        fn()
        dur.append(time.perf_counter() - t0)
    return {"mediana": statistics.median(dur) * 1e3, "minimo": min(dur) * 1e3, "repeticiones": len(dur)}


def _es_formato_variante(ruta: Path) -> bool:
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    if not isinstance(datos, dict):
        return False
    secciones = [datos] + [v for v in datos.values() if isinstance(v, dict)]
    return any(isinstance(s.get("parametros"), dict) and "variante" in s["parametros"] for s in secciones)


def _trabajos_variante(ruta: Path, verificar: bool):
    """(nombre, función sin verificación para medir, función con verificación) por caso del archivo."""
    trabajos = []
    for caso in lector.cargar(ruta):
        if isinstance(caso, lector.CasoCostos):
            trabajos.append((lambda c=caso: costos.ejecutar_caso(c, verificar=False),
                             lambda c=caso: costos.ejecutar_caso(c, verificar=verificar)))
        elif isinstance(caso, lector.CasoFallas):
            trabajos.append((lambda c=caso: fallas.ejecutar_caso(c), lambda c=caso: fallas.ejecutar_caso(c)))
        else:
            trabajos.append((lambda c=caso: grafo.ejecutar_caso(c, verificar=False),
                             lambda c=caso: grafo.ejecutar_caso(c, verificar=verificar)))
    return trabajos


def _trabajos_base(ruta: Path, verificar: bool, gamma: float, q: float, semilla: int):
    inst = entrada.cargar(ruta)

    def v1(ver):
        r = costos.ejecutar_rondas(inst, verificar=ver)
        r["caso"], r["N"] = f"{inst.nombre}_v1", inst.N
        return r

    trabajos = [(lambda: v1(False), lambda: v1(verificar)),
                (lambda: fallas.ejecutar_instancia(inst, q, semilla),
                 lambda: fallas.ejecutar_instancia(inst, q, semilla))]
    for caso in grafo.casos_desde_instancia(inst, gamma):
        trabajos.append((lambda c=caso: grafo.ejecutar_caso(c, verificar=False),
                         lambda c=caso: grafo.ejecutar_caso(c, verificar=verificar)))
    return trabajos


def main(argv=None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(description="Variantes ADAG G2: costos (Khuller), rondas con fallas y grafo.")
    ap.add_argument("entradas", nargs="*",
                    help="archivos JSON (por defecto: casos/variantes/*.json y casos/entrada_G2_red_15_nodos.json)")
    ap.add_argument("--salida", default=str(RAIZ / "salidas" / "variantes"), help="carpeta de resultados")
    ap.add_argument("--sin-verificacion", action="store_true", help="no calcular óptimos por fuerza bruta / DP")
    ap.add_argument("--repeticiones", type=int, default=5, help="repeticiones para medir tiempo")
    ap.add_argument("--gamma", type=float, default=0.5, help="γ de la Variante 3 para archivos de la base")
    ap.add_argument("--q", type=float, default=0.2, help="probabilidad de falla de la Variante 2 para archivos de la base")
    ap.add_argument("--semilla", type=int, default=2026, help="semilla de las fallas para archivos de la base")
    a = ap.parse_args(argv)

    if a.entradas:
        archivos = [Path(x) for x in a.entradas]
    else:
        archivos = sorted((RAIZ / "casos" / "variantes").glob("*.json"))
        base = RAIZ / "casos" / "entrada_G2_red_15_nodos.json"
        if base.exists():
            archivos.append(base)
    if not archivos:
        print("No se encontraron archivos de entrada.")
        return 1
    carpeta = Path(a.salida)
    carpeta.mkdir(parents=True, exist_ok=True)

    resultados, errores = [], 0
    for arch in archivos:
        try:
            if _es_formato_variante(arch):
                trabajos = _trabajos_variante(arch, not a.sin_verificacion)
            else:
                trabajos = _trabajos_base(arch, not a.sin_verificacion, a.gamma, a.q, a.semilla)
        except (lector.ErrorCaso, entrada.ErrorEntrada, OSError, json.JSONDecodeError) as e:
            print(f"[ERROR] {arch}: {e}")
            errores += 1
            continue
        for medir, completo in trabajos:
            tiempo = _medir(medir, a.repeticiones)
            res = completo()
            res["tiempo_ms"] = tiempo
            sv.guardar_json(res, carpeta / f"resultado_{res['caso']}.json")
            (carpeta / f"traza_{res['caso']}.md").write_text(sv.traza_markdown(res), encoding="utf-8")
            print(sv.resumen_consola(res))
            print()
            resultados.append(res)

    if resultados:
        sv.guardar_tiempos(resultados, carpeta / "tiempos.csv")
        print(f"Resultados escritos en: {carpeta}")
    return 1 if errores or not all(r["todas_cumplen"] for r in resultados) else 0


if __name__ == "__main__":
    sys.exit(main())