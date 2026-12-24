"""terra-inicio.css: hoja propia de la home. Desde el rediseño completo (elegido por el dueño, 2026-12-24) lleva toda la
página: portada, cotizadores, trabajos, opiniones, pasos, preguntas y cierre. Todo bajo .vt-inicio, con sus colores en un
solo bloque de tokens (repinta con ellos el menú y la barra del sitio), sin !important y con presupuesto propio."""
import gzip
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import activos  # noqa: E402
from test_movimiento_css import reglas  # noqa: E402
from test_terra_css import sin_comentarios  # noqa: E402

CSS = Path(__file__).resolve().parents[3] / "public" / "css"
HOJA = CSS / "terra-inicio.css"
ALCANCE = re.compile(r"\.vt-inicio(?![\w-])")


class TerraInicioCssTest(unittest.TestCase):
    def setUp(self):
        self.css = HOJA.read_text(encoding="utf-8")

    def test_todo_selector_bajo_vt_inicio(self):
        ajenos = []
        for contextos, selector, _cuerpo in reglas(self.css):
            if any(c.startswith("@keyframes") for c in contextos):  # sus pasos (from, 40%, to) no son selectores
                continue
            ajenos += [p.strip() for p in re.split(r",(?![^(]*\))", selector) if not ALCANCE.match(p.strip())]
        nombres = re.findall(r"@keyframes ([\w-]+)", self.css)
        self.assertEqual([n for n in nombres if not n.startswith("vt-inicio-")], [], "keyframes con prefijo propio")
        self.assertEqual(ajenos, [])

    def test_colores_solo_en_el_bloque_de_tokens_y_sin_important(self):
        """Rediseño (2026-12-24): los colores de la home viven solo en el bloque .vt-inicio{…} del principio."""
        css = sin_comentarios(self.css)
        tokens = re.search(r"\.vt-inicio\{([^}]*)\}", css)
        resto = css[:tokens.start()] + css[tokens.end():]
        self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|oklch\(", resto), [])
        self.assertNotIn("!important", css)
        self.assertEqual(set(re.findall(r"[{;]\s*(--[\w-]+)\s*:", resto)), {"--vt-ini-m"}, "solo el margen cambia por ancho")

    def test_solo_tokens_definidos(self):
        """Los --vt-* que repinta ya existen en terra.css; los propios llevan --vt-ini- y todos se usan."""
        terra = set(re.findall(r"(--vt-[\w-]+)\s*:", (CSS / "terra.css").read_text(encoding="utf-8")))
        propios = set(re.findall(r"[{;]\s*(--[\w-]+)\s*:", sin_comentarios(self.css)))
        usados = set(re.findall(r"var\((--[\w-]+)", self.css))
        self.assertEqual(sorted(usados - terra - propios), [])
        self.assertEqual(sorted(t for t in propios - terra if not t.startswith("--vt-ini-")), [])
        self.assertEqual(sorted(t for t in propios - terra if t not in usados), [])

    def test_contraste_de_los_colores_propios(self):
        """WCAG AA: 4.5:1 en texto y 3:1 en el borde de los controles."""
        def luz(h):
            canales = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            r, g, b = (x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in canales)
            return .2126 * r + .7152 * g + .0722 * b

        def contraste(a, b):
            alto, bajo = sorted((luz(a), luz(b)), reverse=True)
            return (alto + .05) / (bajo + .05)
        t = dict(re.findall(r"(--[\w-]+)\s*:\s*(#[0-9A-Fa-f]{6})", self.css))
        pares = [(t[f"--vt-{x}"], fondo, 4.5) for x in ("ink", "ink-2", "muted", "field")
                 for fondo in (t["--vt-bone"], t["--vt-bone-2"], t["--vt-field-100"])]
        pares += [("#161A14", "#F2D24B", 4.5), ("#FFFFFF", t["--vt-field"], 4.5), ("#FFFFFF", t["--vt-ini-tierra"], 4.5),
                  (t["--vt-ini-error"], "#FFFFFF", 4.5), (t["--vt-ini-guia"], "#FFFFFF", 4.5),
                  (t["--vt-line-ui"], "#FFFFFF", 3), (t["--vt-ini-estrella"], "#FFFFFF", 3)]
        for a, b, minimo in pares:
            with self.subTest(par=(a, b)):
                self.assertGreaterEqual(contraste(a, b), minimo)

    def test_objetivos_tactiles_y_transiciones_sin_layout(self):
        css = sin_comentarios(self.css)
        self.assertGreaterEqual(css.count("min-height:44px"), 5)
        self.assertGreaterEqual(css.count("min-height:56px"), 3)
        for transicion in re.findall(r"transition:([^;}]+)", css):
            for propiedad in re.findall(r"(?:^|,)\s*([a-z-]+)", transicion):
                self.assertIn(propiedad, ("transform", "background-color", "none"), transicion)

    def test_abierto_ahora_con_punto_y_texto(self):
        """El punto verde es decoración de la clase is-abierto, que terra.js solo pone junto con el texto. Desde la
        Entrega A de experiencia la regla es de todo el sitio (terra.css)."""
        terra = (CSS / "terra.css").read_text(encoding="utf-8")
        self.assertIn(".vt-pagina .is-abierto::before{", terra)
        self.assertIn("background:var(--vt-wa)", terra[terra.index(".vt-pagina .is-abierto::before{"):][:200])

    def test_los_avisos_no_tapan_el_boton_principal_ni_lo_que_se_escribe(self):
        css = sin_comentarios(self.css)
        self.assertIn(".vt-inicio:has(.vt-bar.is-oculta) .vt-trabajo{visibility:hidden}", css)
        self.assertIn(".vt-inicio.vt-ini-escribe .vt-trabajo{visibility:hidden}", css)

    def test_presupuesto(self):
        datos = activos.minificar_css(self.css).encode("utf-8")
        # Rediseño (2026-12-24): la home ya no usa los componentes de terra.css; su hoja lleva toda la página.
        self.assertLess(len(datos), 20 * 1024)
        self.assertLess(len(gzip.compress(datos, mtime=0)), 5 * 1024)


if __name__ == "__main__":
    unittest.main()
