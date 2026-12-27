// Arenas de los jefes: qué hay en cada una y con qué se choca. Coordenadas desde el centro de la sala; -z es el fondo (lo que mira la cámara).
// d: [pieza, x, z, escala, giro]. c: choque [x, z, radio] o tramo [x1, z1, x2, z2, radio]. b: 1 = bajo (estorba al andar pero los disparos pasan por encima). f: 1 = pieza principal, no se quita aunque dé al camino
const giro = (x, z, a, l) => [x - Math.sin(a) * l, z - Math.cos(a) * l, x + Math.sin(a) * l, z + Math.cos(a) * l];
const fosa = (x, z, a, s = 1) => ({ d: ['ar_fosa', x, z, s, a], c: [...giro(x + .28 * Math.cos(a), z - .28 * Math.sin(a), a, .85 * s), 1.2 * s], b: 1 }), nido = (x, z, s, a) => ({ d: ['ar_nidal', x, z, s, a], c: [x, z, 1.28 * s], b: 1 });
const abside = a => { const x = Math.cos(a) * 12.7, z = Math.sin(a) * 12.7 - .2; return { d: ['ar_ventanal', x, z, 1, Math.PI / 2 - a + Math.PI], c: [x + Math.sin(a) * 1.6, z - Math.cos(a) * 1.6, x - Math.sin(a) * 1.6, z + Math.cos(a) * 1.6, .45] }; };
export const ARENA = {
  // I. El patíbulo del Alguacil: el cadalso al fondo y las fosas que ya tiene cavadas
  camposanto: { jefe: 'almirante', p: [
    { d: ['ar_patibulo', 0, -8.7, 1, 0], c: [-2.3, -8.7, 2.3, -8.7, 1.75], f: 1 },
    fosa(-7.4, -3.6, .45), fosa(7.7, -3.2, -.5), fosa(-8.7, 4.0, -.15), fosa(8.8, 4.6, .3), fosa(-2.9, 9.4, 1.35), fosa(4.4, 9.7, 1.8),
    { d: ['ar_picota', -10.4, -8.2, 1, .5], c: [-10.4, -8.2, .5] }, { d: ['ar_picota', 10.6, -7.8, 1, -.6], c: [10.6, -7.8, .5] },
    { d: ['ar_ataudes', 6.2, -8.8, 1, .3], c: [5.7, -8.8, 6.9, -8.8, .75], b: 1 }],
    luz: [[-3.6, -6.4], [3.7, -6.4], [-9.6, -7.2], [9.7, -6.9]] },
  // II. El nido de la Reina: un barco que no salió nunca y la puesta en cuencos de sal
  salinas: { jefe: 'cangreja', p: [
    { d: ['ar_quilla', -1.2, -9.6, 1.36, .10], c: [-5.2, -9.0, 2.8, -9.6, 2.6], f: 1 }, { d: ['ar_carga', -5.0, -5.5, 1, .1], c: [-6.0, -5.6, -3.8, -5.4, .5], b: 1 },
    nido(7.4, -5.8, 1.25, 1), nido(-8.6, -2.0, 1.1, 2), nido(9.2, 3.4, 1.1, 4), nido(-6.6, 7.4, 1.25, 5), nido(3.4, 10.0, .95, 0),
    { d: ['ar_salpilar', -10.9, 3.4, 1, 1], c: [-10.9, 3.4, .95] }, { d: ['ar_salpilar', 11.4, -1.6, 1.1, 3], c: [11.4, -1.6, 1.0] }, { d: ['ar_salpilar', 5.4, -10.6, 1.25, 5], c: [5.4, -10.6, 1.1] },
    { d: ['ar_ancla', -10.4, -7.4, 1, .7], c: [-10.4, -7.4, .8] }], luz: [] },
  // III. El ábside del Serafín: lo que guarda es el contrato, y el contrato está sobre el altar
  jardin: { jefe: 'serafin', p: [
    { d: ['ar_altar', 0, -8.0, 1, 0], c: [-1.6, -8.0, 1.6, -8.0, 1.3], f: 1 },
    ...[-2.62, -2.09, -1.571, -1.05, -.52].map(abside),
    ...[[-6.0, -3.2, 0], [6.0, -3.2, 2], [-6.6, 2.6, 1], [6.6, 2.6, 0], [-5.4, 8.4, 2], [5.6, 8.2, 1]].map(([x, z, k]) => ({ d: ['ar_columna' + k, x, z, 1, k * 2 + x], c: [x, z, .78] })),
    { d: ['ar_cabeza', 10.6, 6.0, 1, -.7], c: [10.6, 6.0, 1.65] }, { d: ['ar_mano', -10.6, 5.6, 1, .5], c: [-10.6, 5.6, 1.15] }], luz: [[-2.1, -6.6], [2.1, -6.6]] },
  // IV. La mesa del Acreedor: su libro es el suelo y lo que pagaron los reyes, las paredes
  cosmos: { jefe: 'rape', alto: (x, z) => Math.abs(x) < 6.1 && Math.abs(z) < 4.2 ? .17 : 0, p: [
    { d: ['ar_libro', 0, 0, 1.25, 0], f: 1 },
    { d: ['ar_monedas1', -8.6, -5.6, 1.15, .3], c: [-8.3, -5.0, 1.75] }, { d: ['ar_monedas1', 9.0, -5.2, 1.05, 2.6], c: [8.8, -5.4, 1.6] }, { d: ['ar_monedas2', -9.6, 4.6, 1.1, 1], c: [-9.6, 4.6, 1.5] }, { d: ['ar_monedas2', 9.4, 5.6, 1.15, 4], c: [9.4, 5.6, 1.5] },
    { d: ['ar_tintero', -3.4, -8.8, 1.05, .4], c: [-3.4, -8.8, 1.35] }, { d: ['ar_pluma', 2.7, -8.2, 1.1, .1], c: [2.7, -8.2, .55] },
    { d: ['ar_corona', 5.6, -10.4, 1.7, .5], c: [5.6, -10.4, 1.8], b: 1 }, { d: ['ar_corona', -4.6, 9.6, 1.15, 2], c: [-4.6, 9.6, 1.35], b: 1 }], luz: [] },
};
// ¿a qué distancia (menos el radio) queda x,z de un choque?
export const toca = (c, x, z) => { if (c.length < 5) return Math.hypot(x - c[0], z - c[1]) - c[2]; const dx = c[2] - c[0], dz = c[3] - c[1], t = Math.max(0, Math.min(1, ((x - c[0]) * dx + (z - c[1]) * dz) / (dx * dx + dz * dz))); return Math.hypot(x - c[0] - dx * t, z - c[1] - dz * t) - c[4]; };
// lo que toca en esta sala: fuera lo que taparía la entrada. segs: pasos que llegan a la sala
const estorba = (c, e, segs) => segs.some(([a, b, w]) => { for (let i = 0; i <= 24; i++) { const x = a.x + (b.x - a.x) * i / 24 - e.x, z = a.z + (b.z - a.z) * i / 24 - e.z, d = Math.hypot(x, z); if (d > 6.5 && d < 24 && toca(c, x, z) < Math.min(w, 2.6) + .2) return true; } return false; });
// la pieza principal no se quita: si la entrada llega por detrás, se adelanta para que quepa el paso
const corre = (q, dz) => ({ ...q, d: [q.d[0], q.d[1], q.d[2] + dz, q.d[3], q.d[4]], c: q.c.length < 5 ? [q.c[0], q.c[1] + dz, q.c[2]] : [q.c[0], q.c[1] + dz, q.c[2], q.c[3] + dz, q.c[4]] });
export const monta = (A, e, segs) => A.p.map(q => !q.c || !estorba(q.c, e, segs) ? q : q.f ? corre(q, 1.7) : null).filter(Boolean).map(q => ({ ...q, c: q.c && (q.c.length < 5 ? [q.c[0] + e.x, q.c[1] + e.z, q.c[2]] : [q.c[0] + e.x, q.c[1] + e.z, q.c[2] + e.x, q.c[3] + e.z, q.c[4]]) }));
