// Lo mismo que hace three por píxel, con menos cuentas. Los píxeles son lo que ahoga al móvil de Jan (Mali-G68: 38 de 52 ms), no los triángulos.
import * as T from '../lib/three.module.js';
const C = T.ShaderChunk, cambia = (k, a, b, f) => { const s = C[k], i = s.indexOf(a), j = i < 0 ? -1 : s.indexOf(b, i); if (i < 0 || j < 0) { console.warn('barato: three ha cambiado', k); return; } C[k] = s.slice(0, i) + f + s.slice(j); };
// sombra: tres lecturas ya suavizadas por la gráfica en triángulo girado, con un solo seno y coseno en vez de diez
cambia('shadowmap_pars_fragment', 'float phi = interleavedGradientNoise', '}\n\t\t\treturn mix( 1.0, shadow, shadowIntensity );', `float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2; vec2 c0 = vec2( cos( phi ), sin( phi ) ) * .72; vec2 c1 = vec2( -.5 * c0.x - .866 * c0.y, .866 * c0.x - .5 * c0.y );
				shadow = ( texture( shadowMap, vec3( shadowCoord.xy + c0 * radius, shadowCoord.z ) ) + texture( shadowMap, vec3( shadowCoord.xy + c1 * radius, shadowCoord.z ) ) + texture( shadowMap, vec3( shadowCoord.xy - ( c0 + c1 ) * radius, shadowCoord.z ) ) ) * .33333;
			`);
// luz directa: un solo vector medio y un solo Fresnel; la visibilidad, con la aproximación de Hammon. De espaldas a la luz no se calcula nada
cambia('lights_physical_pars_fragment', 'void RE_Direct_Physical(', 'void RE_IndirectDiffuse_Physical(', `void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float nl = dot( geometryNormal, directLight.direction ); if ( nl <= 0. ) return; nl = min( nl, 1. );
	vec3 ir = nl * directLight.color, h = normalize( directLight.direction + geometryViewDir );
	float nv = saturate( dot( geometryNormal, geometryViewDir ) ), nh = saturate( dot( geometryNormal, h ) ), vh = saturate( dot( geometryViewDir, h ) ), a = material.roughness * material.roughness, a2 = a * a, q = nh * nh * ( a2 - 1. ) + 1.;
	float f = exp2( ( -5.55473 * vh - 6.98316 ) * vh ), v = .5 / max( mix( 2. * nl * nv, nl + nv, a ), 1e-5 );
	reflectedLight.directSpecular += ir * mix( material.specularColorBlended, vec3( material.specularF90 ), f ) * ( v * RECIPROCAL_PI * a2 / ( q * q ) ) * material.multiScatteringCompensation;
	reflectedLight.directDiffuse += ir * BRDF_Lambert( material.diffuseContribution ) * ( 1. - mix( material.specularColor, vec3( material.specularF90 ), f ) );
}
`);
// pinta solo el fondo (sin color) de lo que lleva hojas: así cada píxel de una copa se ilumina una vez y no una por hoja
export const SIN_COLOR = 'gl_FragColor=vec4(0.);';
// parte una malla grande en trozos con los mismos vértices, para no enviar lo que queda fuera de la pantalla
export function trocea(m, lado = 11, alto = 1) {
  const g = m.geometry, P = g.attributes.position.array, I = g.index.array, B = new Map(); for (let t = 0; t < I.length; t += 3) { const a = I[t] * 3, k = Math.floor(P[a] / lado) * 4096 + Math.floor(P[a + 2] / lado); let b = B.get(k); if (!b) B.set(k, b = []); b.push(I[t], I[t + 1], I[t + 2]); }
  const o = new T.Group(); o.renderOrder = 0; for (const b of B.values()) { const q = new T.BufferGeometry(); for (const n in g.attributes) q.setAttribute(n, g.attributes[n]); q.setIndex(new T.BufferAttribute(new Uint32Array(b), 1)); let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, z0 = 1e9, z1 = -1e9; for (const i of b) { const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2]; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; if (z < z0) z0 = z; if (z > z1) z1 = z; } q.boundingSphere = new T.Sphere(new T.Vector3((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), Math.hypot(x1 - x0, y1 - y0, z1 - z0) / 2 + alto); const c = new T.Mesh(q, m.material); c.receiveShadow = m.receiveShadow; c.renderOrder = m.renderOrder; c.position.copy(m.position); o.add(c); }
  o.trozos = 1; o.fuera = () => { for (const c of o.children) c.geometry.dispose(); }; return o;
}
