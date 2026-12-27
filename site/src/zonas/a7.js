// Escalinata Rota. Primera zona del acto III: mármol partido, tramos que faltan y un coloso que carga con uno.
// Zona antigua (`vieja`): su sitio y su identificador no cambian; aquí van su aspecto propio y su misión. Modelos en deco12.js (tools/escultor/escalera.py), reglas en mision5.js.
export default {
  id: 'a7', vieja: 1, b: 'escalinata',
  zona: { num: 36, size: 6, xp: .5, intro: 'Embargaron el cielo por partes. La escalera para llegar, a pedazos.', goal: 'Sube por la escalinata hasta la Esquila' },
  mision: { id: 'p19', n: 'El tramo que falta', f: [
    { k: 'coloso', mob: 'coloso', name: 'El que carga la escalera', sala: 2, sc: 1.5, hp: 1.5, reja: 4, rejaK: 'q_tramo', con: [['lancera', 2]], t: 'Un coloso carga con el tramo que falta: encuéntralo', sigue: 'Que te siga hasta el tramo que falta', aqui: 'Túmbalo aquí: su espalda hará de escalera', terco: 'Ahora no siente los golpes: corre hasta el tramo y te seguirá', lejos: 'Se arrodilla y se recupera: tiene que caer junto al tramo' },
    { k: 'guarda', t: 'Acaba con los que quedan arriba' }] },
  bioma: { n: 'Escalinata Rota', mobs: ['marmol', 'lancera', 'coloso', 'polilla'], vest: 'dorado', adj: { rarity: 12 }, ad: '12% más de rareza en las fincas vecinas' },
  huecos: 1, contratos: 1, color: '#d9cdb4', dibujo: 'M-9 8 H-4 V4 H1 V0 H5 V-4 M8 -6 H10 M-9 8 V5', ambiente: 'V',
  aspecto: { so: [-10, 11, -4], nube: .42, gb: 1.35, g: ['#8a8f6c', '#a09a84', '#aca290'], l: [16, 15, 16], fog: '#cfd6e6', far: 56, sun: '#fff0d2', lu: .35, si: 4.6, hemi: ['#b8cdf2', '#8a8470'], hi: 1.0, lamp: '#ffe0c0', li: 3, wet: .12, dust: '#fff4e0', void: 1, abyss: 'nubes', path: 2.4, gr: [1.0, .99, 1.04], ex: 1.12, s: [.24, .23, .40], pv: { l: 18, s: .21, c: [.56, .53, .48], m: .35, k: -.04 }, p: { peldanos: 2.6, tambores: 1.2, capitel: .9, columnae: .9, rock3: .6 } },
  luz: { so: [-11, 9.4, -4.6], sun: '#ffe0ac', si: 7.8, hemi: ['#94b4f6', '#8c8674'], hi: 1.9, re: .35, li: 2, lo: .8, ex: 1.05, gr: [1.0, .99, 1.03], sat: 1.06, vi: .72, na: [.42, .54, .80], ns: [1.0, .90, .74], nk: [.010, 2.2, 16, .007], nb: .6, va: [.62, .70, .86], pe: 1.3 },
  piedra: ['#cfc6b8', '#8d8577', '#8a9660'], hierba: ['#38452a', '#74854a', '#a3ac6a'],
  cierre: { v: ['v_tramo', 'v_capitel', 'tambores'], n: ['muroe', 'tramo', 'columnae', 'muroe', 'tramor', 'tramo'], s: ['peldanos', 'tambores', 'peldanos'], b: ['muroe', 'columnae'], bs: .5, p: 3.2, c: .86, x: ['c_escalera'], m: { s_china: .55, s_mata: .5, s_hoja: .16, s_flor: .10 } },
  escenas: [[['tramo', 0, -1.6, 1, 0], ['columnae', -2.4, -1.0, 1, 0], ['tambores', 2.5, -.7, 1, .4]], [['muroe', 0, -1.8, 1.05, 0], ['peldanos', -2.0, -.3, 1, .3], ['capitel', 1.7, -.2, 1, .5]], [['tramor', -1.4, -1.4, 1, .2], ['columnae', 1.4, -1.5, 1.1, 0], ['peldanos', 2.6, -.2, 1, 1]]],
};
