// Motor de misiones por fases. Sirve igual para principales y secundarias: cada misión es una lista de fases (`f` en story.js)
// y cada tipo de fase es una entrada de FASE. No dibuja nada: emite eventos y deja objetos en w.obj, enemigos en w.mobs y personas en w.gente.
// Regla de Jan: solo se falla muriendo. Al morir, la misión empezada vuelve a su primera fase; lo ya cobrado no se pierde.
import { MOBS, mobHp, mobDmg } from './data.js';
import { rnd, ri, pick, clamp } from './rng.js';
import { fases2 } from './mision2.js';
import { fases3 } from './mision3.js';
import { REGLAS } from './zonas/reglas.js';
const TAU = Math.PI * 2, D = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
let OID = 1;
export class Mision {
  constructor(w, q, padre) { this.w = w; this.q0 = q; this.q = { ...q, f: q.f.map(x => ({ ...x })) }; this.padre = padre; this.i = 0; this.n = 0; this.ob = []; this.mo = []; this.ge = []; this.pu = []; this.on = 0; this.fin = 0; this.hi = []; }
  get f() { return this.q.f[this.i]; }
  // salas del camino principal, contadas desde la entrada; en negativo, desde el final. 'lado' busca una sala lateral
  sala(s = 1) { const R = this.w.ter.rooms, M = R.filter(r => !r.side); if (s === 'fin') return this.w.ter.end; if (s === 'lado') { const L = R.filter(r => r.side); return L.length ? L[(this.q.id.charCodeAt(1) || 0) % L.length] : M[Math.min(M.length - 1, 2)]; } return M[clamp(s < 0 ? M.length + s : s, 1, M.length - 1)]; }
  // hueco libre de la sala, lejos de otras piezas de misión
  // nunca al lado ni al otro lado de una reja cercana a la sala: lo que quede así vuelve hacia el centro
  lejosReja(r, s) { for (let v = 0; v < 4; v++) { let ok = 1; for (const p of this.w.puertas) { if (D(p, r) > r.r + 6) continue; const L = Math.sign((r.x - p.x) * p.nx + (r.z - p.z) * p.nz) || -1, u = ((s.x - p.x) * p.nx + (s.z - p.z) * p.nz) * L, l = Math.abs((s.x - p.x) * p.nz - (s.z - p.z) * p.nx); if (u < 3.2 && l < 7) { ok = 0; s.x += p.nx * L * (3.4 - u); s.z += p.nz * L * (3.4 - u); for (let i = 0; i < 12 && this.w.ter.push(s, 1.4); i++); } } if (ok) break; if (v === 2) { const c = this.w.ter.rooms.indexOf(r) >= 0 ? r : s; s.x = c.x; s.z = c.z; } } return s; }
  sitio(r, pad = 2.6, sep = 4.5) { let b = null, bd = -1; for (let i = 0; i < 24; i++) { const s = this.lejosReja(r, this.w.ter.spot(r, pad)), d = Math.min(99, ...this.w.obj.filter(o => !o.used).map(o => D(o, s))); if (d > sep) return s; if (d > bd) { bd = d; b = s; } } return b; }
  centro(r) { const s = { x: r.x, z: r.z }; for (let i = 0; i < 30 && this.w.ter.push(s, 3); i++); return s; }
  // contra la pared del fondo de la sala, mirando a la cámara
  // (sin salirse de la sala ni acercarse a una reja: si el paso sale hacia el fondo, la pieza podía acabar al otro lado y dejar la misión sin salida)
  fondo(r) { const s = this.lejosReja(r, this.centro(r)), T = this.w.ter, P = this.w.puertas.filter(p => D(p, r) < r.r + 6), lado = (p, x, z) => (x - p.x) * p.nx + (z - p.z) * p.nz, L = P.map(p => Math.sign(lado(p, r.x, r.z)) || -1); for (let i = 0; i < 40 && T.sdf(s.x, s.z - .4) > 1.5 && Math.hypot(s.x - r.x, s.z - .4 - r.z) < r.r + .5 && P.every((p, j) => lado(p, s.x, s.z - .4) * L[j] > 3.4); i++) s.z -= .4; return s; }
  obj(k, s, o = {}) { const e = { id: 'm' + OID++, x: s.x, z: s.z, k, r: 2.6, q: this.q.id, ms: this, ...o }; this.w.obj.push(e); this.ob.push(e); return e; }
  mob(k, s, el = 0, o = {}) { const w = this.w, m = w.mob(k, s.x, s.z, el, o.g ?? 0); for (let i = 0; i < 10 && w.ter.push(m, m.r); i++); m.ms = this; if (o.name) { m.name = o.name; m.mods = o.mods || []; } if (o.hp) { m.mx *= o.hp; m.hp = m.mx; } m.dmg *= (o.dmg || 1) * 1.2; if (o.sc) { m.r *= o.sc / m.sc; m.sc = o.sc; } if (o.sale) { m.awake = 1; m.rise = 1.15; w.emit('rise', { x: m.x, z: m.z }); } this.mo.push(m); return m; }
  // los que salen alrededor de un punto; poca experiencia para que no compense repetir la misión muriendo
  salen(c, L, r0 = 3.2, r1 = 5, o = {}) { const g = -OID++, a0 = rnd(TAU); return L.map((k, i) => { const T = this.w.ter; let e = c; for (let j = 0; j < 14; j++) { const a = a0 + i / L.length * TAU + rnd(.5) + j * .7, d = rnd(r0, r1) * (1 - j * .035), q = { x: c.x + Math.cos(a) * d, z: c.z + Math.sin(a) * d }; if (T.sdf(q.x, q.z) > .9 && T.los(q.x, q.z, c.x, c.z)) { e = q; break; } } const m = this.mob(k, e, 0, { sale: 1, g, ...o }); m.d = { ...m.d, xp: m.d.xp * .5 }; m.poco = 1; return m; }); }
  persona(k, s, o) { const w = this.w, g = { id: 90000 + OID++, k, per: 1, x: s.x, z: s.z, a: rnd(TAU), d: { el: 'p', k: 'melee' }, sc: 1, r: .5, el: 0, mods: [], mv: 0, st: 0, w: 0, an: 0, hp: 1, mx: 1, awake: 1, ...o }; w.gente.push(g); this.ge.push(g); return g; }
  // reja que cierra el paso entre dos salas. Se comprueba por el lado del que vienes, así que ni un salto la cruza
  puerta(i, k = 'q_reja') { const M = this.w.ter.rooms.filter(r => !r.side), j = clamp(i < 0 ? M.length + i : i, 1, M.length - 1), a = M[j - 1], b = M[j], L = D(a, b) || 1, nx = (b.x - a.x) / L, nz = (b.z - a.z) / L, t = clamp((a.r + (L - b.r - a.r) / 2) / L, .3, .7); const p = { x: a.x + (b.x - a.x) * t, z: a.z + (b.z - a.z) * t, nx, nz, w: 6.2 }; p.o = this.obj(k, p, { a: Math.atan2(nx, nz), nb: 1, q: undefined, muda: 1, r: 0 }); this.w.puertas.push(p); this.pu.push(p); return p; }
  abre(p) { if (p.ab) return; p.ab = 1; this.w.puertas = this.w.puertas.filter(q => q !== p); p.o.used = 1; this.w.emit('puerta', { o: p.o, x: p.x, z: p.z }); }
  empieza() { this.n = 0; this.t = 0; this.st = {}; FASE[this.f.k].ini?.call(this, this.f); this.w.paso(); }
  // texto que se lee arriba a la izquierda: qué hay que hacer ahora
  guia() { const f = this.f; if (this.fin || !f) return null; if (f.k === 'varios') return [f.t + ` ${this.st.h.filter(h => h.fin).length}/${f.de.length}`, ...(this.on ? this.st.h.filter(h => !h.fin && h.on).map(h => h.guia()?.[0]).filter(Boolean) : [])]; const g = this.gx || (!this.on && this.q.main !== 1 ? this.q.t : f.t), N = f.num > 1 && f.k !== 'buscar' && !(this.gx) && (this.on || this.i) ? ` ${this.n}/${f.num}` : ''; return [g + N]; }
  // punto al que hay que ir: lo usan el mapa y el bot de pruebas. usa: objeto que pulsar; quieto: quedarse cerca
  meta() { if (this.fin) return null; return FASE[this.f.k].meta?.call(this, this.f) || null; }
  toca() { if (!this.on) { this.on = 1; this.w.emit('fase', { m: this }); } }
  suma(n = 1) { this.toca(); this.n += n; this.w.emit('fase', { m: this }); if (this.n >= (this.f.num || 1)) this.sigue(); }
  sigue() { if (this.fin) return; FASE[this.f.k].fin?.call(this, this.f); this.gx = null; this.on = 1; this.i++; if (this.i >= this.q.f.length) { this.fin = 1; this.i = this.q.f.length - 1; if (this.padre) this.padre.hija(this); else this.w.cumple(this); return; } this.empieza(); this.w.emit('fase', { m: this, nueva: 1 }); }
  step(dt) { if (this.fin) return; this.t += dt; FASE[this.f.k].step?.call(this, this.f, dt); }
  usa(o) { if (o.used || this.fin) return; const F = FASE[this.f.k]; if (o.f2) return o.f2(o); F.usa?.call(this, this.f, o); }
  elige(f, i) { FASE.elegir.elige.call(this, f, i); }
  cae(m) { if (!this.fin) FASE[this.f.k].cae?.call(this, this.f, m); }
  golpe(a) { if (!this.fin) FASE[this.f.k].golpe?.call(this, this.f, a); }
  hija() { if (this.f.k !== 'varios') return; this.w.emit('fase', { m: this, nueva: 1 }); this.w.emit('sello', { x: this.w.p.x, z: this.w.p.z }); if (this.st.h.every(h => h.fin)) this.sigue(); }
  // (una fase `fija` no se pierde: contra el jefe solo se repite el jefe)
  // muerte del héroe: se retira todo lo suyo y se vuelve a la primera fase
  tras() { const w = this.w; if (this.fin || (!this.on && !this.i) || this.f.fija) return; this.limpia(); this.q.f = this.q0.f.map(x => ({ ...x })); this.i = 0; this.on = 0; this.op = null; this.gx = null; this.empieza(); w.emit('fase', { m: this }); }
  limpia() { const w = this.w; for (const h of this.hi) h.limpia(); this.hi = []; const S = new Set(this.ob), M = new Set(this.mo), P = new Set(this.pu); for (const o of S) { o.used = 1; w.emit('quitar', { o }); } w.obj = w.obj.filter(o => !S.has(o)); w.mobs = w.mobs.filter(m => !M.has(m)); w.gente = w.gente.filter(g => g.ms_ !== this && !this.ge.includes(g)); w.puertas = w.puertas.filter(p => !P.has(p)); if (w.luz?.ms === this) w.luz = null; for (const k of ['marea', 'haz', 'cub', 'calor', 'viento', 'eco', 'torm', 'gig']) if (w[k]?.ms === this) { w[k].fin = 1; if (k !== 'marea' && k !== 'haz' && k !== 'calor') w[k] = null; } w.duelo = null; w.p.hueso = null; if (w.bossM && M.has(w.bossM)) w.bossM = null; this.ob = []; this.mo = []; this.ge = []; this.pu = []; }
}
const vivos = L => L.filter(m => !m.dead);
export const FASE = {
  // ---- activar objetos. dur: hay que quedarse al lado mientras se hace; amb: cuántos salen; trampa: el que se levanta contra ti
  usar: {
    ini(f) { if (f.reja) this.st.pu = this.puerta(f.reja, f.rejaK); const M = this.w.ter.rooms.filter((r, i) => i && !r.last), n = f.num || 1, sd = M.filter(r => r.side), L = f.salas ? f.salas.map(s => this.sala(s)) : n > 1 ? M : [...sd, ...M.slice(M.length >> 1), ...M]; this.st.L = []; for (let i = 0; i < n; i++) { const r = f.salas ? L[i % L.length] : n > 1 ? L[Math.min(L.length - 1, Math.floor((i + .5) * L.length / n))] : L[0]; this.st.L.push(this.obj(f.o, f.centro === 'fondo' ? this.fondo(r) : f.centro ? this.centro(r) : this.sitio(r, f.pad || 3), { ask: f.ask, r: f.r || 2.6, rs: f.rs })); } if (f.trampa) this.st.tr = ri(0, n - 1); },
    usa(f, o) {
      this.toca(); const w = this.w; if (f.dur) { if (o.gira) return; o.gira = 1; o.pr = 0; o.ask0 = o.ask; o.ask = null; w.emit('gira', { o, x: o.x, z: o.z }); this.salen(o, FASE.usar.amb.call(this, f), 5, 7.5); this.st.sig = this.t + 2.6; return; }
      FASE.usar.hecho.call(this, f, o); },
    amb(f, n = f.amb) { const L = f.sale || this.w.b.mobs.filter(k => MOBS[k].hp < 3); return Array.from({ length: n || 0 }, () => pick(L)); },
    hecho(f, o) { const w = this.w; o.used = 1; o.at = w.t; w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); const i = this.st.L.indexOf(o); w.later(.7, () => { if (this.fin && !f.amb) return; if (i === this.st.tr) { const T = f.trampa, m = this.mob(T.mob, { x: o.x + 1.6, z: o.z + 1 }, 2, { name: T.name, sc: T.sc, hp: T.hp, sale: 1, g: -OID++ }); w.emit('burla', { x: m.x, z: m.z }); } if (f.amb && !f.dur) this.salen(o, FASE.usar.amb.call(this, f, i === this.st.tr ? f.amb - 1 : f.amb)); }); this.suma(); },
    step(f, dt) { if (!f.dur) return; const p = this.w.p; for (const o of this.st.L) if (o.gira && !o.used) { const c = D(o, p) < 4.2 && !p.dead; if (c) { o.pr += dt; this.gx = null; } else this.gx = f.lejos; o.act = c; if ((o.tk = (o.tk || 0) - dt) <= 0 && c) { o.tk = .55; this.w.emit('gira', { o, x: o.x, z: o.z }); } if (c && f.mas && this.t > this.st.sig && vivos(this.mo).length < 5) { this.st.sig = this.t + 3.4; this.salen(o, FASE.usar.amb.call(this, f, 1), 5, 7.5); } if (o.pr >= f.dur) { this.gx = null; FASE.usar.hecho.call(this, f, o); } } },
    fin() { if (this.st.pu) this.abre(this.st.pu); },
    meta(f) { const p = this.w.p, L = this.st.L.filter(o => !o.used), g = L.find(o => o.gira); if (g) return { x: g.x, z: g.z, quieto: 2.4 }; const o = L.sort((a, b) => D(a, p) - D(b, p))[0]; return o && { x: o.x, z: o.z, usa: o }; },
  },
  // ---- matar a alguien concreto. campana: levanta a los caídos de su grupo mientras viva. hasta: al llegar a esa vida huye y acaba la fase
  matar: {
    ini(f) { const s = f.en || (f.sala ? this.centro(this.sala(f.sala)) : this.centro(this.sala(2))), g = -OID++; const L = this.st.L = []; for (let i = 0; i < (f.num || 1); i++) { const e = f.num > 1 ? this.sitio(this.sala(f.sala), 2) : s; const k = Array.isArray(f.mob) ? f.mob[i % f.mob.length] : f.mob; L.push(this.mob(k, e, f.el ?? 2, { name: Array.isArray(f.name) ? f.name[i] : f.name, sc: f.sc, hp: f.hp, dmg: f.dmg, mods: f.mods, g, sale: f.sale })); } this.st.co = (f.con || []).flatMap(([k, n]) => Array.from({ length: n }, () => { const a = rnd(TAU), d = rnd(2, 4), m = this.mob(k, { x: s.x + Math.cos(a) * d, z: s.z + Math.sin(a) * d }, 0, { g, sale: f.sale }); return m; })); this.st.tc = 3; },
    step(f, dt) {
      const L = vivos(this.st.L), w = this.w; if (!this.on && this.st.L.some(m => m.awake)) this.toca();
      if (f.campana && L[0]?.awake && !w.p.dead) { const m = L[0]; for (const c of this.st.co) if (c.dead) c.dt = Math.min(c.dt, 3); if (m.fz > 0 || m.st > 0) return; if ((this.st.tc -= dt) <= 0) { const C = this.st.co.filter(c => c.dead && c.dt > .9 && D(c, m) < 22).slice(0, 2); this.st.tc = C.length ? 5.2 : 1.2; if (C.length) { w.emit('campana', { x: m.x, z: m.z, m }); w.later(.9, () => { for (const c of C) if (c.dead && !m.dead) { c.dead = 0; c.dt = 0; c.hp = c.mx * .6; c.rise = 1.15; c.kx = c.kz = 0; c.st = c.fz = c.bu = c.bl = 0; c.w = 0; c.awake = 1; c.sinB = 1; c.d = { ...c.d, xp: 0 }; w.emit('rise', { x: c.x, z: c.z }); } }); } } }
      if (f.hasta && L[0] && L[0].hp < L[0].mx * f.hasta) { const m = L[0]; m.dead = 1; w.mobs = w.mobs.filter(q => q !== m); this.hu = { x: m.x, z: m.z }; w.emit(f.huye === 'cava' ? 'cava' : 'paja', { x: m.x, z: m.z, huye: 1, r: m.r }); this.st.L = []; for (const c of vivos(this.st.co)) c.awake = 1; this.sigue(); } },
    cae(f, m) { if (this.st.L.includes(m)) this.suma(); },
    meta() { const p = this.w.p, m = vivos(this.st.L).sort((a, b) => D(a, p) - D(b, p))[0]; return m && { x: m.x, z: m.z }; },
  },
  // ---- el guardia que cierra la zona, puesto por populate()
  guarda: { step() { const g = this.w.mobs.find(m => m.guard); if (!g || g.dead) this.sigue(); }, meta() { const g = this.w.mobs.find(m => m.guard); return g || this.w.ter.end; } },
  // ---- uno de varios es el bueno, y se nota en el mundo (o0 tiene la pista, o1 es el impostor)
  buscar: {
    ini(f) { const c = this.centro(this.sala(f.sala)), L = this.st.L = [], b = ri(0, f.num - 1), a0 = rnd(TAU); for (let i = 0; i < f.num; i++) { const a = a0 + i / f.num * TAU, s = { x: c.x + Math.cos(a) * 4.4, z: c.z + Math.sin(a) * 4.4 }; for (let j = 0; j < 12 && this.w.ter.push(s, 1.5); j++); const o = this.obj(i === b ? f.o1 : f.o0, s, { ask: f.ask, r: 2.1, rs: .5, a: rnd(-.5, .5) }); o.bueno = i === b; L.push(o); } },
    usa(f, o) { this.toca(); const w = this.w; o.used = 1; if (o.bueno) { w.obj = w.obj.filter(q => q !== o); w.emit('quitar', { o }); w.emit('paja', { x: o.x, z: o.z }); this.q.f[this.i + 1].en = { x: o.x, z: o.z }; for (const q of this.st.L) q.used = 1; this.sigue(); } else { w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); w.later(.35, () => this.salen(o, f.sale, 1.2, 2)); } },
    meta() { const o = this.st.L.find(o => o.bueno); return { x: o.x, z: o.z, usa: o }; },
  },
  // ---- cruzar un tramo batido: la torre tira piedras a donde vas a estar. Al llegar a su pie ya no puede darte
  cruzar: {
    ini(f) { const e = this.sala('fin'), s = this.centro(e); this.st.o = this.obj(f.o, { x: s.x, z: s.z - 1 }, { ask: f.ask, r: 3.6, rs: 2.1 }); this.st.tp = 2; this.st.M = this.w.ter.rooms.filter(r => !r.side); },
    step(f, dt) {
      const w = this.w, p = w.p, o = this.st.o, d = D(p, o), T = w.ter; if (o.used || p.dead) return; const M = this.st.M, i0 = Math.max(1, M.length - 3), en = M.slice(i0).some(r => Math.hypot(r.x - p.x, r.z - p.z) < r.r + 3) || d < 26; if (!en) { this.st.tp = Math.max(this.st.tp, .8); return; } if (!this.st.v) { this.st.v = 1; this.toca(); w.emit('torre', { x: o.x, z: o.z }); }
      if (d < 7.5) return; if ((this.st.tp -= dt) > 0) return; this.st.tp = f.cada || 1.7; const vx = (p.x - (this.st.px ?? p.x)), vz = (p.z - (this.st.pz ?? p.z)); w.emit('honda', { x: o.x, z: o.z, tx: p.x, tz: p.z });
      const mv = p.mv ? p.mv : 0, ca = Math.cos(p.a), sa = Math.sin(p.a), B = mpiedra(w) * f.dmg; for (let i = 0; i < 3; i++) { const s = i === 0 ? { x: p.x + ca * mv * .95, z: p.z + sa * mv * .95 } : { x: p.x + (o.x - p.x) / d * rnd(2, 8) + rnd(-3.5, 3.5), z: p.z + (o.z - p.z) / d * rnd(2, 8) + rnd(-3.5, 3.5) }; if (T.sdf(s.x, s.z) < .2) continue; w.tele({ sh: 'circle', x: s.x, z: s.z, r: 1.9, d: 1.15 + i * .16, dmg: B, e: 'p', roca: 1, gr: 0 }); } },
    usa(f, o) { this.toca(); o.used = 1; this.w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); this.sigue(); },
    meta() { const o = this.st.o; return { x: o.x, z: o.z, usa: o }; },
  },
  // ---- llevar a alguien. No muere: cae, y hay que quedarse a su lado para levantarlo
  escoltar: {
    ini(f) { const w = this.w, an = w.obj.filter(o => o.q === this.q.id && o.k.startsWith('q_precinto')).pop(), s = an ? { x: an.x - .8, z: an.z + 2 } : f.desde ? this.centro(this.sala(f.desde)) : w.p, T = w.ter; const g = this.st.g = this.persona(f.per, { x: s.x + 1, z: s.z + .8 }, { name: f.name, mx: w.C.life * 1 + 40, r: .45 }); g.hp = g.mx; if (f.reja) { this.st.pu = this.puerta(f.reja, f.rejaK); const q = this.st.pu; this.st.de = { x: q.x - q.nx * 1.9, z: q.z - q.nz * 1.9 }; } else this.st.de = this.centro(this.sala(f.hasta)); this.st.nav = nave(T, this.st.de); this.st.vo = 0; this.st.ola = 7; },
    step(f, dt) {
      const w = this.w, p = w.p, g = this.st.g, d = D(g, p); g.an += dt; g.mv = 0; if (!this.on && d < 5) this.toca(); if (caido.call(this, g, dt, f)) return; this.gx = null; if (!this.on || p.dead) return;
      const fin = D(g, this.st.de) < 1.6; if (fin) { // abre la cerradura mientras lo cubres
        if (!f.abre) return this.sigue(); this.gx = f.tAbre; g.a = Math.atan2(this.st.pu.nz, this.st.pu.nx); this.st.ab = (this.st.ab || 0) + dt; if ((this.st.tk = (this.st.tk || 0) - dt) <= 0) { this.st.tk = .8; w.emit('gira', { x: g.x, z: g.z }); } if ((this.st.ola -= dt) <= 0 || !this.st.o1) { this.st.o1 = 1; this.st.ola = 6.5; if (vivos(this.mo).length < 7) this.salen(g, f.sale, 6, 9); } if (this.st.ab > f.abre) this.sigue(); return; }
      if (d > 10) { this.gx = f.lejos; return; } anda(w, g, this.st.nav, this.st.de, Math.min(3.5, w.C.move * .72), dt); },
    fin() { if (this.st.pu) this.abre(this.st.pu); const g = this.st.g; g.quieta = 1; g.mv = 0; },
    meta() { const g = this.st.g; if (g.ca) return { x: g.x, z: g.z, quieto: 1.3 }; if (!this.on) return { x: g.x, z: g.z }; if (D(g, this.st.de) < 1.6) return { x: g.x, z: g.z, quieto: 3 }; return { x: g.x, z: g.z, quieto: 3.5 }; },
  },
  // ---- aguantar. luz: fuera del círculo de luz te hiela la noche, y la luz mengua; matar cerca la aviva. olas: lo que va saliendo
  aguantar: {
    ini(f) { const c = this.st.c = f.en || (f.aqui && this.w.obj.filter(o => o.q === this.q.id).pop()) || this.centro(this.sala(f.sala)); this.st.ola = 0; this.st.to = f.pri ?? 1.5; this.st.r = f.luz || 0; if (f.luz) this.w.luz = { ms: this, x: c.x, z: c.z, r: f.luz, k: 1 }; this.on = 1; if (f.aliado) { const g = this.st.g = this.persona(f.aliado, { x: c.x + 1.2, z: c.z + 1 }, { name: f.name, mx: this.w.C.life + 60, pega: 1, cd: 1 }); g.hp = g.mx; } },
    step(f, dt) {
      const w = this.w, p = w.p, S = this.st, c = S.c; if (p.dead) return; if (S.g) aliado.call(this, S.g, dt, f);
      const lejos = D(p, c) > (f.radio || 17); if (!lejos) S.tt = (S.tt || 0) + dt; else if (!f.luz) this.gx = f.lejos; if (!lejos) this.gx = null;
      if (f.luz) { S.r = Math.max(f.min, S.r - dt * f.mengua); w.luz.r = S.r; const d = D(p, c); if (d > S.r) { S.fr = (S.fr || 0) + dt; this.gx = f.lejos; if (S.fr > .7) { w.lose(Math.max(w.C.life, w.C.shield) * .075 * dt); if ((S.tf = (S.tf || 0) - dt) <= 0) { S.tf = .5; w.emit('frio', { x: p.x, z: p.z }); } } } else S.fr = 0; }
      if (S.ola < f.olas.length && (S.to -= dt) <= 0) { S.to = f.cada; this.salen(c, f.olas[S.ola++], f.r0 || 6.5, f.r1 || 9, {}).forEach(m => { if (f.arde) { m.bu = m.mx * .012; m.buT = 60; } }); w.emit('ola', { x: c.x, z: c.z, n: S.ola }); }
      for (const m of this.mo) if (!m.dead && m.poco && D(m, p) > 13) { if ((m.lj = (m.lj || 0) + dt) > 5) { m.lj = 0; const e = this.w.ter.spot({ x: c.x, z: c.z, r: 8 }, 1); m.x = e.x; m.z = e.z; m.awake = 1; m.rise = 1.1; w.emit('rise', e); } }
      if (S.ola >= f.olas.length && !this.mo.some(m => !m.dead && m.poco)) this.sigue(); },
    cae(f, m) { if (f.luz && D(m, this.st.c) < this.st.r + 2.5) { this.st.r = Math.min(f.luz, this.st.r + f.aviva); this.w.emit('aviva', { x: m.x, z: m.z, tx: this.st.c.x, tz: this.st.c.z }); } },
    fin() { if (this.w.luz?.ms === this) { this.w.luz.fin = 1; } if (this.st.g) this.st.g.quieta = 1; },
    meta() { const c = this.st.c; return { x: c.x, z: c.z, quieto: this.f.luz ? 2.6 : 5 }; },
  },
  // ---- decidir. Los dos premios se ven antes; `fases` de la opción elegida se añaden a la misión
  elegir: {
    ini(f) { const s = f.en || this.centro(this.sala(f.sala)); this.st.g = this.persona(f.per, s, { name: f.name, quieta: 1, ask: 'Hablar con ' + f.name, r: .5 }); this.st.g.f = () => this.w.emit('elegir', { m: this, f }); this.w.ge2 = 1; },
    step(f) { const g = this.st.g; g.a = Math.atan2(this.w.p.z - g.z, this.w.p.x - g.x); if (!this.on && D(g, this.w.p) < 5) this.toca(); },
    elige(f, i) { if (this.f !== f) return; const g = this.st.g; this.w.gente = this.w.gente.filter(x => x !== g); if (!g.per) { g.ask = null; g.used = 1; g.op = i; this.w.emit('qobj', { x: g.x, z: g.z, k: g.k, id: this.q.id }); } this.op = i; this.q.f = [...this.q.f.slice(0, this.i + 1), ...f.ops[i].f.map(x => ({ ...x, en: { x: g.x, z: g.z } }))]; this.sigue(); },
    meta() { const g = this.st.g; return { x: g.x, z: g.z, usa: g }; },
  },
  // ---- una pieza que tus golpes no rompen: tiene que partirla el gólem al fallar contra ti
  romper: {
    ini(f) { const r = this.sala(f.sala), s = this.centro(r), o = this.st.o = this.obj(f.o, s, { rs: 1.25, r: 0 }); o.vida = f.num; const a = rnd(TAU); this.st.g = this.mob(f.mob, { x: s.x + Math.cos(a) * 4, z: s.z + Math.sin(a) * 4 }, 1, { name: f.name, hp: f.hp, g: -OID++ }); this.st.g.sello = 1; },
    step() { const g = this.st.g; if (!this.on && g.awake) this.toca(); if (g.dead) { if (this.st.tv === undefined) this.st.tv = 4; } if (this.st.tv !== undefined && (this.st.tv -= 1 / 60) <= 0) { this.st.tv = undefined; const f = this.f, o = this.st.o; this.st.g = this.mob(f.mob, { x: o.x + 3.5, z: o.z + 1 }, 1, { name: f.name, hp: f.hp, sale: 1, g: -OID++ }); this.st.g.sinB = 1; this.st.g.d = { ...this.st.g.d, xp: 0 }; } },
    golpe(f, a) { const o = this.st.o; if (a.src !== this.st.g || !a.melee || o.used || D(a, o) > a.r + 1.35) return; this.w.emit('grieta', { x: o.x, z: o.z, n: ++o.gr }); this.suma(); },
    fin() { const o = this.st.o, g = this.st.g; o.used = 1; this.w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); if (!g.dead) this.w.kill(g, null); },
    meta() { const o = this.st.o, g = this.st.g, d = D(g, o) || 1; return { x: o.x + (o.x - g.x) / d * 1.9, z: o.z + (o.z - g.z) / d * 1.9, quieto: .7, cebo: 1 }; },
  },
  // ---- velas que se apagan: hay que tenerlas todas encendidas a la vez
  velas: {
    ini(f) { const c = this.centro(this.sala(f.sala)), L = this.st.L = [], a0 = rnd(TAU); for (let i = 0; i < f.num; i++) { const a = a0 + i / f.num * TAU, s = { x: c.x + Math.cos(a) * 5.4, z: c.z + Math.sin(a) * 5.4 }; for (let j = 0; j < 12 && this.w.ter.push(s, 1.3); j++); L.push(this.obj(f.o, s, { ask: f.ask, r: 2, rs: .6 })); } this.st.o = this.obj(f.sello, c, { rs: 1.1, r: 0 }); this.st.su = 0; },
    usa(f, o) { this.toca(); if (o.luz > 0) return; o.luz = f.seg; o.ask0 ||= o.ask; o.ask = null; this.w.emit('vela', { o, on: 1, x: o.x, z: o.z }); const E = this.st.L.filter(o => o.luz > 0); this.n = E.length; this.w.emit('fase', { m: this }); if (this.t > this.st.su && vivos(this.mo).length < 4) { this.st.su = this.t + 7; this.salen(this.st.o, f.sale, 4, 7); } if (E.length === f.num) this.sigue(); },
    step(f, dt) { let c = 0; for (const o of this.st.L) if (o.luz > 0 && (o.luz -= dt) <= 0) { o.luz = 0; o.ask = o.ask0; c = 1; this.w.emit('vela', { o, on: 0, x: o.x, z: o.z }); } if (c) { this.n = this.st.L.filter(o => o.luz > 0).length; this.w.emit('fase', { m: this }); } },
    fin() { for (const o of this.st.L) { o.luz = 1e9; o.used = 1; } const o = this.st.o; o.used = 1; this.w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); },
    meta(f) { const p = this.w.p, L = this.st.L.filter(o => !(o.luz > 0)).sort((a, b) => D(a, p) - D(b, p)); return L[0] && { x: L[0].x, z: L[0].z, usa: L[0] }; },
  },
  // ---- testigos y otros grupos: igual que matar, y con una pieza que se rompe al caer el último
  testigos: { ini(f) { FASE.matar.ini.call(this, f); this.st.o = this.obj(f.o, this.centro(this.sala(f.sala)), { rs: 1.1, r: 0 }); }, step(f, dt) { FASE.matar.step.call(this, f, dt); }, cae(f, m) { FASE.matar.cae.call(this, f, m); }, fin() { const o = this.st.o; o.used = 1; this.w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); }, meta(f) { return FASE.matar.meta.call(this, f); } },
  // ---- varias a la vez, en el orden que quieras
  varios: { ini(f) { this.st.h = f.de.map((x, i) => { const h = new Mision(this.w, { id: this.q.id, f: [x], main: 1 }, this); h.empieza(); this.hi.push(h); return h; }); if (f.reja) this.st.pu = this.puerta(f.reja, f.rejaK); }, step(f, dt) { for (const h of this.st.h) { h.step(dt); if (h.on && !this.on) this.toca(); } }, fin() { if (this.st.pu) this.abre(this.st.pu); }, meta() { const p = this.w.p, L = this.st.h.filter(h => !h.fin), h = L.find(h => h.on) || L.map(h => [h, h.meta()]).filter(e => e[1]).sort((a, b) => D(a[1], p) - D(b[1], p))[0]?.[0]; return h?.meta(); } },
  jefe: { ini() { const w = this.w; w.boss(w.z.boss, w.ter.end); w.bossM.ms = this; this.mo.push(w.bossM); }, meta() { const b = this.w.bossM; return b && { x: b.x, z: b.z }; }, cae(f, m) { if (m.boss) this.suma(); } },
};
const mpiedra = w => mobDmg(w.z.lv) * w.dn.dmg;
// campo de camino propio hasta un punto fijo, por el centro de los pasos y no rozando las paredes
function nave(T, s) { const n = Object.create(T); n.flow = new Uint16Array(T.flow.length); n.q = new Uint32Array(T.q.length); const L = T.rooms.filter(r => !r.side); for (const um of [1.3, .9, .6, .3]) { n.calcFlow(s.x, s.z, 9999, um); if (L.every(r => { for (let a = 0; a < 6.28; a += .8) for (const f of [0, .3, .5]) if (n.dir(r.x + Math.cos(a) * r.r * f, r.z + Math.sin(a) * r.r * f)) return 1; })) break; } return n; }
function anda(w, g, nav, de, v, dt) { const d = D(g, de), f = (d > 5 || !w.ter.pasa(g.x, g.z, de.x, de.z)) && nav?.dir(g.x, g.z), a = f ? Math.atan2(f[1], f[0]) : Math.atan2(de.z - g.z, de.x - g.x); g.x += Math.cos(a) * v * dt; g.z += Math.sin(a) * v * dt; const T = w.ter, dec = T.dec, suelto = g.libre > w.t; if (suelto) T.dec = null; /* atascado entre estacas: durante un momento solo cuenta el terreno */ if (!suelto) { const c = T.sdf(g.x, g.z); if (c < 1.3) { const gx = T.sdf(g.x + .6, g.z) - T.sdf(g.x - .6, g.z), gz = T.sdf(g.x, g.z + .6) - T.sdf(g.x, g.z - .6), l = Math.hypot(gx, gz) || 1, k = (1.3 - c) * v * dt; g.x += gx / l * k; g.z += gz / l * k; } } let q = (a - g.a) % TAU; if (q > Math.PI) q -= TAU; if (q < -Math.PI) q += TAU; g.a += clamp(q, -7 * dt, 7 * dt); g.mv = v; T.push(g, .5); T.dec = dec; if ((g.tq = (g.tq || 0) + dt) > 2.2) { if (Math.hypot(g.x - (g.xq ?? 1e3), g.z - (g.zq ?? 1e3)) < 1) g.libre = w.t + 1.8; g.tq = 0; g.xq = g.x; g.zq = g.z; } if (g.libre > w.t) return; for (const o of w.obj) if (o.rs && !o.nb && !(o.used && o.k.startsWith('q_reja'))) { const e = D(o, g); if (e < o.rs + .35) { const k = (o.rs + .35 - e) / (e || 1); g.x += (g.x - o.x) * k; g.z += (g.z - o.z) * k; g.x += Math.sin(a) * v * dt * .7; g.z -= Math.cos(a) * v * dt * .7; } } }
// persona en el suelo: se levanta si te quedas con ella
function caido(g, dt, f) { const w = this.w, p = w.p; if (g.rise > 0) { g.rise -= dt; return true; } if (!g.ca) return false; g.dt = Math.min(1.7, (g.dt || 0) + dt); const c = D(g, p) < 2.5 && !p.dead; this.gx = `Quédate junto a ${g.name} para levantarlo`; g.lv = Math.max(0, (g.lv || 0) + (c ? dt : -dt * .5)); if (c && (g.tl = (g.tl || 0) - dt) <= 0) { g.tl = .5; w.emit('ayuda', { x: g.x, z: g.z }); } if (g.lv >= 1.8) { g.ca = 0; g.dead = 0; g.dt = 0; g.lv = 0; g.hp = g.mx * .6; g.rise = 1.1; g.A = undefined; this.gx = null; w.emit('levanta', { x: g.x, z: g.z }); w.emit('fase', { m: this }); } return true; }
// aliado que pelea: busca al enemigo más cercano, le pega y te sigue
function aliado(g, dt, f) { const w = this.w, p = w.p; g.an += dt; g.mv = 0; if (caido.call(this, g, dt, f)) return; g.cd -= dt; if (g.w > 0) { const w0 = g.w; g.w -= dt; if (g.w <= 0 && g.tg && !g.tg.dead && D(g, g.tg) < g.tg.r + 2.2 && !(g.tg.inv > 0)) { const m = g.tg; m.hp -= mobHp(w.z.lv) * .75 * (g.fu || 1); w.tope(m); m.fl = .12; m.awake = 1; w.emit('hit', { x: m.x, z: m.z, v: 1, crit: 0, el: 'p', id: m.id, r: m.r, a: Math.atan2(m.z - g.z, m.x - g.x), mel: 1, sk: 'cone' }); if (m.hp <= 0) w.kill(m, null); } return; }
  let m = null, bd = 10; for (const o of w.mobs) if (!o.dead && !o.hid && o.awake) { const d = D(o, g); if (d < bd) { bd = d; m = o; } } g.tg = m; if (m && D(g, p) < 13) { if (bd > m.r + 1.3) anda(w, g, null, m, 3.6, dt); else { g.a = Math.atan2(m.z - g.z, m.x - g.x); if (g.cd <= 0) { g.cd = 1.3; g.w = g.wm = .6; g.atkN = (g.atkN || 0) + 1; } } } else if (D(g, p) > 3) anda(w, g, w.ter, p, 3.8, dt); }
fases2(FASE, { nave, anda, caido }); fases3(FASE, { nave, anda, caido }); for (const f of REGLAS) f(FASE, { nave, anda, caido, aliado });
