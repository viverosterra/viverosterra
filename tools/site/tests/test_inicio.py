"""La home publicada sale de su plantilla con los datos oficiales. Rediseño completo elegido por el dueño el 2026-12-24
(segunda propuesta): estas pruebas describen esa página. Las reglas del dueño (sin «gratis», terreno listo, opiniones con
nombre, reseñas de Google, promesa única) son las mismas de antes."""
import html as html_mod
import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import componentes as c  # noqa: E402
import datos  # noqa: E402
import paginas  # noqa: E402
from contenido.inicio import CONTENIDO, PRECIOS_JS  # noqa: E402
from test_reglas import textos_publicos  # noqa: E402

HTML = (paginas.PUBLIC / "index.html").read_text(encoding="utf-8")
MAIN = re.search(r'<main id="main">(.*)</main>', HTML, re.S).group(1)
TEXTO = textos_publicos(HTML)
JS = (paginas.PUBLIC / "js" / "vt-inicio.js").read_text(encoding="utf-8")
CASOS = json.loads((paginas.PUBLIC / "js" / "tests" / "casos-inicio.json").read_text(encoding="utf-8"))
SERVICIOS = {"natural": "pasto-natural", "sintetico": "pasto-sintetico", "jardin": "jardin", "plantas": "plantas",
             "empresas": "empresas"}


def seccion(titulo):
    """HTML de la <section> cuyo encabezado lleva ese id."""
    return re.search(rf'<section[^>]*aria-labelledby="{titulo}".*?</section>', MAIN, re.S).group(0)


def panel(clave):
    return re.search(rf'<div class="vt-ini-panel" data-cotiza="{clave}">.*?(?=<details name="vt-servicio"|</section>)', MAIN,
                     re.S).group(0)


PORTADA = re.search(r'<section class="vt-ini-port">.*?</section>', MAIN, re.S).group(0)


def ld(tipo):
    """Nodo del @graph de la home con ese tipo (SEO fase 1: un solo bloque con @graph)."""
    for bloque in re.findall(r'<script type="application/ld\+json">(.*?)</script>', HTML, re.S):
        for nodo in json.loads(bloque).get("@graph", ()):
            if tipo in ([nodo["@type"]] if isinstance(nodo["@type"], str) else nodo["@type"]):
                return nodo
    raise AssertionError(tipo)


class InicioTest(unittest.TestCase):
    @unittest.skipUnless(datos.NOCHEBUENAS["modo"] == "temporada", "la franja y la venta solo existen en temporada")
    def test_banner_de_nochebuenas_es_lo_primero_y_todo_enlaza(self):
        """Pedido del dueño (2026-11-09): algo llamativo por la temporada, arriba de la portada, que lleve a Nochebuenas."""
        ruta = datos.NOCHEBUENAS["ruta"]
        self.assertRegex(MAIN.lstrip(), rf'^<aside class="vt-navidad-x" aria-label="Temporada de Nochebuenas"><a class="vt-navidad" data-cta="home:banner-nochebuenas" href="{ruta}">')
        banner = re.search(r'<a class="vt-navidad".*?</a>', MAIN, re.S).group(0)
        plano = re.sub(r"<[^>]+>", "", banner)
        for frase in ("Nochebuenas 2026", "Pedidos abiertos", "Desde $75 en mayoreo", "Ver nochebuenas"):
            self.assertIn(frase, plano)
        self.assertEqual(MAIN.count(f'href="{ruta}"'), 1, "un solo enlace de temporada en la home: el banner sustituye a la franja")
        self.assertIn('<body class="vt-pagina vt-inicio vt-temporada">', HTML)
        self.assertIn("/css/terra-temporada.", HTML[:HTML.index("</head>")])
        self.assertIn("/css/terra-inicio.", HTML[:HTML.index("</head>")])

    @unittest.skipIf(datos.NOCHEBUENAS["modo"] == "temporada", "temporada abierta")
    def test_fuera_de_temporada_no_hay_franja(self):
        self.assertNotIn("vt-navidad", HTML)
        self.assertNotIn("terra-temporada", HTML)
        self.assertNotIn("Pedidos abiertos", TEXTO)

    def test_metas_y_toda_la_home_sin_gratis(self):
        """Spec del hero §2: ni la descripción, ni Open Graph, ni Twitter, ni el resto de la home dicen "gratis"; "sin
        costo" solo en la garantía de arraigo que aprobó el dueño."""
        metas = re.findall(r'<meta (?:name|property)="(?:description|og:description|twitter:description)" content="([^"]*)"', HTML)
        self.assertEqual(len(metas), 3)
        for contenido in metas:
            self.assertNotRegex(contenido, r"(?i)gratis|gratuit|sin costo")
            self.assertIn("Cotiza por WhatsApp: respondemos en menos de 1 hora en horario.", contenido)
        # Revisión (2026-11-09): sin "con IVA" en las metas (el pasto sin instalar no lleva IVA) y description ≤ 155.
        for contenido in metas:
            self.assertNotIn("IVA", contenido)
        self.assertIn("Precios a la vista.", metas[0])
        self.assertLessEqual(len(metas[0]), 155)
        self.assertEqual(metas[0], metas[1])
        self.assertNotRegex(TEXTO, r"(?i)\bgratis\b|\bgratuit\w*|\bsin cargo\b")
        self.assertEqual(len(re.findall(r"(?i)\bsin costo\b", TEXTO)), len(re.findall(r"la reponemos sin costo", TEXTO)))

    def test_abierto_ahora_solo_marca_la_promesa_de_portada_y_cierre(self):
        """Spec del hero §3: el horario y los festivos viajan en data-*; la promesa queda contigua y el HTML no dice
        "Abierto ahora" (lo antepone terra.js en horario). Sin aria-live."""
        marca = f'<span data-vt-horario="{datos.horario_marca()}" data-vt-festivos="{datos.festivos_marca()}" data-vt-build="{datos.ACTUALIZADO}">{datos.PROMESA_COMPLETA}</span>'
        self.assertEqual(MAIN.count(marca), 1)
        self.assertEqual(MAIN.count("data-vt-horario"), 1)
        self.assertIn(marca, PORTADA)
        # En el cierre el horario ya va junto al domicilio: ahí la promesa no lo repite (2026-12-24).
        self.assertIn(f"<p>{datos.PROMESA}.</p>", seccion("vt-cierre-titulo"))
        self.assertNotIn("Abierto ahora", HTML)
        self.assertNotIn("aria-live", MAIN)

    @unittest.skipUnless(datos.NOCHEBUENAS["modo"] == "temporada", "la franja y la venta solo existen en temporada")
    def test_banner_sin_dias_de_preventa(self):
        """Dueño (2026-12-01): terminó la preventa; el banner ya no cuenta días."""
        banner = re.search(r'<a class="vt-navidad".*?</a>', MAIN, re.S).group(0)
        self.assertIn('<span class="vt-navidad__precios">Desde $75 en mayoreo</span>', banner)
        self.assertNotIn("data-vt-hasta", HTML)
        self.assertNotRegex(re.sub(r"<[^>]+>", "", banner), r"(?i)preventa|faltan")

    def test_sin_css_viejo_ni_google_fonts(self):
        self.assertNotRegex(HTML, r"fonts\.googleapis|/css/(?:tailwind|design-system|servicios|legacy-fixes)")
        self.assertEqual(len(re.findall(r"<style\b", HTML)), 0)

    def test_mensajes_de_whatsapp_con_contexto_y_firma(self):
        for cta in ("home:hero", "home:proceso", "home:cierre"):
            href = re.search(rf'data-cta="{cta}" data-hero-cta href="https://wa\.me/528333268008\?text=([^"]+)"', HTML).group(1)
            texto = unquote(href)
            with self.subTest(cta=cta):
                self.assertTrue(texto.startswith(datos.sin_huecos(datos.MENSAJES["general"])))
                self.assertTrue(texto.endswith(datos.FIRMA))

    def test_json_ld_conservado_y_faq_igual_a_la_visible(self):
        self.assertEqual(ld("LocalBusiness")["@id"], f"{datos.SITIO}/#negocio")
        faq = ld("FAQPage")
        FAQ = re.search(r'<div class="vt-faq vt-ini-faq">.*?</div>', MAIN, re.S).group(0)
        visibles = [re.sub(r"<[^>]+>", "", s) for s in re.findall(r"<summary>(.*?)</summary>", FAQ, re.S)]
        self.assertEqual([q["name"] for q in faq["mainEntity"]], visibles)
        # Rediseño (2026-12-24): + la de la sombra, que era la nota junto a la tabla de precios.
        self.assertEqual(len(visibles), 11)
        self.assertEqual(faq["mainEntity"][0]["acceptedAnswer"]["text"], datos.RESPUESTA_PRECIO_PASTO)
        # SEO fase 0 (2026-11-10): la home no es una ruta; su BreadcrumbList enumeraba el menú y Google pintaba
        # "› … › Catálogo" como si fuera la jerarquía de la página.
        self.assertNotIn("BreadcrumbList", HTML)

    def test_opiniones_reales_con_nombre_publicadas_con_permiso(self):
        """Decisión del dueño (2026-11-07): las cuatro opiniones con nombre de la home son reales y se conservan."""
        opiniones = seccion("vt-h-opiniones")
        self.assertIn("Lo que dicen nuestros clientes en Tampico", opiniones)
        for nombre, inicio_cita in (("Carlos Herrera", "Renovamos 250 m² de jardín con pasto San Agustín"),
                                    ("María Fernanda Ruiz", "El equipo nos ayudó desde el diseño hasta la instalación"),
                                    ("Ing. Raúl Sánchez", "Instalamos sistema de riego para un área comercial de 600 m²"),
                                    ("Lic. Adriana Morales", "El servicio de mantenimiento ha sido constante")):
            with self.subTest(nombre=nombre):
                self.assertIn(f"<b>{nombre}</b>", opiniones)
                self.assertIn(inicio_cita, opiniones)
        # Las cuatro van primero; debajo, las reseñas de Google (decisión del dueño, 2026-12-23).
        self.assertEqual(opiniones.count("<blockquote>"), 4 + len(datos.RESENAS_GOOGLE))
        self.assertLess(opiniones.index("Lic. Adriana Morales"), opiniones.index("En Google: 4.6"))

    def test_resenas_de_google_debajo_de_las_cuatro_y_marcadas_como_de_google(self):
        """Decisión del dueño (2026-12-23): las 6 reseñas de Google van debajo, con su etiqueta, sin tocar las cuatro."""
        opiniones = seccion("vt-h-opiniones")
        google = opiniones[opiniones.index('class="vt-ini-google"'):]
        self.assertEqual(len(datos.RESENAS_GOOGLE), 6)
        for cita, nombre, detalle in datos.RESENAS_GOOGLE:
            with self.subTest(nombre=nombre):
                self.assertIn(f"<b>{nombre}</b>", google)
                self.assertIn(cita, google)
                self.assertEqual(detalle, "5 estrellas · Reseña en Google")
        self.assertEqual(google.count("<blockquote>"), 6)
        self.assertIn("En Google: 4.6 con 24 reseñas", google)
        self.assertIn("<summary>Ver 3 reseñas más</summary>", google)
        self.assertIn(f'<a class="vt-ini-enl" href="{datos.MAPS_URL}" target="_blank" rel="noopener">Leer las 24 reseñas en Google</a>',
                      google)
        for nombre in ("Carlos Herrera", "María Fernanda Ruiz", "Raúl Sánchez", "Adriana Morales"):
            self.assertNotIn(nombre, google)
        self.assertNotIn("aggregateRating", HTML)

    def test_resenas_de_google_iguales_en_los_avisos(self):
        avisos = (paginas.PUBLIC / "js" / "vt-avisos.js").read_text(encoding="utf-8")
        for cita, nombre, _ in datos.RESENAS_GOOGLE:
            with self.subTest(nombre=nombre):
                self.assertIn(f'"{nombre}", "{cita}"', avisos)

    def test_cotizacion_solo_por_whatsapp_y_medidor(self):
        """Decisión del dueño: sin formulario de cotización por correo en la home."""
        self.assertNotIn("<form", HTML)
        self.assertNotIn("formsubmit", HTML)

    def test_sin_prometer_visita_gratis(self):
        self.assertNotRegex(TEXTO, r"(?i)visitas?\W+(?:\w+\W+){0,3}?(?:sin costo|gratis|gratuita)|medir sin costo")

    def test_seo_jardineria_cobertura_twitter_y_sin_hreflang(self):
        h2 = re.findall(r"<h2\b[^>]*>(.*?)</h2>", MAIN, re.S)
        self.assertTrue(any("Jardinería" in t for t in h2), h2)
        cobertura = MAIN[MAIN.index('id="vt-h-cobertura"'):MAIN.index('id="vt-cierre-titulo"')]
        for lugar in ("Tampico", "Madero", "Altamira", "Huasteca"):
            self.assertIn(lugar, cobertura)
        for _nombre, href in datos.ZONAS:
            self.assertIn(f'href="{href}"', cobertura)
        for nombre in ("twitter:card", "twitter:title", "twitter:description", "twitter:image"):
            self.assertIn(f'<meta name="{nombre}" content=', HTML)
        # SEO fase 0 (2026-11-10): el hreflang solo existía en la home y sin pareja (un solo idioma): no dice nada.
        self.assertNotIn("hreflang", HTML)

    # ---------- rediseño (2026-12-24) ----------
    def test_secuencia_de_la_plantilla(self):
        marcas = (*(('class="vt-navidad"',) if datos.NOCHEBUENAS["modo"] == "temporada" else ()), 'class="vt-ini-port"', 'id="vt-h-que"', 'id="vt-h-obras"', 'id="vt-h-opiniones"',
                  'id="vt-h-como"', 'id="vt-h-faq"', "data-vt-respuesta", 'id="vt-h-cobertura"', 'id="vt-cierre-titulo"')
        posiciones = [MAIN.index(m) for m in marcas]
        self.assertEqual(posiciones, sorted(posiciones))

    def test_h1_y_un_solo_h1(self):
        self.assertEqual(re.findall(r"<h1\b[^>]*>(.*?)</h1>", HTML, re.S), ["Pasto, jardines y plantas en Tampico"])

    def test_portada_con_precio_condicion_un_boton_y_foto_real(self):
        plano = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", PORTADA))
        self.assertIn(f"Pasto instalado, desde {c.dinero(datos.PRECIOS['pasto_instalado_m2'])} por m², con IVA, con terreno listo", plano)
        self.assertIn(f"{datos.TERRENO_LISTO_CORTO} Solo el pasto: {c.dinero(datos.PRECIOS['pasto_solo_m2'])} por m², no lleva IVA.", plano)
        self.assertIn("Garantía de arraigo de", plano)
        self.assertEqual(PORTADA.count("vt-btn--wa"), 1)
        self.assertRegex(PORTADA, r'<a class="vt-btn vt-btn--wa vt-ini-btn" data-cta="home:hero" data-hero-cta ')
        self.assertLess(PORTADA.index("vt-ini-precio"), PORTADA.index("<h1"))
        self.assertLess(PORTADA.index("con terreno listo"), PORTADA.index("data-hero-cta"), "la condición va junto al precio")
        self.assertIn(f'<a class="vt-ini-enl" href="#vt-h-google">{datos.GOOGLE}</a>', PORTADA)
        self.assertIn('<h3 id="vt-h-google">', MAIN)
        # La foto de la cuadrilla tendiendo pasto parecía hecha con IA: la portada muestra un jardín real terminado.
        self.assertIn('src="/img/inicio/jardin-pasto-alberca.webp"', PORTADA)
        self.assertIn('loading="eager" fetchpriority="high"', PORTADA)
        self.assertIn('<link rel="preload" as="image" media="(max-width:899px)" imagesrcset="/img/inicio/jardin-pasto-alberca-movil-600.webp', HTML)
        self.assertIn('<link rel="preload" as="image" media="(min-width:900px)" href="/img/inicio/jardin-pasto-alberca.webp"', HTML)
        self.assertNotIn("cuadrilla-tendiendo-pasto-san-agustin", HTML)

    def test_cinco_servicios_que_se_cotizan_en_su_renglon(self):
        que = seccion("vt-h-que")
        self.assertEqual(re.findall(r'data-cotiza="([a-z]+)"', que), list(SERVICIOS))
        self.assertEqual(re.findall(r"<summary>.*?<h3>([^<]+) <small>", que, re.S),
                         ["Pasto natural", "Pasto sintético", "Mantenimiento y jardín", "Plantas y palmas", "Empresas"])
        self.assertEqual(que.count('<details name="vt-servicio" data-servicio>'), 5, "todos cerrados en el HTML")
        self.assertIn('<a class="vt-ini-enl" href="/precios">', que)
        for clave, servicio in SERVICIOS.items():
            with self.subTest(servicio=servicio):
                p = panel(clave)
                boton = re.findall(r'<a class="vt-btn vt-btn--wa vt-ini-btn" data-cta="home:([a-z-]+)" data-ir data-hero-cta '
                                   r'href="https://wa\.me/528333268008\?text=([^"]+)"', p)
                self.assertEqual([x for x, _t in boton], [servicio])
                # Sin JavaScript el botón abre el mensaje del servicio; con él, la cotización que armó la persona.
                self.assertEqual(unquote(boton[0][1]), datos.sin_huecos(datos.mensaje(servicio)))
                self.assertIn("<summary>Ver el mensaje que se manda</summary>", p)

    def test_campos_con_etiqueta_y_error_ligado(self):
        ids = re.findall(r'\bid="([^"]+)"', HTML)
        self.assertEqual(sorted({i for i in ids if ids.count(i) > 1}), [])
        campos = re.findall(r'<input type="text"[^>]*\bid="([^"]+)"', MAIN)
        self.assertEqual(len(campos), 10)
        for campo in campos:
            with self.subTest(campo=campo):
                self.assertIn(f'<label for="{campo}">', MAIN)
        for clave, campos in (("natural", 2), ("sintetico", 2), ("empresas", 1)):
            self.assertEqual(panel(clave).count(f'aria-describedby="vt-{clave}-error"'), campos)
            self.assertIn(f'id="vt-{clave}-error" role="alert" data-error hidden', panel(clave))

    def test_precios_del_cotizador_salen_de_datos(self):
        """vt-inicio.js no guarda precios: los lee de data-precios."""
        publicados = json.loads(html_mod.unescape(re.search(r'data-precios="([^"]+)"', MAIN).group(1)))
        self.assertEqual(publicados, json.loads(json.dumps(PRECIOS_JS)))
        self.assertEqual(CASOS["precios"], publicados, "actualiza public/js/tests/casos-inicio.json con los precios nuevos")
        p = datos.PRECIOS
        self.assertEqual((p["pasto_instalado_m2"], p["pasto_solo_m2"], p["pasto_mayoreo_m2"], p["pasto_mayoreo_minimo_m2"]),
                         tuple(publicados["natural"][k] for k in ("instalado", "solo", "mayoreo", "minimo")))
        self.assertEqual(publicados["sintetico"]["rollo"], p["sintetico_tienda_m2"])
        self.assertEqual(publicados["sintetico"]["instalado"], p["sintetico_instalado_m2"][0])
        tienda = (paginas.PUBLIC / "js" / "tienda-pasto.js").read_text(encoding="utf-8")
        self.assertIn(f"const TIER2_MIN_M2 = {publicados['sintetico']['desdeT2']};", tienda)
        for numero in ("120", "85", "446", "139", "159", "189", "6950", "750", "3000", "0457", "1277"):
            self.assertNotRegex(JS, rf"(?<![\d.]){numero}(?!\d)", "precio o tasa escrita en el JS")

    def test_estado_inicial_igual_al_que_calcula_el_javascript(self):
        """Lo que se lee sin JavaScript es lo mismo que pinta vt-inicio.js al arrancar (mismo archivo de casos)."""
        for clave, esperado in CASOS["iniciales"].items():
            p = panel(clave)
            for campo, valor in esperado.items():
                with self.subTest(servicio=clave, campo=campo):
                    visto = re.search(rf'data-o="{campo}">(.*?)</(?:span|b|p)>', p, re.S).group(1)
                    self.assertEqual(html_mod.unescape(visto), valor)

    def test_scripts_en_orden(self):
        orden = [HTML.index(f'src="/js/{n}.js"') for n in ("vt-mensualidades", "vt-rollos", "vt-inicio")]
        self.assertEqual(orden, sorted(orden))
        self.assertNotIn("vt-medidor.js", HTML)

    def test_trabajos_con_colonia_y_clientes(self):
        obras = seccion("vt-h-obras")
        for f in CONTENIDO["obras"]["fotos"]:
            with self.subTest(foto=f["img"]):
                self.assertIn(f'<b>{f["lugar"]}</b><small>{f["que"]}</small>', obras)
                for sufijo in ("", "-480"):
                    self.assertTrue((paginas.PUBLIC / "img" / "inicio" / f"{f['img']}{sufijo}.webp").is_file())
        for cliente in datos.CLIENTES_B2B:
            with self.subTest(cliente=cliente):
                # Renault, sin logo en public/img/clientes: va con su nombre en texto.
                self.assertIn("<li>Renault</li>" if cliente == "Renault" else f'alt="{cliente}"', obras)

    def test_cierre_promesa_antes_del_boton_y_domicilio(self):
        cierre = seccion("vt-cierre-titulo")
        orden = [cierre.index(m) for m in (datos.PROMESA, 'data-cta="home:cierre"', datos.CALLE, datos.REFERENCIA,
                                           datos.HORARIO + "</dd>", datos.MAPS_URL, f"tel:{datos.TELEFONO_TEL}")]
        self.assertEqual(orden, sorted(orden))
        entre = cierre[cierre.index("</p>", cierre.index(datos.PROMESA)):cierre.index('<a class="vt-btn vt-btn--wa')]
        self.assertEqual(re.sub(r"<[^>]+>", "", entre).strip(), "", "nada de texto entre la promesa y el botón")

    def test_datos_y_copy_del_dueno(self):
        for frase in (datos.PROMESA_COMPLETA, datos.GOOGLE, datos.M2_INSTALADOS, f"REPSE {datos.REPSE}", datos.CALLE_CORTA,
                      datos.LLEGADA_PASTO, datos.ANTICIPO, datos.PRIMER_RIEGO, "la reponemos sin costo", datos.INSTALACIONES,
                      datos.VISITA_COSTO_CORTO, datos.INSTALADO_INCLUYE):
            with self.subTest(frase=frase):
                self.assertIn(frase, TEXTO)
        # Las menciones de la garantía de arraigo del pasto (portada, paso 4 y pregunta) enlazan a sus condiciones.
        self.assertEqual(MAIN.count('href="/protocolo-cuidados-pasto-san-agustin#garantia"'), 3)
        self.assertTrue((paginas.PUBLIC / "protocolo-cuidados-pasto-san-agustin.html").is_file())

    def test_sin_adornos_que_parecian_plantilla(self):
        """Lo que motivó el rediseño: antetítulos con número, rótulos FIG., «En corto» como ficha y flechas en los botones."""
        for clase in ("vt-bloque__no", "vt-kicker", "vt-fig", "vt-etiqueta", "vt-indice", "vt-flecha", "vt-serif"):
            with self.subTest(clase=clase):
                self.assertNotRegex(MAIN, rf'class="[^"]*\b{clase}')


if __name__ == "__main__":
    unittest.main()
