export function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const R = { f: Math.random };
export const rnd = (a = 1, b) => b === undefined ? R.f() * a : a + R.f() * (b - a), ri = (a, b) => Math.floor(rnd(a, b + 1)), pick = a => a[Math.floor(R.f() * a.length)], chance = p => R.f() * 100 < p;
export const wpick = (a, w = x => x.w) => { let t = 0; for (const x of a) t += w(x); let r = R.f() * t; for (const x of a) if ((r -= w(x)) <= 0) return x; return a[a.length - 1]; };
export const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t;
