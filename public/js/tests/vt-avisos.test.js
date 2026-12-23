// public/js/tests/vt-avisos.test.js
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');
const { AVISOS, MAX_VISITA, permitido, siguiente, enlace } = require('../vt-avisos.js');

test('cada aviso tiene sus dos imágenes, texto corto y mensaje sin rayas', () => {
  const ids = new Set();
  for (const [id, img, texto, alt, wa] of AVISOS) {
    assert.ok(!ids.has(id), 'id repetido ' + id); ids.add(id);
    for (const s of [200, 400]) {
      assert.ok(fs.existsSync(path.join(__dirname, '..', '..', 'img', 'avisos', `${img}-${s}.webp`)), `${img}-${s}.webp`);
    }
    assert.ok(texto.length > 20 && texto.length <= 92, `texto de ${id}: ${texto.length}`);
    assert.ok(alt.length > 3);
    assert.ok(!wa.includes('___'), `mensaje de ${id}`);
  }
});

test('nada de urgencias inventadas ni palabras prohibidas', () => {
  const prohibidas = /personas viendo|últimas? piezas|oasis|paraíso|mágico|transform|increíble|espectacular|sueño|garantía/i;
  for (const a of AVISOS) assert.ok(!prohibidas.test(a[2]), a[2]);
});

test('máximo dos por visita', () => { assert.strictEqual(MAX_VISITA, 2); });

test('no sale en gracias, datos de envío, cuestionario ni 404', () => {
  for (const r of ['/gracias', '/gracias/', '/datos-envio', '/cuestionario.html', '/404']) assert.strictEqual(permitido(r), false, r);
  for (const r of ['/', '/pasto-sintetico-tampico', '/blog/gracias-por-todo', '/graciasx']) assert.strictEqual(permitido(r), true, r);
});

test('rota sin repetir hasta ver todos y luego empieza de nuevo', () => {
  const lista = [['a'], ['b'], ['c']];
  assert.strictEqual(siguiente(lista, ['a', 'b'], () => 0.99)[0], 'c');
  assert.ok(['a', 'b', 'c'].includes(siguiente(lista, ['a', 'b', 'c'], () => 0.5)[0]));
  assert.strictEqual(siguiente(lista, [], () => 0)[0], 'a');
});

test('el enlace va al WhatsApp de Viveros Terra con el mensaje de la foto', () => {
  const url = enlace(AVISOS[0]);
  assert.ok(url.startsWith('https://wa.me/528333268008?text='));
  assert.strictEqual(decodeURIComponent(url.split('text=')[1]), AVISOS[0][4]);
});
