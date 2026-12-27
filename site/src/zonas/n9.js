// Los Pararrayos. Los tejados del Claustro, donde embargaron la tormenta: cae siempre en lo más alto, y casi siempre eres tú.
// Modelos en deco10.js y mobs7.js (tallados en tools/escultor/tejado.py); reglas de su misión, en mision4.js; lluvia, rayos y mástiles, en tormenta.js.
export default {
  id: 'n9', act: 3, tras: 'n8', b: 'tejado',
  zona: { n: 'Los Pararrayos', lv: 14, num: 36, size: 6, xp: .5, intro: 'La tormenta también la embargaron. La guardan en los tejados, y no se está quieta.', goal: 'Lleva el rayo hasta la puerta y sigue al Jardín Alto', rew: { sup: 1 } },
  mision: { id: 'p17', n: 'Lo más alto', f: [
    { k: 'mastiles', num: 3, salas: [1, 2, 3], altos: [0, 1, 2], subir: 'Subir el mástil', bajar: 'Bajar el mástil', reja: 4, rejaK: 'q_puertarayo', sale: ['sacristan', 'carnero', 'sacristan'], t: 'El rayo cae en lo más alto: que sea el mástil de la botella', yo: 'Lo más alto eres tú: ¡muévete!', otro: 'Se lo lleva otro mástil: bájalo', espera: 'Aparta del mástil y deja que caiga' },
    { k: 'capellan', mob: 'sacristan', name: 'El Capellán de la Tormenta', sala: 4, el: 2, sc: 1.5, hp: 2.3, dmg: 1.1, num: 1, subir: 'Subir el mástil', con: [['sacristan', 1], ['carnero', 1]], t: 'Quítale los rayos al Capellán: sube un mástil a su lado', libre: 'Está sin rayos: acaba con él' },
    { k: 'guarda', t: 'Acaba con los que quedan en la salida' }] },
  // ---- como bioma: contratos y Catastro ----
  bioma: { n: 'Los Pararrayos', mobs: ['sacristan', 'hermana', 'carnero', 'marmol'], vest: 'nacar', adj: { exp: 12 }, ad: '12% más de experiencia en las fincas vecinas' },
  huecos: 1, contratos: 1, color: '#5f9c88', dibujo: 'M-9 8 L-5 -1 L-1 8 M1 8 L5 -1 L9 8 M0 -10 L-3 -4 H1 L-1 1', ambiente: 'L',
  // ---- aspecto: pizarra mojada bajo nubes de tormenta, con el verdín del cobre como único color y luz fría de lado ----
  aspecto: { so: [-11, 8.5, -2.2], nube: .5, gb: 1.2, drop: 1, abyss: 'marnube', mn: ['.045,.058,.085', '.21,.25,.31', '.05,.07,.10'], g: ['#6c7078', '#565a62', '#4a4e58'], path: 1.9, l: [18, 18, 16], fog: '#3c4a5a', far: 50, sun: '#c4d6ee', lu: .55, si: 3.0, hemi: ['#8ea6c4', '#33363c'], hi: 1.3, lamp: '#ffc890', li: 7, wet: .95, dust: '#b8d0e0', gr: [.95, 1, 1.05], ex: 1.2, s: [.22, .24, .30], pv: { l: 18, s: .25, c: [.165, .18, .205], m: .10, k: .02 }, p: { lajas: .7, carrete: .35, gargola: .22 } },
  luz: { sun: '#cfe0f6', si: 6.2, hemi: ['#7c98c0', '#3a3e44'], hi: 2.5, re: .45, li: 8, lo: .6, ex: 1.26, gr: [.95, 1.0, 1.05], sat: 1.1, na: [.105, .135, .185], ns: [.27, .33, .41], nk: [.024, 2.1, 14, .009], nb: .7, va: [.20, .24, .30], pe: 1.75, vi: .85 },
  piedra: ['#5c6068', '#2f323a', '#4c5e50'], hierba: ['#2a3228', '#4a5a44', '#6a7a5a'],
  cierre: { v: ['v_campana', 'v_cable', 'v_campana', 'lajas'], n: ['faldon', 'faldonb', 'chapitel', 'faldon', 'chimen', 'faldonb', 'pilarc'], s: ['pretil', 'gargola', 'pretil'], b: ['chapitel', 'faldona', 'faldona'], bs: .6, p: 3.2, c: 1, x: ['c_torre'], m: { s_lasca: .7, s_china: .3, s_mata: .12 } },
  escenas: [[['faldonb', 0, -1.7, 1, 0], ['carrete', -2.4, -.6, 1, .4], ['lajas', 2.3, -.5, 1, -.4]], [['chapitel', -2.0, -1.6, 1, 0], ['faldon', .7, -1.8, 1, 0], ['carrete', 2.9, -.5, 1, .7]], [['chimen', 0, -1.7, 1.1, 0], ['pilarc', -2.2, -1.3, 1, 0], ['pilarc', 2.2, -1.3, 1, 0]]],
  // ---- enemigos que solo son suyos ----
  enemigos: { sacristan: { mob: { n: 'Sacristán de Cobre', hp: 1.25, dmg: 1.1, spd: 2.7, r: .5, range: 8, atk: 3.1, wind: .95, k: 'cast', el: 'l', xp: 1.5 }, detalle: .5, sangre: [.035, .055, .05], voz: 'ah' } },
};
