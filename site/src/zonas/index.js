// Fichas de zona: todo lo que define una zona, en un solo archivo. Los demás módulos recogen de aquí lo que les toca, así que una zona nueva es su ficha y una línea en FICHAS.
// Solo datos (también se leen sin navegador). Los modelos van aparte, en `arte.js`, y las reglas nuevas de misión, en `reglas.js`.
// Campos: id, act, tras (zona detrás de la que va), b (bioma), zona (texto, nivel, tamaño, premio), mision, bioma (contratos), huecos, contratos, color y dibujo (Catastro), ambiente (AMB),
// aspecto (LOOK), luz (LUZ), piedra (PIEDRA), hierba, cierre (CIERRE), escenas (SCENES) y enemigos: { id: { mob (MOBS), detalle, sangre, voz, usa } }
import n8 from './n8.js';
import n9 from './n9.js';
import a7 from './a7.js';
import a9 from './a9.js';
export const FICHAS = [n8, n9, a7, a9];
// `vieja`: la zona ya estaba en ACT; no se coloca, solo se le cambia lo que diga `zona`
// un campo de todas las fichas, por bioma
export const por = c => Object.fromEntries(FICHAS.filter(f => f[c] !== undefined).map(f => [f.b, f[c]]));
// un campo de los enemigos de todas las fichas, por enemigo
export const deEnemigos = c => Object.fromEntries(FICHAS.flatMap(f => Object.entries(f.enemigos || {})).filter(([, e]) => e[c] !== undefined).map(([k, e]) => [k, e[c]]));
export const HUECOS = FICHAS.filter(f => f.huecos).map(f => f.b), CONTRATOS = FICHAS.filter(f => f.contratos).map(f => f.b);
