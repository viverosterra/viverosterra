/* Saludo de Año Nuevo 2027, pedido del dueño (2026-12-31). Temporal: borrar este archivo y su renglón en
   tools/site/plantillas/inicio.py después del 6 de enero. Un rollo de pasto se desenrolla sobre la portada, deja leer el
   saludo y se vuelve a enrollar. Sale una vez por navegador, hasta el 6 de enero inclusive (hora de Tampico); cualquier
   toque, tecla o desplazamiento lo quita, y si la persona ya empezó a usar la página no sale. */
(function () {
  'use strict';
  const INICIO = Date.parse('2026-12-31T00:00:00-06:00'), FIN = Date.parse('2027-01-07T00:00:00-06:00');
  const LLAVE = 'vt-saludo-2027';
  const ENTRA = 1000, LEE = 2700, SALE = 750;
  const GESTOS = ['pointerdown', 'keydown', 'wheel', 'touchmove'];
  const CSS = `.vt-an{position:fixed;inset:0;z-index:9999;overflow:hidden;cursor:pointer;-webkit-tap-highlight-color:transparent;contain:strict}
.vt-an__pasto{position:absolute;inset:0;clip-path:inset(0 0 100% 0);will-change:clip-path}
.vt-an__noche{position:absolute;inset:0;background:radial-gradient(ellipse 75% 42% at 50% 50%,rgba(3,20,12,.12),rgba(3,16,14,.72) 100%)}
.vt-an__pasto canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.vt-an__rollo{position:absolute;left:-4px;right:-4px;top:0;height:var(--r);margin-top:calc(var(--r)*-.5);overflow:hidden;will-change:transform;box-shadow:0 18px 30px rgba(10,20,8,.45)}
.vt-an__rollo canvas{position:absolute;left:0;top:0;width:100%;display:block;will-change:transform}
.vt-an__rollo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,6,2,.62),rgba(255,226,190,.16) 34%,rgba(255,226,190,.06) 50%,rgba(12,6,2,.72))}
.vt-an__t{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;font-family:"Archivo",Arial,sans-serif;padding:24px}
.vt-an__t p{margin:0}
.vt-an__a{font-family:"Fraunces",Georgia,serif;font-style:italic;font-weight:400;font-size:clamp(72px,10.5vw,152px);line-height:1;letter-spacing:-.02em;color:#FFF6DA;-webkit-text-stroke:.012em #FFF6DA;text-shadow:0 0 28px rgba(255,205,96,.6),0 3px 12px rgba(2,14,8,.9)}
.vt-an__n{height:var(--n)}
.vt-an__b{margin-top:10px!important;font-weight:600;font-size:clamp(19px,2.1vw,30px);line-height:1.3;text-shadow:0 1px 8px rgba(2,14,8,.95),0 0 3px rgba(2,14,8,.9)}
@media (prefers-reduced-motion:reduce){.vt-an__rollo{display:none}
.vt-an__pasto{clip-path:none}}`;
  const CURVA = 'cubic-bezier(.45,.05,.25,1)';

  function toca() {
    const t = Date.now();
    if (t < INICIO || t >= FIN || location.hash || document.visibilityState === 'hidden') return false;
    if (/[?&](gclid|gbraid|wbraid|fbclid|utm_medium=(cpc|paid))/i.test(location.search)) return false; // quien viene de un anuncio va directo
    try { return !localStorage.getItem(LLAVE); } catch (e) { return false; }
  }
  // Azar con semilla: el pasto sale igual siempre.
  function azar(s) { return () => ((s = Math.imul(s ^ (s >>> 15), 2246822519) + 0x6d2b79f5 | 0) >>> 0) / 4294967296; }

  function pintaPasto(c, c2, W, H, alto, centro) {
    const e = Math.min(window.devicePixelRatio || 1, W > 900 ? 1 : 2), r = azar(2027), g = c.getContext('2d');
    c.width = W * e; c.height = H * e; g.scale(e, e);
    const q = c2.getContext('2d'); c2.width = W * e; c2.height = H * e; q.scale(e, e);
    // El 2027 va en una máscara: ahí la hoja crece más clara, como dibujo de podadora.
    const m = document.createElement('canvas'); m.width = W; m.height = H;
    const k = m.getContext('2d', { willReadFrequently: true });
    k.textAlign = 'center'; k.textBaseline = 'middle'; k.lineJoin = 'round';
    const letra = (v) => 'italic 400 ' + v + 'px Fraunces, Georgia, serif';
    let t = alto * 1.28; k.font = letra(t);
    const an = k.measureText('2027').width, tope = W * .8; if (an > tope) { t *= tope / an; k.font = letra(t); }
    const cj = k.measureText('2027'), xx = W / 2 + (cj.actualBoundingBoxLeft - cj.actualBoundingBoxRight) / 2, yy = centro + (cj.actualBoundingBoxAscent - cj.actualBoundingBoxDescent) / 2;
    k.lineWidth = t * .05; k.fillText('2027', xx, yy); k.strokeText('2027', xx, yy);
    // Número encendido: halo cálido y base dorada; encima, las hojas.
    q.font = letra(t); q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round'; q.lineWidth = t * .05;
    q.shadowColor = 'rgba(255,190,70,.75)'; q.shadowBlur = 34 * e; q.fillStyle = q.strokeStyle = '#E9A72B'; q.fillText('2027', xx, yy); q.strokeText('2027', xx, yy); q.shadowColor = 'transparent'; q.lineCap = 'round';
    const px = k.getImageData(0, 0, W, H).data, en = (x, y) => px[((y | 0) * W + (x | 0)) * 4 + 3] > 120;
    const faja = Math.max(64, W / 12);
    g.fillStyle = '#2b5a1c'; g.fillRect(0, 0, W, H);
    const paso = W > 900 ? 5 : 3.6, osc = ['#2f6a20', '#387526', '#2a5f1d', '#41802b'], med = ['#3a7a28', '#448730', '#347024', '#4d9136'], cla = ['#FFE38C', '#FFD24D', '#FFF6D0', '#FFC636', '#FFEBA8'];
    g.lineCap = 'round';
    for (let y = -4; y < H + 8; y += paso) {
      const lotes = {}, oro = {};
      for (let x = -4; x < W + 4; x += paso) {
        const X = x + r() * paso, Y = y + r() * paso, d = X > 0 && X < W && Y > 0 && Y < H && en(X, Y) ? 1 : 0;
        const p = d === 1 ? cla : (Math.floor(X / faja) % 2 ? osc : med), col = p[r() * p.length | 0], l = (d ? 8 : 9) + r() * 6;
        const s = d ? oro : lotes; (s[col] = s[col] || []).push(X, Y, X + (r() - .5) * (d ? 5 : 7), Y - l * (d ? .8 : 1));
      }
      for (const [s, z] of [[lotes, g], [oro, q]]) for (const col in s) {
        const a = s[col]; z.strokeStyle = col; z.lineWidth = W > 900 ? 2 : 1.6; z.beginPath();
        for (let i = 0; i < a.length; i += 4) { z.moveTo(a[i], a[i + 1]); z.lineTo(a[i + 2], a[i + 3]); }
        z.stroke();
      }
    }
  }
  // Fuegos artificiales: cada cuadro se calcula con el tiempo, sin estado. Sin destellos de pantalla completa.
  function cohetes(c, W, H) {
    const e = Math.min(window.devicePixelRatio || 1, 1.5), r = azar(31), g = c.getContext('2d'), ancho = W > H;
    c.width = W * e; c.height = H * e;
    const col = [['#FFD766', '#FFF3C4'], ['#FF5FA8', '#FFD0E6'], ['#9BE564', '#EFFFD0'], ['#FFF6DA', '#FFD766'], ['#FF8A4C', '#FFE0B8'], ['#62D6E8', '#E0FBFF']];
    const sitio = ancho ? [[.15, .30], [.85, .26], [.10, .74], [.90, .72], [.30, .13], [.70, .13], [.24, .88], [.77, .88], [.50, .10], [.14, .32], [.87, .34]]
      : [[.25, .17], [.78, .13], [.20, .80], [.80, .76], [.52, .25], [.50, .90], [.86, .29], [.12, .30], [.5, .12], [.24, .84], [.78, .15]];
    const base = Math.min(W, H) * (ancho ? .30 : .40);
    const tiros = sitio.map(([x, y], i) => {
      const n = 72 + (r() * 20 | 0), R = base * (.72 + r() * .5), ps = [];
      for (let j = 0; j < n; j++) { const a = j / n * 6.283 + r() * .12, v = R * (j % 3 ? .88 + r() * .2 : .5 + r() * .14); ps.push([Math.cos(a) * v, Math.sin(a) * v, r()]); }
      return { x: x * W, y: y * H, t: 380 + i * 290, c: col[i % col.length], ps };
    });
    return (ms) => {
      g.setTransform(e, 0, 0, e, 0, 0); g.clearRect(0, 0, W, H); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round';
      for (const q of tiros) {
        const s = (ms - q.t) / 1000;
        if (s > -.3 && s < 0) { // sube
          const u = 1 + s / .3, y0 = q.y + H * .22 * (1 - u) * (1 - u); g.globalAlpha = .9; g.strokeStyle = q.c[1]; g.lineWidth = 2.4; g.beginPath(); g.moveTo(q.x, y0); g.lineTo(q.x, y0 + 26 * (1 - u) + 8); g.stroke();
        }
        if (s < 0 || s > 1.7) continue;
        if (s < .35) { // resplandor suave en el centro
          const h = g.createRadialGradient(q.x, q.y, 0, q.x, q.y, base * .5); g.globalAlpha = .5 * (1 - s / .35); h.addColorStop(0, q.c[0]); h.addColorStop(1, 'transparent'); g.fillStyle = h; g.fillRect(q.x - base, q.y - base, base * 2, base * 2);
        }
        const d = (v) => 1 - Math.exp(-4.2 * Math.max(0, v)), a = d(s), b = d(s - .17 - s * .10), cae = 34 * s * s, cae2 = 34 * Math.pow(Math.max(0, s - .17), 2), vida = Math.max(0, 1 - Math.pow(s / 1.7, 2.2));
        for (const p of q.ps) {
          g.globalAlpha = vida * (s > .7 ? .45 + .55 * Math.abs(Math.sin(s * 9 + p[2] * 6.28)) : 1);
          const x = q.x + p[0] * a, y = q.y + p[1] * a + cae; const v = g.globalAlpha; g.strokeStyle = q.c[0];
          g.beginPath(); g.moveTo(q.x + p[0] * b, q.y + p[1] * b + cae2); g.lineTo(x, y); g.globalAlpha = v * .28; g.lineWidth = 7; g.stroke(); g.globalAlpha = v; g.lineWidth = 2.6; g.stroke();
          g.fillStyle = q.c[1]; g.beginPath(); g.arc(x, y, 2.5, 0, 6.283); g.fill();
        }
      }
      g.globalAlpha = 1;
    };
  }
  // Por fuera, un rollo de pasto enseña la tierra y la raíz.
  function pintaTierra(c, W, R) {
    const r = azar(7), g = c.getContext('2d'), H = R * 3; c.width = W; c.height = H; c.style.height = H + 'px';
    g.fillStyle = '#4a2f1f'; g.fillRect(0, 0, W, H);
    for (let i = 0; i < W * H / 40; i++) { g.fillStyle = ['#3a2418', '#5d3d29', '#6e4b33', '#2e1b11'][r() * 4 | 0]; g.fillRect(r() * W, r() * H, 1 + r() * 4, 1 + r() * 3); }
    g.lineWidth = 1; for (let i = 0; i < W * H / 420; i++) { const x = r() * W, y = r() * H; g.strokeStyle = r() > .5 ? 'rgba(214,188,150,.5)' : 'rgba(125,180,85,.5)'; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + r() * 14 - 7, y + 6, x + r() * 26 - 13, y + 12); g.stroke(); }
  }

  function saluda() {
    const W = document.documentElement.clientWidth, H = window.innerHeight, quieto = matchMedia('(prefers-reduced-motion:reduce)').matches;
    const R = Math.round(Math.min(130, Math.max(72, H * .12))), N = Math.round(Math.min(W * .40, H * .36));
    const estilo = document.createElement('style'), caja = document.createElement('div');
    estilo.textContent = CSS; document.head.appendChild(estilo);
    caja.className = 'vt-an'; caja.style.setProperty('--r', R + 'px'); caja.style.setProperty('--n', N + 'px');
    caja.innerHTML = '<div class="vt-an__pasto"><canvas aria-hidden="true"></canvas><div class="vt-an__noche"></div><canvas class="vt-an__num" aria-hidden="true"></canvas><canvas class="vt-an__fx" aria-hidden="true"></canvas><div class="vt-an__t" role="status"><p class="vt-an__a">Feliz Año</p><p class="vt-an__n"><span style="position:absolute;clip-path:inset(50%)">2027</span></p><p class="vt-an__b">Los mejores deseos de Viveros Terra</p></div></div><div class="vt-an__rollo" aria-hidden="true"><canvas></canvas></div>';
    document.body.appendChild(caja);
    const pasto = caja.firstChild, rollo = caja.lastChild, n = caja.querySelector('.vt-an__n').getBoundingClientRect();
    pintaPasto(pasto.querySelector('canvas'), pasto.querySelector('.vt-an__num'), W, H, N, n.top + n.height / 2); pintaTierra(rollo.querySelector('canvas'), W + 8, R);
    let fuera = false, reloj, cuadro;
    const fx = cohetes(pasto.querySelector('.vt-an__fx'), W, H), t0 = performance.now();
    const anda = () => { fx(performance.now() - t0); cuadro = requestAnimationFrame(anda); };
    if (quieto) fx(1750); else anda();
    const quita = () => { cancelAnimationFrame(cuadro); caja.remove(); estilo.remove(); GESTOS.forEach((e) => removeEventListener(e, sal, true)); };
    const mueve = (de, a, ms) => {
      const o = { duration: ms, easing: CURVA, fill: 'forwards' }, y = (v) => 'translateY(' + v * (H + R) + 'px)';
      pasto.animate([{ clipPath: 'inset(0 0 ' + (100 - de * 100) + '% 0)' }, { clipPath: 'inset(0 0 ' + (100 - a * 100) + '% 0)' }], o);
      rollo.querySelector('canvas').animate([{ transform: 'translateY(' + -R * 2 * (1 - de) + 'px)' }, { transform: 'translateY(' + -R * 2 * (1 - a) + 'px)' }], o);
      return rollo.animate([{ transform: 'translateY(' + (de * (H + R * .5) - (de ? 0 : R * .5)) + 'px)' }, { transform: 'translateY(' + (a * (H + R * .5) - (a ? 0 : R * .5)) + 'px)' }], o);
    };
    function sal() {
      if (fuera) return; fuera = true; clearTimeout(reloj);
      if (quieto) { caja.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 200, fill: 'forwards' }).onfinish = quita; return; }
      const v = parseFloat(getComputedStyle(pasto).clipPath.split(' ')[2]) || 0;
      mueve(1 - v / 100, 0, SALE).onfinish = quita;
    }
    GESTOS.forEach((e) => addEventListener(e, sal, { capture: true, passive: true }));
    if (!quieto) mueve(0, 1, ENTRA);
    reloj = setTimeout(sal, (quieto ? 0 : ENTRA) + LEE);
  }
  if (!toca()) return;
  let ocupada = false;
  const usa = () => { ocupada = true; };
  GESTOS.forEach((e) => addEventListener(e, usa, { capture: true, passive: true }));
  const empieza = () => {
    GESTOS.forEach((e) => removeEventListener(e, usa, true));
    if (ocupada || window.scrollY > 0 || !toca()) return;
    try { localStorage.setItem(LLAVE, '1'); } catch (e) { return; }
    saluda();
  };
  const letras = () => document.fonts ? Promise.race([
    Promise.all([document.fonts.load('600 20px Archivo'), document.fonts.load('italic 400 80px Fraunces')]),
    new Promise((s) => setTimeout(s, 600))]).catch(() => {}) : Promise.resolve();
  const va = () => letras().then(() => setTimeout(empieza, 350));
  if (document.readyState === 'complete') va(); else addEventListener('load', va);
})();
