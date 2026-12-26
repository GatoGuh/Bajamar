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
// ---- tu rastro (El Reloj de Sol): w.eco guarda por dónde pisas y cuándo golpeas; tu sombra lo repite LAG segundos después
export const LAG = 4, PRE = .5; const LEJOS = c => c !== 'rompe';
export function arranca(ms, x, z) { const w = ms.w, p = w.p, k = 'sombra_' + w.h.cls; if (w.eco) return; const g = ms.persona(k, { x, z }, { quieta: 1, a: p.a, sombra: 1, sc: 1, id: 91000 }); w.eco = { ms, g, T: [{ t: w.t, x, z, a: p.a }], G: [], t0: w.t, cls: w.h.cls }; w.emit('arranca', { x: p.x, z: p.z, a: p.a, gx: x, gz: z }); }
export const anota = (w, a) => { const E = w.eco, p = w.p, u = E.G[E.G.length - 1]; if (u && w.t - u.t < .75) return; E.G.push({ t: w.t, x: p.x, z: p.z, a: a ?? p.a }); };
export function suelta(w) { const E = w.eco; if (!E) return; w.gente = w.gente.filter(g => g !== E.g); w.eco = null; w.emit('vuelve', { x: E.g.x, z: E.g.z }); }
export function eco(ms, dt, da) {
  const w = ms.w, E = w.eco, p = w.p, g = E.g; E.T.push({ t: w.t, x: p.x, z: p.z, a: p.a }); const T0 = w.t - LAG; while (E.T.length > 2 && E.T[1].t <= T0) E.T.shift(); const a = E.T[0], b = E.T[1], viva = T0 >= E.t0;
  if (viva && b) { const u = clamp((T0 - a.t) / (b.t - a.t || 1), 0, 1), x = a.x + (b.x - a.x) * u, z = a.z + (b.z - a.z) * u; g.mv = Math.min(7, Math.hypot(x - g.x, z - g.z) / Math.max(dt, .001)); g.x = x; g.z = z; if (!(g.w > 0)) g.a = b.a; } else g.mv = 0;
  if (g.w > 0) g.w = Math.max(0, g.w - dt); if (g.rc > 0) g.rc -= dt; const q = E.G[0];
  if (q && !q.pr && w.t > q.t + LAG - PRE) { q.pr = 1; g.w = g.wm = PRE; g.atkN = (g.atkN || 0) + 1; g.a = q.a; }
  if (q && w.t >= q.t + LAG) { E.G.shift(); g.w = 0; const c = Math.cos(q.a), s = Math.sin(q.a), lj = LEJOS(E.cls), al = m => { const dx = m.x - q.x, dz = m.z - q.z, u = dx * c + dz * s, v = Math.abs(dz * c - dx * s); return Math.hypot(dx, dz) < 1.1 + (m.r || .45) || u > 0 && (lj ? u < 9 && v < .75 + (m.r || .45) : Math.hypot(dx, dz) < 2.5 + (m.r || .45) && v < u * 1.3 + .6); };
    w.emit('ecogolpe', { x: q.x, z: q.z, a: q.a, lj }); if (!p.dead && !p.leap && p.inv <= 0 && al(p)) w.hurt((w.C.life + w.C.shield) * .17, 'p', null); for (const m of w.mobs) if (!m.dead && !m.hid && !m.sombra && al(m)) castiga(w, m, .45); da?.(q, al); }
  // tocarla quema una vez; hay que separarse para que vuelva a hacerlo
  if (viva && !p.dead) { const d = D(g, p); if (d > 1.7) E.lib = 1; else if (d < .85 && E.lib && p.inv <= 0 && !p.leap) { E.lib = 0; w.emit('ecotoca', { x: p.x, z: p.z }); w.hurt((w.C.life + w.C.shield) * .08, 'p', null); } }
}
const golpeH = (w, o) => { const p = w.p; p.a = Math.atan2(o.z - p.z, o.x - p.x); w.emit('act', { k: 'cone', dur: .55, a: p.a, at: .4, n: w.eco?.G.length & 1, el: 'p', r: 1.6 }); };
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
      ini(f) { if (f.reja) this.st.pu = this.puerta(f.reja, f.rejaK);
        const w = this.w, T = w.ter, M = T.rooms.filter(r => !r.side), r = this.sala(f.sala), j = M.indexOf(r), c = this.st.c = this.centro(r), a = M[j - 1], b = M[j + 1] || r; const eje = Math.atan2(b.z - a.z, b.x - a.x); let best = null;
        // eje del viento: el que deja más sitio entre los rodillos sin tapar el camino
        for (const g of [eje + Math.PI / 2, eje + 1.15, eje - 1.15]) { const d = [0, Math.PI].map(h => { let l = 2.5; const x = Math.cos(g + h), z = Math.sin(g + h); while (l < 7.2 && [-1.4, 0, 1.4].every(u => T.sdf(c.x + x * (l + .4) - z * u, c.z + z * (l + .4) + x * u) > 1.2)) l += .3; return l; }); if (!best || Math.min(...d) > Math.min(...best.d) + .5) best = { g, d }; }
        const e = this.fondo(r), o = this.st.o = this.obj('q_vela', { x: e.x, z: Math.min(e.z + .8, c.z - 1.5) }, { ask: f.ask, r: 2.8, rs: .75 }); for (let k = 0; k < 8; k++) T.push(o, 1.5); const Z = this.st.Z = zona(this, r, o, best.g, r.r + 2.5);
        for (const [i, h] of [0, Math.PI].entries()) { const x = c.x + Math.cos(best.g + h) * best.d[i], z = c.z + Math.sin(best.g + h) * best.d[i], q = { x, z, ux: -Math.sin(best.g), uz: Math.cos(best.g) }; q.o = this.obj('q_carda', { x, z }, { r: 0, muda: 1, nb: 1, a: Math.atan2(-q.uz, q.ux) }); Z.rod.push(q); }
        this.st.to = 0; this.st.cd = 0; this.st.cardado = () => this.suma(); },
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
    // ---- eco: el gnomon te arranca la sombra. Los sellos no los rompes tú, los rompe ella cuando repite tu golpe
    eco: {
      ini(f) { if (f.reja) this.st.pu = this.puerta(f.reja, f.rejaK); const S = this.st, r = this.sala(f.sala); S.c = this.centro(r); S.gn = this.obj('q_gnomon', S.c, { r: 0, nb: 1, muda: 1 }); S.L = f.salas.map(s => { const r = this.sala(s), e = this.fondo(r), c = this.centro(r), o = this.obj('q_hora', { x: e.x, z: Math.min(e.z + .5, c.z - 4.2) }, { ask: f.ask, r: 2.7, rs: 1.1, a: 0 }); for (let k = 0; k < 8; k++) this.w.ter.push(o, 1.5); const L = D(o, c) || 1; o.c = c; o.go = 0; o.fx = { x: o.x + (c.x - o.x) / L * 6.2 + 1.5, z: o.z + (c.z - o.z) / L * 6.2 }; return o; }); S.cd = 0; },
      usa(f, o) { const S = this.st, w = this.w; if (o.used || S.cd > 0 || !w.eco) return; S.cd = .85; golpeH(w, o); w.emit('sellono', { x: o.x, z: o.z }); },
      step(f, dt) { const S = this.st, w = this.w, p = w.p; S.cd -= dt; if (p.dead) return;
        if (!w.eco) { if (!w.calm && D(p, S.c) < 5) { this.toca(); arranca(this, p.x, p.z); w.later(1.2, () => { if (!this.fin && w.eco) this.salen(S.c, f.sale, 5, 7); }); } else { for (const o of S.L) o.ask = null; return; } }
        for (const o of S.L) if (!o.used) o.ask = S.cd > 0 ? null : f.ask;
        const E = w.eco; eco(this, dt, (q, al) => { for (const o of S.L) if (!o.used && (D(q, o) < 3.4 || al({ x: o.x, z: o.z, r: 1 }))) { o.go++; w.emit('agrieta', { x: o.x, z: o.z, n: o.go }); if (!o.sal) { o.sal = 1; this.salen(o.c, f.sale, 3, 6); } if (o.go >= f.golpes) { o.used = 1; o.ask = null; w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); this.suma(); return; } } }); if (this.f !== f || this.fin) return;
        this.gx = E.G.some(q => S.L.some(o => !o.used && D(q, o) < 3.4)) ? f.espera : null; },
      fin() { if (this.st.pu) this.abre(this.st.pu); suelta(this.w); },
      meta(f) { const S = this.st, w = this.w, p = w.p; if (!w.eco) return S.c; const o = S.L.filter(o => !o.used).sort((a, b) => D(a, p) - D(b, p))[0]; if (!o) return; if (w.eco.G.filter(q => D(q, o) < 3.4).length + o.go >= f.golpes) return { ...o.fx, quieto: 1.2 }; return { x: o.x, z: o.z, usa: o }; },
    },
    // ---- duelo: tu sombra lucha con tu primera habilidad, esquiva cuando esquivas y a media vida vuelve a dejar tu rastro suelto
    duelo: {
      ini(f) { const w = this.w; f.mob = 'sombra_' + w.h.cls; FASE.matar.ini.call(this, f); const S = this.st, m = S.m = S.L[0], sk = w.C.sk.find(Boolean), tg = sk?.tags || [], el = sk ? w.mainEl(sk) : 'p'; m.sombra = 1; m.d = { ...m.d, el, ...(tg.includes('melee') ? { k: 'melee', range: 2.3, atk: 1.6, wind: .62, spd: 4 } : tg.includes('proyectil') ? { k: 'shoot', range: 9, atk: 1.9, wind: .6, ps: 13, n3: 3, spd: 3.4 } : { k: 'cast', range: 9, atk: 2.1, wind: .7, spd: 3.4 }) }; m.spd = m.d.spd; w.duelo = m; },
      step(f, dt) { const S = this.st, w = this.w, p = w.p, m = S.m; if (m.dead) return FASE.matar.step.call(this, f, dt); if (m.awake && !p.dead) { if (p.dsh && !S.ds) S.q = w.t + .32; S.ds = !!p.dsh; if (S.q && w.t > S.q && !(m.w > 0) && !(m.st > 0) && !(m.fz > 0)) { S.q = 0; m.a = Math.atan2(p.z - m.z, p.x - m.x); m.chg = { t: Math.min(.4, Math.max(.12, (D(m, p) - 1.2) / 15)), h: 0 }; w.emit('sombradash', { x: m.x, z: m.z, a: m.a }); }
          if (!w.eco && m.hp < m.mx * .55) { arranca(this, p.x, p.z); this.salen(m, f.sale2, 3, 5); } } if (w.eco && !p.dead) eco(this, dt); if (this.f === f && !this.fin) FASE.matar.step.call(this, f, dt); },
      cae(f, m) { FASE.matar.cae.call(this, f, m); },
      fin() { const w = this.w; suelta(w); w.duelo = null; w.hora = 1; w.emit('anda', { x: w.p.x, z: w.p.z }); },
      meta() { return FASE.matar.meta.call(this); },
    },
  });
}
