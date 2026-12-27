// Fases de Los Pararrayos. `this` es la misión (mision.js); aquí no se dibuja nada.
// w.torm es la tormenta: cada pocos segundos cae un rayo en lo más alto que haya cerca (un mástil subido, la vara del Capellán o tú). M: mástiles con su altura h (0–1) y a la que van, hh.
import { rnd, clamp } from './rng.js';
import { MOBS } from './data.js';
import { castiga } from './mision2.js';
const D = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), vivos = L => L.filter(m => !m.dead);
export const CADA = 5.4, AVISO = 1.7, FIJO = .5, LEJOS = 17;
const vida = w => w.C.life + w.C.shield;
export function abre(ms) { const w = ms.w; return w.torm ||= { ms, t: 4, M: [], b: null, n: 0 }; }
export function mastil(ms, s, h, o = {}) { const T = abre(ms), m = ms.obj('q_mastil', s, { r: 2.5, rs: .75, h, hh: h, a: 0, ...o }); T.M.push(m); return m; }
// adónde va el próximo rayo. Solo compiten los mástiles de la sala en la que estás. La altura de un mástil cuenta si está a medio subir o más; el dueño (el Capellán) gana a quien va a pie
function alto(T, w) { const p = w.p; let b = { k: 'yo', x: p.x, z: p.z }, a = 0; if (T.cap && !T.cap.dead && !(T.cap.st > 0) && D(T.cap, p) < LEJOS) { b = { k: 'cap', o: T.cap }; a = .5; } const cs = T.M.filter(o => o.sala).map(o => o.sala).sort((x, y) => D(x.r, p) - x.r.r - D(y.r, p) + y.r.r)[0]; for (const o of T.M) if ((!o.sala || o.sala === cs) && o.h * (o.k2 || 1) > Math.max(.45, a) && D(o, p) < LEJOS) { a = o.h * (o.k2 || 1); b = { k: 'mastil', o }; } return b; }
export function tormenta(ms, dt, da) {
  const w = ms.w, T = w.torm, p = w.p; if (!T) return; for (const o of T.M) if (o.h !== o.hh) { const d = o.hh - o.h, v = dt * (o.vel || .85); o.h = Math.abs(d) <= v ? o.hh : o.h + Math.sign(d) * v; if (o.h === o.hh) w.emit('mastiltope', { x: o.x, z: o.z, h: o.h }); }
  if (w.calm || p.dead || T.quieta) { T.b = null; return; } const t0 = T.t; T.t -= dt;
  if (T.t < AVISO && T.t > FIJO) { const b = alto(T, w); if (!T.b || T.b.k !== b.k || T.b.o !== b.o) w.emit('carga', { x: (b.o || p).x, z: (b.o || p).z, yo: b.k === 'yo' }); T.b = b; }
  // a pie no se escapa del rayo, se esquiva: medio segundo antes queda fijado el sitio donde estabas
  if (T.b?.k === 'yo' && t0 > FIJO && T.t <= FIJO) { T.b.fijo = 1; T.b.x = p.x; T.b.z = p.z; }
  if (T.t > 0 || !T.b) return; const b = T.b; T.b = null; T.n++; T.t = CADA;
  if (b.k === 'yo') { w.emit('rayocae', { x: b.x, z: b.z, y: 0 }); if (D(b, p) < 1.75 && !p.leap) w.hurt(vida(w) * .24, 'l', null); for (const m of w.mobs) if (D(m, b) < 1.75 + m.r) castiga(w, m, .4); }
  else if (b.k === 'cap') { w.emit('rayocae', { x: b.o.x, z: b.o.z, y: 2.6, cap: 1 }); da?.(null, b.o); }
  else { const o = b.o; w.emit('rayocae', { x: o.x, z: o.z, y: 1.3 + 4.1 * o.h, o }); if (D(o, p) < 2.7 && p.inv <= 0 && !p.leap) w.hurt(vida(w) * .13, 'l', null); for (const m of w.mobs) if (!m.dead && !m.hid && D(m, o) < 3.6 + m.r) { castiga(w, m, .5); m.st = Math.max(m.st, m.boss ? 0 : m.el > 1 ? .7 : 1.4); w.emit('calambre', { x: o.x, z: o.z, bx: m.x, bz: m.z }); } da?.(o); }
}
const gira = (ms, o, hh) => { o.hh = hh; o.ask = null; ms.w.emit('torno', { x: o.x, z: o.z, sube: hh > o.h }); };
const quieta = o => o.h === o.hh;
export function fases4(FASE) {
  Object.assign(FASE, {
    // ---- mástiles: en cada sala, el de la botella tiene que quedar el más alto. Los demás le ganan y hay que bajarlos; en la última sala un sacristán los vuelve a subir
    mastiles: {
      ini(f) {
        const w = this.w; this.st.pu = this.puerta(f.reja, f.rejaK); this.st.L = f.salas.map((s, i) => {
          const r = this.sala(s), e = this.fondo(r), c = this.centro(r), b = { x: e.x, z: Math.min(e.z + .6, c.z - 2.2) }; for (let k = 0; k < 8; k++) w.ter.push(b, 1.6); const S = { r, c, i, n: 0 };
          S.o = mastil(this, b, 0, { sala: S, bueno: 1 }); const q = { x: b.x + 2.0, z: b.z + .5 }; for (let k = 0; k < 8; k++) w.ter.push(q, 1); if (D(q, b) < 1.6) q.x = b.x - 2.0; S.bo = this.obj('q_botella', q, { r: 0, nb: 1, muda: 1 });
          S.A = Array.from({ length: f.altos[i] || 0 }, () => mastil(this, this.sitio(r, 3, 4.8), 1, { sala: S, k2: 1.2, ask: f.bajar })); S.o.ask = f.subir; return S; }); w.torm.t = 5; },
      usa(f, o) { const S = o.sala; if (!S || S.fin || !quieta(o)) return; this.toca(); gira(this, o, o.hh > .5 ? 0 : 1); S.tc = 7; if (!S.sal) { S.sal = 1; this.w.later(.6, () => { if (!this.fin) this.salen(S.c, f.sale.slice(0, 2 + (S.i > 0)), 4, 7); }); } },
      step(f, dt) {
        const w = this.w, p = w.p, L = this.st.L; if (!this.on) { if (L.some(S => D(S.r, p) < S.r.r + 2)) this.toca(); }
        for (const S of L) for (const o of [S.o, ...S.A]) o.ask = S.fin || !quieta(o) ? null : o.hh > .5 ? f.bajar : f.subir;
        // un sacristán que siga en pie en la última sala vuelve a subir lo que has bajado
        const U = L.at(-1); if (U.sal && !U.fin && !p.dead && U.A.length > 1) { const s = vivos(w.mobs).find(m => m.k === 'sacristan' && m.awake && !(m.st > 0) && D(m, U.r) < U.r.r + 2), o = U.A.find(o => o.hh < .5 && quieta(o)); if (s && o) { if ((U.tc -= dt) <= 0) { U.tc = 11; s.w = s.wm = .9; s.a = Math.atan2(o.z - s.z, o.x - s.x); s.atkN = (s.atkN || 0) + 1; w.emit('llama', { x: s.x, z: s.z, bx: o.x, bz: o.z }); o.hh = 1; o.ask = null; } } }
        if (this.on) tormenta(this, dt, o => { const S = o?.sala; if (!S || !o.bueno || S.fin) return; S.fin = 1; S.bo.used = 1; for (const q of S.A) { q.hh = 0; } w.emit('qobj', { x: S.bo.x, z: S.bo.z, k: 'q_botella', id: this.q.id }); w.emit('llena', { x: S.bo.x, z: S.bo.z, bx: o.x, bz: o.z }); this.suma(); });
        if (this.f !== f || this.fin) return; const S = L.find(S => !S.fin && D(S.r, p) < S.r.r + 2), B = w.torm.b; this.gx = B?.k === 'yo' ? f.yo : B?.o && !B.o.bueno ? f.otro : S && S.o.h > .9 && !S.A.some(o => o.h > .4) ? f.espera : null; },
      fin(f) { this.abre(this.st.pu); this.w.emit('chispazo', { x: this.st.pu.x, z: this.st.pu.z, L: this.st.L.map(S => [S.bo.x, S.bo.z]) }); },
      meta() { const p = this.w.p, S = this.st.L.filter(S => !S.fin).sort((a, b) => D(a.o, p) - D(b.o, p))[0]; if (!S) return; const a = S.A.find(o => o.hh > .5); if (a) return { x: a.x, z: a.z, usa: a }; if (S.o.hh < .5) return { x: S.o.x, z: S.o.z, usa: S.o }; const d = D(S.o, S.c) || 1; return { x: S.o.x + (S.c.x - S.o.x) / d * 4.4, z: S.o.z + (S.c.z - S.o.z) / d * 4.4, quieto: 1.4 }; },
    },
    // ---- capellán: cada rayo que cae en su vara le da coraza y golpes de más. Un mástil subido a su lado se los quita y lo deja aturdido; el mástil se funde y vuelve a bajar
    capellan: {
      ini(f) {
        FASE.matar.ini.call(this, f); const S = this.st, w = this.w, m = S.m = S.L[0], c = S.c = this.centro(this.sala(f.sala)), T = abre(this); T.cap = m; T.t = 4; m.cap = 1; m.rayos = 1; m.d = { ...m.d, atk: 2.5, range: 9.5 }; S.hp = m.hp; const a0 = rnd(6.28);
        S.P = [0, 1, 2].map(i => { const a = a0 + i * 2.094; let s = null; for (let d = 6.2; d > 3 && !s; d -= .4) { const q = { x: c.x + Math.cos(a) * d, z: c.z + Math.sin(a) * d }; if (w.ter.sdf(q.x, q.z) > 1.7) s = q; } s = this.lejosReja(this.sala(f.sala), s || { x: c.x + Math.cos(a) * 3, z: c.z + Math.sin(a) * 3 }); return mastil(this, s, 0, { arena: 1 }); }); },
      usa(f, o) { if (!o.arena || !quieta(o) || o.hh > .5) return; this.toca(); gira(this, o, 1); if (this.w.torm.t > 3.2) this.w.torm.t = 3.2; },
      step(f, dt) {
        const S = this.st, w = this.w, m = S.m, T = w.torm; for (const o of S.P) { if (o.cae > 0 && (o.cae -= dt) <= 0) o.hh = 0; o.ask = !m.dead && !(o.cae > 0) && quieta(o) && o.hh < .5 ? f.subir : null; }
        // la coraza: cada rayo tragado devuelve parte del daño
        if (!m.dead) { if (m.hp < S.hp && m.rayos > 0) m.hp += (S.hp - m.hp) * (.22 + .16 * m.rayos); S.hp = m.hp; if (m.awake && m.w > 0 && S.an !== m.atkN && m.rayos > 0 && !w.p.dead) { S.an = m.atkN; for (let i = 0; i < m.rayos; i++) { const a = rnd(6.28), d = rnd(1.9, 3.6), x = w.p.x + Math.cos(a) * d, z = w.p.z + Math.sin(a) * d; if (w.ter.sdf(x, z) > .2) w.tele({ sh: 'circle', x, z, r: 1.6, d: m.wm + .35 + i * .22, dmg: m.dmg * .8, e: 'l', src: m }); } } }
        T.quieta = !m.awake || m.dead; tormenta(this, dt, (o, cap) => {
          if (cap) { m.rayos = Math.min(3, m.rayos + 1); m.hp = Math.min(m.mx, m.hp + m.mx * .03); S.hp = m.hp; w.emit('traga', { x: m.x, z: m.z, n: m.rayos }); return; }
          o.cae = 1.1; if (!m.dead && D(o, m) < 8) { const n = m.rayos; m.rayos = 0; m.st = Math.max(m.st, 2.8); m.w = 0; m.stg = 1; w.emit('suelta', { x: m.x, z: m.z, bx: o.x, bz: o.z, n }); w.emit('stagger', { x: m.x, z: m.z, r: m.r, id: m.id }); } });
        if (this.f !== f || this.fin) return; FASE.matar.step.call(this, f, dt); if (this.f === f) this.gx = m.awake && !m.rayos ? f.libre : T.b?.k === 'yo' ? null : null; },
      cae(f, m) { FASE.matar.cae.call(this, f, m); },
      fin() { const w = this.w; for (const o of this.st.P) { o.ask = null; o.hh = 0; } w.torm.quieta = 1; w.torm.b = null; w.escampa = 1; w.emit('escampa', { x: w.p.x, z: w.p.z }); },
      meta() { const S = this.st, m = S.m, p = this.w.p; if (m.dead) return; if (m.awake && m.rayos > 0 && !S.P.some(o => o.hh > .5)) { const o = S.P.filter(o => o.ask).sort((a, b) => D(a, p) - D(b, p))[0]; if (o) return { x: o.x, z: o.z, usa: o }; } return { x: m.x, z: m.z }; },
    },
  });
}
