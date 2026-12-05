"""Pruebas de la Variante 2: T rondas con fallas y políticas de gasto."""
import math
import random
import unittest
from pathlib import Path

from solucion import entrada, rondas
from solucion.variantes import fallas

RAIZ = Path(__file__).resolve().parent.parent


class TestVarianteFallas(unittest.TestCase):

    def setUp(self):
        self.inst = entrada.cargar(RAIZ / "casos" / "entrada_G2_red_15_nodos.json")

    def test_q_cero_concentrada_reproduce_la_solucion_base(self):
        i = self.inst
        sin_fallas = fallas.muestrear_fallas(i.N, i.T, 0.0, 1)
        r = fallas.simular(i.coef, i.p, i.tope, i.k, i.B, i.T, sin_fallas, "concentrada")
        base = rondas.ejecutar(i, verificar=False, repeticiones=1)
        self.assertAlmostEqual(r["utilidad_reparto_total"], base["utilidad_reparto_total"], places=9)
        self.assertAlmostEqual(r["utilidad_conjunta_total"], base["utilidad_conjunta_total"], places=9)

    def test_q_cero_valores_del_informe(self):
        # Informe, Sec 8.2.5: concentrada 262,7387 y uniforme 265,0330.
        i = self.inst
        sin_fallas = fallas.muestrear_fallas(i.N, i.T, 0.0, 1)
        c = fallas.simular(i.coef, i.p, i.tope, i.k, i.B, i.T, sin_fallas, "concentrada")
        u = fallas.simular(i.coef, i.p, i.tope, i.k, i.B, i.T, sin_fallas, "uniforme")
        self.assertAlmostEqual(c["utilidad_reparto_total"], 262.7387, places=4)
        self.assertAlmostEqual(u["utilidad_reparto_total"], 265.0330, places=4)

    def test_restricciones_en_simulaciones_aleatorias(self):
        i = self.inst
        rng = random.Random(5)
        for s in range(60):
            q = rng.choice([0.1, 0.3, 0.6])
            fallo = fallas.muestrear_fallas(i.N, i.T, q, s)
            for pol in fallas.POLITICAS:
                r = fallas.simular(i.coef, i.p, i.tope, i.k, i.B, i.T, fallo, pol)
                self.assertTrue(r["topes_respetados"])
                for t, ronda in enumerate(r["rondas"]):
                    self.assertTrue(set(ronda["S"]).isdisjoint(ronda["fallaron"]))
                    self.assertLessEqual(len(ronda["S"]), i.k)
                    self.assertLessEqual(ronda["presupuesto_usado"], i.B)
                    if pol == "uniforme":
                        for idx, nodo in enumerate(ronda["S"]):
                            self.assertLessEqual(ronda["x"][idx], math.ceil(i.tope[nodo] / i.T))

    def test_q_uno_nadie_participa(self):
        i = self.inst
        fallo = fallas.muestrear_fallas(i.N, i.T, 1.0, 3)
        r = fallas.simular(i.coef, i.p, i.tope, i.k, i.B, i.T, fallo, "uniforme")
        self.assertEqual(r["utilidad_reparto_total"], 0.0)
        self.assertEqual(r["presupuesto_usado_total"], 0)

    def test_numeros_aleatorios_comunes(self):
        filas = fallas.comparar_politicas(self.inst, 0.3, [7])
        self.assertEqual({f["politica"] for f in filas}, set(fallas.POLITICAS))
        self.assertEqual(fallas.muestrear_fallas(15, 3, 0.3, 7), fallas.muestrear_fallas(15, 3, 0.3, 7))


if __name__ == "__main__":
    unittest.main()