"""Pruebas de la Variante 3: nodos relacionados mediante un grafo (aditivo y competitivo)."""
import random
import unittest
from pathlib import Path

from solucion import entrada, modelo, reparto
from solucion.variantes import grafo

RAIZ = Path(__file__).resolve().parent.parent


def grafo_aleatorio(n, densidad, rng):
    vec = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < densidad:
                vec[i].append(j)
                vec[j].append(i)
    return vec


class TestCasoAditivo(unittest.TestCase):

    def test_agrupacion_de_terminos(self):
        # Σ_i [u_i(x_i) + γ Σ_{j∈N(i)} h(x_j)]  ==  Σ_j [u_j(x_j) + γ d_j h(x_j)]
        rng = random.Random(21)
        for _ in range(100):
            n = rng.randint(2, 8)
            vec = grafo_aleatorio(n, 0.5, rng)
            coef = [rng.uniform(1, 10) for _ in range(n)]
            x = [rng.randint(0, 6) for _ in range(n)]
            gamma = rng.uniform(0, 1)
            agrupada = sum(modelo.utilidad_nodo(coef[j], x[j]) + gamma * len(vec[j]) * grafo.h(x[j])
                           for j in range(n))
            self.assertAlmostEqual(grafo.utilidad_aditiva(x, coef, vec, gamma), agrupada, places=9)

    def test_voraz_optimo_frente_a_dp_y_fuerza_bruta(self):
        rng = random.Random(22)
        for _ in range(60):
            n = rng.randint(2, 5)
            vec = grafo_aleatorio(n, 0.6, rng)
            coef = [rng.uniform(1, 10) for _ in range(n)]
            topes = [rng.randint(0, 5) for _ in range(n)]
            B = rng.randint(0, 8)
            gamma = rng.uniform(0, 1)
            grados = [len(v) for v in vec]
            x, u, _ = grafo.reparto_aditivo(coef, grados, gamma, topes, B)
            g = lambda i, z: grafo.ganancia_aditiva(coef[i], grados[i], gamma, z)
            v_dp, _ = reparto.dp_exacto(g, topes, B)
            _, u_fb, _ = grafo.fuerza_bruta_reparto(
                lambda y: grafo.utilidad_aditiva(y, coef, vec, gamma), topes, B)
            self.assertAlmostEqual(u, v_dp, places=9)
            self.assertAlmostEqual(u, u_fb, places=9)      # óptimo de la U ORIGINAL (sin agrupar)

    def test_ganancia_aditiva_concava(self):
        for d in (0, 3, 14):
            gs = [grafo.ganancia_aditiva(8.0, d, 0.5, z) for z in range(20)]
            self.assertTrue(all(g >= 0 for g in gs))
            self.assertTrue(all(gs[z + 1] <= gs[z] + 1e-12 for z in range(19)))


class TestCasoCompetitivo(unittest.TestCase):

    def test_contraejemplo_del_informe(self):
        # Camino A–B–C, a = (10, 10, 6), γ = 0.5, B = 3 (informe, Sec 8.3.4)
        coef, vec = [10, 10, 6], [[1], [0, 2], [1]]
        res = grafo.heuristica_competitiva(coef, vec, 0.5, [3, 3, 3], 3)
        self.assertEqual(res["x_voraz"], [1, 1, 1])
        self.assertAlmostEqual(res["U_voraz"], 13.8629, places=4)
        x_opt, u_opt, _ = grafo.fuerza_bruta_reparto(
            lambda x: grafo.utilidad_competitiva(x, coef, vec, 0.5, 3), [3, 3, 3], 3)
        self.assertEqual(x_opt, [2, 0, 1])
        self.assertAlmostEqual(u_opt, 15.1450, places=4)
        self.assertEqual(res["x"], [2, 0, 1])               # la búsqueda local llega al óptimo

    def test_ganancia_neta_y_traslado_locales_son_exactos(self):
        rng = random.Random(23)
        for _ in range(100):
            n = rng.randint(2, 7)
            vec = grafo_aleatorio(n, 0.5, rng)
            coef = [rng.uniform(1, 10) for _ in range(n)]
            B = rng.randint(1, 12)
            gamma = rng.uniform(0, 1)
            x = [rng.randint(0, 3) for _ in range(n)]
            s = [sum(x[j] for j in vec[k]) for k in range(n)]
            U = lambda y: grafo.utilidad_competitiva(y, coef, vec, gamma, B)
            i, j = rng.sample(range(n), 2)
            y = list(x); y[i] += 1
            self.assertAlmostEqual(grafo.ganancia_neta(i, x, s, coef, vec, gamma, B), U(y) - U(x), places=9)
            if x[i] > 0:
                y = list(x); y[i] -= 1; y[j] += 1
                self.assertAlmostEqual(grafo.delta_traslado(i, j, x, s, coef, vec, gamma, B),
                                       U(y) - U(x), places=9)

    def test_heuristica_factible_y_no_peor_que_el_voraz(self):
        rng = random.Random(24)
        for _ in range(60):
            n = rng.randint(2, 5)
            vec = grafo_aleatorio(n, 0.6, rng)
            coef = [rng.uniform(1, 10) for _ in range(n)]
            topes = [rng.randint(0, 5) for _ in range(n)]
            B = rng.randint(1, 8)
            res = grafo.heuristica_competitiva(coef, vec, 0.5, topes, B)
            self.assertLessEqual(sum(res["x"]), B)
            self.assertTrue(all(0 <= xi <= t for xi, t in zip(res["x"], topes)))
            self.assertGreaterEqual(res["U"] + 1e-9, res["U_voraz"])
            _, u_opt, _ = grafo.fuerza_bruta_reparto(
                lambda x: grafo.utilidad_competitiva(x, coef, vec, 0.5, B), topes, B)
            self.assertLessEqual(res["U"], u_opt + 1e-9)


class TestCasoProfesora(unittest.TestCase):

    def test_variante_grafo_en_el_caso(self):
        inst = entrada.cargar(RAIZ / "casos" / "entrada_G2_red_15_nodos.json")
        res = grafo.ejecutar(inst, gamma=0.5)
        self.assertTrue(all(res["restricciones"].values()))
        self.assertTrue(res["aditivo"]["voraz_igual_dp"])
        self.assertAlmostEqual(res["aditivo"]["utilidad_agrupada"],
                               res["aditivo"]["utilidad_forma_original"], places=9)


if __name__ == "__main__":
    unittest.main()