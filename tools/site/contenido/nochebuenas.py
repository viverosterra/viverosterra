"""Contenido de /post/nochebuenas-tampico-madero-mayoreo. Solo datos: la plantilla es plantillas/nochebuenas.py.

Precios, cortes y fechas salen de datos.NOCHEBUENAS (solo los productos activos: datos.nb_activos()). Decisiones del dueño
(2026-11-09): sin garantía ni reposición en esta página, sin opiniones con nombre (son de otros servicios) y sin "con IVA" (las
plantas no llevan IVA). Dueño (2026-12-01): terminó la preventa; 1–11 menudeo, 12–49 mayoreo y 50+ se cotiza por WhatsApp. Página nueva: sin captura previa, por eso PARIDAD va vacío y test_paridad.py la excluye.
"""
import datos
import mensajes_paginas
from componentes import dinero
from contenido import plantas_comun as pc
from contenido.nochebuenas_fotos import FOTOS

NB = datos.NOCHEBUENAS
RUTA = NB["ruta"]
URL = f"{datos.SITIO}{RUTA}"
TIPO = "nochebuenas"
ANIO = NB["temporada"]
MENSAJES = mensajes_paginas.NOCHEBUENAS
MESES = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre",
         "diciembre")
ACTIVOS = datos.nb_activos()
PRODUCTO_CHICO = ACTIVOS[0]
DESDE_MENUDEO = PRODUCTO_CHICO["precios"][0]
DESDE_MAYOREO = min(p["precios"][1] for p in ACTIVOS)
MINIMO_MAYOREO = NB["cortes"][1]
PIEZAS_GRANDE = NB["cortes"][-1]
ENTREGA_DESDE = dinero(NB["entrega_incluida_desde"])


def fecha_larga(iso, con_anio=False):
    """"2026-11-20" → "20 de noviembre" (con_anio: "20 de noviembre de 2026")."""
    anio, mes, dia = iso.split("-")
    texto = f"{int(dia)} de {MESES[int(mes) - 1]}"
    return f"{texto} de {anio}" if con_anio else texto


ENTREGAS_HASTA = fecha_larga(NB["entregas_hasta"])
PIDE_ANTES = NB["anticipacion"].rstrip(".")
PREGUNTA_CUANDO = "¿Cuándo debo pedir?"
RESPUESTA_CUANDO = f"Con 2 a 3 días de anticipación. Entregamos hasta el {ENTREGAS_HASTA}."


def _lista(cosas):
    return ", ".join(cosas[:-1]) + f" y {cosas[-1]}" if len(cosas) > 1 else "".join(cosas)


TAMANOS = _lista([p["nombre"].removeprefix("Maceta ") for p in ACTIVOS if p["nombre"].startswith("Maceta ")])

HERO = next(f for f in FOTOS if f["uso"] == "hero")
GALERIA = tuple(f for f in FOTOS if f["uso"] != "hero")
# Dueño (2026-12-01); el título pedido tenía 63 caracteres: sin «en» cabe en 60 (tests/test_titulos.py).
TITULO = f"Nochebuenas Tampico desde {dinero(DESDE_MAYOREO)} · Mayoreo {ANIO} | Viveros Terra"
DESCRIPCION = (f"Nochebuena roja, rosa y jaspeada en maceta de {TAMANOS}. Mayoreo desde {MINIMO_MAYOREO} piezas, factura y "
               "entrega en Tampico, Madero y Altamira.")
SUBTITULO = (f"Desde {dinero(DESDE_MAYOREO)} por pieza en mayoreo · Factura CFDI · Entrega en Tampico, Madero y Altamira")

META = {
    "title": TITULO,
    "description": DESCRIPCION,
    "robots": "index, follow",
    "canonical": URL,
    "og": (("og:type", "website"), ("og:url", URL), ("og:title", TITULO), ("og:description", DESCRIPCION),
           ("og:image", datos.SITIO + HERO["src"].replace("-800.webp", "-1600.webp")), ("og:image:width", "1600"),
           ("og:image:height", "1200"), ("og:locale", "es_MX")),
}
_TITULO_POST = "Nochebuenas en Tampico: próxima temporada | Viveros Terra"
_DESCRIPCION_POST = (f"Temporada {ANIO} cerrada. Cuidados de la nochebuena en el clima de Tampico, fotos y aviso para la próxima "
                     "temporada.")
META_POSTEMPORADA = dict(META, title=_TITULO_POST, description=_DESCRIPCION_POST, og=(
    ("og:type", "website"), ("og:url", URL), ("og:title", _TITULO_POST), ("og:description", _DESCRIPCION_POST),
    *[par for par in META["og"] if par[0].startswith("og:image") or par[0] == "og:locale"]))
FRANJA = (("Desde", str(datos.DESDE), "En Cd. Madero y Tampico"),
          ("Google", datos.GOOGLE, "Calificación pública"),
          ("Factura", datos.FACTURA, "Persona física o moral"),
          ("Entrega", "A domicilio", "Tampico, Madero y Altamira"))
ETIQUETA = {"codigo": "Nochebuena", "aviso": f"Precios {ANIO}", "nombre": "Mayoreo", "antes": "desde",
            "monto": dinero(DESDE_MAYOREO), "unidad": "por pieza",
            "filas": ((f'{PRODUCTO_CHICO["nombre"]} menudeo', dinero(DESDE_MENUDEO)),
                      (f"Mayoreo, desde {MINIMO_MAYOREO} piezas", dinero(DESDE_MAYOREO)))}
# Lema del hero (Entrega A de experiencia): sale de "mismo_precio", sin promesas nuevas.
LEMA = "Para tu casa, tu negocio o tu posada."
PORTADAS = {
    "temporada": {"kicker": f"Temporada {ANIO} · Pedidos abiertos", "h1": f"Nochebuenas {ANIO} en Tampico: menudeo y mayoreo",
                  "lema": LEMA, "lede": SUBTITULO, "cta": "Cotizar mi pedido", "wa": "Pedir por WhatsApp"},
    "postemporada": {"kicker": f"Temporada {ANIO} cerrada · Gracias", "h1": "Nochebuenas en Tampico: cuidados y próxima temporada",
                     "lede": "Aquí siguen los cuidados, las fotos y las preguntas. Te avisamos cuando abra la próxima temporada.",
                     "lema": "Gracias por esta temporada.", "cta": ""},
}
AVISO = "Avísame la próxima temporada"

# Dueño (2026-12-02): el total del cotizador es un estimado y el precio final se confirma por WhatsApp. Se dice como un
# servicio («te confirmamos antes de que pagues»), no como advertencia, y nunca en la portada. Al dar el anticipo el precio
# queda fijo (confirmado por el dueño).
PRECIO_FIJO = "Al apartar con tu anticipo, el precio ya no cambia."
COTIZADOR = {
    "titulo": "Arma tu pedido y mira el total",
    "lede": f"Agrega tamaños y colores. Desde {MINIMO_MAYOREO} piezas aplica el precio de mayoreo.",
    "cta": {"temporada": "Confirmar por WhatsApp"},
    "nota": "Te confirmamos precio final, existencia y entrega antes de que pagues. Se abre WhatsApp con tu pedido escrito.",
}
TABLA = {
    "titulo": "Precio por pieza según el total del pedido",
    "caption": f"Nochebuenas {ANIO}: precio por pieza, en pesos, según el total de piezas del pedido.",
    "cotizacion": "Cotización",
    "nota": (f"El mayoreo se calcula con el total del pedido: puedes combinar tamaños y colores. Pedidos de {PIEZAS_GRANDE} "
             "piezas o más se cotizan por WhatsApp. Mismo precio en roja, rosa y jaspeada. "
             f"Precios al {fecha_larga(NB['precios_al'], con_anio=True)}. Te confirmamos el final por WhatsApp."),
}
PARA = (
    {"id": "empresas", "titulo": "Empresas y regalos corporativos", "corto": "tu empresa",
     "detalle": "Empaque kraft, entrega a varios domicilios y CFDI.",
     "mensaje": ("Hola, quiero cotizar Nochebuenas para regalos de mi empresa.\nEmpresa: ___\nPiezas aprox.: ___\n"
                 "Domicilios de entrega: ___\nRequiero CFDI.")},
    {"id": "hoteles", "titulo": "Hoteles y restaurantes", "corto": "tu hotel o restaurante",
     "detalle": "Precio por volumen y CFDI.",
     "mensaje": ("Hola, quiero cotizar Nochebuenas para mi hotel o restaurante.\nNegocio y ubicación: ___\nPiezas aprox.: ___\n"
                 "Fecha de entrega: ___")},
    {"id": "comercios", "titulo": "Plazas y comercios", "corto": "tu plaza o comercio",
     "detalle": "Instalación y mantenimiento disponibles.",
     "mensaje": ("Hola, quiero cotizar Nochebuenas para una plaza o comercio.\nLugar: ___\nPiezas aprox.: ___\n"
                 "¿Necesitan instalación y mantenimiento?: ___")},
    {"id": "gobierno", "titulo": "Gobierno y ayuntamientos", "corto": "tu dependencia",
     "detalle": "Cotización formal con CFDI.",
     "mensaje": ("Hola, necesitamos una cotización formal de Nochebuenas con CFDI.\nDependencia: ___\nPiezas aprox.: ___\n"
                 "Fecha de entrega: ___")},
    {"id": "posadas", "titulo": "Posadas y eventos", "corto": "tu posada o evento",
     "detalle": "Precio por volumen, sumando tamaños y colores.",
     "mensaje": "Hola, quiero cotizar Nochebuenas para una posada o evento.\nFecha: ___\nPiezas aprox.: ___\nColonia: ___"},
    {"id": "iglesias", "titulo": "Iglesias y escuelas", "corto": "tu iglesia o escuela",
     "detalle": "Altares del 12 de diciembre.",
     "mensaje": ("Hola, quiero cotizar Nochebuenas para una iglesia o escuela.\nLugar: ___\nPiezas aprox.: ___\n"
                 "Fecha de entrega: ___")},
)
PARA_TITULO = "¿Para quién es este pedido?"
MINIMO_SUGERIDO = f"Mínimo sugerido: {MINIMO_MAYOREO} piezas"
GALERIA_TEXTO = {"titulo": "Fotos reales de temporadas anteriores", "lede": "Nochebuena roja. Rosa y jaspeada, sobre pedido y al mismo precio.",
                 # Auditoría por página (2026-11-20): fila de WhatsApp al terminar las fotos, con el mensaje de quien las vio.
                 "cta": {"temporada": "Pedir Nochebuenas como estas"},
                 "mensajes": {"temporada": "Hola, vi las fotos de sus Nochebuenas y quiero hacer un pedido."}}
CONFIANZA = {"titulo": "Referencias y factura",
             "sellos": ((datos.GOOGLE, "Calificación pública del vivero"), (datos.FACTURA, "Factura para persona física o moral")),
             "clientes": "Empresas e instituciones que han confiado en Viveros Terra"}
COMO = {
    "titulo": "Cómo funciona tu pedido",
    "cta": "Empezar mi pedido por WhatsApp",  # Entrega C de experiencia: fila de WhatsApp al terminar los pasos
    "pasos": (
        {"titulo": "Cotizas en línea", "quien": "tu", "cuando": "En esta página",
         "texto": "Eliges tamaño, color y cantidad. El total se calcula al momento."},
        {"titulo": "Confirmas y apartas por WhatsApp", "quien": "juntos", "cuando": "Al confirmar",
         "texto": f"Te confirmamos precio final, existencia y entrega. {PRECIO_FIJO}"},
        {"titulo": "Recibes en tu domicilio o recoges en el vivero", "quien": "nosotros", "cuando": "En la fecha acordada",
         # SEO fase 2b (mapa §4a): la temporada enlaza el vivero, y el vivero, la temporada.
         "texto": ('Tú eliges. Entregamos en Tampico, Madero y Altamira, o pasas al <a href="/vivero-tampico">vivero en '
                   "Cd. Madero</a>.")},
    ),
    "fechas": ((NB["entregas_hasta"], f"Entregas hasta el {ENTREGAS_HASTA}. {NB['anticipacion']}"),),
}
CUIDADOS = {
    "titulo": "Cuidados en el clima de Tampico",
    "lede": "Con el calor de la costa, cuida la luz y el riego.",
    "items": (
        {"titulo": "Luz", "texto": "Luz brillante indirecta, sin sol directo."},
        {"titulo": "Temperatura", "texto": "Entre 18–24 °C. Lejos del aire acondicionado."},
        {"titulo": "Riego", "texto": "Riega cuando la tierra esté apenas seca, sin agua acumulada en el cubremaceta."},
        {"titulo": "Duración", "texto": "Bien cuidada, te dura hasta febrero."},
    ),
}


def _precios_por_tamano():
    """Frase generada de datos: menudeo y mayoreo de cada tamaño activo."""
    return "; ".join(f'{p["nombre"]} {dinero(p["precios"][0])} y {dinero(p["precios"][1])}' for p in ACTIVOS)


def _mayoreo(clave):
    return next(p["precios"][1] for p in ACTIVOS if p["clave"] == clave)


_PULGADAS = PRODUCTO_CHICO["nombre"].removeprefix("Maceta ").rstrip('"')
RESPUESTA_PRECIO = (f"En Viveros Terra, desde {dinero(DESDE_MENUDEO)} la de {_PULGADAS} pulgadas en menudeo y desde "
                    f"{dinero(DESDE_MAYOREO)} en pedidos de {MINIMO_MAYOREO} piezas o más. Por tamaño, menudeo y mayoreo: "
                    f"{_precios_por_tamano()}. Pedidos de {PIEZAS_GRANDE} piezas o más se cotizan por WhatsApp.")
PREGUNTA_PRECIO = "¿Cuánto cuesta una nochebuena en Tampico?"
PREGUNTAS = (
    (PREGUNTA_PRECIO, RESPUESTA_PRECIO),
    ("¿Desde cuántas piezas es mayoreo?",
     f'Desde {MINIMO_MAYOREO} piezas, sumando tamaños y colores. {dinero(_mayoreo(PRODUCTO_CHICO["clave"]))} la de '
     f'{_PULGADAS}" y {dinero(_mayoreo("6"))} la de 6". Desde {PIEZAS_GRANDE} piezas te cotizamos precio especial.'),
    ("¿El total del cotizador es el precio final?",
     "Es un estimado con los precios publicados. Por WhatsApp te confirmamos precio final, existencia y entrega antes de que "
     f"pagues. {PRECIO_FIJO}"),
    ("¿Entregan en Madero y Altamira?",
     f"Sí. La entrega va incluida desde {ENTREGA_DESDE} por pedido. Debajo de ese monto, según tu ubicación o colonia y te la cotizamos por WhatsApp."),
    ("¿Facturan?", f"Sí, con {datos.FACTURA}."),
    # Dueño (2026-12-01): sin preventa; anticipación y última fecha de entrega salen de datos.NOCHEBUENAS.
    (PREGUNTA_CUANDO, RESPUESTA_CUANDO),
    ("¿Cuánto dura una nochebuena?", "Bien cuidada, hasta febrero."),
    ("¿Cómo la cuido con el calor de Tampico?",
     "Dale luz brillante indirecta, sin sol directo, entre 18–24 °C. Riega cuando la tierra esté apenas seca, sin agua acumulada "
     "en el cubremaceta, y déjala lejos del aire acondicionado."),
    ("¿Es tóxica para perros y gatos?",
     "Puede irritar la boca y el estómago. Mantenla fuera de su alcance. Ante síntomas, consulta al veterinario."),
    ("¿Tienen nochebuena rosa y jaspeada?", "Sí, sobre pedido y al mismo precio que la roja."),
)
# Postemporada: solo lo que sigue vigente sin oferta.
PREGUNTAS_POSTEMPORADA = tuple(p for p in PREGUNTAS if p[0] in (
    "¿Cuánto dura una nochebuena?", "¿Cómo la cuido con el calor de Tampico?", "¿Es tóxica para perros y gatos?"))
FUENTE_MORELOS = ("https://www.elsiglodetorreon.com.mx/noticia/2023/floricultores-alistan-cosecha-de-nochebuena-para-cubrir-"
                  "proxima-demanda-nacional-sader.html")
DATOS_PLANTA = {
    "titulo": "Datos de la nochebuena",
    "items": (
        ("Su origen", "La nochebuena es originaria de México."),
        ("8 de diciembre", "Día Nacional de la Nochebuena."),
        ("Morelos", f'Es el principal productor del país, según datos de la Secretaría de Agricultura citados por <a href="{FUENTE_MORELOS}" target="_blank" rel="noopener">El Siglo de Torreón (2023)</a>.'),
    ),
}
CIERRE = {
    "titulo": "¿Ya tienes tu lista?", "lede": "Mándanos tamaños, colores y fecha. Te confirmamos disponibilidad y entrega.",
    "titulo_postemporada": "Nos vemos la próxima temporada", "lede_postemporada": (
        "Escríbenos y te avisamos cuando abramos pedidos. Mientras, visita el "
        '<a href="/vivero-tampico">vivero en Cd. Madero</a>: hay plantas, palmas y árboles todo el año.'),
    "actualizacion": f"Última actualización: {fecha_larga(NB['ultima_actualizacion'], con_anio=True)}",
}

CONTENIDO = {
    "tipo": TIPO,
    "meta": META,
    "migas": pc.migas("Nochebuenas"),
    "portadas": PORTADAS,
    "franja": FRANJA,
    "etiquetas": {"temporada": ETIQUETA},
    "mensajes": MENSAJES,
    "mismo_precio": "Mismo precio en roja, rosa y jaspeada. Rosa y jaspeada, sobre pedido.",
    "aviso": AVISO,
    "cotizador": COTIZADOR,
    "tabla": TABLA,
    "para": {"titulo": PARA_TITULO, "minimo": MINIMO_SUGERIDO, "pide_antes": PIDE_ANTES, "items": PARA},
    "galeria": GALERIA_TEXTO,
    "meta_postemporada": META_POSTEMPORADA,
    "confianza": CONFIANZA,
    "como": COMO,
    "cuidados": CUIDADOS,
    "faq": {"titulo": "Preguntas frecuentes", "preguntas": PREGUNTAS,
            "por_modo": {"postemporada": PREGUNTAS_POSTEMPORADA}},
    "datos_planta": DATOS_PLANTA,
    "cierre": CIERRE,
    "jsonld": {"migas": pc.migas_ld("Nochebuenas", RUTA), "negocio": pc.NEGOCIO, "imagen": datos.SITIO + HERO["src"]},
}

PARIDAD = {"reemplazos": {}, "retirados": {}}
# Lo que cambia en el hero frente a la captura (encabezados, precios y enlaces siguen en tests/test_paridad.py).
PARIDAD["hero"] = ('Entrega A de experiencia (2026-11-10), hero de marca: el botón principal sigue siendo el del cotizador (texto aprobado), con el estilo del hero; el WhatsApp pasa de botón a enlace de texto («Pedir por WhatsApp» en temporada); lema nuevo: «Roja, rosa y jaspeada, al mismo precio.» (de «mismo precio», que ahora va en la línea de confianza); en celular la etiqueta muestra una fila.')
# Lo que cambia en los CTA y el recorrido frente a la captura (encabezados, precios y enlaces: tests/test_paridad.py).
PARIDAD["cta"] = 'Entrega B de experiencia (2026-11-10), CTA y recorrido: con pedido, la barra fija y el encabezado mandan el pedido escrito por WhatsApp; el mensaje dice piezas y total, sin el nombre del escalón; el ticket dice «Precio aplicado: Mayoreo (12 a 49 piezas)»; calificación de Google con su enlace junto al botón del pedido (sin garantía).'

# Lo que cambia por la Entrega C de experiencia (ritmo y movimiento) frente a la versión anterior.
PARIDAD["ritmo"] = ('Entrega C de experiencia (2026-11-10), ritmo y movimiento: fila de WhatsApp «Empezar mi pedido por '
                    'WhatsApp» al terminar «Cómo funciona tu pedido» (antes, 8.5 pantallas sin CTA); sin garantía; '
                    'revelado por scroll de encabezados y figuras.')
