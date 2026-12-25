// public/js/vt-inicio.js
/* Cotizadores de la home (rediseño aprobado por el dueño, 2026-12-24): cada servicio cotiza en su propio renglón y el
   botón de WhatsApp lleva el mensaje ya escrito.
   - Los precios llegan en data-precios (JSON que escribe tools/site/plantillas/inicio.py desde datos.py y tools/pasto):
     aquí no vive ningún precio.
   - Las mensualidades salen de vt-mensualidades.js y el corte del sintético de vt-rollos.js: nunca de una fórmula propia.
   - El pasto natural usa la misma cuenta que vt-medidor.js (paridad en tests/vt-inicio.test.js).
   - Presta el enlace a la barra fija y al encabezado (window.VTBarra) y terra.js firma y mide los clics por su data-cta.
   Las funciones puras se exportan para node --test. */
(function (root) {
  'use strict';
  const EJEMPLO = [8, 6];
  const TOPE_SINTETICO = 5000; // m²: el mismo tope que vt-rollos.js
  const TOPE_OBRA = 1e6; // m²
  const ROLLO_NATURAL_M2 = 0.24; // rollo de 40 × 60 cm

  const dinero = (n) => '$' + Math.round(n).toLocaleString('es-MX');
  const num = (x) => x.toLocaleString('es-MX', { maximumFractionDigits: 1 });
  const lado = (x) => x.toLocaleString('es-MX', { maximumFractionDigits: 2 });
  const lineas = (a) => a.filter(Boolean).join('\n');
  const area = (l, a) => Math.round(l * a * 10) / 10;
  const limpio = (t) => String(t == null ? '' : t).trim();

  // "8", "6.5", "6,5", "1,000", "8 m", "6 metros". Cualquier otra cosa es NaN: nunca se adivina una medida.
  function leer(texto) {
    let v = limpio(texto);
    if (/^[1-9]\d{0,2}(,\d{3})+(\.\d+)?$/.test(v)) v = v.replace(/,/g, '');
    v = v.replace(',', '.').replace(/\s*(m|mts?|metros?)\.?$/i, '');
    return /^\d*\.?\d+$|^\d+\.$/.test(v) ? parseFloat(v) : NaN;
  }

  const AVISO_GRANDE = 'Cada lado debe medir menos de 1,000 m. Escríbenos y lo cotizamos como proyecto.';
  const LADO_MINIMO = 0.3; // m
  const AVISO_CHICO = `Cada lado debe medir al menos ${LADO_MINIMO} m, por ejemplo 8 o 6.5.`;
  const AVISO_NUMERO = 'Escribe los metros solo con números, por ejemplo 8 o 6.5.';

  /* textos: [largo, ancho]; escribiendo: índice del campo con el foco, para no regañar por el "0" de "0.8".
     Devuelve {medidas: [l, a] | null, malos: [bool, bool], aviso, grande, empezo}. */
  function medidas(textos, escribiendo) {
    const v = textos.map((t) => (limpio(t) === '' ? null : leer(t)));
    const malos = v.map((x, i) => x !== null && !(x >= LADO_MINIMO && x < 1000)
      && !(i === escribiendo && /^0?[.,]?0*$/.test(limpio(textos[i]))));
    const grande = v.some((x) => x >= 1000);
    const chico = malos.some((malo, i) => malo && (v[i] < LADO_MINIMO || /^-\s*[\d.,]+/.test(limpio(textos[i]))));
    const aviso = grande ? AVISO_GRANDE : chico ? AVISO_CHICO : malos.some(Boolean) ? AVISO_NUMERO : '';
    const completas = !aviso && v.every((x) => x >= LADO_MINIMO);
    // Lo que ya escribió, aunque falte un lado: va en el mensaje sin total (un dato malo no se manda).
    const escrito = ['Largo', 'Ancho'].map((n, i) => v[i] >= LADO_MINIMO && `${n}: ${lado(v[i])} m`).filter(Boolean).join(', ');
    return { medidas: completas ? v : null, malos, aviso, grande, empezo: v.some((x) => x !== null), escrito };
  }

  function planes(total, M) {
    const plazo = M.plazosDisponibles(total).slice(-1)[0];
    if (!plazo) return '';
    const t = M.totalAPlazos(total, plazo);
    return `O ${plazo} mensualidades de ${dinero(t / plazo)} con tarjeta de crédito (total ${dinero(t)}). El contado es el precio más bajo.`;
  }

  const TERRENOS = { listo: 'limpio, nivelado y con tierra negra', falta: 'le falta preparación', nose: 'no sé qué le falta' };
  const ESPERA = { antes: 'Tu total', monto: '—', detalle: 'Escribe largo y ancho para verlo.' };

  // e: {modo, medidas: resultado de medidas(), terreno, colonia}. P: precios. M: VTMensualidades.
  function natural(e, P, M) {
    const m = e.medidas.medidas;
    const [l, a] = m || EJEMPLO;
    const m2 = area(l, a);
    const instalado = e.modo === 'instalado';
    const mayoreo = !instalado && m2 >= P.minimo;
    const precio = instalado ? P.instalado : mayoreo ? P.mayoreo : P.solo;
    const desde = instalado || mayoreo;
    const total = Math.round(m2 * precio);
    const rollos = Math.ceil((l * a) / ROLLO_NATURAL_M2 - 1e-6);
    const que = instalado ? (m ? 'instalados' : 'instalado') : mayoreo ? 'de mayoreo' : 'solo el pasto';
    const ejemplo = !m && !e.medidas.empezo;
    const etiqueta = !m && !ejemplo ? ESPERA : {
      antes: (m ? num(m2) + ' m² ' : `Ejemplo de ${EJEMPLO[0]} × ${EJEMPLO[1]} m `) + que + (desde ? ', desde' : ''),
      monto: dinero(total), detalle: instalado ? 'con IVA, con terreno listo' : 'no lleva IVA' };
    const terreno = e.terreno === 'listo' ? 'Terreno listo quiere decir limpio, nivelado y con tierra negra. '
      : 'Si falta limpieza, herbicida, tierra negra o nivelar, se cotiza aparte: mándanos una foto y te decimos antes qué necesita. ';
    const sube = !instalado && m && !mayoreo && total > P.minimo * P.mayoreo;
    const suelto = (mayoreo ? '' : sube ? `Te conviene pedir ${num(P.minimo)} m²: con precio de mayoreo cuestan ${dinero(P.minimo * P.mayoreo)}, sin contar la entrega. ` : `Desde ${num(P.minimo)} m² baja a ${dinero(P.mayoreo)} por m². `)
      + 'Lo recoges en el vivero o te lo llevamos; la entrega se cotiza según tu colonia. ';
    const colonia = limpio(e.colonia);
    const mensaje = m ? lineas([
      `Hola, quiero cotizar pasto San Agustín ${instalado ? 'instalado' : mayoreo ? 'de mayoreo, solo el pasto' : 'sin instalar'}.`,
      `Medidas: ${lado(l)} × ${lado(a)} m = ${num(m2)} m²`,
      `Estimado de la web: ${desde ? 'desde ' : ''}${dinero(total)} ${instalado ? 'con IVA' : '(no lleva IVA)'}`,
      instalado && TERRENOS[e.terreno] && 'Terreno: ' + TERRENOS[e.terreno],
      colonia && 'Colonia: ' + colonia,
      instalado && 'Te mando foto del área.',
    ]) : lineas([ // sin las dos medidas también va todo lo que ya eligió o escribió
      e.medidas.grande ? 'Hola, tengo un proyecto grande de pasto San Agustín y quiero cotizarlo.'
        : `Hola, quiero cotizar pasto San Agustín${!instalado ? ' sin instalar' : e.medidas.escrito || e.terreno || colonia ? ' instalado' : ''}.`,
      e.medidas.grande && 'Modalidad: ' + (instalado ? 'instalado' : 'solo el pasto'),
      e.medidas.escrito,
      instalado && TERRENOS[e.terreno] && 'Terreno: ' + TERRENOS[e.terreno],
      colonia && 'Colonia: ' + colonia,
    ]);
    return { ...etiqueta, total: m ? total : null, m2: m ? m2 : null, largo: l, ancho: a,
      tendido: Boolean(m) || ejemplo,
      rollos: m || ejemplo ? (rollos === 1 ? '1 rollo' : `${num(rollos)} rollos`) : '',
      medida: m ? `de 40 por 60 cm para cubrir ${lado(l)} × ${lado(a)} m = ${num(m2)} m².`
        : ejemplo ? `de 40 por 60 cm en un patio de ${l} × ${a} m. Escribe tus medidas y ve el tuyo.`
          : 'Escribe largo y ancho para ver cuántos rollos lleva tu patio.',
      nota: ((instalado ? P.incluye + ' ' + terreno : suelto) + (m ? planes(total, M) : '')).trim(),
      boton: m ? 'Mandar mi cotización' : 'Cotizar pasto por WhatsApp', mensaje, pideTerreno: instalado };
  }

  // R: VTRollos (corte en tiras de 2 m con 10% de margen). Precio por volumen del modelo más económico.
  function sintetico(e, P, M, R) {
    const m0 = e.medidas.medidas;
    const [l, a] = m0 || EJEMPLO;
    const m2 = area(l, a);
    const instalado = e.modo === 'instalado';
    const tope = l * a > TOPE_SINTETICO;
    const m = m0 && !tope ? m0 : null;
    const corte = tope ? null : R.corte(l, a);
    const pide = corte ? Math.max(P.minimoPedido, corte.m2) : 0;
    const unidad = pide >= P.rolloM2 ? P.rollo : pide >= P.desdeT2 ? P.t2 : P.t1;
    const total = Math.round(instalado ? m2 * P.instalado : pide * unidad);
    const prefijo = m0 ? '' : `Ejemplo de ${EJEMPLO[0]} × ${EJEMPLO[1]} m: `;
    let etiqueta;
    if (tope) etiqueta = { antes: `Más de ${num(TOPE_SINTETICO)} m²`, monto: 'Proyecto', detalle: 'Mándanos la medida y lo cotizamos aparte.' };
    else if (!m0 && e.medidas.empezo) etiqueta = ESPERA;
    else etiqueta = { antes: prefijo + (instalado ? `${num(m2)} m² instalados, desde` : `${num(pide)} m² del modelo más económico`),
      monto: dinero(total), detalle: instalado ? 'con IVA' : `con IVA, sin envío (${dinero(unidad)} por m², modelo ${P.modelo})` };
    const conviene = pide < P.rolloM2 && total > P.rollo * P.rolloM2
      ? `Te conviene el rollo completo de ${P.rolloM2} m²: cuesta ${dinero(P.rollo * P.rolloM2)}. ` : '';
    const envio = pide < P.minimoEnvio
      ? `Menos de ${P.minimoEnvio} m² se recoge en el vivero de Ciudad Madero; para envío el mínimo es ${P.minimoEnvio} m². `
      : 'El envío se cobra aparte, según tu estado. ';
    const nota = tope ? '' : etiqueta === ESPERA && !instalado
      ? 'Los rollos son de 2 m de ancho; al total le sumamos el margen para cortes. El envío se cobra aparte, según tu estado.' : (instalado
      ? 'Depende del modelo. Retirar lo que haya, nivelar y la base que drena se cotizan aparte, igual que el sobrante para cortes. '
      : `${m0 ? `Tu área es de ${num(m2)} m². ` : ''}Los rollos son de 2 m de ancho y los ${num(pide)} m² ya incluyen el margen para cortes. ${conviene}${envio}`)
      + (m ? planes(total, M) : '');
    const ciudad = limpio(e.ciudad);
    const mensaje = m0 ? lineas([`Hola, quiero cotizar pasto sintético${instalado ? ' instalado' : ', solo el material'}.`,
      `Medidas: ${lado(l)} × ${lado(a)} m = ${num(m2)} m²`,
      m && `Estimado de la web: desde ${dinero(total)} con IVA${instalado ? '' : ` por ${num(pide)} m² del ${P.modelo}, sin envío`}`,
      ciudad && 'Ciudad: ' + ciudad, '¿Qué modelo me recomiendan?'])
      : lineas([`Hola, quiero cotizar pasto sintético${instalado ? ' instalado' : ''}.`, e.medidas.escrito, ciudad && 'Ciudad: ' + ciudad]);
    return { ...etiqueta, total: m ? total : null, pide, nota: nota.trim(),
      boton: m0 ? 'Mandar mi cotización' : 'Cotizar sintético por WhatsApp', mensaje };
  }

  const TAMANOS = {
    chico: 'Mide hasta 200 m².', mediano: 'Mide de 200 a 500 m².', grande: 'Mide 500 m² o más.',
  };
  function jardin(e, P) {
    const mes = dinero(P.mantenimiento);
    const segun = 'Según tu jardín';
    const etiqueta = e.que === 'diseno' ? { antes: 'Plan Terra de diseño, desde', monto: dinero(P.diseno), detalle: 'con IVA' }
      : e.que === 'riego' ? { antes: 'Riego automático, desde', monto: dinero(P.riego[0]), detalle: 'por m², con IVA' }
        : e.tamano === 'mediano' ? { antes: 'De 200 a 500 m²', monto: segun, detalle: 'con visita cada 15 días' }
          : e.tamano === 'grande' ? { antes: '500 m² o más', monto: segun, detalle: 'con visita cada semana' }
            : { antes: e.tamano === 'chico' ? 'Hasta 200 m², una visita al mes, desde' : 'Hasta 200 m², desde', monto: mes, detalle: 'al mes, con IVA' };
    const nota = e.que === 'diseno'
      ? 'En los planes Esencial y Completo, el costo del diseño se descuenta si contratas la ejecución con nosotros.'
      : e.que === 'riego' ? `De ${dinero(P.riego[0])} a ${dinero(P.riego[1])} por m². La garantía es de ${P.garantiaRiego} en materiales e instalación.`
        : 'Incluye poda, fertilización y control de plagas. El precio depende del tamaño y la frecuencia.';
    const colonia = limpio(e.colonia);
    const tamano = e.que === 'mantenimiento' && TAMANOS[e.tamano];
    const mensaje = lineas([
      e.que === 'diseno' ? 'Hola, quiero el diseño de mi jardín.' : e.que === 'riego' ? 'Hola, quiero cotizar riego automático.'
        : 'Hola, quiero mantenimiento para mi jardín.',
      tamano && tamano + (e.tamano === 'chico' ? ` Vi desde ${mes} al mes.` : ''), colonia && 'Colonia: ' + colonia]);
    return { ...etiqueta, nota, mensaje, pideTamano: e.que === 'mantenimiento', foto: e.que === 'riego',
      boton: e.que === 'diseno' ? 'Cotizar mi diseño' : e.que === 'riego' ? 'Cotizar mi riego' : 'Cotizar mi mantenimiento' };
  }

  function plantas(e) {
    const otra = limpio(e.otra);
    const lista = (e.elegidas || []).concat(otra || []);
    const mensaje = lineas([lista.length ? 'Hola, busco: ' + lista.join(', ') + '.' : 'Hola, busco una planta.',
      lista.length ? '¿Qué tamaños y precios tienen?' : 'Te mando foto de la que quiero.',
      e.entrega === 'recoger' && 'Paso al vivero.', e.entrega === 'llevar' && 'La quiero a domicilio.']);
    return { mensaje, boton: lista.length ? 'Preguntar por estas plantas' : 'Mandar foto de la que busco' };
  }

  function empresas(e, P) {
    const que = e.que || [];
    const metros = limpio(e.metros);
    const lugar = limpio(e.lugar);
    let cifra = metros.replace(/\s*(m2|m²|metros cuadrados)$/i, '');
    if (/^[1-9]\d{0,2}(\.\d{3})+$/.test(cifra)) cifra = cifra.replace(/\./g, ''); // "1.500" en una obra son mil quinientos
    const m2 = Math.round(leer(cifra));
    const mal = metros !== '' && !(m2 > 0 && m2 < TOPE_OBRA);
    const pasto = que.includes('pasto de mayoreo');
    const ok = pasto && m2 >= P.minimo && m2 < TOPE_OBRA;
    const faltan = pasto && m2 > 0 && m2 < P.minimo;
    const etiqueta = ok ? { antes: `${num(m2)} m² de pasto, desde`, monto: dinero(m2 * P.mayoreo), detalle: 'solo el pasto, no lleva IVA' }
      : { antes: 'Pasto de mayoreo, desde', monto: dinero(P.mayoreo),
        detalle: faltan ? `por m² desde ${num(P.minimo)} m². Te faltan ${num(P.minimo - m2)} m²` : `por m², desde ${num(P.minimo)} m². No lleva IVA` };
    const mensaje = lineas(['Hola, cotizo para una empresa.', que.length && 'Necesito: ' + que.join(', ') + '.',
      metros && !mal && 'Metros cuadrados: ' + num(m2),
      ok && `Estimado de la web: desde ${dinero(m2 * P.mayoreo)}, solo el pasto (no lleva IVA)`, lugar && 'Ubicación: ' + lugar]);
    return { ...etiqueta, mensaje, aviso: !mal ? '' : m2 >= TOPE_OBRA ? `Revisa los metros: escribe menos de ${num(TOPE_OBRA)}.` : 'Escribe los metros cuadrados solo con números, por ejemplo 600.', boton: 'Pedir cotización de obra' };
  }

  const api = { leer, medidas, natural, sintetico, jardin, plantas, empresas, dinero };
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
    return;
  }

  /* ---------- página ---------- */
  function iniciar(doc, win) {
    const caja = doc.querySelector('[data-vt-inicio]');
    if (!caja || !win.VTMensualidades || !win.VTRollos || !win.VTTerra) return; // sin las fórmulas oficiales queda el HTML
    const $ = (s, r) => (r || doc).querySelector(s);
    const $$ = (s, r) => Array.from((r || doc).querySelectorAll(s));
    const P = JSON.parse(caja.dataset.precios);
    const wa = caja.dataset.wa;
    const angosto = win.matchMedia('(max-width: 899px)');
    const enlace = (texto) => `https://wa.me/${wa}?text=${encodeURIComponent(texto + '\n\n' + win.VTTerra.FIRMA)}`;
    const uno = (p, n) => { const e = $(`[data-n="${n}"]:checked`, p); return e ? e.value : ''; };
    const varios = (p, n) => $$(`[data-n="${n}"]:checked`, p).map((e) => e.value);
    const texto = (p, n) => $(`[data-n="${n}"]`, p).value;
    const pon = (el, t) => { if (el && el.textContent !== t) el.textContent = t; };

    function marcar(e, malo) { if (malo) e.setAttribute('aria-invalid', 'true'); else e.removeAttribute('aria-invalid'); }
    function avisar(p, aviso) {
      const error = $('[data-error]', p);
      pon($('span', error), aviso);
      error.hidden = !aviso;
    }

    // Marca el campo que esté mal y dice cómo corregirlo, sin borrar lo escrito.
    function leerMedidas(p) {
      const campos = $$('[data-m]', p);
      const r = medidas(campos.map((e) => e.value), campos.indexOf(doc.activeElement));
      campos.forEach((e, i) => marcar(e, r.malos[i]));
      avisar(p, r.aviso);
      return r;
    }

    // Al llegar se ve tendido el ejemplo; a medio escribir, tierra con la primera hilera; con las dos medidas se tiende el suyo.
    let tendido = '';
    function dibujar(p, r) {
      const caja2 = $('[data-patio]', p);
      const svg = $('svg', caja2);
      const w = Math.max(r.largo, r.ancho) * 100;
      const h = Math.min(r.largo, r.ancho) * 100;
      const o = w * 0.05;
      svg.setAttribute('viewBox', `${-o} ${-o} ${w + 2 * o} ${h + 2 * o}`);
      const orilla = $('[data-orilla]', svg);
      orilla.setAttribute('width', w);
      orilla.setAttribute('height', h);
      $$('[data-r]', svg).forEach((x) => { x.setAttribute('width', w); x.setAttribute('height', r.tendido ? h : 160); });
      const clave = r.m2 ? r.largo + 'x' + r.ancho : '';
      if (clave === tendido) return;
      tendido = clave;
      caja2.classList.remove('is-tendiendo');
      if (clave) { void caja2.offsetWidth; caja2.classList.add('is-tendiendo'); }
    }

    function pintar(p, r) {
      ['antes', 'monto', 'detalle', 'nota', 'rollos', 'medida'].forEach((k) => { if (r[k] !== undefined) pon($(`[data-o="${k}"]`, p), r[k]); });
      const boton = $('[data-ir]', p);
      boton.href = enlace(r.mensaje);
      pon($('span[data-o="boton"]', boton), r.boton);
      pon($('[data-o="mensaje"]', p), r.mensaje + '\n\n' + win.VTTerra.FIRMA);
    }

    const COTIZADORES = {
      natural(p) {
        const r = natural({ modo: uno(p, 'modo'), medidas: leerMedidas(p), terreno: uno(p, 'terreno'), colonia: texto(p, 'colonia') }, P.natural, win.VTMensualidades);
        $('[data-terreno]', p).hidden = !r.pideTerreno;
        dibujar(p, r);
        return r;
      },
      sintetico: (p) => sintetico({ modo: uno(p, 'modo'), medidas: leerMedidas(p), ciudad: texto(p, 'ciudad') }, P.sintetico, win.VTMensualidades, win.VTRollos),
      jardin(p) {
        const r = jardin({ que: uno(p, 'que'), tamano: uno(p, 'tam'), colonia: texto(p, 'colonia') }, P.jardin);
        $('[data-tam]', p).hidden = !r.pideTamano;
        $('figure', p).hidden = !r.foto;
        return r;
      },
      plantas: (p) => plantas({ elegidas: varios(p, 'planta'), otra: texto(p, 'otra'), entrega: uno(p, 'entrega') }),
      empresas(p) {
        const r = empresas({ que: varios(p, 'que'), metros: texto(p, 'metros'), lugar: texto(p, 'lugar') }, P.natural);
        marcar($('[data-n="metros"]', p), Boolean(r.aviso));
        avisar(p, r.aviso);
        return r;
      },
    };

    // El lector de pantalla oye el total una sola vez, cuando la persona deja de escribir.
    const relojes = new Map();
    function anunciar(p) {
      win.clearTimeout(relojes.get(p));
      relojes.set(p, win.setTimeout(() => {
        pon($('[role="status"]', p), ['antes', 'monto', 'detalle'].map((k) => { const e = $(`[data-o="${k}"]`, p); return e ? e.textContent : ''; }).join(' ').trim());
      }, 900));
    }

    Object.keys(COTIZADORES).forEach((k) => {
      const p = $(`[data-cotiza="${k}"]`, caja);
      if (!p) return;
      const actualizar = () => { const r = COTIZADORES[k](p); pintar(p, r); return r; };
      // La barra fija y el encabezado mandan la misma cotización que el renglón abierto; si en ese no se ha escrito nada,
      // vuelven a su mensaje de siempre.
      let suya = null;
      const llena = () => $$('input', p).some((e) => (e.type === 'text' ? e.value !== '' : e.checked !== e.defaultChecked));
      const barra = () => {
        if (!win.VTBarra) return;
        if (suya) win.VTBarra.prestar('inicio', $('[data-ir]', p).href, suya.boton === 'Mandar mi cotización' ? suya.boton : '');
        else win.VTBarra.soltar('inicio');
      };
      p.closest('details').addEventListener('toggle', (e) => { if (e.currentTarget.open) barra(); });
      p.addEventListener('input', () => {
        const r = actualizar();
        suya = llena() ? r : null;
        barra();
        anunciar(p);
      });
      p.addEventListener('focusout', () => win.setTimeout(actualizar));
      // Al volver con «atrás» el navegador repone lo escrito sin avisar: se recalcula con eso.
      win.addEventListener('pageshow', () => win.setTimeout(() => {
        const r = actualizar();
        suya = llena() ? r : null;
        if (suya && p.closest('details').open) barra();
      }));
      actualizar();
    });

    // Un servicio abierto a la vez: al abrir otro, el renglón tocado se queda en su lugar aunque se cierre el de arriba.
    const servicios = $$('details[data-servicio]', caja);
    servicios.forEach((d) => $('summary', d).addEventListener('click', (e) => {
      if (d.open) return;
      const antes = e.currentTarget.getBoundingClientRect().top;
      servicios.forEach((o) => { if (o !== d) o.open = false; });
      win.scrollBy(0, e.currentTarget.getBoundingClientRect().top - antes);
    }));
    // En computadora caben abiertos el cotizador de pasto y todas las reseñas; en celular quedan a un toque.
    if (!angosto.matches) {
      servicios[0].open = true;
      $$('[data-abre-ancho]').forEach((d) => { d.open = true; });
    }

    // Mientras se escribe en celular, la barra fija se quita para no tapar el campo ni el resultado.
    const escribe = (si) => doc.body.classList.toggle('vt-ini-escribe', si);
    caja.addEventListener('focusin', (e) => escribe(e.target.matches('input[type="text"]')));
    caja.addEventListener('focusout', () => escribe(false));
  }

  root.VTInicio = Object.freeze(api);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => iniciar(document, root), { once: true });
  else iniciar(document, root);
})(typeof window !== 'undefined' ? window : globalThis);
