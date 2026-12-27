// El Jardín Alto. Última zona del acto III: setos, rosales y el ábside del Serafín. Aquí eliges a qué jefe te enfrentas.
export default {
  id: 'a9', vieja: 1, b: 'jardin',
  zona: { num: 38, size: 6, xp: .5 },
  mision: { id: 'p20', n: 'Lo que guarda el guardián', f: [
    { k: 'relicarios', num: 2, salas: [1, 2, 3], dur: 3.2, reja: -1, rejaK: 'q_rosal', asks: ['Romper el ala', 'Romper la espada', 'Romper la aureola'], dice: ['Relicario del ala: sin ella no embiste', 'Relicario de la espada: sin ella no te corta', 'Relicario de la aureola: sin ella no lanza sus rayos'], sale: ['marmol', 'lancera', 'polilla'], t: 'Rompe dos de los tres relicarios: el Serafín peleará sin lo que rompas' },
    { k: 'jefe', fija: 1, t: 'Derrota al Serafín Remendado' }] },
  cierre: { v: ['v_angel', 'v_corro', 'rosal'], vn: 2, n: ['setoalto', 'setoalto', 'pergola', 'setoalto', 'balaustre', 'setoalto'], s: ['setobajo', 'rosal', 'setobajo'], b: ['cipres2', 'setoalto'], bs: .5, p: 2.9, c: .92, x: ['c_fuente', 'blossom'], m: { s_mata: .8, s_flor: .8, s_hoja: .7, s_china: .10 } },
};
