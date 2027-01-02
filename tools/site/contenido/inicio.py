"""Contenido de la home (/). Solo datos: la plantilla es tools/site/plantillas/inicio.py.

Rediseño completo elegido por el dueño el 2026-12-24 (segunda propuesta): una sola familia tipográfica, fotos reales con
su colonia y cada servicio se cotiza en su renglón. Los datos salen de datos.py. Título, descripción,
canonical, Open Graph y JSON-LD de negocio se conservan como estaban publicados (los títulos se reescriben en la
Etapa 3 y el grafo único llega en la Etapa 4). Sin BreadcrumbList ni hreflang (SEO fase 0, 2026-11-10): la home no
es una ruta y el sitio tiene un solo idioma. PARIDAD dice a dónde fue cada encabezado, pregunta, precio o enlace de la
página anterior que ya no aparece igual (prueba: tools/site/tests/test_paridad.py).
"""
import datos
from contenido import respuestas
import entidad
from componentes import dinero, garantia_pasto
import data  # noqa: E402 (componentes pone tools/pasto en sys.path)
import mensualidades  # noqa: E402

P = datos.PRECIOS
MINIMO = P["pasto_mayoreo_minimo_m2"]
SINTETICO_DESDE_T2 = 10  # m²: segundo precio por volumen, igual que TIER2_MIN_M2 de tienda-pasto.js (test_inicio.py)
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
    # Rediseño (2026-12-24): era la nota junto a la tabla de precios.
    ("¿Sirve el pasto si mi patio tiene sombra?",
     "En sombra profunda el San Agustín no prende. Mándanos una foto y, si es tu caso, te lo decimos antes de que compres el pasto."),
)

# Rediseño de la home (aprobado por el dueño, 2026-12-24): portada, cotizadores y cierre. Los cotizadores arman su propio
# mensaje (public/js/vt-inicio.js); sin JavaScript, cada botón abre el mensaje de datos.MENSAJES de su servicio.
MENSAJES = {
    "portada": "Hola, quiero cotizar. Les mando qué necesito, las medidas y mi colonia.",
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

INICIO = "/img/inicio"
SINTETICO = min(data.MODELOS, key=lambda m: m["rollo"])  # el más económico: el que cotiza la home

# Precios que lee public/js/vt-inicio.js (data-precios): el JS no guarda ninguno.
PRECIOS_JS = {
    "natural": {"instalado": P["pasto_instalado_m2"], "solo": P["pasto_solo_m2"], "mayoreo": P["pasto_mayoreo_m2"],
                "minimo": MINIMO, "incluye": datos.INSTALADO_INCLUYE},
    "sintetico": {"modelo": SINTETICO["nombre"], "t1": SINTETICO["t1"], "t2": SINTETICO["t2"],
                  "rollo": SINTETICO["rollo"], "desdeT2": SINTETICO_DESDE_T2, "rolloM2": data.ROLLO_M2,
                  "minimoPedido": data.MIN_SHOWROOM_M2, "minimoEnvio": data.MIN_NACIONAL_M2,
                  "instalado": P["sintetico_instalado_m2"][0]},
    "jardin": {"mantenimiento": P["mantenimiento_mes"], "diseno": P["diseno"], "riego": list(P["riego_m2"]),
               "garantiaRiego": datos.GARANTIA_RIEGO},
}

CONTENIDO = {
    "respuesta": respuestas.de("/"),  # SEO fase 1: respuesta directa, ahora al empezar las preguntas
    "meta": META,
    "temporada": TEMPORADA,
    "jsonld": {"sitio": entidad.sitio(), "negocio": entidad.negocio(), "speakable": entidad.SPEAKABLE},
    "portada": {
        "h1": "Pasto, jardines y plantas en Tampico",
        "lede": (f"Vivero en Ciudad Madero con cuadrilla propia desde {datos.DESDE}. Vendemos el pasto, lo instalamos y "
                 "cuidamos tu jardín."),
        "precio": ("Pasto instalado, desde", dinero(P["pasto_instalado_m2"]), ("por m², con IVA,", "con terreno listo")),
        # Decisión del dueño (2026-11-10): el instalado considera el terreno listo; la condición va junto al precio y
        # se explica bajo el botón, con el precio del pasto solo.
        "cond": datos.TERRENO_LISTO_CORTO,
        "solo": f"Solo el pasto: {dinero(P['pasto_solo_m2'])} por m², no lleva IVA.",
        "mensaje": MENSAJES["portada"],
        "foto": {"src": f"{INICIO}/jardin-pasto-alberca.webp", "ancho": 1200, "alto": 918,
                 "movil": {"srcset": (f"{INICIO}/jardin-pasto-alberca-movil-600.webp 600w, "
                                      f"{INICIO}/jardin-pasto-alberca-movil-750.webp 750w"),
                           "sizes": "100vw", "hasta": 899},
                 "alt": ("Jardín residencial con pasto parejo alrededor de una alberca, con palmas y muro de piedra.")},
    },
    "cotizar": {
        "titulo": "¿Qué necesitas?",
        "lede": ("Toca un servicio y cotízalo aquí mismo. Precios con IVA, salvo el pasto sin instalar y las plantas."),
        "mas": ("Ver la lista completa de precios", "/precios"),
        "servicios": (
            {"clave": "natural", "servicio": "pasto-natural", "nombre": "Pasto natural",
             "sub": "Instalado, con terreno listo", "desde": dinero(P["pasto_instalado_m2"]), "unidad": "por m²",
             "img": f"{INICIO}/servicio-pasto-natural.webp",
             "enlaces": (("Pasto en rollo", "/pasto-en-rollo-tampico"), ("Tierra negra", datos.TIERRA_NEGRA_RUTA),
                         ("Cuidados del pasto", "/protocolo-cuidados-pasto-san-agustin"))},
            {"clave": "sintetico", "servicio": "pasto-sintetico", "nombre": "Pasto sintético",
             "sub": f"Solo material, en rollo de {data.ROLLO_M2} m²", "desde": dinero(SINTETICO["rollo"]), "unidad": "por m²",
             "img": f"{INICIO}/servicio-pasto-sintetico.webp",
             "enlaces": ((f"Ver los {len(data.MODELOS)} modelos", "/pasto-sintetico"),
                         ("Instalación en Tampico", "/pasto-sintetico-tampico"),
                         ("Para perros", "/pasto-sintetico/perros"),
                         ("Cuántos rollos necesito", "/pasto-sintetico/cuantos-rollos"))},
            {"clave": "jardin", "servicio": "jardin", "nombre": "Mantenimiento y jardín", "sub": "También diseño y riego",
             "desde": dinero(P["mantenimiento_mes"]), "unidad": "al mes",
             "img": f"{INICIO}/servicio-mantenimiento-jardin.webp",
             "enlaces": (("Planes de mantenimiento", "/mantenimiento-jardines-tampico"),
                         ("Diseño de jardines", "/diseno-jardines-tampico"),
                         ("Riego automático", "/sistema-riego-tampico"))},
            {"clave": "plantas", "servicio": "plantas", "nombre": "Plantas y palmas",
             "sub": f"Más de {datos.VARIEDADES.lstrip('+')} variedades", "desde": dinero(P["palma_desde"]),
             "unidad": "palma chica", "img": f"{INICIO}/servicio-plantas-palmas.webp",
             "enlaces": (("Ver todas", "/plantas-palmas-arboles-tampico"), ("Palmas", "/palmas-tropicales-tampico"),
                         ("Plantas para jardín", "/plantas-para-jardin-tampico"),
                         ("De interior", "/plantas-de-interior-tampico"),
                         ("Árboles ornamentales", "/arboles-ornamentales-tampico"),
                         ("Árboles para banqueta", "/arboles-para-banqueta-tampico"),
                         ("Vivero en Ciudad Madero", "/vivero-tampico"))},
            {"clave": "empresas", "servicio": "empresas", "nombre": "Empresas", "sub": f"Pasto desde {MINIMO} m², palmas y riego",
             "desde": dinero(P["pasto_mayoreo_m2"]), "unidad": "por m²", "img": f"{INICIO}/servicio-empresas.webp",
             "enlaces": (("Mayoreo de pasto", "/mayoreo-pasto-tampico"), ("Palmas para proyectos", "/palmas-mayoreo-proyectos"),
                         ("Áreas verdes para empresas", "/empresas"))},
        ),
        "plantas": (("palma areca", "Palma areca", P["palma_desde"]), ("coco plumoso", "Coco plumoso", P["palma_desde"]),
                    ("flamboyán", "Flamboyán", P["flamboyan"]), ("palma real", "Palma real", P["palma_real"])),
        "foto_riego": {"src": f"{INICIO}/instalacion-riego-cuadrilla.webp", "ancho": 675, "alto": 900,
                       "alt": ("Dos personas de la cuadrilla con chaleco de Viveros Terra instalan tubería de riego en un "
                               "jardín.")},
    },
    # Fotos del dueño (avisos con trabajos reales, 2026-12-23), con la colonia o ciudad que él dio.
    "obras": {
        "titulo": "Trabajos nuestros en la zona de Tampico",
        "fotos": (
            {"img": "pasto-sintetico-alberca-altamira", "lugar": "Quinta en Altamira", "que": "Pasto sintético de 28 mm",
             "alt": "Alberca de forma ovalada rodeada de pasto sintético, con palapa al fondo."},
            # Lugares dados por el dueño el 2026-12-25.
            {"img": "pasto-natural-jardin-aguila-tampico", "lugar": "Col. Águila, Tampico", "que": "Pasto natural en instalación",
             "alt": "Franja de pasto natural recién tendida junto a la tierra preparada de un jardín."},
            {"img": "palma-real-velamar", "lugar": "Fracc. Velamar", "que": "Palma real recién plantada",
             "alt": "Palmas reales recién plantadas en el jardín de una casa, con el mar al fondo."},
            {"img": "riego-institucion-educativa-altamira", "lugar": "Institución educativa, Altamira", "que": "Sistema de riego",
             "alt": "Tres aspersores cruzan sus chorros sobre un campo de pasto.", "ancho": 1200, "alto": 580},
            {"img": "patio-sintetico-palmas-lomas-del-chairel", "lugar": "Lomas del Chairel, Tampico",
             "que": "Pasto sintético en instalación",
             "alt": "Patio de una casa con pasto sintético recién tendido y palmas al fondo."},
            {"img": "patio-olivo-negro-el-ojital-tampico", "lugar": "El Ojital, Tampico", "que": "Olivo negro y plantas",
             "alt": "Patio con un olivo negro y plantas bajas junto a un muro blanco."},
            {"img": "jardinera-alberca-haciendas-del-rul", "lugar": "Haciendas del Rul", "que": "Jardinera junto a la alberca",
             "alt": "Jardinera con helechos y plantas moradas frente a un muro de piedra clara."},
            # Foto del dueño (2027-01-02); el patio de Lomas del Chairel pasó a cuadrado para que la cuadrícula cierre.
            {"img": "jardinera-terminada-aguila-tampico", "lugar": "Col. Águila, Tampico", "que": "Jardinera terminada",
             "alt": "Jardinera de piedra con plantas de hoja grande y helechos junto a una alberca."},
            {"img": "azotea-pasto-sintetico-petrolera-tampico", "lugar": "Col. Petrolera, Tampico",
             "que": "Azotea con sintético", "alt": "Azotea cubierta con pasto sintético, pérgola y hamaca."},
            {"img": "olivos-negros-maceta-petrolera-chairel", "lugar": "Petrolera Chairel", "que": "Olivos negros en maceta",
             "alt": "Dos olivos negros en macetas de concreto."},
            {"img": "ixoras-municipio-de-tampico", "lugar": "Municipio de Tampico", "que": "Entrega de ixoras",
             "ancho": 1125, "alto": 619,
             "alt": "Personal de Servicios Públicos de Tampico recibe ixoras rojas en bolsa en el vivero."},
        ),
        "clientes": "También nos han contratado",
    },
    "opiniones": {
        "titulo": "Lo que dicen nuestros clientes en Tampico",  # título protegido (dueño, 2026-11-07; test_paridad.py)
        "items": TESTIMONIOS,
        # Decisión del dueño (2026-12-23): las cuatro de arriba se quedan y debajo van sus reseñas de Google.
        "google": datos.RESENAS_GOOGLE,
    },
    "proceso": {
        "titulo": "Cómo se instala tu pasto",
        "pasos": (
            ("Nos mandas medidas y foto", "Tú", "Por WhatsApp, con tu colonia."),
            ("Medimos y te damos el precio cerrado", "Juntos",
             f"Si hace falta tierra negra o nivelar, lo sabes antes de empezar. {datos.VISITA_COSTO_CORTO}. Se aparta con un "
             "anticipo."),
            ("Instalamos en un día", "Nosotros", f"El pasto llega del campo {datos.LLEGADA_PASTO}, cortado para tu pedido."),
            ("Riegas 20 días", "Tú", f"{datos.PRIMER_RIEGO} {garantia_pasto()}"),
        ),
        "foto": {"src": f"{INICIO}/cuadrilla-pasto-plaza-con-fuente.webp", "ancho": 1000, "alto": 705,
                 "srcset": (f"{INICIO}/cuadrilla-pasto-plaza-con-fuente-640.webp 640w, "
                            f"{INICIO}/cuadrilla-pasto-plaza-con-fuente.webp 1000w"),
                 "sizes": "(min-width:900px) 46vw, 100vw",
                 "alt": "Cuadrilla con chaleco junto a pasto recién tendido en una plaza con fuente.",
                 "pie": "Pasto recién tendido en una plaza"},
        "boton": "Mandar medidas y foto",
    },
    "faq": {
        "titulo": "Preguntas sobre pasto y jardinería en Tampico",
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
    "cobertura": {"titulo": "Jardinería en Tampico, Madero, Altamira y la Huasteca",
                  "zonas": datos.ZONAS, "por_proyecto": datos.ZONAS_POR_PROYECTO},
    "cierre": {
        "titulo": "Mándanos una foto de tu espacio",
        "lede": "Con tu colonia y los metros aproximados te damos precio.",
        "boton": "Mandar foto por WhatsApp",
        "mensaje": MENSAJES["cierre"],
        "vivero": "O ven al vivero",
    },
}

# Elemento de la home anterior → elemento nuevo que lo cubre, o motivo de su retiro (tests/paridad/index.json).
SERVICIOS_EN_INDICE = "Ahora es un renglón de “¿Qué necesitas?”, con su precio."
PRECIOS_EN_LISTA = ("Tierra negra y tezontle siguen con su precio en la lista completa de /precios, enlazada bajo los "
                    "cotizadores (rediseño, 2026-12-24).")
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
        "Jardinería en Tampico, pasto en rollo y vivero desde 2007.": "Pasto, jardines y plantas en Tampico",
        "¿Cuánto cuesta tu jardín?": "¿Qué necesitas?",
        "Todo lo que tu jardín necesita, en un solo lugar": "¿Qué necesitas?",
        "Pasto en Rollo San Agustín": "Pasto natural",
        "Diseño de Jardines": "Mantenimiento y jardín",
        "Sistema de riego automatizado": "Mantenimiento y jardín",
        "Mantenimiento Profesional": "Mantenimiento y jardín",
        "Plantas, palmas y árboles": "Plantas y palmas",
        "Empresa / Comercial": "Empresas",
        "Proyecto B2B": "Empresas",
        "¿Proyecto grande o mayoreo?": "Empresas",
        "Jardines que hemos hecho en Tampico": "Trabajos nuestros en la zona de Tampico",
        "Así de fácil es trabajar con nosotros": "Cómo se instala tu pasto",
        "Nos escribes": "Nos mandas medidas y foto",
        "Preguntas frecuentes sobre pasto y jardinería en Tampico": "Preguntas sobre pasto y jardinería en Tampico",
        "Tu jardín ideal está a un mensaje de distancia": "Mándanos una foto de tu espacio",
        "Cotización por WhatsApp": "Mándanos una foto de tu espacio",  # sin formulario por correo (dueño)
        "Cobertura de Servicio en Tamaulipas y Veracruz": "Jardinería en Tampico, Madero, Altamira y la Huasteca",
    },
    "retirados": {
        "Viveros Terra: vivero y empresa de jardinería en Tampico y Madero desde 2007": (
            "El párrafo de entidad pasa a la entrada de la portada y a «En corto»; la página de entidad es /nosotros "
            "(Etapa 3)."),
        "Residencial": "La bifurcación por cliente es ahora el índice de cinco rutas con precio (spec §3.3).",
        "Antes y después de instalar pasto en Tampico": (
            "El deslizador y su contador “Respondemos en 2:00 hrs” (promesa vieja) se retiran; los trabajos van con su "
            "colonia en «Trabajos nuestros»."),
        "Cotización rápida": PASOS_VIEJOS,
        "Agendamos": PASOS_VIEJOS,
        "Instalación": PASOS_VIEJOS,
        "Jardín listo": PASOS_VIEJOS,
        "¿Por qué elegir Viveros Terra?": "Sus cifras quedan en la portada (desde 2007 y 4.6 en Google) y en las "
                                          "preguntas (+1,500 instalaciones).",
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
PARIDAD["rediseno"] = ("Rediseño completo elegido por el dueño el 2026-12-24: portada con foto real y el precio del instalado, cinco servicios que "
                       "se cotizan en su renglón (sustituyen al índice, al Medidor y a la tabla del pasto), trabajos con su colonia, las "
                       "mismas opiniones y reseñas, y preguntas con zonas y guías plegadas. El lema de la portada se retira con él.")

# Lo que cambia por la decisión del dueño del 2026-11-10 (terreno listo y garantía de arraigo).
PARIDAD["terreno"] = ("Decisión del dueño 2026-11-10: el instalado considera terreno listo; los trabajos previos se cotizan aparte. En la "
                      "portada, datos.TERRENO_LISTO_CORTO; en «En corto» y la pregunta de precio, datos.TERRENO_LISTO; en el "
                      "cotizador, datos.INSTALADO_INCLUYE; en el paso del riego, la garantía completa con su condición.")
