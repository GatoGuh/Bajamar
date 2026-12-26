// DIEZMO — datos del juego. Todo lo que se puede ajustar sin tocar el motor vive aquí.
export const MAXLV = 60;
export const ELS = ['p', 'f', 'c', 'l'];
export const ELN = { p: 'físico', f: 'de fuego', c: 'de frío', l: 'de rayo' };
export const ELC = { p: '#e8dcc8', f: '#ff8a3c', c: '#7fd8ff', l: '#ffe45e' };

// ---------- estadísticas ----------
// key: [texto, orden]. {v} es el valor. "P" = aumento aditivo; "M" = multiplicador ("más").
export const STAT = {
  life: '+{v} de vida', lifeP: '{v}% más de vida máxima aumentada', breath: '+{v} de voluntad', breathP: '{v}% de voluntad máxima aumentada',
  breathRegenP: '{v}% de regeneración de voluntad aumentada', lifeRegen: 'Regeneras {v}% de vida por segundo', leech: 'Robas {v}% del daño como vida',
  lifeOnHit: '+{v} de vida por golpe', lifeOnKill: '+{v} de vida al matar',
  armor: '+{v} de armadura', armorP: '{v}% de armadura aumentada', evasion: '+{v} de evasión', evasionP: '{v}% de evasión aumentada',
  shield: '+{v} de amparo', shieldP: '{v}% de amparo aumentado', defP: '{v}% de defensas de esta pieza aumentadas',
  resF: '+{v}% de resistencia al fuego', resC: '+{v}% de resistencia al frío', resL: '+{v}% de resistencia al rayo', resAll: '+{v}% a todas las resistencias', resMax: '+{v}% a las resistencias máximas',
  dmgP: '{v}% de daño aumentado', physP: '{v}% de daño físico aumentado', fireP: '{v}% de daño de fuego aumentado', coldP: '{v}% de daño de frío aumentado', lightP: '{v}% de daño de rayo aumentado', eleP: '{v}% de daño elemental aumentado',
  meleeP: '{v}% de daño cuerpo a cuerpo aumentado', projP: '{v}% de daño de proyectil aumentado', areaP: '{v}% de daño de área aumentado', spellP: '{v}% de daño de hechizo aumentado', attackP: '{v}% de daño de ataque aumentado', dotP: '{v}% de daño prolongado aumentado', summonP: '{v}% de daño de invocaciones aumentado',
  wepP: '{v}% de daño del arma aumentado', addPhys: '+{v} de daño físico', addFire: '+{v} de daño de fuego', addCold: '+{v} de daño de frío', addLight: '+{v} de daño de rayo',
  critP: '{v}% de probabilidad de crítico aumentada', critFlat: '+{v}% a la probabilidad de crítico', critMulti: '+{v}% al multiplicador de crítico',
  speedP: '{v}% de velocidad de acción aumentada', moveP: '{v}% de velocidad de movimiento aumentada', areaR: '{v}% de área de efecto aumentada', projN: '+{v} proyectiles', pierce: '+{v} de perforación', chain: '+{v} encadenamientos',
  burnCh: '{v}% de probabilidad de quemar', bleedCh: '{v}% de probabilidad de sangrado', shockCh: '{v}% de probabilidad de electrizar', chillP: '{v}% de efecto de frío aumentado', ailP: '{v}% de daño de dolencias aumentado',
  foamHit: '{v}% de probabilidad de ganar Ímpetu al golpear', foamCrit: '{v}% de probabilidad de ganar Ímpetu al hacer crítico', foamKill: '{v}% de probabilidad de ganar Ímpetu al matar', foamMax: '+{v} a la Ímpetu máximo', foamDmg: '{v}% de daño aumentado por carga de Ímpetu',
  presMax: '+{v} a la Deuda máxima', presRed: '{v}% menos de daño recibido por Deuda', thorns: 'Devuelves {v} de daño físico', cdr: '{v}% de recuperación de enfriamiento aumentada', dashCd: '{v}% de recuperación de esquiva aumentada',
  mapPack: '{v}% más de enemigos en tus contratos', rarity: '{v}% de rareza de objetos aumentada', quant: '{v}% de cantidad de objetos aumentada', xpP: '{v}% de experiencia aumentada', summonN: '+{v} invocaciones máximas', skillLv: '+{v} al nivel de todas las habilidades', dmgRed: '{v}% menos de daño recibido', costP: '{v}% de coste de habilidades reducido', cull: 'Ejecutas enemigos por debajo del {v}% de vida', potP: '{v}% de recuperación de frascos aumentada',
};
STAT.lifeP = '{v}% de vida máxima aumentada';

// ---------- afijos ---------- s: huecos; v: rango en el mejor nivel; pre: prefijo
const A = (id, n, pre, s, m, w = 10, vis) => ({ id, n, pre, s, m, w, vis });
const ARM = ['helm', 'body', 'gloves', 'boots'], JEW = ['amulet', 'ring'];
export const AFF = [
  A('life', 'del Superviviente', 1, [...ARM, ...JEW], { life: [70, 95] }, 14),
  A('lifeP', 'del Buey', 1, ['body', 'amulet'], { lifeP: [7, 11] }, 5),
  A('def', 'Reforzado', 1, ARM, { defP: [70, 110] }, 12),
  A('breath', 'del Penitente', 1, ['helm', 'gloves', ...JEW], { breath: [45, 65] }, 8),
  A('resF', 'del Herrero', 0, [...ARM, ...JEW], { resF: [30, 42] }, 10),
  A('resC', 'del Témpano', 0, [...ARM, ...JEW], { resC: [30, 42] }, 10),
  A('resL', 'de la Veleta', 0, [...ARM, ...JEW], { resL: [30, 42] }, 10),
  A('resAll', 'del Bastión', 0, ['body', ...JEW], { resAll: [12, 17] }, 4),
  A('move', 'del Correo', 0, ['boots'], { moveP: [26, 32] }, 12, 'fins'),
  A('speed', 'de la Prisa', 0, ['gloves', 'weapon', 'ring'], { speedP: [12, 17] }, 8),
  A('critP', 'Certero', 0, ['helm', 'gloves', 'weapon', 'amulet'], { critP: [45, 65] }, 8),
  A('critM', 'Cruel', 0, ['gloves', 'weapon', 'amulet'], { critMulti: [28, 40] }, 7),
  A('wep', 'Afilado', 1, ['weapon'], { wepP: [90, 130] }, 14, 'edge'),
  A('addP', 'Dentado', 1, ['weapon', 'gloves', ...JEW], { addPhys: [14, 20] }, 9),
  A('addF', 'Humeante', 1, ['weapon', 'gloves', ...JEW], { addFire: [18, 26] }, 9, 'f'),
  A('addC', 'Helado', 1, ['weapon', 'gloves', ...JEW], { addCold: [17, 24] }, 9, 'c'),
  A('addL', 'Crepitante', 1, ['weapon', 'gloves', ...JEW], { addLight: [20, 28] }, 9, 'l'),
  A('ele', 'Prismático', 1, ['weapon', 'amulet', 'ring'], { eleP: [30, 42] }, 7),
  A('dmg', 'Temible', 1, ['amulet', 'helm'], { dmgP: [20, 30] }, 6),
  A('area', 'del Estruendo', 0, ['helm', 'amulet', 'weapon'], { areaR: [14, 22] }, 5),
  A('leech', 'de la Sanguijuela', 0, ['gloves', 'ring', 'weapon'], { leech: [1.6, 2.6] }, 6),
  A('loh', 'del Carnicero', 0, ['gloves', 'ring', 'weapon'], { lifeOnHit: [9, 14] }, 6),
  A('lok', 'del Carroñero', 0, ['weapon', 'ring', 'body'], { lifeOnKill: [18, 28] }, 5),
  A('regen', 'de la Hiedra', 0, ['body', 'ring', 'amulet', 'boots'], { lifeRegen: [1.2, 2] }, 5),
  A('breg', 'del Desvelo', 0, ['helm', 'amulet', 'ring'], { breathRegenP: [45, 65] }, 7),
  A('thorn', 'del Espino', 1, ['body', 'helm', 'gloves'], { thorns: [60, 100] }, 5, 'spikes'),
  A('foam', 'Impetuoso', 0, ['gloves', 'weapon'], { foamCrit: [9, 14] }, 4, 'foam'),
  A('foamK', 'de la Embestida', 0, ['boots', 'ring'], { foamKill: [10, 16] }, 4),
  A('cdr', 'del Metrónomo', 0, ['helm', 'boots', 'amulet'], { cdr: [14, 22] }, 5),
  A('sum', 'del Cortejo', 1, ['weapon', 'helm', 'amulet'], { summonP: [40, 60] }, 5),
  A('dot', 'Corrosivo', 1, ['weapon', 'gloves', 'amulet'], { dotP: [38, 55] }, 5),
  A('burn', 'del Rescoldo', 0, ['weapon', 'gloves'], { burnCh: [20, 30] }, 4),
  A('bleed', 'del Desgarro', 0, ['weapon', 'gloves'], { bleedCh: [20, 30] }, 4),
  A('rar', 'del Saqueador', 0, ['helm', 'boots', ...JEW], { rarity: [18, 28] }, 6, 'gold'),
  A('lv', 'del Maestro', 1, ['weapon', 'amulet'], { skillLv: [2, 3] }, 2, 'rune'),
];
export const TIER_F = [0.22, 0.36, 0.5, 0.66, 0.82, 1], TIER_LV = [1, 8, 16, 26, 38, 50];

// ---------- bases ---------- d: defensa base a nivel 1 (escala con nivel)
const armBase = (slot, fam, names, st, k) => names.map((n, i) => ({ id: slot + '_' + fam + i, slot, fam, tier: i, n, lv: [1, 14, 30][i], st, k: k * [1, 1.12, 1.25][i] }));
export const BASES = [
  ...armBase('helm', 'plate', ['Yelmo de Remaches', 'Yelmo de Verdugo', 'Yelmo del Condestable'], 'armor', 9),
  ...armBase('body', 'plate', ['Coraza de Leva', 'Peto de Guarnición', 'Coraza del Condestable'], 'armor', 22),
  ...armBase('gloves', 'plate', ['Manoplas de Leva', 'Guanteletes de Guarnición', 'Guanteletes del Condestable'], 'armor', 7),
  ...armBase('boots', 'plate', ['Botas Herradas', 'Grebas de Guarnición', 'Escarpes del Condestable'], 'armor', 7),
  ...armBase('helm', 'scale', ['Capucha de Trampero', 'Máscara de Víbora', 'Cresta de Guiverno'], 'evasion', 9),
  ...armBase('body', 'scale', ['Chaleco Curtido', 'Jubón de Escamas', 'Piel de Guiverno'], 'evasion', 22),
  ...armBase('gloves', 'scale', ['Mitones de Cuerda', 'Guantes de Escamas', 'Garras de Guiverno'], 'evasion', 7),
  ...armBase('boots', 'scale', ['Botas de Vereda', 'Botas de Montero', 'Botas de Guiverno'], 'evasion', 7),
  ...armBase('helm', 'veil', ['Velo de Ceniza', 'Halo de Cadenas', 'Corona de Astas'], 'shield', 6),
  ...armBase('body', 'veil', ['Hábito de Velas', 'Túnica de Vigilia', 'Manto de Astas'], 'shield', 14),
  ...armBase('gloves', 'veil', ['Vendas de Lino', 'Guantes de Vigilia', 'Dedos de Hueso'], 'shield', 5),
  ...armBase('boots', 'veil', ['Sandalias de Romera', 'Pasos de Vigilia', 'Pasos de Hueso'], 'shield', 5),
  ...[['anchor', 'Mandoble', ['Mandoble Mellado', 'Mandoble de Justicia', 'Última Sentencia'], 1.45, 0.95, 5], ['blade', 'Sable', ['Sable Mellado', 'Alfanje de Duelo', 'Colmillo de Guiverno'], 0.95, 1.5, 6], ['harpoon', 'Jabalina', ['Jabalina de Fresno', 'Jabalina de Batida', 'Jabalina de Guiverno'], 1.1, 1.25, 6], ['lantern', 'Candil', ['Candil de Cuadra', 'Candil de Sacristía', 'Candil de Ánimas'], 1.05, 1.2, 6]]
    .flatMap(([fam, tn, names, k, aps, crit]) => names.map((n, i) => ({ id: 'weapon_' + fam + i, slot: 'weapon', fam, tn, tier: i, n, lv: [1, 14, 30][i], k: k * [1, 1.12, 1.25][i], aps, crit }))),
  { id: 'amulet_a', slot: 'amulet', fam: 'amulet', tier: 0, n: 'Colgante de Diente', lv: 1, imp: { dmgP: 12 } }, { id: 'amulet_b', slot: 'amulet', fam: 'amulet', tier: 1, n: 'Colgante de Plata', lv: 8, imp: { breathRegenP: 25 } }, { id: 'amulet_c', slot: 'amulet', fam: 'amulet', tier: 2, n: 'Colgante de Asta', lv: 20, imp: { lifeP: 6 } },
  { id: 'ring_a', slot: 'ring', fam: 'ring', tier: 0, n: 'Anillo de Granate', lv: 1, imp: { life: 18 } }, { id: 'ring_b', slot: 'ring', fam: 'ring', tier: 1, n: 'Anillo de Vidrio', lv: 6, imp: { resAll: 7 } }, { id: 'ring_c', slot: 'ring', fam: 'ring', tier: 2, n: 'Anillo de Oro Viejo', lv: 20, imp: { eleP: 14 } },
];
export const BASE = Object.fromEntries(BASES.map(b => [b.id, b]));
export const SLOTN = { weapon: 'Arma', helm: 'Casco', body: 'Pecho', gloves: 'Guantes', boots: 'Botas', amulet: 'Amuleto', ring: 'Anillo', ring1: 'Anillo', ring2: 'Anillo' };
export const EQ = ['weapon', 'helm', 'body', 'gloves', 'boots', 'amulet', 'ring1', 'ring2'];

// ---------- vestigios: variantes visuales con implícito por hueco y resonancia a 3 piezas ----------
export const VEST = {
  brasa: { n: 'de Brasa', col: '#ff7a2a', w: 10, biome: 'ceniza', d: 'Grietas incandescentes y ascuas', m: { helm: { fireP: 18 }, body: { resF: 20, burnCh: 10 }, gloves: { addFire: 8 }, boots: { resF: 16, moveP: 5 }, weapon: { fireP: 24 } }, set: 'Los enemigos quemados estallan al morir por el 12% de su vida máxima', f: 'setBrasa' },
  coral: { n: 'de Zarza', col: '#e0566a', w: 10, biome: 'coral', d: 'Zarzas vivas que florecen sobre la pieza', m: { helm: { lifeRegen: .5 }, body: { thorns: 40, life: 25 }, gloves: { bleedCh: 15 }, boots: { life: 22 }, weapon: { physP: 24 } }, set: 'Regeneras un 3% de vida por segundo y tus espinas golpean en área', f: 'setCoral' },
  nacar: { n: 'de Luna', col: '#dfe9ff', w: 8, biome: 'cala', d: 'Plata irisada con piedras de luna', m: { helm: { shield: 14 }, body: { shieldP: 20 }, gloves: { breath: 18 }, boots: { shield: 12 }, weapon: { spellP: 24 } }, set: 'Esquivar recupera el 25% de tu amparo', f: 'setNacar' },
  escarcha: { n: 'de Escarcha', col: '#8fe3ff', w: 9, biome: 'salinas', d: 'Cristales de hielo que no se funden', m: { helm: { coldP: 18 }, body: { resC: 20, armorP: 10 }, gloves: { addCold: 7 }, boots: { resC: 16, moveP: 5 }, weapon: { coldP: 24 } }, set: 'Los enemigos congelados estallan en esquirlas al morir', f: 'setEscarcha' },
  tormenta: { n: 'de Tormenta', col: '#ffe45e', w: 9, biome: 'cosmos', d: 'Venas eléctricas y fragmentos flotantes', m: { helm: { lightP: 18 }, body: { resL: 20, evasionP: 10 }, gloves: { addLight: 9 }, boots: { resL: 16, moveP: 5 }, weapon: { lightP: 24 } }, set: 'Cada 8 golpes cae un rayo por el 150% de tu daño', f: 'setTormenta' },
  abisal: { n: 'Maldito', col: '#5affc8', w: 5, biome: 'fosa', d: 'Tentáculos y ojos que siguen al enemigo', m: { helm: { dmgP: 14 }, body: { lifeP: 6 }, gloves: { critMulti: 14 }, boots: { foamKill: 8 }, weapon: { dmgP: 22 } }, set: '+2 a la Deuda y al Ímpetu máximos; 30% menos de daño por Deuda', f: 'setAbisal', sm: { presMax: 2, foamMax: 2, presRed: 30 } },
  dorado: { n: 'Dorado', col: '#ffcf5a', w: 3, biome: 'jardin', d: 'Oro hundido, filigrana y cadenas', m: { helm: { rarity: 14 }, body: { rarity: 14, life: 15 }, gloves: { critP: 22 }, boots: { rarity: 14 }, weapon: { rarity: 20 } }, set: '30% de rareza; los críticos hacen saltar monedas', f: 'setDorado', sm: { rarity: 30 } },
};

// ---------- únicos: cada uno cambia una regla ----------
const U = (id, n, base, lv, w, m, f, d, fl, o = {}) => ({ id, n, base, lv, w, m, f, d, fl, ...o });
export const UNIQ = [
  U('quilla', 'Portazgo', 'weapon_anchor1', 10, 10, { wepP: [70, 100], areaR: [10, 20] }, 'waveMelee', 'Tus golpes cuerpo a cuerpo lanzan una onda que avanza 8 m con el 55% del daño', 'Nadie cruza sin pagar.'),
  U('colmillo', 'Colmillo del Prestamista', 'weapon_blade2', 24, 2, { wepP: [90, 130], critP: [30, 45], leech: [1.5, 2.5] }, 'fangStep', 'Paso Hondo da 2 saltos más por ráfaga y su pausa dura un 20% menos, pero hace un 10% menos de daño y cada ráfaga te cuesta un 15% de tu vida actual', 'No muerde. Te lleva hasta donde quiere morder.', { boss: 'leviatan' }),
  U('aguja', 'Dedo Acusador', 'weapon_harpoon1', 10, 10, { wepP: [60, 90], speedP: [8, 14] }, 'homing', 'Tus proyectiles persiguen al enemigo y encadenan 2 veces más, pero vuelan un 35% más lento', 'Siempre señala lo que huye.'),
  U('faro', 'Candil Ciego', 'weapon_lantern1', 12, 10, { wepP: [60, 90], spellP: [20, 35] }, 'culpa', 'La vida que gastas o pierdes por tu culpa alimenta el candil durante 4 s: cada 1% suma un 15% de daño de fuego a tu siguiente hechizo, hasta un 300%. No sirve para invocaciones', 'Alumbraba hacia dentro.'),
  U('temporal', 'Temporal', 'body_scale2', 30, .7, { evasionP: [60, 90], moveP: [8, 12], life: [40, 60] }, 'freeDash', 'La esquiva no tiene enfriamiento, pero cada una cuesta un 9% de tu vida y pierdes la vida robada que aún no te haya curado', 'Quien la viste ya no camina: ocurre.', { boss: 'leviatan' }),
  U('ahogado', 'Camisa del Colgado', 'body_veil1', 10, 9, { breathP: [30, 45], life: [30, 45] }, 'breathTank', 'El 40% del daño recibido lo paga tu voluntad antes que tu vida', 'Todavía contiene la respiración.'),
  U('caldera', 'Corazón de Fragua', 'body_plate1', 14, 8, { fireP: [35, 50], resF: [20, 30], life: [40, 55] }, 'furnace', 'Ardes: pierdes un 3% de vida por segundo, haces un 35% más de daño de fuego y quemas lo que te rodea', 'La última fragua que sigue encendida.'),
  U('percebes', 'Corona de Cera', 'helm_plate2', 32, .8, { life: [50, 70], resAll: [8, 12] }, 'extraSocket', 'Todas tus habilidades tienen un hueco de apoyo adicional', 'Una vela por cada idea que no era tuya.', { boss: 'almirante' }),
  U('rape', 'Mirada del Acreedor', 'helm_veil1', 12, 9, { shieldP: [40, 60], spellP: [15, 25] }, 'lure', 'Atraes a los enemigos cercanos. Los que están a menos de 3,5 m reciben un 30% más de daño', 'Acércate. Solo es una firma.', { boss: 'rape' }),
  U('contra', 'Manos del Capataz', 'gloves_scale1', 14, 6, { speedP: [8, 14], lifeOnHit: [5, 9] }, 'bosun', '22% de probabilidad de ganar Ímpetu al golpear, pero el Ímpetu dura la mitad', 'Marcaba el ritmo a latigazos.', { fm: { foamHit: 22 } }),
  U('dedos', 'Dedos de Hielo Negro', 'gloves_veil1', 10, 9, { coldP: [25, 40], shield: [15, 25] }, 'allCold', 'Todo tu daño se convierte en frío', 'No tiemblan. Eso es lo inquietante.'),
  U('brazas', 'Botas de Siete Leguas', 'boots_veil1', 10, 9, { moveP: [18, 26], life: [25, 40] }, 'inkDash', 'Al esquivar dejas un doble de sombra que atrae a los enemigos y estalla por el 350% del daño de tu primera habilidad. Si esquivas antes de 2 s de la esquiva anterior, estalla por el 60% de eso', 'Nadie recuerda haberlas visto llegar.'),
  U('cangrejo', 'Paso Torcido', 'boots_plate1', 14, 7, { armorP: [50, 80], moveP: [20, 30] }, 'crabStep', 'Tu velocidad de movimiento no puede aumentar. Ese aumento se aplica a tu velocidad de acción', 'Hacia delante es una opinión.', { boss: 'cangreja' }),
  U('brujula', 'Veleta Rota', 'amulet_b', 12, 7, { eleP: [15, 25], critP: [20, 30] }, 'veleta', 'Apunta a tu resistencia más baja: haces un 0,8% más de daño de ese elemento por cada punto que le falte para llegar al 75%', 'Señala el norte de otro mundo.'),
  U('aliento', 'El Último Aliento', 'amulet_c', 26, 1.2, { life: [40, 60], breathRegenP: [30, 50] }, 'lastBreath', 'Al recibir un golpe mortal te quedas con 1 de vida y eres invulnerable 3 s (cada 60 s)', 'Lo guardaba para algo importante.', { boss: 'rape' }),
  U('novia', 'Alianza de la Novia', 'ring_a', 20, 2, { life: [15, 25] }, 'mirrorRing', 'Copia los modificadores de tu otro anillo', 'A él lo enterraron con la suya.'),
  U('perla', 'Moneda Negra', 'ring_c', 22, 2.5, { critMulti: [15, 25], life: [20, 35] }, 'blackPearl', 'La Deuda no puede matarte. Con la Deuda al máximo robas un 4% adicional del daño', 'Se acuña una por cada alma que no quiso irse.', { fm: { presMax: 3 }, boss: 'leviatan' }),
  U('campana', 'Campana de Difuntos', 'amulet_a', 20, 5, { life: [25, 40], attackP: [15, 25], spellP: [15, 25] }, 'bell', 'Un 35% más de enemigos en tus contratos. Cada muerte te da un 1% de velocidad de acción durante 4 s, hasta un 30%', 'Llamaba a cenar.', { fm: { mapPack: 35 } }),
  U('arrastre', 'Manos de Levantatumbas', 'gloves_plate0', 18, 5, { life: [25, 40], areaR: [10, 18] }, 'tumba', 'Tus golpes hacen un 70% menos de daño. Todo lo que hiere sin que golpees tú hace un 60% más: espinas, quemaduras, sangrado, brea, cepos, cuervos y espantajos', 'Lo que entra ya no sale.'),
  U('filo', 'Filo del Guardián', 'weapon_anchor1', 15, 9, { wepP: [75, 105], lifeOnHit: [4, 7] }, 'plumas', 'Cada golpe cuerpo a cuerpo clava una pluma de brasa. A la quinta estallan todas por el 100% del daño del golpe (35% a los de alrededor), queman y te curan un 4% de vida', 'Le ordenaron guardar. Nunca le dijeron qué.', { boss: 'serafin' }),
  U('aureola', 'Aureola Rota', 'helm_scale1', 16, 5, { life: [30, 45], resF: [15, 25] }, 'halo', 'La aureola para un golpe entero y revienta en brasas a tu alrededor. Tarda 10 s en recomponerse, y mientras tanto recibes un 10% más de daño', 'Se le cayó una vez. Nadie quiso recogerla.', { boss: 'serafin' }),
  U('alas', 'Alas Cosidas', 'amulet_b', 28, .8, { life: [45, 65], moveP: [8, 12], resAll: [10, 14] }, 'vuelo', 'Tu esquiva es un vuelo: el doble de larga, y tus plumas hieren a los enemigos que cruzas por el 150% del daño de tu primera habilidad. Tarda un 50% más en recargarse y pierdes un hueco de anillo. Si vuelas antes de 1 s de haberte posado, solo eres intocable al despegar', 'Las puntadas son de otro.', { boss: 'serafin' }),
  U('lastre', 'Sortija de Plomo', 'ring_b', 8, 9, { life: [20, 30] }, 'plomo', 'No haces críticos. Cada 1% de probabilidad de crítico de tu primera habilidad es un 0,6% de que un golpe enemigo no te haga nada. Tus espinas saltan igual', 'Pesa más de noche.'),
];
export const UNI = Object.fromEntries(UNIQ.map(u => [u.id, u]));

// ---------- habilidades ----------
const S = (id, n, d, tags, o) => ({ id, n, d, tags, ...o });
export const SKILLS = [
  S('tajo', 'Tajo Doble', 'Dos tajos encadenados, uno a cada lado. Golpea lo que alcanza el arma, en el orden en que pasa la hoja.', ['ataque', 'melee', 'área'], { k: 'cone', el: 'p', eff: 2.0, spd: .9, cost: 5, r: 2.55, arc: 1.0, ic: 'cleave' }),
  S('maremoto', 'Quebrantasuelos', 'Descargas el arma contra el suelo y una grieta avanza en línea, cada vez más ancha. Aturde un 50% más.', ['ataque', 'melee', 'área'], { k: 'slam', el: 'p', eff: 3.1, spd: .7, cost: 11, r: 1.45, ic: 'slam' }),
  S('remolino', 'Remolino', 'Giras sin parar mientras te mueves. Mantén pulsado.', ['ataque', 'melee', 'área', 'canal'], { k: 'spin', el: 'p', eff: 1.0, spd: 2.6, cost: 3.2, r: 2.5, ic: 'spin' }),
  // n saltos por ráfaga (+1 por cada 4 de Deuda), hop y pau: segundos por salto y de pausa a velocidad 1, fo: daño por Ímpetu gastado, dk: vida que cuesta cada salto por carga de Deuda, zc: enfriamiento de la zancada libre
  S('paso', 'Paso Hondo', 'Una ráfaga de saltos que golpean a un enemigo tras otro. Al acabar te paras un momento y quedas expuesto. La velocidad de acción acelera los saltos y acorta la pausa. Gasta todo tu Ímpetu: 8% más de daño en la ráfaga por carga. Cada ráfaga seguida suma Deuda: más saltos y un 12% más de daño por carga, pero cada salto te hiere. Sin enemigos cerca, das una zancada larga.', ['ataque', 'melee', 'movimiento'], { k: 'flicker', el: 'p', eff: 0.8, spd: 1.55, cost: 10, r: 1.6, range: 11, num: 5, hop: .22, pau: .9, fo: .08, dk: .0028, zc: 1.5, ic: 'flicker' }),
  S('salto', 'Salto del Verdugo', 'Saltas y aplastas donde caes. Aturde un 50% más.', ['ataque', 'melee', 'área', 'movimiento'], { k: 'leap', el: 'p', eff: 2.4, spd: .9, cost: 9, cd: 2.4, r: 2.6, range: 9, ic: 'leap' }),
  S('arpon', 'Jabalina', 'Lanzas una jabalina que perfora.', ['ataque', 'proyectil', 'escopeta'], { k: 'proj', el: 'p', eff: 1.05, spd: 1, cost: 4, proj: 1, pierce: 2, ps: 24, pr: .45, range: 17, mdl: 'harpoon', ic: 'harpoon' }),
  S('abanico', 'Abanico de Espinas', 'Disparas un abanico de espinas a corta distancia. De cerca entran varias en el mismo enemigo, pero cada una que se suma hace el 60% del daño de la anterior.', ['ataque', 'proyectil', 'escopeta'], { k: 'proj', el: 'p', eff: 1.15, spd: 1.05, cost: 7, proj: 6, spread: .95, ps: 21, pr: .35, range: 10, mdl: 'spine', ic: 'fan' }),
  S('andanada', 'Andanada', 'Una lluvia de jabalinas cae sobre la zona. Cada una hiere solo donde se clava, siempre con todo su daño. Caen más juntas en el centro.', ['ataque', 'proyectil', 'área'], { k: 'rain', el: 'p', eff: 0.8, spd: .85, cost: 12, r: 3.6, pr: .6, num: 11, range: 14, ic: 'rain' }),
  S('sentencia', 'Sentencia', 'Lanzas una jabalina consagrada. Al clavarse se abren dos alas de luz y sus plumas salen como lanzas, cada una hacia un enemigo distinto. Los proyectiles de más, la perforación, los encadenamientos y el retorno se aplican a esas lanzas.', ['ataque', 'proyectil', 'escopeta'], { k: 'sent', el: 'l', eff: 1.8, spd: .95, cost: 10, proj: 6, ps: 23, pr: .45, range: 15, fr: .6, fra: 8.5, mdl: 'sentencia', ic: 'sent' }),
  S('boya', 'Cepo de Pólvora', 'Dejas un cepo cargado que estalla al acercarse un enemigo. Hasta 5.', ['ataque', 'área', 'trampa'], { k: 'mine', el: 'f', eff: 2.0, spd: 1.35, cost: 9, r: 3.3, range: 9, max: 5, ic: 'mine' }),
  S('haz', 'Latigazo de Luz', 'Un rayo que salta entre enemigos.', ['hechizo', 'encadena'], { k: 'chain', el: "l", eff: 2.5, spd: 1.05, cost: 6, chain: 3, range: 12, ic: 'arc' }),
  S('bengala', 'Bola de Brasas', 'Un proyectil de fuego que estalla.', ['hechizo', 'proyectil', 'área', 'escopeta'], { k: 'proj', el: 'f', eff: 1.0, spd: .95, cost: 7, proj: 1, ps: 17, pr: .5, range: 15, boom: 2.5, burn: 25, mdl: 'fire', ic: 'fire' }),
  S('nova', 'Nova Gélida', 'Una onda de hielo a tu alrededor. Congela con facilidad.', ['hechizo', 'área'], { k: 'nova', el: 'c', eff: 1.65, spd: .95, cost: 9, r: 4.1, ic: 'nova' }),
  S('orbe', 'Orbe de Tormenta', 'Un orbe lento que descarga sobre todo lo que tiene cerca.', ['hechizo', 'proyectil', 'área', 'escopeta'], { k: 'orb', el: 'l', eff: 0.34, spd: .8, cost: 13, proj: 1, ps: 4.5, r: 4.2, dur: 3.4, tick: .28, range: 16, ic: 'orb' }),
  S('pararrayos', 'Pararrayos', 'Llamas a un relámpago que no se apaga. Durante 6 s caza solo: atraviesa a un enemigo, se quiebra y va a por el siguiente. Hasta 3 a la vez; los encadenamientos saltan desde cada enemigo que atraviesa.', ['hechizo', 'proyectil', 'escopeta'], { k: 'caza', el: 'l', eff: .46, spd: .95, cost: 13, proj: 1, ps: 15, pr: .5, dur: 6, max: 3, range: 11, mdl: 'rayo', ic: 'rod' }),
  S('tinta', 'Brea Viva', 'Un charco de brea corrosiva que crece. Daño prolongado; no hace críticos.', ['hechizo', 'área', 'prolongado'], { k: 'pool', el: 'p', eff: 1.45, spd: 1.1, cost: 10, r: 2.9, dur: 4.2, range: 11, max: 3, ic: 'ink' }),
  S('cardumen', 'Bandada', 'Invocas cuervos espectrales que cazan por ti.', ['hechizo', 'invocación'], { k: 'summon', el: 'c', eff: 0.42, spd: 1.2, cost: 12, num: 2, max: 6, ic: 'fish' }),
  S('vigia', 'Espantajo', 'Clavas un espantapájaros que dispara espinas solo.', ['ataque', 'proyectil', 'invocación', 'escopeta'], { k: 'turret', el: 'p', eff: 0.78, spd: 1.2, cost: 11, max: 2, dur: 14, range: 12, ic: 'turret' }),
  S('bramido', 'Bramido', 'Un grito que da 2 de Ímpetu y un 25% más de daño durante 5 s.', ['grito', 'área'], { k: 'cry', el: 'p', eff: 0, spd: 1.8, cost: 10, cd: 8, r: 7, ic: 'cry' }),
];
export const SK = Object.fromEntries(SKILLS.map(s => [s.id, s]));

// ---------- apoyos ---------- req: etiqueta necesaria; more: multiplicador; cost: multiplicador de coste
const G = (id, n, d, o) => ({ id, n, d, ...o });
export const SUPS = [
  G('multi', 'Múltiple', '+2 proyectiles, 24% menos de daño. En habilidades de escopeta, los que dan al mismo enemigo hacen cada uno el 60% del daño del anterior', { req: ['proyectil'], more: .76, cost: 1.35, m: { projN: 2 } }),
  G('perfora', 'Perforación', '+3 de perforación, 12% más de daño', { req: ['proyectil'], more: 1.12, cost: 1.15, m: { pierce: 3 } }),
  G('cadena', 'Encadenar', '+2 encadenamientos, 15% menos de daño', { req: ['proyectil', 'encadena'], more: .85, cost: 1.25, m: { chain: 2 } }),
  G('eco', 'Eco', 'La habilidad se repite una vez gratis con el 45% del daño', { req: ['ataque', 'hechizo'], no: ['canal', 'invocación'], cost: 1.35, m: { echo: 1 } }),
  G('fuego', 'Fuego Añadido', 'Añade el 24% del daño como fuego; 12% de quemar', { cost: 1.2, gain: ['f', .24], m: { burnCh: 12 } }),
  G('frio', 'Frío Añadido', 'Añade el 24% del daño como frío', { cost: 1.2, gain: ['c', .24] }),
  G('rayo', 'Rayo Añadido', 'Añade el 24% del daño como rayo; 15% de electrizar', { cost: 1.2, gain: ['l', .24], m: { shockCh: 15 } }),
  G('brutal', 'Brutalidad', '30% más de daño físico, pero no hace daño elemental', { cost: 1.25, brutal: 1.3 }),
  G('critico', 'Punto Débil', '+4% de crítico base y +25% de multiplicador', { cost: 1.2, m: { critFlat: 4, critMulti: 25 } }),
  G('area', 'Amplitud', '32% más de área', { req: ['área'], cost: 1.2, m: { areaR: 32 } }),
  G('conc', 'Concentrado', '25% más de daño, 28% menos de área', { req: ['área'], more: 1.25, cost: 1.25, m: { areaR: -28 } }),
  G('veloz', 'Celeridad', '22% de velocidad de acción', { cost: 1.15, m: { speedP: 22 } }),
  G('sangui', 'Sanguijuela', 'Robas un 2,5% del daño y +5 de vida por golpe', { cost: 1.1, m: { leech: 2.5, lifeOnHit: 5 } }),
  G('pacto', 'Pacto de Sangre', '20% más de daño; cuesta vida en lugar de voluntad', { more: 1.2, cost: 1, m: { lifeCost: 1 } }),
  G('ejec', 'Ejecución', 'Remata por debajo del 12% de vida, 12% más de daño', { more: 1.12, cost: 1.15, m: { cull: 12 } }),
  G('espuma', 'Embestida', '16% de ganar Ímpetu al golpear', { req: ['ataque', 'hechizo'], cost: 1.15, m: { foamHit: 16 } }),
  G('segundo', 'Segundo Aliento', '45% de recuperación de enfriamiento y 10% más de daño', { more: 1.1, cost: 1, m: { cdr: 45 } }),
  G('banco', 'Cortejo Mayor', '+2 invocaciones, 10% menos de daño', { req: ['invocación'], more: .9, cost: 1.3, m: { summonN: 2 } }),
  G('corros', 'Corrosión', '30% más de daño prolongado y de dolencias, 10% menos de golpe', { cost: 1.2, dotMore: 1.3, hitMore: .9 }),
  G('cadaver', 'Cadáver Explosivo', 'Los que mueren por esta habilidad estallan por el 9% de su vida', { cost: 1.25, m: { corpse: 9 } }),
  G('gatillo', 'Reflejo', 'Además de a mano, se lanza sola cuando otra habilidad hace un crítico (cada 0,5 s). 30% menos de daño', { req: ['hechizo', 'ataque'], no: ['canal', 'invocación', 'movimiento'], more: .7, cost: 1, m: { trigger: 1 } }),
];
export const SU = Object.fromEntries(SUPS.map(s => [s.id, s]));
export const supOk = (sk, su) => (!su.req || su.req.some(t => sk.tags.includes(t))) && !(su.no && su.no.some(t => sk.tags.includes(t))) && !(su.id === 'brutal' && sk.el !== 'p') && sk.k !== 'cry';

// ---------- clases y juramentos ----------
export const CLASSES = {
  rompe: { n: 'Verdugo', sub: 'Fuerza bruta y acero', d: 'Cortó cabezas para el rey hasta que vio su propio nombre en la lista. Aguanta, aplasta y no suelta.', col: '#e07a4a', start: 0, m: { life: 45, armor: 35, meleeP: 10, dmgRed: 6 }, kit: ['weapon_anchor0', 'body_plate0', 'boots_plate0'], sk: ['tajo', 'salto'], sup: ['area'],
    asc: [{ id: 'ancla', n: 'Juramento del Cadalso', d: 'Inamovible. Castiga a quien se acerca.', nodes: [['Pies de plomo', '15% menos de daño recibido', { dmgRed: 15 }], ['Réplica', 'Tus golpes de área tienen un 25% de repetirse', { }, 'aftershock'], ['Doble plancha', '40% de armadura aumentada; tu armadura mitiga la mitad del daño elemental', { armorP: 40 }, 'armorEle'], ['Al pie del cadalso', 'Haces un 20% más de daño a enemigos a menos de 4 m', {}, 'nearMore']] },
      { id: 'sangre', n: 'Juramento de la Sangre', d: 'Vive al borde. Más fuerte cuanto más herido.', nodes: [['Hambre', 'Robas un 2% del daño', { leech: 2 }], ['Vértigo', '+2 a la Deuda máxima; 35% menos de daño por Deuda', { presMax: 2, presRed: 35 }], ['Herida abierta', 'Haces hasta un 40% más de daño según la vida que te falte', {}, 'lowLife'], ['Festín', 'Matar da 20% de velocidad de acción 4 s y 15% de Ímpetu', { foamKill: 15 }, 'feast']] }] },
  arpon: { n: 'Montera', sub: 'Puntería y velocidad', d: 'Batía los montes del rey. Ahora sigue un rastro que no deja huellas: el de los Recaudadores.', col: '#4fc4b0', start: 2, m: { evasion: 25, speedP: 5, projP: 10 }, kit: ['weapon_harpoon0', 'body_scale0', 'boots_scale0'], sk: ['arpon', 'boya'], sup: ['perfora'],
    asc: [{ id: 'ballenera', n: 'Juramento de la Batida', d: 'Una jabalina, una presa.', nodes: [['Presa mayor', '20% más de daño a jefes y élites', {}, 'bossMore'], ['Punta larga', '+2 de perforación; 40% de daño de proyectil', { pierce: 2, projP: 40 }], ['Sangrar al coloso', '40% de sangrado; las dolencias hacen un 50% más de daño', { bleedCh: 40, ailP: 50 }], ['Tiro perfecto', 'El primer golpe a cada enemigo es crítico', {}, 'firstCrit']] },
      { id: 'tramontana', n: 'Juramento de Tramontana', d: 'El viento no se puede golpear.', nodes: [['Acoso', '10% de Ímpetu al hacer crítico, +1 máximo', { foamCrit: 10, foamMax: 1 }], ['Racha', '3% de velocidad de acción por carga de Ímpetu', {}, 'foamSpeed'], ['Estela', '+1 esquiva acumulada; 15% de movimiento', { moveP: 15 }, 'dash2'], ['Ojo del viento', '40% de evasión aumentada; esquivar un golpe da 1 de Ímpetu', { evasionP: 40 }, 'evadeFoam']] }] },
  farera: { n: 'Bruja del Candil', sub: 'Luz, tormenta y ánimas', d: 'Guarda en su candil la única luz que nadie ha podido embargar. Las ánimas la siguen.', col: '#9a8cf0', start: 4, m: { shield: 15, breath: 20, spellP: 10 }, kit: ['weapon_lantern0', 'body_veil0', 'boots_veil0'], sk: ['haz', 'nova'], sup: ['rayo'],
    asc: [{ id: 'lampara', n: 'Juramento de la Llama', d: 'Desborda de luz hasta romperse.', nodes: [['Desborde', '40% de daño elemental aumentado', { eleP: 40 }], ['Prisma', 'Tus golpes ignoran 20% de resistencia', {}, 'pen'], ['Sobrecarga', 'Con más del 70% de voluntad haces un 28% más de daño', {}, 'fullBreath'], ['Foco', '+2 al nivel de tus habilidades', { skillLv: 2 }]] },
      { id: 'coro', n: 'Juramento del Coro', d: 'Los muertos cantan con ella.', nodes: [['Voces', '+2 invocaciones; 40% de daño de invocaciones', { summonN: 2, summonP: 40 }], ['Canto fúnebre', '45% de daño prolongado; +1 charco de Brea Viva', { dotP: 45 }, 'pool2'], ['Relevo', '20% del daño que recibes lo sufren tus invocaciones', {}, 'minionShare'], ['Coro final', 'Tus invocaciones te dan un 5% más de daño cada una (máx. 40%)', {}, 'choir']] }] },
};

// ---------- árbol común ----------
const SEC = [
  { c: '#e07a4a', t: [{ life: 12 }, { meleeP: 8 }], cl: [
    ['Osamenta', { life: 10 }, { lifeP: 4 }, { lifeP: 8, life: 20 }], ['Plancha', { armorP: 12 }, { armor: 12 }, { armorP: 25, dmgRed: 4 }], ['Mazazo', { meleeP: 10 }, { physP: 10 }, { meleeP: 25, areaR: 10 }], ['Sangre espesa', { lifeRegen: .3 }, { life: 10 }, { lifeRegen: 1.2, potP: 20 }]],
    ks: [['Casco de Hierro', 'Tu armadura también mitiga daño elemental. No tienes evasión', {}, 'armorEle', 'noEva'], ['Sangre por Voluntad', 'Tus habilidades cuestan vida y no voluntad. 20% más de daño', {}, 'bloodMagic']] },
  { c: '#d9a441', t: [{ speedP: 2, life: 5 }, { attackP: 8 }], cl: [
    ['Embestida', { foamKill: 4 }, { attackP: 9 }, { foamCrit: 7, foamMax: 1 }], ['Aplazamiento', { presRed: 8 }, { life: 9 }, { presMax: 1, presRed: 15 }], ['Ritmo de galera', { speedP: 3 }, { attackP: 8 }, { speedP: 8, attackP: 15 }], ['Sanguijuela', { leech: .3 }, { lifeOnHit: 2 }, { leech: 1.2, lifeOnHit: 4 }]],
    ks: [['Deudor Crónico', '+4 a la Deuda máxima. Cada carga hiere un 60% más', { presMax: 4 }, 'deepSick'], ['Ímpetu Rabioso', 'Ganas 1 de Ímpetu por segundo cerca de enemigos. 15% menos de vida', {}, 'rabidFoam']] },
  { c: '#5fc48a', t: [{ evasion: 12 }, { projP: 8 }], cl: [
    ['Ojo de halcón', { critP: 12 }, { projP: 8 }, { critP: 30, critMulti: 15 }], ['Escurridizo', { evasionP: 12 }, { evasion: 10 }, { evasionP: 25, moveP: 5 }], ['Punta de hueso', { projP: 10 }, { addPhys: 2 }, { projP: 24, pierce: 1 }], ['Contracorriente', { moveP: 2 }, { dashCd: 10 }, { moveP: 7, dashCd: 25 }]],
    ks: [['Punta Fantasma', 'Tus proyectiles regresan a ti. Hacen un 18% menos de daño', {}, 'returning'], ['Pulso Firme', 'Tu probabilidad de crítico se duplica. Tu multiplicador baja 40', { critMulti: -40 }, 'critX2']] },
  { c: '#4fc4d9', t: [{ eleP: 7 }, { breath: 8 }], cl: [
    ['Corriente', { lightP: 11 }, { shockCh: 4 }, { lightP: 26, shockCh: 15 }], ['Témpano', { coldP: 11 }, { chillP: 10 }, { coldP: 26, chillP: 30 }], ['Pólvora prensada', { areaP: 10 }, { cdr: 4 }, { areaP: 24, cdr: 10 }], ['Entereza', { breath: 9 }, { breathRegenP: 10 }, { breathP: 15, breathRegenP: 30 }]],
    ks: [['Corriente Cruzada', 'Los aumentos a un elemento se aplican a todos. No haces daño físico', {}, 'crossEle'], ['Reflejo Afilado', 'Esquivar da un 35% más de daño durante 3 s. Tu esquiva tarda un 25% más', { dashCd: -25 }, 'saltReflex']] },
  { c: '#9a8cf0', t: [{ spellP: 8 }, { shield: 5 }], cl: [
    ['Amparado', { shieldP: 12 }, { shield: 6 }, { shieldP: 26, shield: 14 }], ['Luz larga', { spellP: 10 }, { breath: 7 }, { spellP: 26, critP: 20 }], ['Prisa del rayo', { speedP: 3 }, { spellP: 8 }, { speedP: 8, spellP: 14 }], ['Fogonazo', { fireP: 11 }, { burnCh: 4 }, { fireP: 26, burnCh: 15 }]],
    ks: [['Amparo Vivo', 'Tu vida máxima es 1. Tu amparo se multiplica por 2,1 y suma la mitad de la vida perdida', {}, 'pearlBody'], ['Voz del Candil', 'Tus hechizos hacen un 25% más de daño y cuestan el doble', {}, 'loudVoice']] },
  { c: '#c878b8', t: [{ summonP: 9 }, { dotP: 8 }], cl: [
    ['Pastor', { summonP: 12 }, { life: 8 }, { summonP: 26, summonN: 1 }], ['Podredumbre', { dotP: 11 }, { areaR: 3 }, { dotP: 26, ailP: 15 }], ['Erizado', { thorns: 10 }, { armor: 10 }, { thorns: 35, armorP: 15 }], ['Pies de plomo', { dmgRed: 1 }, { life: 9 }, { dmgRed: 5, resAll: 6 }]],
    ks: [['Capitana de Ánimas', 'Tus invocaciones hacen un 40% más de daño. Tú haces un 40% menos', {}, 'captain'], ['Calma Tensa', 'Quieto más de 0,4 s: 35% más de daño y 20% menos recibido. En movimiento, 10% menos de daño', {}, 'calm']] },
];
export const TREE = (() => {
  const N = [], P = (a, r) => [Math.sin(a) * r, -Math.cos(a) * r], add = o => (o.i = N.length, o.l = [], N.push(o), o), link = (a, b) => { a.l.push(b.i); b.l.push(a.i); };
  const inner = [], mid = [], out = [];
  SEC.forEach((s, i) => {
    const a = i * Math.PI / 3, q = (da, r, o) => { const [x, y] = P(a + da, r); return add({ x, y, c: s.c, s: i, ...o }); }, tr = j => ({ n: 'Rumbo', m: s.t[j % 2], k: 0 });
    const st = q(0, 95, { n: Object.values(CLASSES).find(c => c.start === i)?.n || 'Paso', m: s.t[0], k: Object.values(CLASSES).some(c => c.start === i) ? 9 : 0 }); inner[i] = st;
    const a1 = q(0, 165, tr(0)), a2 = q(0, 235, tr(1)), a3 = q(0, 320, tr(0)), a4 = q(0, 400, tr(1)); link(st, a1); link(a1, a2); link(a2, a3); link(a3, a4); mid[i] = a2; out[i] = a4;
    const cluster = (from, da, r, c) => { const b = [q(da * .62, r - 34, { n: c[0], m: c[1], k: 0 }), q(da, r - 44, { n: c[0], m: c[2], k: 0 }), q(da * 1.04, r + 16, { n: c[0], m: c[1], k: 0 }), q(da * .74, r + 26, { n: c[0], m: c[3], k: 1 })]; link(from, b[0]); link(b[0], b[1]); link(b[1], b[2]); link(b[2], b[3]); link(b[0], b[3]); };
    cluster(a2, -.36, 262, s.cl[0]); cluster(a2, .36, 262, s.cl[1]); cluster(a4, -.30, 415, s.cl[2]); cluster(a4, .30, 415, s.cl[3]);
    const e = q(0, 465, tr(1)); link(a4, e);
    [-1, 1].forEach((g, j) => { const ks = s.ks[j], z = q(g * .13, 520, { n: ks[0], d: ks[1], m: ks[2], f: ks.slice(3), k: 2 }); link(e, z); });
  });
  for (let i = 0; i < 6; i++) { const j = (i + 1) % 6, a = (i + .5) * Math.PI / 3, mk = (r, o) => { const [x, y] = P(a, r); return add({ x, y, c: '#b9a98a', s: i, k: 0, n: 'Vereda', ...o }); };
    const b = mk(95, { m: { life: 8, breath: 5 } }); link(inner[i], b); link(b, inner[j]); const o1 = mk(345, { m: { life: 10, resAll: 3 } }); link(out[i], o1); link(o1, out[j]); }
  return N;
})();

// ---------- enemigos ----------
export const MOBS = {
  ahogado: { n: 'Colgado', hp: 1, dmg: 1, spd: 3.1, r: .5, range: 1.7, atk: 1.9, wind: .62, k: 'melee', el: 'p', xp: 1 },
  arponero: { n: 'Labriego sin Alma', hp: .8, dmg: .85, spd: 2.7, r: .5, range: 9, atk: 2.8, wind: .75, k: 'shoot', el: 'p', ps: 13, xp: 1.1 },
  cangrejo: { n: 'Cangrejo Acorazado', hp: 1.9, dmg: 1.25, spd: 2.5, r: .75, range: 1.9, atk: 2.2, wind: .7, k: 'melee', el: 'p', arm: .3, xp: 1.5 },
  medusa: { n: 'Ánima en Pena', hp: .7, dmg: .8, spd: 2, r: .5, range: 8, atk: 2.6, wind: .7, k: 'shoot', el: 'l', ps: 8, n3: 3, fly: 1, xp: 1.1 },
  morena: { n: 'Víbora de Surco', hp: .65, dmg: 1.05, spd: 5, r: .45, range: 5.5, atk: 2.4, wind: .5, k: 'charge', el: 'p', xp: 1 },
  erizo: { n: 'Zarza Reventona', hp: .55, dmg: 1.9, spd: 3.9, r: .5, range: 1.7, atk: 9, wind: .65, k: 'explode', el: 'f', xp: .9 },
  coralino: { n: 'Gólem de Túmulo', hp: 4.2, dmg: 2, spd: 1.9, r: 1, range: 2.6, atk: 3, wind: 1, k: 'slam', el: 'p', arm: .2, xp: 3.2 },
  rapero: { n: 'Escribano', hp: 1.1, dmg: 1.2, spd: 2.3, r: .55, range: 9.5, atk: 3.2, wind: .9, k: 'cast', el: 'c', xp: 1.6 },
  marmol: { n: 'Centinela de Mármol', hp: 1.15, dmg: 1.15, spd: 3, r: .5, range: 1.9, atk: 2, wind: .66, k: 'melee', el: 'p', arm: .2, xp: 1.3 },
  lancera: { n: 'Lancera de Mármol', hp: .9, dmg: .95, spd: 2.8, r: .5, range: 9, atk: 2.8, wind: .75, k: 'shoot', el: 'p', ps: 14, xp: 1.1 },
  polilla: { n: 'Polilla de Pétalos', hp: .5, dmg: .7, spd: 3.3, r: .45, range: 7, atk: 2.6, wind: .6, k: 'shoot', el: 'l', ps: 9, fly: 1, xp: .9 },
  coloso: { n: 'Coloso Florido', hp: 3.6, dmg: 2, spd: 1.8, r: 1, range: 2.6, atk: 3, wind: 1, k: 'slam', el: 'p', arm: .25, xp: 3.2 },
  errante: { n: 'Errante del Vacío', hp: 1.1, dmg: 1.2, spd: 2.5, r: .55, range: 9.5, atk: 3, wind: .85, k: 'cast', el: 'l', xp: 1.6 },
  prisma: { n: 'Prisma Vivo', hp: .7, dmg: 1.1, spd: 4.6, r: .45, range: 5.5, atk: 2.4, wind: .5, k: 'charge', el: 'c', fly: 1, xp: 1 },
  geodo: { n: 'Gólem Geoda', hp: 4, dmg: 2, spd: 2, r: 1, range: 2.6, atk: 2.9, wind: .95, k: 'slam', el: 'l', arm: .2, xp: 3.2 },
  encerado: { n: 'Encerado', hp: 1.45, dmg: 1.1, spd: 2.5, r: .52, range: 1.7, atk: 2.2, wind: .7, k: 'melee', el: 'f', arm: .15, xp: 1.4 },
  salado: { n: 'Salado', hp: 1.5, dmg: 1.15, spd: 1.75, r: .52, range: 1.75, atk: 2.4, wind: .74, k: 'melee', el: 'p', arm: .3, xp: 1.6 },
  salado_: { n: 'Salado', hp: 1.5, dmg: 1.15, spd: 3.8, r: .52, range: 1.75, atk: 1.35, wind: .46, k: 'melee', el: 'p', xp: 1.6 },
  estibador: { n: 'Estibador', hp: 1.35, dmg: 1.05, spd: 2.7, r: .56, range: 8.5, atk: 3.6, wind: .85, k: 'shoot', gar: 1, el: 'p', ps: 15, xp: 1.5 },
  pujador: { n: 'Pujador', hp: 1.15, dmg: 1, spd: 3.2, r: .5, range: 1.75, atk: 1.9, wind: .6, k: 'melee', el: 'p', xp: 1.3 },
  esquilador: { n: 'Esquilador', hp: 1.55, dmg: 1.5, spd: 2.6, r: .56, range: 2.25, atk: 2.9, wind: .92, k: 'melee', el: 'p', xp: 1.6 },
  carnero: { n: 'Carnero de Nube', hp: 1.7, dmg: 1.3, spd: 3.1, r: .68, range: 6.6, atk: 3.4, wind: .95, k: 'charge', el: 'p', xp: 1.5 },
  sombra: { n: 'Sombra sin Dueño', hp: .85, dmg: 1.15, spd: 3.2, r: .48, range: 6.5, atk: 2.9, wind: .85, k: 'cast', el: 'p', xp: 1.3 },
  hermana: { n: 'Hermana Embargada', hp: 1.15, dmg: .95, spd: 2.2, r: .5, range: 8.5, atk: 3.4, wind: .8, k: 'shoot', el: 'f', ps: 7.5, xp: 1.7 },
  sombra_rompe: { n: 'Tu sombra', hp: 1.6, dmg: 1.15, spd: 3.9, r: .52, range: 2.3, atk: 1.7, wind: .62, k: 'melee', el: 'p', xp: 2 },
  sombra_arpon: { n: 'Tu sombra', hp: 1.6, dmg: 1.05, spd: 3.5, r: .5, range: 9, atk: 1.9, wind: .6, k: 'shoot', ps: 13, el: 'p', xp: 2 },
  sombra_farera: { n: 'Tu sombra', hp: 1.6, dmg: 1.1, spd: 3.4, r: .5, range: 9, atk: 2.1, wind: .7, k: 'cast', el: 'p', xp: 2 },
  delator: { n: 'Evaristo', hp: 1.4, dmg: 1.05, spd: 3.5, r: .5, range: 1.8, atk: 1.7, wind: .56, k: 'melee', el: 'p', xp: 1.6 },
  calcinado: { n: 'Calcinado', hp: 1.05, dmg: 1.1, spd: 3.5, r: .5, range: 1.7, atk: 1.8, wind: .58, k: 'melee', el: 'f', xp: 1.1 },
  ascuero: { n: 'Rezador de Ascuas', hp: 1.05, dmg: 1.25, spd: 2.3, r: .55, range: 9.5, atk: 3.1, wind: .9, k: 'cast', el: 'f', xp: 1.6 },
  basalto: { n: 'Gólem de Basalto', hp: 4.6, dmg: 2.1, spd: 1.8, r: 1, range: 2.6, atk: 3.1, wind: 1, k: 'slam', el: 'f', arm: .3, xp: 3.4 },
};
export const RMODS = {
  rapido: { n: 'Veloz', c: '#ffe45e' }, blindado: { n: 'Acorazado', c: '#b8b8b8' }, helado: { n: 'Gélido', c: '#7fd8ff' }, tormentoso: { n: 'Tormentoso', c: '#fff27a' }, volatil: { n: 'Volátil', c: '#ff8a3c' }, regen: { n: 'Regenerador', c: '#7dff9a' }, capitan: { n: 'Capitán', c: '#ffcf5a' }, vampiro: { n: 'Vampírico', c: '#ff5577' },
};
export const BOSSES = {
  almirante: { n: 'El Alguacil', t: 'Trae la orden. Y la soga', hp: 60, dmg: 1.9, spd: 2.6, r: 1.3, el: 'p', scale: 1, pat: ['cleave', 'lure', 'charge', 'rain', 'adds'], add: 'ahogado', drop: 'escarcha' },
  cangreja: { n: 'Reina Cangreja', t: 'Lleva puesta la corona de alguien', hp: 66, dmg: 2, spd: 2.4, r: 2, el: 'p', pat: ['cleave', 'slam', 'ring', 'burrow'], add: 'cangrejo' },
  serafin: { n: 'El Serafín Remendado', t: 'Nadie le dijo que podía dejar de guardar', hp: 62, dmg: 1.95, spd: 2.7, r: 1.4, el: 'f', pat: ['cleave', 'cross', 'charge', 'ring', 'adds'], add: 'marmol' },
  rape: { n: 'El Acreedor', t: 'Todo lo que tienes ya era suyo', hp: 62, dmg: 2.1, spd: 2.2, r: 1.9, el: 'c', pat: ['lure', 'barrage', 'cross', 'rain'], add: 'rapero' },
  leviatan: { n: 'Leviatán', t: 'Lo que los reyes debían', hp: 82, dmg: 2.4, spd: 3.2, r: 2.2, el: 'l', pat: ['sweep', 'burrow', 'ring', 'cross', 'rain'], add: 'morena' },
};

// ---------- biomas y campaña ----------
export const BIOMES = {
  paramo: { n: 'El Páramo', mobs: ['ahogado', 'morena', 'erizo'], vest: 'coral', adj: { pack: 14 }, ad: '14% más de enemigos en las fincas vecinas' },
  barbecho: { n: 'Los Barbechos', mobs: ['arponero', 'ahogado', 'erizo', 'morena'], vest: 'brasa', adj: { quant: 10 }, ad: '10% más de objetos en las fincas vecinas' },
  camposanto: { n: 'El Camposanto', mobs: ['ahogado', 'medusa', 'rapero', 'coralino'], vest: 'abisal', adj: { elite: 20 }, ad: '20% más de élites en las fincas vecinas' },
  portazgo: { n: 'El Portazgo', mobs: ['arponero', 'ahogado', 'coralino', 'ahogado', 'arponero'], vest: 'escarcha', adj: { salt: 18 }, ad: '18% más de lacres en las fincas vecinas' },
  aldea: { n: 'Aldea Precintada', mobs: ['ahogado', 'rapero', 'erizo', 'ahogado', 'arponero'], vest: 'nacar', adj: { quant: 10 }, ad: '10% más de objetos en las fincas vecinas' },
  cereria: { n: 'La Cerería', mobs: ['encerado', 'medusa', 'erizo', 'encerado', 'ahogado'], vest: 'brasa', adj: { rarity: 12 }, ad: '12% más de rareza en las fincas vecinas' },
  cala: { n: 'Cala Dorada', mobs: ['ahogado', 'cangrejo', 'erizo'], vest: 'nacar', adj: { quant: 10 }, ad: '10% más de objetos en las fincas vecinas' },
  lonja: { n: 'La Lonja', mobs: ['pujador', 'estibador', 'ahogado', 'cangrejo'], vest: 'dorado', adj: { quant: 10 }, ad: '10% más de objetos en las fincas vecinas' },
  faro: { n: 'El Faro', mobs: ['estibador', 'cangrejo', 'medusa', 'ahogado'], vest: 'tormenta', adj: { elite: 20 }, ad: '20% más de élites en las fincas vecinas' },
  almacen: { n: 'El Almacén de Agosto', mobs: ['salado', 'medusa', 'morena', 'salado'], vest: 'brasa', adj: { rarity: 12 }, ad: '12% más de rareza en las fincas vecinas' },
  jardin: { n: 'Jardines Colgantes', mobs: ['marmol', 'lancera', 'polilla', 'coloso'], vest: 'dorado', adj: { rarity: 12 }, ad: '12% más de rareza en las fincas vecinas' },
  reloj: { n: 'El Reloj de Sol', mobs: ['sombra', 'hermana', 'marmol', 'lancera'], vest: 'abisal', adj: { rar: 12 }, ad: '12% más de rareza en las fincas vecinas' },
  esquila: { n: 'La Esquila', mobs: ['esquilador', 'carnero', 'marmol', 'lancera'], vest: 'nacar', adj: { quant: 10 }, ad: '10% más de objetos en las fincas vecinas' },
  cosmos: { n: 'El Firmamento', mobs: ['errante', 'prisma', 'medusa', 'geodo'], vest: 'tormenta', adj: { vest: 25 }, ad: '25% más de vestigios en las fincas vecinas' },
  ceniza: { n: 'Los Hornos', mobs: ['calcinado', 'ascuero', 'erizo', 'basalto'], vest: 'brasa', adj: { pack: 14 }, ad: '14% más de enemigos en las fincas vecinas' },
  playa: { n: 'Tierra Franca', mobs: ['ahogado', 'erizo', 'cangrejo'], vest: 'coral', adj: { pack: 10 }, ad: '10% más de enemigos en las fincas vecinas' },
  pecios: { n: 'Cementerio de Quillas', mobs: ['ahogado', 'estibador', 'morena', 'erizo'], vest: 'brasa', adj: { pack: 14 }, ad: '14% más de enemigos en las fincas vecinas' },
  coral: { n: 'Zarzal Rojo', mobs: ['medusa', 'coralino', 'cangrejo', 'erizo'], vest: 'coral', adj: { rarity: 12 }, ad: '12% más de rareza en las fincas vecinas' },
  salinas: { n: 'La Salina', mobs: ['cangrejo', 'salado', 'medusa', 'morena'], vest: 'escarcha', adj: { salt: 18 }, ad: '18% más de lacres en las fincas vecinas' },
  costillar: { n: 'Osario de Gigantes', mobs: ['ahogado', 'rapero', 'coralino', 'morena'], vest: 'dorado', adj: { elite: 20 }, ad: '20% más de élites en las fincas vecinas' },
  fosa: { n: 'Las Bóvedas', mobs: ['rapero', 'medusa', 'morena', 'coralino'], vest: 'abisal', adj: { vest: 25 }, ad: '25% más de vestigios en las fincas vecinas' },
};

// ---------- endgame: contratos y catastro ----------
export const SMODS = [
  { id: 'hp', n: 'Cuerpos curtidos', d: 'Enemigos con {v}% más de vida', v: [25, 55], q: 9 }, { id: 'dmg', n: 'Mano dura', d: 'Enemigos con {v}% más de daño', v: [15, 35], q: 11 }, { id: 'spd', n: 'Plazo corto', d: 'Enemigos un {v}% más rápidos', v: [15, 30], q: 9 },
  { id: 'proj', n: 'Enjambre', d: 'Los enemigos disparan 2 proyectiles más', v: [2, 2], q: 9 }, { id: 'crit', n: 'Fauces', d: 'Enemigos con {v}% de golpe crítico', v: [15, 25], q: 9 }, { id: 'res', n: 'Pellejo grueso', d: 'Enemigos con +{v}% de resistencias', v: [15, 30], q: 9 },
  { id: 'pack', n: 'Cobro en masa', d: '{v}% más de enemigos', v: [30, 60], q: 3 }, { id: 'dup', n: 'Doble cobro', d: 'Un {v}% de los grupos llega con otro grupo detrás', v: [30, 55], q: 5 }, { id: 'elite', n: 'Alguaciles', d: '{v}% más de élites', v: [40, 80], q: 3 }, { id: 'noreg', n: 'Ayuno', d: 'Regeneras un {v}% menos', v: [40, 70], q: 12 }, { id: 'boom', n: 'Vientre hinchado', d: 'Los enemigos estallan al morir', v: [1, 1], q: 12 },
];
// privilegios: mejoras permanentes del Catastro; se eligen a la vista y no se pierden (max: rangos)
export const STARS = [
  { id: 'banco', n: 'Llamamiento', d: '+20% de enemigos en tus contratos', m: { mapPack: 20 }, max: 5 }, { id: 'fortuna', n: 'Parte del botín', d: '+12% de rareza y cantidad', m: { rarity: 12, quant: 12 }, max: 5 }, { id: 'arpon', n: 'Licencia de armas', d: '+16% de daño', m: { dmgP: 16 }, max: 5 },
  { id: 'quilla', n: 'Fuero', d: '+6% de vida y 4% menos de daño recibido', m: { lifeP: 6, dmgRed: 4 }, max: 4 }, { id: 'ancla', n: 'Salvoconducto', d: '+5 a todas las resistencias y +1% máximas', m: { resAll: 5, resMax: 1 }, max: 3 }, { id: 'faro', n: 'Maestría', d: '+1 al nivel de tus habilidades', m: { skillLv: 1 }, max: 3 }, { id: 'espuma', n: 'Aval', d: '+1 al Ímpetu y a la Deuda máximos', m: { foamMax: 1, presMax: 1 }, max: 2 },
];
export const SALTS = {
  carnada: { n: 'Cláusula de sangre', d: 'Solo en contratos: 15% más de enemigos. Hasta 6 veces en el mismo', w: 13, c: '#b5483c' }, gris: { n: 'Lacre gris', d: 'Convierte un objeto normal en mágico', w: 40, c: '#9fb0b8' }, roja: { n: 'Lacre rojo', d: 'Convierte un objeto normal o mágico en raro', w: 16, c: '#e06a5a' }, perla: { n: 'Lacre de plata', d: 'Añade un modificador a un objeto raro o mágico con hueco', w: 9, c: '#f2eefc' }, anzuelo: { n: 'Raspador', d: 'Borra un modificador al azar', w: 9, c: '#c8b98a' },
  blanca: { n: 'Lacre blanco', d: 'Cambia todos los modificadores de un objeto raro', w: 11, c: '#ffffff' }, polipo: { n: 'Lacre vivo', d: 'Cambia o añade el vestigio de una pieza', w: 6, c: '#ff5d73' }, negra: { n: 'Lacre negro', d: 'Embarga el objeto: puede salir mejor, igual o arruinado. No se podrá modificar más', w: 3, c: '#3a3550' },
};
export const xpFor = l => Math.floor(38 * Math.pow(l, 1.75) * Math.pow(1.045, l) + 25);
// el tercer factor sigue lo que crece el daño del héroe con apoyos, árbol y equipo durante la campaña (medido con tools/dificultad.mjs)
const sube = l => { const t = Math.min(1, l / 24); return 1.1 + .95 * t * t * (3 - 2 * t); };
export const mobHp = l => 15 * Math.pow(1.098, l) * (1 + l * .055) * sube(l), mobDmg = l => 7.5 * Math.pow(1.041, l) * (1 + l * .045);
export const wepDmg = l => 7 * Math.pow(1.034, l) * (1 + l * .05), defAt = l => 1 + l * .16;
export const tierLv = t => 21 + t * 3; // rango 1..13
export { ACTS, ACT, ZONE, QUESTS, LEARN, nextGem } from './story.js';
