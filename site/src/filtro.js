// Filtro de botín, uno por personaje (h.fil). Lo que no pasa ni se ve ni se recoge. Los únicos, las gemas, los contratos y el oro pasan siempre.
import { BASE, SLOTN, AFF } from './data.js';
// modificadores que se pueden buscar, agrupados como los piensa quien juega
export const BUSCA = { vida: ['Vida', ['life', 'lifeP']], res: ['Resistencias', ['resF', 'resC', 'resL', 'resAll']], arma: ['Daño del arma', ['wep']], anad: ['Daño añadido', ['addP', 'addF', 'addC', 'addL']], incr: ['Daño aumentado', ['ele', 'dmg', 'dot', 'sum']], crit: ['Crítico', ['critP', 'critM']], vel: ['Velocidad de acción', ['speed']], mov: ['Movimiento', ['move']], robo: ['Robo y vida al golpear', ['leech', 'loh', 'lok']], def: ['Defensas', ['def']], vol: ['Voluntad', ['breath', 'breg']], niv: ['Nivel de habilidades', ['lv']], imp: ['Ímpetu', ['foam', 'foamK']] };
const GR = {}; for (const k in BUSCA) for (const a of BUSCA[k][1]) GR[a] = k;
export const ARMAS = { anchor: 'Mandobles', blade: 'Sables', harpoon: 'Jabalinas', lantern: 'Candiles' }, ARMAD = { plate: 'Placas', scale: 'Escamas', veil: 'Velos' };
export const HUECOS = ['weapon', 'helm', 'body', 'gloves', 'boots', 'amulet', 'ring'].map(k => [k, SLOTN[k]]);
export const LACRES = ['Todos', 'Sin grises', 'Solo los escasos'];
const nada = () => ({ r: 0, mej: 1, ves: 1, no: [], bus: [], n: 1, lac: 0 });
export const PRE = { todo: ['Sin filtro', () => nada()], suave: ['Suave', () => ({ ...nada(), r: 1 })], medio: ['Solo lo bueno', () => ({ ...nada(), r: 2, lac: 1 })], duro: ['Estricto', () => ({ ...nada(), r: 3, ves: 0, bus: ['vida', 'res', 'arma', 'vel', 'niv'], n: 2, lac: 2 })] };
// el filtro antiguo de Ajustes (opt.filt 0–3) se convierte la primera vez
export const filtro = (h, old = 0) => h.fil ||= { ...nada(), r: [0, 1, 2, 2][old] || 0, ves: old === 2 ? 0 : 1 };
export const activo = f => f.r > 0 || f.no.length > 0 || f.lac > 0;
export function pasa(l, f, mejora) {
  if (l.salt) return !(f.lac && l.salt === 'gris') && !(f.lac > 1 && ['carnada', 'roja'].includes(l.salt)); if (!l.it) return true;
  const it = l.it; if (it.r === 3 || !activo(f)) return true; const b = BASE[it.b]; if (f.mej && mejora(it)) return true;
  if (f.no.includes(b.slot) || f.no.includes(b.fam)) return false; if (it.r >= f.r) return true; if (f.ves && it.v) return true;
  return f.bus.length > 0 && new Set(it.aff.map(a => GR[a.id]).filter(g => f.bus.includes(g))).size >= Math.min(f.n, it.r === 1 ? 2 : 3);
}
