"""Mensajes de WhatsApp propios de cada página, recuperados de los botones flotantes que había en main antes del shell.

El shell los usa en el menú, la barra móvil y el pie (paginas.contexto): así el chat llega diciendo qué leyó la persona.
Los textos son los de main; solo se corrigieron dos artículos que decían "Palma Cola de Zorro" por un copiar y pegar
(duranta y nortes) y los huecos vacíos se marcan con ___ como en datos.MENSAJES. La firma se agrega en datos.con_firma.
"""

# Servicios de jardín (Etapa 2c): la plantilla de main de cada portada, con los huecos marcados ___. Lo usan la portada y
# el cierre de la página (tools/site/contenido/) y, por RUTAS, el menú, la barra móvil y el pie.
SERVICIOS = {
    "/diseno-jardines-tampico": ("Hola, me interesa el diseño de mi jardín.\nColonia: ___\nMetros aprox.: ___\n"
                                 "Plan que me interesa: ___\nLes mando fotos del espacio."),
    "/mantenimiento-jardines-tampico": ("Hola, quiero cotizar mantenimiento de jardín.\nColonia: ___\n"
                                        "Metros aprox. del jardín: ___\nCasa o empresa: ___\n"
                                        "Frecuencia (semanal, cada 15 días, cada 21 días o mensual): ___"),
    "/sistema-riego-tampico": ("Hola, quiero cotizar riego automático.\nColonia: ___\nMetros aprox. del jardín: ___\n"
                               "Tengo pasto, plantas o ambos: ___\nLes mando fotos del espacio."),
}

# Empresas (Etapa 2d): la plantilla de compras de cada página B2B (la de main, con los huecos ___). La usan la portada, el
# cierre y los cotizadores mientras no tienen datos y, por RUTAS, el menú, la barra móvil y el pie.
EMPRESAS = {
    "/mayoreo-pasto-tampico": ("Hola, quiero cotizar pasto San Agustín al mayoreo para un proyecto.\nEmpresa: ___\n"
                               "Obra y ubicación: ___\nm² totales: ___\nFecha de la primera entrega: ___"),
    "/palmas-mayoreo-proyectos": ("Hola, quiero cotizar palmas para un proyecto.\nEmpresa: ___\nObra y ubicación: ___\n"
                                  "Especies, altura y cantidad: ___\nFecha de entrega: ___"),
}

# Plantas (Etapa 2e): la plantilla de main de cada portada (tools/servicios/pages.py, guided()), con los huecos ___. La
# usan la portada y el cierre y, por RUTAS, el menú, la barra móvil y el pie. El catálogo conserva su mensaje de RUTAS.
PLANTAS = {
    "/plantas-palmas-arboles-tampico": ("Hola, quiero cotizar plantas o palmas.\nPlantas que busco: ___\n"
                                        "Tamaño aprox.: ___\nColonia de entrega: ___\nLes mando foto del espacio."),
    "/palmas-tropicales-tampico": ("Hola, quiero cotizar palmas.\nPalma que me interesa: ___\nAltura aprox.: ___\n"
                                   "Colonia de entrega: ___\nLes mando foto del espacio."),
    "/plantas-para-jardin-tampico": ("Hola, quiero cotizar plantas para mi jardín.\nEl lugar es de sol o de sombra: ___\n"
                                     "Metros aprox.: ___\nColonia: ___\nLes mando foto del espacio."),
    "/arboles-ornamentales-tampico": ("Hola, quiero cotizar árboles.\nÁrbol que me interesa: ___\nAltura aprox.: ___\n"
                                      "Colonia de entrega: ___\nLes mando foto del espacio."),
    "/arboles-para-banqueta-tampico": ("Hola, quiero árboles para mi banqueta.\nAncho de la banqueta: ___\n"
                                       "Cuántos árboles: ___\nColonia: ___\nLes mando foto del espacio."),
    "/plantas-de-interior-tampico": ("Hola, quiero plantas de interior.\nCasa u oficina: ___\n"
                                     "Luz del lugar (mucha o poca): ___\nColonia: ___\nLes mando foto del espacio."),
}

# Filas de WhatsApp de cada sección de las páginas de plantas (auditoría por página, 2026-11-20): cada botón dice qué
# leyó la persona en esa sección; el de la portada y el del cierre siguen con PLANTAS. Clave: la sección de
# plantillas/hub_categoria.py; valor: (mensaje, texto del botón). Sin huecos ___ (se mandan tal cual, con la firma).
PLANTAS_SECCIONES = {
    "necesidad": ("Hola, no sé qué plantas van en mi espacio (sol, sombra o cerca del mar). Les mando foto para que me "
                  "recomienden.", "Pedir que me recomienden"),
    "subcategorias": ("Hola, quiero cotizar palmas, árboles o plantas para mi casa. Les mando foto del espacio.",
                      "Cotizar mis plantas"),
    "especies": ("Hola, vi las especies en su página y quiero precio por tamaño. Les paso cuáles me interesan.",
                 "Pedir precio de mis favoritas"),
    "obras": ("Hola, vi las fotos del vivero en su página y quiero cotizar plantas. Les mando foto de mi espacio.",
              "Mandar foto de mi espacio"),
    "precios": ("Hola, quiero el precio de una palma según su altura. Les digo cuál y qué altura busco.",
                "Preguntar precio por altura"),
    "garantia": ("Hola, quiero que me lleven y siembren las plantas. Les mando foto del espacio.",
                 "Pedir que me las siembren"),
    "faq": ("Hola, tengo una duda sobre plantas antes de cotizar.", "Preguntar mi duda"),
}
# Mensaje de la fila de especies por página (dice qué especies vio).
PLANTAS_ESPECIES = {
    "/palmas-tropicales-tampico": "Hola, vi las palmas en su página y quiero precio por altura. Les paso cuáles me interesan.",
    "/arboles-ornamentales-tampico": ("Hola, vi los árboles en su página y quiero precio por tamaño. Les paso cuáles me "
                                      "interesan."),
    "/arboles-para-banqueta-tampico": ("Hola, vi los árboles para banqueta en su página y quiero precio por tamaño. Les "
                                       "paso cuáles me interesan y el ancho de mi banqueta."),
    "/plantas-de-interior-tampico": ("Hola, vi las plantas de interior en su página y quiero precio por tamaño. Les paso "
                                     "cuáles me interesan."),
    "/plantas-para-jardin-tampico": ("Hola, vi las plantas para jardín en su página y quiero precio por tamaño. Les paso "
                                     "cuáles me interesan."),
}

# Nochebuenas, por modo (datos.NOCHEBUENAS["modo"]): mensaje de la página y del shell; el cotizador lo reemplaza por el pedido
# completo. paginas.contexto elige el del modo vigente.
NOCHEBUENAS = {
    "temporada": "Hola, quiero cotizar Nochebuenas.\nTamaño y cantidad: ___\nColonia de entrega: ___",
    "postemporada": "Hola, avísenme cuando abra la próxima temporada de Nochebuenas.",
}

# Materiales (Etapa 2f): la plantilla de main de cada portada (tools/servicios/pages.py, guided()), con los huecos ___:
# el formato de datos.MENSAJES["materiales"] (material, cantidad y colonia de entrega) con el material ya escrito. La usan
# la portada, el cierre y la calculadora mientras no tiene área y, por RUTAS, el menú, la barra móvil y el pie.
MATERIALES = {
    "/tierra-negra-vegetal-tampico": ("Hola, quiero cotizar tierra negra.\nCostales o camión: ___\nCantidad: ___\n"
                                      "Colonia de entrega: ___"),
    "/tezontle-rojo-tampico": ("Hola, quiero cotizar tezontle rojo.\nCostales o camión: ___\nCantidad: ___\n"
                               "Colonia de entrega: ___"),
    "/marmol-blanco-tampico": ("Hola, quiero cotizar mármol blanco.\nMetros a cubrir: ___\nColonia de entrega: ___\n"
                               "Les mando foto del espacio."),
    # Piedra bola: a granel, sin medidas (dueño, 2026-11-08): el mensaje ya no pide "Medida".
    "/piedra-bola-rio-tampico": ("Hola, quiero cotizar piedra bola de río.\nMetros a cubrir: ___\n"
                                 "Colonia de entrega: ___\nLes mando foto del espacio."),
}

# Filas de WhatsApp de cada sección de los materiales (auditoría por página, 2026-11-20): cada botón dice qué leyó la
# persona; el de la portada, el del cierre y la calculadora sin área siguen con MATERIALES. Sin huecos ___.
_MATERIAL = {"/tierra-negra-vegetal-tampico": "tierra negra", "/tezontle-rojo-tampico": "tezontle rojo",
             "/marmol-blanco-tampico": "mármol blanco", "/piedra-bola-rio-tampico": "piedra bola de río"}
MATERIALES_SECCIONES = {
    ruta: {
        "precio": {"/marmol-blanco-tampico": "Hola, quiero mármol blanco. Les paso los m² y mi colonia para el total con entrega.",
                   "/piedra-bola-rio-tampico": ("Hola, quiero piedra bola de río. Les paso los m² y mi colonia para que me "
                                                "den precio con entrega.")}.get(
            ruta, f"Hola, quiero {nombre}. ¿Cuánto me sale con entrega a mi colonia? Les paso cantidad y colonia."),
        "que_es": f"Hola, quiero {nombre} para mi jardín. Les mando foto del espacio para que me digan cuánto necesito.",
        "usos": f"Hola, quiero {nombre} para uno de los usos de su página. Les digo cuál y cuántos m² son.",
        "entrega": f"Hola, quiero saber cuánto cuesta la entrega de {nombre} a mi colonia.",
        "instalacion": f"Hola, quiero que me instalen {nombre}. Les mando foto y medidas del espacio.",
        "faq": f"Hola, tengo una duda sobre {nombre} antes de comprar.",
    }
    for ruta, nombre in _MATERIAL.items()
}

# Zonas (Etapa 2g): la plantilla de main de cada zona (tools/pasto/zonas.py, guided()), con los huecos ___. La usan la
# portada y el cierre y, por RUTAS, el menú, la barra móvil y el pie (antes llevaban el genérico de jardín).
_ZONA = "Hola, quiero cotizar jardinería en {}.\nColonia: ___\nServicio que necesito: ___\nMetros aprox.: ___\nLes mando foto del espacio."
ZONAS = {
    "/jardineria-lomas-de-rosales-tampico": _ZONA.format("Lomas de Rosales"),
    "/jardineria-country-club-tampico": _ZONA.format("Club Campestre"),
    "/jardineria-aguila-tampico": _ZONA.format("Águila y Altavista"),
    "/jardineria-lomas-del-chairel-tampico": _ZONA.format("Lomas del Chairel"),
    "/jardineria-ciudad-madero": _ZONA.format("Cd. Madero"),
    "/jardineria-altamira": _ZONA.format("Altamira"),
}
# Auditoría por página (2026-11-20): fila de WhatsApp tras «Lo que pide un jardín en esta zona» (antes, 4.8 pantallas
# del celular sin botón entre la lista de precios y el cierre). Pide revisar el jardín con fotos, no otra cotización.
_REVISION = "Hola, quiero que revisen mi jardín en {}. Les mando fotos del espacio."
REVISION_ZONAS = {
    "/jardineria-lomas-de-rosales-tampico": _REVISION.format("Lomas de Rosales"),
    "/jardineria-country-club-tampico": _REVISION.format("Club Campestre"),
    "/jardineria-aguila-tampico": _REVISION.format("Águila y Altavista"),
    "/jardineria-lomas-del-chairel-tampico": _REVISION.format("Lomas del Chairel"),
    "/jardineria-ciudad-madero": _REVISION.format("Cd. Madero"),
    "/jardineria-altamira": _REVISION.format("Altamira"),
}
# Poda en la zona: su renglón de la lista pide fotos (el precio depende del tamaño y de los residuos).
_PODA = "Hola, quiero cotizar poda de palmas y árboles{}.\nColonia: ___\nCuántos árboles o palmas: ___\nLes mando fotos."
PODA_ZONAS = {
    "/jardineria-lomas-de-rosales-tampico": _PODA.format(" en Lomas de Rosales"),
    "/jardineria-country-club-tampico": _PODA.format(" en Club Campestre"),
    "/jardineria-aguila-tampico": _PODA.format(" en Águila y Altavista"),
    "/jardineria-lomas-del-chairel-tampico": _PODA.format(" en Lomas del Chairel"),
    "/jardineria-ciudad-madero": _PODA.format(" en Cd. Madero"),
    "/jardineria-altamira": _PODA.format(" en Altamira"),
}
# /precios (Etapa 2g): la portada, el menú y la barra (RUTAS) con los huecos de main ("Mi colonia es: ___ y son aprox. ___
# m²"), y un mensaje por sección de la lista para que el chat llegue diciendo qué se quiere cotizar.
PRECIOS = "Hola, vi la lista de precios y quiero cotizar.\nColonia: ___\nMetros aprox.: ___"
PRECIOS_SECCIONES = {
    # Auditoría por página (2026-11-20): cada mensaje dice que viene de la lista y qué se quiere; el del pasto ya no fuerza
    # «instalado» (la tabla también trae solo pasto y mayoreo).
    "pasto": ("Hola, vi la lista de precios y quiero cotizar pasto San Agustín en rollo (solo el pasto o instalado).\n"
              "Colonia: ___\nMetros aprox.: ___"),
    "servicios": ("Hola, vi la lista de precios y quiero cotizar mantenimiento, diseño o riego para mi jardín.\n"
                  "Colonia: ___\nMetros aprox.: ___"),
    "poda": _PODA.format(""),
    "sintetico": ("Hola, vi la lista de precios y quiero cotizar pasto sintético (material o instalado).\nModelo: ___\n"
                  "Metros aprox.: ___\nColonia o ciudad: ___"),
    "materiales": ("Hola, vi la lista de precios y quiero cotizar tierra, tezontle, mármol o piedra con entrega a mi "
                   "colonia.\nCantidad: ___\nColonia de entrega: ___"),
    "plantas": ("Hola, vi la lista de precios y quiero saber existencia y precio de plantas o palmas.\n"
                "Plantas que busco: ___\nTamaño aprox.: ___"),
}

# SEO fase 2a (2026-11-11): las cuatro páginas nuevas, con los huecos ___ como el resto del sitio. La usan la portada y
# el cierre y, por RUTAS, el menú, la barra móvil y el pie.
SEO_F2A = {
    "/poda-arboles-tampico": ("Hola, quiero cotizar poda o derribo de árboles o palmas.\nColonia: ___\n"
                              "Cuántos árboles o palmas: ___\nPoda o derribo: ___\nLes mando fotos y la ubicación."),
    "/empresas": ("Hola, quiero cotizar áreas verdes para mi empresa.\nEmpresa: ___\n"
                  "Servicio (mantenimiento, pasto, palmas o riego): ___\nUbicación: ___\nm² aprox.: ___"),
    # Auditoría por página (2026-11-20): sin los huecos quedaba «Hola, quiero cotizar.» en los 7 botones de la página.
    "/nosotros": "Hola, vi la página de Viveros Terra y quiero cotizar. Les mando foto de mi espacio.",
    "/zonas": "Hola, quiero cotizar jardinería.\nColonia: ___\nServicio que necesito: ___\nMetros aprox.: ___",
}

# Ruta exacta → (mensaje del menú y la barra, mensaje del pie o None para usar el mismo).
RUTAS = {
    **{ruta: (texto, None) for ruta, texto in SEO_F2A.items()},
    # Reescritura 9 (Entrega B de experiencia): el índice del blog pide qué, dónde y cuánto, como el mensaje general.
    "/blog": ("Hola, quiero cotizar: ___\nColonia: ___\nMetros aprox.: ___", None),
    # Reescritura 6 (Entrega B de experiencia): el mensaje del catálogo pide lo que el vendedor necesita para cotizar.
    "/catalogo": ("Hola, vi el catálogo y quiero cotizar plantas.\nPlanta o plantas: ___\nTamaño aprox.: ___\nPiezas: ___\n"
                  "Colonia de entrega: ___", None),
    "/precios": (PRECIOS, "Hola, tengo una pregunta sobre precios"),
    **{ruta: (texto, None) for ruta, texto in SERVICIOS.items()},
    **{ruta: (texto, None) for ruta, texto in EMPRESAS.items()},
    **{ruta: (texto, None) for ruta, texto in PLANTAS.items()},
    **{ruta: (texto, None) for ruta, texto in MATERIALES.items()},
    **{ruta: (texto, None) for ruta, texto in ZONAS.items()},
}
# Tienda y páginas de envío: el pie conserva su "pregunta"; el menú usa el mensaje de cotizar pasto sintético.
PIE_TIPO = {
    "tienda": "Hola, tengo una pregunta sobre pasto sintético",
    "ciudad": "Hola, tengo una pregunta sobre pasto sintético",
}

# Artículo del blog (slug) → mensaje (también el del menú, la barra y el pie del artículo). Auditoría por página
# (2026-11-20): riego y tierra negra llevaban un hueco «___» a media frase; al quitarlo el mensaje quedaba cortado
# («…de m²», «…tierra negra para»).
BLOG = {
    "acolchado-mulch-jardin-tampico": "Hola, vi el artículo de acolchado (mulch) y quiero cotizar",
    "arboles-para-sembrar-en-banqueta": 'Hola, leí su artículo "7 árboles para banqueta que no levantan el pavimento en Tampico" y quiero cotizar.',
    "buganvilia-tampico-cuidados-floracion": 'Hola, leí su artículo "Buganvilia en Tampico: cómo cultivarla y lograr que florezca todo el año" y quiero cotizar.',
    "cesped-amarillo-tampico-causas-soluciones": "Hola, mi césped se está poniendo amarillo y necesito diagnóstico",
    "como-ahorrar-agua-jardin-tampico": 'Hola, leí su artículo "Cómo ahorrar agua en tu jardín en Tampico sin sacrificar la belleza" y quiero cotizar.',
    "como-evitar-encharcamientos-jardin-tampico": "Hola, vi el artículo de drenaje de jardín y quiero cotizar",
    "como-instalar-pasto-sintetico": 'Hola, leí su artículo "Cómo instalar pasto sintético tú mismo: guía paso a paso" y quiero cotizar.',
    "como-medir-plantas-altura-cepellon": "Hola, quiero cotizar una planta con medidas específicas: ___",
    "como-plantar-palma-arbol-paso-a-paso-tampico": "Hola, vi el artículo de cómo plantar una palma o árbol y quiero cotizar plantación",
    "cuando-plantar-pasto-tampico-calendario": 'Hola, leí su artículo "Cuándo plantar pasto en Tampico: calendario de siembra mes a mes" y quiero cotizar.',
    "cuando-regar-pasto-san-agustin-tampico": 'Hola, leí su artículo "¿Cuándo y cuánto regar el pasto San Agustín en Tampico? La guía por temporada" y quiero cotizar.',
    "cuanto-cuesta-jardin-tampico-precios": "Hola, vi la guía de precios de jardines y quiero cotizar el mío",
    "cuanto-cuesta-pasto-sintetico-mexico": 'Hola, leí su artículo "¿Cuánto cuesta el pasto sintético en México? Precios 2026 por m²" y quiero cotizar.',
    "cuidados-palma-del-viajero-ravenala": 'Hola, leí su artículo "Palma del viajero en Tampico: guía completa de cuidados (y por qué aquí crece el doble)" y quiero cotizar.',
    "diseno-jardines-tampico-guia": 'Hola, leí su artículo "Cómo diseñar tu jardín paso a paso para el clima del Golfo" y quiero cotizar.',
    "duranta-erecta-tampico-cuidados-seto": 'Hola, leí su artículo "Duranta en Tampico: cuidados, poda y cómo hacer un seto florido" y quiero cotizar.',
    "errores-pasto-san-agustin-tampico": "Hola, vi el artículo de errores del pasto y quiero mantenimiento profesional",
    "fertilizacion-jardines-tampico-temporada-lluvias": 'Hola, leí su artículo "Fertilización de jardines en Tampico: guía completa para la temporada de lluvias" y quiero cotizar.',
    "ficus-elastica-cuidados-tampico": 'Hola, leí su artículo "Ficus Elastica en Tampico: guía completa para no matarlo (y que crezca espectacular)" y quiero cotizar.',
    "framboyan-delonix-regia-tampico": "Hola, vi el artículo de Flamboyán y quiero cotizar",
    "hongos-plantas-exceso-humedad-tampico": 'Hola, leí su artículo "Hongos en plantas por exceso de humedad en Tampico" y quiero cotizar.',
    "jardin-en-macetas-terraza-tampico-guia": "Hola, vi el artículo de jardín en macetas y terrazas y quiero cotizar plantas",
    "jardin-vertical-tampico-guia": "Hola, vi el artículo de jardín vertical y quiero cotizar",
    "jardines-temporada-lluvias-tampico": 'Hola, leí su artículo "Jardines en temporada de lluvias en Tampico: guía completa de cuidados" y quiero cotizar.',
    "nortes-tampico-proteger-plantas-jardin": 'Hola, leí su artículo "Nortes en Tampico: cómo proteger tus plantas del viento y el frío" y quiero cotizar.',
    "palma-areca-tampico": "Hola, vi el artículo de Palma Areca y quiero cotizar",
    "palma-bambu-chamaedorea-tampico": "Hola, vi el artículo de Palma Bambú y quiero cotizar",
    "control-maleza-pasto-san-agustin-tampico": "Hola, vi el artículo de maleza en el pasto y quiero cotizar",
    "preparar-jardin-temporada-seca-tampico": "Hola, vi el artículo de temporada seca y quiero cotizar",
    "cycas-revoluta-cuidados-tampico": "Hola, vi el artículo de Cycas Revoluta y quiero cotizar",
    "bambu-tarro-pantalla-privacidad-tampico": "Hola, vi el artículo de Bambú Tarro y quiero cotizar",
    "adenium-rosa-del-desierto-tampico": "Hola, vi el artículo de Rosa del Desierto y quiero cotizar",
    "jardin-colibries-mariposas-tampico": "Hola, vi el artículo de plantas para colibríes y mariposas y quiero cotizar",
    "plantas-con-flor-invierno-tampico": "Hola, vi el artículo de plantas con flor para invierno y quiero cotizar",
    "monstera-deliciosa-costilla-de-adan-tampico": "Hola, vi el artículo de Monstera y quiero cotizar",
    "flor-de-mayo-plumeria-tampico": "Hola, vi el artículo de Flor de Mayo y quiero cotizar",
    "composta-casera-jardin-tampico": "Hola, vi el artículo de composta casera y quiero cotizar",
    "nochebuena-cuidados-tampico": "Hola, vi el artículo de cuidados de la nochebuena y quiero cotizar nochebuenas",
    "huerto-en-casa-tampico-otono-invierno": "Hola, vi el artículo del huerto en casa y quiero cotizar tierra negra",
    "palma-rubelina-phoenix-roebelenii-tampico": "Hola, vi el artículo de Palma Rubelina y quiero cotizar",
    "palma-bismarckia-bismarckia-nobilis-tampico": "Hola, vi el artículo de Palma Bismarckia y quiero cotizar",
    "palma-coco-plumoso-tampico": "Hola, vi el artículo de Palma Coco Plumoso y quiero cotizar",
    "palma-cola-de-zorro-wodyetia-bifurcata-tampico": "Hola, vi el artículo de Palma Cola de Zorro y quiero cotizar",
    "palma-kerpis-howea-forsteriana-tampico": "Hola, vi el artículo de Palma Kerpis y quiero cotizar",
    "palma-real-roystonea-regia-tampico": "Hola, vi el artículo de Palma Real y quiero cotizar",
    "palma-triangular-dypsis-decaryi-tampico": "Hola, vi el artículo de Palma Triangular y quiero cotizar",
    "palma-washingtona-tampico": "Hola, vi el artículo de Palma Washingtona y quiero cotizar",
    "palmas-para-jardin-tampico": "Hola, vi la guía de palmas y quiero cotizar una específica",
    "pasto-san-agustin-instalacion-mantenimiento": 'Hola, leí su artículo "Cómo instalar pasto en rollo San Agustín paso a paso" y quiero cotizar.',
    "pasto-san-agustin-vs-japones": 'Hola, leí su artículo "Pasto San Agustín vs japonés: la comparativa honesta para jardines en Tampico" y quiero cotizar.',
    "pasto-sintetico-calor-mexico": 'Hola, leí su artículo "¿El pasto sintético aguanta el calor de México?" y quiero cotizar.',
    "pasto-sintetico-vs-natural-tampico": 'Hola, leí su artículo "Pasto sintético vs natural en Tampico: cuál conviene" y quiero cotizar.',
    "plagas-comunes-jardin-tampico": 'Hola, leí su artículo "Plagas comunes del jardín en Tampico: cómo identificarlas y controlarlas" y quiero cotizar.',
    "plantas-interior-tampico": 'Hola, leí su artículo "¿Qué plantas de interior resisten el calor y el aire acondicionado?" y quiero cotizar.',
    "plantas-seguras-mascotas-jardin-tampico": "Hola, vi el artículo de plantas seguras para mascotas y quiero cotizar plantas",
    "palo-de-rosa-tabebuia-rosea-tampico": "Hola, vi el artículo del palo de rosa y quiero cotizar",
    "plantas-para-cerco-vivo-setos-tampico": "Hola, vi el artículo de plantas para cerco vivo y quiero cotizar",
    "palma-cocotera-cocos-nucifera-tampico": "Hola, vi el artículo de la palma cocotera y quiero cotizar",
    "calendario-jardineria-tampico-mes-a-mes": "Hola, vi el calendario de jardinería y quiero cotizar",
    "ave-del-paraiso-strelitzia-tampico": "Hola, vi el artículo del ave del paraíso y quiero cotizar",
    "plantas-para-regalar-navidad-tampico": "Hola, vi el artículo de plantas para regalar en Navidad y quiero cotizar",
    "sansevieria-lengua-de-suegra-tampico": "Hola, vi el artículo de la lengua de suegra y quiero cotizar",
    "como-trasplantar-plantas-maceta-tampico": "Hola, vi el artículo de cómo trasplantar plantas y quiero cotizar",
    "croto-codiaeum-variegatum-tampico": "Hola, vi el artículo del croto y quiero cotizar",
    "jardin-bajo-mantenimiento-tampico": "Hola, vi el artículo del jardín de bajo mantenimiento y quiero cotizar plantas",
    "plantas-de-sombra-jardin-tampico": "Hola, vi el artículo de plantas de sombra y quiero cotizar plantas",
    "plantas-resistentes-sal-golfo-tampico": 'Hola, leí su artículo "12 plantas resistentes a la sal del Golfo para jardines costeros en Tampico" y quiero cotizar.',
    "poda-arboles-palmas-tampico-guia": "Hola, vi el artículo de poda y necesito ayuda con mi jardín",
    "que-altura-de-pasto-sintetico-elegir": 'Hola, leí su artículo "¿Qué altura de pasto sintético elegir? 10, 18, 28 o 35 mm" y quiero cotizar.',
    "sistema-riego-automatizado-tampico": "Hola, leí la guía de riego automático y quiero cotizar el riego de mi jardín; les paso los m² y mi colonia.",
    "temporada-huracanes-proteger-jardin-tampico": "Hola, vi el blog de Viveros Terra y quiero una cotización de poda preventiva",
    "tezontle-usos-jardin-tampico": 'Hola, leí su artículo "¿Para qué sirve el tezontle? 8 usos en el jardín" y quiero cotizar.',
    "tierra-negra-costal-camion-tampico": "Hola, leí la guía de tierra negra y quiero saber si me conviene costal o camión; les paso metros y colonia.",
}

# Tema del artículo por palabras del slug, en orden: el primero que coincide da el `service` de GA4.
TEMAS_BLOG = (
    ("pasto-sintetico", ("sintetico", "perros")),
    ("materiales", ("tezontle", "tierra-negra", "mulch", "acolchado")),
    ("jardin", ("riego", "poda")),
    ("plantas", ("palma",)),
    ("pasto-natural", ("pasto", "cesped")),
    ("plantas", ("plantas", "arbol", "ficus", "buganvilia", "duranta", "framboyan")),
    ("jardin", ("jardin",)),
)


def tema_blog(slug):
    """Servicio del artículo según su slug; "general" si no coincide ningún tema."""
    return next((servicio for servicio, claves in TEMAS_BLOG if any(c in slug for c in claves)), "general")


# Huecos del mensaje de cada tema (reescritura 8 del informe de recorrido, Entrega B de experiencia): los mismos de
# datos.MENSAJES[tema], así el chat que empieza en un artículo llega con colonia y medida como el de la página de servicio.
def _huecos(tema):
    import datos  # aquí y no arriba: datos no depende de este módulo y así este archivo se sigue leyendo solo
    return datos.MENSAJES.get(tema, datos.MENSAJES["general"]).split("\n")[1:]


def mensaje_blog(slug):
    """Mensaje de WhatsApp del artículo: su primera línea (BLOG) y los huecos de su tema (tema_blog). No repite un hueco
    que la primera línea ya trae (p. ej. "de ___ m²" no pide además los metros)."""
    import datos
    inicio = BLOG.get(slug, datos.MENSAJES["general"].split("\n")[0])
    con_medida = "m²" in inicio
    huecos = [h for h in _huecos(tema_blog(slug)) if not (con_medida and h.startswith("Metros"))]
    return "\n".join([inicio, *huecos])

# Etapa 2i: mensajes propios de las utilitarias, los de main (la firma la agrega datos.con_firma).
UTILITARIAS = {
    # Auditoría por página (2026-11-20): a /gracias llegan los 7 formularios, no solo el cotizador.
    "gracias": "Hola, acabo de enviar mis datos por el formulario de su sitio y quiero avanzar. Les mando fotos de mi espacio.",
    "cuestionario": "Hola, quiero empezar un proyecto de jardín en Tampico",
    "politicas": "Hola, tengo una duda sobre envíos/devoluciones",
    "privacidad": "Hola, tengo una duda sobre el aviso de privacidad",
    "protocolo": "Hola, tengo dudas sobre el cuidado de mi pasto San Agustín",
    # Reescritura 10 (Entrega B de experiencia): los huecos con ___, como en el resto del sitio, y la colonia.
    "vivero": "Hola, quiero visitar el vivero o cotizar plantas.\nLo que busco: ___\nTamaño aprox.: ___\nColonia: ___",
    "vivero_planta": "Hola, estoy buscando una planta en el vivero de Tampico, ¿la tienen?",
    # Auditoría por página (2026-11-20): filas de sección de /vivero-tampico y /nosotros con el contexto de su sección.
    "vivero_visita": "Hola, voy a ir al vivero en Madero y quiero saber si tienen lo que busco.",
    "vivero_entrega": "Hola, quiero plantas a domicilio. ¿Cuánto cuesta la entrega a mi colonia?",
    "vivero_mayoreo": "Hola, quiero cotizar plantas, palmas o pasto al mayoreo para un proyecto.",
    "nosotros_servicio": "Hola, quiero saber qué servicio me conviene para mi jardín. Les mando foto del espacio.",
    "empresas_repse": "Hola, quiero cotizar áreas verdes para mi empresa. Necesitamos REPSE y factura CFDI.",
    "empresas_proyecto": "Hola, quiero cotizar áreas verdes para un proyecto fuera de Tampico, Madero y Altamira.",
    "zonas_colonia": "Hola, quiero cotizar jardinería en mi colonia. Les mando la ubicación y una foto.",
    "no_encontrada": "Hola, busqué una página en su sitio y no la encontré. Necesito: ___",
}
