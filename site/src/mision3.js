// Fases del acto III. Mismas reglas que mision.js: `this` es la misión, nada se dibuja aquí y solo se falla muriendo.
// Lo que cambia el mundo va en w.viento (La Esquila): lista de zonas con su lona, su racha y sus rodillos de cardar.
import { rnd, pick, clamp } from './rng.js';
import { castiga } from './mision2.js';
const TAU = Math.PI * 2, D = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), vivos = L => L.filter(m => !m.dead);
// ciclo de la racha: calma, aviso (se hincha la lona y corre la lana por el suelo) y soplo
export const RACHA = { calma: 2.9, sube: 1.15, sopla: 1.9 }, CICLO = RACHA.calma + RACHA.sube + RACHA.sopla;
const fuerza = t => { const q = t % CICLO; return q < RACHA.calma ? 0 : q < RACHA.calma + RACHA.sube ? .22 * (q - RACHA.calma) / RACHA.sube : 1 - .25 * Math.max(0, (q - RACHA.calma - RACHA.sube) / RACHA.sopla - .7) / .3; };
// distancia de un punto al rodillo: u a lo largo, v de través (con signo)
const aRod = (q, p) => { const dx = p.x - q.x, dz = p.z - q.z; return [dx * q.ux + dz * q.uz, -dx * q.uz + dz * q.ux]; };
function zona(ms, r, o, a, R = r.r + 1.5) { const w = ms.w, V = w.viento ||= { ms, Z: [], k: 0, a: 0 }, Z = { x: r.x, z: r.z, R, o, a, an: a, t: rnd(1.5), rod: [] }; V.ms = ms; V.Z.push(Z); o.va = a; return Z; }
export function sopla(ms, dt) {
  const w = ms.w, V = w.viento, p = w.p, T = w.ter; if (!V) return; let Z = null, bd = 1e9; for (const q of V.Z) { const d = D(q, p) - q.R; if (d < bd) { bd = d; Z = q; } q.an += clamp(((q.a - q.an + Math.PI * 3) % TAU) - Math.PI, -2.6 * dt, 2.6 * dt); q.o.va = q.an; }
  V.on = bd < 1.5 ? Z : null; if (!V.on) { V.k = Math.max(0, V.k - dt * 2); return; } if (!w.calm) Z.t += dt; const k0 = V.k; V.k = Z.off ? 0 : fuerza(Z.t); V.a = Z.an; if (V.k > .9 && k0 <= .9) w.emit('racha', { x: p.x, z: p.z, a: V.a }); if (V.k > 0 && k0 === 0) w.emit('racha', { x: p.x, z: p.z, a: V.a, pre: 1 });
  const c = Math.cos(V.a), s = Math.sin(V.a), k = V.k; if (k > .3) {
    if (!p.dead && !p.leap && !p.dsh && T.sdf(p.x, p.z) > .4) { p.x += c * 3.3 * k * dt; p.z += s * 3.3 * k * dt; T.push(p, .55); }
    for (const m of w.mobs) { if (m.dead || m.hid || m.boss || D(m, Z) > Z.R + 2) continue; const f = (m.d.hp > 3 ? 1.6 : m.el > 1 ? 2.6 : 5.6) * (m.firme ? .15 : 1); m.x += c * f * k * dt; m.z += s * f * k * dt; T.push(m, .4); }
    // los proyectiles corren a favor y se frenan en contra
    for (const q of w.pr) if (!q.caza && !q.orb && !q.back) { const v0 = Math.hypot(q.vx, q.vz) || 1; q.vx += c * 15 * k * dt; q.vz += s * 15 * k * dt; const v = Math.hypot(q.vx, q.vz), n = clamp(v, q.sp ? q.sp * .55 : v0 * .55, q.sp ? q.sp * 1.5 : v0 * 1.5) / (v || 1); q.vx *= n; q.vz *= n; q.a = Math.atan2(q.vz, q.vx); }
  }
  for (const q of Z.rod) for (const m of [p, ...w.mobs]) { if (m.dead || m.hid || m === p && (p.leap || p.inv > 0 && p.dsh)) continue; const [u, v] = aRod(q, m), rr = (m === p ? .45 : m.r * .8) + .52; if (Math.abs(u) > 1.75 || Math.abs(v) > rr) continue; const g = v < 0 ? -1 : 1, e = rr - Math.abs(v); m.x += -q.uz * g * e; m.z += q.ux * g * e; T.push(m, .4);
    if (w.t < (m.rdT || 0)) continue; m.rdT = w.t + (m === p ? 1.1 : .7); w.emit('carda', { x: m.x, z: m.z, yo: m === p, r: m.r });
    if (m === p) { if (p.inv <= 0) { w.hurt((w.C.life + w.C.shield) * .10, 'p', null); p.pull = { x: p.x - q.uz * g * 6, z: p.z + q.ux * g * 6, t: .22, f: 9 }; } } else { m.kx += -q.uz * g * 4; m.kz += q.ux * g * 4; m.st = Math.max(m.st, m.boss ? 0 : .35); if (!m.crd) { m.crd = 1; ms.f.k === 'cardar' && ms.on && ms.st.cardado?.call(ms, m); } castiga(w, m, .55); } }
}
export function fases3(FASE) {
  const guiaViento = (S, w) => w.viento;
  Object.assign(FASE, {
    // ---- lonas: cada sala tiene su viento en contra. Al soltar la lona se da la vuelta y pasa a empujarte hacia delante
    lonas: {
      ini(f) { const M = this.w.ter.rooms.filter(r => !r.side); this.st.L = f.salas.map((s, i) => { const r = this.sala(s), j = M.indexOf(r), a0 = M[Math.max(0, j - 1)], c = this.centro(r), e = this.fondo(r), o = this.obj('q_vela', { x: e.x, z: Math.min(e.z + .9, c.z - 2) }, { ask: f.ask, r: 2.8, rs: .75 }); for (let k = 0; k < 8; k++) this.w.ter.push(o, 1.5); zona(this, r, o, Math.atan2(a0.z - r.z, a0.x - r.x)); return o; }); },
      usa(f, o) { if (o.used) return; this.toca(); const w = this.w, Z = w.viento.Z.find(z => z.o === o); o.used = 1; Z.a += Math.PI; Z.t = RACHA.calma; w.emit('lona', { x: o.x, z: o.z }); w.later(1.6, () => { if (!this.fin) this.salen(o, f.sale, 4.5, 7); }); this.suma(); },
      step(f, dt) { sopla(this, dt); },
      meta() { const p = this.w.p, o = this.st.L.filter(o => !o.used).sort((a, b) => D(a, p) - D(b, p))[0]; return o && { x: o.x, z: o.z, usa: o }; },
    },
    // ---- cardar: dos rodillos de púas enfrentados. La racha mete en ellos a quien pille; la lona elige en cuál
    cardar: {
      ini(f) {
        const w = this.w, T = w.ter, M = T.rooms.filter(r => !r.side), r = this.sala(f.sala), j = M.indexOf(r), c = this.st.c = this.centro(r), a = M[j - 1], b = M[j + 1] || r; const eje = Math.atan2(b.z - a.z, b.x - a.x); let best = null;
        // eje del viento: el que deja más sitio entre los rodillos sin tapar el camino
        for (const g of [eje + Math.PI / 2, eje + 1.15, eje - 1.15]) { const d = [0, Math.PI].map(h => { let l = 2.5; const x = Math.cos(g + h), z = Math.sin(g + h); while (l < 7.2 && [-1.4, 0, 1.4].every(u => T.sdf(c.x + x * (l + .4) - z * u, c.z + z * (l + .4) + x * u) > 1.2)) l += .3; return l; }); if (!best || Math.min(...d) > Math.min(...best.d) + .5) best = { g, d }; }
        const e = this.fondo(r), o = this.st.o = this.obj('q_vela', { x: e.x, z: Math.min(e.z + .8, c.z - 1.5) }, { ask: f.ask, r: 2.8, rs: .75 }); for (let k = 0; k < 8; k++) T.push(o, 1.5); const Z = this.st.Z = zona(this, r, o, best.g, r.r + 2.5);
        for (const [i, h] of [0, Math.PI].entries()) { const x = c.x + Math.cos(best.g + h) * best.d[i], z = c.z + Math.sin(best.g + h) * best.d[i], q = { x, z, ux: -Math.sin(best.g), uz: Math.cos(best.g) }; q.o = this.obj('q_carda', { x, z }, { r: 0, muda: 1, nb: 1, a: Math.atan2(-q.uz, q.ux) }); Z.rod.push(q); }
        if (f.reja) this.st.pu = this.puerta(f.reja, f.rejaK); this.st.to = 0; this.st.cd = 0; this.st.cardado = () => this.suma(); },
      usa(f, o) { if (o !== this.st.o || this.st.cd > 0) return; this.toca(); this.st.cd = 1.4; const Z = this.st.Z; Z.a += Math.PI; Z.t = RACHA.calma; this.w.emit('lona', { x: o.x, z: o.z }); },
      step(f, dt) { sopla(this, dt); if (this.f !== f || this.fin) return; const S = this.st, w = this.w, p = w.p; S.cd -= dt; S.o.ask = S.cd > 0 ? null : f.ask; if (!this.on) { if (D(p, S.c) < 8) this.toca(); else return; } if (p.dead) return; if ((S.to -= dt) <= 0) { S.to = 5; if (vivos(this.mo).filter(m => !m.crd).length < 4) this.salen(S.c, pick(f.olas), 3.5, 6); } this.gx = w.viento.on ? null : f.lejos; },
      fin(f) { this.st.o.ask = null; const n = this.q.f[this.i + 1]; if (n) { n.en = { x: this.st.c.x, z: this.st.c.z }; n.lona = this.st.o; n.Z = this.st.Z; n.pu = this.st.pu; } for (const m of vivos(this.mo)) m.awake = 1; },
      meta() { const Z = this.st.Z, c = this.st.c; if (!this.on) return { x: c.x, z: c.z }; const q = Z.rod.reduce((a, b) => ((b.x - c.x) * Math.cos(Z.a) + (b.z - c.z) * Math.sin(Z.a)) > ((a.x - c.x) * Math.cos(Z.a) + (a.z - c.z) * Math.sin(Z.a)) ? b : a); return { x: q.x - Math.cos(Z.a) * 2.8, z: q.z - Math.sin(Z.a) * 2.8, quieto: 1.6 }; },
    },
    // ---- maestro: lucha siempre con el viento a la espalda. Si giras la lona se queda un momento en contra: se le abre la guardia
    maestro: {
      ini(f) { FASE.matar.ini.call(this, f); const m = this.st.m = this.st.L[0]; m.firme = 1; m.maestro = 1; this.st.cd = 1; this.st.co2 = 0; this.st.o = f.lona; if (f.lona) { f.lona.ask = f.ask; f.lona.used = 0; } },
      usa(f, o) { if (o !== this.st.o || this.st.cd > 0) return; this.st.cd = 9; this.st.co2 = 4.6; o.ask = null; const m = this.st.m, w = this.w; w.emit('lona', { x: o.x, z: o.z }); w.later(.5, () => { if (m.dead) return; m.st = Math.max(m.st, 2.6); m.stg = 1; m.w = 0; m.firme = 0; w.emit('stagger', { x: m.x, z: m.z, r: m.r, id: m.id }); w.later(3.8, () => m.firme = 1); }); },
      step(f, dt) { const S = this.st, w = this.w, p = w.p, m = S.m, Z = f.Z; S.cd -= dt; if (S.o && !(S.cd > 0)) S.o.ask = f.ask; if (Z && !m.dead) { const h = Math.atan2(p.z - m.z, p.x - m.x); if (S.co2 > 0) { S.co2 -= dt; Z.a = h + Math.PI; Z.t = RACHA.calma + RACHA.sube + .1; } else Z.a = h; } sopla(this, dt); if (this.f === f && !this.fin) FASE.matar.step.call(this, f, dt); },
      cae(f, m) { FASE.matar.cae.call(this, f, m); },
      fin(f) { const V = this.w.viento; if (V) { V.k = 0; V.quieto = 1; } if (f.pu) this.abre(f.pu); if (this.st.o) { this.st.o.ask = null; this.st.o.used = 1; } },
      meta() { return FASE.matar.meta.call(this); },
    },
  });
}
