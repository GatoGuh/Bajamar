// Escribe en site/sw.js la lista de archivos con su huella. Vercel lo ejecuta en cada despliegue.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs'; import { createHash } from 'node:crypto';
const R = new URL('../site/', import.meta.url), F = {}, h = b => createHash('sha256').update(b).digest('hex').slice(0, 12);
const walk = d => { for (const e of readdirSync(new URL(d, R), { withFileTypes: true }).sort((a, b) => a.name < b.name ? -1 : 1)) { const p = d + e.name; if (e.isDirectory()) walk(p + '/'); else if (p !== 'sw.js' && !p.endsWith('LICENSE.txt')) F[p] = h(readFileSync(new URL(p, R))); } }; walk('');
const s = readFileSync(new URL('sw.js', R), 'utf8'), n = s.replace(/^const F = .*;$/m, () => `const F = ${JSON.stringify(F)};`).replace(/^const V = .*;$/m, () => `const V = '${h(JSON.stringify(F))}';`);
writeFileSync(new URL('sw.js', R), n); console.log(Object.keys(F).length, 'archivos');
