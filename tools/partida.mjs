// Mide la dificultad con una partida real exportada: node tools/partida.mjs [notas/partida-jan-24-12.txt]
import fs from 'fs';import * as D from '../site/src/data.js';import { compute } from '../site/src/stats.js';import { importCode } from '../site/src/save.js';
const src = process.argv[2] || new URL('../notas/partida-jan-24-12.txt', import.meta.url), h = importCode(fs.readFileSync(src, 'utf8')).heroes[0], C = compute(h);
console.log(`${h.name} nv${h.lv} · ${(h.time / 60).toFixed(0)} min · ${h.kills} bajas · ${h.deaths} muertes · vida ${C.life} amparo ${C.shield} armadura ${C.armor} res ${JSON.stringify(C.res)}`);
C.sk.forEach((s, i) => s && console.log(' ', h.bar[i].s, 'dps', s.dps?.toFixed(0)));
const best = Math.max(...C.sk.filter(Boolean).map(s => s.dps || 0));
for (const z of D.ACT) { const l = z.lv, b = z.boss && D.BOSSES[z.boss]; console.log(z.id, 'nv', l, 'enemigo', D.mobHp(l).toFixed(0), 'vida', D.mobDmg(l).toFixed(1), 'daño', b ? `· ${b.n} ${(b.hp * D.mobHp(l) * (z.hpM || 1)).toFixed(0)} vida = ${(b.hp * D.mobHp(l) * (z.hpM || 1) / best).toFixed(1)} s de dps` : ''); }
process.exit(0);
