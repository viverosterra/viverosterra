"""Contenido del hub /pasto-sintetico (tienda nacional). Solo datos: la plantilla es tools/site/plantillas/tienda_hub.py.

Modelos, zonas y fletes salen de tools/pasto/data.py y las ciudades de tools/pasto/ciudades.py. Título, descripción,
canonical, Open Graph, ItemList de Product y migas son los que publicaba tools/pasto/hub.py; FAQPage sale de las
preguntas visibles. PARIDAD: tests/test_paridad.py.
"""
import componentes_tienda as t
import data
import datos
from ciudades import CIUDADES
from componentes import dinero
from contenido import seo
from contenido import respuestas
from contenido.ficha import PASOS
from esquema import breadcrumb_schema, product_schema

SITE = data.SITE
URL = f"{SITE}/pasto-sintetico"
BARATO = t.barato()
DEFAULT = data.BY_SLUG["toscana-28"]
DESDE = dinero(BARATO["rollo"])
FLETE_MIN = dinero(min(data.ZONAS.values()))
TITULO = f"Comprar Pasto Sintético desde {DESDE}/m² con Envío a México"
DESCRIPCION = (f"Compra pasto sintético en línea desde {DESDE}/m²: {len(data.MODELOS)} modelos de 10 a 40 mm, factura {datos.FACTURA} y envío a todo "
               "México. Cotiza tu rollo.")
GAL = t.GAL

PREGUNTAS = (
    ("¿Cuánto cuesta el pasto sintético con envío?",
     f"El material cuesta de {DESDE} a {dinero(max(m['rollo'] for m in data.MODELOS))}/m² en rollo, según el modelo. El "
     f"envío se suma por rollo según tu estado: {dinero(data.ZONAS['A'])} en Centro y Occidente, "
     f"{dinero(data.ZONAS['B'])} en Norte, Golfo y Sur, y {dinero(data.ZONAS['C'])} en Sureste y fronteras. El cotizador "
     'de esta página calcula tu total estimado. Más detalle en la <a href="/blog/cuanto-cuesta-pasto-sintetico-mexico">'
     "guía de precios</a>."),
    ("¿Cuál es la compra mínima?",
     f"Para envío nacional el mínimo es {data.MIN_NACIONAL_M2} m², medio rollo. En el vivero de Cd. Madero puedes "
     f"comprar desde {data.MIN_SHOWROOM_M2} m² sin flete."),
    ("¿Cuánto tarda el envío?",
     "De 3 a 5 días hábiles después de confirmar tu pago, según el destino. Te compartimos la guía de rastreo."),
    ("¿Cómo pago?",
     "Por transferencia bancaria o con link de pago con tarjeta de débito o crédito. El pedido se embarca al confirmar el "
     "pago."),
    ("¿Dan factura?", f"Sí. Emitimos factura {datos.FACTURA} para persona física o moral en todos los pedidos."),
    ("¿Qué modelo me conviene?",
     "Toscana 28 es buena opción para jardines familiares. Para poco uso o presupuesto ajustado, Toscana 18. Para "
     "perros y pisoteo diario, Irlanda 25 o Capri 20. Para el look más natural, los de 35 mm: Japonés, Mónaco y Bali. Para la fibra más alta, Dubái 40."),
    ("¿Puedo instalarlo yo mismo?",
     f"Sí. Un jardín de {data.MIN_NACIONAL_M2} a {data.ROLLO_M2} m² se instala en un día. Te mandamos la guía de instalación con el pedido. En Tampico, "
     "Madero y Altamira también ofrecemos instalación profesional. Aquí está la "
     '<a href="/blog/como-instalar-pasto-sintetico">guía paso a paso</a>.'),
    ("¿Qué incluye un rollo?",
     f"Un rollo mide 2 m de ancho por 25 m de largo: {data.ROLLO_M2} m². Puedes pedir desde {data.MIN_NACIONAL_M2} m² y te "
     "enviamos el corte."),
    ("¿Pasto sintético y pasto artificial son lo mismo?",
     "Sí. También se le dice césped artificial o césped sintético. Es el mismo producto: lo que debes comparar es la altura, el "
     "peso por m², la garantía y el precio con envío."),
    ("¿Hacen instalación fuera de Tampico?",
     "A nivel nacional enviamos solo el material, con guía de instalación. La instalación profesional es solo en "
     "Tampico, Ciudad Madero y Altamira."),
)

DIY = (
    {"titulo": "Nivela y compacta", "quien": "tu", "cuando": "Paso 1",
     "texto": "Retira el pasto viejo, empareja el terreno y compáctalo."},
    {"titulo": "Base drenante", "quien": "tu", "cuando": "Paso 2",
     "texto": "Extiende y compacta grava fina o polvo de piedra para que drene."},
    {"titulo": "Extiende y clava", "quien": "tu", "cuando": "Paso 3",
     "texto": "Coloca el rollo, déjalo reposar, corta a medida y fija el perímetro."},
    {"titulo": "Une los tramos", "quien": "tu", "cuando": "Paso 4",
     "texto": "Junta los rollos con cinta de unión y adhesivo, con la fibra en la misma dirección."},
    {"titulo": "Cepilla", "quien": "tu", "cuando": "Paso 5",
     "texto": "Cepilla a contrapelo para levantar la fibra y darle aspecto natural."},
)

# Auditoría por página (2026-11-20): copia de 720 px de la misma foto y sizes al ancho real en celular (~91vw).
OBRAS = tuple({"src": f"{GAL}/{n}-sm.webp", "srcset": t.srcset_obra(n, w),
               "sizes": "(min-width: 1024px) 400px, 92vw", "ancho": w, "alto": h, "alt": alt, "numero": i,
               "lugar": cap, "etapa": "Obra con pasto sintético"}
              for i, (n, w, h, alt, cap) in enumerate(data.OBRAS, 2))

CONTENIDO = {
    "respuesta": respuestas.de("/pasto-sintetico"),  # SEO fase 1: respuesta directa bajo la portada
    "tipo": "tienda",
    "meta": {
        "title": TITULO, "description": DESCRIPCION, "robots": "index, follow, max-image-preview:large", "canonical": URL,
        "og": (("og:type", "website"), ("og:site_name", datos.NOMBRE), ("og:url", URL), ("og:title", TITULO),
               ("og:description", DESCRIPCION), ("og:image", f"{SITE}{GAL}/obra-residencial-tampico.webp"),
               ("og:locale", "es_MX")),
        "twitter": (("twitter:card", "summary_large_image"),),
    },
    "jsonld": (
        breadcrumb_schema([("Inicio", SITE), ("Pasto Sintético", URL)]),
        {"@type": "ItemList", "name": "Modelos de pasto sintético residencial con envío a todo México",
         "numberOfItems": len(data.MODELOS),
         "itemListElement": [{"@type": "ListItem", "position": i, "item": product_schema(m)}
                             for i, m in enumerate(data.MODELOS, 1)]},
    ),
    "migas": (("Inicio", "/"), ("Pasto sintético", None)),
    "portada": {
        "kicker": "Tienda · Envío a todo México",
        # Dueño, 2026-12-28: «9 modelos y llegan en 3 a 5 días hábiles» (antes: «en existencia, sujetos a disponibilidad»).
        "existencia": f"{len(data.MODELOS)} modelos, llegan en 3 a 5 días hábiles.",
        "dato": f"Vendemos a todo México desde {datos.SINTETICO_NACIONAL_DESDE}",
        "h1": 'Pasto sintético <span class="vt-serif">con envío a todo México</span>',
        "rotulo_estado": "Precio puesto en tu puerta",
        "codigo": "Sintético",
        "pos": "50% 55%",
        "rollo": BARATO["rollo"],
        "nota_precio": f"+ envío desde {FLETE_MIN} por rollo. Elige tu estado para ver el precio puesto.",
        "mensualidades": 'Paga en mensualidades con tarjeta de crédito. <a href="#cotizador">Calcula tu plan</a>',
        "foto": {"src": f"{GAL}/obra-proyecto-03-sm.webp", "srcset": t.srcset_obra("obra-proyecto-03", 960),
                 "sizes": "(min-width: 1024px) 620px, 100vw", "ancho": 960,
                 "alto": 1280, "numero": 1, "alt": "Residencia con palmas y jardín de pasto sintético instalado",
                 "lugar": "Residencia con palmas", "etapa": "Proyecto con pasto de la colección"},
        "datos": (("Respuesta", "Menos de 1 hora", f"En horario: {datos.HORARIO}"),
                  ("Garantía", "3 a 8 años", "De fábrica, según el modelo"),
                  ("Devoluciones", "7 días", "Nuevo y sin cortar"), ("Factura", datos.FACTURA, "Persona física o moral"),
                  ("Vendemos a todo México", f"Desde {datos.SINTETICO_NACIONAL_DESDE}", "Llega en 3 a 5 días hábiles"),
                  ("Vivero", f"{datos.CALLE_CORTA}, Cd. Madero", f"Desde {datos.DESDE}")),
        "mensaje": datos.MENSAJES["pasto-sintetico"],
        "texto_modelos": f"Ver los {len(data.MODELOS)} modelos",
    },
    "modelos": {"titulo": "Modelos de pasto sintético de 10 a 40 mm",
                "lede": ("Ordenados por altura. A más altura y peso, más volumen y realismo. Todos se venden por rollo de "
                         "2 × 25 m con envío a todo México.")},
    "elegir": {"titulo": "¿Qué pasto sintético te conviene?"},
    "comparar": {"titulo": "¿Viste otro precio? Compáralo aquí",
                 "lede": ("Hay ofertas que esconden el flete en el precio por m². Compara el precio final, puesto en tu "
                          "casa, contra el nuestro en tu estado.")},
    "cotizador": {"titulo": "Precio del pasto sintético con envío a tu estado", "titulo_cotizador": "Cotizador",
                  "titulo_calculo": "Cómo se calcula",
                  "calculo": ("Material: m² por el precio del volumen que pidas",
                              f"Envío por rollo: {t.TARIFAS_TEXTO} según tu estado",
                              "Con 50 m² o más pagas precio de rollo completo",
                              "El flete exacto se confirma con tu dirección"),
                  "titulo_envio": "Costo de envío por estado",
                  "lede_envio": (f"El envío se cobra por rollo de {data.ROLLO_M2} m². Un pedido de {data.MIN_NACIONAL_M2} a "
                                 f"{data.ROLLO_M2} m² viaja en 1 rollo; de 51 a 100 m², en 2. En Tampico, Madero y Altamira puedes "
                                 "recoger en el vivero sin flete."),
                  "nota_envio": "Te confirmamos el costo exacto con tu código postal antes de pagar."},
    "ciudades": {"titulo": "Envíos a tu ciudad con precio puesto", "items": CIUDADES,
                 "lede": ("Precio puesto con el modelo más económico, envío incluido. Enviamos a los 32 estados; estas son "
                          "las ciudades con guía propia."),
                 "perros": ('¿Tienes perros? Lee <a href="/pasto-sintetico/perros">qué pasto sintético conviene para '
                            "mascotas</a>. Más guías: "  # entrega D del SEO nacional (2026-11-16)
                            '<a href="/pasto-sintetico/azotea">en azotea</a>, '
                            '<a href="/pasto-sintetico/alberca">para alberca</a>, '
                            '<a href="/pasto-sintetico/ancho-del-rollo">rollo de 2 m o de 3.66 m</a> y '
                            '<a href="/pasto-sintetico/vs-natural">sintético o natural</a>.')},
    "comparativa": {"titulo": "Comparativa de modelos por altura, peso y precio",
                    "nota": ("Rollos de 2 m de ancho, 50 m² por rollo. Precios por rollo completo con IVA incluido. El "
                             "envío se suma según tu estado.")},
    "obras": {"titulo": "Pasto sintético instalado en casas reales", "figuras": OBRAS,
              "nota": ("Con sombra total o donde se estanca el agua, primero hay que resolver el drenaje: si no, el "
                       "pasto sintético se ve mal en pocos meses. Te lo decimos antes de venderte.",
                       "Antes de comprar")},
    "pedido": {"titulo": "Cómo comprar pasto sintético en línea", "pasos": PASOS},
    "instalar": {"titulo": "Cómo instalar pasto sintético tú mismo", "pasos": DIY,
                 "lede": (f"Un jardín de {data.MIN_NACIONAL_M2} a {data.ROLLO_M2} m² se instala en un día. Estos son los cinco "
                          "pasos básicos."),
                 "guia": '<a href="/blog/como-instalar-pasto-sintetico">Ver la guía completa paso a paso</a>'},
    "faq": {"titulo": "Preguntas frecuentes sobre pasto sintético", "preguntas": PREGUNTAS},
    "cierre": {"titulo": "¿Estás en Tampico, Madero o Altamira?",
               "lede": (f'Visita el vivero en {datos.CALLE_CORTA}, Cd. Madero. Vendemos desde 2 m² sin flete e '
                        'instalamos en Tampico, Madero y Altamira: <a href="/pasto-sintetico-tampico">venta e '
                        'instalación en Tampico</a> · <a href="/pasto-sintetico-tampico#showroom">cómo llegar al '
                        "vivero</a>."),
               "mensaje": datos.MENSAJES["pasto-sintetico"]},
    "barra": {"nombre": "Pasto sintético · 11 modelos", "precio": f"Desde {DESDE}/m²", "rollo": BARATO["rollo"]},
    "default": DEFAULT,
}

M_VENDEDOR = ("SEO fase 1: el vendedor de cada producto es la entidad única #negocio por @id (antes, una Organization suelta "
              "con nombre, URL y teléfono en cada oferta).")
M_OFERTA_A = ("Entrega A del SEO nacional (2026-11-16): un Offer con precio por modelo (Google Shopping no acepta "
              "AggregateOffer en fichas de producto); los precios por cantidad van como UnitPriceSpecification.")
PARIDAD = {
    "jsonld": {"Organization": M_VENDEDOR, "AggregateOffer": M_OFERTA_A},
    "meta": seo.paridad(TITULO, DESCRIPCION),
    "reemplazos": {"Modelos de pasto sintético de 10 a 35 mm": "Modelos de pasto sintético de 10 a 40 mm"},
    "retirados": {},
}
# Lo que cambia en el hero frente a la captura (encabezados, precios y enlaces siguen en tests/test_paridad.py).
PARIDAD["hero"] = ('Entrega A de experiencia (2026-11-10), hero de marca: un solo botón de WhatsApp (alto, con sombra amarilla); el teléfono pasa de botón a enlace de texto; la línea «también» se reparte entre la fila de enlaces y la línea de confianza (promesa con horario, calificación de Google y dato propio); en celular la foto sube a la primera pantalla y la etiqueta muestra una fila (las demás siguen en la sección de precios). El precio puesto por estado va en la etiqueta colgada (antes, resaltador); «vendemos a todo México desde 2012» pasa a la línea de confianza y las mensualidades, a un enlace al cotizador.')
# Lo que cambia en los CTA y el recorrido frente a la captura (encabezados, precios y enlaces: tests/test_paridad.py).
PARIDAD["cta"] = 'Entrega B de experiencia (2026-11-10), CTA y recorrido: la barra de compra aparece al dejar el hero también con la lista vacía; barra, encabezado y hero llevan el estado elegido (reescritura 11), el cotizador usado o la lista; filas de WhatsApp tras «¿Cuál me conviene?», las ciudades, la comparativa y «Tu pedido»; prueba social junto al cotizador (opinión de pasto sintético y calificación de Google); «Mi lista» en todos los textos (reescritura 13) y aviso de mínimo con salida (reescritura 14).'
