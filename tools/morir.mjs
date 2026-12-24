// Muere en cada fase de cada misión y comprueba que vuelve limpia a la primera, y que lo cobrado se queda: node tools/morir.mjs
import { World } from '../site/src/sim.js'; import { FASE } from '../site/src/mision.js'; import * as D from '../site/src/data.js'; import { newHero } from '../site/src/stats.js'; import { MAIN, QUESTS } from '../site/src/story.js';
let mal = 0, n = 0; const run = (w, k) => { for (let i = 0; i < k; i++) { w.p.life = w.C.life; w.step(1 / 30, {}); w.ev.length = 0; } };
for (let k = 0; k < 6; k++) for (const z of D.ACT.filter(z => MAIN.some(m => m.zone === z.id))) for (let op = 0; op < 2; op++) for (let fase = 0; fase < 5; fase++) {
  const h = newHero('rompe'); h.done = {}; const w = new World(h, { ...z }), m0 = w.mobs.length, o0 = w.obj.length; run(w, 5);
  for (const m of w.mis) for (let i = 0; i < fase && !m.fin; i++) { if (m.f.k === 'elegir') w.elegir(m, op); else { m.toca(); if (m.f.k === 'buscar') m.usa(m.st.L.find(o => o.bueno)); else m.sigue(); } run(w, 8); }
  const vivas = w.mis.filter(m => !m.fin), hechas = w.mis.length - vivas.length, qd = JSON.stringify(h.qd); w.die(); run(w, 3); w.revive(); run(w, 40); n++;
  const e = []; for (const m of vivas) { if (m.f.fija) continue; if (m.i || m.fin) e.push(m.q.id + ' en fase ' + m.i); if (m.q.f.length !== (m.q0.f.length)) e.push('fases de más'); } if (w.mis.filter(m => m.fin).length !== hechas) e.push('se perdió una cumplida'); if (JSON.stringify(h.qd) !== qd) e.push('premio cambiado');
  const O = w.obj.filter(o => o.ms && !w.mis.some(m => m.fin && (m.ob.includes(o) || m.hi.some(h => h.ob.includes(o))))).length, E = w.mis.filter(m => !m.fin).reduce((a, m) => a + m.ob.length + m.hi.reduce((b, c) => b + c.ob.length, 0), 0); if (O !== E && !w.mis.some(m => !m.fin && m.f.fija)) e.push(`objetos ${O} de ${E}`); if (w.luz && !w.luz.fin) e.push('luz encendida'); if (w.mobs.some(m => !isFinite(m.x + m.hp))) e.push('NaN');
  if (e.length) { mal++; console.log(z.id, 'fase', fase, e.join(', ')); }
}
console.log(n, 'muertes probadas,', mal, 'con fallo'); process.exit(mal ? 1 : 0);
