"""
Pruebas con los casos de variantes enviados por la profesora (casos/variantes/)
y con utilidades en tabla generadas al azar.
"""
import random
import unittest
from pathlib import Path

from solucion.variantes import costos, fallas, grafo, lector

RAIZ = Path(__file__).resolve().parent.parent
CARPETA = RAIZ / "casos" / "variantes"


class TestCasosProfesora(unittest.TestCase):

    def test_variante_1_khuller_alcanza_el_optimo(self):
        (caso,) = lector.cargar(CARPETA / "variante_1.json")
        r = costos.ejecutar_caso(caso)
        self.assertTrue(r["todas_cumplen"])
        self.assertEqual(r["f_S (elementos cubiertos)"], 12)
        self.assertLessEqual(r["costo"], 12)
        self.assertEqual(r["optimo"]["f_optimo"], 12)

    def test_variante_2_politicas_y_lecturas(self):
        (caso,) = lector.cargar(CARPETA / "variante_2.json")
        r = fallas.ejecutar_caso(caso)
        self.assertTrue(r["todas_cumplen"])
        esperado = {"concentrada|por_ronda": 389, "uniforme|por_ronda": 260, "adaptativa|por_ronda": 404,
                    "concentrada|acumulada": 389, "uniforme|acumulada": 241, "adaptativa|acumulada": 368}
        for clave, valor in esperado.items():
            self.assertAlmostEqual(r["resultados"][clave]["utilidad_reparto_total"], valor, places=9)
        ronda1 = r["resultados"]["concentrada|por_ronda"]["rondas"][0]
        self.assertEqual(ronda1["seleccion"], ["N01", "N02", "N03", "N04"])   # mayor cobertura, N09 y N10 fallan
        self.assertEqual(ronda1["fallaron"], ["N09", "N10"])

    def test_variante_3_aditivo_optimo(self):
        aditivo, _ = lector.cargar(CARPETA / "variante_3.json")
        r = grafo.ejecutar_caso(aditivo)
        self.assertTrue(r["todas_cumplen"])
        self.assertEqual(r["utilidad_agrupada"], 118)
        self.assertEqual(r["utilidad_forma_original"], 118)
        self.assertTrue(r["voraz_igual_dp"])

    def test_variante_3_competencia_mejor_individual_corrige_al_voraz(self):
        _, comp = lector.cargar(CARPETA / "variante_3.json")
        r = grafo.ejecutar_caso(comp)
        self.assertEqual(r["U_voraz"], 16)                       # 2 unidades a N10
        self.assertEqual(r["reparto_voraz"]["N10"], 2)
        self.assertEqual(r["mejor_individual"], "N09")
        self.assertEqual(r["U_heuristica"], 18)                  # 2 unidades a N09
        self.assertEqual(r["optimo"]["U"], 18)


class TestUtilidadesEnTabla(unittest.TestCase):

    @staticmethod
    def tabla_concava(c, rng):
        difs = sorted((rng.randint(0, 12) for _ in range(c)), reverse=True)
        t = [0]
        for d in difs:
            t.append(t[-1] + d)
        return t

    def test_politica_adaptativa_respeta_presupuesto_total(self):
        rng = random.Random(31)
        for s in range(40):
            n, T = rng.randint(3, 8), rng.randint(1, 4)
            topes = [rng.randint(0, 5) for _ in range(n)]
            tablas = [self.tabla_concava(c, rng) for c in topes]
            conj = [set(rng.sample(range(12), rng.randint(1, 4))) for _ in range(n)]
            fallo = fallas.muestrear_fallas(n, T, 0.3, s)
            from solucion import modelo
            for lectura in fallas.LECTURAS:
                r = fallas.simular_general(n, lambda: modelo.CoberturaConjuntos(conj),
                                           lambda i, x: lector.ganancia_tabla(tablas[i], x),
                                           topes, rng.randint(1, n), rng.randint(0, 10), T, fallo,
                                           "adaptativa", lectura)
                self.assertTrue(all(rec <= c for rec, c in zip(r["recibido_por_nodo"], topes)))

    def test_heuristica_competitiva_con_tablas(self):
        rng = random.Random(32)
        for _ in range(80):
            n = rng.randint(2, 6)
            vec = [[] for _ in range(n)]
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < 0.5:
                        vec[i].append(j)
                        vec[j].append(i)
            topes = [rng.randint(0, 3) for _ in range(n)]
            tablas = [self.tabla_concava(c, rng) for c in topes]
            B = rng.randint(1, 6)
            gamma = rng.choice([0.5, 1.0])
            res = grafo.heuristica_competitiva(tablas, vec, gamma, topes, B)
            _, u_opt, _ = grafo.fuerza_bruta_reparto(
                lambda x: grafo.utilidad_competitiva(x, tablas, vec, gamma, B), topes, B)
            self.assertGreaterEqual(res["U"] + 1e-9, res["U_voraz"])
            self.assertGreaterEqual(res["U"] + 1e-9, res["U_mejor_individual"])
            self.assertLessEqual(res["U"], u_opt + 1e-9)
            self.assertLessEqual(sum(res["x"]), B)

    def test_aditivo_con_tablas_es_optimo(self):
        rng = random.Random(33)
        for _ in range(40):
            n = rng.randint(2, 5)
            vec = [[] for _ in range(n)]
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < 0.5:
                        vec[i].append(j)
                        vec[j].append(i)
            topes = [rng.randint(0, 3) for _ in range(n)]
            tablas = [self.tabla_concava(c, rng) for c in topes]
            h = self.tabla_concava(3, rng)
            B, gamma = rng.randint(0, 7), rng.choice([0.5, 1.0])
            _, u, _ = grafo.reparto_aditivo(tablas, [len(v) for v in vec], gamma, topes, B, h)
            _, u_opt, _ = grafo.fuerza_bruta_reparto(
                lambda x: grafo.utilidad_aditiva(x, tablas, vec, gamma, h), topes, B)
            self.assertAlmostEqual(u, u_opt, places=9)


if __name__ == "__main__":
    unittest.main()