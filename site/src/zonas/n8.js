// El Reloj de Sol. Pararon la tarde para cobrarla por horas.
// Los modelos están en deco9.js (piezas) y mobs6.js (enemigos); las reglas de su misión, en mision3.js, y lo que se ve y se oye, en acto3.js.
export default {
  id: 'n8', act: 3, tras: 'a8', b: 'reloj',
  zona: { n: 'El Reloj de Sol', lv: 14, num: 36, size: 6, xp: .5, intro: 'Pararon la tarde para cobrarla por horas.', goal: 'Cruza el reloj hasta el Jardín Alto', rew: { pt: 1 } },
  mision: { id: 'p16', n: 'La hora que falta', f: [
    { k: 'eco', num: 3, sala: 1, salas: [1, 2, 3], golpes: 2, ask: 'Golpear', reja: 4, rejaK: 'q_puertasol', sale: ['sombra', 'hermana', 'marmol'], t: 'Que tu sombra rompa los sellos: repite todo lo que haces', espera: 'Aparta, tu sombra viene detrás' },
    { k: 'duelo', sala: 4, name: 'Tu sombra', el: 2, hp: 2.3, sale2: ['sombra', 'sombra'], t: 'Acaba con tu sombra' },
    { k: 'guarda', t: 'Acaba con los que quedan en la salida' }] },
  // ---- como bioma: contratos y Catastro ----
  bioma: { n: 'El Reloj de Sol', mobs: ['sombra', 'hermana', 'marmol', 'lancera'], vest: 'abisal', adj: { rar: 12 }, ad: '12% más de rareza en las fincas vecinas' },
  huecos: 1, contratos: 1, color: '#d8a868', dibujo: 'M-9 7 H9 M-6 7 L-6 -8 L6 7 M8 -5 L10 -7 M5 -7 V-10 M9 -1 H12', ambiente: 'V',
  // ---- aspecto: mármol y oro con el sol clavado a ras de horizonte; sombras muy largas y mar de nubes encendido ----
  aspecto: { so: [-12,4.9,-5.5], nube: .3, gb: 1.35, drop: 1, abyss: 'marnube', mn: ['.36,.20,.30', '.80,.47,.33', '.26,.12,.03'], g: ['#c8b698', '#a89478', '#8f8468'], path: 2.3, l: [18, 18, 21], fog: '#e2a07a', far: 56, sun: '#ffb064', lu: .3, si: 5.4, hemi: ['#aa9cc4', '#8a6c54'], hi: 1.3, lamp: '#ffd09a', li: 3, wet: .2, dust: '#ffd8a0', sat: 1.0, gr: [1.03, .98, 1.0], ex: 1.14, s: [.2, .2, .36], pv: { l: 18, s: .23, c: [.30, .27, .27], m: .5, k: .05 }, p: { reloja: .8, setob: 2, v_horas: .8, velada2: .8, balaus: .7 } },
  luz: { sun: '#ffbe7a', si: 9.6, hemi: ['#8a86dc', '#8a6c5c'], hi: 1.9, ex: 1.2, gr: [.98, 1.0, 1.02], na: [.44, .28, .48], ns: [1.0, .58, .33], nk: [.010, 2.2, 16, .007], nb: .45, va: [.80, .47, .33], pe: 1.35, vi: .75, li: 3 },
  piedra: ['#d6ccba', '#8d8274', '#8a8a56'], hierba: ['#4a4626', '#8a7a3c', '#b89a50'],
  cierre: { v: ['v_horas', 'v_rota', 'v_arena', 'relojes'], n: ['arcada', 'murosol', 'setoa', 'arcada', 'cuadrante', 'velada1'], s: ['balaus', 'setob', 'balaus'], b: ['obelisco', 'cipres2', 'cipres2'], bs: .55, p: 3.7, c: 1, x: ['c_reloj', 'c_armilar'], m: { s_hoja: .30, s_china: .22, s_mata: .18 } },
  escenas: [[['murosol', 0, -1.7, 1, 0], ['velada1', -2.6, -.6, 1, .4], ['velada2', 2.6, -.6, 1, -.4]], [['arcada', 0, -1.7, 1.05, 0], ['relojes', 0, .1, 1, .3], ['setoa', 3.3, -.9, 1, 0]], [['cuadrante', 0, -1.6, 1.1, 0], ['obelisco', -2.4, -1.2, 1, 0], ['obelisco', 2.4, -1.2, 1, 0]]],
  // ---- enemigos que solo son suyos ----
  enemigos: {
    sombra: { mob: { n: 'Sombra sin Dueño', hp: .85, dmg: 1.15, spd: 3.2, r: .48, range: 6.5, atk: 2.9, wind: .85, k: 'cast', el: 'p', xp: 1.3 }, detalle: .5, sangre: [.02, .015, .03], voz: 'ra', usa: ['fx_garrasom'] },
    hermana: { mob: { n: 'Hermana Embargada', hp: 1.15, dmg: .95, spd: 2.2, r: .5, range: 8.5, atk: 3.4, wind: .8, k: 'shoot', el: 'f', ps: 7.5, xp: 1.7 }, detalle: .5, voz: 'ra', usa: ['fx_velo'] },
  },
};
