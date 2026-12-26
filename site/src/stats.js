// Convierte un héroe (clase, árbol, equipo, gemas) en números finales. Lo usan el juego y el simulador de balance.
import { CLASSES, TREE, VEST, UNI, SK, SU, STARS, supOk, wepDmg } from './data.js';
import { QUESTS, MAIN } from './story.js';
import { itemStats } from './items.js';
import { clamp } from './rng.js';
// escopeta: de un mismo lanzamiento, lo que hace cada proyectil de más sobre el mismo enemigo (60 % del anterior, mínimo 10 %)
export const ESCO = [1, .6, .36, .216, .13, .1];
const suma = n => { let t = 0; for (let i = 0; i < n; i++) t += ESCO[Math.min(i, ESCO.length - 1)] * Math.min(1, n - i); return t; };
// Alas Cosidas: el segundo hueco de anillo queda cerrado mientras las llevas
export const cosido = eq => eq.amulet?.q === 'alas' ? 'ring2' : null;
export const sockets = (lv, fl) => (lv >= 24 ? 4 : lv >= 12 ? 3 : lv >= 5 ? 2 : 1) + (fl?.has('extraSocket') ? 1 : 0);
export function compute(h) {
  const S = {}, F = new Set(), add = m => { for (const k in m) if (typeof m[k] === 'number') S[k] = (S[k] || 0) + m[k]; }, c = CLASSES[h.cls];
  add(c.m); for (const i of h.tree) { const n = TREE[i]; if (!n) continue; add(n.m || {}); n.f?.forEach(f => F.add(f)); }
  if (h.asc) { const a = c.asc.find(a => a.id === h.asc); (h.ascN || []).forEach(i => { const n = a.nodes[i]; add(n[2]); for (const f of n.slice(3)) F.add(f); }); }
  for (const s in h.stars || {}) { const st = STARS.find(x => x.id === s); if (st) for (let i = 0; i < h.stars[s]; i++) add(st.m); }
  for (const q of [...QUESTS, ...MAIN]) if (h.qd?.[q.id]) { const R = q.ops?.[h.qd[q.id] - 1] || q; if (R.m) add(R.m); }
  let w = { d: wepDmg(1) * .5, aps: 1, crit: 5, fam: 'fist' }; const vc = {};
  const cos = cosido(h.eq); for (const s in h.eq) {
    const it = h.eq[s]; if (!it || s === cos) continue; let o = itemStats(it);
    if (it.q) { const u = UNI[it.q]; F.add(u.f); if (it.q === 'novia') { const ot = !cos && h.eq[s === 'ring1' ? 'ring2' : 'ring1']; if (ot && ot.q !== 'novia') { const o2 = itemStats(ot); add(o2); if (ot.q) F.add(UNI[ot.q].f); } } }
    if (o.w) { w = o.w; delete o.w; } add(o); if (it.v) vc[it.v] = (vc[it.v] || 0) + 1;
  }
  const res = Object.keys(vc).filter(v => vc[v] >= 3); for (const v of res) { F.add(VEST[v].f); add(VEST[v].sm || {}); }
  const g = k => S[k] || 0, P = k => 1 + g(k) / 100, C = { S, F, w, reso: res, vc, lv: h.lv };
  if (F.has('noEva')) S.evasion = S.evasionP = 0;
  let life = (48 + h.lv * 11 + g('life')) * P('lifeP') * (F.has('rabidFoam') ? .85 : 1), sh = g('shield') * P('shieldP');
  if (F.has('pearlBody')) { sh = sh * 2.1 + life * .5; life = 1; }
  C.life = Math.round(life); C.shield = Math.round(sh); C.breath = Math.round((40 + h.lv * 2.2 + g('breath')) * P('breathP')); C.breg = (4 + C.breath * .045) * P('breathRegenP'); C.lreg = (F.has('setCoral') ? 3 : 0) + g('lifeRegen');
  C.armor = Math.round(g('armor') * P('armorP')); C.eva = Math.round(g('evasion') * P('evasionP'));
  C.evaCh = clamp(C.eva / (C.eva + 60 + h.lv * 22), 0, .6); const mx = 75 + g('resMax'); C.res = { p: 0 }; for (const [e, k] of [['f', 'resF'], ['c', 'resC'], ['l', 'resL']]) C.res[e] = Math.min(mx, g(k) + g('resAll') - Math.min(40, Math.max(0, h.lv - 12) * 1.1));
  C.taken = Math.max(.4, 1 - g('dmgRed') / 100); const crab = F.has('crabStep'); C.move = 5.6 * (crab ? 1 : P('moveP')); C.foamMax = 3 + g('foamMax'); C.presMax = 5 + g('presMax'); C.dashN = F.has('dash2') ? 2 : 1; C.dashCd = (F.has('freeDash') ? .12 : 2.6 / Math.max(.4, 1 + g('dashCd') / 100)) * (F.has('vuelo') ? 1.5 : 1);
  C.foamDur = F.has('bosun') ? 5 : 10; C.leech = g('leech'); C.loh = g('lifeOnHit'); C.lok = g('lifeOnKill'); C.thorns = g('thorns') * (1 + h.lv * .07) * Math.pow(1.025, h.lv); C.crab = crab ? g('moveP') : 0;
  const ns = sockets(h.lv, F); C.sockets = ns;
  // Veleta Rota: el elemento de tu resistencia más baja y cuánto más daño haces con él (los empatados cuentan todos)
  if (F.has('veleta')) { const b = Math.min(C.res.f, C.res.c, C.res.l); C.vel = { e: ['f', 'c', 'l'].filter(e => C.res[e] === b), m: Math.max(0, 75 - b) * .008 }; }
  C.sk = h.bar.map(b => b && b.s ? calcSkill(b, C, ns, h) : null);
  // Sortija de Plomo: el crítico de la primera habilidad pasa a ser la probabilidad de que un golpe no te haga nada (60 % con un 100 % de crítico)
  C.anula = F.has('plomo') ? (C.sk.find(Boolean)?.crN || 0) * .006 : 0;
  return C;
}
// lo que hiere sin que golpees tú (Manos de Levantatumbas): invocaciones, cepos y charcos
export const ajeno = s => s.tags.some(t => t === 'invocación' || t === 'trampa' || t === 'prolongado');
export function calcSkill(b, C, ns, h) {
  const s = SK[b.s], { F, w } = C, sup = (b.sup || []).slice(0, ns).map(x => SU[x]).filter(x => x && supOk(s, x)), L = {}; for (const u of sup) for (const k in u.m || {}) L[k] = (L[k] || 0) + u.m[k];
  const g = k => (C.S[k] || 0) + (L[k] || 0), T = t => s.tags.includes(t), atk = T('ataque'), spell = T('hechizo'), dot = T('prolongado'), sum = T('invocación');
  const slv = h.lv + g('skillLv') * 3, lvM = 1 + (slv - h.lv) * .035, melee = T('melee');
  let base = atk ? w.d : (w.fam === 'lantern' ? w.d * .5 : 0) + wepDmg(h.lv) * .62, aps = atk ? w.aps : 1.2;
  // un arma que no encaja rinde peor, pero no te bloquea
  const bad = atk && (w.fam === 'lantern' || (melee && w.fam === 'harpoon') || (T('proyectil') && (w.fam === 'anchor' || w.fam === 'blade'))); if (bad) base *= .6;
  const d = { p: 0, f: 0, c: 0, l: 0 }; d[s.el] += base; d.p += g('addPhys'); d.f += g('addFire'); d.c += g('addCold'); d.l += g('addLight');
  let tot = d.p + d.f + d.c + d.l; for (const u of sup) if (u.gain) d[u.gain[0]] += tot * u.gain[1];
  const brut = sup.find(u => u.brutal); if (brut) d.f = d.c = d.l = 0;
  if (F.has('allCold')) { d.c = d.p + d.f + d.c + d.l; d.p = d.f = d.l = 0; } if (F.has('crossEle')) { const e = d.f + d.c + d.l; if (e > 0) { d.f += d.p * .33; d.c += d.p * .33; d.l += d.p * .33; } else { d.f = d.c = d.l = d.p / 3; } d.p = 0; }
  let inc = g('dmgP'); if (melee) inc += g('meleeP'); if (T('proyectil')) inc += g('projP'); if (T('área')) inc += g('areaP'); if (spell) inc += g('spellP'); if (atk) inc += g('attackP'); if (dot) inc += g('dotP'); if (sum) inc += g('summonP') + g('dmgP') * 0;
  const ele = g('eleP'), cross = F.has('crossEle') ? g('fireP') + g('coldP') + g('lightP') : 0, pe = { p: g('physP'), f: cross || g('fireP'), c: cross || g('coldP'), l: cross || g('lightP') };
  let more = s.eff * lvM; for (const u of sup) { if (u.more) more *= u.more; if (u.hitMore && !dot) more *= u.hitMore; if (u.dotMore && dot) more *= u.dotMore; if (u.brutal) more *= u.brutal; }
  const tum = F.has('tumba') ? ajeno(s) ? 1.6 : .3 : 1; more *= tum; if (F.has('bloodMagic')) more *= 1.2; if (F.has('returning') && (s.k === 'proj' || s.k === 'sent')) more *= .82; if (spell && F.has('loudVoice')) more *= 1.25; if (F.has('captain')) more *= sum ? 1.4 : .6; if (F.has('furnace')) d.f *= 1.35;
  const o = { s, sup, tum, lv: slv, d: {}, tags: s.tags, bad };
  for (const e in d) o.d[e] = d[e] * (1 + (inc + pe[e] + (e === 'p' ? 0 : ele)) / 100) * more;
  if (C.vel) for (const e of C.vel.e) o.d[e] *= 1 + C.vel.m;
  const fg = s.k === 'flicker' && F.has('fangStep'); if (fg) for (const k in o.d) o.d[k] *= .9;
  o.tot = o.d.p + o.d.f + o.d.c + o.d.l; o.crN = clamp(((atk ? w.crit : 6) + g('critFlat')) * (1 + g('critP') / 100) * (F.has('critX2') ? 2 : 1), 0, 100); o.crit = dot || F.has('plomo') ? 0 : o.crN; o.cm = Math.max(1.1, 1.5 + g('critMulti') / 100);
  o.spd = s.spd * aps * (1 + (g('speedP') + C.crab) / 100); const blood = F.has('bloodMagic') || g('lifeCost') > 0;
  let cost = s.cost * (1 + h.lv * .022) * (spell && F.has('loudVoice') ? 2 : 1); for (const u of sup) cost *= u.cost || 1; o.cost = blood ? 0 : cost; o.lcost = blood ? cost * .55 : 0;
  o.area = s.r ? s.r * Math.sqrt(Math.max(.3, 1 + g('areaR') / 100)) : 0; o.boom = s.boom ? s.boom * Math.sqrt(Math.max(.3, 1 + g('areaR') / 100)) : 0;
  o.proj = (s.proj || 0) + (s.proj ? g('projN') : 0) + (s.k === 'rain' ? g('projN') * 1.5 | 0 : 0); o.n = (s.num || 0) + (s.k === 'rain' ? g('projN') * 2 : 0); o.pierce = (s.pierce || 0) + g('pierce'); o.chain = (s.chain || 0) + g('chain') + (F.has('homing') && T('proyectil') ? 2 : 0); if (s.k === 'chain') o.chain += g('projN');
  o.cd = s.cd ? s.cd / (1 + g('cdr') / 100) : 0; o.max = (s.max || 0) + (s.k === 'summon' ? g('summonN') : s.k === 'turret' ? Math.floor(g('summonN') / 2) : s.k === 'pool' && F.has('pool2') ? 1 : 0); if (s.k === 'turret') o.shots = 1 + g('projN');
  o.leech = C.leech + (L.leech || 0); o.loh = C.loh + (L.lifeOnHit || 0); o.burn = g('burnCh') + (s.burn || 0); o.bleed = g('bleedCh'); o.shock = g('shockCh'); o.chill = 1 + g('chillP') / 100; const dm = sup.reduce((a, u) => a * (u.dotMore || 1), 1); o.ail = (1 + (g('ailP') + g('dotP')) / 100) * dm;
  o.foamHit = g('foamHit'); o.foamCrit = g('foamCrit'); o.foamKill = g('foamKill'); o.cull = g('cull'); o.echo = L.echo || 0; o.trigger = L.trigger; o.corpse = L.corpse || 0;
  // estimación para la ficha: golpe medio × ritmo × golpes esperables
  const cr = 1 + o.crit / 100 * (o.cm - 1), rate = s.k === 'cry' ? 0 : dot ? o.max * .7 : s.k === 'summon' ? o.max * 1.1 : s.k === 'turret' ? o.max * 1.4 * suma(1 + (o.shots - 1) * .7) : s.k === 'orb' ? o.spd * s.dur / s.tick * .55 * suma(Math.max(1, o.proj * .8)) : s.k === 'sent' ? o.spd * (1 + s.fr * Math.min(2, o.proj * .2)) : s.k === 'caza' ? (s.max + (o.proj - 1) * .6) * 1.1 : s.k === 'rain' ? o.spd * o.n * .31 : s.k === 'proj' ? o.spd * suma(s.spread ? Math.max(1, o.proj * .6) : 1 + (o.proj - 1) * .5) : s.k === 'flicker' ? o.spd * (s.num + (fg ? 3 : 1)) / ((s.num + (fg ? 3 : 1)) * s.hop + s.pau * (fg ? .8 : 1)) : s.cd ? Math.min(o.spd, 1 / o.cd) : o.spd;
  o.dps = o.tot * cr * rate * (1 + o.echo * .45);
  // Candil Ciego: vida que se pierde por lanzamiento (coste en vida y Corazón de Fragua)
  if (F.has('culpa') && spell && !sum) o.dps *= 1 + Math.min(3, .15 * ((F.has('furnace') ? 3 / Math.max(.75, o.spd) : 0) + o.lcost / Math.max(C.life, C.shield) * 100));
  // Levantatumbas: las dolencias de tus golpes no pierden daño, ganan
  if (tum === .3) o.dps += o.dps / .3 * 1.6 * .28 * o.ail * Math.min(1, (o.d.f > 0 ? o.burn / 100 * o.d.f / o.tot : 0) + (o.d.p > 0 ? o.bleed / 100 * o.d.p / o.tot : 0));
  return o;
}
export const newHero = (cls, name) => { const c = CLASSES[cls]; return { v: 2, cls, name: name || c.n, lv: 1, xp: 0, pts: 0, tree: [TREE.findIndex(n => n.k === 9 && n.s === c.start)], asc: null, ascN: [], ascP: 0, eq: {}, inv: [], stash: [], sk: [...c.sk], sup: [...c.sup], bar: [{ s: c.sk[0], sup: [] }, { s: c.sk[1], sup: [] }, null, null], gold: 0, salts: { gris: 2 }, act: 1, done: {}, way: { a1: 1 }, qd: {}, qs: {}, met: {}, chart: null, sondas: [], stars: {}, kills: 0, deaths: 0, time: 0 }; };
