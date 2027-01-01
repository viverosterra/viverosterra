"""Plantilla de la home. Rediseño completo elegido por el dueño el 2026-12-24 (segunda propuesta): portada con foto real y
el precio del pasto instalado → cinco servicios que se cotizan en su propio renglón → trabajos con su colonia y clientes →
opiniones y reseñas de Google → cómo se instala el pasto → preguntas, zonas y guías → cierre con el domicilio del vivero.

El contenido vive en tools/site/contenido/inicio.py, los estilos en public/css/terra-inicio.css (todo bajo .vt-inicio) y
los cotizadores en public/js/vt-inicio.js. El menú, el pie y la barra fija son los de todo el sitio (partials.py). Sin
JavaScript la página se lee completa y cada botón abre el WhatsApp de su servicio."""
import json

import componentes as c
import datos
from contenido.inicio import MENSAJES, PRECIOS_JS
from partials import WA_GLIFO, esc
from plantillas import base

TIPO = "home"
SCRIPTS = ("/js/vt-mensualidades.js", "/js/vt-rollos.js", "/js/vt-inicio.js",
           "/js/vt-saludo.js")  # saludo de Año Nuevo: quitar después del 6 de enero de 2027
CONTEXTO = "https://schema.org"
P = datos.PRECIOS
CIERRE_MENSAJE = MENSAJES["cierre"]
MAS = ('<svg class="vt-ini-mas" aria-hidden="true" viewBox="0 0 24 24"><path d="M5 12h14"/><path class="vt-ini-mas__v" '
       'd="M12 5v14"/></svg>')
ALERTA = ('<svg class="vt-ini-alerta" aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/>'
          '<path d="M12 7v6M12 16.500v.01"/></svg>')


# Banner de temporada, pedido del dueño (2026-11-09): rojo navideño con la etiqueta amarilla del sitio (terra-temporada.css).
_FLOR = ('<svg class="vt-navidad__flor" viewBox="-16 -16 32 32" aria-hidden="true" fill="currentColor">'
         + "".join(f'<path transform="rotate({g})" d="M0-1C-5-5-5-12 0-16 5-12 5-5 0-1Z"/>' for g in range(0, 360, 45))
         + '<circle class="vt-navidad__centro" r="2.6"/></svg>')


def _banner_temporada(t):
    """Banner navideño, primero en <main>; todo el banner enlaza a la página de temporada. Vacío fuera de temporada.
    Dueño (2026-12-01): sin preventa, el banner ya no cuenta días."""
    if not t:
        return ""
    return (f'<aside class="vt-navidad-x" aria-label="{t["aviso"]}"><a class="vt-navidad" data-cta="{TIPO}:banner-nochebuenas" '
            f'href="{t["href"]}">{_FLOR}<span class="vt-navidad__txt"><b>{t["titulo"]}<span class="vt-navidad__estado"> · '
            f'{t["estado"]}</span></b><span><span class="vt-navidad__precios">{t["texto"]}</span>'
            f'</span></span><span class="vt-navidad__cta">'
            f'Ver<span class="vt-navidad__mas"> nochebuenas</span><span class="vt-navidad__flecha" aria-hidden="true">→</span>'
            '</span></a></aside>')


# ---------- piezas ----------
def _boton(texto, mensaje, seccion, atributos="data-hero-cta", clase=""):
    """Botón de WhatsApp. data-hero-cta: la barra fija de celular se esconde mientras este botón se ve."""
    href = esc(datos.wa_url(datos.con_firma(mensaje)))
    return (f'<a class="vt-btn vt-btn--wa vt-ini-btn{clase}" data-cta="{TIPO}:{seccion}" {atributos} href="{href}" '
            f'target="_blank" rel="noopener">{WA_GLIFO}<span data-o="boton">{esc(texto)}</span></a>')


def _enlaces(items):
    return '<p class="vt-ini-enlaces">' + "".join(f'<a href="{esc(h)}">{esc(t)}</a>' for t, h in items) + "</p>"


def _opciones(prefijo, nombre, items, tipo="radio", tres=False):
    """items: (valor, texto, precio o "", elegida)."""
    filas = "".join(
        f'<label><input type="{tipo}" name="{prefijo}-{nombre}" data-n="{nombre}" value="{esc(v)}"{" checked" if x else ""}>'
        f'<span><span>{esc(t)}{f"<small>{esc(p)}</small>" if p else ""}</span></span></label>' for v, t, p, x in items)
    return f'<div class="vt-ini-op{" vt-ini-op--tres" if tres else ""}">{filas}</div>'


def _grupo(leyenda, contenido, atributos=""):
    return f'<fieldset{atributos}><legend>{esc(leyenda)}</legend>{contenido}</fieldset>'


def _texto(prefijo, nombre, etiqueta, ejemplo="", completar="off", error=False):
    ident = f"vt-{prefijo}-{nombre}"
    guia = f' placeholder="{esc(ejemplo)}"' if ejemplo else ""
    numero = f' inputmode="decimal" aria-describedby="vt-{prefijo}-error"' if error else ""
    return (f'<div class="vt-ini-campo"><label for="{ident}">{esc(etiqueta)}</label><input type="text"{numero} id="{ident}" '
            f'data-n="{nombre}"{guia} autocomplete="{completar}"></div>')


def _error(prefijo):
    return f'<p class="vt-ini-error" id="vt-{prefijo}-error" role="alert" data-error hidden>{ALERTA}<span></span></p>'


def _medidas(prefijo):
    error = f"vt-{prefijo}-error"
    campos = "".join(
        f'<div><label for="vt-{prefijo}-{n}">{t}, en metros</label><input type="text" inputmode="decimal" '
        f'id="vt-{prefijo}-{n}" data-m placeholder="Ej. {ej}" autocomplete="off" aria-describedby="{error}"></div>'
        for n, t, ej in (("largo", "Largo", 8), ("ancho", "Ancho", 6)))
    return (f'<div class="vt-ini-campo vt-ini-dos">{campos}</div>{_error(prefijo)}')


def _resultado(antes, monto, detalle):
    return (f'<div class="vt-ini-total"><span data-o="antes">{antes}</span><b data-o="monto">{monto}</b>'
            f'<span data-o="detalle">{detalle}</span></div><p class="vt-sr" role="status"></p>')


def _nota(texto):
    return f'<p class="vt-ini-nota" data-o="nota">{texto}</p>'


def _mandar(texto, servicio):
    """Botón del cotizador y el mensaje que se manda, a la vista de quien lo quiera leer antes."""
    mensaje = datos.MENSAJES[servicio]
    visible = esc(datos.sin_huecos(datos.con_firma(mensaje)))
    return (_boton(texto, mensaje, servicio, "data-ir data-hero-cta")
            + f'<details class="vt-ini-msj"><summary>Ver el mensaje que se manda</summary><p data-o="mensaje">{visible}</p></details>')


# ---------- dibujo del patio: rollos de 40 × 60 cm, a escala (1 unidad = 1 cm) ----------
def _rollos():
    semilla = 7  # serie propia (Lehmer): el build da lo mismo en cualquier versión de Python

    def azar(desde, hasta):
        nonlocal semilla
        semilla = semilla * 16807 % 2147483647
        return desde + semilla % (hasta - desde + 1)

    tonos = 4
    piezas = []
    for fila in range(4):
        for col in range(-1 if fila % 2 else 0, 4):
            x, y = col * 60 + (30 if fila % 2 else 0), fila * 40
            tono = (fila * 3 + (col % 4) * 2 + (col % 4) // 2) % tonos + 1
            hojas = "".join(f"M{x + azar(3, 56)} {y + azar(10, 38)}l{(-2, -1, 1, 2)[azar(0, 3)]}-{azar(5, 9)}" for _ in range(14))
            piezas.append(f'<path class="vt-ini-r{tono}" d="M{x} {y}h60v40h-60z"/><path class="vt-ini-hoja" d="{hojas}"/>'
                          f'<path class="vt-ini-junta" d="M{x} {y + 40}h60M{x + 60} {y}v40"/>')
    return "".join(piezas)


def _patio():
    return ('<div class="vt-ini-patio" data-patio><svg viewBox="-40 -40 880 680" role="img" aria-label="Dibujo de tu patio con '
            'rollos de pasto de 40 por 60 centímetros"><defs><pattern id="vt-ini-rollos" width="240" height="160" '
            f'patternUnits="userSpaceOnUse">{_rollos()}</pattern></defs>'
            '<rect class="vt-ini-orilla" data-orilla width="800" height="600"/><rect data-r width="800" height="600" '
            'fill="url(#vt-ini-rollos)"/><rect class="vt-ini-tapa" data-r width="800" height="600"/></svg></div>')


# ---------- paneles: su estado inicial es el mismo que calcula vt-inicio.js (tests/casos-inicio.json) ----------
def _panel_natural(s, _k):
    minimo, solo = P["pasto_mayoreo_minimo_m2"], c.dinero(P["pasto_solo_m2"])
    izquierda = _grupo("¿Lo instalamos o solo el pasto?", _opciones("natural", "modo", (
        ("instalado", "Instalado", f'{c.dinero(P["pasto_instalado_m2"])} por m²', True),
        ("solo", "Solo el pasto", f"{solo} por m²", False)))) + _medidas("natural")
    terreno = _grupo("¿Cómo está tu terreno?", _opciones("natural", "terreno", (
        ("listo", "Listo", "", False), ("falta", "Le falta preparación", "", False), ("nose", "No sé", "", False)), tres=True),
        ' class="vt-ini-campo" data-terreno')
    resultado = (_resultado("Ejemplo de 8 × 6 m instalado, desde", c.dinero(48 * P["pasto_instalado_m2"]),
                            "con IVA, con terreno listo")
                 + _patio() + '<p class="vt-ini-medida"><b data-o="rollos">200 rollos</b><span data-o="medida">de 40 por 60 cm en un patio '
                 'de 8 × 6 m. Escribe tus medidas y ve el tuyo.</span></p>'
                 + _nota(datos.INSTALADO_INCLUYE + " Si falta limpieza, herbicida, tierra negra o nivelar, se cotiza aparte: mándanos una foto y te "
                         "decimos antes qué necesita."))
    assert minimo == PRECIOS_JS["natural"]["minimo"]
    return (f'<div>{izquierda}</div><div class="vt-ini-pb">{resultado}</div>'
            f'<div class="vt-ini-pc">{terreno}{_texto("natural", "colonia", "Colonia (opcional)")}</div>'
            f'<div class="vt-ini-pd">{_mandar("Cotizar pasto por WhatsApp", s["servicio"])}{_enlaces(s["enlaces"])}</div>')


def _panel_sintetico(s, _k):
    js = PRECIOS_JS["sintetico"]
    izquierda = _grupo("¿Solo el material o instalado?", _opciones("sintetico", "modo", (
        ("material", "Solo material", f'desde {c.dinero(js["rollo"])} por m²', True),
        ("instalado", "Instalado", f'desde {c.dinero_exacto(js["instalado"])} por m²', False))))
    corte = c.math.ceil(48 * 1.1)  # 8 × 6 m: tiras justas de 2 m; manda el 10% de margen
    unidad = js["rollo"] if corte >= js["rolloM2"] else js["t2"]
    resultado = _resultado(f"Ejemplo de 8 × 6 m: {corte} m² del modelo más económico", c.dinero(corte * unidad),
                           f'con IVA, sin envío ({c.dinero(unidad)} por m², modelo {js["modelo"]})')
    nota = _nota(f"Los rollos son de 2 m de ancho y los {corte} m² ya incluyen el margen para cortes. El envío se cobra "
                 "aparte, según tu estado.")
    return (f'<div>{izquierda}{_medidas("sintetico")}{_texto("sintetico", "ciudad", "Ciudad y estado (opcional)")}</div>'
            f'<div>{resultado}{nota}{_mandar("Cotizar sintético por WhatsApp", s["servicio"])}{_enlaces(s["enlaces"])}</div>')


def _panel_jardin(s, k):
    f = k["foto_riego"]
    izquierda = _grupo("¿Qué necesitas?", _opciones("jardin", "que", (
        ("mantenimiento", "Mantenimiento", "", True), ("diseno", "Diseño", "", False), ("riego", "Riego", "", False)), tres=True))
    tamano = _grupo("¿De qué tamaño es?", _opciones("jardin", "tam", (
        ("chico", "Hasta 200 m²", "", False), ("mediano", "200 a 500 m²", "", False), ("grande", "500 m² o más", "", False)),
        tres=True), ' class="vt-ini-campo" data-tam')
    foto = (f'<figure hidden><img src="{f["src"]}" width="{f["ancho"]}" height="{f["alto"]}" loading="lazy" decoding="async" '
            f'alt="{esc(f["alt"])}"></figure>')
    return (f'<div>{izquierda}{tamano}{_texto("jardin", "colonia", "Colonia (opcional)")}</div><div>'
            + _resultado("Hasta 200 m², desde", c.dinero(P["mantenimiento_mes"]), "al mes, con IVA") + foto
            + _nota("Incluye poda, fertilización y control de plagas. El precio depende del tamaño y la frecuencia.")
            + _mandar("Cotizar mi mantenimiento", s["servicio"]) + _enlaces(s["enlaces"]) + "</div>")


def _panel_plantas(s, k):
    lista = _opciones("plantas", "planta", tuple((v, t, f"desde {c.dinero(p)}", False) for v, t, p in k["plantas"]), "checkbox")
    entrega = _grupo("¿Pasas por ellas o te las llevamos?", _opciones("plantas", "entrega", (
        ("recoger", "Paso al vivero", "", False), ("llevar", "A domicilio", "", False))), ' class="vt-ini-campo"')
    nota = ('<p class="vt-ini-nota">¿No sabes el nombre? Mándanos una foto. El precio sube con el tamaño. Garantía de arraigo: '
            f'{c.garantia_plantas()}</p>')
    return (f'<div>{_grupo("¿Cuáles buscas?", lista)}{_texto("plantas", "otra", "Otra planta (opcional)", "Escribe el nombre")}'
            f'{entrega}</div><div>{nota}{_mandar("Mandar foto de la que busco", s["servicio"])}{_enlaces(s["enlaces"])}</div>')


def _panel_empresas(s, _k):
    minimo, precio = P["pasto_mayoreo_minimo_m2"], c.dinero(P["pasto_mayoreo_m2"])
    lista = _opciones("empresas", "que", (
        ("pasto de mayoreo", "Pasto", f"desde {precio} por m²", False), ("palmas", "Palmas", "según cotización", False),
        ("riego", "Riego", "según cotización", False), ("mantenimiento", "Mantenimiento", "según cotización", False)), "checkbox")
    nota = (f'<p class="vt-ini-nota">El mayoreo es solo el pasto, desde {minimo} m², y no lleva IVA. Entregamos por etapas según '
            f'el avance de obra. Registro REPSE {datos.REPSE} y factura {datos.FACTURA}.</p>')
    return (f'<div>{_grupo("¿Qué necesita tu obra?", lista)}<div class="vt-ini-dos">'
            f'{_texto("empresas", "metros", "Metros cuadrados", error=True)}{_texto("empresas", "lugar", "Ubicación")}</div>'
            f'{_error("empresas")}</div><div>'
            + _resultado("Pasto de mayoreo, desde", precio, f"por m², desde {minimo} m². No lleva IVA") + nota
            + _mandar("Pedir cotización de obra", s["servicio"]) + _enlaces(s["enlaces"]) + "</div>")


PANELES = {"natural": _panel_natural, "sintetico": _panel_sintetico, "jardin": _panel_jardin, "plantas": _panel_plantas,
           "empresas": _panel_empresas}


# ---------- secciones ----------
def _portada(p):
    f, m = p["foto"], p["foto"]["movil"]
    antes, monto, unidad = p["precio"]
    foto = (f'<picture><source media="(max-width:{m["hasta"]}px)" srcset="{m["srcset"]}" sizes="{m["sizes"]}">'
            f'<img src="{f["src"]}" width="{f["ancho"]}" height="{f["alto"]}" loading="eager" fetchpriority="high" '
            f'alt="{esc(f["alt"])}"></picture>')
    unidad = "".join(f"<span>{x}</span>" for x in unidad)
    return (f'<section class="vt-ini-port"><div class="vt-ini-foto">{foto}<p class="vt-ini-precio"><span>{antes}</span>'
            f'<b>{monto}</b>{unidad}</p></div><div class="vt-ini-w vt-ini-port__t"><h1>{p["h1"]}</h1><p>{p["lede"]}</p>'
            f'{_boton(c.CTA_WA, p["mensaje"], "hero")}'
            f'<p class="vt-ini-apoyo">{c.promesa_horario()}</p><ul class="vt-ini-datos">'
            f'<li><a class="vt-ini-enl" href="#vt-h-google">{esc(datos.GOOGLE)}</a></li>'
            f'<li>{c.garantia_pasto_corta()}</li><li>{p["cond"]}</li><li>{p["solo"]}</li></ul></div></section>')


def _servicio(s, k):
    return (f'<details name="vt-servicio" data-servicio><summary><span class="vt-ini-mini"><img src="{s["img"]}" width="432" '
            f'height="320" alt="" loading="lazy" decoding="async"></span><h3>{s["nombre"]} <small>{s["sub"]}</small></h3>'
            f'<span class="vt-ini-pr"><small>desde</small><b>{s["desde"]}</b><small>{s["unidad"]}</small></span>{MAS}</summary>'
            f'<div class="vt-ini-panel" data-cotiza="{s["clave"]}">{PANELES[s["clave"]](s, k)}</div></details>')


def _cotizar(q):
    precios = esc(json.dumps(PRECIOS_JS, ensure_ascii=False, separators=(",", ":")))
    texto, href = q["mas"]
    return (f'<section class="vt-ini-sec vt-ini-tinte" id="precios" aria-labelledby="vt-h-que" data-vt-inicio '
            f'data-wa="{datos.TELEFONO_WA}" data-precios="{precios}"><div class="vt-ini-w"><h2 id="vt-h-que">{q["titulo"]}</h2>'
            f'<p>{q["lede"]}</p><div class="vt-ini-serv">{"".join(_servicio(s, q) for s in q["servicios"])}</div>'
            f'<a class="vt-ini-enl" href="{href}">{texto}</a></div></section>')


def _logo(nombre, archivo, ancho, alto, _escala):
    if archivo is None:  # Renault: sin logo aprobado, va con su nombre en texto (nunca un logo inventado)
        return f"<li>{esc(nombre)}</li>"
    return (f'<li><img src="/img/clientes/{archivo}-c.webp" width="{ancho}" height="{alto}" alt="{esc(nombre)}" loading="lazy" '
            'decoding="async"></li>')


def _obras(o):
    """Cuadradas, salvo la que trae ancho y alto propios: esa ocupa dos columnas para que la cuadrícula cierre completa."""
    ancha = ' class="vt-ini-obras__ancha"'
    fotos = "".join(
        f'<li{ancha if "ancho" in f else ""}><img src="/img/inicio/{f["img"]}.webp" '
        f'srcset="/img/inicio/{f["img"]}-480.webp 480w, /img/inicio/{f["img"]}.webp {f.get("ancho", 800)}w" '
        f'sizes="{"(min-width:900px) 48vw, 100vw" if i == 0 or "ancho" in f else "(min-width:900px) 24vw, 50vw"}" '
        f'width="{f.get("ancho", 800)}" height="{f.get("alto", 800)}" '
        f'loading="lazy" decoding="async" alt="{esc(f["alt"])}"><b>{esc(f["lugar"])}</b><small>{esc(f["que"])}</small></li>'
        for i, f in enumerate(o["fotos"]))
    return (f'<section class="vt-ini-sec vt-ini-w" aria-labelledby="vt-h-obras"><h2 id="vt-h-obras">{o["titulo"]}</h2>'
            f'<ul class="vt-ini-obras">{fotos}</ul><div class="vt-ini-logos"><h3>{o["clientes"]}</h3>'
            f'<ul>{"".join(_logo(*x) for x in c.LOGOS)}</ul></div></section>')


_ESTRELLA = "M10 1l2.700 5.900 6.300.700-4.700 4.300 1.300 6.300L10 15l-5.600 3.200 1.300-6.300L1 7.600l6.300-.7z"
ESTRELLAS = ('<svg class="vt-ini-est" viewBox="0 0 104 20" role="img" aria-label="5 de 5 estrellas">'
             + "".join(f'<path transform="translate({i * 21} 0)" d="{_ESTRELLA}"/>' for i in range(5)) + "</svg>")


def _opiniones(o):
    """Las cuatro con nombre van primero y completas; debajo, las reseñas de Google con su etiqueta (dueño, 2026-12-23)."""
    citas = "".join(f'<figure><blockquote>{cita}</blockquote><figcaption><b>{nombre}</b>{detalle.replace(" · ", ", ")}'
                    '</figcaption></figure>' for cita, nombre, detalle in o["items"])
    google = [f'<li>{ESTRELLAS}<blockquote>{cita}</blockquote><p><b>{nombre}</b></p></li>' for cita, nombre, _d in o["google"]]
    nota, _, total = datos.GOOGLE.partition(" en Google (")
    total = total.rstrip(")")
    return (f'<section class="vt-ini-sec" aria-labelledby="vt-h-opiniones"><div class="vt-ini-w vt-ini-raya">'
            f'<h2 id="vt-h-opiniones">{o["titulo"]}</h2><div class="vt-ini-citas">{citas}</div>'
            f'<div class="vt-ini-google"><h3 id="vt-h-google">En Google: {nota} con {total}</h3><ul>{"".join(google[:3])}</ul>'
            f'<details data-abre-ancho><summary>Ver {len(google) - 3} reseñas más</summary><ul>{"".join(google[3:])}</ul></details>'
            f'<a class="vt-ini-enl" href="{esc(datos.MAPS_URL)}" target="_blank" rel="noopener">Leer las {total} en Google</a>'
            "</div></div></section>")


def _proceso(p):
    f = p["foto"]
    pasos = "".join(f"<li><h3>{t} <small>{quien}</small></h3><p>{texto}</p></li>" for t, quien, texto in p["pasos"])
    return (f'<section class="vt-ini-sec" aria-labelledby="vt-h-como"><div class="vt-ini-w vt-ini-raya vt-ini-pasos"><div>'
            f'<h2 id="vt-h-como">{p["titulo"]}</h2><ol>{pasos}</ol>{_boton(p["boton"], CIERRE_MENSAJE, "proceso")}</div><figure><img src="{f["src"]}" srcset="{f["srcset"]}" '
            f'sizes="{f["sizes"]}" width="{f["ancho"]}" height="{f["alto"]}" loading="lazy" decoding="async" alt="{esc(f["alt"])}">'
            f'<figcaption>{f["pie"]}</figcaption></figure></div></section>')


def _preguntas(f, co, respuesta):
    preguntas = "".join(f"<details><summary>{q}{MAS}</summary><p>{a}</p></details>" for q, a in f["preguntas"])
    zonas = "".join(f'<li><a href="{esc(h)}">{t}</a></li>' for t, h in co["zonas"])
    guias = "".join(f'<li><a href="{esc(h)}">{t}</a></li>' for t, h in f["guias"])
    return (f'<section class="vt-ini-sec vt-ini-w" aria-labelledby="vt-h-faq"><h2 id="vt-h-faq">{f["titulo"]}</h2>'
            f'{respuesta}<div class="vt-faq vt-ini-faq">{preguntas}</div>'
            f'<div class="vt-ini-faq vt-ini-listas"><details><summary><h2 id="vt-h-cobertura">{co["titulo"]}</h2>{MAS}</summary>'
            f'<ul>{zonas}</ul><p>También atendemos {co["por_proyecto"]}, por proyecto.</p></details>'
            f'<details><summary><h2>{f["titulo_guias"]}</h2>{MAS}</summary><ul>{guias}<li><a href="/blog">Ver todas las guías</a>'
            "</li></ul></details></div></section>")


def _cierre(ci):
    return (f'<section class="vt-ini-sec vt-ini-fin" aria-labelledby="vt-cierre-titulo"><div class="vt-ini-w vt-ini-fin__c"><div>'
            f'<h2 id="vt-cierre-titulo">{ci["titulo"]}</h2><p>{ci["lede"]}</p><p>{esc(datos.PROMESA)}.</p>'
            f'{_boton(ci["boton"], ci["mensaje"], "cierre", clase=" vt-ini-btn--claro")}</div>'
            f'<div class="vt-ini-vivero"><h3>{ci["vivero"]}</h3><dl><div><dt>{datos.CALLE}, {datos.CIUDAD}</dt>'
            f'<dd>{datos.REFERENCIA}</dd></div><div><dt>Horario</dt><dd>{datos.HORARIO}</dd></div></dl>'
            f'<p class="vt-ini-enlaces"><a href="{esc(datos.MAPS_URL)}" target="_blank" rel="noopener">Cómo llegar</a>'
            f'<a data-cta="{TIPO}:cierre" href="tel:{datos.TELEFONO_TEL}">Llamar {datos.TELEFONO_VISIBLE}</a></p></div></div></section>')


def _respuesta(r):
    """«En corto» (SEO fase 1): la respuesta directa que leen los buscadores y asistentes, marcada para el speakable."""
    return c.respuesta(r).replace('<section class="vt-respuesta" aria-label="En corto"><div class="vt-wrap">',
                                  '<div class="vt-ini-corto">').replace("</div></section>", "</div>")


def render(k):
    cuerpo = "\n".join((
        _banner_temporada(k["temporada"]), _portada(k["portada"]), _cotizar(k["cotizar"]), _obras(k["obras"]),
        _opiniones(k["opiniones"]), _proceso(k["proceso"]),
        _preguntas(k["faq"], k["cobertura"], _respuesta(k.get("respuesta"))), _cierre(k["cierre"]),
    ))
    j = k["jsonld"]
    # SEO fase 1: un solo @graph con el sitio, el nodo completo del negocio y las preguntas; el WebPage (con su
    # speakable) lo cierra entidad.completar.
    bloques = ({"@context": CONTEXTO, "@graph": [j["sitio"], j["negocio"],
                                                  c.faq_jsonld(k["faq"]["preguntas"], speakable=j["speakable"])]},)
    return base.documento(base.meta_de(k), cuerpo, jsonld_bloques=bloques,
                          precargas=(base.precarga_imagen(k["portada"]["foto"]),), scripts=SCRIPTS,
                          clase_body="vt-pagina vt-inicio vt-temporada" if k["temporada"] else "vt-pagina vt-inicio")
