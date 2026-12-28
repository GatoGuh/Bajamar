import { AFF, BASES, BASE, VEST, UNIQ, UNI, TIER_F, TIER_LV, SMODS, BIOMES, STAT, wepDmg, defAt } from './data.js';
import { CONTRATOS } from './zonas/index.js';
import { rnd, ri, pick, wpick, chance } from './rng.js';
let uid = Date.now() % 1e9;
const nid = () => (uid++).toString(36);
const round = (v, k) => (k === 'leech' || k === 'lifeRegen') ? Math.round(v * 10) / 10 : Math.round(v);
export const RAR = ['Normal', 'Mágico', 'Raro', 'Único'], RARC = ['#c9c4ba', '#8aa9e0', '#dcc067', '#d9824a'];

export function rollAff(slot, ilv, have = [], preOnly) {
  const pool = AFF.filter(a => a.s.includes(slot) && !have.some(h => h.id === a.id) && (preOnly === undefined || a.pre === preOnly)); if (!pool.length) return null;
  const a = wpick(pool), mt = TIER_LV.filter(l => l <= ilv).length - 1; let t = 0; for (let i = 0; i <= mt; i++) if (i === 0 || rnd() < .62) t = Math.max(t, rnd() < .5 ? i : ri(0, i));
  if (rnd() < .25) t = mt; const m = {}; for (const k in a.m) m[k] = Math.max(k === 'skillLv' ? 1 : .1, round(rnd(a.m[k][0], a.m[k][1]) * TIER_F[t], k)); return { id: a.id, t, m };
}
export function addAff(it) { const lim = it.r === 1 ? 1 : 3, p = it.aff.filter(a => AFF.find(x => x.id === a.id).pre).length, s = it.aff.length - p; if (p >= lim && s >= lim) return false; const pre = p >= lim ? 0 : s >= lim ? 1 : undefined, a = rollAff(BASE[it.b].slot, it.lv, it.aff, pre); if (!a) return false; it.aff.push(a); return true; }
export function fillAff(it) { it.aff = []; const n = it.r === 1 ? ri(1, 2) : it.r === 2 ? ri(4, 6) : 0; for (let i = 0; i < n; i++) addAff(it); }
export function rollVest(slot, biome, force) { if (slot === 'ring' || slot === 'amulet') return null; return wpick(Object.entries(VEST), ([, v]) => v.w * (v.biome === biome ? 5 : 1))[0]; }
export function makeItem({ lv = 1, r = 0, slot, base, biome, vest = 0, fam }) {
  if (!base) { const s = slot || wpick([['weapon', 19], ['helm', 13], ['body', 14], ['gloves', 13], ['boots', 13], ['amulet', 8], ['ring', 14]], x => x[1])[0]; const ps = BASES.filter(b => b.slot === s && b.lv <= Math.max(1, lv)); const top = Math.max(...ps.map(b => b.tier)); base = wpick(ps, b => (b.tier === top ? 5 : 1) * (s === 'weapon' && b.fam === fam ? 3 : 1)).id; }
  const it = { u: nid(), b: base, lv, r, aff: [] }; fillAff(it); if (chance(vest + (r === 2 ? 16 : 7))) { const v = rollVest(BASE[base].slot, biome); if (v) it.v = v; } return it;
}
export function makeUnique(id, lv) { const u = UNI[id], m = {}; for (const k in u.m) m[k] = round(rnd(...u.m[k]), k); return { u: nid(), b: u.base, lv: Math.max(lv, u.lv), r: 3, q: id, aff: [{ id: 'q', t: 5, m }] }; }
export function rollUnique(lv, boss) { const p = UNIQ.filter(u => u.lv <= lv + 2 && (!u.boss || u.boss === boss)); return p.length ? makeUnique(wpick(p, u => u.w * (u.boss ? 4 : 1)).id, lv) : null; }
export function drop(lv, { rar = 0, vest = 0, biome, boss, fam, minR = 0, rf = 1 } = {}) {
  const f = 1 + rar / 100, x = rnd(); if (x < .006 * f * rf * (boss ? 5 : 1)) { const u = rollUnique(lv, boss); if (u) return u; }
  const r = Math.max(minR, x < .085 * f * rf ? 2 : x < .42 * f * (.5 + .5 * rf) ? 1 : 0); return makeItem({ lv, r, biome, vest, fam });
}
// modificadores totales de un objeto (implícitos, vestigio, afijos)
export function itemStats(it) {
  const b = BASE[it.b], o = {}, add = m => { for (const k in m) o[k] = (o[k] || 0) + m[k]; };
  for (const a of it.aff) add(a.m); if (b.imp) add(b.imp); if (it.v) add(VEST[it.v].m[b.slot] || {}); if (it.q && UNI[it.q].fm) add(UNI[it.q].fm); if (it.dr) add(it.dr);
  if (b.st) { const d = o.defP || 0; delete o.defP; o[b.st] = (o[b.st] || 0) + Math.round(b.k * defAt(it.lv) * (1 + d / 100)); }
  if (b.slot === 'weapon') { const w = o.wepP || 0; delete o.wepP; const n = wepDmg(it.lv) * b.k; o.w = { d: Math.round(n * (1 + w / 100) * 10) / 10, aps: b.aps, crit: b.crit, fam: b.fam }; }
  return o;
}
export const itemName = it => { const b = BASE[it.b]; if (it.q) return UNI[it.q].n; const v = it.v ? ' ' + VEST[it.v].n : ''; if (it.r === 2) { const h = [...it.u].reduce((a, c) => a * 31 + c.charCodeAt(0) | 0, 7) >>> 0; return R1[h % R1.length] + ' ' + R2[(h >>> 8) % R2.length]; } return b.n + v; };
const R1 = ['Sentencia', 'Lamento', 'Bramido', 'Juramento', 'Mordisco', 'Eco', 'Rencor', 'Vigilia', 'Hambre', 'Susurro', 'Embargo', 'Grito', 'Sueño', 'Réquiem'], R2 = ['del Colgado', 'de Medianoche', 'del Páramo', 'sin Dueño', 'de la Abadesa', 'del Escribano', 'de Horca Vieja', 'del Contrabandista', 'de los Cuarenta', 'de los Mil Ojos', 'del Viento Norte', 'de la Viuda'];
export const fmt = (k, v) => (STAT[k] || k + ' {v}').replace('{v}', String(v).replace('.', ',')).replace('+-', '−');
export const sellVal = it => Math.round((3 + it.lv * .6) * [1, 2.5, 6, 25][it.r] * (it.v ? 1.5 : 1));

// artesanía: devuelve texto de resultado o null si no se puede
export function craft(it, salt, biome) {
  if (it.dr || it.dead || (it.r === 3 && salt !== 'negra')) return null;
  const slot = BASE[it.b]?.slot;
  if (salt === 'carnada') return null; switch (salt) {
    case 'gris': if (it.r !== 0) return null; it.r = 1; fillAff(it); return 'Ahora es mágico';
    case 'roja': { if (it.r > 1) return null; const keep = it.aff.slice(); it.r = 2; it.aff = keep; const n = ri(4, 6); let g = 20; while (it.aff.length < n && g--) addAff(it); return 'Ahora es raro'; }
    case 'perla': if (it.r === 0 || !addAff(it)) return null; return 'Modificador añadido';
    case 'anzuelo': if (!it.aff.length) return null; it.aff.splice(ri(0, it.aff.length - 1), 1); return 'Modificador arrancado';
    case 'blanca': if (it.r !== 2) return null; fillAff(it); return 'Modificadores nuevos';
    case 'polipo': { if (!slot || slot === 'ring' || slot === 'amulet') return null; const o = it.v; let g = 12; do it.v = rollVest(slot, biome); while (it.v === o && g--); return 'Nuevo vestigio: ' + VEST[it.v].n; }
    case 'negra': { const x = rnd(); if (x < .25) { it.dr = {}; it.dead = 1; if (it.r < 3) { it.r = 2; fillAff(it); } return 'El lacre lo revuelve todo'; } if (x < .5) { it.dr = {}; it.dead = 1; return 'No pasa nada… pero ya no se podrá tocar'; }
      it.dr = pick([{ dmgP: 18 }, { lifeP: 7 }, { skillLv: 1 }, { resMax: 1, resAll: 6 }, { speedP: 7 }, { critMulti: 20 }, { presMax: 1, foamMax: 1 }, { projN: 1 }]); it.dead = 1; return 'El Acreedor te concede algo'; }
  }
}
export function makeSonda(t, rar = 0) { const r = rnd() < .12 * (1 + rar / 100) ? 2 : rnd() < .45 ? 1 : 0; const s = { u: nid(), sonda: 1, t: Math.max(1, Math.min(13, t)), bi: pick(['portazgo', 'aldea', 'cereria', 'lonja', 'faro', 'almacen', 'esquila', ...CONTRATOS, 'paramo', 'barbecho', 'camposanto', 'cala', 'jardin', 'ceniza', 'cosmos', 'pecios', 'salinas', 'coral', 'costillar', 'fosa']), r: 0, mods: [] }; rarSonda(s, r); return s; }
export function rarSonda(s, r) { s.r = r; s.mods = []; const n = [0, 2, 4][r], p = SMODS.slice(); for (let i = 0; i < n; i++) { const m = p.splice(ri(0, p.length - 1), 1)[0]; s.mods.push({ id: m.id, v: ri(...m.v) }); } }
export function craftSonda(s, salt) { if (salt === 'carnada') { if ((s.bait || 0) >= 6) return null; s.bait = (s.bait || 0) + 1; return `+15% de enemigos (${s.bait}/6)`; } if (salt === 'gris' && s.r === 0) { rarSonda(s, 1); return 'Contrato mágico'; } if (salt === 'roja' && s.r < 2) { rarSonda(s, 2); return 'Contrato raro'; } if (salt === 'blanca' && s.r === 2) { rarSonda(s, 2); return 'Cláusulas nuevas'; } return null; }
export const sondaBonus = s => s.mods.reduce((a, m) => a + SMODS.find(x => x.id === m.id).q, s.r * 6 + (s.bait || 0) * 2);
export const sondaName = s => 'Contrato: ' + BIOMES[s.bi].n;
