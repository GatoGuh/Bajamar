// Iconos tallados (tools/talla.py): habilidades, apoyos, interfaz y nudos del árbol. Cada uno es una casilla de su lámina.
const L = {
  ta: 'cleave,slam,spin,flicker,leap,harpoon,fan,rain,mine,arc,fire,nova,orb,ink,fish,turret,cry,dash,pot,sent,rod',
  us: 'bolsa,ajustes,pueblo,cerrar,todo,arma,armadura,joya,contrato,casco,guantes,botas,amuleto,mas,izq,der',
  ap: 'multi,perfora,cadena,eco,fuego,frio,rayo,brutal,critico,area,conc,veloz,sangui,pacto,ejec,espuma,segundo,banco,corros,cadaver,gatillo',
  nu: 'clavo0,clavo1,flor0,flor1,sello0,sello1',
}; for (const k in L) L[k] = L[k].split(',');
const ic = (c, k) => `<i class="${c}" style="background-position:${(L[c].indexOf(k) / (L[c].length - 1) * 100).toFixed(3)}% 0"></i>`;
export const talla = k => ic('ta', k), uso = k => ic('us', k), apoyo = k => ic('ap', k), nudo = k => ic('nu', k);
