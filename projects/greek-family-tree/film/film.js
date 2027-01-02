// Why do some Christians celebrate Christmas in January? Film core. Deterministic: every frame is a pure function of t (seconds of narration).
import * as THREE from 'three';
import{makeKit}from'./kit.js';import{makeWorlds}from'./worlds.js';import{makeRuler}from'./ruler.js';import{makeHook}from'./hook.js';import{makeStage}from'./stage.js';import{makeSpecials}from'./specials.js';import{makeRome}from'./rome.js';import{makeType}from'./type.js';import{makeVase}from'./vase.js';
const Q=new URLSearchParams(location.search),SC=+(Q.get('s')||1),FPS=30,W=1920,H=1080,XF=.18;
const out=document.getElementById('out');out.width=W*SC;out.height=H*SC;const X=out.getContext('2d');X.scale(SC,SC);
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,alpha:true});R.setPixelRatio(1);R.setSize(W*SC,H*SC,false);THREE.ColorManagement.enabled=false;R.outputColorSpace=THREE.LinearSRGBColorSpace;R.setClearColor(0,0);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,ease=x=>{x=cl(x);return x*x*x*(x*(x*6-15)+10)},soft=x=>{x=cl(x);return x*x*(3-2*x)},pr=(t,a,b)=>cl((t-a)/(b-a)),E=(t,a,b)=>{const v=ease(pr(t,a,b));return v<1e-6?0:v},outc=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const win=(t,a,b,f=.35)=>Math.min(E(t,a,a+f),1-E(t,b-f,b)),rnd=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const nz=x=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return mix(rnd(i),rnd(i+1),u)*2-1};
const keys=(t,ks)=>{if(t<=ks[0][0])return ks[0].slice(1);for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const a=ks[i-1],b=ks[i],p=(t-a[0])/(b[0]-a[0]),k=ks.length>2?ease(p):mix(p,ease(p),.4);return a.slice(1).map((v,j)=>mix(v,b[j+1],k))}return ks[ks.length-1].slice(1)};
const tex=(img,mip=true)=>{const t=new THREE.Texture(img);t.anisotropy=4;t.generateMipmaps=mip;t.minFilter=mip?THREE.LinearMipmapLinearFilter:THREE.LinearFilter;t.needsUpdate=true;return t};
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f&&f(c.getContext('2d'),w,h);return c};
const cover=(im,cx=.5,cy=.5,z=1,rot=0)=>{const iw=im.width||im.videoWidth,ih=im.height,k=Math.max(W/iw,H/ih)*z,hw=W/2/k/iw,hh=H/2/k/ih;if(!rot){cx=cl(cx,Math.min(.5,hw),Math.max(.5,1-hw));cy=cl(cy,Math.min(.5,hh),Math.max(.5,1-hh))}X.save();X.translate(W/2,H/2);if(rot)X.rotate(rot);X.drawImage(im,-cx*iw*k,-cy*ih*k,iw*k,ih*k);X.restore()};
const K={THREE,X,R,W,H,out,SC,FPS,cl,mix,ease,soft,pr,E,outc,back,win,rnd,nz,keys,tex,cv,cover};
let DUR=1;const norm=s=>s.toLowerCase().replace(/[’‘]/g,"'").normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9' ]+/g,' ').replace(/\s+/g,' ').trim();
const ALL=[];let kit,LAST=new Set,vig,grain,keep;
async function loadParts(){const D=await(await fetch('words.json')).json();DUR=D.dur;
 for(let n=1;n<=1;n++){let mod;try{mod=await import(`./parts/p${n}.js`)}catch(e){if(/Failed to fetch/.test(e.message)){console.log('no part '+n);continue}throw e}
  const Wd=D.parts[n-1].map(w=>[norm(w[0]),w[1],w[2]]),toks=[];Wd.forEach((w,i)=>w[0].split(' ').filter(Boolean).forEach(x=>toks.push([x,i])));let cur=0;const list=[],bare=x=>x.replace(/'s?$/,'');
  const memo={},find=(p,from)=>memo[p+from]??(memo[p+from]=find0(p,from)),find0=(p,from)=>{const q=norm(p).split(' ');for(let i=from;i<=toks.length-q.length;i++){let k=0;while(k<q.length&&bare(toks[i+k][0])==bare(q[k]))k++;if(k==q.length)return i}console.error(`part ${n}: “${p}” not found after “${toks.slice(from,from+8).map(x=>x[0]).join(' ')}”`);return from};
  const w=(p,d=0)=>Wd[toks[find(p,cur)][1]][1]+d,we=(p,d=0)=>{const i=find(p,cur)+norm(p).split(' ').length-1;return Wd[toks[i][1]][2]+d};
  const T0=n==1?0:D.parts[n-1][0][1]-.35,T1=n<1?D.parts[n][0][1]-.35:DUR;
  const S=(p,mk,lead=.12)=>{let a;if(p==null)a=T0;else if(typeof p=='number')a=p;else{const c=find(p,cur);cur=c;a=Wd[toks[c][1]][1]-lead}list.push({a,mk,at:p??'(start)'})};
  mod.default({S,w,we,...kit,K});await mod.ready?.();cur=0;
  list.forEach((s,i)=>{const a=s.a,b=(i+1<list.length?list[i+1].a+XF:T1+(n<1?XF:.05));if(b<=a+XF+.5)console.error(`part ${n}: “${s.at}” too short ${(b-a).toFixed(2)}`);
   cur=typeof s.at=='string'&&s.at[0]!='('?find(s.at,cur):cur;const cc=cur,o=s.mk(a,b);if(!o||!o.f){console.error(`part ${n}: “${s.at}” gives no shot`);return}ALL.push({a,b,f:t=>{cur=cc;o.f(t,a,b)},need:t=>[...(o.need||[]),...(o.dyn?o.dyn(t,a,b):[])],done:o.done?.(a,b),use:o.use?[].concat(o.use):[],free:o.free,text:o.text,tx:o.tx,kind:o.kind||'x',part:n,at:s.at})})}
 ALL.sort((p,q)=>p.a-q.a);
 // rule: a word written with the pen or a date on the ruler must be complete, then stay whole for at least a second before the next picture starts to come in
 ALL.forEach((s,i)=>{for(const[n,d]of s.done||[]){const h=(ALL[i+1]?.a??DUR)-d;s.hold=Math.min(s.hold??9,h);if(h<1)console.error(`“${n}” (${s.at}) is complete for only ${h.toFixed(2)} s before the cut at ${s.b.toFixed(2)}`)}});
 // a card that would leave before it can be read (or is marked hold) stays up over the next cut, until the next card needs the space
 const NO=/^$/,txt=c=>[].concat(c.big||'',c.small||'').join(' ').trim(),NEED=c=>Math.max(1.9,1.0+txt(c).split(/\s+/).length*.21)+.35;
 for(const s of ALL)for(const c of s.tx||[])if(c.kind!='quote'&&c.t0>s.a){const e=Math.min(c.t1??s.b,s.b),d=NEED(c)-(e-c.t0);if(d>0)c.t0=Math.max(c.t0-d,s.a+.12,...s.tx.filter(q=>q!=c&&q.t1<=c.t0+.3).map(q=>q.t1))}
 const C=ALL.flatMap(s=>(s.tx||[]).map(c=>[c,s])).sort((p,q)=>p[0].t0-q[0].t0);C.forEach(([c,s],i)=>{const n=[].concat(c.big||'',c.small||'').join(' ').trim().split(/\s+/).length,need=Math.max(1.9,1.0+n*.21)+.35,nx=C.slice(i+1).find(q=>q[0].t0>c.t0+.05);const lim=nx?nx[0].t0+.1:DUR,end=c.hold?c.t1:Math.min(Math.max(c.t0,s.a)+need,lim);const cap=!c.big&&c.kind!='quote';if(cap)c.t0=Math.min(c.t0,s.a+.2);c.t0=Math.max(c.t0,s.a);if(cap||NO.test(txt(c))){if(cap||c.t1<s.b+.1)c.t1=Math.min(Math.max(c.t1,c.t0+need),s.b+.1);return}if(end>Math.min(c.t1,s.b)+.05){c.t1=Math.max(c.t1<s.b?c.t1:0,end);if(c.t1>s.b-.2){c.g=1;OVER.push(c)}}})}
const OVER=[];
async function prep(t){const act=ALL.filter(s=>t>=s.a&&t<s.b).slice(-2);if(!act.length)act.push(ALL.find(s=>s.a>t)||ALL[ALL.length-1]);const now=new Set(act);for(const s of LAST)if(!now.has(s))s.free?.();LAST=now;await kit.ensure([...new Set(act.flatMap(s=>s.need(t)))]);return act}
const reset=()=>{X.globalAlpha=1;X.globalCompositeOperation='source-over';X.filter='none';X.shadowColor='transparent'};
function frame(t,act){reset();if(!act.length){X.fillStyle='#000';X.fillRect(0,0,W,H);return}
 X.save();act[0].f(t);X.restore();reset();if(act[1]){const s=act[1],k=ease((t-s.a)/(act[0].b-s.a));keep.g.setTransform(1,0,0,1,0,0);keep.g.drawImage(out,0,0);X.save();s.f(t);X.restore();reset();if(k<1){X.globalAlpha=Math.min(1,1-k);X.drawImage(keep.c,0,0,W,H)}reset()}
 {const o=OVER.filter(c=>t>=c.t0&&t<=c.t1);if(o.length){kit.cards(t,o,1);reset()}}
 X.drawImage(vig,0,0,W,H);const f=Math.round(t*FPS);X.save();X.globalCompositeOperation='overlay';X.globalAlpha=.10;X.drawImage(grain,-Math.floor(rnd(f)*400),-Math.floor(rnd(f+77)*400));X.restore();
 const fi=1-E(t,0,.16),fo=Math.max(fi,E(t,DUR-.9,DUR-.06));if(fo>0){X.fillStyle=`rgba(0,0,0,${fo})`;X.fillRect(0,0,W,H)}}
window.READY=(async()=>{await Promise.all([...['Cz','CzL','Fell','FellSC','Gar','Hand','Cor','CorB','Deco','DecoB'].map(f=>document.fonts.load(`40px ${f}`,'abc')),document.fonts.load('40px GarX','ọ̀ṣ'),document.fonts.load('40px GarV','ọẹ'),document.fonts.load('40px Deva','अग'),document.fonts.load('40px Cun','𒀭'),document.fonts.load('40px Heb','אב'),document.fonts.load('40px Arab','اب')]);
 vig=cv(960,540,(g,w,h)=>{const q=g.createRadialGradient(480,270,250,480,270,610);q.addColorStop(0,'rgba(6,3,2,0)');q.addColorStop(1,'rgba(6,3,2,.5)');g.fillStyle=q;g.fillRect(0,0,w,h)});grain=cv(2400,1500,(g)=>{const s=cv(800,500,q=>{const d=q.createImageData(800,500);let z=12345;for(let i=0;i<400000;i++){z=(z*1103515245+12345)&0x7fffffff;const v=(z>>16)&255;d.data.set([v,v,v,255],i*4)}q.putImageData(d,0,0)});for(let y=0;y<3;y++)for(let x=0;x<3;x++)g.drawImage(s,x*800,y*500)});
 const c=cv(out.width,out.height);keep={c,g:c.getContext('2d')};K.CL=await(await fetch('clips.json')).json();kit=makeKit(K);Object.assign(kit,makeWorlds(K,kit));kit.ruler=makeRuler(K,kit);kit.hook=makeHook(K,kit);Object.assign(kit,makeStage(K,kit));Object.assign(kit,makeSpecials(K,kit));Object.assign(kit,makeRome(K,kit));kit.type=makeType(K,kit);kit.vase=makeVase(K,kit);Object.assign(kit.kit_,kit);await kit.init();window.KIT=kit;window.KK=K;if(!Q.get('bare'))await loadParts();const gl=R.getContext(),e=gl.getExtension('WEBGL_debug_renderer_info');return{frames:Math.round(DUR*FPS),fps:FPS,width:out.width,height:out.height,shots:ALL.length,renderer:e?gl.getParameter(e.UNMASKED_RENDERER_WEBGL):'?'}})();
// frames where the software GL draws a map triangle wrongly at exactly that camera position; a millisecond later it is right
const NUDGE=new Set([]);window.captureFrame=async i=>{const t=i/FPS+(NUDGE.has(i)?.001:0);frame(t,await prep(t));return out.toDataURL('image/jpeg',.95)};window.at=async t=>{frame(t,await prep(t));return out.toDataURL('image/jpeg',.9)};
window.cardSizes=()=>ALL.flatMap(s=>(s.tx||[]).map(c=>{const q=kit.bake(c);return{t:c.t0,t1:c.t1,big:[].concat(c.big||'').join(' '),small:[].concat(c.small||[]).join(' / '),kind:c.kind,px:c.px,ivory:q.ivory||0,w:Math.round(q.w),h:Math.round(q.h)}}));
window.shots=()=>ALL.map(s=>({a:s.a,b:s.b,part:s.part,at:s.at,use:s.use,kind:s.kind,text:s.text||0,tx:s.tx,hold:s.hold,done:s.done}));

// a bench for one shot at a time: window.bench(source of (kit,K)=>shot, t, a, b)
window.bench=async(src,t,a,b)=>{const s=(0,eval)(src)(kit,K);await kit.ensure([...(s.need||[]),...(s.dyn?s.dyn(t,a,b):[])]);reset();X.save();s.f(t,a,b);X.restore();reset();return out.toDataURL('image/jpeg',.9)};
