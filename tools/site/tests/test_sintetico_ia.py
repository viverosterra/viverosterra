"""Respuestas de IA sobre pasto sintético (2026-12-03): las páginas dicen quién vende e instala, usan también el nombre «pasto
artificial» y contestan lo que pregunta el resumen de Google (material o instalado, tamaño y uso), con los precios de siempre."""
import html as html_mod
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pasto"))

import data  # noqa: E402
import datos  # noqa: E402
import generar  # noqa: E402
import paridad  # noqa: E402

SINTETICO = sorted({r for r, *_ in generar.PAGINAS if r.startswith("/pasto-sintetico")})
TAMPICO = "/pasto-sintetico-tampico"


def main_de(ruta):
    return re.search(r"<main.*?</main>", paridad.archivo(ruta).read_text(encoding="utf-8"), re.S).group(0)


def texto(ruta):
    return re.sub(r"\s+", " ", html_mod.unescape(re.sub(r"<[^>]+>", " ", main_de(ruta))))


def grafo(ruta):
    html = paridad.archivo(ruta).read_text(encoding="utf-8")
    return json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S).group(1))["@graph"]


class SinteticoIaTest(unittest.TestCase):
    def test_tampico_abre_diciendo_quien_que_y_donde(self):
        respuesta = re.search(r"data-vt-respuesta>(.*?)</p>", main_de(TAMPICO), re.S).group(1)
        self.assertTrue(respuesta.startswith("Viveros Terra vende e instala pasto sintético (pasto artificial) en Tampico, "
                                             "Ciudad Madero y Altamira"), respuesta)

    def test_tiendas_fichas_y_ciudades_nombran_al_negocio_y_el_otro_nombre(self):
        guias = {f"/pasto-sintetico/{g}" for g in ("cuantos-rollos", "ancho-del-rollo", "vs-natural", "perros")}
        for ruta in SINTETICO:
            if ruta in guias:
                continue
            with self.subTest(ruta=ruta):
                t = texto(ruta)
                self.assertIn("Viveros Terra", t)
                self.assertRegex(t, r"pasto (?:sintético o )?artificial")
                # Se dice, no se repite: el exceso de palabras clave resta.
                self.assertLessEqual(len(re.findall("artificial", t)), 5)

    def test_tampico_contesta_uso_tamano_y_material_o_instalado(self):
        t = texto(TAMPICO)
        inst_min, inst_max = datos.PRECIOS["sintetico_instalado_m2"]
        for m2 in (20, 50, 100):
            self.assertIn(f"${round(m2 * inst_min):,} a ${round(m2 * inst_max):,}", t)
            nivel = "rollo" if m2 >= data.ROLLO_M2 else "t2"
            p = [m[nivel] for m in data.MODELOS]
            self.assertIn(f"${m2 * min(p):,} a ${m2 * max(p):,}", t)
        self.assertIn("No incluye sobrante para cortes, envío local ni preparación del terreno", t)

    def test_tampico_lleva_el_otro_nombre_en_los_datos_y_el_domicilio_a_la_vista(self):
        nodos = grafo(TAMPICO)
        negocio = [n for n in nodos if n.get("@id", "").endswith("/#negocio")]
        self.assertEqual(len(negocio), 1)
        self.assertIn(datos.CALLE, texto(TAMPICO))
        otros = [n["alternateName"] for n in nodos if n.get("@type") in ("Service", "Product")]
        self.assertEqual(len(otros), 2)
        self.assertTrue(all("artificial" in x for x in otros))

    def test_los_metros_instalados_de_sintetico_son_los_de_sintetico(self):
        """Dueño (2026-12-03): los +500,000 m² son solo de pasto natural; de sintético, unos 10,000 m² residenciales."""
        self.assertNotIn(datos.M2_INSTALADOS, texto(TAMPICO))
        self.assertIn("Unos 10,000 m²", texto(TAMPICO))
        self.assertIn(f"{datos.M2_SINTETICO} de pasto sintético instalados en casas", texto(TAMPICO))

    def test_fichas_y_guias_de_instalacion_enlazan_a_tampico(self):
        rutas = [f"/pasto-sintetico/{m['slug']}" for m in data.MODELOS]
        for ruta in rutas + ["/pasto-sintetico/perros", "/pasto-sintetico/azotea", "/pasto-sintetico/alberca", "/vivero-tampico"]:
            with self.subTest(ruta=ruta):
                self.assertIn(f'href="{TAMPICO}"', main_de(ruta))


if __name__ == "__main__":
    unittest.main()
