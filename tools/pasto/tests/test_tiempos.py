"""Tiempos de entrega que lee Google (dueño, 2026-12-30): 3 a 5 días hábiles del pago a la entrega. Las fichas y la lista
de productos dicen lo mismo: preparación más paquetería."""
import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from feed import build_feed

PUBLIC = Path(__file__).resolve().parents[3] / "public"
G = "{http://base.google.com/ns/1.0}"
JSONLD = re.compile(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', re.S)


def tiempos(dato):
    if isinstance(dato, dict):
        if dato.get("@type") == "ShippingDeliveryTime":
            yield dato
        for v in dato.values():
            yield from tiempos(v)
    elif isinstance(dato, list):
        for v in dato:
            yield from tiempos(v)


class TiemposTest(unittest.TestCase):
    def test_las_paginas_dicen_lo_mismo_que_la_lista_de_productos(self):
        item = ET.fromstring(build_feed().encode("utf-8")).find("./channel/item")
        lista = tuple(int(item.find(f"{G}shipping/{G}{k}_time").text)
                      for k in ("min_handling", "max_handling", "min_transit", "max_transit"))
        self.assertEqual((lista[0] + lista[2], lista[1] + lista[3]), (3, 5))
        paginas = 0
        for p in PUBLIC.rglob("*.html"):
            texto = p.read_text(encoding="utf-8")
            if "ShippingDeliveryTime" not in texto:
                continue
            paginas += 1
            for bloque in JSONLD.findall(texto):
                for t in tiempos(json.loads(bloque)):
                    with self.subTest(p.relative_to(PUBLIC).as_posix()):
                        self.assertEqual((t["handlingTime"]["minValue"], t["handlingTime"]["maxValue"],
                                          t["transitTime"]["minValue"], t["transitTime"]["maxValue"]), lista)
        self.assertGreater(paginas, 25)


if __name__ == "__main__":
    unittest.main()
