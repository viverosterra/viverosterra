// node --test public/js/tests/vt-inicio.test.js
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const I = require('../vt-inicio.js');
const Medidor = require('../vt-medidor.js');
const M = require('../vt-mensualidades.js');
const R = require('../vt-rollos.js');
const { precios: P, iniciales } = require('./casos-inicio.json');

const con = (l, a) => I.medidas([String(l), String(a)], -1);
const vacias = I.medidas(['', ''], -1);
const natural = (e) => I.natural({ modo: 'instalado', medidas: vacias, terreno: '', colonia: '', ...e }, P.natural, M);
const sintetico = (e) => I.sintetico({ modo: 'material', medidas: vacias, ciudad: '', ...e }, P.sintetico, M, R);

test('lee medidas como las escribe la gente y nunca adivina', () => {
  for (const [texto, valor] of [['8', 8], ['6.5', 6.5], ['6,5', 6.5], [' 8 m ', 8], ['6 metros', 6], ['1,000', 1000], ['1,250.5', 1250.5], ['.5', 0.5], ['0,500', 0.5]]) {
    assert.equal(I.leer(texto), valor, texto);
  }
  for (const texto of ['', 'ocho', '-5', '8x6', '1.2.3', '8 pies']) assert.ok(Number.isNaN(I.leer(texto)), texto);
});

test('medida inválida: marca solo el campo malo y dice cómo corregirlo', () => {
  const r = I.medidas(['8', 'ocho'], -1);
  assert.equal(r.medidas, null);
  assert.deepEqual(r.malos, [false, true]);
  assert.match(r.aviso, /solo con números/);
  assert.match(I.medidas(['1000', '5'], -1).aviso, /menos de 1,000 m/);
  assert.equal(I.medidas(['1000', '5'], -1).grande, true);
  assert.equal(I.medidas(['0', '6'], -1).malos[0], true);
  assert.equal(I.medidas(['0.', '6'], 0).aviso, '', 'mientras se escribe 0.8 no regaña por el 0');
  assert.deepEqual(I.medidas(['8', ''], -1), { medidas: null, malos: [false, false], aviso: '', grande: false, empezo: true, escrito: 'Largo: 8 m' });
  for (const t of ['0', '-5', '0.2']) assert.match(I.medidas([t, '6'], -1).aviso, /al menos 0\.3 m/, t);
});

test('estado inicial: el mismo que escribe la plantilla', () => {
  const calculado = { natural: natural({}), sintetico: sintetico({}), jardin: I.jardin({ que: 'mantenimiento' }, P.jardin),
    plantas: I.plantas({ elegidas: [] }), empresas: I.empresas({ que: [] }, P.natural) };
  for (const [clave, esperado] of Object.entries(iniciales)) {
    for (const [campo, valor] of Object.entries(esperado)) assert.equal(calculado[clave][campo], valor, `${clave}.${campo}`);
  }
});

test('pasto natural: el mismo total que vt-medidor.js, y mayoreo solo desde el mínimo', () => {
  const p = P.natural;
  const modos = { instalado: { precio: p.instalado, desde: true }, solo: { precio: p.solo, desde: false }, mayoreo: { precio: p.mayoreo, desde: true, minimo: p.minimo } };
  let semilla = 3;
  const azar = () => { semilla = (semilla * 16807) % 2147483647; return semilla / 2147483647; };
  for (let i = 0; i < 400; i += 1) {
    const l = Math.round((0.3 + azar() * 60) * 100) / 100;
    const a = Math.round((0.3 + azar() * 50) * 100) / 100;
    const modo = i % 2 ? 'solo' : 'instalado';
    const m2 = Math.round(l * a * 10) / 10;
    const oficial = Medidor.calcular(l, a, modo === 'solo' && m2 >= p.minimo ? 'mayoreo' : modo, modos);
    const r = natural({ modo, medidas: con(l, a) });
    assert.equal(r.total, oficial.total, `${l} × ${a} ${modo}`);
    const plazo = M.plazosDisponibles(r.total).pop();
    assert.equal(r.nota.includes('mensualidades'), Boolean(plazo));
    if (plazo) assert.ok(r.nota.includes(I.dinero(M.totalAPlazos(r.total, plazo))));
  }
  assert.match(natural({ modo: 'solo', medidas: con(25, 20) }).antes, /de mayoreo, desde/);
  assert.equal(natural({ modo: 'solo', medidas: con(25, 20) }).monto, '$30,000');
  assert.equal(natural({ modo: 'solo', medidas: con(24.9, 20) }).total, 42330);
});

test('pasto natural: IVA solo en el instalado y mensaje completo', () => {
  const r = natural({ medidas: con(8, 6), terreno: 'falta', colonia: ' Petrolera ' });
  assert.equal(r.mensaje, ['Hola, quiero cotizar pasto San Agustín instalado.', 'Medidas: 8 × 6 m = 48 m²',
    'Estimado de la web: desde $5,760 con IVA', 'Terreno: le falta preparación', 'Colonia: Petrolera', 'Te mando foto del área.'].join('\n'));
  assert.deepEqual([r.rollos, r.medida], ['200 rollos', 'de 40 por 60 cm para cubrir 8 × 6 m = 48 m².']);
  assert.equal(r.boton, 'Mandar mi cotización');
  const solo = natural({ modo: 'solo', medidas: con(8, 6), terreno: 'falta' });
  assert.match(solo.mensaje, /\(no lleva IVA\)/);
  assert.doesNotMatch(solo.mensaje + solo.detalle, /con IVA|Terreno/);
  assert.equal(solo.pideTerreno, false);
  assert.equal(natural({ medidas: con(1200, 5) }).mensaje,
    'Hola, tengo un proyecto grande de pasto San Agustín y quiero cotizarlo.\nModalidad: instalado\nLargo: 1,200 m, Ancho: 5 m');
});

test('los rollos salen del área exacta, sin redondear antes', () => {
  assert.equal(natural({ medidas: con(3.1, 3.1) }).rollos, '41 rollos');
  assert.equal(natural({ medidas: con(2.4, 2.4) }).rollos, '24 rollos');
  assert.doesNotMatch(sintetico({ medidas: I.medidas(['8', ''], -1) }).nota, /53 m²/);
});

test('sin medidas, el mensaje no pierde lo que la persona ya eligió', () => {
  assert.equal(natural({}).mensaje, 'Hola, quiero cotizar pasto San Agustín.');
  assert.equal(natural({ modo: 'solo', colonia: 'Petrolera', terreno: 'falta' }).mensaje,
    'Hola, quiero cotizar pasto San Agustín sin instalar.\nColonia: Petrolera');
  assert.equal(natural({ terreno: 'falta', medidas: I.medidas(['8', ''], -1) }).mensaje,
    'Hola, quiero cotizar pasto San Agustín instalado.\nLargo: 8 m\nTerreno: le falta preparación');
  assert.equal(sintetico({ modo: 'instalado', ciudad: 'Tampico' }).mensaje, 'Hola, quiero cotizar pasto sintético instalado.\nCiudad: Tampico');
});

test('pasto solo: avisa cuando 500 m² de mayoreo cuestan menos que lo que pidió', () => {
  const p = P.natural;
  assert.match(natural({ modo: 'solo', medidas: con(49, 10) }).nota, /Te conviene pedir 500 m²: con precio de mayoreo cuestan \$30,000/);
  assert.ok(490 * p.solo > p.minimo * p.mayoreo);
  assert.doesNotMatch(natural({ modo: 'solo', medidas: con(10, 10) }).nota, /Te conviene/);
  assert.doesNotMatch(natural({ medidas: con(49, 10) }).nota, /Te conviene/);
});

test('medida a medias: no enseña el ejemplo como si fuera su total ni lo manda', () => {
  for (const r of [natural({ medidas: I.medidas(['8', ''], -1) }), sintetico({ medidas: I.medidas(['8', ''], -1) })]) {
    assert.equal(r.monto, '—');
    assert.equal(r.total, null);
    assert.doesNotMatch(r.mensaje, /\$|Medidas/);
  }
});

test('pasto sintético: corte de vt-rollos.js, precio por volumen y mínimo de envío', () => {
  const s = P.sintetico;
  for (const [l, a] of [[1, 1], [3, 2], [4, 2.5], [5, 4], [8, 6], [10, 5], [12.4, 7.3], [40, 30]]) {
    const r = sintetico({ medidas: con(l, a) });
    const pide = Math.max(s.minimoPedido, R.corte(l, a).m2);
    const unidad = pide >= s.rolloM2 ? s.rollo : pide >= s.desdeT2 ? s.t2 : s.t1;
    assert.equal(r.pide, pide);
    assert.equal(r.total, Math.round(pide * unidad), `${l} × ${a}`);
    assert.equal(/se recoge en el vivero/.test(r.nota), pide < s.minimoEnvio);
  }
  assert.match(sintetico({ medidas: con(7, 6) }).nota, /Te conviene el rollo completo de 50 m²: cuesta \$6,950/);
  assert.equal(sintetico({ modo: 'instalado', medidas: con(8, 6) }).total, Math.round(48 * s.instalado));
  const grande = sintetico({ medidas: con(80, 80) });
  assert.deepEqual([grande.monto, grande.total], ['Proyecto', null]);
  assert.match(grande.mensaje, /80 × 80 m = 6,400 m²/);
  assert.doesNotMatch(grande.mensaje, /Estimado/);
});

test('jardín: el tamaño solo cuenta para mantenimiento', () => {
  const j = (e) => I.jardin({ que: 'mantenimiento', tamano: '', colonia: '', ...e }, P.jardin);
  assert.equal(j({ tamano: 'grande' }).monto, 'Según tu jardín');
  assert.equal(j({ que: 'diseno', tamano: 'grande' }).monto, '$3,000');
  assert.doesNotMatch(j({ que: 'riego', tamano: 'grande' }).mensaje, /500/);
  assert.equal(j({ tamano: 'chico', colonia: 'Águila' }).mensaje,
    'Hola, quiero mantenimiento para mi jardín.\nMide hasta 200 m². Vi desde $750 al mes.\nColonia: Águila');
});

test('plantas y empresas: el mensaje lleva lo elegido; el estimado, solo desde el mínimo de mayoreo', () => {
  assert.equal(I.plantas({ elegidas: ['palma areca'], otra: ' croton ', entrega: 'llevar' }).mensaje,
    'Hola, busco: palma areca, croton.\n¿Qué tamaños y precios tienen?\nLa quiero a domicilio.');
  const e = (x) => I.empresas({ que: ['pasto de mayoreo'], metros: '', lugar: '', ...x }, P.natural);
  assert.equal(e({ metros: '1,200' }).monto, '$72,000');
  assert.match(e({ metros: '1,200' }).mensaje, /desde \$72,000, solo el pasto \(no lleva IVA\)/);
  for (const t of ['600 m²', '600 m2']) assert.equal(e({ metros: t }).monto, '$36,000');
  assert.equal(e({ metros: '1.500' }).monto, '$90,000');
  assert.equal(e({ metros: '499.99' }).monto, '$30,000');
  assert.match(e({ metros: '1000000' }).aviso, /menos de 1,000,000/);
  for (const t of ['-5', 'abc', '0', '99999999']) {
    assert.ok(e({ metros: t }).aviso, t);
    assert.doesNotMatch(e({ metros: t }).mensaje, /Metros/);
  }
  assert.match(e({ metros: '300' }).detalle, /Te faltan 200 m²/);
  assert.doesNotMatch(e({ metros: '300' }).mensaje, /Estimado/);
  assert.doesNotMatch(e({ que: ['riego'], metros: '1200' }).mensaje, /Estimado/);
});

test('ningún texto deja huecos, «undefined» ni «NaN»', () => {
  const salidas = [natural({}), natural({ modo: 'solo', medidas: con(3, 2) }), sintetico({ modo: 'instalado' }), I.jardin({ que: 'riego' }, P.jardin),
    I.plantas({}), I.empresas({}, P.natural)];
  for (const r of salidas) assert.doesNotMatch(JSON.stringify(r), /undefined|NaN|___/);
});
