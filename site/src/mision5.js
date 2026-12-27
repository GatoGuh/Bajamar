// Fases del Osario (a8), el Jardín Alto (a9) y la Escalinata (a7), y las dos secundarias del acto III. `this` es la misión; aquí no se dibuja nada.
import { rnd, pick, clamp } from './rng.js';
import { castiga } from './mision2.js';
import { mobDmg } from './data.js';
const TAU = Math.PI * 2, D = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), vivos = L => L.filter(m => !m.dead), vida = w => w.C.life + w.C.shield;
const angd = (a, b) => { let d = (a - b) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return d; };
export const BARRE = { dur: 1.5, da: .92, r: 8.6 };
// cascotes del techo: se avisa con el polvo que cae y con la sombra de la piedra
function cascotes(ms, n, k = 1) { const w = ms.w, p = w.p; for (let i = 0; i < n; i++) { const a = rnd(TAU), d = i ? rnd(1.6, 5) : rnd(.3), x = p.x + Math.cos(a) * d + (i ? 0 : Math.cos(p.a) * (p.mv || 0) * .7), z = p.z + Math.sin(a) * d + (i ? 0 : Math.sin(p.a) * (p.mv || 0) * .7); if (w.ter.sdf(x, z) < .3) continue; const t = 1.25 + i * .18; w.emit('polvillo', { x, z, d: t }); w.tele({ sh: 'circle', x, z, r: 1.6, d: t, dmg: mobDmg(w.z.lv) * w.dn.dmg * 1.05 * k, e: 'p', roca: 1, esc: .9, gr: 0 }); } }
// hueco de la sala apartado de un punto
function lejosDe(ms, r, q, d) { let b = null, bd = -1; for (let i = 0; i < 20; i++) { const s = ms.sitio(r, 2.6, 3), e = D(s, q); if (e > d) return s; if (e > bd) { bd = e; b = s; } } return b; }
// lado del árbol por el que se puede llegar
function herida(w, o, a) { let b = a, bd = -1; for (let i = 0; i < 12; i++) { const q = a + (i % 2 ? -1 : 1) * Math.ceil(i / 2) * .4, d = Math.min(1.6, w.ter.sdf(o.x + Math.cos(q) * 2.7, o.z + Math.sin(q) * 2.7)); if (d > bd + .05) { bd = d; b = q; } if (d > 1.4) break; } return b; }
// golpe con el hueso a cuestas: barre lo que tienes delante, sin contar tu equipo
export function mazazo(w, x, z, a) { w.emit('mazazo', { x, z, a }); for (const m of w.mobs) { if (m.dead || m.hid) continue; const d = Math.hypot(m.x - x, m.z - z), h = Math.abs(angd(Math.atan2(m.z - z, m.x - x), a)); if (d > 3.3 + m.r || h > 1.3 && d > 1.2) continue; castiga(w, m, .42); const l = d || 1; m.kx += (m.x - x) / l * 7; m.kz += (m.z - z) / l * 7; if (!m.boss) m.st = Math.max(m.st, m.el > 1 ? .4 : .8); w.emit('hit', { x: m.x, z: m.z, v: 1, crit: 0, el: 'p', id: m.id, r: m.r, a, mel: 1, big: 1, sk: 'slam' }); } }
export function fases5(FASE, { nave, anda, caido, aliado }) {
  Object.assign(FASE, {
    // ---- huesos: se llevan a hombros de uno en uno. Mientras cargas no hay habilidades: cada ataque es un mazazo con el hueso
    huesos: {
      ini(f) {
        const w = this.w, r = this.sala(f.sala); const pu = this.puerta(f.reja, f.rejaK), e = this.fondo(r), c = this.centro(r), q = { x: e.x, z: Math.min(e.z + 1.2, c.z - 1.5) }; for (let k = 0; k < 8; k++) w.ter.push(q, 2.4);
        const o = this.st.g = this.obj('q_gigante', q, { r: 3.6, rs: 2.2, a: 0 }); w.gig = { ms: this, x: q.x, z: q.z, o, pu, n: 0, up: 0, hh: 0, c };
        this.st.L = f.salas.map((s, i) => { const b = this.sala(s); return this.obj(i === 2 ? 'q_huesom' : 'q_huesob', s === f.sala ? lejosDe(this, b, q, 6) : this.sitio(b, 3, 4), { ask: f.ask, r: 2.4, i, c: b }); }); this.st.tp = 3; },
      usa(f, o) { const w = this.w, p = w.p, G = w.gig; this.toca(); if (o === G.o) { if (!p.hueso) return; const i = p.hueso.i; p.hueso = null; o.ask = null; G.n++; G['b' + i] = .001; w.emit('encaja', { x: G.x, z: G.z, i }); cascotes(this, 3); this.suma(); return; }
        if (p.hueso) return; p.hueso = { i: o.i }; o.used = 1; w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); w.emit('carga2', { x: o.x, z: o.z }); w.later(.5, () => { if (!this.fin) this.salen(o, f.sale.slice(0, 3 + (o.i > 0)), 4.5, 7); }); },
      step(f, dt) { const w = this.w, p = w.p, G = w.gig, near = D(p, G) < 7; G.o.ask = p.hueso ? f.pon : null; for (const o of this.st.L) if (!o.used) o.ask = p.hueso ? null : f.ask; this.gx = p.hueso ? near ? null : f.lleva : null; if (!this.on || p.dead || w.calm) return; if (p.hueso || G.n && D(p, G) < 13) if ((this.st.tp -= dt) <= 0) { this.st.tp = p.hueso ? 3.4 : 5; cascotes(this, 2); } },
      fin() { this.w.p.hueso = null; this.w.gig.o.ask = null; },
      meta() { const w = this.w, p = w.p, G = w.gig; if (p.hueso) return { x: G.o.x, z: G.o.z, usa: G.o }; const o = this.st.L.filter(o => !o.used).sort((a, b) => D(a, p) - D(b, p))[0]; return o && { x: o.x, z: o.z, usa: o }; },
    },
    // ---- gigante: se levanta y barre el suelo con el brazo. Hay que llevarle a los enemigos delante
    gigante: {
      ini(f) { const w = this.w, G = w.gig; this.st.c = { x: G.x, z: G.z + 5.2 }; for (let i = 0; i < 10 && w.ter.push(this.st.c, 2); i++); this.st.ola = 0; this.st.to = 2.8; this.st.tb = 5; G.hh = 1; w.emit('gigsube', { x: G.x, z: G.z }); this.on = 1; },
      step(f, dt) { const w = this.w, p = w.p, S = this.st, G = w.gig; if (p.dead) return; if (S.ola < f.olas.length && (S.to -= dt) <= 0) { S.to = f.cada; this.salen(S.c, f.olas[S.ola++], 5, 8); w.emit('ola', { x: S.c.x, z: S.c.z, n: S.ola }); }
        if (G.b) { const b = G.b, t0 = b.t; b.t += dt; if (t0 < BARRE.da && b.t >= BARRE.da) { w.emit('barrido', { x: G.x, z: G.z, s: b.s }); for (const m of w.mobs) if (!m.dead && !m.hid && D(m, G) < BARRE.r + m.r && m.z > G.z - 1.5) { castiga(w, m, .85); m.kx += b.s * 11; m.kz += 3; m.st = Math.max(m.st, m.boss ? 0 : 1.1); w.emit('hit', { x: m.x, z: m.z, v: 1, crit: 0, el: 'p', id: m.id, r: m.r, a: b.s > 0 ? 0 : Math.PI, mel: 1, big: 1, sk: 'slam' }); } cascotes(this, 2, .9); } if (b.t > BARRE.dur) G.b = null; }
        else if (vivos(w.mobs).some(m => m.awake && D(m, G) < BARRE.r) && (S.tb -= dt) <= 0) { S.tb = 4.6; G.b = { t: 0, s: S.s = -(S.s || -1) }; w.emit('gigalza', { x: G.x, z: G.z }); }
        for (const m of this.mo) if (!m.dead && m.poco && D(m, p) > 14) { if ((m.lj = (m.lj || 0) + dt) > 5) { m.lj = 0; const e = w.ter.spot({ x: S.c.x, z: S.c.z, r: 5 }, 1); m.x = e.x; m.z = e.z; m.awake = 1; } }
        this.gx = D(p, S.c) > 13 ? f.lejos : null; if (S.ola >= f.olas.length && !this.mo.some(m => !m.dead && m.poco)) { G.b = null; this.sigue(); } },
      meta() { return { ...this.st.c, quieto: 3 }; },
    },
    // ---- lo que hace el gigante según lo que decidas: quedarse a sueldo o marcharse por el techo. En los dos casos abre el paso
    abrepaso: { ini(f) { const w = this.w, G = w.gig; G.o.ask = null; G.fin = f.va ? 2 : 1; G.tf = 0; w.emit(f.va ? 'gigsale' : 'gigpaga', { x: G.x, z: G.z }); this.st.t = 2.4; }, step(f, dt) { if ((this.st.t -= dt) <= 0) { this.abre(this.w.gig.pu); this.w.emit('derrumbe', { x: this.w.gig.pu.x, z: this.w.gig.pu.z }); this.sigue(); } }, meta() { const p = this.w.p; return { x: p.x, z: p.z, quieto: 2 }; } },
    // ---- talar el árbol negro: tres cortes. Solo se puede cortar donde la corteza está abierta; al acabar cada uno las raíces la tapan y la herida sale por otro lado
    talar: {
      ini(f) { const r = this.sala(f.sala), o = this.st.o = this.obj('q_arbol', this.centro(r), { r: 3.6, rs: 1.3 }); this.st.a = herida(this.w, o, rnd(.5, 2.6)); this.st.pr = 0; this.st.tr = 3; o.cor = this.st; },
      lado() { const o = this.st.o, p = this.w.p; return D(o, p) < 4.2 && Math.abs(angd(Math.atan2(p.z - o.z, p.x - o.x), this.st.a)) < .95; },
      usa(f, o) { if (o !== this.st.o || this.st.ta) return; this.toca(); this.st.ta = 1; this.st.tk = 0; if (!this.n && !this.st.s1) { this.st.s1 = 1; this.salen(o, f.sale, 6, 8.5); } },
      step(f, dt) { const S = this.st, w = this.w, p = w.p, o = S.o, en = FASE.talar.lado.call(this); o.ask = en && !S.ta ? f.ask : null; if (!this.on) return; this.gx = en || S.ta && en ? null : f.gira; if (p.dead) return;
        if (S.ta) { if (!en) S.ta = 0; else { S.pr += dt; if ((S.tk -= dt) <= 0) { S.tk = .62; w.emit('hachazo', { x: o.x + Math.cos(S.a) * .9, z: o.z + Math.sin(S.a) * .9, a: S.a }); w.emit('act', { k: 'cone', dur: .55, a: S.a + Math.PI, at: .4, n: S.pr * 2 & 1, el: 'p', r: 1.6 }); } } }
        // raíces: la tierra se levanta antes de que salgan
        if ((S.tr -= dt) <= 0 && D(p, o) < 9) { S.tr = S.ta ? 2.1 : 2.8; for (let i = 0; i < 2 + this.n; i++) { const a = rnd(TAU), d = i ? rnd(1.6, 3.4) : 0, x = p.x + Math.cos(a) * d, z = p.z + Math.sin(a) * d; if (w.ter.sdf(x, z) > .2 && D({ x, z }, o) > 1.4) w.tele({ sh: 'circle', x, z, r: 1.35, d: 1.0 + i * .12, dmg: mobDmg(w.z.lv) * w.dn.dmg * .95, e: 'p', raiz: 1 }); } }
        if (S.pr >= f.dur) { S.ta = 0; S.pr = 0; (S.tapa ||= []).push(S.a); w.emit('corte', { x: o.x, z: o.z, a: S.a, n: this.n + 1 }); S.a = herida(w, o, S.a + 2.1 + rnd(-.3, .3)); if (this.n + 1 >= f.num) { o.used = 1; o.ask = null; w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); } else this.salen(o, f.sale, 6, 8.5); this.suma(); } },
      meta() { const S = this.st, o = S.o, q = { x: o.x + Math.cos(S.a) * 2.6, z: o.z + Math.sin(S.a) * 2.6 }; if (S.ta) return { ...q, quieto: .8 }; return o.ask ? { x: o.x, z: o.z, usa: o } : { ...q, quieto: .6 }; },
    },
    // ---- relicarios: de tres solo se rompen dos. Lo que rompas le falta luego al Serafín, que mientras tanto te sobrevuela dejando caer brasas
    relicarios: {
      ini(f) { const w = this.w, K = ['ala', 'espada', 'aureola']; this.st.pu = this.puerta(f.reja, f.rejaK); this.st.L = f.salas.map((s, i) => { const r = this.sala(s), e = this.fondo(r), c = this.centro(r), q = { x: e.x, z: Math.min(e.z + .7, c.z - 2) }; for (let k = 0; k < 8; k++) w.ter.push(q, 1.7); return this.obj('q_arca_' + K[i], q, { ask: f.asks[i], ask0: f.asks[i], dice: f.dice[i], r: 2.9, rs: 1.1, pr: 0, key: K[i], c }); }); this.st.tv = 5; this.st.R = []; },
      usa(f, o) { const S = this.st; if (o.used || S.ta) return; this.toca(); S.ta = o; S.tk = 0; o.ask = null; if (!o.sal) { o.sal = 1; this.w.later(.4, () => { if (!this.fin) { this.salen(o.c || o, f.sale, 3.5, 6); } }); } },
      step(f, dt) { const S = this.st, w = this.w, p = w.p; const n = S.L.find(o => !o.used && D(o, p) < 6.5); this.gx = n ? n.dice : null; for (const o of S.L) if (!o.used) o.ask = S.ta === o ? null : o.ask0; if (p.dead || !this.on) return;
        if (S.ta) { const o = S.ta; if (D(o, p) > 3.6) S.ta = null; else { o.pr += dt; if ((S.tk -= dt) <= 0) { S.tk = .62; const a = Math.atan2(o.z - p.z, o.x - p.x); w.emit('golpearca', { x: o.x, z: o.z, n: o.pr }); w.emit('act', { k: 'cone', dur: .55, a, at: .4, n: o.pr * 2 & 1, el: 'p', r: 1.6 }); if (!p.mv) p.a = a; } if (o.pr >= f.dur) { S.ta = null; o.used = 1; o.ask = null; S.R.push(o.key); w.emit('qobj', { x: o.x, z: o.z, k: o.k, id: this.q.id }); w.emit('reliquia', { x: o.x, z: o.z, key: o.key }); this.suma(); if (this.f !== f || this.fin) return; } } }
        // pasada del Serafín: cruza por encima y las brasas caen por donde pasa
        if (S.g) { const g = S.g; g.x += Math.cos(g.a) * 15 * dt; g.z += Math.sin(g.a) * 15 * dt; g.mv = 7; if ((g.tq -= dt) <= 0) { w.gente = w.gente.filter(x => x !== g); S.g = null; } }
        else if ((S.tv -= dt) <= 0) { S.tv = 7.5; const a = rnd(TAU), c = Math.cos(a), s = Math.sin(a), x = p.x + c * (p.mv || 0) * .15, z = p.z; S.g = this.persona('serafin', { x: x - c * 17, z: z - s * 17 }, { quieta: 1, a, alt: 3.7, tq: 2.3 }); w.emit('sobrevuela', { x, z, a }); for (let i = -4; i <= 4; i++) { const l = (i & 1 ? .8 : -.8) + rnd(-.3, .3), X = x + c * i * 1.9 - s * l, Z = z + s * i * 1.9 + c * l; if (w.ter.sdf(X, Z) > .1) w.tele({ sh: 'circle', x: X, z: Z, r: 1.35, d: (17 + i * 1.9) / 15 + .55, dmg: mobDmg(w.z.lv) * w.dn.dmg * 1.0, e: 'f', brasa: 1, gr: 0 }); } } },
      fin() { const w = this.w, S = this.st; w.sinS = S.R; if (S.g) w.gente = w.gente.filter(x => x !== S.g); for (const o of S.L) if (!o.used) { o.ask = null; w.emit('sellado', { x: o.x, z: o.z }); } this.abre(S.pu); },
      meta() { const S = this.st, p = this.w.p, o = S.ta || S.L.filter(o => !o.used).sort((a, b) => D(a, p) - D(b, p))[0]; if (!o) return; return S.ta ? { x: o.x, z: o.z, quieto: 2.6 } : { x: o.x, z: o.z, usa: o }; },
    },
    // ---- coloso: no muere en cualquier sitio. Si cae lejos del tramo que falta se arrodilla y se recupera; si cae al lado, su cuerpo es la escalera
    coloso: {
      ini(f) { const w = this.w, S = this.st, pu = S.pu = this.puerta(f.reja, f.rejaK), q = S.pie = { x: pu.x - pu.nx * 3, z: pu.z - pu.nz * 3 }; for (let i = 0; i < 8 && w.ter.push(q, 1.6); i++); FASE.matar.ini.call(this, f); const m = S.m = S.L[0]; m.nomuere = 1; m.carga = 1; m.dmg *= .78; m.sello = 1; S.tp = 2.5; S.tr = 0; },
      step(f, dt) { const S = this.st, w = this.w, p = w.p, m = S.m; if (!this.on) { if (m.awake) this.toca(); return; } m.awake = 1; m.alt = (m.alt || 0) + ((S.tr > 0 ? -.55 * m.sc : 0) - (m.alt || 0)) * Math.min(1, dt * 7); const cerca = D(m, S.pie) < 7.4; // vencido junto al tramo: da dos pasos hacia atrás y se desploma encima (el cuerpo del puente es el suyo, no otro)
        if (S.fall > 0) { S.fall -= dt; const u = Math.min(1, 1 - S.fall / .6), v = u * u; m.st = Math.max(m.st, .2); m.w = 0; m.x = S.d0[0] + (S.pu.x - S.d0[0]) * v; m.z = S.d0[1] + (S.pu.z - S.d0[1]) * v; if (S.fall <= 0) { m.nomuere = 0; m.carga = 0; m.inv = 0; w.emit('derriba', { x: m.x, z: m.z, tx: S.pu.x, tz: S.pu.z }); w.kill(m, null); m.dt = 8; this.abre(S.pu); this.sigue(); } return; }
        if (S.tr > 0) { S.tr -= dt; m.st = Math.max(m.st, .2); m.w = 0; m.hp = Math.min(m.mx * .4, m.hp + m.mx * .4 * dt / 3); if (S.tr <= 0) { m.inv = 0; S.te = 6; m.w = 0; w.emit('bossup', { x: m.x, z: m.z }); } this.gx = f.lejos; return; }
        this.gx = cerca ? f.aqui : S.te > 0 ? f.terco : f.sigue; /* recién levantado va a por ti sin que nada lo pare: así se le puede llevar aunque pegues sin parar */ if (S.te > 0) { S.te -= dt; if (cerca) { S.te = 0; m.inv = 0; } else { m.inv = Math.max(m.inv || 0, .15); m.st = m.stg = 0; m.fz = 0; m.sl = 0; m.cd = Math.max(m.cd, .7); S.tp = Math.max(S.tp, 1.2); } } if (m.hp <= 1.01) { if (cerca) { S.fall = .6; m.inv = 9; S.d0 = [m.x, m.z]; w.ar = w.ar.filter(a => a.src !== m); w.emit('arrodilla', { x: m.x, z: m.z, r: m.r }); return; } S.tr = 3.1; m.inv = 3.1; w.ar = w.ar.filter(a => a.src !== m); w.emit('arrodilla', { x: m.x, z: m.z, r: m.r }); return; }
        if (p.dead || m.st > 0 || m.fz > 0) return; if ((S.tp -= dt) <= 0 && D(m, p) > 3.4 && D(m, p) < 15) { S.tp = 3.3; m.w = m.wm = .7; m.pw = 1; m.atkN = (m.atkN || 0) + 1; m.a = Math.atan2(p.z - m.z, p.x - m.x); for (let i = 0; i < 2; i++) { const l = i ? rnd(1.4, 2.8) : (p.mv || 0) * .75, a = i ? rnd(TAU) : p.a; w.tele({ sh: 'circle', x: p.x + Math.cos(a) * l, z: p.z + Math.sin(a) * l, r: 1.6, d: 1.15 + i * .25, dmg: m.dmg * .8, e: 'p', src: m, peld: 1, x0: m.x, z0: m.z }); } } },
      cae() {},
      meta() { const S = this.st, m = S.m; if (!this.on || !m.awake) return { x: m.x, z: m.z }; return D(m, S.pie) > 5.4 ? { ...S.pie, quieto: 1.2, cebo: 1 } : { x: m.x, z: m.z }; },
    },
    // ---- centinelas: estatuas que despiertan si te quedas a su lado. Luego te siguen el resto de la zona; si caen, los levantas
    centinelas: {
      ini(f) { this.st.L = f.salas.map((s, i) => this.obj('q_estatua', this.sitio(this.sala(s), 3, 4), { ask: f.ask, r: 2.6, i })); },
      usa(f, o) { if (o.used || o.gira) return; this.toca(); o.gira = 1; o.pr = 0; o.ask = null; this.w.emit('despierta', { x: o.x, z: o.z, n: 0 }); this.salen(o, f.sale, 4.5, 6.5); },
      step(f, dt) { const w = this.w, p = w.p; this.gx = null; for (const o of this.st.L) if (o.gira && !o.used) { if (D(o, p) > 4.4 || p.dead) { this.gx = f.lejos; continue; } o.pr += dt; if ((o.tk = (o.tk || 0) - dt) <= 0) { o.tk = .6; w.emit('despierta', { x: o.x, z: o.z, n: o.pr / f.dur }); } if (o.pr >= f.dur) { o.used = 1; w.emit('quitar', { o }); w.obj = w.obj.filter(q => q !== o); w.emit('despierta', { x: o.x, z: o.z, n: 2 }); const ms = this, g = this.persona('marmol', o, { name: 'el centinela', mx: vida(w) * .9 + 60, pega: 1, cd: 1, fu: .3, a: Math.PI / 2, sc: 1.08 }); g.hp = g.mx;
          (w.siguen ||= []).push(d => { if (!w.gente.includes(g)) return; if (D(g, w.p) > 20 && !w.p.dead) { const a = rnd(TAU), q = { x: w.p.x + Math.cos(a) * 2, z: w.p.z + Math.sin(a) * 2 }; w.ter.push(q, .6); g.x = q.x; g.z = q.z; if (g.ca) { g.ca = 0; g.dead = 0; g.dt = 0; g.hp = g.mx * .6; } } const gx = ms.gx; aliado.call(ms, g, d, f); if (ms.fin) ms.gx = null; else if (!g.ca) ms.gx = gx; }); this.suma(); if (this.f !== f || this.fin) return; } } },
      meta() { const p = this.w.p, L = this.st.L.filter(o => !o.used), g = L.find(o => o.gira); if (g) return { x: g.x, z: g.z, quieto: 2.2 }; const o = L.sort((a, b) => D(a, p) - D(b, p))[0]; return o && { x: o.x, z: o.z, usa: o }; },
    },
  });
  // elegir delante del gigante: usa el objeto que ya hay
  const E = FASE.elegir, ini = E.ini; E.ini = function (f) { if (!f.gig) return ini.call(this, f); this.st.g = this.w.gig.o; this.st.g.ask = f.ask; this.st.g.used = 0; };
}
