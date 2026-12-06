"""Pruebas de la Variante 1: costos de participación (Khuller et al., 1999)."""
import random
import unittest
from pathlib import Path

from solucion import entrada, modelo, seleccion
from solucion.variantes import costos

RAIZ = Path(__file__).resolve().parent.parent


def instancia(N, rng):
    coef = [rng.uniform(1, 10) for _ in range(N)]
    p = [[0.0] * N for _ in range(N)]
    for i in range(N):
        p[i][i] = 1.0
        for j in range(i + 1, N):
            if rng.random() < 0.4:
                p[i][j] = p[j][i] = rng.uniform(0.1, 0.9)
    return coef, p


class TestVarianteCostos(unittest.TestCase):

    def test_respeta_presupuesto_y_cota_khuller(self):
        rng = random.Random(11)
        for _ in range(150):
            N = rng.randint(3, 9)
            coef, p = instancia(N, rng)
            c = [rng.randint(1, 6) for _ in range(N)]
            P = rng.randint(1, 15)
            crear = lambda: modelo.CoberturaProbabilistica(coef, p)
            res = costos.khuller(crear, list(range(N)), c, P)
            self.assertLessEqual(sum(c[v] for v in res["S"]), P)
            self.assertAlmostEqual(res["valor"], modelo.utilidad_conjunta(res["S"], coef, p), places=9)
            _, f_opt, _ = costos.fuerza_bruta_presupuesto(
                lambda S: modelo.utilidad_conjunta(S, coef, p), list(range(N)), c, P)
            self.assertGreaterEqual(res["valor"] + 1e-9, costos.COTA_KHULLER * f_opt)

    def test_el_mejor_individual_rescata_al_voraz_por_razon(self):
        # A: valor 2, costo 1 (razón 2).  B: valor 10, costo 10 (razón 1).  P = 10.
        # El voraz por razón toma A y ya no cabe B (valor 2); el mejor individual es B (valor 10).
        conj = [{1, 2}, set(range(3, 13))]
        crear = lambda: modelo.CoberturaConjuntos(conj)
        res = costos.khuller(crear, [0, 1], [1, 10], 10)
        self.assertEqual(res["valor_voraz_razon"], 2)
        self.assertEqual(res["origen"], "mejor_individual")
        self.assertEqual(res["S"], [1])
        self.assertEqual(res["valor"], 10)

    def test_costos_unitarios_equivale_al_voraz_por_cardinalidad(self):
        rng = random.Random(12)
        for _ in range(50):
            N = rng.randint(3, 10)
            k = rng.randint(1, N - 1)
            coef, p = instancia(N, rng)
            crear = lambda: modelo.CoberturaProbabilistica(coef, p)
            res = costos.khuller(crear, list(range(N)), [1] * N, k)
            S_card, _ = seleccion.voraz(crear(), list(range(N)), k)
            self.assertEqual(res["S"], S_card)

    def test_caso_profesora(self):
        inst = entrada.cargar(RAIZ / "casos" / "entrada_G2_red_15_nodos.json")
        res = costos.ejecutar_rondas(inst)
        self.assertTrue(res["todas_cumplen"])
        for r in res["rondas"]:
            self.assertLessEqual(r["costo"], inst.presupuesto_costos)


if __name__ == "__main__":
    unittest.main()

class TestEnumeracionParcial(unittest.TestCase):

    def test_cota_1_menos_1_sobre_e_y_factibilidad(self):
        rng = random.Random(13)
        for _ in range(120):
            N = rng.randint(3, 9)
            coef, p = instancia(N, rng)
            c = [rng.randint(1, 6) for _ in range(N)]
            P = rng.randint(1, 15)
            crear = lambda: modelo.CoberturaProbabilistica(coef, p)
            res = costos.enumeracion_parcial(crear, list(range(N)), c, P)
            self.assertLessEqual(sum(c[v] for v in res["S"]), P)
            self.assertAlmostEqual(res["valor"], modelo.utilidad_conjunta(res["S"], coef, p), places=9)
            _, f_opt, _ = costos.fuerza_bruta_presupuesto(
                lambda S: modelo.utilidad_conjunta(S, coef, p), list(range(N)), c, P)
            self.assertGreaterEqual(res["valor"] + 1e-9, costos.COTA_ENUMERACION * f_opt)

    def test_optimos_de_hasta_tres_nodos_se_encuentran_exactos(self):
        # Si el óptimo tiene a lo sumo 3 nodos, la enumeración lo revisa directamente.
        rng = random.Random(14)
        for _ in range(60):
            N = rng.randint(3, 8)
            conj = [set(rng.sample(range(15), rng.randint(1, 5))) for _ in range(N)]
            c = [rng.randint(2, 5) for _ in range(N)]
            P = rng.randint(2, 9)                        # a lo sumo 3 nodos caben (costo mínimo 2... hasta 4)
            crear = lambda: modelo.CoberturaConjuntos(conj)
            ev = lambda S: len(set().union(*(conj[i] for i in S))) if S else 0
            S_opt, f_opt, _ = costos.fuerza_bruta_presupuesto(ev, list(range(N)), c, P)
            if len(S_opt) <= 3:
                self.assertEqual(costos.enumeracion_parcial(crear, list(range(N)), c, P)["valor"], f_opt)