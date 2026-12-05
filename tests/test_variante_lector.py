"""Pruebas del lector de casos de variantes (casos/variantes/*.json)."""
import copy
import json
import unittest
from pathlib import Path

from solucion.variantes import lector

RAIZ = Path(__file__).resolve().parent.parent
CARPETA = RAIZ / "casos" / "variantes"


class TestLector(unittest.TestCase):

    def test_casos_de_la_profesora(self):
        (c1,) = lector.cargar(CARPETA / "variante_1.json")
        self.assertIsInstance(c1, lector.CasoCostos)
        self.assertEqual((c1.N, c1.W), (10, 12))
        self.assertEqual(c1.costos[0], 2)
        self.assertEqual(c1.conjuntos[0], {"e1", "e2", "e3"})

        (c2,) = lector.cargar(CARPETA / "variante_2.json")
        self.assertIsInstance(c2, lector.CasoFallas)
        self.assertEqual((c2.N, c2.T, c2.k, c2.B), (10, 3, 4, 15))
        self.assertEqual(c2.fallas[0], {8, 9})                 # N09 y N10 fallan en la ronda 1
        self.assertEqual(c2.tablas[4], [0, 27, 49, 64])
        self.assertTrue(c2.tablas_crecientes_y_concavas)

        aditivo, competencia = lector.cargar(CARPETA / "variante_3.json")
        self.assertEqual((aditivo.tipo, aditivo.B, aditivo.gamma), ("aditivo", 8, 1.0))
        self.assertEqual(aditivo.h, [0, 3, 5, 6])
        self.assertEqual(aditivo.num_aristas, 14)
        self.assertEqual(aditivo.vecinos[0], [1, 2])           # N01 – N02, N01 – N03
        self.assertEqual((competencia.tipo, competencia.B), ("competencia", 2))
        self.assertIsNone(competencia.h)

    def test_concavidad(self):
        self.assertTrue(lector.es_concava([0, 27, 49, 64]))
        self.assertFalse(lector.es_concava([0, 1, 3, 6]))
        self.assertTrue(lector.es_creciente([0, 3, 5, 6]))
        self.assertEqual(lector.ganancia_tabla([0, 27, 49, 64], 1), 22)

    def test_errores(self):
        base = json.loads((CARPETA / "variante_2.json").read_text(encoding="utf-8"))
        casos = []
        d = copy.deepcopy(base); d["nodos"][0]["utilidad"] = [0, 1, 2]
        casos.append((d, "presupuesto_total_nodo + 1"))
        d = copy.deepcopy(base); d["fallas"]["por_ronda"] = [["N01"]]
        casos.append((d, "una lista por ronda"))
        d = copy.deepcopy(base); d["fallas"]["por_ronda"][0] = ["N99"]
        casos.append((d, "nodos inexistentes"))
        d = copy.deepcopy(base); d["parametros"]["variante"] = "otra"
        casos.append((d, "variante desconocida"))
        d = copy.deepcopy(base); d["nodos"][1]["id"] = "N01"
        casos.append((d, "repetidos"))
        g = json.loads((CARPETA / "variante_3.json").read_text(encoding="utf-8"))
        d = copy.deepcopy(g); d["aditivo"]["grafo"].append({"u": "N01", "v": "N77"})
        casos.append((d, "nodo inexistente"))
        d = copy.deepcopy(g); d["aditivo"]["h"] = [0, 1]
        casos.append((d, "'h' debe tener"))
        for datos, mensaje in casos:
            with self.subTest(mensaje=mensaje):
                with self.assertRaises(lector.ErrorCaso) as ctx:
                    lector.desde_diccionario(datos, "prueba")
                self.assertIn(mensaje, str(ctx.exception))

    def test_fallas_aleatorias(self):
        d = json.loads((CARPETA / "variante_2.json").read_text(encoding="utf-8"))
        d["fallas"] = {"modo": "aleatorias", "q": 0.2, "semilla": 7}
        (c,) = lector.desde_diccionario(d, "prueba")
        self.assertIsNone(c.fallas)
        self.assertEqual((c.q, c.semilla), (0.2, 7))


if __name__ == "__main__":
    unittest.main()