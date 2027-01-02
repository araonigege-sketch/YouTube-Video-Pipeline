// Proof of the look: the vase, the opening puzzle, a label, a journey
import{paintTree,people}from'../tree.js';
export default({S,w,we,type:Q,vase:V,art:A,K,...k})=>{
const{X,W,H,mix,ease,pr,E,cl}=K;
const N=Object.fromEntries([['zeus',1.75,1.10,'ZEUS',1,.56],['perseus',-2.15,2.05,'PERSEUS',0,.50],['electryon',-1.15,2.85,'ELECTRYON',0,.36,'apollo'],['alcmene',-.1,3.55,'ALCMENE',0,.36,'aphrodite'],['herakles',1.75,4.28,'HERACLES',0,.52]].map(([id,x,y,name,god,r,sil])=>[id,{id,x,y,name,god,r:r||.36,k:sil||id,s:sil?1:0}]));
const figs=['zeus','perseus','herakles','apollo_s','aphrodite_s','poseidon','danae','apollo','dionysos','aphrodite','medusa','athena','void'];const line1=new Set(['zeus','perseus','electryon','alcmene','herakles']);
const knot=(g,t,a)=>{const p=i=>E(t,a+i,a+i+.7);const z=N.zeus,P=N.perseus,e=N.electryon,l=N.alcmene,h=N.herakles;
 V.line(g,[[z.x,z.y],[P.x,z.y],[P.x,P.y-P.r]],p(.6),{hot:1,w:.034});V.line(g,[[z.x,z.y+z.r],[h.x,h.y-h.r]],p(1.2),{hot:1,w:.034});
 const c='#f4e3bd';V.line(g,[[P.x,P.y+P.r],[P.x,e.y],[e.x-e.r,e.y]],p(2),{c});V.line(g,[[e.x,e.y+e.r],[e.x,l.y],[l.x-l.r,l.y]],p(2.4),{c});V.line(g,[[l.x,l.y+l.r],[l.x,h.y],[h.x-h.r,h.y]],p(2.8),{c});
 const on={zeus:0,perseus:.3,electryon:1.8,alcmene:2.2,herakles:.9};for(const n of Object.values(N))V.medal(g,{...n,at:n.id=='perseus'?'l':'r'},p(on[n.id]),{hot:n.id=='zeus'||n.id=='perseus'||n.id=='herakles'?1:0})};
await_(V.load(figs));
S('In 1582',(a0)=>({need:[],kind:'vase',f(t,a,b){V.draw(t,{x:-.05,y:2.70,w:mix(8.1,7.5,pr(t,a,b))},(g)=>knot(g,t,a-1),{amb:.34})}}),.3);
S('And if you flew',()=>({need:[],kind:'vase',f(t,a,b){const q=pr(t,a,b);V.draw(t,q<.5?{x:0,y:3.5,w:mix(19,18,q*2),ly:0}:{x:mix(-.5,.5,q),y:3.3,w:40,ly:0,up:1.2},(g,v)=>paintTree(V,g,v,{hot:line1,lit:q<.5?line1:null}),{amb:.40})}}),.1);
S('But none of',()=>A('douris',[.44,.34,1.25],[.45,.33,1.33],{amb:.5,txt:[{kind:'lower',big:['Aphrodite'],small:['Named in paint, about 480 BC'],t0:w('none of',-.3),t1:w('In his letter',.9)}]}),.3);
S('In his letter',()=>k.land('eur',[[0,28.6,37.2,2.6,-4,50],[1,29.0,37.2,2.45,4,48]],{tint:[.84,.78,.74],ex:2.4,labs:[['BOEOTIA',23.1,38.35,0,66,'l'],['HATTUSA',34.6,40.02,0,66,'u']],routes:[[[[34.6,40.02],[31,40.1],[27,39.6],[23.1,38.35]],'#d79b3c']]}),.3);
};
let Pn=[];const await_=p=>Pn.push(p);export const ready=()=>Promise.all(Pn);
