// Simula el ajuste automático de resolución con distintos costes y pantallas: node tools/ritmo.mjs site/src/render.js
import fs from 'fs';
const s=fs.readFileSync(process.argv[2],'utf8'),i=s.indexOf('  ritmo(dt) {'),j=s.indexOf('  // cuánto cuesta cada cosa',i),f=new Function('dt',s.slice(i,j).trim().replace(/^ritmo\(dt\) \{/,'').replace(/\}\s*$/,''));
// coste = fijo + píxeles·escala²; la pantalla redondea al siguiente múltiplo del refresco (o no, si hay varios búferes)
for(const [n,fijo,px] of [['media suya',6.9,13.5],['media, escena cargada',7,19],['pesa lo fijo',22,2],['ligera',5,8]])for(const hz of [0,60,120]){
 const o={tier:1,auto:false,scale:1,w:804,h:360,resize(){},applyQ(){}};let hist=[],t=0,sum=0,k=0;while(t<120){let ms=fijo+px*o.scale**2;ms=hz?Math.ceil(ms/(1000/hz)-.02)*1000/hz:Math.max(16.7,ms);f.call(o,ms/1000);t+=ms/1000;if(!hist.length||hist.at(-1)!==o.scale.toFixed(2))hist.push(o.scale.toFixed(2));if(t>30){sum+=ms;k++}}
 console.log(n.padEnd(22),hz?hz+' Hz':'libre','fps',(1000*k/sum).toFixed(0),'escalas',hist.slice(0,9).join(' '))}
