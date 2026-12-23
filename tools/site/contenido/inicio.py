"""Contenido de la home (/). Solo datos: la plantilla es tools/site/plantillas/inicio.py.

Copy de la maqueta aprobada (docs/diseno/hibrido/index.html) con los datos vivos de datos.py. Título, descripción,
canonical, Open Graph y JSON-LD de negocio se conservan como estaban publicados (los títulos se reescriben en la
Etapa 3 y el grafo único llega en la Etapa 4). Sin BreadcrumbList ni hreflang (SEO fase 0, 2026-11-10): la home no
es una ruta y el sitio tiene un solo idioma. PARIDAD dice a dónde fue cada encabezado, pregunta, precio o enlace de la
página anterior que ya no aparece igual (prueba: tools/site/tests/test_paridad.py).
"""
import datos
from contenido import respuestas
import entidad
from componentes import dinero
import mensualidades  # noqa: E402 (componentes pone tools/pasto en sys.path)

P = datos.PRECIOS
MINIMO = P["pasto_mayoreo_minimo_m2"]
EMPRESAS = f"{', '.join(datos.CLIENTES_B2B[:-1])} y {datos.CLIENTES_B2B[-1]}"
# Spec del hero (2026-11-09, §2): las metas ya no dicen "gratis"; dicen lo que sí pasa (precio a la vista y la promesa).
COTIZA = f"Cotiza por WhatsApp: {datos.PROMESA[0].lower()}{datos.PROMESA[1:]}."
# Revisión (2026-11-09): sin "con IVA" (el pasto sin instalar no lleva IVA) y en 155 caracteres o menos.
DESCRIPCION = (f"Pasto San Agustín desde ${P['pasto_solo_m2']}/m², jardines y mantenimiento en Tampico. "
               f"Precios a la vista. {COTIZA}")

META = {
    "title": "Viveros Terra · Jardinería, Pasto en Rollo y Paisajismo en Tampico",
    "description": DESCRIPCION,
    "robots": "index, follow",
    "canonical": f"{datos.SITIO}/",
    "og": (
        ("og:type", "website"),
        ("og:url", datos.SITIO),
        ("og:title", "Viveros Terra · Jardinería y Pasto en Rollo en Tampico"),
        ("og:description", DESCRIPCION),
        ("og:image", f"{datos.SITIO}/img/jardin-diseno-paisajismo-pasto-san-agustin-tampico-og.webp"),
        ("og:image:width", "1200"),
        ("og:image:height", "630"),
        ("og:locale", "es_MX"),
        ("og:site_name", "Viveros Terra Tampico"),
    ),
    # Twitter Card como estaba publicada en main, salvo la descripción (sin "gratis").
    "twitter": (
        ("twitter:card", "summary_large_image"),
        ("twitter:title", "Viveros Terra | Jardinería y Pasto en Rollo en Tampico"),
        ("twitter:description", f"Pasto en rollo, diseño de jardines y mantenimiento en Tampico. {COTIZA}"),
        ("twitter:image", f"{datos.SITIO}/img/jardineria-areas-verdes-tampico.webp"),
    ),
}

OBRA = "/img/obra"

PREGUNTAS = (
    ("¿Cuánto cuesta el pasto en rollo en Tampico?", datos.RESPUESTA_PRECIO_PASTO),
    ("¿Dónde comprar pasto en rollo en Tampico?",
     f"En Viveros Terra: {datos.DOMICILIO_COMPLETO}, {datos.REFERENCIA[0].lower()}{datos.REFERENCIA[1:]}. Somos vivero "
     f"productor de pasto San Agustín en la zona conurbada de Tampico desde {datos.DESDE}, con {datos.INSTALACIONES} "
     "instalaciones. Entregamos en Tampico, Madero y Altamira."),
    ("¿Qué pasto es mejor para el clima de Tampico?",
     "El pasto San Agustín (<i>Stenotaphrum secundatum</i>): resiste el calor y la humedad del Golfo, tolera media "
     "sombra y pide poco mantenimiento. Para jardines finos conviene el japonés y para alto tráfico, el Bermuda."),
    ("¿Cuánto cuesta el mantenimiento de jardín en Tampico?",
     f"Los planes inician desde ${P['mantenimiento_mes']}/mes para jardines residenciales. El precio depende del "
     "tamaño y la frecuencia, e incluye poda, fertilización y control de plagas. "
     '<a href="/mantenimiento-jardines-tampico">Ver los planes de mantenimiento</a>.'),
    ("¿El diseño de jardín tiene costo?",
     f"El Plan Terra de diseño cuesta desde {dinero(P['diseno'])}. En los planes Esencial y Completo, el costo del diseño "
     "se descuenta íntegramente si contratas la ejecución con nosotros. "
     '<a href="/diseno-jardines-tampico">Ver los planes de diseño</a>.'),
    # Auditoría de la home (2026-11-19, entrega A): las dudas que frenan el clic, con textos que ya publica el sitio.
    ("¿Qué pasa si el pasto no pega?",
     datos.GARANTIA_PASTO.replace("ver condiciones",
                                  '<a href="/protocolo-cuidados-pasto-san-agustin#garantia">condiciones de la garantía</a>')),
    ("¿Puedo pagar a meses?",
     f"Sí, con tarjeta de crédito, a {', '.join(str(p) for p in mensualidades.PLAZOS[:-1])} o "
     f"{mensualidades.PLAZOS[-1]} mensualidades según el monto de tu compra. El contado es el precio más bajo. "
     '<a href="/politicas#mensualidades">Condiciones de mensualidades</a>.'),
    ("¿Tengo que pagar todo por adelantado?", datos.ANTICIPO),
    ("¿Cuándo llega el pasto?",
     f"El pasto llega del campo {datos.LLEGADA_PASTO}, se corta para tu pedido y va directo a tu jardín."),
    ("¿Trabajan con empresas e industria?",
     f"Sí. Tenemos registro REPSE {datos.REPSE}, facturamos {datos.FACTURA} y entregamos por etapas según el avance de "
     f"obra. Nos han contratado {EMPRESAS}. "
     f'<a href="/mayoreo-pasto-tampico">Mayoreo de pasto</a> desde {MINIMO} m².'),
)

# Auditoría de la home (2026-11-19, entrega A): cada botón de sección abre un mensaje con contexto, para que el chat
# no empiece con «¿qué necesitas?». Las rayas «___» no se mandan (datos.sin_huecos); el portada y el encabezado siguen con
# el mensaje general.
MENSAJES = {
    "obras": "Hola, vi sus jardines en la web y quiero cotizar el mío.\nColonia: ___\nMetros aprox.: ___",
    "opiniones": "Hola, quiero cotizar mi jardín.\nColonia: ___\nMetros aprox.: ___",
    "proceso": "Hola, les mando medidas y foto de mi espacio.\nColonia: ___\nMetros aprox.: ___",
    "precios": "Hola, quiero mi precio cerrado.\nServicio: ___\nColonia: ___\nMetros aprox.: ___",
    "faq": "Hola, tengo una pregunta: ___",
    "cierre": "Hola, quiero cotizar. Les mando medidas y foto del espacio.\nColonia: ___\nMetros aprox.: ___",
}

# Opiniones reales con nombre, publicadas con permiso (decisión del dueño, 2026-11-07): viven en datos.OPINIONES.
TESTIMONIOS = datos.OPINIONES

# Franja de temporada bajo la portada: se retira sola en postemporada (spec de Nochebuenas, §7).
_NB = datos.NOCHEBUENAS
TEMPORADA = None if _NB["modo"] == "postemporada" else {
    "aviso": "Temporada de Nochebuenas", "titulo": f"Nochebuenas {_NB['temporada']}", "estado": "Pedidos abiertos",
    # Dueño (2026-12-01): «Nochebuenas desde $75 en mayoreo» (el título del banner ya dice «Nochebuenas 2026»).
    "texto": f"Desde {dinero(min(p['precios'][1] for p in datos.nb_activos()))} en mayoreo",
    "cta": "Ver nochebuenas", "href": _NB["ruta"],
}

CONTENIDO = {
    "respuesta": respuestas.de("/"),  # SEO fase 1: respuesta directa bajo la portada
    "meta": META,
    "temporada": TEMPORADA,
    "jsonld": {"sitio": entidad.sitio(), "negocio": entidad.negocio(), "speakable": entidad.SPEAKABLE},
    "portada": {
        "kicker": f"Vivero y cuadrilla propia · Desde {datos.DESDE}",
        "h1": "Pasto, jardines y plantas en Tampico.",
        "lema": "Todo para tu jardín, en un solo lugar.",
        "lede": (f"Pasto San Agustín en rollo, diseño de jardines y {datos.VARIEDADES} variedades de plantas, en Tampico, "
                 "Madero y Altamira."),
        "etiqueta": {
            "codigo": "Pasto · 01", "aviso": f"Precios {datos.ANIO}", "nombre": "Pasto San Agustín",
            "cientifico": "Stenotaphrum secundatum", "antes": "San Agustín instalado · desde",
            # "con IVA" va en la banda del instalado; la fila de solo pasto no lo lleva (dueño, 2026-11-10).
            "monto": dinero(P["pasto_instalado_m2"]), "unidad": "/m² con IVA",
            # Decisión del dueño (2026-11-10): el instalado considera el terreno listo; la condición va pegada al precio.
            "cond": datos.TERRENO_LISTO_CORTO,
            "filas": (("Solo pasto, tú lo instalas", f"{dinero(P['pasto_solo_m2'])} /m²"),),
            "nota": (f"Ejemplo: 8 × 6 m = 48 m² instalado × {dinero(P['pasto_instalado_m2'])} = "
                     f"{dinero(48 * P['pasto_instalado_m2'])}."),
        },
        "mensaje": datos.MENSAJES["general"],
        "pos": "50% 32%",  # encuadre en celular: la camisa de la cuadrilla y los rollos (pliegue, auditoría 2026-11-19)
        "foto": {"src": f"{OBRA}/cuadrilla-tendiendo-pasto-san-agustin.webp",
                 "srcset": (f"{OBRA}/cuadrilla-tendiendo-pasto-san-agustin-640.webp 640w, "
                            f"{OBRA}/cuadrilla-tendiendo-pasto-san-agustin.webp 1024w"),
                 "sizes": "(min-width:1024px) 40vw, 100vw", "ancho": 1024, "alto": 1536,
                 # Entrega B: en celular, recorte horizontal ligero (la vertical de 177 KB se veía recortada a la mitad).
                 "movil": {"srcset": (f"{OBRA}/cuadrilla-tendiendo-pasto-san-agustin-movil-480.webp 480w, "
                                      f"{OBRA}/cuadrilla-tendiendo-pasto-san-agustin-movil-780.webp 780w"),
                           "sizes": "100vw", "hasta": 1023},
                 "alt": "Integrante de la cuadrilla de Viveros Terra tendiendo rollos de pasto San Agustín en un jardín.",
                 "numero": 1, "lugar": "Instalación de pasto en rollo · Tampico–Madero", "etapa": "Rollo de 40 × 60 cm"},
    },
    "que_hacemos": {
        "titulo": "¿Qué necesitas? Cada servicio con su precio.",
        "lede": ("Pasto, jardinería, plantas y obra para empresas: para que llegues a la plática sabiendo cuánto cuesta. "
                 "Donde dice “desde”, el total depende de tus metros y del terreno."),
        "items": (
            {"titulo": "Pasto natural", "servicio": "pasto-natural", "cotizar": "pasto",
             "href": "/pasto-en-rollo-tampico",
             # Auditoría de la home (2026-11-19, entrega B): miniaturas a su tamaño (300 px) en vez de la foto completa.
             "img": "/img/obra/indice/rollos-pasto-san-agustin-camioneta-300.webp", "ancho": 300, "alto": 300,
             "texto": (f"San Agustín en rollo, cortado para tu pedido. {dinero(P['pasto_solo_m2'])}/m² solo pasto; "
                       "instalado en un día."),
             "desde": dinero(P["pasto_instalado_m2"]), "unidad": "/m² instalado",
             "cond": datos.TERRENO_LISTO_CORTO},  # decisión del dueño (2026-11-10)
            {"titulo": "Pasto sintético", "servicio": "pasto-sintetico", "cotizar": "sintético",
             "href": "/pasto-sintetico",
             "img": "/img/obra/indice/toscana-28-1-300.webp", "ancho": 300, "alto": 300,
             "texto": (f"9 modelos con envío a todo México desde {datos.SINTETICO_NACIONAL_DESDE}. El envío se cobra por "
                       'rollo, según tu estado. <a href="/pasto-sintetico-tampico">En Tampico también lo instalamos</a>.'),
             "desde": dinero(P["sintetico_tienda_m2"]), "unidad": "/m² material"},
            {"titulo": "Diseño, mantenimiento y riego", "servicio": "jardin", "cotizar": "jardín",
             "href": "/mantenimiento-jardines-tampico",
             "img": "/img/obra/indice/mantenimiento-jardin-poda-tampico-300.webp", "ancho": 300, "alto": 300,
             "texto": (f'Plan Terra de <a href="/diseno-jardines-tampico">diseño</a> desde {dinero(P["diseno"])}. '
                       "Mantenimiento con poda, fertilización y control de plagas. "
                       f'<a href="/sistema-riego-tampico">Riego automático</a> desde {dinero(P["riego_m2"][0])}/m².'),
             "desde": dinero(P["mantenimiento_mes"]), "unidad": "/mes"},
            {"titulo": "Plantas y palmas", "servicio": "plantas", "cotizar": "plantas",
             "href": "/plantas-palmas-arboles-tampico",
             "img": "/img/obra/indice/palmas-en-costal-vivero-300.webp", "ancho": 300, "alto": 300,
             # SEO fase 2b (mapa §4a): el inicio enlaza la página del vivero desde el contenido.
             "texto": (f'{datos.VARIEDADES} variedades en el <a href="/vivero-tampico">vivero en Ciudad Madero</a>. '
                       "Las que sembramos nosotros llevan 30 días de "
                       "garantía de arraigo, con el riego indicado."),
             "desde": dinero(P["palma_desde"]), "unidad": "palma chica"},
            {"titulo": "Empresas y constructoras", "servicio": "empresas", "cotizar": "proyecto",
             "href": "/mayoreo-pasto-tampico",
             "img": "/img/obra/indice/sistema-riego-chorros-cruzados-300.webp", "ancho": 300, "alto": 300,
             "texto": (f"Mayoreo de pasto (solo pasto) desde {MINIMO} m², "
                       '<a href="/palmas-mayoreo-proyectos">palmas para proyectos</a>, mantenimiento recurrente y '
                       f"entrega por etapas. REPSE {datos.REPSE} y {datos.FACTURA}."),
             "desde": dinero(P["pasto_mayoreo_m2"]), "unidad": "/m² mayoreo"},
        ),
    },
    "medidor": {
        "titulo": "Mide tu patio. Te decimos cuánto cuesta.",
        "lede": "Pon el largo y el ancho de tu patio. Tu cálculo se manda solo al WhatsApp.",
    },
    "obras": {
        "titulo": "Jardines que hemos hecho en Tampico.",
        "lede": "Trabajos nuestros, con la etapa en que se tomó cada foto.",
        "figuras": (
            {"src": f"{OBRA}/terra/jardin-residencial-pasto-alberca.webp", "ancho": 1200, "alto": 918, "numero": 2,
             "srcset": (f"{OBRA}/terra/jardin-residencial-pasto-alberca-720.webp 720w, "
                        f"{OBRA}/terra/jardin-residencial-pasto-alberca.webp 1200w"),
             "sizes": "(min-width:900px) 60vw, 82vw",
             "alt": "Jardín residencial con pasto parejo alrededor de una alberca de forma libre, con palmeras y muro de piedra.",
             "lugar": "Jardín residencial con pasto", "etapa": "Terminado"},
            {"src": f"{OBRA}/pasto-san-agustin-recien-instalado.webp", "ancho": 640, "alto": 960, "numero": 3,
             "alt": "Pasto San Agustín recién instalado junto a un andador.", "lugar": "Después",
             "etapa": "Día de instalación"},
            {"src": f"{OBRA}/rollos-pasto-san-agustin-camioneta.webp", "ancho": 900, "alto": 1111, "numero": 4,
             "srcset": (f"{OBRA}/rollos-pasto-san-agustin-camioneta-560.webp 560w, "
                        f"{OBRA}/rollos-pasto-san-agustin-camioneta.webp 900w"),
             "sizes": "(min-width:900px) 30vw, 82vw",
             "alt": "Colaborador de Viveros Terra cargando rollos de pasto recién cortados en la camioneta, con una carretilla llena al frente.",
             "lugar": "Rollos recién cortados", "etapa": "En la camioneta de reparto"},
            {"src": f"{OBRA}/instalacion-tuberia-riego-jardin.webp", "ancho": 900, "alto": 600, "numero": 5,
             "alt": "Cuadrilla de Viveros Terra instalando tubería de riego en un jardín.", "lugar": "Riego automático",
             "etapa": "Instalación de tubería"},
            {"src": f"{OBRA}/palmas-en-costal-vivero.webp", "ancho": 640, "alto": 961, "numero": 6,
             "alt": "Palmas en costal listas para entrega en el patio del vivero.", "lugar": "Patio del vivero",
             "etapa": "Palmas para entrega"},
        ),
    },
    "opiniones": {
        "titulo": "Lo que dicen nuestros clientes en Tampico",
        "lede": f"{datos.CLIENTES} familias y empresas en Tamaulipas y Veracruz · {datos.GOOGLE}.",
        "items": TESTIMONIOS,
        # Decisión del dueño (2026-12-23): las cuatro de arriba se quedan y debajo van sus reseñas de Google.
        "google": datos.RESENAS_GOOGLE,
    },
    "proceso": {
        "titulo": "Cuatro pasos. Cada quien sabe qué le toca.",
        "lede": "Tú mandas la foto y riegas. Nosotros medimos, llevamos e instalamos.",
        "pasos": (
            {"titulo": "Nos mandas medidas y foto", "quien": "tu", "cuando": "Día 0 · por WhatsApp",
             "texto": f"Tu colonia, los metros aproximados y una foto del espacio. {datos.PROMESA}."},
            {"titulo": "Medimos y decidimos", "quien": "juntos", "cuando": "Visita para medir",
             "texto": (f"{datos.VISITA_COSTO_CORTO}. Recorremos el espacio contigo y, si hace falta tierra negra o "
                       f"nivelación, te decimos cuánto cuesta antes de empezar. {datos.ANTICIPO}")},
            {"titulo": "Instalamos en un día", "quien": "nosotros", "cuando": "Día de instalación",
             "texto": f"El pasto llega del campo {datos.LLEGADA_PASTO}, se corta para tu pedido y va directo a tu jardín."},
            {"titulo": "El primer riego", "quien": "tu", "cuando": "Días 1 a 20",
             "texto": (f"{datos.PRIMER_RIEGO} Si una sección no arraiga en {datos.ARRAIGO}, la reponemos sin costo, "
                       f'{datos.GARANTIA_TERRENO}, siguiendo el protocolo de riego (<a href="/protocolo-cuidados-pasto-san-agustin#garantia">condiciones de la garantía</a>).')},
        ),
    },
    "precios": {
        "titulo": f"Precios {datos.ANIO}: qué incluye y qué no.",
        "lede": (f"Precios con IVA, salvo el pasto sin instalar: {datos.PASTO_SIN_IVA[0].lower()}{datos.PASTO_SIN_IVA[1:]}. "
                 "Donde dice “desde”, el total depende de tus metros y del terreno: al medir te damos el precio cerrado."),
        "nota": ("En sombra profunda el San Agustín no prende. Si es tu caso, te lo decimos al medir, antes de que "
                 "compres el pasto.", f"Desde el vivero, {datos.CALLE_CORTA}"),
        "filas": (
            {"nombre": "Pasto San Agustín instalado", "unidad": "/m²", "precio": P["pasto_instalado_m2"], "desde": True,
             "rec": True, "detalle": (f"{datos.INSTALADO_INCLUYE} Tendido en un día; arraigo en {datos.ARRAIGO}.")},
            {"nombre": "Pasto San Agustín, solo el pasto", "unidad": "/m²", "precio": P["pasto_solo_m2"],
             "detalle": "Se corta para tu pedido. Recoges en el vivero o te lo llevamos. No lleva IVA."},
            {"nombre": "Mayoreo de pasto, solo pasto", "unidad": "/m²", "precio": P["pasto_mayoreo_m2"], "desde": True,
             "detalle": f"Pedidos de {MINIMO} m² o más, con entregas por etapas y factura {datos.FACTURA}. No lleva IVA."},
        ),
        "caption": (f'Precios {datos.ANIO}. {datos.PASTO_SIN_IVA}; los demás lo incluyen. {datos.TERRENO_LISTO}'),
        "mas": ("Ver la lista completa de precios", "/precios"),
    },
    "faq": {
        "titulo": "Lo que nos preguntan antes de empezar.",
        "preguntas": PREGUNTAS,
        "titulo_guias": "Guías para el clima de Tampico",
        "guias": (
            ("7 árboles para banqueta que no levantan el pavimento", "/blog/arboles-para-sembrar-en-banqueta"),
            ("Palma del viajero: guía de cuidados en Tampico", "/blog/cuidados-palma-del-viajero-ravenala"),
            ("Pasto San Agustín o japonés: cuál conviene en Tampico", "/blog/pasto-san-agustin-vs-japones"),
            ("Cuándo plantar pasto en Tampico: calendario mes a mes", "/blog/cuando-plantar-pasto-tampico-calendario"),
            ("12 plantas resistentes a la sal del Golfo en Tampico", "/blog/plantas-resistentes-sal-golfo-tampico"),
            ("Riego automático: tipos, costo y cuándo conviene", "/blog/sistema-riego-automatizado-tampico"),
        ),
    },
    "cobertura": {
        "titulo": "Jardinería en Tampico, Madero, Altamira y la Huasteca.",
        "lede": ("Pasto en rollo, diseño de jardines, riego y mantenimiento en toda la zona conurbada; en la Huasteca, "
                 "por proyecto."),
        "zonas": datos.ZONAS, "por_proyecto": datos.ZONAS_POR_PROYECTO,
    },
    "cierre": {
        "titulo": f"Mándanos medidas y foto. {datos.PROMESA}.",
        "lede": "Tu colonia, los metros aproximados y qué quieres hacer.",
        "visita": f"Si hace falta, agendamos una visita para medir y cotizar. {datos.VISITA_COSTO}",
        "mensaje": MENSAJES["cierre"],
    },
}

# Elemento de la home anterior → elemento nuevo que lo cubre, o motivo de su retiro (tests/paridad/index.json).
SERVICIOS_EN_INDICE = "Ahora es una fila del índice “¿Qué necesitas? Cada servicio con su precio.”, con su precio."
PRECIOS_EN_LISTA = ("Tierra negra y tezontle siguen con su precio en la lista completa de /precios, enlazada bajo la tabla "
                    "del pasto (auditoría de la home, 2026-11-19).")
GUIA_EN_LISTA = "Sigue enlazada desde la lista “Guías para el clima de Tampico”, con el mismo texto de enlace."
PASOS_VIEJOS = "Los 5 pasos genéricos se reemplazan por los 4 pasos con NOSOTROS / TÚ / JUNTOS (spec §4.1)."
SIN_GRATIS = ("Decía “Cotización gratis hoy”: la home ya no dice “gratis” (spec del hero, 2026-11-09, §2); ahora dice "
              "“Precios a la vista” (sin “con IVA”: el pasto sin instalar no lo lleva) y la promesa en horario.")
SIN_MIGAS = ("SEO fase 0 (2026-11-10): la home no es una ruta. Su BreadcrumbList (con sus ListItem) enumeraba cinco "
             "secciones del menú (Inicio › Pasto › Plantas › Diseño › Catálogo) y Google pintaba esa lista como si fuera "
             "la jerarquía de la página.")
PARIDAD = {
    "meta": {"description": (DESCRIPCION, SIN_GRATIS), "og:description": (DESCRIPCION, SIN_GRATIS)},
    "jsonld": {"BreadcrumbList": SIN_MIGAS, "ListItem": SIN_MIGAS},
    "reemplazos": {
        # SEO fase 2c (2026-11-11, mapa §2 G9): el artículo de «¿conviene?» se fusionó con 301 en la guía de riego.
        "/blog/sistema-riego-automatico-conviene-tampico": "/blog/sistema-riego-automatizado-tampico",
        "Jardinería en Tampico, pasto en rollo y vivero desde 2007.": "Pasto, jardines y plantas en Tampico.",
        "¿Cuánto cuesta tu jardín?": "Mide tu patio. Te decimos cuánto cuesta.",
        "Todo lo que tu jardín necesita, en un solo lugar": "¿Qué necesitas? Cada servicio con su precio.",
        "Pasto en Rollo San Agustín": "Pasto natural",
        "Diseño de Jardines": "Diseño, mantenimiento y riego",
        "Sistema de riego automatizado": "Diseño, mantenimiento y riego",
        "Mantenimiento Profesional": "Diseño, mantenimiento y riego",
        "Plantas, palmas y árboles": "Plantas y palmas",
        "Empresa / Comercial": "Empresas y constructoras",
        "Proyecto B2B": "Empresas y constructoras",
        "¿Proyecto grande o mayoreo?": "Empresas y constructoras",
        "Jardines que hemos hecho en Tampico": "Jardines que hemos hecho en Tampico.",
        "Así de fácil es trabajar con nosotros": "Cuatro pasos. Cada quien sabe qué le toca.",
        "Nos escribes": "Nos mandas medidas y foto",
        "Preguntas frecuentes sobre pasto y jardinería en Tampico": "Lo que nos preguntan antes de empezar.",
        "Tu jardín ideal está a un mensaje de distancia": "Mándanos medidas y foto. Respondemos en menos de 1 hora en horario.",
        "Cotización por WhatsApp": "Mándanos medidas y foto. Respondemos en menos de 1 hora en horario.",  # sin formulario por correo (dueño)
        "Cobertura de Servicio en Tamaulipas y Veracruz": "Jardinería en Tampico, Madero, Altamira y la Huasteca.",
    },
    "retirados": {
        "Viveros Terra: vivero y empresa de jardinería en Tampico y Madero desde 2007": (
            "El párrafo de entidad pasa al lede de la portada y al cuadro de datos; la página de entidad es /nosotros "
            "(Etapa 3)."),
        "Residencial": "La bifurcación por cliente es ahora el índice de cinco rutas con precio (spec §3.3).",
        "Antes y después de instalar pasto en Tampico": (
            "El deslizador y su contador “Respondemos en 2:00 hrs” (promesa vieja) se retiran; el después queda como "
            "Fig. 03."),
        "Cotización rápida": PASOS_VIEJOS,
        "Agendamos": PASOS_VIEJOS,
        "Instalación": PASOS_VIEJOS,
        "Jardín listo": PASOS_VIEJOS,
        "¿Por qué elegir Viveros Terra?": "Sus cifras quedan en el cuadro de datos y en la línea de prueba (desde 2007, "
                                          "+1,500 instalaciones, 4.6 en Google).",
        "Conocimiento del clima local": "Queda en la respuesta “¿Qué pasto es mejor para el clima de Tampico?”.",
        "Servicio integral, una sola empresa": "Lo dice el índice de cinco rutas.",
        "Respuesta en menos de 1 hora en horario": "Es la promesa única debajo de cada CTA.",
        "Materiales para jardín en Tampico": "Tierra negra y tezontle van en la lista completa de /precios; los cuatro "
                                             "materiales siguen en el menú y en el pie.",
        "Pasto San Agustín": SERVICIOS_EN_INDICE,
        "Tierra Negra Vegetal": PRECIOS_EN_LISTA,
        "Tezontle Rojo": PRECIOS_EN_LISTA,
        "Mármol y Piedra": "Mármol blanco y piedra bola siguen en el menú y en el pie.",
        "7 árboles para banqueta que no levantan el pavimento": GUIA_EN_LISTA,
        "Palma del viajero: guía de cuidados en Tampico": GUIA_EN_LISTA,
        "Pasto San Agustín o japonés: cuál conviene en Tampico": GUIA_EN_LISTA,
        "Cuándo plantar pasto en Tampico: calendario mes a mes": GUIA_EN_LISTA,
        "12 plantas resistentes a la sal del Golfo en Tampico": GUIA_EN_LISTA,
        "¿Conviene el riego automático en Tampico?": GUIA_EN_LISTA,
        "¿Cuánto ahorra un sistema de riego automatizado?": "Vive en /sistema-riego-tampico; la home deja 6 preguntas "
                                                            "(spec §3.3).",
        "¿Hacen envíos de pasto fuera de Tampico?": "Respondida en /pasto-en-rollo-tampico (“¿Hacen entrega fuera de "
                                                    "Tampico?”).",
        "$0": "Era el marcador vacío del cotizador viejo (“$0 – $0”).",
        # Auditoría de la home (2026-11-19, entrega B): la home deja las 3 filas del pasto; el resto, en /precios.
        "$1,500": PRECIOS_EN_LISTA, "$200": PRECIOS_EN_LISTA, "$90": PRECIOS_EN_LISTA,
    },
}
# Lo que cambia en el hero frente a la captura (encabezados, precios y enlaces siguen en tests/test_paridad.py).
PARIDAD["hero"] = ('Entrega A de experiencia (2026-11-10), hero de marca: la portada usa el componente común (mismas piezas, mismos textos y mismo aspecto; clases vt-portada__*).')

# Lo que cambia por la decisión del dueño del 2026-11-10 (terreno listo y garantía de arraigo).
PARIDAD["terreno"] = 'decisión del dueño 2026-11-10: el instalado considera terreno listo; trabajos previos se cotizan aparte: etiqueta y fila «Pasto natural» con datos.TERRENO_LISTO_CORTO; «En corto», FAQ de precio y leyenda de la tabla con datos.TERRENO_LISTO; fila del instalado con datos.INSTALADO_INCLUYE. decisión del dueño 2026-11-10: la garantía de arraigo aplica con terreno listo: el paso «El primer riego» suma datos.GARANTIA_TERRENO.'
