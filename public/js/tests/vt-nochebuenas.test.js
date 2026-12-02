const test = require('node:test');
const assert = require('node:assert');
const nb = require('../vt-nochebuenas.js');
// Dueño (2026-12-01): 1–11 Menudeo · 12–49 Mayoreo · 50+ Pedido grande (sin precio: se cotiza por WhatsApp). Sin preventa.
const cfg = { temporada:2026, cortes:[1,12,50], nombres_escalon:['Menudeo','Mayoreo','Pedido grande'],
  productos:[{clave:'4',nombre:'Maceta 4"',precios:[89,75]},{clave:'5',nombre:'Maceta 5"',precios:[149,125]},
    {clave:'6',nombre:'Maceta 6"',precios:[199,165]},{clave:'7',nombre:'Maceta 7"',precios:[229,189]}],
  entrega_incluida_desde:3500 };
const L = (clave, cantidad, variedad='Roja') => ({clave, variedad, cantidad});
const mixto = [L('6',16), L('7',4,'Jaspeada'), L('5',6,'Rosa')];

// ---------- Criterios de aceptación del dueño (2026-12-01) ----------
test('1 × 6" = $199 · Menudeo', () => {
  const c = nb.cotizar([L('6',1)], cfg);
  assert.deepStrictEqual([c.total,c.nombreEscalon,c.grande],[199,'Menudeo',false]);
});
test('10 × 5" = $1,490 con el aviso de mayoreo', () => {
  assert.strictEqual(nb.cotizar([L('5',10)], cfg).total, 1490);
  const n = nb.nudge([L('5',10)], cfg);
  assert.deepStrictEqual([n.faltan,n.nombre,n.objetivo,n.ahorro],[2,'Mayoreo',12,288]);
  assert.strictEqual(n.texto,'Te faltan 2 piezas para precio de mayoreo: ahorras $288');
});
test('12 × 5" = $1,500 · Mayoreo, sin aviso', () => {
  const c = nb.cotizar([L('5',12)], cfg);
  assert.deepStrictEqual([c.total,c.nombreEscalon,c.ahorro],[1500,'Mayoreo',288]);
  assert.strictEqual(nb.nudge([L('5',12)], cfg), null);
});
test('6 × 4" + 6 × 7" = 12 piezas → $1,584 · Mayoreo', () => {
  const c = nb.cotizar([L('4',6),L('7',6)], cfg);
  assert.deepStrictEqual([c.piezas,c.total,c.nombreEscalon],[12,1584,'Mayoreo']);
  assert.deepStrictEqual(c.lineas.map(l=>l.subtotal),[450,1134]);
});
test('50 × 6" → Pedido grande, sin total y con el mensaje sin precios', () => {
  const c = nb.cotizar([L('6',50)], cfg);
  assert.deepStrictEqual([c.grande,c.total,c.ahorro,c.nombreEscalon],[true,0,0,'Pedido grande']);
  assert.strictEqual(nb.mensaje(c,{zona:'Madero'},cfg),
`Hola Viveros Terra 🌺 Quiero cotizar Nochebuenas 2026:
• 50 × Maceta 6" Roja
Total: 50 piezas
Entrega: Madero
Es un pedido de 50+ piezas, ¿me cotizan precio especial?`);
  assert.doesNotMatch(nb.mensaje(c,{},cfg), /\$/);
});

// ---------- Resto del comportamiento ----------
test('26 mezcladas recalculan todas las líneas a mayoreo', () => {
  const c = nb.cotizar(mixto, cfg);
  assert.deepStrictEqual([c.piezas,c.total,c.nombreEscalon],[26,16*165+4*189+6*125,'Mayoreo']);
  assert.strictEqual(c.ahorro, (16*199+4*229+6*149) - c.total);
});
test('el aviso solo sale de 8 a 11 piezas y nunca hacia Pedido grande', () => {
  assert.strictEqual(nb.nudge([L('6',7)],cfg),null);
  assert.strictEqual(nb.nudge([L('6',8)],cfg).faltan,4);
  assert.strictEqual(nb.nudge([L('6',11)],cfg).texto,'Te falta 1 pieza para precio de mayoreo: ahorras $408');
  for (const n of [46,47,49]) assert.strictEqual(nb.nudge([L('6',n)],cfg),null);
  assert.strictEqual(nb.nudge([L('6',50)],cfg),null);
});
test('pedido vacío y cantidades inválidas', () => {
  const c = nb.cotizar([L('6',-3),L('7','x')],cfg);
  assert.deepStrictEqual([c.piezas,c.escalon,c.total,c.grande],[0,-1,0,false]);
  assert.strictEqual(nb.nudge([L('6',0)],cfg),null);
});
test('entrega', () => {
  assert.strictEqual(nb.entrega(3500,'Altamira',cfg).texto,'Entrega incluida');
  assert.strictEqual(nb.entrega(3499,'Madero',cfg).faltan,1);
  assert.strictEqual(nb.entrega(9000,'Recojo en vivero',cfg),null);
  assert.strictEqual(nb.entrega(0,'Madero',cfg,true).texto,'Entrega incluida'); // Pedido grande
});
test('mensaje con el formato del dueño', () => {
  const c = nb.cotizar(mixto,cfg);
  assert.strictEqual(nb.mensaje(c,{zona:'Madero',fecha:'2026-12-18',tipo:'Restaurante/hotel',factura:true},cfg),
`Hola Viveros Terra 🌺 Quiero cotizar Nochebuenas 2026:
• 16 × Maceta 6" Roja: $199 c/u → $165 c/u por volumen = $2,640
• 4 × Maceta 7" Jaspeada: $229 c/u → $189 c/u por volumen = $756
• 6 × Maceta 5" Rosa: $149 c/u → $125 c/u por volumen = $750
Total: 26 piezas · Total estimado: $4,146
Entrega: Madero · 18 dic · Requiero factura
Tipo de cliente: Restaurante/hotel
¿Me confirman el precio final, la existencia y la entrega?`);
});
test('mensaje sin datos opcionales y sin preventa', () => {
  const texto = nb.mensaje(nb.cotizar([L('6',1)],cfg),{},cfg);
  assert.strictEqual(texto,
`Hola Viveros Terra 🌺 Quiero cotizar Nochebuenas 2026:
• 1 × Maceta 6" Roja: $199 c/u = $199
Total: 1 pieza · Total estimado: $199
¿Me confirman el precio final, la existencia y la entrega?`);
  assert.doesNotMatch(texto, /preventa|anticipo/i);
});
test('los importes de las líneas suman el total', () => {
  const c = nb.cotizar([L('7',15),L('6',20),L('4',3)],cfg);
  const importes = [...nb.mensaje(c,{},cfg).matchAll(/= \$([\d,]+)$/gm)].map(m=>Number(m[1].replace(/,/g,'')));
  assert.strictEqual(importes.reduce((a,b)=>a+b,0), c.total);
});
test('un endpoint inválido o una falla no rompen nada', () => {
  let n = 0; const nav = {sendBeacon(){ n++; throw new Error('x'); }};
  nb.enviarRegistro('', {}, nav); nb.enviarRegistro('https://evil.example/', {}, nav); assert.strictEqual(n,0);
  assert.doesNotThrow(()=>nb.enviarRegistro('https://script.google.com/macros/s/abc/exec',{a:1},nav)); assert.strictEqual(n,1);
});
test('hoyMX usa la hora de México', () => assert.strictEqual(nb.hoyMX(new Date('2026-11-21T03:00:00Z')),'2026-11-20'));
test('el aviso usa el producto de la última línea con piezas', () => {
  const n = nb.nudge([L('5',5),L('7',6),L('6',0)],cfg);
  assert.deepStrictEqual([n.faltan,n.ahorro],[1,(5*149+7*229)-(5*125+7*189)]);
});
test('cantidades: se truncan, se topan y claves desconocidas o inactivas se ignoran', () => {
  const c = nb.cotizar([L('6','3.9'),L('7',20000),L('8',5),L('colgante',2)],cfg);
  assert.deepStrictEqual(c.lineas.map(l=>l.cantidad),[3,9999]);
});
test('las funciones puras no mutan sus entradas', () => {
  const lineas = Object.freeze([Object.freeze(L('6',10))]);
  assert.doesNotThrow(()=>{ nb.cotizar(lineas,cfg); nb.nudge(lineas,cfg); });
  assert.strictEqual(lineas[0].cantidad,10);
});
test('entrega abajo del mínimo da el texto completo', () => {
  assert.strictEqual(nb.entrega(3499,'Madero',cfg).texto,'Te faltan $1 para entrega incluida. Entrega según tu ubicación o colonia; te la cotizamos por WhatsApp.');
});
test('registro para Sheets; en 50+ el escalón es Pedido grande', () => {
  assert.deepStrictEqual(nb.registro(nb.cotizar(mixto,cfg),{zona:'Madero',fecha:'2026-12-18',tipo:'Gobierno',factura:true},cfg,
    {pathname:'/post/x',search:'?utm_source=fb&utm_medium=cpc&utm_campaign=nb'}),
    {lineas:'16 × Maceta 6" Roja | 4 × Maceta 7" Jaspeada | 6 × Maceta 5" Rosa',piezas:26,escalon:'Mayoreo',total:4146,
     zona:'Madero',fecha_deseada:'2026-12-18',tipo_cliente:'Gobierno',factura:true,origen:'/post/x',utm_source:'fb',utm_medium:'cpc',utm_campaign:'nb'});
  const grande = nb.registro(nb.cotizar([L('6',50)],cfg),{},cfg,{pathname:'/post/x',search:''});
  assert.deepStrictEqual([grande.escalon,grande.total,grande.piezas],['Pedido grande',0,50]);
});
test('a precio de menudeo no hay ahorro', () => assert.strictEqual(nb.cotizar([L('6',2)],cfg).ahorro,0));
test('entrega sin zona: dice las tres ciudades si alcanza; con zona, igual que antes', () => {
  assert.strictEqual(nb.entrega(3500,'',cfg).texto,'Entrega incluida desde $3,500 por pedido en Tampico, Madero y Altamira.');
  assert.strictEqual(nb.entrega(3500,undefined,cfg).incluida,true);
  assert.strictEqual(nb.entrega(3500,'Tampico',cfg).texto,'Entrega incluida');
  assert.strictEqual(nb.entrega(3499,'',cfg).faltan,1);
});
test('duplicado: mismo envío dentro de 10 s; distinto o después, no', () => {
  const previo = {clave:'a',t:1000};
  assert.strictEqual(nb.esDuplicado(null,'a',1000),false);
  assert.strictEqual(nb.esDuplicado(previo,'a',10999),true);
  assert.strictEqual(nb.esDuplicado(previo,'a',11000),false);
  assert.strictEqual(nb.esDuplicado(previo,'b',2000),false);
});
test('textos de la barra', () => {
  const c = nb.cotizar([L('5',12)],cfg);
  const vacia = nb.cotizar([L('6',0)],cfg);
  const grande = nb.cotizar([L('6',50)],cfg);
  assert.deepStrictEqual(nb.textoBarra(c,false,false,cfg),{texto:'Cotizar mi pedido',href:'#cotizador'});
  assert.deepStrictEqual(nb.textoBarra(vacia,true,false,cfg),{texto:'Cotizar mi pedido',href:'#cotizador'});
  assert.deepStrictEqual(nb.textoBarra(c,true,false,cfg),{texto:'Cotizar · $1,500',href:'#cotizador'});
  assert.deepStrictEqual(nb.textoBarra(c,true,true,cfg),{texto:'12 piezas · $1,500 · Ver total',href:'#nb-ticket'});
  // Entrega B de experiencia: fuera del cotizador y con pedido, la barra manda el pedido escrito por WhatsApp.
  assert.deepStrictEqual(nb.textoBarra(c,true,false,cfg,'https://wa.me/1?text=x'),{texto:'Enviar mi pedido · $1,500',href:'https://wa.me/1?text=x'});
  assert.deepStrictEqual(nb.textoBarra(c,true,true,cfg,'https://wa.me/1?text=x'),{texto:'12 piezas · $1,500 · Ver total',href:'#nb-ticket'});
  assert.deepStrictEqual(nb.textoBarra(vacia,true,false,cfg,''),{texto:'Cotizar mi pedido',href:'#cotizador'});
  // Pedido grande: sin total.
  assert.deepStrictEqual(nb.textoBarra(grande,true,true,cfg),{texto:'50 piezas · Precio especial · Ver pedido',href:'#nb-ticket'});
  assert.deepStrictEqual(nb.textoBarra(grande,true,false,cfg,'https://wa.me/1?text=x'),{texto:'Pedir cotización',href:'https://wa.me/1?text=x'});
});
test('rosa y jaspeada son sobre pedido; la roja no', () => {
  const conVariedades = {...cfg, variedades_sobre_pedido:['Rosa','Jaspeada']};
  assert.strictEqual(nb.cotizar([L('6',2)],conVariedades).haySobrePedido,false);
  assert.strictEqual(nb.cotizar([L('6',2),L('7',1,'Rosa')],conVariedades).haySobrePedido,true);
  assert.strictEqual(nb.cotizar([L('6',2,'Jaspeada')],conVariedades).haySobrePedido,true);
});
test('el mensaje no nombra el escalón; el ticket dice el precio aplicado con su rango de piezas', () => {
  assert.doesNotMatch(nb.mensaje(nb.cotizar(mixto,cfg),{},cfg), /Escal|Mayoreo|Menudeo/);
  assert.deepStrictEqual([0,1,2].map((i) => nb.rangoEscalon(i,cfg)), ['1 a 11 piezas','12 a 49 piezas','50 piezas o más']);
});
