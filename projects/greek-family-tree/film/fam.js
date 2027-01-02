// Shots on the family vase. T = a place in the great tree (the camera travels, the named people light up, new ones are painted as they are spoken). B = a small group painted larger on the same vase, for one story.
import{people,paintTree,figs,PARENT}from'./tree.js';
export{people,figs};
export const BORN={};export const born=(ids,t,step=0)=>ids.split(' ').forEach((i,n)=>{if(!people[i])console.error('no person '+i);if(BORN[i]==null||BORN[i]>t+n*step)BORN[i]=t+n*step});
export const fam=k=>{const{K,vase:V,cards}=k,{W,H,X,mix,ease,pr,E,cl,nz}=K,ids=s=>s?s.split(' '):[];
const fit=(s,o={})=>{if(typeof s!='string')return s;const P=ids(s).map(i=>people[i]||console.error('no person '+i)).filter(Boolean),x0=Math.min(...P.map(p=>p.x))-.56,x1=Math.max(...P.map(p=>p.x))+.56,y0=Math.min(...P.map(p=>p.y))-.46,y1=Math.max(...P.map(p=>p.y))+.58,w=Math.max((x1-x0)*1.10,(y1-y0)*16/9*1.10,o.min||(P.length<2?3.3:3.9));return{x:(x0+x1)/2+(o.dx||0),y:(y0+y1)/2+.035*w+(o.dy||0),w:o.w||w}};
const WHOLE=(x=0)=>({x,y:4.5,w:25}),OBJ=(x=0)=>({x,y:5.1,w:39});
const blend=(A,B,v)=>{const d=Math.hypot(B.x-A.x,(B.y-A.y)*1.5),far=Math.max(0,d-Math.max(A.w,B.w)*.45);return{x:mix(A.x,B.x,v),y:mix(A.y,B.y,v),w:mix(A.w,B.w,v)+Math.min(14,far*1.0)*Math.sin(Math.PI*v)}};
// keys: [[time, place, how long the move takes],...]; the first place holds from the start
const path=(t,ks)=>{let c=ks[0][1];for(const[t0,to,d=1.2]of ks.slice(1)){const v=ease(pr(t,t0,t0+d));if(v>0)c=blend(c,to,v)}return c};
// a set that grows: 'a b c' or [['a b',time],['c',time2]]
const grow=(q,t)=>{if(!q)return null;const s=new Map;if(typeof q=='string'){ids(q).forEach(x=>s.set(x,1));return s}for(const[i,t0]of q){const e=t0==null?1:ease(cl((t-t0+.04)/.32));if(e>0)ids(i).forEach(x=>s.set(x,Math.max(e,s.get(x)||0)))}return s};
const shadowText=(s,x,y,px,a,o={})=>{if(a<=0)return;X.save();X.globalAlpha=a;X.font=`${px}px ${o.f||'CorB'}`;X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.strokeStyle='rgba(10,7,6,.94)';X.lineWidth=px*.30;X.strokeText(s,x,y);X.fillStyle=o.c||'#f0cf95';X.fillText(s,x,y);X.restore()};
// a role written under a name, in screen pixels so that it is always readable
const role=(x,y,w,s,a,c)=>{const[u,v]=V.at(x,y),px=Math.max(50,Math.min(66,1920/w*.235));if(window.NLOG&&a>0)window.NLOG.push(["·"+s,u,v+px*.5,-1]);shadowText(s,u,v,px,a,{c})};
// gold thread between two people who are far apart on the tree
const thread=(g,A,B,v,o={})=>{if(v<=0)return;const dx=B.x-A.x,dy=B.y-A.y,d=Math.hypot(dx,dy)||1,b=o.bow??Math.min(1.1,.28*d),nx=dy/d,ny=-dx/d,s=ny>0?-1:1,mx=(A.x+B.x)/2+nx*b*2*s,my=(A.y+B.y)/2+ny*b*2*s,q=(t)=>{const u=1-t;return[u*u*A.x+2*u*t*mx+t*t*B.x,u*u*A.y+2*u*t*my+t*t*B.y]};const P=[];let i0=0,i1=60;for(let i=0;i<=60;i++){const p=q(i/60);if(Math.hypot(p[0]-A.x,p[1]-A.y)<A.r*1.06)i0=i}for(let i=60;i>=0;i--){const p=q(i/60);if(Math.hypot(p[0]-B.x,p[1]-B.y)<B.r*1.06)i1=i}for(let i=i0;i<=i1;i++)P.push(q(i/60));if(P.length<2)return;V.line(g,P,v,{hot:1,w:o.w||.030,r:0,c:o.c,dash:o.dash})};
// ---- T: o.cam [[t,place,dur],..] or o.at (place) · lit/hot sets · on [[ids,time,step]] paint them now (they stay painted from then on) · link [[a,b,t,o]] · role {id:[text,t]}
const T=(o={})=>(a,b)=>{for(const[i,t,s]of o.on||[])born(i,t,s??.22);const spec=o.cam||[[a,o.from||{...fit(o.at),w:fit(o.at).w*1.10}],[a,fit(o.at),b-a]],ks=spec.map(([t,p,d])=>[t,fit(p,o),d]);
 for(const q of[o.lit,o.hot])if(q)for(const i of typeof q=='string'?ids(q):q.flatMap(e=>(e[1]??0)>b?[]:ids(e[0])))if(!o.all&&(BORN[i]==null||BORN[i]>b))console.error(`tree shot at ${a.toFixed(1)}: ${i} is lit but not painted yet`);
 const view=t=>{const c=path(t,ks),e=pr(t,a,b);return{x:c.x+.05*nz(t*.17),y:c.y,w:c.w*mix(1.03,.98,e),up:(o.up??.25)*(1-e*.6)}};
 const self={view,sig:o.v||o.vt?null:'T',need:[],kind:'vase',use:o.use||'tree'+Math.round(a),tx:o.txt,text:o.txt?.length,done:()=>o.done||[],f(t){const cam=(self.eff||view)(t),lit=grow(o.lit,t),hot=grow(o.hot,t),v=o.vt?i=>o.vt(i,t):o.v||(o.all?()=>1:i=>BORN[i]==null?0:E(t,BORN[i],BORN[i]+.85));
  V.draw(t,cam,(g,w)=>{paintTree(V,g,w,{lit,hot,v,ghost:o.ghost??(o.v||o.vt||o.all?0:.24)});for(const[i,j,t0,q]of o.link||[])thread(g,people[i],people[j],E(t,t0,t0+(q?.d||.9)),q);o.paint?.(g,t,a,b)},{amb:o.amb??.34});
  for(const[i,[s,t0,c_]]of Object.entries(o.role||{})){const p=people[i];role(p.x,p.y+p.r*1.13+.245,cam.w,s,E(t,t0,t0+.4),c_)}o.over?.(t,a,b);cards(t,o.txt)}};return self};
// ---- B: nodes [id, x, y, time, {r,role,name,k,s,at,hot,dim,pos(t),god}] · links [kind, from, to, time, {c,dash,bus}] kind d = parent(s) to child ('a+b' for a couple), h = couple, c = free curve
const B=(nodes,links=[],o={})=>(a,b)=>{const N={};for(const[id,x,y,t,q={}]of nodes){const p=people[id.replace(/\d$/,'')]||{},r=q.r||o.r||.46;N[id]={...p,id,x,y,r,t0:t??a-9,np:q.np||r*.44,mw:q.mw||r*3.6,...q};if(!N[id].k){console.error('band: no portrait for '+id)}}
 const L=Object.values(N),ext=()=>{const x0=Math.min(...L.map(p=>p.x-(p.at=='l'?p.r*4.6:p.r*1.5))),x1=Math.max(...L.map(p=>p.x+(p.at=='r'?p.r*4.6:p.r*1.5))),y0=Math.min(...L.map(p=>p.y-p.r)),y1=Math.max(...L.map(p=>p.y+p.r*(p.at&&p.at!='b'?1:p.role?2.45:1.9))),w=Math.max((x1-x0)*1.07,(y1-y0)*16/9*1.10,5);return{x:(x0+x1)/2,y:(y0+y1)/2+.03*w,w}},E0=o.cam||ext(),ks=Array.isArray(E0)?E0:[[a,{...E0,w:E0.w*1.06}],[a,{...E0,w:E0.w*.975},b-a]];
 const view=t=>{const c=path(t,ks),e=pr(t,a,b);return{x:c.x+mix(-.07,.07,e),y:c.y,w:c.w,up:.25*(1-e)}};
 const self={ev:[...nodes.map(n=>n[3]),...links.map(l=>l[3])].filter(t=>t>a-.3&&t<b-.2),view,sig:L.map(n=>[n.id,n.pos?'~':n.x+','+n.y]),need:[],kind:'vase',use:o.use||'band'+Math.round(a),tx:o.txt,text:o.txt?.length,done:()=>o.done||[],f(t){const c=(self.eff||view)(t);const at=id=>{const n=N[id];if(!n){console.error('band: no '+id);return{x:0,y:0,r:.1}}const q=n.pos?.(t);return q?{...n,x:q[0],y:q[1],r:n.r*(q[2]??1),a:q[3]}:n};
  V.draw(t,c,(g,w)=>{o.under?.(g,t,a,b);
   for(const[kd,f,to,t0,q={}]of links){const v=E(t,t0,t0+(q.d||.7));if(v<=0)continue;const D=at(to),hot=q.hot??1,S={hot,w:q.w||.036,c:q.c||(hot?undefined:'#f4e3bd'),dash:q.dash,dim:q.dim||0};
    if(kd=='h'){const A=at(f);const ux=D.x-A.x,uy=D.y-A.y,d=Math.hypot(ux,uy),nx=-uy/d*.045,ny=ux/d*.045;for(const e_ of[-1,1])V.line(g,[[A.x+ux/d*A.r+nx*e_,A.y+uy/d*A.r+ny*e_],[D.x-ux/d*D.r+nx*e_,D.y-uy/d*D.r+ny*e_]],v,{...S,w:.026})}
    else if(kd=='c')thread(g,at(f),D,v,{...q,w:.036});
    else{const Q=f.split('+').map(at),x=Q.reduce((s,p)=>s+p.x,0)/Q.length,y=Q.length>1?Q[0].y:Q[0].y+Q[0].r*(Q[0].at&&Q[0].at!='b'?1:Q[0].role?2.5:1.95),bus=q.bus??D.y-D.r-.20;V.line(g,Math.abs(x-D.x)<.03?[[x,y],[D.x,D.y-D.r]]:[[x,y],[x,bus],[D.x,bus],[D.x,D.y-D.r]],v,S)}}
   for(const n0 of L){const n=at(n0.id),v=E(t,n0.t0,n0.t0+.8);if(n.r<=.02)continue;V.medal(g,{...n,name:n.r<n0.r*.6?'':n.name},v,{hot:typeof n0.hot=='function'?n0.hot(t):n0.hot||0,dim:typeof n0.dim=='function'?n0.dim(t):n0.dim||0})}
   o.paint?.(g,t,a,b,at)},{amb:o.amb??.36,lx:o.lx});
  for(const n0 of L)if(n0.role){const n=at(n0.id),[s,t0,cc]=n0.role;if(n.r<n0.r*.6)continue;const p=n0.at&&n0.at!='b'?null:[n.x,n.y+n.r*1.13+n.np*1.62];if(p)role(...p,c.w,s,E(t,t0,t0+.4)*(1-(typeof n0.dim=='function'?n0.dim(t):n0.dim||0)*.75),cc)}
  o.over?.(t,a,b);cards(t,o.txt)}};return self};
// the whole vase, turning: from a place, out, round and in to another
const TURN=(from,to,o={})=>(a,b)=>T({...o,cam:[[a,from],[a,WHOLE(mix(fit(from).x,fit(to).x,.5)),(b-a)*.48],[a+(b-a)*.46,to,(b-a)*.50]]})(a,b);
return{T,B,TURN,WHOLE,OBJ,fit,role,thread,shadowText,V,people}};
