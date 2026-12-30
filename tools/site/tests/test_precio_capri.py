"""Precio de Capri 20 (decisión del dueño, 2026-12-29): $289 / $249 / $219 con IVA. Es el único modelo que cambió; Irlanda 25
tenía los mismos precios y se queda en $279 / $239 / $209."""
import html as html_lib
import json
import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ.parent / "pasto"))

import data  # noqa: E402

PUBLIC = RAIZ.parents[1] / "public"
ESCALONES = {"aruba-10": (189, 159, 139), "toscana-18": (199, 169, 149), "capri-20": (289, 249, 219),
             "irlanda-25": (279, 239, 209), "toscana-28": (279, 229, 199), "viena-30": (339, 279, 249),
             "japones-35": (359, 299, 269), "monaco-35": (399, 339, 299), "bali-35": (399, 339, 299),
             "milan-20": (289, 249, 219), "dubai-40": (339, 279, 249)}  # los dos últimos entran el 2026-12-29
NOMBRES = {m["nombre"]: m["slug"] for m in data.MODELOS}
JSONLD_RE = re.compile(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', re.S)
JSON_RE = re.compile(r'<script type="application/json"[^>]*>(.*?)</script>', re.S)
FILA_RE = re.compile(r"<tr\b.*?</tr>", re.S)
RESPUESTA = "En rollo, el Capri 20 cuesta $219/m² y el Irlanda 25 $209/m²; los dos tienen 8 años de garantía."


def paginas():
    return {p: p.read_text(encoding="utf-8") for p in sorted(PUBLIC.rglob("*.html"))}


def nodos(dato):
    if isinstance(dato, dict):
        yield dato
        for v in dato.values():
            yield from nodos(v)
    elif isinstance(dato, list):
        for v in dato:
            yield from nodos(v)


def slug_de(nodo):
    texto = f"{nodo.get('name', '')} {nodo.get('url', '')} {nodo.get('@id', '')}"
    return next((s for n, s in NOMBRES.items() if n in texto or s in texto), None)


class PrecioCapriTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = paginas()

    def test_catalogo(self):
        self.assertEqual({m["slug"]: (m["t1"], m["t2"], m["rollo"]) for m in data.MODELOS}, ESCALONES)

    def test_json_de_las_paginas(self):
        vistos = 0
        for path, html in self.html.items():
            for bloque in JSON_RE.findall(html):
                for n in nodos(json.loads(bloque)):
                    if n.get("nombre") in NOMBRES and "rollo" in n and "t1" in n:
                        vistos += 1
                        with self.subTest(pagina=str(path.relative_to(PUBLIC)), modelo=n["nombre"]):
                            self.assertEqual((n["t1"], n["t2"], n["rollo"]), ESCALONES[NOMBRES[n["nombre"]]])
        self.assertGreater(vistos, 200)

    def test_jsonld_valido_y_con_el_precio_del_catalogo(self):
        vistos = 0
        for path, html in self.html.items():
            for bloque in JSONLD_RE.findall(html):
                for n in nodos(json.loads(bloque)):
                    if n.get("@type") != "Product" or not (slug := slug_de(n)):
                        continue
                    numeros = {float(o[k]) for o in nodos(n.get("offers", {})) for k in ("price", "lowPrice", "highPrice") if k in o}
                    vistos += bool(numeros)
                    with self.subTest(pagina=str(path.relative_to(PUBLIC)), modelo=slug):
                        self.assertLessEqual(numeros, {float(x) for x in ESCALONES[slug]})
        self.assertGreater(vistos, 20)

    def test_filas_de_tabla(self):
        """La fila de una tabla que nombra a Capri 20 no lleva un precio viejo."""
        vistas = 0
        for path, html in self.html.items():
            for fila in FILA_RE.findall(html):
                if "Capri 20" in fila and "$" in fila and "Irlanda 25" not in fila:
                    vistas += 1
                    with self.subTest(pagina=str(path.relative_to(PUBLIC))):
                        self.assertNotRegex(fila, r"\$(279|239|209)\b")
                        self.assertIn("$219", fila)
        self.assertGreater(vistas, 3)

    def test_ficha_sin_precio_viejo(self):
        """La ficha de Capri 20: título, total del rollo y la pregunta contra Irlanda 25."""
        html = html_lib.unescape((PUBLIC / "pasto-sintetico/capri-20/index.html").read_text(encoding="utf-8"))
        self.assertRegex(html, r"<title>Pasto Sintético Capri 20 mm desde \$219/m²")
        self.assertEqual(html.count(RESPUESTA), 2)  # pregunta visible y FAQPage
        self.assertIn("$10,950", html)
        self.assertNotIn("$10,450", html)
        self.assertNotIn("Los dos cuestan", html)

    def test_llms_y_feed(self):
        llms = (PUBLIC / "llms.txt").read_text(encoding="utf-8")
        self.assertRegex(llms, r"Capri 20\].*desde \$219/m² en rollo")
        self.assertRegex(llms, r"Irlanda 25\].*desde \$209/m² en rollo")
        feed = (PUBLIC / "feed-pasto-sintetico.xml").read_text(encoding="utf-8")
        precios = {i: p for i, p in re.findall(r"<g:id>([^<]+)</g:id>.*?<g:price>([\d.]+) MXN", feed, re.S)}
        self.assertEqual((precios["VT-PST-CAPRI20"], precios["VT-PST-IRLANDA25"]), ("219.00", "209.00"))


if __name__ == "__main__":
    unittest.main()
