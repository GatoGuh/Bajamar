// Fases del acto II. Mismas reglas que mision.js: `this` es la misión, nada se dibuja aquí y solo se falla muriendo.
// Lo que cambia el mundo entero va en w: marea (el agua sube), haz (la luz del faro), cub (la cubierta que se mueve) y calor (el verano suelto).
import { MOBS } from './data.js';
import { rnd, ri, pick, clamp } from './rng.js';
const TAU = Math.PI * 2, D = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), vivos = L => L.filter(m => !m.dead), angd = (a, b) => { let d = (a - b) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return d; };
// un golpe del mundo a un enemigo (cañón, haz): cuenta una parte de su vida y nunca mata de una vez a uno raro
export const castiga = (w, m, k) => { if (m.dead || m.hid || m.boss || m.inv > 0) return; m.cor = 0; m.hp -= m.mx * k * (m.el > 1 ? .35 : m.el ? .7 : 1); m.fl = .12; m.awake = 1; if (m.hp <= 0) w.kill(m, null); };
// ¿hay algo alto entre el faro y el punto? Las piezas q_sombra dan sombra hacia el lado contrario del faro
export const enSombra = (w, h, p) => { const dx = p.x - h.x, dz = p.z - h.z, L = Math.hypot(dx, dz) || 1, c = dx / L, s = dz / L; for (const o of w.obj) if (o.sm) { const u = (o.x - h.x) * c + (o.z - h.z) * s, v = Math.abs(-(o.x - h.x) * s + (o.z - h.z) * c); if (u < L - .2 && u > L - 5.2 && v < o.sm) return true; } return false; };
export const enHaz = (h, p, an = h.w) => { const d = Math.hypot(p.x - h.x, p.z - h.z); return d > 5.2 && d < (h.al || 105) && Math.abs(angd(Math.atan2(p.z - h.z, p.x - h.x), h.a)) < an + .35 / d; };

export function fases2(FASE, { nave, anda, caido }) {
  Object.assign(FASE, {
    // ---- marea: con bajamar se cruza; con pleamar hay que estar subido a una peña y aguantar lo que sale del agua
    marea: {
      ini(f) { const w = this.w; this.st.L = f.salas.map(s => this.obj('q_pena', this.centro(this.sala(s)), { r: 0, muda: 1, nb: 1, R: 3.5, alt: .5 })); w.marea = { ms: this, k: 0, f: 'baja', t: f.baja * 1.25 }; this.st.ag = 0; },
      step(f, dt) {
        const w = this.w, p = w.p, M = w.marea, S = this.st; if (!M) return; if (!this.on) { if (D(p, w.ter.start) > 11) this.toca(); else return; }
        const o = S.L.find(q => D(q, p) < q.R + .5), q = S.L.filter(q => !q.used).sort((a, b) => D(a, p) - D(b, p))[0]; M.t -= dt; this.gx = null;
        if (M.f === 'baja') { M.k = Math.max(0, M.k - dt / 3); if (M.t <= 0) { M.f = 'sube'; M.t = 3.6; w.emit('marea', { s: 1, x: p.x, z: p.z }); } }
        else if (M.f === 'sube') { M.k = Math.min(1, M.k + dt / 3.6); this.gx = o ? null : f.sube; if (M.t <= 0) { M.f = 'alta'; M.t = f.alta; S.ol = 0; } }
        else { M.k = 1; if (o && !o.used) o.en = (o.en || 0) + dt; if (!o) this.gx = f.fuera; if ((S.ol -= dt) <= 0 && o && M.t > 2.5 && vivos(this.mo).length < 6) { S.ol = f.cada; this.salen(o, pick(f.olas), 4.6, 6.4); w.emit('chapuzon', { x: o.x, z: o.z }); } if (M.t <= 0) { M.f = 'baja'; M.t = f.baja; w.emit('marea', { s: 0, x: p.x, z: p.z }); } if (o && !o.used && o.en > f.alta * .75) { o.used = 1; w.emit('salva', { x: o.x, z: o.z }); this.suma(); if (this.fin || this.f !== f) return; } }
        if (M.k > .72 && !o && !p.dead && !(p.y > .4)) { S.ag += dt; if (S.ag > .5) { w.lose(Math.max(w.C.life, w.C.shield) * .085 * dt); p.slow = Math.max(p.slow, .3); if ((S.ta = (S.ta || 0) - dt) <= 0) { S.ta = .6; w.emit('ahoga', { x: p.x, z: p.z }); } } } else S.ag = 0;
      },
      fin() { if (this.w.marea) this.w.marea.fin = 1; },
      meta() { const p = this.w.p, L = this.st.L, M = this.w.marea, u = L.filter(o => !o.used).sort((a, b) => D(a, p) - D(b, p))[0], c = L.slice().sort((a, b) => D(a, p) - D(b, p))[0], o = M && M.f !== 'baja' && c && D(c, p) < D(u || c, p) * .8 ? c : u || c; return o && { x: o.x, z: o.z, quieto: 1.6 }; },
    },
    // ---- subasta: tres lotes. Cada martillazo acerca la venta; quien siga vivo al tercero se queda el lote y lo usa
    subasta: {
      ini(f) { const c = this.st.c = this.centro(this.sala(f.sala)), e = this.fondo(this.sala(f.sala)); this.st.o = this.obj('q_estrado', { x: e.x, z: Math.min(e.z, c.z - 3.5) }, { rs: 1.7, r: 0 }); this.st.g = this.persona('rapero', { x: this.st.o.x, z: this.st.o.z + .2 }, { name: 'El Subastador', quieta: 1, a: Math.PI / 2, alt: .62 }); this.st.lo = f.rondas.map((r, i) => this.obj('q_lote' + i, { x: this.st.o.x + (i - 1) * 2.1, z: this.st.o.z + 2.1 }, { r: 0, muda: 1, nb: 1, a: 0 })); this.st.ro = -1; this.st.P = []; },
      step(f, dt) {
        const S = this.st, w = this.w, p = w.p; S.g.an += dt; if (p.dead) return; if (!this.on) { if (D(p, S.c) < 9.5) { this.toca(); S.es = 1; } else return; } this.gx = null;
        if (S.es > 0) { if ((S.es -= dt) <= 0) { S.ro++; S.go = 0; S.tg = f.golpe * 1.15; const R = f.rondas[S.ro]; S.P = this.salen(S.c, Array(R.pujan).fill('pujador'), 4.5, 7); for (const m of S.P) { m.poco = 0; m.puja = 1; } this.salen(S.c, R.con, 6, 8.5); w.emit('lote', { o: S.lo[S.ro], x: S.lo[S.ro].x, z: S.lo[S.ro].z, n: R.n }); } return; }
        const R = f.rondas[S.ro], V = vivos(S.P); this.gx = S.re ? `El rematante tiene ${R.n}: quítaselo` : `Lote ${S.ro + 1} de ${f.rondas.length}: ${R.n}`;
        if (!V.length) { const o = S.lo[S.ro]; o.used = 1; w.emit('desierto', { o, x: o.x, z: o.z, re: S.re }); S.re = null; for (const m of S.P) m.puja = 0; S.es = 2.4; this.n = S.ro + 1; w.emit('fase', { m: this }); if (S.ro === f.rondas.length - 1) this.sigue(); return; }
        if (!S.re && (S.tg -= dt) <= 0) { S.tg = f.golpe; S.go++; S.g.w = S.g.wm = .5; S.g.atkN = (S.g.atkN || 0) + 1; w.emit('martillo', { n: S.go, x: S.o.x, z: S.o.z }); if (S.go >= 3) { const m = S.re = V.sort((a, b) => b.hp - a.hp)[0], o = S.lo[S.ro]; w.emit('adjudica', { o, x: m.x, z: m.z }); w.emit('quitar', { o }); m.lote = S.ro + 1; m.name = 'El Rematante'; m.mx *= R.hp; m.hp = m.mx; m.dmg *= R.dmg; m.r *= 1.2; m.sc *= 1.22; m.el = Math.max(1, m.el); if (R.mod) m.mods = [R.mod]; if (R.arm) m.d = { ...m.d, arm: R.arm }; m.lla = R.llama ? 2 : 0; m.tl = 1; for (const q of S.P) q.puja = 0; } }
        const m = S.re; if (m && !m.dead && m.lla && (m.tl -= dt) <= 0) { m.lla--; m.tl = 7; w.emit('campana', { x: m.x, z: m.z, m }); this.salen(m, ['ahogado', 'ahogado', 'estibador'], 3, 5); }
        if (S.g.w > 0) S.g.w -= dt;
      },
      fin() { const S = this.st, w = this.w; w.gente = w.gente.filter(g => g !== S.g); w.emit('burla', { x: S.g.x, z: S.g.z }); this.q.f[this.i + 1].en = { x: S.g.x, z: S.g.z + 2.6 }; },
      meta() { const p = this.w.p, S = this.st, m = vivos([...S.P, ...this.mo]).sort((a, b) => D(a, p) - D(b, p))[0]; return m ? { x: m.x, z: m.z } : { x: S.c.x, z: S.c.z, quieto: 3 }; },
    },
    // ---- haz: la luz del faro barre la costa. Quien queda a la vista se quema y llama a todos; las rocas y los cascos dan sombra
    haz: {
      ini(f) {
        const w = this.w, T = w.ter, c = this.centro(this.sala('fin')), o = this.st.o = this.obj('q_faro', { x: c.x, z: c.z - 1.5 }, { rs: 2.5, r: 4.8 }); w.haz = { ms: this, x: o.x, z: o.z, y: 6.95, a: rnd(TAU), w: f.ancho || .13, v: f.vel || .5, k: 1 };
        const M = T.rooms.filter(r => !r.side && !r.last).slice(1); for (const r of M) for (let i = 0; i < (f.sombras || 3); i++) { const s = this.sitio(r, 2.2, 5.5); this.obj(i % 2 ? 'q_sombra1' : 'q_sombra0', s, { rs: 1.1, r: 0, muda: 0, sm: 1.55 }); } this.st.lu = 0; this.st.cd = 0; },
      step(f, dt) {
        const w = this.w, p = w.p, H = w.haz, S = this.st; H.a += H.v * dt; if (!this.on) { if (D(p, w.ter.start) > 11) this.toca(); else return; } if (p.dead) return; S.cd -= dt; const l = enHaz(H, p) && !enSombra(w, H, p); H.da = l; this.gx = null;
        if (l) { S.lu += dt; w.lose(Math.max(w.C.life, w.C.shield) * .06 * dt); if (S.lu > .35 && S.cd <= 0) { S.cd = 4.2; w.emit('delata', { x: p.x, z: p.z }); for (const m of w.mobs) if (!m.dead && !m.hid && D(m, p) < 17) m.awake = 1; if (vivos(this.mo).length < 5) this.salen(p, pick(f.salen), 5, 7.5); } } else S.lu = 0; if (S.cd > 2.6) this.gx = f.visto;
        if (D(p, S.o) < 5.6) this.sigue();
      },
      fin() { const H = this.w.haz; H.v = 0; H.da = 0; },
      meta() { const o = this.st.o; return { x: o.x, z: o.z + 3.4 }; },
    },
    // ---- lente: el faro es tuyo. El haz va hacia donde miras y quema lo que toca
    lente: {
      ini(f) { const w = this.w, o = this.st.o = w.obj.find(o => o.ms === this && /^q_faro/.test(o.k)) || this.obj('q_faro', this.centro(this.sala('fin')), { rs: 2.5, r: 4.8 }); o.used = 0; o.ask = f.ask; o.r = 4.8; w.haz ||= { ms: this, x: o.x, z: o.z, y: 6.95, a: 0, w: .13, v: 0, k: 1 }; this.st.ola = -1; },
      usa(f, o) { if (this.st.ola >= 0) return; this.toca(); o.ask = null; this.st.ola = 0; this.st.to = 1.6; const H = this.w.haz; H.mio = 1; H.al = 26; this.w.emit('lente', { x: o.x, z: o.z }); },
      step(f, dt) {
        const S = this.st, w = this.w, p = w.p, H = w.haz, o = S.o; if (S.ola < 0 || p.dead) return; const L = vivos(w.mobs).filter(m => !m.hid && m.awake && D(m, o) < 26), t = p.act?.tg && !p.act.tg.dead ? p.act.tg : L.sort((a, b) => Math.abs(angd(Math.atan2(a.z - p.z, a.x - p.x), p.a)) - Math.abs(angd(Math.atan2(b.z - p.z, b.x - p.x), p.a)))[0], q = t && D(t, p) < 14 ? t : { x: p.x + Math.cos(p.a) * 6, z: p.z + Math.sin(p.a) * 6 };
        H.a += clamp(angd(Math.atan2(q.z - H.z, q.x - H.x), H.a), -2.1 * dt, 2.1 * dt); for (const m of L) if (enHaz(H, m, H.w + .03)) { m.cor = Math.min(m.cor || 0, 0); w.dot(m, 'f', m.mx * (m.el > 1 ? .03 : .085), .5, null); m.sl = Math.max(m.sl, .25); }
        this.gx = D(p, o) > 15 ? f.lejos : null; if (S.ola < f.olas.length && (S.to -= dt) <= 0) { S.to = f.cada; this.salen(o, f.olas[S.ola++], 9, 12); w.emit('ola', { x: o.x, z: o.z, n: S.ola }); }
        for (const m of this.mo) if (!m.dead && m.poco && D(m, p) > 16) { if ((m.lj = (m.lj || 0) + dt) > 6) { m.lj = 0; const e = w.ter.spot({ x: o.x, z: o.z, r: 9 }, 1); m.x = e.x; m.z = e.z; m.rise = 1; } }
        if (S.ola >= f.olas.length && !this.mo.some(m => !m.dead && m.poco)) this.sigue();
      },
      fin() { const H = this.w.haz; H.fin = 1; H.mio = 0; },
      meta() { const o = this.st.o; return this.st.ola < 0 ? { x: o.x, z: o.z, usa: o } : { x: o.x, z: o.z + 3, quieto: 4 }; },
    },
    // ---- cubierta: el oleaje inclina el barco y el cañón suelto corre de banda a banda. Hay que darle fuego cuando pasa por delante de la barricada
    cubierta: {
      ini(f) {
        const M = this.w.ter.rooms.filter(r => !r.side), i = clamp(f.sala < 0 ? M.length + f.sala : f.sala, 1, M.length - 2), r = M[i], c = this.centro(r), pu = this.st.pu = this.puerta(i + 1, 'q_barricada'), dx = pu.x - c.x, dz = pu.z - c.z, L = Math.hypot(dx, dz) || 1, nx = dx / L, nz = dz / L; // el cañón apunta a la barricada
        this.w.cub = { ms: this, x: c.x, z: c.z, r: r.r + .5, a: Math.atan2(nz, nx), nx, nz, t: 0, i: 0, can: { x: c.x, z: c.z, s: 0, v: 0 } }; this.st.c = c; this.st.o = this.obj('q_canon', { x: c.x, z: c.z }, { r: 2.5, muda: 1, nb: 1, fuera: 1, ask: f.ask }); this.st.cd = 0; this.st.am = Math.min(4.4, r.r * .52); const T = this.w.ter; this.obj('q_cubierta', c, { r: 0, muda: 1, nb: 1, a: Math.atan2(nx, nz), es1: (r.r + .6) / 8 }); for (let k = 0, m = Math.round(TAU * r.r / 2.5); k < m; k++) { const a = k / m * TAU; let d = 3; while (d < r.r + 1.6 && T.sdf(c.x + Math.cos(a) * d, c.z + Math.sin(a) * d) > .1) d += .15; if (d < r.r + 1.5) this.obj('q_borda', { x: c.x + Math.cos(a) * (d + .25), z: c.z + Math.sin(a) * (d + .25) }, { r: 0, muda: 1, nb: 1, a: Math.PI / 2 - a }); } this.st.o.a = Math.atan2(nx, nz); },
      step(f, dt) {
        const w = this.w, p = w.p, C = w.cub, S = this.st, k = C.can, o = S.o; if (!C) return; if (!this.on) { if (D(p, S.c) < 9) { this.toca(); this.salen(S.c, f.sale, 5, 7); } } C.t += dt; const W = TAU / f.vaiven, ph = C.t * W; C.i = Math.cos(ph); const s0 = k.s; k.s = S.am * Math.sin(ph); k.v = (k.s - s0) / Math.max(dt, .001); const px = -C.nz, pz = C.nx; k.x = C.x - C.nx * 1.2 + px * k.s; k.z = C.z - C.nz * 1.2 + pz * k.s; o.x = k.x; o.z = k.z; S.cd -= dt; o.ask = S.cd > 0 || this.fin ? null : f.ask; k.cd = S.cd;
        if (!this.on) return; const e = C.i * 1.15 * dt, T = w.ter; for (const m of [p, ...w.mobs]) { if (m.dead || m === p && (p.leap || p.dsh) || D(m, C) > C.r) continue; m.x += px * e; m.z += pz * e; T.push(m, .5); if (D(m, k) < 1.05 + (m.r || .4) && Math.abs(k.v) > 1.6 && w.t > (m.caT || 0)) { m.caT = w.t + 1.1; w.emit('atropella', { x: m.x, z: m.z }); if (m === p) w.hurt((w.C.life + w.C.shield) * .13, 'p', null); else castiga(w, m, .35); m.kx = px * Math.sign(k.v) * 6; m.kz = pz * Math.sign(k.v) * 6; } }
        if (Math.abs(k.v) > 2.6 && (S.tr = (S.tr || 0) - dt) <= 0) { S.tr = .5; w.emit('rueda', { x: k.x, z: k.z }); }
        if ((S.ts = (S.ts ?? f.cada) - dt) <= 0) { S.ts = f.cada; if (vivos(this.mo).length < 5) this.salen(S.c, f.sale, 5, 7.5); }
      },
      usa(f) { const w = this.w, C = w.cub, k = C.can, S = this.st; if (S.cd > 0) return; this.toca(); S.cd = f.carga; const b = Math.abs(k.s) < 1.3; w.emit('canonazo', { x: k.x, z: k.z, a: C.a, b, tx: S.pu.x, tz: S.pu.z }); for (const m of vivos(w.mobs)) { const u = (m.x - k.x) * C.nx + (m.z - k.z) * C.nz, v = Math.abs(-(m.x - k.x) * C.nz + (m.z - k.z) * C.nx); if (u > 0 && u < 24 && v < 1.15 + m.r) castiga(w, m, 1); } if (b) this.suma(); else this.salen(S.c, f.sale.slice(0, 1), 5, 7); },
      fin() { this.abre(this.st.pu); this.w.cub.fin = 1; this.st.o.ask = null; this.st.o.used = 1; },
      meta() { const C = this.w.cub, k = C.can, o = this.st.o, ok = Math.abs(k.s) < 1 && this.st.cd <= 0; return { x: C.x - C.nx * 2.6, z: C.z - C.nz * 2.6, usa: ok ? o : undefined, quieto: 1.2 }; },
    },
    // ---- tinajas: cada una que se rompe suelta calor y despierta a las estatuas que la rodean
    tinajas: {
      ini(f) { this.st.L = f.salas.map(s => { const c = this.centro(this.sala(s)), o = this.obj('q_tinaja', c, { ask: f.ask, r: 3, rs: 1.15 }), a0 = rnd(TAU); o.es = []; for (let i = 0; i < f.estatuas; i++) { const a = a0 + i / f.estatuas * TAU, e = { x: c.x + Math.cos(a) * 3.4, z: c.z + Math.sin(a) * 3.4 }; for (let j = 0; j < 10 && this.w.ter.push(e, 1); j++); o.es.push(this.obj('q_salestatua', e, { r: 0, rs: .5, a: Math.PI / 2 - a + rnd(-.3, .3) + Math.PI })); } return o; }); },
      usa(f, o) { if (!o.es) return; this.toca(); const w = this.w; o.used = 1; w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); w.emit('tinaja', { x: o.x, z: o.z }); const C = w.calor ||= { ms: this, n: 0, k: 0, t: 4 }; C.n++; o.es.forEach((e, i) => w.later(.5 + i * .35, () => { if (e.used) return; e.used = 1; w.emit('costra', { x: e.x, z: e.z, r: .5 }); w.emit('quitar', { o: e }); w.obj = w.obj.filter(q => q !== e); const m = this.mob('salado', e, i === 0 && C.n > 1 ? 1 : 0, { g: -o.id.length }); m.awake = 1; m.d = { ...m.d, xp: m.d.xp * .6 }; })); this.suma(); },
      step(f, dt) { calor(this.w, dt); },
      meta() { const p = this.w.p, o = this.st.L.filter(o => !o.used).sort((a, b) => D(a, p) - D(b, p))[0]; return o && { x: o.x, z: o.z, usa: o }; },
    },
    // ---- marineros: se abren las jaulas y vienen contigo. Caen, pero no mueren: hay que levantarlos. Acaba cuando llegáis todos a la salida
    marineros: {
      ini(f) { const M = this.w.ter.rooms.filter(r => !r.last), sd = M.filter(r => r.side), L = [...sd, ...M.slice(1)].filter((r, i, a) => a.indexOf(r) === i); this.st.L = Array.from({ length: f.num }, (_, i) => this.obj('q_jaulam', this.sitio(L[Math.floor((i + .5) * L.length / f.num) % L.length], 3), { ask: f.ask, r: 2.7, rs: 1.05 })); this.st.G = []; this.st.L.forEach((o, i) => { const g = o.g = this.persona(['npc8', 'npc9', 'npc10'][i % 3], o, { name: f.nombres[i], quieta: 1, a: Math.PI / 2, alt: .06 }); }); this.st.de = this.centro(this.sala('fin')); },
      usa(f, o) { this.toca(); const w = this.w, i = this.st.G.length; o.used = 1; w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); const g = o.g; g.quieta = 0; g.alt = 0; g.x = o.x + .4; g.z = o.z + 1.3; g.mx = w.C.life * .9 + 50; g.r = .45; g.hp = g.mx; this.st.G.push(g); this.n = i + 1; w.emit('fase', { m: this }); w.later(.8, () => { if (!this.fin) this.salen(o, f.sale, 4, 6); }); },
      step(f, dt) {
        const w = this.w, p = w.p, S = this.st, T = w.ter; let aviso = null; S.G.forEach((g, i) => { g.an += dt; g.mv = 0; if (caido.call(this, g, dt, f)) { if (g.ca) aviso = this.gx; return; } if (p.dead) return; const q = D(g, p), lleg = S.G.length === f.num && D(g, S.de) < 5; if (lleg || q < 2.2 + i * .8) return; if (q > 24) { const e = { x: p.x, z: p.z }; T.push(e, 1); g.x = e.x; g.z = e.z; return; } anda(w, g, T, p, Math.min(4.6, 3.4 + q * .12), dt); });
        this.gx = aviso || (S.G.length === f.num ? f.lleva : null); if (S.G.length === f.num && S.G.every(g => !g.ca && D(g, S.de) < 7.5)) this.sigue();
      },
      fin() { for (const g of this.st.G) { g.quieta = 1; g.mv = 0; } },
      meta() { const p = this.w.p, S = this.st, g = S.G.find(g => g.ca); if (g) return { x: g.x, z: g.z, quieto: 1.2 }; const o = S.L.filter(o => !o.used).sort((a, b) => D(a, p) - D(b, p))[0]; return o ? { x: o.x, z: o.z, usa: o } : { x: S.de.x, z: S.de.z, quieto: 2 }; },
    },
    // ---- rastro: por donde huyó quedan tablas rotas y baba. Termina al llegar a donde se esconde
    rastro: {
      ini(f) { const w = this.w, T = w.ter, A = this.hu || w.p, B = this.st.B = this.centro(this.sala(f.sala)), nav = nave(T, B), q = { x: A.x, z: A.z }; this.st.L = []; for (let i = 0, d = 0; i < 160 && D(q, B) > 3; i++) { const v = nav.dir(q.x, q.z), a = v ? Math.atan2(v[1], v[0]) : Math.atan2(B.z - q.z, B.x - q.x); q.x += Math.cos(a) * .5; q.z += Math.sin(a) * .5; T.push(q, .8); if ((d += .5) >= 2.7) { d = 0; this.st.L.push(this.obj(this.st.L.length % 3 === 2 ? 'q_rastro1' : 'q_rastro0', { x: q.x + rnd(-.4, .4), z: q.z + rnd(-.4, .4) }, { r: 0, muda: 1, nb: 1, a: Math.PI / 2 - a })); } } this.on = 1; },
      step() { if (D(this.w.p, this.st.B) < 10.5) { this.q.f[this.i + 1].en = this.st.B; this.sigue(); } },
      meta() { return { x: this.st.B.x, z: this.st.B.z }; },
    },
  });
  // decidir delante de un objeto en vez de una persona
  const E = FASE.elegir, ini = E.ini, step = E.step; E.ini = function (f) { if (!f.o) return ini.call(this, f); const s = this.centro(this.sala(f.sala)); this.st.g = this.obj(f.o, s, { ask: f.ask, r: 3.4, rs: 1.5 }); this.w.ge2 = 1; };
  E.step = function (f, dt) { calor(this.w, dt); if (!f.o) return step.call(this, f, dt); if (!this.on && D(this.st.g, this.w.p) < 7) this.toca(); }; E.usa = function (f) { this.w.emit('elegir', { m: this, f }); };
}
// calor suelto: cuanto más verano hay fuera, más a menudo el aire arde donde estás
function calor(w, dt) { const C = w.calor, p = w.p; if (!C || p.dead) return; C.k = Math.min(1, C.k + dt * .4); if ((C.t -= dt) > 0) return; C.t = Math.max(3.4, 7.6 - C.n * 1.3); const n = C.n > 2 ? 2 : 1; for (let i = 0; i < n; i++) { const a = rnd(TAU), d = i ? rnd(2.5, 4) : 0, x = p.x + Math.cos(p.a) * (p.mv || 0) * .45 + Math.cos(a) * d, z = p.z + Math.sin(p.a) * (p.mv || 0) * .45 + Math.sin(a) * d; if (w.ter.sdf(x, z) > .2) w.tele({ sh: 'circle', x, z, r: 2, d: 1.15 + i * .2, dmg: Math.max(w.C.life, w.C.shield) * .13, e: 'f', bochorno: 1 }); } }
