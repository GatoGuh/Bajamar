// Todo lo que se enseña con nombre tiene que tenerlo: una propiedad «n» de más lo pisa con un número
import * as D from '../site/src/data.js';import * as S from '../site/src/story.js';let m=0;const ve=(q,o)=>{for(const i in o){const v=o[i];if(v&&typeof v==='object'&&'n'in v&&(typeof v.n!=='string'||!v.n)){console.log('sin nombre',q,i,v.n);m++}}};
for(const M of[D,S])for(const k in M)if(M[k]&&typeof M[k]==='object')ve(k,M[k]);for(const k in D.SK)for(const f of['n','d'])if(typeof D.SK[k][f]!=='string'){console.log(k,f);m++}
console.log(m?'MAL '+m:'todos los nombres bien');process.exit(m?1:0)
