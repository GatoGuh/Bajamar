// Campaña de Diezmo: actos, pueblos, zonas, misiones y orden en que se aprenden las gemas. Todo fijo: aquí no hay nada al azar.
import { SK, SU, supOk } from './data.js';
import { FICHAS } from './zonas/index.js';

// act: lv nivel, num enemigos previstos, xp parte de la experiencia normal (los actos 1 y 2 ya tienen 6 zonas y los demás 3: así se llega al siguiente con el mismo nivel que antes), size salas, goal lo que pide la misión principal, rew recompensa al despejarla
export const ACT = [
  { id: 'a1', act: 1, n: 'Camino de la Horca', b: 'paramo', lv: 1, num: 34, size: 6, xp: .7, intro: 'Cien años sin entierros. Esta mañana han vuelto a sonar las sogas.', goal: 'Sigue el camino hasta el Portazgo', rew: { sk: 1 } },
  { id: 'n1', act: 1, n: 'El Portazgo', b: 'portazgo', lv: 2, num: 32, size: 6, xp: .4, intro: 'Se paga al entrar y se paga al salir. Hoy cobran en piedras.', goal: 'Cruza el Portazgo hacia los Barbechos', rew: { pt: 1 } },
  { id: 'a2', act: 1, n: 'Los Barbechos', b: 'barbecho', lv: 3, num: 34, size: 6, xp: .4, intro: 'El trigo se ha segado solo. Los que lo sembraron siguen de pie entre los surcos.', goal: 'Cruza los campos hasta la aldea', rew: { sup: 1 } },
  { id: 'n2', act: 1, n: 'La Aldea Precintada', b: 'aldea', lv: 4, num: 32, size: 6, xp: .4, intro: 'Lacre en todas las puertas. Los muebles, en la calle. Los dueños, también.', goal: 'Atraviesa la aldea hasta la Cerería', rew: { pt: 1 } },
  { id: 'n3', act: 1, n: 'La Cerería', b: 'cereria', lv: 5, num: 32, size: 6, xp: .4, intro: 'De aquí sale el lacre de todos los contratos. Y las velas de los que firmaron.', goal: 'Cruza la Cerería hasta el Camposanto', rew: { sup: 1 } },
  { id: 'a3', act: 1, n: 'El Camposanto', b: 'camposanto', lv: 6, num: 32, size: 6, xp: .4, boss: 'almirante', intro: 'Aquí no queda nadie enterrado. Aquí se firma.', goal: 'Encuentra al Alguacil y quítale el contrato del pueblo', rew: { pt: 1 } },
  { id: 'a4', act: 2, n: 'Playa Larga', b: 'cala', lv: 7, num: 32, size: 6, xp: .5, intro: 'El último agosto del reino está guardado aquí, con la marea y todo.', goal: 'Cruza la playa hasta la Lonja' },
  { id: 'n4', act: 2, n: 'La Lonja', b: 'lonja', lv: 8, num: 32, size: 6, xp: .5, intro: 'Aquí se vendía pescado. Ahora se vende lo que era tuyo.', goal: 'Para la subasta y sigue hasta el Faro', rew: { sup: 1 } },
  { id: 'n5', act: 2, n: 'El Faro', b: 'faro', lv: 8, num: 30, size: 6, xp: .5, intro: 'Antes avisaba a los barcos. Ahora avisa de ti.', goal: 'Llega al Faro sin que te vea su luz', rew: { pt: 1 } },
  { id: 'a5', act: 2, n: 'Cementerio de Quillas', b: 'pecios', lv: 9, num: 32, size: 6, xp: .5, intro: 'La flota que vino a reclamar el verano. Llegó entera.', goal: 'Ábrete paso entre los barcos hasta el Almacén', rew: { sk: 1 } },
  { id: 'n6', act: 2, n: 'El Almacén de Agosto', b: 'almacen', lv: 10, num: 32, size: 6, xp: .5, intro: 'Treinta y un días en tinajas. No abras más de una.', goal: 'Encuentra el verano y decide qué haces con él' },
  { id: 'a6', act: 2, n: 'La Salina', b: 'salinas', lv: 10, num: 34, size: 6, xp: .55, boss: 'cangreja', intro: 'Donde acaba el verano empieza el sello. Lo cuida una reina.', goal: 'Rompe el sello que guarda la Reina Cangreja', rew: { pt: 1, asc: 1 } },
  { id: 'a7', act: 3, n: 'Escalinata Rota', b: 'jardin', lv: 11, num: 52, size: 7, xp: .8, intro: 'Embargaron el cielo por partes. Este trozo todavía tiene flores.', goal: 'Sube por la escalinata hasta el Osario' },
  { id: 'n7', act: 3, n: 'La Esquila', b: 'esquila', lv: 12, num: 36, size: 6, xp: .5, intro: 'El viento venía con el cielo. Aquí lo tienen trabajando.', goal: 'Cruza el esquileo de nubes hasta el Osario', rew: { pt: 1 } },
  { id: 'a8', act: 3, n: 'Osario de Gigantes', b: 'costillar', lv: 13, num: 38, size: 6, xp: .5, intro: 'Los que sostenían el cielo. Nadie les pagó.', goal: 'Cruza el Osario hasta el Reloj de Sol', rew: { sup: 1 } },
  { id: 'a9', act: 3, n: 'El Jardín Alto', b: 'jardin', lv: 15, num: 56, size: 7, xp: .85, boss: 'serafin', intro: 'El contrato original está arriba. Su guardián también.', goal: 'Recupera el contrato que custodia el Serafín', rew: { pt: 1 } },
  { id: 'a10', act: 4, n: 'Los Hornos', b: 'ceniza', lv: 16, num: 59, size: 7, intro: 'Aquí se funde lo embargado. Mira bien lo que arde: hay calles enteras.', goal: 'Atraviesa los Hornos hasta las Bóvedas' },
  { id: 'a11', act: 4, n: 'Las Bóvedas', b: 'fosa', lv: 18, num: 62, size: 7, intro: 'Todas las noches que faltan están aquí, bien dobladas.', goal: 'Baja por las Bóvedas hasta el Firmamento', rew: { pt: 1 } },
  { id: 'a12', act: 4, n: 'El Firmamento', b: 'cosmos', lv: 19, num: 65, size: 7, boss: 'rape', intro: 'El libro mayor no tiene tapas. Es esto.', goal: 'Borra tu nombre del libro del Acreedor', rew: { pt: 1, asc: 1, chart: 1 } },
];
// zonas con ficha propia (zonas/): se colocan detrás de la que digan
for (const f of FICHAS) if (f.vieja) Object.assign(ACT.find(z => z.id === f.id), { b: f.b }, f.zona); else ACT.splice(ACT.findIndex(z => z.id === f.tras) + 1, 0, { id: f.id, act: f.act, b: f.b, ...f.zona });
export const ZONE = Object.fromEntries(ACT.map(z => [z.id, z]));

export const ACTS = [
  { id: 1, n: 'La firma', sub: 'Acto I', town: 'Horca Vieja', b: 'paramo', npc: { k: 'npc1', n: 'Ximena', o: 'Enterradora' },
    hola: 'Enterré al último hace cien años, cuando el rey firmó. Desde esta mañana no doy abasto: vienen andando.', main: 'Alguien firmó por todo el pueblo, y el Alguacil lleva el papel encima. Está en el Camposanto, y para llegar hay que pasar el Portazgo, los Barbechos, la aldea y la Cerería. Sin ese papel, lo nuestro es suyo.',
    fin: 'Ese es el papel. Y mira la firma: es de un niño. Sigue el rastro del verano, que fue lo primero que se llevaron.' },
  { id: 2, n: 'El verano robado', sub: 'Acto II', town: 'Puerto Tregua', b: 'cala', npc: { k: 'npc2', n: 'Baltasar', o: 'Patrón sin barco' },
    hola: 'Aquí siempre es agosto. Suena bien hasta que cuentas los días y te salen los mismos.', main: 'El verano está sellado en la Salina, y lo que ya han sacado lo guardan en tinajas. Para llegar tienes que cruzar la playa, la Lonja, el Faro y los barcos hundidos. Lo cuida una cangreja del tamaño de una ermita. Rompe el sello y que corra el aire.',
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
  { id: 'q1', act: 1, zone: 'a1', n: 'Tierra para los colgados', d: 'Hay tres horcas en el camino con gente que conozco. Bájalos y dales tierra. Ten cuidado: alguno no se ha enterado de que está muerto.', t: 'Entierra a los tres colgados', r: '+20 de vida', m: { life: 20 }, fin: 'Ya no los oigo desde la cama. Gracias.',
    f: [{ k: 'usar', o: 'q_horca', ask: 'Descolgar y enterrar', num: 3, t: 'Colgados enterrados', amb: 2, trampa: { mob: 'ahogado', name: 'El Que No Quiso', sc: 1.45, hp: 1.1 } }] },
  { id: 'q2', act: 1, zone: 'a2', n: 'El granero podrido', d: 'El granero de los Barbechos respira. Quémalo, y no te vayas hasta que deje de salir gente.', t: 'Quema el granero que respira', r: '+10% de resistencia al fuego', m: { resF: 10 }, fin: 'Se veía el humo desde aquí. Y se oía.',
    f: [{ k: 'usar', o: 'q_granero', ask: 'Prender fuego', num: 1, t: 'Prende fuego al granero', r: 4.3 }, { k: 'aguantar', aqui: 1, t: 'Acaba con lo que sale del granero', lejos: 'Vuelve al granero: sigue saliendo gente', r0: 3.4, r1: 5, arde: 1, cada: 9, olas: [['ahogado', 'ahogado', 'erizo'], ['ahogado', 'arponero', 'ahogado', 'erizo'], ['ahogado', 'ahogado', 'arponero', 'ahogado', 'erizo']] }] },
  { id: 'q9', act: 1, zone: 'n2', n: 'El que señaló las casas', d: 'A alguien le perdonaron la puerta por decir cuáles eran las demás. Se llama Evaristo. Haz con él lo que te parezca: yo no sabría.', t: 'Busca al que señaló las casas', r: 'Perdonar: +4% de vida máxima y +5% a todas las resistencias. Cobrar: +10% de daño',
    ops: [{ n: 'Perdonado', r: '+4% de vida máxima y +5% a todas las resistencias', m: { lifeP: 4, resAll: 5 }, fin: 'Ha venido a pedir una pala. Lleva todo el día cavando y no ha dicho nada.' }, { n: 'Cobrado', r: '+10% de daño', m: { dmgP: 10 }, fin: 'No voy a decirte que has hecho mal. Tampoco voy a cavarle hondo.' }],
    f: [{ k: 'elegir', per: 'npc7', name: 'Evaristo', sala: 'lado', t: 'Habla con Evaristo', ti: 'Evaristo', d: 'Me dieron el cubo de lacre y me dijeron: marca las puertas de los que deben, y la tuya no. Marqué cuarenta. Ya vienen a por mí, los cuarenta.',
      ops: [
        { b: 'Perdonarlo', p: 'Lo defiendes de sus vecinos, y pelea a tu lado. Premio: +4% de vida máxima y +5% a todas las resistencias.', f: [{ k: 'aguantar', aliado: 'npc7', name: 'Evaristo', t: 'Defiende a Evaristo de sus vecinos', lejos: 'Evaristo se ha quedado solo: vuelve', cada: 11, pri: 2.2, sale: 1, olas: [['ahogado', 'ahogado', 'ahogado'], ['ahogado', 'rapero', 'ahogado', 'ahogado'], ['ahogado', 'ahogado', 'erizo', 'ahogado', 'rapero']] }] },
        { b: 'Cobrárselo', p: 'Paga con lo suyo, y no se va a dejar. Premio: +10% de daño.', f: [{ k: 'matar', mob: 'delator', name: 'Evaristo', el: 2, sc: 1.12, hp: 1.5, t: 'Cóbrale a Evaristo lo que debe', con: [['rapero', 1], ['ahogado', 2]], sale: 1 }] }] }] },
  { id: 'q3', act: 2, zone: 'a4', n: 'Redes de otro', d: 'Mis tres marineros están en jaulas, en la playa. Con cebo dentro. El cebo son ellos. Sácalos y no los dejes atrás.', t: 'Abre las jaulas de los marineros', r: '+10% de resistencia al frío', m: { resC: 10 }, fin: 'Los tres. Y uno hasta ha engordado, el muy sinvergüenza.',
    f: [{ k: 'marineros', num: 3, ask: 'Abrir la jaula', nombres: ['Telmo', 'Bastián', 'El Zurdo'], sale: ['cangrejo', 'ahogado'], t: 'Marineros libres', lleva: 'Llévalos hasta la salida: si caen, levántalos' }] },
  { id: 'q4', act: 2, zone: 'a5', n: 'La bestia de la cala', d: 'Entre las quillas vive un cangrejo viejo que ya se ha comido dos barcas. Con gente. Cuando le duele, cava y se va: sigue lo que arrastra.', t: 'Encuentra a Partebarcas', r: '1 punto de árbol', pts: 1, fin: 'Encontré un remo mío dentro. Mi remo.',
    f: [{ k: 'matar', mob: 'cangrejo', name: 'Partebarcas', sc: 1.7, hp: 1.1, sala: 1, hasta: .5, huye: 'cava', con: [['cangrejo', 1]], t: 'Acaba con Partebarcas' }, { k: 'rastro', sala: -3, t: 'Partebarcas ha huido: sigue las tablas y la baba' }, { k: 'matar', mob: 'cangrejo', name: 'Partebarcas', sc: 1.78, hp: 1, hasta: .45, huye: 'cava', con: [['cangrejo', 2]], t: 'Acaba con Partebarcas' }, { k: 'rastro', sala: 'lado', t: 'Vuelve a huir, y cojea: sigue el rastro' }, { k: 'matar', mob: 'cangrejo', name: 'Partebarcas', sc: 1.9, hp: 1.15, dmg: 1.2, con: [['cangrejo', 2], ['morena', 1]], t: 'Ya no tiene a dónde ir: acaba con él' }] },
  { id: 'q5', act: 3, zone: 'a7', n: 'Estatuas leales', d: 'Tres centinelas de la escalinata aún no han cambiado de amo. Despiértalos antes de que los convenzan.', t: 'Despierta a los tres centinelas', r: '+10% de resistencia al rayo', m: { resL: 10 },
    f: [{ k: 'centinelas', num: 3, salas: [1, 2, 3], dur: 3.6, ask: 'Despertarlo', sale: ['lancera', 'lancera'], t: 'Centinelas despiertos: pelearán contigo', lejos: 'Quédate con él: aún no ha despertado del todo' }], fin: 'He oído pasos de piedra en la puerta. De los nuestros, esta vez.' },
  { id: 'q6', act: 3, zone: 'a8', n: 'El árbol negro', d: 'En el Osario crece un árbol que no plantamos. Da frutos. No mires los frutos: córtalo.', t: 'Tala el árbol negro', r: '+5% de vida máxima', m: { lifeP: 5 }, fin: 'Esta noche casi he cerrado los ojos.',
    f: [{ k: 'talar', sala: 'lado', num: 3, dur: 3.4, ask: 'Talar', sale: ['rapero', 'ahogado', 'ahogado'], t: 'Cortes en el árbol', gira: 'Las raíces han tapado la herida: búscala por el otro lado' }] },
  { id: 'q7', act: 4, zone: 'a10', n: 'Apagar los hornos', d: 'Quedan tres bocas encendidas. Mientras ardan, seguirán trayendo cosas que fundir.', k: 'use', o: 'q_horno', ask: 'Cegar el horno', num: 3, t: 'Hornos apagados', r: '+5% a todas las resistencias', m: { resAll: 5 }, amb: 3, fin: 'Qué silencio. Ya no me acordaba.' },
  { id: 'q8', act: 4, zone: 'a11', n: 'Deudores a la calle', d: 'En las Bóvedas guardan también a gente. Tres celdas. Las cerraduras las hice yo, así que son malas.', k: 'use', o: 'q_jaula', ask: 'Romper la cerradura', num: 3, t: 'Deudores libres', r: '1 punto de árbol', pts: 1, amb: 3, fin: 'Uno me ha reconocido. Me ha dado la mano igual.' },
];
// Misiones principales: una por zona. Cada una se juega distinto y es la que abre la salida. Las fases (`f`) las entiende mision.js
export const MAIN = [
  { id: 'p1', main: 1, zone: 'a1', n: 'La campanilla', f: [
    { k: 'matar', campana: 1, mob: 'rapero', name: 'El Pregonero', sc: 1.25, hp: .75, sala: 3, con: [['ahogado', 5]], t: 'Calla la campanilla: levanta a los que ya has matado' },
    { k: 'guarda', t: 'Echa a quien guarda el final del camino' }] },
  { id: 'p2', main: 1, zone: 'n1', n: 'Paso franco', f: [
    { k: 'usar', o: 'q_torno', num: 2, salas: [1, 2], ask: 'Girar el torno', dur: 9, mas: 1, amb: 2, t: 'Tornos de la reja', lejos: 'Vuelve al torno: solo gira contigo', reja: 3 },
    { k: 'cruzar', o: 'q_torre', ask: 'Cortar el contrapeso', dmg: 1.15, cada: 1.7, t: 'Llega al pie de la torre: no te pares, tira donde estás' },
    { k: 'guarda', t: 'Acaba con los del portazgo' }] },
  { id: 'p3', main: 1, zone: 'a2', n: 'El Mayoral', f: [
    { k: 'buscar', o0: 'q_espanta', o1: 'q_espanton', num: 5, sala: 2, ask: 'Descubrirlo', sale: ['arponero', 'ahogado'], t: 'Descubre al Mayoral entre los espantapájaros: los cuervos no se le posan' },
    { k: 'matar', mob: 'arponero', name: 'El Mayoral', sc: 1.5, hp: 1.3, hasta: .45, sale: 1, con: [['ahogado', 2]], t: 'Acaba con el Mayoral' },
    { k: 'buscar', o0: 'q_espanta', o1: 'q_espanton', num: 6, sala: -2, ask: 'Descubrirlo', sale: ['arponero', 'ahogado', 'morena'], t: 'El Mayoral ha huido a otro campo: búscalo donde no hay cuervos' },
    { k: 'matar', mob: 'arponero', name: 'El Mayoral', sc: 1.5, hp: 1.1, dmg: 1.15, sale: 1, con: [['ahogado', 2], ['morena', 2]], t: 'Acaba con el Mayoral' }] },
  { id: 'p4', main: 1, zone: 'n2', n: 'Las llaves de todos', f: [
    { k: 'usar', o: 'q_precinto', num: 1, salas: [1], centro: 'fondo', rs: 1.7, r: 3.4, ask: 'Romper el lacre', amb: 3, t: 'Alguien golpea por dentro de una puerta precintada' },
    { k: 'escoltar', per: 'npc6', name: 'Fermín', desde: 1, reja: -1, rejaK: 'q_verjon', abre: 20, sale: ['ahogado', 'ahogado', 'rapero'], t: 'Acompaña a Fermín, el campanero: tiene la llave de la verja', lejos: 'Fermín te espera: no anda solo', tAbre: 'Cubre a Fermín mientras prueba las llaves' }] },
  { id: 'p5', main: 1, zone: 'n3', n: 'El cirio de difuntos', f: [
    { k: 'usar', o: 'q_cuba', num: 2, salas: [1, 2], ask: 'Abrir el caño', rs: 1.5, r: 3, amb: 3, sale: ['encerado', 'encerado', 'ahogado'], t: 'Abre los caños de cera para el cirio' },
    { k: 'usar', o: 'q_cirio', num: 1, salas: [-2], centro: 1, rs: 1.25, r: 3, ask: 'Prender el cirio', t: 'Prende el cirio de difuntos' },
    { k: 'aguantar', aqui: 1, luz: 10, min: 3.6, mengua: .2, aviva: .7, pri: 3, cada: 9, r0: 7, r1: 10.5, t: 'Aguanta dentro de la luz: matar cerca del cirio la aviva', lejos: '¡Vuelve a la luz!', olas: [['encerado', 'ahogado', 'ahogado'], ['medusa', 'encerado', 'medusa'], ['ahogado', 'erizo', 'encerado', 'erizo'], ['medusa', 'encerado', 'encerado', 'ahogado'], ['erizo', 'medusa', 'encerado', 'ahogado', 'encerado']] }] },
  { id: 'p6', main: 1, zone: 'a3', n: 'Los tres sellos', f: [
    { k: 'varios', reja: -1, rejaK: 'q_verjon', t: 'Rompe los tres sellos de la cripta', de: [
      { k: 'testigos', o: 'q_sello_s', num: 3, sala: 1, el: 1, mob: ['rapero', 'ahogado', 'medusa'], name: ['Primer testigo', 'Segundo testigo', 'Tercer testigo'], hp: 1.35, t: 'Sello de sangre: mata a los tres testigos' },
      { k: 'romper', o: 'q_sello_p', num: 3, sala: 2, mob: 'coralino', name: 'El Lapidario', hp: 1.6, t: 'Sello de piedra: que lo golpee el gólem, no tú' },
      { k: 'velas', o: 'q_velon', sello: 'q_sello_c', num: 4, sala: 3, seg: 15, ask: 'Encender', sale: ['medusa', 'medusa'], t: 'Sello de cera: las cuatro velas encendidas a la vez' }] },
    { k: 'jefe', fija: 1, t: 'Derrota al Alguacil' }] },
  // ---- acto II
  { id: 'p7', main: 1, zone: 'a4', n: 'La marea', f: [
    { k: 'marea', num: 3, salas: [1, 2, -2], baja: 17, alta: 11, cada: 5, olas: [['cangrejo', 'ahogado', 'ahogado'], ['ahogado', 'ahogado', 'erizo'], ['cangrejo', 'cangrejo']], t: 'Aguanta la pleamar en las peñas', sube: 'Sube el agua: súbete a una peña', fuera: 'El agua te ahoga: ¡a la peña!' },
    { k: 'guarda', t: 'Echa a quien guarda el final de la playa' }] },
  { id: 'p8', main: 1, zone: 'n4', n: 'A la una, a las dos', f: [
    { k: 'subasta', sala: -2, golpe: 6.5, t: 'Llega a la subasta y mata a los que pujan antes del tercer martillazo', rondas: [
      { n: 'un mandoble del rey', pujan: 2, con: ['ahogado'], hp: 1.5, dmg: 1.45 },
      { n: 'la campana de la ermita', pujan: 2, con: ['ahogado', 'estibador'], hp: 1.7, dmg: 1.1, llama: 1 },
      { n: 'la coraza de un santo', pujan: 3, con: ['estibador'], hp: 1.9, dmg: 1.15, mod: 'blindado', arm: .3 }] },
    { k: 'matar', mob: 'rapero', name: 'El Subastador', sc: 1.35, hp: 1.35, sale: 1, con: [['pujador', 1], ['estibador', 1]], t: 'No queda nada que vender: acaba con el Subastador' }] },
  { id: 'p9', main: 1, zone: 'n5', n: 'La luz que delata', f: [
    { k: 'haz', vel: .46, ancho: .12, sombras: 3, salen: [['ahogado', 'estibador'], ['cangrejo', 'ahogado'], ['medusa', 'ahogado']], t: 'Llega al Faro: detrás de las rocas y los cascos no te ve', visto: 'Te ha visto: escóndete del haz' },
    { k: 'lente', ask: 'Subir a girar la lente', cada: 11, olas: [['ahogado', 'ahogado', 'estibador', 'ahogado'], ['cangrejo', 'medusa', 'estibador', 'ahogado'], ['estibador', 'estibador', 'cangrejo', 'ahogado', 'ahogado', 'medusa']], t: 'El Faro es tuyo: su luz va hacia donde miras y los quema', lejos: 'Vuelve al pie del Faro' }] },
  { id: 'p10', main: 1, zone: 'a5', n: 'Fuego de través', f: [
    { k: 'cubierta', sala: -2, num: 3, vaiven: 7.5, carga: 3.4, cada: 10, ask: 'Dar fuego', sale: ['ahogado', 'estibador', 'ahogado'], t: 'Dale fuego al cañón cuando pase por delante de la barricada' },
    { k: 'guarda', t: 'Acaba con lo que queda de la tripulación' }] },
  { id: 'p11', main: 1, zone: 'n6', n: 'Treinta y un días', ops: [
    { n: 'Bebido', r: '+6% de vida máxima', m: { lifeP: 6 } }, { n: 'Devuelto', r: '+8% de velocidad de acción', m: { speedP: 8 } }], f: [
    { k: 'tinajas', num: 3, salas: [1, 2, 3], estatuas: 3, ask: 'Romper la tinaja', t: 'Tinajas rotas: dentro tiene que estar el verano' },
    { k: 'elegir', o: 'q_tinajon', sala: -1, ask: 'Mirar dentro', t: 'La última tinaja está al fondo del almacén', ti: 'La última tinaja', d: 'Dentro no hay nada que ver. Hay ruido de chicharras, y huele a la siesta de cuando eras pequeño.', ops: [
      { b: 'Bebértela', p: 'El verano se queda contigo, y su mayordomo no lo va a consentir. Premio: +6% de vida máxima.', f: [{ k: 'matar', mob: 'salado', name: 'El Mayordomo de Agosto', el: 2, sc: 1.5, hp: 1.35, sale: 1, con: [['salado', 2], ['medusa', 1]], t: 'Acaba con el Mayordomo de Agosto' }] },
      { b: 'Devolvérsela al puerto', p: 'La inclinas y dejas que corra hacia el mar. Tarda, y van a venir a taparla. Premio: +8% de velocidad de acción.', f: [{ k: 'aguantar', cada: 10, r0: 6, r1: 8.5, olas: [['salado', 'salado', 'medusa'], ['morena', 'salado', 'morena', 'salado'], ['salado', 'salado', 'salado', 'medusa', 'medusa']], t: 'Cubre la tinaja mientras el verano corre hacia el puerto', lejos: 'Vuelve a la tinaja: la van a tapar' }] }] }] },
  { id: 'p12', main: 1, zone: 'a6', n: 'Las tres compuertas', f: [
    { k: 'usar', o: 'q_compuerta', num: 3, pad: 3.8, salas: [1, 2, 3], ask: 'Levantar la compuerta', dur: 7.5, mas: 1, amb: 2, sale: ['salado', 'cangrejo', 'morena'], rs: 1.6, r: 3.2, reja: -1, rejaK: 'q_salmuro', t: 'Compuertas abiertas', lejos: 'Vuelve a la compuerta: sin ti se cierra' },
    { k: 'jefe', fija: 1, t: 'Derrota a la Reina Cangreja' }] },
  // ---- acto III
  { id: 'p18', main: 1, zone: 'a8', n: 'El que sostiene el techo', ops: [{ n: 'A sueldo', r: '4% menos de daño recibido', m: { dmgRed: 4 } }, { n: 'Libre', r: '+12% de área', m: { areaR: 12 } }], f: [
    { k: 'huesos', num: 3, sala: 3, salas: [1, 3, 4], ask: 'Echártelo a hombros', pon: 'Encajar el hueso', reja: -1, rejaK: 'q_derrumbe', sale: ['ahogado', 'ahogado', 'coralino', 'rapero'], t: 'Llévale al gigante los huesos que le faltan', lleva: 'Llévaselo al gigante: con el hueso solo puedes dar mazazos' },
    { k: 'gigante', cada: 9, olas: [['ahogado', 'ahogado', 'rapero', 'ahogado'], ['coralino', 'ahogado', 'morena', 'ahogado', 'rapero'], ['coralino', 'coralino', 'ahogado', 'ahogado', 'morena', 'rapero']], t: 'Quieren desmontarlo otra vez: llévalos delante, que barre', lejos: 'Vuelve con el gigante' },
    { k: 'elegir', gig: 1, ask: 'Hablar con el gigante', t: 'El gigante quiere saber qué se le debe', ti: 'El gigante', d: 'Sostuvo el cielo mil años y nadie le pagó. Cuando dejó de poder, lo desmontaron para no deberle nada. Ahora está de pie y te mira. Espera que alguien diga una cifra.', ops: [
      { b: 'Pagarle', p: 'Se queda a sostener el techo, y de paso a ti. Premio: 4% menos de daño recibido.', f: [{ k: 'abrepaso', t: 'El gigante aparta las piedras' }, { k: 'guarda', t: 'Acaba con los que quedan en la salida' }] },
      { b: 'Dejarlo marchar', p: 'Ya ha sostenido bastante. Que se lleve el techo si quiere. Premio: +12% de área.', f: [{ k: 'abrepaso', va: 1, t: 'El gigante se marcha por donde vino el cielo' }, { k: 'guarda', t: 'Acaba con los que quedan en la salida' }] }] }] },
  { id: 'p14', main: 1, zone: 'n7', n: 'Lana de nube', f: [
    { k: 'lonas', num: 3, salas: [1, 2, 3], ask: 'Soltar la lona', sale: ['esquilador', 'carnero'], t: 'Suelta las lonas: el viento se dará la vuelta' },
    { k: 'cardar', num: 8, sala: -2, ask: 'Girar la lona', reja: -1, rejaK: 'q_balas', olas: [['marmol', 'esquilador', 'carnero'], ['carnero', 'carnero', 'esquilador'], ['esquilador', 'lancera', 'marmol', 'lancera']], t: 'Que el viento los meta en los rodillos', lejos: 'Vuelve a los rodillos' },
    { k: 'maestro', mob: 'esquilador', name: 'El Maestro Esquilador', sc: 1.5, hp: 2.1, sale: 1, ask: 'Girar la lona', con: [['carnero', 2]], t: 'Acaba con el Maestro: gira la lona y se quedará sin viento' },
    { k: 'guarda', t: 'Acaba con los que quedan en la salida' }] },
];
for (const f of FICHAS) MAIN.push({ main: 1, zone: f.id, ...f.mision });
export const QU = Object.fromEntries([...QUESTS, ...MAIN].map(q => [q.id, q]));

// ---------- gemas: cada clase aprende en este orden ----------
const L = (sk, sup) => ({ sk: sk.split(' '), sup: sup.split(' ') });
export const LEARN = {
  rompe: L('maremoto bramido remolino paso tajo salto boya vigia nova bengala arpon abanico sentencia pararrayos orbe tinta andanada haz cardumen', 'brutal veloz critico sangui espuma ejec eco conc fuego area pacto segundo frio rayo cadaver corros gatillo perfora multi cadena banco'),
  arpon: L('abanico andanada sentencia paso bramido vigia arpon boya remolino bengala tajo salto maremoto orbe nova haz pararrayos tinta cardumen', 'multi critico veloz brutal cadena espuma sangui eco fuego ejec segundo rayo frio perfora area conc pacto cadaver gatillo corros banco'),
  farera: L('cardumen bengala pararrayos orbe tinta haz nova vigia boya bramido paso sentencia abanico arpon andanada tajo maremoto remolino salto', 'area cadena frio critico eco banco fuego corros conc veloz gatillo rayo multi sangui pacto segundo ejec cadaver espuma perfora brutal'),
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
// zona del jefe de cada acto: con ella hecha el acto está cerrado, aunque falten zonas añadidas después (partidas viejas)
export const jefeDe = a => ACT.find(z => z.act === a && z.boss);
export const mainStep = (h, a) => h.done[jefeDe(a).id] ? undefined : ACT.find(z => z.act === a && !h.done[z.id]);
export const ended = h => !!h.done.a12;
export const actOpen = (h, a) => a === 1 || !!h.done[jefeDe(a - 1).id];
export const qState = (h, q) => h.qd[q.id] ? 'fin' : h.way[q.zone] ? 'on' : 'no';
// zonas añadidas a un acto ya empezado: se abren todas las que quedan por detrás de donde ibas
export function abrir(h) { for (const a of [1, 2, 3, 4]) { const Z = ACT.filter(z => z.act === a); let u = -1; Z.forEach((z, i) => { if (h.way[z.id]) u = i; }); for (let i = 0; i < u; i++) h.way[Z[i].id] = 1; } return h; }
// el zoneo anterior tenía seis lugares sueltos (z1–z6); cada uno equivale a dos zonas nuevas
export function migrate(h) {
  if (h.v >= 2) return abrir(h); const VIE = ['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7', 'a8', 'a9', 'a10', 'a11', 'a12'].map(i => ZONE[i]); const old = h.done || {}, n = Math.max(h.zone || 0, ...['z1', 'z2', 'z3', 'z4', 'z5', 'z6'].map((z, i) => old[z] ? i + 1 : 0)); h.done = {}; h.way = { a1: 1 }; h.qd = {}; h.qs = {};
  VIE.slice(0, n * 2).forEach((z, i) => { h.done[z.id] = 1; h.way[z.id] = 1; if (VIE[i + 1]) h.way[VIE[i + 1].id] = 1; }); h.act = n * 2 >= 12 ? 4 : (VIE[n * 2]?.act || 1); delete h.zone;
  h.sk = h.sk.filter(s => SK[s]); for (const k of h.pend || []) learn(h, k); delete h.pend; h.stars ||= {}; h.sondas ||= [];
  if (h.chart) { h.chart.wins = Math.max(h.chart.wins || 0, Object.values(h.stars).reduce((a, b) => a + b, 0)); if (h.starP) h.chart.wins++; h.chart.rec = 0; } delete h.starP;
  if (h.name === 'Rompequillas') h.name = 'Verdugo'; if (h.name === 'Arponera') h.name = 'Montera'; if (h.name === 'Farera') h.name = 'Bruja del Candil'; h.v = 2; return abrir(h);
}
// privilegios: uno por cada victoria sobre el Leviatán y otro por cada 8 fincas levantadas
export const privAll = h => h.chart ? (h.chart.wins || 0) + Math.floor((Object.keys(h.chart.hex).length - 1) / 8) : 0;
export const privFree = h => Math.max(0, privAll(h) - Object.values(h.stars || {}).reduce((a, b) => a + b, 0));
