// Sombra en dos partes: la de los decorados se guarda y solo se rehace cuando cambia algo; en cada fotograma se copia y encima se dibujan héroe y enemigos.
// La capa 2 es solo de sombra: mallas ligeras que la cámara del juego nunca ve.
export const SOLO_SOMBRA = 2;
const PASO = 1.2; // metros que se aleja el centro antes de rehacer la parte guardada
export class Sombras {
  constructor(R, luz, grp) {
    this.R = R; this.luz = luz; this.grp = grp; this.on = false; this.fijo = null; this.sig = ''; this.hechas = 0; luz.shadow.camera.layers.enable(SOLO_SOMBRA);
    const sm = R.shadowMap, r0 = sm.render.bind(sm), gl = R.getContext(), lim = R.clear; this.gl = gl;
    sm.render = (L, S, C) => {
      if (!this.on || !L.includes(luz)) return r0(L, S, C); const sh = luz.shadow, sig = this.firma(), G = this.G;
      // 1. decorados quietos, a su propio mapa
      if (sig !== this.sig || !this.fijo) { this.sig = sig; this.hechas++; const vivo = sh.map, oc = []; for (const o of S.children) if (o !== grp && o.visible) { oc.push(o); o.visible = false; } for (const o of grp.children) if (o.visible && o.uV) { oc.push(o); o.visible = false; } sh.map = this.fijo; sm.needsUpdate = true; r0(L, S, C); this.fijo = sh.map; sh.map = vivo; for (const o of oc) o.visible = true; }
      // 2. copia y lo que se mueve
      const oc = []; for (const o of G) if (o.visible) { oc.push(o); o.visible = false; }
      R.clear = (...a) => { const src = R.properties.get(this.fijo).__webglFramebuffer, dst = R.properties.get(sh.map).__webglFramebuffer; if (R.getRenderTarget() !== sh.map || !src || !dst) return lim.apply(R, a); const n = sh.mapSize.x; gl.bindFramebuffer(gl.READ_FRAMEBUFFER, src); gl.blitFramebuffer(0, 0, n, n, 0, 0, n, n, gl.DEPTH_BUFFER_BIT, gl.NEAREST); gl.bindFramebuffer(gl.READ_FRAMEBUFFER, null); };
      sm.needsUpdate = true; try { r0(L, S, C); } finally { R.clear = lim; for (const o of oc) o.visible = true; }
    };
  }
  // qué hay y dónde. Lo que cambia a menudo (`uV`) pasa a dibujarse con lo que se mueve
  firma() {
    const p = this.luz.position, G = this.G = []; let h = 17; const m = v => { h = (Math.imul(h, 31) + (v * 512 | 0)) | 0; }; m(p.x); m(p.y); m(p.z); m(this.cv || 0);
    for (const o of this.grp.children) { if (o.uP) { G.push(o); continue; } let q = 7, da = 0; o.traverse(c => { if (c.castShadow) { da = 1; q = (Math.imul(q, 31) + (c.id * 977) + ((c.position.x * 811 + c.position.y * 733 + c.position.z * 919 + c.rotation.x * 431 + c.rotation.y * 557 + c.rotation.z * 613 + c.scale.x * 101 + c.scale.y * 211) * 64 | 0) + (c.visible ? 5 : 0) + (c.isInstancedMesh ? c.instanceMatrix.version * 7 + c.count : 0)) | 0; } }); if (!da) { G.push(o); continue; } q = (q + (o.visible ? 3 : 0)) | 0;
      if (o.uH !== undefined && o.uH !== q) { o.uN = (o.uN || 0) + 6; if (o.uN > 20) o.uV = 1; } else if (o.uN) { o.uN--; if (!o.uN) o.uV = 0; } o.uH = q; if (o.uV) m(.5); else { m(q % 4099); G.push(o); } }
    return h;
  }
  // centro de la sombra: quieto hasta alejarse PASO, y siempre a saltos de un punto entero para que el borde no tiemble
  centro(a, b, c, tx) { if (!this.c || Math.abs(a - this.c[0]) > PASO || Math.abs(b - this.c[1]) > PASO) this.c = [Math.round(a / tx) * tx, Math.round(b / tx) * tx, c]; return this.c; }
  nueva() { this.c = null; this.sig = ''; }
}
