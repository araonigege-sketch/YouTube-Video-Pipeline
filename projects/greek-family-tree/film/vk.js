// Everything a chapter of this episode needs in one place
import{common}from'./parts/common.js';import{fam,figs}from'./fam.js';import{PARENT}from'./tree.js';import{myth}from'./myth.js';import M from'./meta.js';
let P=null;export const ready=()=>P;
export const vk=k=>{const C=common(k),F=fam(k),Y=myth(k,C,F),{w,we,K,art,clip}=k;P??=Promise.all([k.vase.load([...new Set([...figs,'medusa','danae','europa','woman','zeust','triton','nike'])]),Y.ready]);
const SA=16/9,num=s=>s.split(',').map(Number);
// Q(key,'x,y,h x,y,h',o): aim with the source picture's own co-ordinates; h = how much of its height is seen. One point = a slow push in
const Q=(key,s,o={})=>{const m=M[key];if(!m){console.error('no picture '+key);return C.A?.(key,'.5,.5,1 .5,.5,1.05')}const[md,b,ar]=m,P2=s.trim().split(/\s+/).map(num);if(P2.length<2){const[x,y,h]=P2[0];P2.splice(0,1,[x,y,h*1.045],[x,y,h*.955])}
 const f=([x,y,h])=>{if(md=='x')return[(x-b[0])*ar/b[2]/SA+.5,(y-b[1])/b[2]+.5,b[2]/h];const bw=b[2]-b[0],bh=b[3]-b[1],ia=bw*ar/bh;return[(x-b[0])/bw,(y-b[1])/bh,Math.min(1,ia/SA)*bh/h]};return art(key,f(P2[0]),f(P2[1]),{amb:.62,par:md=='x'?.018:.028,dol:md=='x'?.05:.10,motes:10,...o})};
const V9=(key,o={})=>clip(key,{z:[1.03,1.12],...o});
const G={tint:'#ffd9a0',ta:.35};
const lb=(a,b,big,small='',o={})=>({kind:'lower',big:[].concat(big),small:[].concat(small),t0:typeof a=='number'?a:w(a,-.05),t1:typeof b=='number'?b:we(b,.25),...o});
// the date ruler, years before Christ; the map under it is Greece and the Aegean unless told otherwise
const RB=(y,p,big,lines,o={})=>k.ruler({map:o.map||'aeg',ll:o.ll||[19,34.5,31,42],at:o.at||[23,38.5],y0:-y,u:.022,from:Math.ceil((-y-260)/10)*10,to:y<0?-y+40-((-y+40)%10):Math.min(300,-y+260-((-y+260)%10)),step:10,maj:100,k:o.k||1.43,fmt:o.fmt||(q=>q<0?-q+' BC':q?'AD '+q:''),cam:o.cam||[[p-1.2,-2.6,2.3,6.0,-1.3,.6,0],[p+1.0,.55,1.55,3.9,.45,.75,0],[p+9,.65,1.42,3.5,.5,.75,0,'lin']],cards:[{big,px:o.px||190,lines,w:1.75,x:1.02,z:-.42,t:p+.15,ry:-.08}],pins:[{y:-y,t:p}]});
const LD=(tile,cam,o={})=>k.land(tile,cam,{tint:[.86,.80,.74],ex:2.2,...o});
k.PARENT_=PARENT;return{...k,...C,...F,...Y,...K,Q,CV:V9,G,lb,RB,LD}};
