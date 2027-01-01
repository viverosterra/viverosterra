"""Saludo de Año Nuevo 2027 (public/js/vt-saludo.js). Temporal: borrar junto con el saludo después del 6 de enero de 2027."""
import unittest

import paginas
import servidor

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ENERO_2 = "2027-01-02T18:00:00Z"


class SaludoArchivosTest(unittest.TestCase):
    def test_solo_en_la_portada(self):
        con = [p.relative_to(paginas.PUBLIC).as_posix() for p in paginas.PUBLIC.rglob("*.html")
               if "vt-saludo.js" in p.read_text(encoding="utf-8")]
        self.assertEqual(con, ["index.html"])


@unittest.skipIf(sync_playwright is None, "Playwright no está instalado")
class SaludoNavegadorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base, cls.servidor = servidor.iniciar(saludo=True)
        cls.pw = sync_playwright().start()
        cls.navegador = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.navegador.close()
        cls.pw.stop()
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def abrir(self, fecha=ENERO_2, ruta="/", ancho=390, alto=844, antes=None, **opciones):
        contexto = self.navegador.new_context(viewport={"width": ancho, "height": alto}, **opciones)
        self.addCleanup(contexto.close)
        base = self.base
        contexto.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
        page = contexto.new_page()
        self.errores = []
        page.on("pageerror", lambda e: self.errores.append(str(e)))
        # Solo cambia la fecha; los relojes y las animaciones corren de verdad.
        page.add_init_script(f"{{const d=Date.parse('{fecha}')-Date.now(),n=Date.now.bind(Date);Date.now=()=>n()+d;}}")
        page.goto(base + ruta, wait_until="load")
        if antes:
            antes(page)
        return page

    def sale(self, page):
        try:
            page.wait_for_selector(".vt-an", state="attached", timeout=2500)
            return True
        except Exception:
            return False

    def test_fechas_y_visitas_que_no_lo_ven(self):
        for nombre, fecha, ruta, esperado in (
                ("30 dic 23:59", "2026-12-31T05:59:00Z", "/", False), ("6 ene 23:58", "2027-01-07T05:58:00Z", "/", True),
                ("7 ene 00:01", "2027-01-07T06:01:00Z", "/", False), ("anuncio", ENERO_2, "/?gclid=x", False),
                ("con ancla", ENERO_2, "/#precios", False)):
            with self.subTest(nombre):
                self.assertEqual(self.sale(self.abrir(fecha, ruta)), esperado)

    def test_sale_una_vez_se_quita_solo_y_no_deja_nada(self):
        page = self.abrir()
        self.assertTrue(self.sale(page))
        self.assertEqual(page.locator(".vt-an [role=status]").inner_text().split(), "Feliz Año 2027 Los mejores deseos de Viveros Terra".split())
        page.wait_for_selector(".vt-an", state="detached", timeout=9000)
        self.assertNotIn("vt-an", page.evaluate("document.head.innerHTML"))
        page.reload(wait_until="load")
        self.assertFalse(self.sale(page))
        self.assertEqual(self.errores, [])

    def test_no_interrumpe_a_quien_ya_usa_la_pagina(self):
        self.assertFalse(self.sale(self.abrir(antes=lambda p: p.keyboard.press("Tab"))))

    def test_se_quita_con_un_gesto_sin_abrir_lo_de_abajo(self):
        gestos = {"toque": lambda p, x, y: p.touchscreen.tap(x, y), "clic": lambda p, x, y: p.mouse.click(x, y),
                  "tecla": lambda p, x, y: p.keyboard.press("Tab"), "rueda": lambda p, x, y: p.mouse.wheel(0, 200)}
        for nombre, gesto in gestos.items():
            with self.subTest(nombre):
                page = self.abrir(has_touch=True)
                page.evaluate("window.__c=0;document.addEventListener('click',e=>{if(e.target.closest('a')){window.__c++;e.preventDefault()}},true)")
                caja = page.locator(".vt-ini-port .vt-ini-btn").bounding_box()
                self.assertTrue(self.sale(page))
                page.wait_for_timeout(600)
                gesto(page, caja["x"] + caja["width"] / 2, caja["y"] + caja["height"] / 2)
                page.wait_for_selector(".vt-an", state="detached", timeout=1900)
                self.assertEqual(page.evaluate("window.__c"), 0)

    def test_movimiento_reducido_sin_rollo(self):
        page = self.abrir(reduced_motion="reduce")
        self.assertTrue(self.sale(page))
        self.assertEqual(page.evaluate("getComputedStyle(document.querySelector('.vt-an__rollo')).display"), "none")
        page.wait_for_selector(".vt-an", state="detached", timeout=5000)

    def test_el_texto_cabe_en_todos_los_anchos(self):
        for ancho, alto in ((320, 568), (375, 667), (768, 1024), (844, 390), (1024, 768), (1440, 900), (1920, 1080)):
            with self.subTest(ancho=ancho):
                page = self.abrir(ancho=ancho, alto=alto)
                self.assertTrue(self.sale(page))
                fuera = page.evaluate("""() => Array.from(document.querySelectorAll('.vt-an__t p')).filter((p) => {
                  const r = document.createRange(); r.selectNodeContents(p); const c = p.className === 'vt-an__n' ? p.getBoundingClientRect() : r.getBoundingClientRect();
                  return c.left < 0 || c.right > innerWidth || c.top < 0 || c.bottom > innerHeight; }).map((p) => p.className)""")
                self.assertEqual(fuera, [])


if __name__ == "__main__":
    unittest.main()
