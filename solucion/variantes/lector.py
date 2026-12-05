"""
lector.py — Lectura y validación de los archivos de casos de las variantes
(formato de los casos enviados por la profesora: casos/variantes/*.json).

Es el ÚNICO módulo que conoce ese formato (igual que entrada.py en la base).
El campo parametros.variante indica el tipo de caso:
  costos_participacion  -> CasoCostos   (Variante 1)
  rondas_con_fallas     -> CasoFallas   (Variante 2)
  grafo_aditivo         -> CasoGrafo    (Variante 3, caso aditivo)
  grafo_competencia     -> CasoGrafo    (Variante 3, caso de competencia)
Un archivo puede traer un caso (con "parametros" en la raíz) o varios
(secciones con su propio "parametros", como variante_3.json).

Utilidades dadas como TABLA: "utilidad": [u(0), u(1), ..., u(c_i)], con
c_i = presupuesto_total_nodo. La ganancia marginal de la unidad x+1 es
u(x+1) - u(x). Se valida que la tabla tenga c_i + 1 valores; además se
registra si es creciente y cóncava (hipótesis del Teorema del voraz), para
que la verificación lo reporte en vez de suponerlo.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

VARIANTES = ("costos_participacion", "rondas_con_fallas", "grafo_aditivo", "grafo_competencia")


class ErrorCaso(ValueError):
    """Archivo de variante mal formado (mensaje en español con la ubicación del error)."""


# Utilidades en tabla
def es_creciente(t: list[float]) -> bool:
    return all(t[x + 1] >= t[x] for x in range(len(t) - 1))


def es_concava(t: list[float]) -> bool:
    d = [t[x + 1] - t[x] for x in range(len(t) - 1)]
    return all(d[x + 1] <= d[x] for x in range(len(d) - 1))


def ganancia_tabla(t: list[float], x: int) -> float:
    """Ganancia marginal de la unidad x+1: u(x+1) - u(x)."""
    return t[x + 1] - t[x]


@dataclass
class CasoCostos:
    nombre: str
    ids: list[str]
    costos: list[int]
    W: int
    conjuntos: list[set]

    @property
    def N(self) -> int:
        return len(self.ids)


@dataclass
class CasoFallas:
    nombre: str
    ids: list[str]
    T: int
    k: int
    B: int
    topes: list[int]
    tablas: list[list[float]]
    conjuntos: list[set]
    fallas: list[set[int]] | None      # fallas fijadas: índices que fallan en cada ronda
    q: float | None = None             # o bien fallas aleatorias con probabilidad q
    semilla: int | None = None
    tablas_crecientes_y_concavas: bool = True

    @property
    def N(self) -> int:
        return len(self.ids)


@dataclass
class CasoGrafo:
    nombre: str
    tipo: str                          # "aditivo" | "competencia"
    ids: list[str]
    B: int
    gamma: float
    topes: list[int]
    tablas: list[list[float]]
    vecinos: list[list[int]]
    h: list[float] | None = None       # solo en el caso aditivo
    tablas_crecientes_y_concavas: bool = True
    h_creciente_y_concava: bool | None = None

    @property
    def N(self) -> int:
        return len(self.ids)

    @property
    def num_aristas(self) -> int:
        return sum(len(v) for v in self.vecinos) // 2


def _num(d: dict, clave: str, donde: str, tipo=int, minimo=0):
    if clave not in d:
        raise ErrorCaso(f"{donde}: falta el campo '{clave}'.")
    v = d[clave]
    if isinstance(v, bool) or not isinstance(v, (int, float)) or (tipo is int and int(v) != v):
        raise ErrorCaso(f"{donde}: '{clave}' debe ser {'un entero' if tipo is int else 'un número'}.")
    if v < minimo:
        raise ErrorCaso(f"{donde}: '{clave}' debe ser >= {minimo}.")
    return tipo(v)


def _nodos(sec: dict, donde: str) -> tuple[list[str], list[dict]]:
    nodos = sec.get("nodos")
    if not isinstance(nodos, list) or not nodos:
        raise ErrorCaso(f"{donde}: 'nodos' debe ser una lista no vacía.")
    ids = []
    for i, n in enumerate(nodos):
        if not isinstance(n, dict) or "id" not in n:
            raise ErrorCaso(f"{donde}: el nodo en la posición {i} no tiene 'id'.")
        ids.append(str(n["id"]))
    if len(set(ids)) != len(ids):
        raise ErrorCaso(f"{donde}: hay identificadores de nodo repetidos.")
    declarado = sec.get("parametros", {}).get("numero_nodos")
    if declarado is not None and declarado != len(ids):
        raise ErrorCaso(f"{donde}: numero_nodos = {declarado} pero hay {len(ids)} nodos.")
    return ids, nodos


def _tabla(n: dict, donde: str) -> tuple[int, list[float]]:
    c = _num(n, "presupuesto_total_nodo", donde)
    t = n.get("utilidad")
    if not isinstance(t, list) or len(t) != c + 1:
        raise ErrorCaso(f"{donde}: 'utilidad' debe tener presupuesto_total_nodo + 1 = {c + 1} valores.")
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in t):
        raise ErrorCaso(f"{donde}: 'utilidad' solo puede contener números.")
    return c, [float(v) for v in t]


def _conjunto(n: dict, donde: str) -> set:
    cub = n.get("cubre")
    if not isinstance(cub, list):
        raise ErrorCaso(f"{donde}: falta la lista 'cubre'.")
    return set(map(str, cub))


def _grafo(sec: dict, ids: list[str], donde: str) -> list[list[int]]:
    pos = {v: i for i, v in enumerate(ids)}
    vec = [set() for _ in ids]
    for e, ar in enumerate(sec.get("grafo", [])):
        u, v = str(ar.get("u")), str(ar.get("v"))
        if u not in pos or v not in pos:
            raise ErrorCaso(f"{donde}: la arista {e} usa un nodo inexistente ({u}, {v}).")
        if u == v:
            raise ErrorCaso(f"{donde}: la arista {e} es un lazo ({u}, {u}).")
        vec[pos[u]].add(pos[v])                    # grafo no dirigido
        vec[pos[v]].add(pos[u])
    return [sorted(s) for s in vec]


def _caso_costos(nombre, sec):
    donde = f"{nombre}"
    ids, nodos = _nodos(sec, donde)
    W = _num(sec["parametros"], "presupuesto_participacion_W", donde)
    costos = [_num(n, "costo_participacion", f"{donde}, nodo {n['id']}") for n in nodos]
    conj = [_conjunto(n, f"{donde}, nodo {n['id']}") for n in nodos]
    return CasoCostos(nombre, ids, costos, W, conj)


def _caso_fallas(nombre, sec):
    donde = f"{nombre}"
    par = sec["parametros"]
    ids, nodos = _nodos(sec, donde)
    T = _num(par, "numero_rondas", donde, minimo=1)
    k = _num(par, "cupo_participantes_por_ronda_k", donde)
    B = _num(par, "presupuesto_ruido_B", donde)
    topes, tablas = zip(*[_tabla(n, f"{donde}, nodo {n['id']}") for n in nodos])
    conj = [_conjunto(n, f"{donde}, nodo {n['id']}") for n in nodos]
    fal = sec.get("fallas", {"modo": "ninguna"})
    pos = {v: i for i, v in enumerate(ids)}
    fallas = q = semilla = None
    modo = fal.get("modo")
    if modo == "fijadas":
        por_ronda = fal.get("por_ronda")
        if not isinstance(por_ronda, list) or len(por_ronda) != T:
            raise ErrorCaso(f"{donde}: 'fallas.por_ronda' debe tener una lista por ronda ({T}).")
        fallas = []
        for t, lista in enumerate(por_ronda):
            desconocidos = [v for v in lista if str(v) not in pos]
            if desconocidos:
                raise ErrorCaso(f"{donde}: en la ronda {t + 1} fallan nodos inexistentes: {desconocidos}.")
            fallas.append({pos[str(v)] for v in lista})
    elif modo == "aleatorias":
        q = _num(fal, "q", donde, tipo=float)
        if q > 1:
            raise ErrorCaso(f"{donde}: 'q' debe estar entre 0 y 1.")
        semilla = _num(fal, "semilla", donde) if "semilla" in fal else 2026
    elif modo in (None, "ninguna"):
        fallas = [set() for _ in range(T)]
    else:
        raise ErrorCaso(f"{donde}: modo de fallas desconocido '{modo}' (use fijadas, aleatorias o ninguna).")
    ok = all(es_creciente(t) and es_concava(t) for t in tablas)
    return CasoFallas(nombre, ids, T, k, B, list(topes), list(tablas), conj, fallas, q, semilla, ok)

def _caso_grafo(nombre, sec, tipo):
    donde = f"{nombre}"
    par = sec["parametros"]
    ids, nodos = _nodos(sec, donde)
    B = _num(par, "presupuesto_ruido_B", donde, minimo=1 if tipo == "competencia" else 0)
    gamma = _num(par, "gamma", donde, tipo=float)
    topes, tablas = zip(*[_tabla(n, f"{donde}, nodo {n['id']}") for n in nodos])
    vec = _grafo(sec, ids, donde)
    h = h_ok = None
    if tipo == "aditivo":
        h = sec.get("h")
        if not isinstance(h, list) or len(h) < max(topes) + 1:
            raise ErrorCaso(f"{donde}: 'h' debe tener al menos {max(topes) + 1} valores (h(0)..h(max c_i)).")
        h = [float(v) for v in h]
        h_ok = es_creciente(h) and es_concava(h)
    ok = all(es_creciente(t) and es_concava(t) for t in tablas)
    return CasoGrafo(nombre, tipo, ids, B, gamma, list(topes), list(tablas), vec, h, ok, h_ok)

def desde_diccionario(datos: dict, nombre: str) -> list:
    """Convierte el contenido de un archivo en una lista de casos (uno por sección)."""
    if not isinstance(datos, dict):
        raise ErrorCaso(f"{nombre}: el archivo debe contener un objeto JSON.")
    if "parametros" in datos:
        secciones = [(nombre, datos)]
    else:
        secciones = [(f"{nombre}_{clave}", sec) for clave, sec in datos.items()
                     if isinstance(sec, dict) and "parametros" in sec]
    if not secciones:
        raise ErrorCaso(f"{nombre}: no se encontró ninguna sección con 'parametros'.")
    casos = []
    for nom, sec in secciones:
        var = sec["parametros"].get("variante")
        if var == "costos_participacion":
            casos.append(_caso_costos(nom, sec))
        elif var == "rondas_con_fallas":
            casos.append(_caso_fallas(nom, sec))
        elif var == "grafo_aditivo":
            casos.append(_caso_grafo(nom, sec, "aditivo"))
        elif var == "grafo_competencia":
            casos.append(_caso_grafo(nom, sec, "competencia"))
        else:
            raise ErrorCaso(f"{nom}: variante desconocida '{var}' (se esperaba una de {', '.join(VARIANTES)}).")
    return casos

def cargar(ruta) -> list:
    """Lee un archivo de variante y devuelve la lista de casos que contiene."""
    ruta = Path(ruta)
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErrorCaso(f"{ruta.name}: JSON inválido ({e}).") from e
    nombre = datos.get("caso", ruta.stem) if isinstance(datos, dict) else ruta.stem
    return desde_diccionario(datos, str(nombre))