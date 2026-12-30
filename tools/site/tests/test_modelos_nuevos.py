"""Milán 20 y Dubái 40 (dueño, 2026-12-29): datos de su ficha técnica, fotos sin marca ajena y conteo de modelos al día."""
import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ.parent / "pasto"))

import data  # noqa: E402

PUBLIC = RAIZ.parents[1] / "public"
GAL = PUBLIC / "img/pasto-sintetico/galeria"
FICHAS = {"milan-20": (20, 1650, 8, "600 g/m²", "16,800 ± 100", "16 ± 1", "6", "Látex, 900 g/m²"),
          "dubai-40": (40, 1755, 8, "800 g/m²", "13,650 ± 100", "13 ± 1", "6 + 8", "Látex, 825 g/m²")}
EXTENSIONES = {".html", ".xml", ".txt", ".js", ".json", ".css", ".md"}


class ModelosNuevosTest(unittest.TestCase):
    def test_datos_de_la_ficha_tecnica(self):
        for slug, (mm, peso, garantia, fibra, puntadas, diez, hilos, latex) in FICHAS.items():
            m = data.BY_SLUG[slug]
            filas = {e: v for _t, grupo in m["specs"] for e, _n, v in grupo}
            with self.subTest(slug):
                self.assertEqual((m["mm"], m["peso_num"], m["garantia"]), (mm, peso, garantia))
                self.assertEqual((filas["Peso de la fibra"], filas["Puntadas por m²"], filas["Puntadas por 10 cm"],
                                  filas["Hilos por mechón"], filas["Capa 2"]), (fibra, puntadas, diez, hilos, latex))

    def test_catalogo_ordenado_por_altura_y_numerado(self):
        self.assertEqual([m["n"] for m in data.MODELOS], list(range(1, len(data.MODELOS) + 1)))
        alturas = [m["mm"] for m in data.MODELOS]
        self.assertEqual(alturas, sorted(alturas))

    def test_fotos_publicadas(self):
        for slug in FICHAS:
            for idx, _tipo, _pie in data.BY_SLUG[slug]["gallery"]:
                for sufijo in ("", "-sm", "-mini"):
                    self.assertTrue((GAL / f"{slug}-{idx}{sufijo}.webp").is_file(), (slug, idx, sufijo))
            self.assertTrue((GAL / f"{slug}-2-240.webp").is_file())
            self.assertTrue((PUBLIC / f"img/pasto-sintetico/{slug}.jpg").is_file())

    def test_sin_conteo_viejo_ni_proveedor(self):
        for p in PUBLIC.rglob("*"):
            if p.suffix not in EXTENSIONES or "tests" in p.parts or not p.is_file():
                continue
            texto = p.read_text(encoding="utf-8", errors="ignore")
            with self.subTest(str(p.relative_to(PUBLIC))):
                self.assertNotRegex(texto, r"(?<!otros )\b9 modelos\b|10 a 35 mm|\d\d(/| de )09\b(?=[^/\d-])")
                self.assertIsNone(re.search(r"pasto\s?plus", texto, re.I))


if __name__ == "__main__":
    unittest.main()
