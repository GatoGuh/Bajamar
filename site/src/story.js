// Campaña de Diezmo: actos, pueblos, zonas, misiones y orden en que se aprenden las gemas. Todo fijo: aquí no hay nada al azar.
import { SK, SU, supOk } from './data.js';

// act: lv nivel, num enemigos previstos, size salas, goal lo que pide la misión principal, rew recompensa al despejarla
export const ACT = [
  { id: 'a1', act: 1, n: 'Camino de la Horca', b: 'paramo', lv: 1, num: 40, size: 6, intro: 'Cien años sin entierros. Esta mañana han vuelto a sonar las sogas.', goal: 'Sigue el camino hasta los Barbechos', rew: { sk: 1 } },
  { id: 'a2', act: 1, n: 'Los Barbechos', b: 'barbecho', lv: 2, num: 42, size: 6, intro: 'El trigo se ha segado solo. Los que lo sembraron siguen de pie entre los surcos.', goal: 'Cruza los campos hasta el Camposanto', rew: { sup: 1 } },
  { id: 'a3', act: 1, n: 'El Camposanto', b: 'camposanto', lv: 4, num: 44, size: 6, boss: 'almirante', intro: 'Aquí no queda nadie enterrado. Aquí se firma.', goal: 'Encuentra al Alguacil y quítale el contrato del pueblo', rew: { pt: 1 } },
  { id: 'a4', act: 2, n: 'Playa Larga', b: 'cala', lv: 6, num: 46, size: 6, intro: 'El último agosto del reino está guardado aquí, con la marea y todo.', goal: 'Recorre la playa hasta el cementerio de barcos' },
  { id: 'a5', act: 2, n: 'Cementerio de Quillas', b: 'pecios', lv: 8, num: 48, size: 6, intro: 'La flota que vino a reclamar el verano. Llegó entera.', goal: 'Ábrete paso entre los barcos hasta la Salina', rew: { sk: 1 } },
  { id: 'a6', act: 2, n: 'La Salina', b: 'salinas', lv: 10, num: 50, size: 7, boss: 'cangreja', intro: 'Donde acaba el verano empieza el sello. Lo cuida una reina.', goal: 'Rompe el sello que guarda la Reina Cangreja', rew: { pt: 1, asc: 1 } },
  { id: 'a7', act: 3, n: 'Escalinata Rota', b: 'jardin', lv: 11, num: 52, size: 7, intro: 'Embargaron el cielo por partes. Este trozo todavía tiene flores.', goal: 'Sube por la escalinata hasta el Osario' },
  { id: 'a8', act: 3, n: 'Osario de Gigantes', b: 'costillar', lv: 13, num: 54, size: 7, intro: 'Los que sostenían el cielo. Nadie les pagó.', goal: 'Cruza el Osario hasta el Jardín Alto', rew: { sup: 1 } },
  { id: 'a9', act: 3, n: 'El Jardín Alto', b: 'jardin', lv: 15, num: 56, size: 7, boss: 'serafin', intro: 'El contrato original está arriba. Su guardián también.', goal: 'Recupera el contrato que custodia el Serafín', rew: { pt: 1 } },
  { id: 'a10', act: 4, n: 'Los Hornos', b: 'ceniza', lv: 16, num: 59, size: 7, intro: 'Aquí se funde lo embargado. Mira bien lo que arde: hay calles enteras.', goal: 'Atraviesa los Hornos hasta las Bóvedas' },
  { id: 'a11', act: 4, n: 'Las Bóvedas', b: 'fosa', lv: 18, num: 62, size: 7, intro: 'Todas las noches que faltan están aquí, bien dobladas.', goal: 'Baja por las Bóvedas hasta el Firmamento', rew: { pt: 1 } },
  { id: 'a12', act: 4, n: 'El Firmamento', b: 'cosmos', lv: 19, num: 65, size: 7, boss: 'rape', intro: 'El libro mayor no tiene tapas. Es esto.', goal: 'Borra tu nombre del libro del Acreedor', rew: { pt: 1, asc: 1, chart: 1 } },
];
export const ZONE = Object.fromEntries(ACT.map(z => [z.id, z]));

export const ACTS = [
  { id: 1, n: 'La firma', sub: 'Acto I', town: 'Horca Vieja', b: 'paramo', npc: { k: 'npc1', n: 'Ximena', o: 'Enterradora' },
    hola: 'Enterré al último hace cien años, cuando el rey firmó. Desde esta mañana no doy abasto: vienen andando.', main: 'Alguien firmó por todo el pueblo, y el Alguacil lleva el papel encima. Está en el Camposanto, pasados los Barbechos. Sin ese papel, lo nuestro es suyo.',
    fin: 'Ese es el papel. Y mira la firma: es de un niño. Sigue el rastro del verano, que fue lo primero que se llevaron.' },
  { id: 2, n: 'El verano robado', sub: 'Acto II', town: 'Puerto Tregua', b: 'cala', npc: { k: 'npc2', n: 'Baltasar', o: 'Patrón sin barco' },
    hola: 'Aquí siempre es agosto. Suena bien hasta que cuentas los días y te salen los mismos.', main: 'El verano está sellado en la Salina, detrás de los barcos hundidos. Lo guarda una cangreja del tamaño de una ermita. Rompe el sello y que corra el aire.',
    fin: '¿Lo notas? Refresca. Si han dejado salir el verano, el contrato original ya no está en la tierra. Mira arriba.' },
  { id: 3, n: 'El cielo embargado', sub: 'Acto III', town: 'El Claustro', b: 'jardin', npc: { k: 'npc3', n: 'Sor Leocadia', o: 'La única hermana que queda' },
    hola: 'Éramos cuarenta. A cada una le embargaron algo distinto. A mí, el sueño: por eso sigo aquí.', main: 'El contrato original está en el Jardín Alto. El Serafín lo custodia porque nadie le dijo que podía dejar de hacerlo. Inténtalo tú, aunque sea a golpes.',
    fin: 'Ya descansa, el pobre. Leído entero, el contrato dice dónde guardan el libro: en la Tesorería, debajo del fuego.' },
  { id: 4, n: 'La Tesorería', sub: 'Acto IV', town: 'La Fragua Fría', b: 'ceniza', npc: { k: 'npc4', n: 'Tizón', o: 'Herrero de lo ajeno' },
    hola: 'Yo fundía lo que traían. Campanas, llaves, anillos. El día que me trajeron mi puerta, apagué la fragua.', main: 'El Acreedor apunta los nombres en un libro que ocupa el cielo entero. Cruza los Hornos, baja a las Bóvedas y sal por el otro lado. Borra el tuyo.',
    fin: 'Se acabó la deuda. Pero mira cuántas fincas han quedado sin dueño, y qué cosas se han instalado en ellas. Alguien tendrá que levantar el catastro.' },
];
export const town = a => { const A = ACTS[a - 1]; return { id: 't' + a, n: A.town, b: A.b, act: a, lv: 1, size: 1, hub: 1 }; };
export const URR = { k: 'npc5', n: 'Urraca', o: 'Ropavejera' };

// misiones secundarias: k 'use' (objetos que hay que activar) o 'kill' (enemigo con nombre); m se suma para siempre a la ficha
export const QUESTS = [
  { id: 'q1', act: 1, zone: 'a1', n: 'Tierra para los colgados', d: 'Hay tres horcas en el camino con gente que conozco. Bájalos y dales tierra.', k: 'use', o: 'q_horca', ask: 'Descolgar y enterrar', num: 3, t: 'Colgados enterrados', r: '+20 de vida', m: { life: 20 }, amb: 2, fin: 'Ya no los oigo desde la cama. Gracias.' },
  { id: 'q2', act: 1, zone: 'a2', n: 'El granero podrido', d: 'El granero de los Barbechos respira. No quiero saber qué hay dentro: quémalo.', k: 'use', o: 'q_granero', ask: 'Prender fuego', num: 1, t: 'Granero quemado', r: '+10% de resistencia al fuego', m: { resF: 10 }, amb: 9, fin: 'Se veía el humo desde aquí. Y se oía.' },
  { id: 'q3', act: 2, zone: 'a4', n: 'Redes de otro', d: 'Mis tres marineros están en jaulas, en la playa. Con cebo dentro. El cebo son ellos.', k: 'use', o: 'q_jaula', ask: 'Abrir la jaula', num: 3, t: 'Marineros libres', r: '+10% de resistencia al frío', m: { resC: 10 }, amb: 2, fin: 'Los tres. Y uno hasta ha engordado, el muy sinvergüenza.' },
  { id: 'q4', act: 2, zone: 'a5', n: 'La bestia de la cala', d: 'Entre las quillas vive un cangrejo viejo que ya se ha comido dos barcas. Con gente.', k: 'kill', mob: 'cangrejo', name: 'Partebarcas', num: 1, t: 'Partebarcas muerto', r: '1 punto de árbol', pts: 1, fin: 'Encontré un remo mío dentro. Mi remo.' },
  { id: 'q5', act: 3, zone: 'a7', n: 'Estatuas leales', d: 'Tres centinelas de la escalinata aún no han cambiado de amo. Despiértalos antes de que los convenzan.', k: 'use', o: 'q_estatua', ask: 'Despertar', num: 3, t: 'Centinelas despiertos', r: '+10% de resistencia al rayo', m: { resL: 10 }, amb: 2, fin: 'He oído pasos de piedra en la puerta. De los nuestros, esta vez.' },
  { id: 'q6', act: 3, zone: 'a8', n: 'El árbol negro', d: 'En el Osario crece un árbol que no plantamos. Da frutos. No mires los frutos: córtalo.', k: 'use', o: 'q_arbol', ask: 'Talar', num: 1, t: 'Árbol talado', r: '+5% de vida máxima', m: { lifeP: 5 }, amb: 10, fin: 'Esta noche casi he cerrado los ojos.' },
  { id: 'q7', act: 4, zone: 'a10', n: 'Apagar los hornos', d: 'Quedan tres bocas encendidas. Mientras ardan, seguirán trayendo cosas que fundir.', k: 'use', o: 'q_horno', ask: 'Cegar el horno', num: 3, t: 'Hornos apagados', r: '+5% a todas las resistencias', m: { resAll: 5 }, amb: 3, fin: 'Qué silencio. Ya no me acordaba.' },
  { id: 'q8', act: 4, zone: 'a11', n: 'Deudores a la calle', d: 'En las Bóvedas guardan también a gente. Tres celdas. Las cerraduras las hice yo, así que son malas.', k: 'use', o: 'q_jaula', ask: 'Romper la cerradura', num: 3, t: 'Deudores libres', r: '1 punto de árbol', pts: 1, amb: 3, fin: 'Uno me ha reconocido. Me ha dado la mano igual.' },
];
export const QU = Object.fromEntries(QUESTS.map(q => [q.id, q]));

// ---------- gemas: cada clase aprende en este orden ----------
const L = (sk, sup) => ({ sk: sk.split(' '), sup: sup.split(' ') });
export const LEARN = {
  rompe: L('maremoto bramido remolino paso tajo salto boya vigia nova bengala arpon abanico orbe tinta andanada haz cardumen', 'brutal veloz critico sangui espuma ejec eco conc fuego area pacto segundo frio rayo cadaver corros gatillo perfora multi cadena banco'),
  arpon: L('abanico andanada paso bramido vigia arpon boya remolino bengala tajo salto maremoto orbe nova haz tinta cardumen', 'multi critico veloz brutal cadena espuma sangui eco fuego ejec segundo rayo frio perfora area conc pacto cadaver gatillo corros banco'),
  farera: L('cardumen bengala orbe tinta haz nova vigia boya bramido paso abanico arpon andanada tajo maremoto remolino salto', 'area cadena frio critico eco banco fuego corros conc veloz gatillo rayo multi sangui pacto segundo ejec cadaver espuma perfora brutal'),
};
export const nextGem = (h, k) => LEARN[h.cls][k].find(s => !h[k].includes(s));
// a qué nivel toca la siguiente de cada tipo: habilidades en los múltiplos de 4, apoyos en el resto de pares
export const gemAt = lv => lv % 4 === 0 ? 'sk' : lv % 2 === 0 ? 'sup' : null;
// aprende una gema y, si hay sitio, la deja puesta
export function learn(h, k, s, ns = 1) {
  s ||= nextGem(h, k); if (!s || h[k].includes(s)) return null; h[k].push(s); const i = h.bar.findIndex(b => !b);
  if (k === 'sk' && i >= 0) h.bar[i] = { s, sup: [] }; else if (k === 'sup' && s !== 'gatillo') { const b = h.bar.find(b => b && supOk(SK[b.s], SU[s]) && b.sup.length < ns); if (b) b.sup.push(s); } return { k, s };
}

// ---------- estado de la campaña ----------
export const isDone = (h, z) => !!h.done[z];
export const nextZone = z => ACT[ACT.findIndex(q => q.id === z.id) + 1];
export const mainStep = (h, a) => ACT.find(z => z.act === a && !h.done[z.id]);
export const ended = h => !!h.done.a12;
export const actOpen = (h, a) => a === 1 || !!h.done['a' + (a - 1) * 3];
export const qState = (h, q) => h.qd[q.id] ? 'fin' : h.way[q.zone] ? 'on' : 'no';
// el zoneo anterior tenía seis lugares sueltos (z1–z6); cada uno equivale a dos zonas nuevas
export function migrate(h) {
  if (h.v >= 2) return h; const old = h.done || {}, n = Math.max(h.zone || 0, ...['z1', 'z2', 'z3', 'z4', 'z5', 'z6'].map((z, i) => old[z] ? i + 1 : 0)); h.done = {}; h.way = { a1: 1 }; h.qd = {}; h.qs = {};
  ACT.slice(0, n * 2).forEach((z, i) => { h.done[z.id] = 1; h.way[z.id] = 1; if (ACT[i + 1]) h.way[ACT[i + 1].id] = 1; }); h.act = n * 2 >= 12 ? 4 : (ACT[n * 2]?.act || 1); delete h.zone;
  h.sk = h.sk.filter(s => SK[s]); for (const k of h.pend || []) learn(h, k); delete h.pend; h.stars ||= {}; h.sondas ||= [];
  if (h.chart) { h.chart.wins = Math.max(h.chart.wins || 0, Object.values(h.stars).reduce((a, b) => a + b, 0)); if (h.starP) h.chart.wins++; h.chart.rec = 0; } delete h.starP;
  if (h.name === 'Rompequillas') h.name = 'Verdugo'; if (h.name === 'Arponera') h.name = 'Montera'; if (h.name === 'Farera') h.name = 'Bruja del Candil'; h.v = 2; return h;
}
// privilegios: uno por cada victoria sobre el Leviatán y otro por cada 8 fincas levantadas
export const privAll = h => h.chart ? (h.chart.wins || 0) + Math.floor((Object.keys(h.chart.hex).length - 1) / 8) : 0;
export const privFree = h => Math.max(0, privAll(h) - Object.values(h.stars || {}).reduce((a, b) => a + b, 0));
