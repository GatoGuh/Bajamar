// Guardado: siempre en el dispositivo; además en la cuenta del jugador si la página lo permite.
import { migrate } from './story.js';
const K = 'bajamar.v1'; let db = null, path = null, dirty = false, lastDb = 0, ready = false, cache = null; export let cloud = false;
// opt.luz: «Luz nueva» (luz.js); lv: ya se encendió una vez al dejar de ser prueba, desde ahí manda lo que elija; opt.fps: contador de fotogramas
// opt.num: 0 pantalla discreta (sin números ni barras), 1 completa; quien ya jugaba pasa una vez a discreta
const up = s => { s.heroes.forEach(migrate); s.v = 2; if (s.opt && !s.opt.dis) { s.opt.num = 0; s.opt.dis = 1; } if (s.opt && !s.opt.lv) { s.opt.luz = 1; s.opt.lv = 1; } return s; };
export const blank = () => ({ v: 2, t: 0, heroes: [], cur: -1, opt: { q: 'auto', snd: 1, filt: 0, num: 0, dis: 1, auto: 1, luz: 1, lv: 1, fps: 0 } });
export function loadLocal() { try { const s = JSON.parse(localStorage.getItem(K)); if (s?.heroes) return cache = up(s); } catch { } return cache = blank(); }
export async function initCloud(onNewer) { try { if (!window.claude?.use) return; const [d, u] = await Promise.all([claude.use('db'), claude.use('user')]); if (!d || !u) return; const id = await u.id(); if (!id) return; path = 'data/users/' + id + '/partida'; const s = await d.doc(path).get().catch(() => null); if (!s || s.metadata?.fromCache) return; db = d; cloud = ready = true; if (s.exists) { const x = JSON.parse(s.data().s || 'null'); if (x?.heroes && (!cache.heroes.length || x.t > (cache.t || 0) + 2000)) onNewer(up(x)); } } catch { } }
export function save(st, now) { st.t = Date.now(); cache = st; try { localStorage.setItem(K, JSON.stringify(st)); } catch { } dirty = true; flush(now); }
let busy = false; async function flush(now) { if (!ready || !dirty || busy || (!now && Date.now() - lastDb < 45000)) return; busy = true; dirty = false; lastDb = Date.now(); try { await db.doc(path).set({ s: JSON.stringify(cache), t: cache.t }); } catch { dirty = true; } busy = false; }
setInterval(() => flush(), 20000);
export const exportCode = st => btoa(unescape(encodeURIComponent(JSON.stringify(st)))); export const importCode = c => { const s = JSON.parse(decodeURIComponent(escape(atob(c.replace(/[^\w+/=]/g, ''))))); if (!s?.heroes) throw 0; return up(s); };
