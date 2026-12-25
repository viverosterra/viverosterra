"""La home en un navegador real (rediseño completo, 2026-12-24): primera pantalla, cotizadores, barra fija, avisos y
accesibilidad, en celular y en computadora."""
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import datos  # noqa: E402
import servidor  # noqa: E402

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

AXE = Path(__file__).resolve().parents[1] / "vendor" / "axe.min.js"
AXE_PAGINA = """async () => {
  const r = await axe.run(document, { resultTypes: ['violations'] });
  return r.violations.filter((v) => ['serious', 'critical'].includes(v.impact))
    .map((v) => v.id + ': ' + v.nodes.map((n) => n.target.join(' ')).join(', '));
}"""
DESBORDE = "() => document.documentElement.scrollWidth - document.documentElement.clientWidth"
FUERA = """() => Array.from(document.querySelectorAll('main *')).filter((e) => {
  const c = e.getBoundingClientRect();
  return c.width && c.height && !e.closest('svg') && (c.right > document.documentElement.clientWidth + 0.5 || c.left < -0.5);
}).map((e) => e.tagName + '.' + e.className)"""
OCULTA = "document.querySelector('[data-vt-bar]').classList.contains('is-oculta')"
FOCO_TAPADO = """() => {
  const e = document.activeElement;
  if (!e || !e.closest('main')) return '';
  const c = e.getBoundingClientRect();
  const arriba = document.querySelector('header').getBoundingClientRect().bottom;
  const barra = document.querySelector('[data-vt-bar]');
  const abajo = getComputedStyle(barra).visibility === 'hidden' || barra.classList.contains('is-oculta') ? innerHeight : barra.getBoundingClientRect().top;
  return c.bottom <= arriba + 1 || c.top >= abajo - 1 ? e.textContent.trim().slice(0, 40) || e.id : '';
}"""
SERVICIOS = ("natural", "sintetico", "jardin", "plantas", "empresas")


@unittest.skipIf(sync_playwright is None, "Playwright no está instalado")
class InicioNavegadorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base, cls.servidor = servidor.iniciar()
        cls.pw = sync_playwright().start()
        cls.navegador = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.navegador.close()
        cls.pw.stop()
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def abrir(self, ancho=375, alto=812, js=True, movimiento="reduce", reloj=False):
        contexto = self.navegador.new_context(viewport={"width": ancho, "height": alto}, java_script_enabled=js,
                                              reduced_motion=movimiento)
        self.addCleanup(contexto.close)
        base = self.base
        contexto.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
        page = contexto.new_page()
        if reloj:
            page.clock.install()
        page.goto(self.base + "/", wait_until="load")
        return page

    def mensaje(self, enlace):
        return unquote(enlace.get_attribute("href").split("text=", 1)[1])

    def test_precio_titular_y_boton_en_la_primera_pantalla(self):
        for ancho, alto in ((375, 812), (375, 667), (390, 844), (1366, 768), (1440, 900)):
            page = self.abrir(ancho, alto)
            with self.subTest(ancho=ancho, alto=alto):
                for selector in (".vt-ini-precio", "h1", ".vt-ini-port .vt-ini-btn"):
                    caja = page.locator(selector).bounding_box()
                    self.assertLessEqual(caja["y"] + caja["height"], alto, selector)
                self.assertTrue(page.evaluate(f"() => {OCULTA}"), "la barra fija no repite el botón de la portada")

    def test_nada_se_sale_y_axe_con_cada_servicio_abierto(self):
        script = AXE.read_text(encoding="utf-8")
        for ancho in (320, 375, 768, 1024, 1440):
            page = self.abrir(ancho, 812)
            page.add_script_tag(content=script)
            for clave in SERVICIOS:
                page.evaluate("(k) => document.querySelectorAll('[data-servicio]').forEach((d) => { d.open = !!d.querySelector(`[data-cotiza=${k}]`); })", clave)
                with self.subTest(ancho=ancho, servicio=clave):
                    self.assertLessEqual(page.evaluate(DESBORDE), 1)
                    self.assertEqual(page.evaluate(FUERA), [])
                    if ancho in (375, 1440):
                        self.assertEqual(page.evaluate(AXE_PAGINA), [])

    def test_cotiza_pasto_y_presta_la_cotizacion_a_la_barra(self):
        page = self.abrir()
        page.locator("[data-servicio] > summary").first.click()
        caja = page.locator('[data-cotiza="natural"]')
        caja.locator("[data-m]").first.fill("8")
        self.assertEqual(caja.locator('[data-o="monto"]').inner_text(), "—")  # a medias no se enseña un total
        caja.locator("[data-m]").last.fill("6 m")
        self.assertEqual(caja.locator('[data-o="monto"]').inner_text(), "$5,760")
        caja.locator("#vt-natural-colonia").fill("Petrolera")
        boton, barra = caja.locator("[data-ir]"), page.locator("[data-vt-bar] .vt-bar__go")
        self.assertIn("Medidas: 8 × 6 m = 48 m²\nEstimado de la web: desde $5,760 con IVA\nColonia: Petrolera", self.mensaje(boton))
        self.assertTrue(self.mensaje(boton).endswith(datos.FIRMA))
        self.assertEqual(barra.get_attribute("href"), boton.get_attribute("href"))
        self.assertEqual(barra.text_content().strip(), "Mandar mi cotización")
        caja.locator('input[value="solo"]').check(force=True)
        self.assertEqual(caja.locator('[data-o="monto"]').inner_text(), "$4,080")
        self.assertNotIn("con IVA", self.mensaje(boton))
        self.assertTrue(caja.locator("[data-terreno]").is_hidden())
        caja.locator("[data-m]").last.fill("seis")
        self.assertEqual(caja.locator("[data-m]").last.get_attribute("aria-invalid"), "true")
        self.assertIn("solo con números", caja.locator("[data-error]").inner_text())
        self.assertEqual(caja.locator("[data-m]").last.input_value(), "seis", "no se borra lo escrito")

    def test_un_servicio_abierto_y_el_renglon_tocado_no_se_mueve(self):
        page = self.abrir()
        renglones = page.locator("[data-servicio] > summary")
        renglones.nth(0).click()
        renglones.nth(3).scroll_into_view_if_needed()
        antes = renglones.nth(3).bounding_box()["y"]
        renglones.nth(3).click()
        self.assertAlmostEqual(renglones.nth(3).bounding_box()["y"], antes, delta=2)
        self.assertEqual(page.locator("[data-servicio][open]").count(), 1)

    def test_la_barra_no_manda_la_cotizacion_de_otro_servicio(self):
        page = self.abrir()
        renglones, barra = page.locator("[data-servicio] > summary"), page.locator("[data-vt-bar] .vt-bar__go")
        de_siempre = barra.get_attribute("href")
        renglones.nth(0).click()
        page.locator("#vt-natural-largo").fill("8")
        page.locator("#vt-natural-ancho").fill("6")
        self.assertIn("48 m²", self.mensaje(barra))
        renglones.nth(3).click()
        page.wait_for_function("(h) => document.querySelector('[data-vt-bar] .vt-bar__go').href === h", arg=de_siempre)
        renglones.nth(0).click()
        page.wait_for_function("() => decodeURIComponent(document.querySelector('[data-vt-bar] .vt-bar__go').href).includes('48 m²')")

    def test_el_aviso_no_tapa_los_cotizadores(self):
        for ancho, alto in ((375, 812), (1024, 768)):
            with self.subTest(ancho=ancho):
                page = self.abrir(ancho, alto, reloj=True)
                page.locator(".vt-ini-serv").scroll_into_view_if_needed()
                page.clock.run_for(11000)
                self.assertEqual(page.locator(".vt-trabajo").count(), 0)
                page.evaluate("() => document.querySelector('.vt-ini-fin').scrollIntoView({ behavior: 'instant' })")
                page.locator(".vt-trabajo").wait_for(state="attached")

    def test_el_aviso_se_esconde_al_volver_a_los_cotizadores(self):
        page = self.abrir(1366, 768, reloj=True)
        page.evaluate("() => document.querySelector('.vt-ini-fin').scrollIntoView({ behavior: 'instant' })")
        page.clock.run_for(11000)
        page.locator(".vt-trabajo").wait_for(state="attached")
        page.evaluate("() => document.querySelector('.vt-ini-serv').scrollIntoView({ behavior: 'instant' })")
        page.wait_for_function("() => getComputedStyle(document.querySelector('.vt-trabajo')).visibility === 'hidden'")

    def test_al_volver_con_atras_el_total_es_el_de_lo_elegido(self):
        page = self.abrir()
        page.locator("[data-servicio] > summary").first.click()
        page.locator('[data-cotiza="natural"] input[value="solo"]').check(force=True)
        page.goto(self.base + "/precios/", wait_until="load")
        page.go_back(wait_until="load")
        page.wait_for_function("""() => {
          const p = document.querySelector('[data-cotiza="natural"]');
          const solo = p.querySelector('input[value="solo"]').checked;
          return p.querySelector('[data-o="detalle"]').textContent === (solo ? 'no lleva IVA' : 'con IVA, con terreno listo');
        }""")

    def test_al_borrar_todo_la_barra_vuelve_a_su_mensaje(self):
        page = self.abrir()
        barra = page.locator("[data-vt-bar] .vt-bar__go")
        de_siempre = barra.get_attribute("href")
        page.locator("[data-servicio] > summary").first.click()
        page.locator("#vt-natural-largo").fill("8")
        self.assertNotEqual(barra.get_attribute("href"), de_siempre)
        page.locator("#vt-natural-largo").fill("")
        self.assertEqual(barra.get_attribute("href"), de_siempre)

    def test_el_foco_no_queda_tapado(self):
        page = self.abrir()
        page.locator("[data-servicio] > summary").nth(3).click()
        tapados = []
        for _ in range(60):
            page.keyboard.press("Tab")
            tapados.append(page.evaluate(FOCO_TAPADO))
        self.assertEqual([t for t in tapados if t], [])

    def test_barra_fija_se_quita_al_escribir_y_con_un_boton_a_la_vista(self):
        page = self.abrir()
        page.locator("[data-servicio] > summary").first.click()
        page.locator("#vt-natural-largo").focus()
        page.wait_for_function("() => getComputedStyle(document.querySelector('[data-vt-bar]')).visibility === 'hidden'")
        page.locator("#vt-natural-largo").blur()
        page.locator("#vt-h-opiniones").scroll_into_view_if_needed()
        page.wait_for_function(f"() => !{OCULTA} && getComputedStyle(document.querySelector('[data-vt-bar]')).visibility === 'visible'")
        page.locator('a[data-cta="home:cierre"].vt-btn').scroll_into_view_if_needed()
        page.wait_for_function(f"() => {OCULTA}")

    def test_aviso_en_celular_es_una_tira_y_espera_a_pasar_la_portada(self):
        page = self.abrir(reloj=True)
        page.clock.run_for(11000)
        self.assertEqual(page.locator(".vt-trabajo").count(), 0)
        page.locator("#vt-h-opiniones").scroll_into_view_if_needed()
        aviso = page.locator(".vt-trabajo")
        aviso.wait_for()
        self.assertLessEqual(aviso.bounding_box()["height"], 72)
        self.assertGreaterEqual(aviso.locator("button").bounding_box()["height"], 44)

    def test_sin_javascript_se_lee_completa_y_se_puede_escribir(self):
        page = self.abrir(js=False)
        self.assertEqual(page.locator("[data-vt-horario]").all_inner_texts(), [datos.PROMESA_COMPLETA])
        self.assertTrue(page.locator(".vt-ini-port .vt-ini-btn").is_visible())
        page.locator("[data-servicio] > summary").first.click()
        self.assertEqual(page.locator('[data-cotiza="natural"] [data-o="monto"]').inner_text(), "$5,760")
        self.assertEqual(self.mensaje(page.locator('[data-cotiza="natural"] [data-ir]')), datos.sin_huecos(datos.mensaje("pasto-natural")))

    def test_medicion_del_cotizador_y_del_banner(self):
        page = self.abrir()
        page.evaluate("() => { window.open = () => null; document.addEventListener('click', (e) => { if (e.target.closest('a')) e.preventDefault(); }); }")
        abierta = datos.NOCHEBUENAS["modo"] == "temporada"
        if abierta:
            page.click(".vt-navidad")
        page.locator("[data-servicio] > summary").first.click()
        page.locator('[data-cotiza="natural"] [data-ir]').click()
        eventos = page.evaluate("() => Array.from(window.dataLayer).map((a) => Array.from(a)).filter((a) => a[0] === 'event')")
        self.assertEqual([(e[1], e[2]["cta_id"]) for e in eventos],
                         [("select_content", "home:banner-nochebuenas")] * abierta + [("generate_lead", "home:pasto-natural")])


if __name__ == "__main__":
    unittest.main()
