"""Pruebas del ejecutable variantes.py y del generador de casos de variantes."""
import csv
import json
import tempfile
import unittest
from pathlib import Path

import generar_casos_variantes as gen
import variantes
from solucion.variantes import costos, fallas, grafo, lector

RAIZ = Path(__file__).resolve().parent.parent


class TestEjecutable(unittest.TestCase):

    def test_un_caso_de_variante(self):
        with tempfile.TemporaryDirectory() as d:
            codigo = variantes.main([str(RAIZ / "casos" / "variantes" / "variante_3.json"),
                                     "--salida", d, "--repeticiones", "1"])
            self.assertEqual(codigo, 0)
            nombres = {p.name for p in Path(d).iterdir()}
            for caso in ("variante_3_aditivo", "variante_3_competencia"):
                self.assertIn(f"resultado_{caso}.json", nombres)
                self.assertIn(f"traza_{caso}.md", nombres)
            with (Path(d) / "tiempos.csv").open(encoding="utf-8") as fh:
                filas = list(csv.DictReader(fh))
            self.assertEqual(len(filas), 2)
            self.assertTrue(all(f["todas_cumplen"] == "True" for f in filas))

    def test_archivo_con_formato_de_la_base(self):
        with tempfile.TemporaryDirectory() as d:
            codigo = variantes.main([str(RAIZ / "casos" / "propio_01_pequeno_6_nodos.json"),
                                     "--salida", d, "--repeticiones", "1", "--gamma", "0.3", "--q", "0.1"])
            self.assertEqual(codigo, 0)
            res = json.loads((Path(d) / "resultado_propio_01_pequeno_6_nodos_v3_aditivo.json").read_text(encoding="utf-8"))
            self.assertEqual(res["gamma"], 0.3)
            self.assertTrue(res["voraz_igual_dp"])
            self.assertEqual(len(list(Path(d).glob("resultado_*.json"))), 4)   # V1, V2, V3 aditivo y competencia

    def test_archivo_invalido_devuelve_error(self):
        with tempfile.TemporaryDirectory() as d:
            malo = Path(d) / "malo.json"
            malo.write_text(json.dumps({"parametros": {"variante": "otra"}, "nodos": []}), encoding="utf-8")
            self.assertEqual(variantes.main([str(malo), "--salida", d, "--repeticiones", "1"]), 1)


class TestGenerador(unittest.TestCase):

    def test_reproducible_y_legible(self):
        self.assertEqual(gen.generar_costos(12, 5), gen.generar_costos(12, 5))
        for datos in (gen.generar_costos(12, 5), gen.generar_fallas(9, 3, 3, 6, 0.3, 5, fijadas=True),
                      gen.generar_fallas(9, 3, 3, 6, 0.3, 5, fijadas=False), gen.generar_grafo(7, 4, 0.5, 0.4, 5)):
            casos = lector.desde_diccionario(datos, "generado")
            self.assertTrue(casos)
            for c in casos:
                if hasattr(c, "tablas_crecientes_y_concavas"):
                    self.assertTrue(c.tablas_crecientes_y_concavas)

    def test_casos_generados_cumplen(self):
        for semilla in range(5):
            (c1,) = lector.desde_diccionario(gen.generar_costos(10, semilla), "g")
            self.assertTrue(costos.ejecutar_caso(c1)["todas_cumplen"])
            (c2,) = lector.desde_diccionario(gen.generar_fallas(8, 3, 3, 6, 0.3, semilla, fijadas=True), "g")
            self.assertTrue(fallas.ejecutar_caso(c2)["todas_cumplen"])
            for c3 in lector.desde_diccionario(gen.generar_grafo(6, 4, 0.5, 0.4, semilla), "g"):
                r = grafo.ejecutar_caso(c3)
                self.assertTrue(r["todas_cumplen"])
                if c3.tipo == "competencia":
                    self.assertLessEqual(r["U_heuristica"], r["optimo"]["U"] + 1e-9)


if __name__ == "__main__":
    unittest.main()