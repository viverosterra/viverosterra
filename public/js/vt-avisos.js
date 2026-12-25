/* Viveros Terra · vt-avisos.js · avisos pequeños con fotos de trabajos reales.
   - terra.js carga este archivo en todas las páginas (menos gracias, datos de envío, cuestionario y 404).
   - A los 10 s aparece una tarjeta abajo (a la derecha en escritorio, para no tapar el botón del hero): foto en miniatura, una línea de texto y botón a WhatsApp.
   - Máximo 2 avisos por visita (sessionStorage). Si la persona cierra uno, no sale otro en esa visita.
   - Rota sin repetir entre visitas (localStorage guarda los ya vistos; al verlos todos vuelve a empezar).
   - El botón es un enlace normal a wa.me con data-cta="aviso:NN": terra.js lo mide (generate_lead) y le pone la firma.
   - El primer aviso de la visita es un trabajo; el segundo, una reseña real de Google (texto del cliente tal como está en Google).
   - Todo son trabajos, productos y reseñas reales de Viveros Terra; no hay contadores ni urgencias inventadas.
   Las funciones puras se exportan para node --test. */
(function (root) {
  'use strict';
  const WA = 'https://wa.me/528333268008?text=';
  const PRIMERO_MS = 10000;   // primer aviso a los 10 s
  const SIGUIENTE_MS = 45000; // el segundo, 45 s después de que se va el primero
  const VISIBLE_MS = 12000;   // cada aviso se queda 12 s (más si el cursor o el dedo está encima)
  const MAX_VISITA = 2;
  const OMITIR = /^\/(gracias|datos-envio|cuestionario|404)(\/|\.html|$)/;
  // [id, imagen, texto, alt, mensaje de WhatsApp]
  const AVISOS = [
    ["01", "aviso-01-sintetico-acercamiento", "Tupido, parejo y verde todo el año. Así quedó este patio en Madero. ¿Cotizamos el tuyo?", "Pasto sintético 30 mm", "Hola, vi en su página el pasto sintético de 30 mm de Madero y quiero cotizar."],
    ["02", "aviso-02-pasillo-sintetico", "¿Tienes un pasillo de tierra o concreto? Así se ve con sintético, como este en Altamira.", "Pasto sintético 30 mm", "Hola, vi en su página el pasillo con pasto sintético de Altamira y quiero cotizar el mío."],
    ["03", "aviso-03-patio-sintetico-sol-sombra", "Cortes limpios alrededor de la luminaria y los muros. Así trabajamos en Tampico.", "Pasto sintético 30 mm", "Hola, vi en su página el patio con pasto sintético de El Charro y quiero cotizar."],
    ["05", "aviso-05-jardin-pasto-palmas", "¿Ya no te gusta tu jardín? Lo rediseñamos con plantas y pasto. Mándanos una foto.", "Rediseño de jardín con plantas y pasto", "Hola, vi en su página el rediseño de jardín y quiero algo parecido para mi casa."],
    ["06", "aviso-06-jardinera-piedra-rio", "Poco espacio también se ve bien: palma robelina y piedra de río en una entrada.", "Palma robelina, sansevierias y piedra bola de río", "Hola, vi en su página la jardinera con palma robelina y quiero cotizar."],
    ["07", "aviso-07-instalador-sintetico", "Así trabajamos: parte de nuestro equipo instalando sintético en Loma de Rosales, Tampico.", "Así trabajamos", "Hola, vi en su página cómo instalan el pasto sintético y quiero cotizar."],
    ["09", "aviso-09-jardin-grande-sintetico", "También áreas grandes, como este jardín en Madero. Escríbenos tus metros y te cotizamos.", "Pasto sintético", "Hola, vi en su página el jardín grande con sintético de Madero. Quiero cotizar."],
    ["10", "aviso-10-plantas-variegadas-vivero", "¿Buscas una planta de borde que resalte? La Dianella tasmanica. Pregunta el precio.", "Dianella tasmanica", "Hola, vi en su página la Dianella tasmanica y quiero saber precio."],
    ["11", "aviso-11-pasto-ornamental", "Movimiento y textura con poco mantenimiento: Pennisetum cola de zorro. Pregunta precio.", "Pennisetum cola de zorro verde", "Hola, vi en su página el Pennisetum cola de zorro y quiero saber precio."],
    ["12", "aviso-12-azotea-sintetico-pergola", "Esa azotea que nadie usa puede ser tu lugar para descansar, como esta en Tampico.", "Sintético Toscana 28 mm", "Hola, vi en su página la azotea con pasto sintético Toscana y quiero cotizar la mía."],
    ["13", "aviso-13-alberca-palapa-sintetico", "Junto a la alberca, sin lodo ni tierra que se meta al agua. Así quedó en Altamira.", "Sintético Toscana 28 mm", "Hola, vi en su página el sintético Toscana junto a la alberca y quiero cotizar."],
    ["14", "aviso-14-pasto-rollo-campo", "Producción de pasto San Agustín, del campo a tu proyecto, por mayoreo.", "Pasto San Agustín", "Hola, vi en su página el pasto San Agustín por mayoreo. Quiero cotizar."],
    ["15", "aviso-15-pasto-rollo-cosecha", "Pasto San Agustín para tu jardín o tu proyecto. Mándanos tus metros y te cotizamos.", "Pasto San Agustín", "Hola, vi en su página el pasto San Agustín. Quiero cotizar."],
    ["16", "aviso-16-pasto-natural-acercamiento", "¿Zoysia, San Agustín o sintético? Te ayudamos a elegir con fotos de tu jardín.", "Pasto Zoysia japónica", "Hola, quiero ayuda para elegir entre Zoysia, San Agustín o sintético."],
    ["17", "aviso-17-arboles-maceta", "Dos olivos negros en maceta y la entrada se ve otra. Así quedó en Petrolera Chairel.", "Olivo negro en maceta", "Hola, vi en su página los olivos negros en maceta y quiero cotizar."],
    ["18", "aviso-18-palmas-areca", "¿Un rincón que se ve vacío? Una palma areca lo resuelve. Pregunta por las disponibles.", "Palmas areca disponibles", "Hola, vi en su página las palmas areca y quiero saber precio."],
    ["19", "aviso-19-helechos-balcon", "Balcones con helecho macho: más frescos y con privacidad. Así quedaron en Lauro Aguirre.", "Helecho macho en balcones", "Hola, vi en su página los balcones con helecho macho y quiero cotizar."],
    ["20", "aviso-20-plantas-maceta-barro", "¿Huecos en tu jardín? El philodendro xanadu los cubre con su hoja grande.", "Philodendro xanadu", "Hola, vi en su página el philodendro xanadu y quiero saber precio."],
    ["22", "aviso-22-palma-tezontle-marmol", "Tezontle y grava blanca en un negocio de Tampico: poco mantenimiento, siempre ordenado.", "Tezontle y grava blanca", "Hola, vi en su página el diseño de tezontle y grava blanca y quiero cotizar."],
    ["23", "aviso-23-palmas-botella", "¿Fraccionamiento, hotel u obra? Palma real en el tamaño que necesites. Cotiza mayoreo.", "Palma real Roystonea regia", "Hola, vi en su página la palma real y quiero cotizar por mayoreo."],
    ["24", "aviso-24-jardinera-helechos", "Una jardinera bien diseñada hace lucir la alberca. Así quedó en Haciendas del Rul.", "Jardinera junto a alberca", "Hola, vi en su página la jardinera junto a la alberca y quiero cotizar."],
    ["25", "aviso-25-patio-arbol-plantas", "¿Patio en pura tierra? Así lo dejamos en El Ojital: olivo negro y plantas en la base.", "Jardín con olivo negro", "Hola, vi en su página el jardín con olivo negro y quiero algo parecido."],
    ["26", "aviso-26-arbol-bolsa-terra", "Sombra ligera y hoja fina todo el año: olivo negro para tu maceta, banqueta o jardín.", "Olivos negros disponibles", "Hola, vi en su página los olivos negros y quiero saber precio y tamaños."],
    ["27", "aviso-27-monstera", "Una sola monstera deliciosa llena de verde tu sala o terraza. Pregunta tamaños.", "Monstera deliciosa", "Hola, vi en su página la monstera deliciosa y quiero saber precio."],
    ["28", "aviso-28-helecho-maceta", "El mismo helecho macho de los balcones de Lauro Aguirre, listo para tu casa.", "Helecho macho", "Hola, vi en su página el helecho macho y quiero saber precio."],
    ["29", "aviso-29-palma-bolsa", "¿Qué tamaño buscas? Tenemos palma robelina en varios. Mándanos foto de tu espacio.", "Palma robelina", "Hola, vi en su página la palma robelina y quiero saber tamaños y precio."],
    ["30", "aviso-30-cica-maceta", "Cica revoluta para tu maceta o jardín: forma de palma en tamaño compacto.", "Cica revoluta", "Hola, vi en su página la cica revoluta y quiero saber precio."],
    ["31", "aviso-31-pasto-campo-atardecer", "Del campo a tu proyecto: pasto San Agustín recién cosechado.", "Campo de pasto en rollo", "Hola, vi en su página el pasto San Agustín por mayoreo. Quiero cotizar."]
  ];

  // Reseñas reales de Google (5 estrellas), texto del cliente tal como lo escribió. [id, nombre, texto, mensaje de WhatsApp]
  // Laura F.: fragmento de su reseña (los "…" marcan lo que se dejó fuera).
  const RESENAS = [
    ["r1", "Angel Omar G.", "Excelente servicio muy atentos y buenos precios estuvieron atentos en todo momento súper recomendados🙌🏽", "Hola, vi las reseñas en su página y quiero cotizar."],
    ["r2", "compeanmariann", "Gran atención y mucha comunicación.", "Hola, vi las reseñas en su página y quiero cotizar."],
    ["r3", "Alfonso T.", "Compré césped japonés y estaba muy hermoso", "Hola, vi en su página la reseña del pasto japonés y quiero cotizar."],
    ["r4", "Laura F.", "Me han regalado en mi cumpleaños dos plantas florales de este vivero y me encantaron 💞 … siguen preciosas y creciendo . Lo recomiendo !", "Hola, vi en su página lo de regalar plantas y quiero ver opciones."],
    ["r5", "Jorge T.", "EXCELENTE SERVICIO Y VARIEDAD... RECOMENDABLES", "Hola, vi las reseñas en su página y quiero cotizar."],
    ["r6", "Catarino V.", "Es una atención al cliente personalizado y eficiente muy amable", "Hola, vi las reseñas en su página y quiero cotizar."]
  ];

  // El primero de la visita es un trabajo; el segundo, una reseña.
  function tipo(mostrados) {
    return mostrados === 1 ? 'resena' : 'trabajo';
  }

  function permitido(ruta) {
    return !OMITIR.test(ruta || '/');
  }

  // Elige el siguiente aviso que no se haya visto; si ya se vieron todos, empieza de nuevo. azar() en [0,1).
  function siguiente(lista, vistos, azar) {
    const ver = new Set(vistos || []);
    let libres = lista.filter((a) => !ver.has(a[0]));
    if (!libres.length) libres = lista.slice();
    return libres[Math.floor((azar ? azar() : Math.random()) * libres.length) % libres.length];
  }

  function enlace(aviso) {
    return WA + encodeURIComponent(aviso[aviso.length - 1]);
  }

  const CSS = '.vt-trabajo{position:fixed;left:12px;right:12px;bottom:calc(var(--vt-bar-h,56px) + env(safe-area-inset-bottom) + 12px);' +
    'z-index:940;display:flex;gap:12px;align-items:center;max-width:380px;padding:10px 36px 10px 10px;background:#fff;color:#14231a;' +
    'border:1px solid rgba(20,35,26,.12);border-radius:12px;box-shadow:0 12px 32px -12px rgba(20,35,26,.45);font:400 14px/1.35 var(--vt-font-sans,system-ui,sans-serif);' +
    'opacity:0;transform:translateY(12px);transition:opacity .3s ease,transform .3s ease}' +
    '.vt-trabajo.is-visible{opacity:1;transform:none}' +
    '.vt-trabajo img{flex:none;width:64px;height:64px;border-radius:8px;object-fit:cover;background:#e7efe9}' +
    '.vt-trabajo p{margin:0 0 6px}' +
    '.vt-trabajo .vt-corto-aviso{display:none}' +
    '.vt-trabajo .vt-ini{flex:none;display:flex;align-items:center;justify-content:center;width:56px;height:56px;border-radius:50%;background:#1f5a32;color:#fff;font-weight:700;font-size:22px}' +
    '.vt-trabajo .vt-est{display:block;margin:0 0 2px;color:#b7791f;font-size:13px;letter-spacing:1px}' +
    '.vt-trabajo .vt-est span{color:#5a6b5f;letter-spacing:0;font-size:12px}' +
    '.vt-trabajo blockquote{margin:0 0 2px;font-style:italic}' +
    '.vt-trabajo cite{display:block;margin:0 0 6px;font-style:normal;font-size:12px;color:#5a6b5f}' +
    '.vt-trabajo a{display:inline-flex;align-items:center;min-height:32px;padding:4px 14px;border-radius:999px;background:#1f5a32;color:#fff;font-weight:600;font-size:13px;text-decoration:none}' +
    '.vt-trabajo a:focus-visible,.vt-trabajo button:focus-visible{outline:2px solid #1f5a32;outline-offset:2px}' +
    '.vt-trabajo button{position:absolute;top:2px;right:2px;width:32px;height:32px;border:0;background:none;color:#5a6b5f;font-size:20px;line-height:1;cursor:pointer}' +
    '@media (min-width:1024px){.vt-trabajo{left:auto;right:24px;bottom:24px;width:360px}}' +
    '@media (prefers-reduced-motion:reduce){.vt-trabajo{transition:none;transform:none}}';

  function leer(store, clave, defecto) {
    try { const v = store.getItem(clave); return v === null ? defecto : JSON.parse(v); } catch (e) { return defecto; }
  }
  function guardar(store, clave, valor) {
    try { store.setItem(clave, JSON.stringify(valor)); } catch (e) { /* sin almacenamiento: sigue sin recordar */ }
  }

  function iniciar(doc, win) {
    if (!permitido(win.location && win.location.pathname)) return;
    const ses = win.sessionStorage; const loc = win.localStorage;
    if (leer(ses, 'vtAvisoCerrado', false)) return;

    function mostrar() {
      if (estorba()) { alPasar(mostrar); return; }
      const mostrados = leer(ses, 'vtAvisos', 0);
      if (mostrados >= MAX_VISITA || leer(ses, 'vtAvisoCerrado', false) || doc.hidden) return;
      const esResena = tipo(mostrados) === 'resena';
      const lista = esResena ? RESENAS : AVISOS;
      const claveVistos = esResena ? 'vtResenasVistas' : 'vtAvisosVistos';
      const vistos = leer(loc, claveVistos, []);
      const aviso = siguiente(lista, vistos, Math.random);
      const nuevosVistos = vistos.length >= lista.length ? [aviso[0]] : vistos.concat(aviso[0]);
      guardar(loc, claveVistos, nuevosVistos);
      guardar(ses, 'vtAvisos', mostrados + 1);

      if (!doc.getElementById('vt-trabajo-css')) {
        const st = doc.createElement('style'); st.id = 'vt-trabajo-css'; st.textContent = CSS; doc.head.appendChild(st);
      }
      const caja = doc.createElement('div');
      caja.setAttribute('role', 'complementary');
      caja.className = 'vt-trabajo';
      caja.setAttribute('aria-label', esResena ? 'Reseña de Google de un cliente' : 'Trabajo de Viveros Terra');
      let img; const cuerpo = doc.createElement('div');
      if (esResena) {
        img = doc.createElement('span'); img.className = 'vt-ini'; img.setAttribute('aria-hidden', 'true');
        img.textContent = aviso[1].charAt(0).toUpperCase();
        const est = doc.createElement('span'); est.className = 'vt-est'; est.textContent = '★★★★★ ';
        const fuente = doc.createElement('span'); fuente.textContent = 'Reseña en Google'; est.appendChild(fuente);
        est.setAttribute('aria-label', '5 estrellas, reseña en Google');
        const q = doc.createElement('blockquote'); q.textContent = '“' + aviso[2] + '”';
        const c = doc.createElement('cite'); c.textContent = aviso[1];
        cuerpo.appendChild(est); cuerpo.appendChild(q); cuerpo.appendChild(c);
      } else {
        img = doc.createElement('img');
        img.src = '/img/avisos/' + aviso[1] + '-200.webp';
        img.srcset = '/img/avisos/' + aviso[1] + '-200.webp 1x, /img/avisos/' + aviso[1] + '-400.webp 2x';
        img.alt = aviso[3]; img.width = 64; img.height = 64; img.decoding = 'async';
        const p = doc.createElement('p'); p.textContent = aviso[2]; cuerpo.appendChild(p);
      }
      // Versión de una línea para la tira de la home en celular (terra-inicio.css); en lo demás no se ve.
      const corto = doc.createElement('span'); corto.className = 'vt-corto-aviso';
      corto.textContent = esResena ? aviso[1] : aviso[3]; cuerpo.appendChild(corto);
      const a = doc.createElement('a');
      a.href = enlace(aviso); a.target = '_blank'; a.rel = 'noopener';
      a.setAttribute('data-cta', (esResena ? 'resena:' : 'aviso:') + aviso[0]);
      a.textContent = 'Cotiza por WhatsApp';
      const x = doc.createElement('button');
      x.type = 'button'; x.setAttribute('aria-label', 'Cerrar aviso'); x.textContent = '×';
      cuerpo.appendChild(a);
      caja.appendChild(img); caja.appendChild(cuerpo); caja.appendChild(x);
      doc.body.appendChild(caja);

      let encima = false; let temporizador = null;
      // Si con el aviso puesto la persona vuelve a los cotizadores, se esconde mientras estén a la vista.
      const apartar = () => { caja.style.visibility = estorba() ? 'hidden' : ''; };
      win.addEventListener('scroll', apartar, { passive: true });
      const quitar = (otro) => {
        win.removeEventListener('scroll', apartar);
        caja.classList.remove('is-visible');
        win.setTimeout(() => { if (caja.parentNode) caja.parentNode.removeChild(caja); }, 350);
        if (otro) win.setTimeout(mostrar, SIGUIENTE_MS);
      };
      const programar = () => { temporizador = win.setTimeout(() => { if (encima) programar(); else quitar(true); }, VISIBLE_MS); };
      caja.addEventListener('mouseenter', () => { encima = true; });
      caja.addEventListener('mouseleave', () => { encima = false; });
      caja.addEventListener('focusin', () => { encima = true; });
      caja.addEventListener('focusout', () => { encima = false; });
      x.addEventListener('click', () => { win.clearTimeout(temporizador); guardar(ses, 'vtAvisoCerrado', true); quitar(false); });
      a.addEventListener('click', () => { win.clearTimeout(temporizador); guardar(ses, 'vtAvisoCerrado', true); quitar(false); });
      win.requestAnimationFrame(() => win.requestAnimationFrame(() => caja.classList.add('is-visible')));
      programar();
    }
    // En la home el aviso espera a que la persona pase los cotizadores (y, en celular, también la portada): no tapa el
    // total que está calculando ni compite con el botón.
    const portada = doc.querySelector('.vt-inicio .vt-ini-port');
    const cotizadores = doc.querySelector('.vt-inicio .vt-ini-serv');
    function estorba() {
      if (portada && win.matchMedia('(max-width: 1023px)').matches && portada.getBoundingClientRect().bottom >= 0) return true;
      if (!cotizadores) return false;
      const c = cotizadores.getBoundingClientRect();
      return c.bottom > 0 && c.top < win.innerHeight;
    }
    function alPasar(seguir) {
      const alBajar = () => {
        if (estorba()) return;
        win.removeEventListener('scroll', alBajar);
        seguir();
      };
      win.addEventListener('scroll', alBajar, { passive: true });
    }
    win.setTimeout(mostrar, PRIMERO_MS);
  }

  const api = { AVISOS, RESENAS, MAX_VISITA, tipo, permitido, siguiente, enlace };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }
  root.VTAvisos = Object.freeze(api);
  iniciar(document, root);
})(typeof window !== 'undefined' ? window : globalThis);
