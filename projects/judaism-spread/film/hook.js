// The opening scene: a mosaic floor under the sand. A brush uncovers the story of Izates panel by panel; the stones of his crown shake loose; then the floor becomes
// the count of today's believers, one stone for a million people. Every value is a function of t, so any shot may look at it from anywhere.
export function makeHook(K,kit){
const{THREE,X,R,W,H,cl,mix,ease,soft,pr,E,outc,back,rnd,nz,keys,cv,tex}=K,{L,V2,V3,motes,glow}=kit;const PI=Math.PI;
const PW=3.0,PH=PW*2340/1860,MW=6.0,MH=MW*2250/3180;
// panel: key, centre, size
const PAN={king:[0,0,PW,PH],ana:[-3.42,0,PW,PH],ele:[3.42,0,PW,PH],hel:[0,4.02,PW,PH],paul:[-3.42,4.02,PW,PH],law:[3.42,4.02,PW,PH],map:[0,-4.27,MW,MH]};
const FX=-8,FZ=-8,FS=16;              // the area the sand mask covers
const TC=[0,13.2];                     // where the count of stones is laid
const need=[...Object.keys(PAN).flatMap(k=>[`tx:mo_${k}.jpg`,`tx:mo_${k}_n.jpg`]),'tx:mo_field.jpg','tx:mo_field_n.jpg','json:mo_crown.json','tx:mo_men.jpg','tx:mo_men_n.jpg'];
// brush strokes: [t0,t1,width,points]. zig = back and forth over a rectangle, top to bottom
const zig=(cx,cz,hw,hh,n)=>{const p=[];for(let i=0;i<=n;i++){const z=cz-hh+2*hh*i/n,s=i%2?1:-1;p.push([cx-s*hw*(.92+.16*rnd(i*3.3+cx)),z-.03],[cx+s*hw*(.92+.16*rnd(i*5.1+cz)),z+.03])}return p};
const pn=(k,m=.90)=>{const[x,z,w,h]=PAN[k];return[x,z,w/2*m,h/2*m]};
const face=k=>{const[x,z]=PAN[k];return[x,z-.32,.62,.62]};
const ST=[[.7,3.3,.46,zig(...face('king'),5)],[3.3,6.6,.78,zig(...pn('king'),6)],
 [8.2,10.4,.50,zig(1.35,-4.75,1.5,.62,3)],[10.6,15.4,1.0,zig(...pn('map'),5)],
 [15.6,17.4,.50,zig(...face('ana'),4)],[17.5,20.3,.80,zig(...pn('ana'),6)],
 [20.4,22.0,.50,zig(...face('hel'),4)],[22.1,24.9,.80,zig(...pn('hel'),6)],
 [44.6,46.4,.50,zig(...face('ele'),4)],[46.6,49.4,.80,zig(...pn('ele'),6)],
 [60.6,64.6,.80,zig(...pn('law'),6)],
 [73.8,75.8,.50,zig(...face('paul'),4)],[76.0,79.2,.80,zig(...pn('paul'),6)],
 [85.6,91.6,1.3,[[-6,-1.9],[-2,-2.1],[3,-1.95],[6,-1.6],[5.4,2],[1.72,.1],[1.72,2],[-1.72,2.05],[-1.72,0],[-5.4,2],[-5.4,5.8],[-1.72,4],[-1.7,6.1],[1.7,6.1],[1.72,4],[5.4,5.6],[5.4,1],[5.2,-4],[-5.2,-4],[-5.4,0]]]];
const lay=A=>{A.forEach(s=>{const c=new THREE.CatmullRomCurve3(s[3].map(p=>new THREE.Vector3(p[0],0,p[1])),false,'catmullrom',.5);c.arcLengthDivisions=600;s.cu=c;s.pt=c.getSpacedPoints(360)});return A};lay(ST);
const at=(s,t)=>{const u=cl((t-s[0])/(s[1]-s[0]))*360,i=Math.min(359,Math.floor(u));return s.pt[i].clone().lerp(s.pt[i+1],u-i)};
// the brush: on a stroke, or gliding to the next one with the head lifted
const vel=(s,t)=>at(s,Math.min(s[1],t+.03)).sub(at(s,Math.max(s[0],t-.03)));
// strokes that follow each other closely share a lifted glide of half a second, taken from the end of one and the start of the next: the brush never jumps
function brushAt(t,ST){for(let i=1;i<ST.length;i++){const p=ST[i-1],n=ST[i],gap=n[0]-p[1];if(gap>=.5)continue;const g=(.5-gap)/2,a=p[1]-g,b=n[0]+g;if(t>a&&t<b){const u=(t-a)/(b-a),e=ease(u);return{p:at(p,a).lerp(at(n,b),e),h:.5*Math.sin(PI*u),on:0,v:vel(p,a).multiplyScalar(Math.max(0,1-2.5*u)).add(vel(n,b).multiplyScalar(Math.max(0,2.5*u-1.5)))}}}
 let i=ST.findIndex(s=>t<=s[1]);if(i<0)i=ST.length-1;const s=ST[i];if(t>=s[0]&&t<=s[1])return{p:at(s,t),h:0,on:1,v:vel(s,t).multiplyScalar(cl((t-s[0])/.15))};
 const off=q=>vel(q,q[1]).multiplyScalar(1-cl((t-q[1])/.25));
 if(t>s[1])return{p:s.pt[360].clone(),h:5*ease(pr(t,s[1],s[1]+1.4)),on:0,v:off(s)};const pv=ST[i-1],a=pv?pv[1]:s[0]-1.2,g=s[0]-a;const A=pv?pv.pt[360]:s.pt[0];if(g<1.5){const e=ease(pr(t,a,s[0]));return{p:A.clone().lerp(s.pt[0],e),h:.55*Math.sin(PI*e),on:0,v:pv?off(pv):null}}
 const up=ease(pr(t,a,a+1.0)),dn=ease(pr(t,s[0]-1.0,s[0]));return t<s[0]-1.0?{p:A.clone(),h:5*up,on:0,v:pv?off(pv):null}:{p:s.pt[0].clone(),h:5*(1-dn),on:0}}
let S=null;
const noise=(n,seed)=>cv(n,n,g=>{const d=g.createImageData(n,n),f=(x,y,k)=>{const q=n/k,xi=Math.floor(x/q),yi=Math.floor(y/q),fx=x/q-xi,fy=y/q-yi,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),r=(a,b)=>rnd(((a+k)%k)*7.13+((b+k)%k)*131.7+seed+k);return mix(mix(r(xi,yi),r(xi+1,yi),u),mix(r(xi,yi+1),r(xi+1,yi+1),u),v)};
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const a=(f(x,y,6)*.5+f(x,y,13)*.27+f(x,y,31)*.15+f(x,y,80)*.08)*255,b=f(x,y,170)*255,c=rnd(x*3.1+y*977.3)*255;d.data.set([a,b,c,255],(y*n+x)*4)}g.putImageData(d,0,0)});
function stone(map,nm,U,o={}){const m=new THREE.MeshPhongMaterial({map,normalMap:nm,normalScale:V2(.85,.85),specular:0x2a241a,shininess:26});m.onBeforeCompile=s=>{Object.assign(s.uniforms,U,{bed:{value:o.bed||0}});
  s.vertexShader='varying vec3 vWp;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\n vWp=(modelMatrix*vec4(transformed,1.)).xyz;');
  s.fragmentShader='uniform sampler2D mk,ns;uniform vec4 mr;uniform float bed,sd;varying vec3 vWp;\nfloat hh(vec2 p){vec2 u=(p-mr.xy)/mr.z;float m=(u.x<0.||u.y<0.||u.x>1.||u.y>1.)?0.:texture2D(mk,vec2(u.x,1.-u.y)).r;float a=texture2D(ns,p*.31).r,b=texture2D(ns,p*1.7).g;return (1.-m)+(a-.5)*.42+(b-.5)*.20;}\n'+s.fragmentShader
   .replace('#include <map_fragment>',`#include <map_fragment>
   vec3 nT=texture2D(normalMap,vNormalMapUv).xyz;float joint=1.-smoothstep(.70,.93,nT.z);float hS=hh(vWp.xz)*sd-(1.-sd)*.6;float cov=smoothstep(.30,.40,hS+joint*.16);
   vec4 nn=texture2D(ns,vWp.xz*2.3),n2=texture2D(ns,vWp.xz*.17);vec3 sand=mix(vec3(.62,.45,.27),vec3(.84,.67,.44),n2.r*.7+nn.g*.45);sand*=.90+.20*nn.b;
   diffuseColor.rgb=mix(diffuseColor.rgb,sand,(1.-cov)*smoothstep(.02,.34,hS+joint*.22)*.42);diffuseColor.rgb=mix(diffuseColor.rgb,sand,cov);`)
   .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
   {float e=.022;vec2 p=vWp.xz;float h0=min(hh(p),1.15),hx=min(hh(p+vec2(e,0.)),1.15),hz=min(hh(p+vec2(0.,e)),1.15);float g1=texture2D(ns,p*5.1).b,g2=texture2D(ns,p*5.1+.31).b;vec3 nw=normalize(vec3(-(hx-h0)/e*.085+(g1-.5)*.34,1.,-(hz-h0)/e*.085+(g2-.5)*.34));normal=normalize(mix(normal,(viewMatrix*vec4(nw,0.)).xyz,cov));}`)
   .replace('#include <specularmap_fragment>','float specularStrength=1.-cov;')};return m}
function build(){const s=new THREE.Scene,c=new THREE.PerspectiveCamera(34,W/H,.03,90);s.fog=new THREE.Fog(0x140c06,9,30);S={s,c};
 const mc=cv(720,720),mb=S.mb=cv(720,720),mt=tex(mb,false);mt.wrapS=mt.wrapT=THREE.ClampToEdgeWrapping;const ns=tex(noise(512,3.3));ns.wrapS=ns.wrapT=THREE.RepeatWrapping;const U=S.U={mk:{value:mt},ns:{value:ns},mr:{value:new THREE.Vector4(FX,FZ,FS,0)},sd:{value:1}};S.mc=mc;S.mt=mt;
 const T=k=>{const t=L['tx:'+k].t;t.anisotropy=8;return t};const amb=new THREE.HemisphereLight(0xfff0d8,0x5a4632,.5),key=new THREE.SpotLight(0xffe9c8,3,40,.5,.7,0);s.add(amb,key,key.target);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.camera.near=1;key.shadow.camera.far=34;key.shadow.bias=-.0006;key.shadow.radius=3;S.amb=amb;S.key=key;
 const f=T('mo_field.jpg'),fn=T('mo_field_n.jpg');for(const q of[f,fn]){q.wrapS=q.wrapT=THREE.RepeatWrapping;q.repeat.set(60/3.1,60/3.1)}
 const flat=(w,h,m,x,y,z)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);q.rotation.x=-PI/2;q.position.set(x,y,z);q.receiveShadow=true;s.add(q);return q};
 S.field=flat(60,60,stone(f,fn,U),0,0,0);S.pm={};for(const k in PAN){const[x,z,w,h]=PAN[k];S.pm[k]=flat(w,h,stone(T(`mo_${k}.jpg`),T(`mo_${k}_n.jpg`),U),x,.002,z)}S.men=flat(PW,PH,stone(T('mo_men.jpg'),T('mo_men_n.jpg'),U),0,.003,4.02);
 // the stones of the tiara
 const cr=L['json:mo_crown.json'].d,N=cr.length,tg=new THREE.BoxGeometry(.0232,.016,.0232),tm=new THREE.MeshPhongMaterial({specular:0x6a5a40,shininess:40}),im=new THREE.InstancedMesh(tg,tm,N);im.castShadow=true;im.receiveShadow=true;im.frustumCulled=false;s.add(im);S.cr=im;S.cd=cr.map((q,i)=>{const x=(q[0]-.5)*PW,z=(q[1]-.5)*PH;im.setColorAt(i,new THREE.Color(q[3]/255,q[4]/255,q[5]/255));const a=rnd(i*1.7)*2*PI,side=x<0?-1:1,far=.35+1.35*rnd(i+9)**1.2;return{x,z,a:q[2],d:rnd(i+3)*2.6+(1-q[1])*1.2,tx:x*1.5+side*(.25+far*.55)*(.4+rnd(i+5)),tz:z+.25+far*(.6+.9*rnd(i+17)),up:.22+.45*rnd(i+21),sp:(rnd(i+31)-.5)*14,sq:(rnd(i+41)-.5)*12,ry:a}});
 // the brush
 const B=new THREE.Group;s.add(B);S.B=B;B.scale.setScalar(.82);{const T_=new THREE.Group;B.add(T_);S.Bt=T_;const wood=new THREE.MeshPhongMaterial({color:0x8a4f26,specular:0x7a6248,shininess:60}),met=new THREE.MeshPhongMaterial({color:0xb08a4a,specular:0xffe6b0,shininess:80}),P=[[.0,1.75],[.022,1.74],[.034,1.66],[.036,1.5],[.030,1.2],[.040,.92],[.062,.74],[.070,.62]].map(p=>V2(p[0],p[1])).reverse();const add=(g,m,y=0,sx=1,sz=1)=>{const q=new THREE.Mesh(g,m);q.position.y=y;q.scale.set(sx,1,sz);q.castShadow=true;T_.add(q);return q};
  add(new THREE.LatheGeometry(P,32),wood,0,1.5,.75);add(new THREE.CylinderGeometry(.078,.092,.17,40),met,.55,1.75,.62);for(const y of[.50,.60])add(new THREE.TorusGeometry(.090,.008,8,48).rotateX(PI/2),met,y,1.72,.62);
  const n=900,hg=new THREE.CylinderGeometry(.0035,.0016,1,4),hm=new THREE.MeshPhongMaterial({specular:0x3a2a18,shininess:20});const bi=new THREE.InstancedMesh(hg,hm,n);bi.castShadow=true;bi.frustumCulled=false;T_.add(bi);S.bi=bi;S.bd=[];for(let i=0;i<n;i++){const r=Math.sqrt(rnd(i*2.3)),a=rnd(i+77)*2*PI;S.bd.push([r*Math.cos(a),r*Math.sin(a),.40+.10*rnd(i+5),rnd(i+13)]);const v=.62+.5*rnd(i+50);bi.setColorAt(i,new THREE.Color(.80*v,.62*v,.38*v))}}
 // grains thrown up by the brush
 const pg=new THREE.BufferGeometry;pg.setAttribute('position',new THREE.BufferAttribute(new Float32Array(420*3),3));const dc=cv(32,32,g=>{const q=g.createRadialGradient(16,16,2,16,16,15);q.addColorStop(0,'#fff');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,32,32)});S.gr=new THREE.Points(pg,new THREE.PointsMaterial({color:0xe2b878,size:.020,map:tex(dc),transparent:true,depthWrite:false,opacity:.9}));S.gr.frustumCulled=false;s.add(S.gr);
 // the count: one stone for a million people, laid in three squares on fresh mortar
 const bed=flat(15,7.4,new THREE.MeshPhongMaterial({color:0x8d7a60,map:tex(cv(1024,512,g=>{g.fillStyle='#b9a78a';g.fillRect(0,0,1024,512);for(let i=0;i<9000;i++){g.globalAlpha=.06+.16*rnd(i);g.fillStyle=rnd(i+1)>.5?'#5a4a34':'#efe0c2';g.beginPath();g.arc(rnd(i+2)*1024,rnd(i+3)*512,.6+3*rnd(i+4)**4,0,7);g.fill()}g.globalAlpha=1})),alphaMap:tex(cv(512,256,g=>{g.fillStyle='#000';g.fillRect(0,0,512,256);g.filter='blur(13px)';g.fillStyle='#fff';for(let i=0;i<150;i++){const a=i/150*2*PI,x=256+cl(1.35*Math.cos(a),-1,1)*212,y=128+cl(1.35*Math.sin(a),-1,1)*92;g.beginPath();g.arc(x,y,10+12*rnd(i*3.7),0,7);g.fill()}g.fillRect(44,36,424,184);g.filter='none'}),false),transparent:true,specular:0x14100a,shininess:8}),TC[0],.012,TC[1]);S.bed=bed;
 const p=.0745,cn=new THREE.BoxGeometry(.066,.05,.066),mk=(n,cols,x0,z0,k)=>{const q=new THREE.InstancedMesh(cn,new THREE.MeshPhongMaterial({specular:0x2c2414,shininess:24}),n),sd=Math.ceil(Math.sqrt(n));q.castShadow=q.receiveShadow=true;q.frustumCulled=false;s.add(q);const d=[];for(let i=0;i<n;i++){const c_=i%sd,r=Math.floor(i/sd),cx=c_-(sd-1)/2,cz=r-(sd-1)/2;d.push([x0+cx*p,z0+cz*p,(rnd(i+k)-.5)*.10,(rnd(i+k+9)-.5)*.08,Math.hypot(cx,cz)/sd+.10*rnd(i+3)]);const c1=new THREE.Color(cols[Math.floor(rnd(i*1.3+k)*cols.length)]),v=.86+.24*rnd(i+k+2);q.setColorAt(i,c1.multiplyScalar(v))}return{q,d,n}};
 S.cnt=[mk(2300,['#d9a53a','#e6bb55','#c98f2b','#f0cd78'],TC[0]-3.75,TC[1],1),mk(2000,['#4f7d4a','#668f57','#3f6b45','#83a868'],TC[0]+1.55,TC[1],2),mk(15,['#2f6ea8','#4a8cc6','#2a5f96'],TC[0]+4.85,TC[1],3)];S.cw=[48*p,45*p,4*p]}
const M=new THREE.Matrix4,Q=new THREE.Quaternion,Eu=new THREE.Euler,PV=new THREE.Vector3,SV=new THREE.Vector3(1,1,1),V=new THREE.Vector3;
// default moments
const cue={shake:36.4,fall:40.6,back:69.4,gold:99.2,green:104.6,blue:107.6};
function mask(t,o){const g=S.mc.getContext('2d'),k=720/FS,q=p=>[(p.x-FX)*k,(p.z-FZ)*k];g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';const LS=o.strokes||ST,bv=o.strokes?Math.round(255*(1-cl(o.bury?o.bury(t):1))):o.clean?255:0;g.fillStyle=`rgb(${bv},${bv},${bv})`;g.fillRect(0,0,720,720);g.lineCap='round';g.lineJoin='round';g.strokeStyle='#fff';
 if(!o.clean)for(const s of LS){if(t<s[0])break;const u=cl((t-s[0])/(s[1]-s[0]))*360,n=Math.floor(u),w=s[2]*k;const path=(ox,oz)=>{g.beginPath();for(let i=0;i<=n;i+=1){const a=q(s.pt[i]);i?g.lineTo(a[0]+ox,a[1]+oz):g.moveTo(a[0]+ox,a[1]+oz)}const e=q(at(s,t));g.lineTo(e[0]+ox,e[1]+oz);g.stroke()};
  g.globalAlpha=.9;g.lineWidth=w*.92;path(0,0);g.globalAlpha=.7;for(let j=0;j<6;j++){g.lineWidth=w*(.10+.10*rnd(j+3));path((rnd(j*3.7+s[0])-.5)*w*.75,(rnd(j*5.1+s[0])-.5)*w*.75)}}
 // sand blown back over the floor and swept off again (the closing scene): o.bury = 0..1
 g.globalAlpha=1;const h=S.mb.getContext('2d');h.filter='blur(5px)';h.drawImage(S.mc,0,0);h.filter='none';S.mt.needsUpdate=true}
function crown(t,o){const im=S.cr;const fall=o.fall??cue.fall,sh=o.shake??cue.shake,bk=o.back??cue.back;const rb=ease(pr(t,bk,bk+2.6));
 S.cd.forEach((d,i)=>{let y=.012,x=d.x,z=d.z,rx=0,ry=d.a,rz=0;const a=pr(t,sh,fall)*(1-rb);if(a>0&&t<fall+d.d+.1){const m=.0045*a*a;x+=m*Math.sin(t*61+i*2.1);z+=m*Math.cos(t*53+i*1.7);y+=.010*a*a*Math.abs(Math.sin(t*37+i));rx=.18*a*a*Math.sin(t*47+i);rz=.18*a*a*Math.cos(t*43+i*3)}
  const t0=fall+d.d*.55;let k=t>=t0?cl((t-t0)/(.62+.35*d.up)):0;if(bk<1e8)k*=1-ease(cl(rb*1.7-.7*(d.d/3.8)));if(k>0){x=mix(d.x,d.tx,k);z=mix(d.z,d.tz,k);y=.012+d.up*4*k*(1-k)*(k>.0?1:0);if(k>.86)y=.012+.03*Math.abs(Math.sin((k-.86)/.14*PI));rx=d.sp*k*(k<1?1:0);rz=d.sq*k*(k<1?1:0);ry=d.a+d.ry*k}
  PV.set(x,y,z);Q.setFromEuler(Eu.set(rx,-ry,rz));M.compose(PV,Q,SV);im.setMatrixAt(i,M)});im.instanceMatrix.needsUpdate=true}
function count(t,o){const T0=[o.gold??cue.gold,o.green??cue.green,o.blue??cue.blue],D=[1.9,1.7,.5];S.cnt.forEach((c,j)=>{c.q.visible=t>T0[j]-.1;if(!c.q.visible)return;c.d.forEach((d,i)=>{const a=cl((t-T0[j]-d[4]*D[j]*1.3)/.42),y=mix(1.3,.030,a*a),b=a>=1?0:1-a;PV.set(d[0],a<=0?-1:y,d[1]);Q.setFromEuler(Eu.set(b*2*(rnd(i)-.5),d[2]+b*2*(rnd(i+4)-.5),d[3]*.4));M.compose(PV,Q,SV);c.q.setMatrixAt(i,M)});c.q.instanceMatrix.needsUpdate=true})}
function brush(t,o){const b=o.brush?o.brush(t):brushAt(t,o.strokes||ST),B=S.B;B.visible=b.h<4.9;if(!B.visible)return;const vx=b.v?cl(b.v.x*9,-1,1):0,vz=b.v?cl(b.v.z*9,-1,1):0;S.vx=mix(0,vx,1);B.position.set(b.p.x,b.h,b.p.z);const w=b.on?Math.sin(t*13)*.05:0;S.Bt.rotation.set(.42-vz*.12,.25+w,-.10-vx*.34);S.Bt.position.y=-.02;
 const press=b.on?1:0;S.bd.forEach((d,i)=>{const sp=1+.55*press*(1),l=d[2],x0=d[0]*.150,z0=d[1]*.052,x1=d[0]*.215*sp-vx*.14*press*(.5+d[3]),z1=d[1]*.10*sp-vz*.12*press*(.5+d[3]);V.set(x0-x1,l,z0-z1);const len=V.length();PV.set((x0+x1)/2,.47-l/2,(z0+z1)/2);Q.setFromUnitVectors(UP,V.divideScalar(len));SV2.set(1,len,1);M.compose(PV,Q,SV2);S.bi.setMatrixAt(i,M)});S.bi.instanceMatrix.needsUpdate=true}
const UP=new THREE.Vector3(0,1,0),SV2=new THREE.Vector3;
function grains(t,o){const P=S.gr.geometry.attributes.position;let vis=false;const n=P.count,life=.62,dt=life/n;const k0=Math.floor(t/dt);for(let j=0;j<n;j++){const k=k0-j,te=k*dt,a=(t-te)/life;const s=!o.clean&&(o.strokes||ST).find(s=>te>=s[0]&&te<=s[1]);if(!s||a<0||a>1){P.setXYZ(j,0,-5,0);continue}vis=true;const p=at(s,te),v=at(s,te+.02).sub(p).multiplyScalar(50),r=i=>rnd(k*1.13+i)-.5,T=(t-te);P.setXYZ(j,p.x+r(1)*s[2]*.7+(v.x*.35+r(2)*1.5)*T,Math.max(.012,.02+(.35+1.1*rnd(k+5))*T-3.4*T*T),p.z+r(3)*s[2]*.5+(v.z*.35+r(4)*1.5)*T)}S.gr.visible=vis;P.needsUpdate=true}
// one camera for the whole journey: [t, x,y,z, look x,y,z]
const kx=0,CAM=[[0,.35,.42,1.05,-.05,0,-.25],[3.3,.10,1.55,1.35,0,0,-.22],[6.4,-.10,3.1,2.5,0,0,.10],[7.9,.05,2.9,2.0,0,0,.02],
 [10.3,1.5,1.9,-2.7,1.45,0,-4.55],[14.6,.2,4.7,-1.3,.05,0,-4.25],[15.6,-.2,4.3,-1.0,-.2,0,-3.9],[17.3,-3.3,1.9,1.35,-3.4,0,-.20],[20.0,-3.45,2.7,2.1,-3.42,0,.02],[21.7,.1,1.9,5.4,0,0,3.85],[24.3,0,2.9,6.2,0,0,4.0],
 [26.3,0,6.6,6.4,-.4,0,1.35],[28.0,.15,2.2,1.6,0,0,-.15],[31.6,-.15,1.9,1.4,0,0,-.18],[33.3,.35,1.75,5.3,0,0,3.75],[34.0,.3,1.8,5.3,0,0,3.72],[35.6,.45,1.25,1.0,.02,0,-.75],[39.8,.10,.98,.62,0,0,-.86],[43.0,-.25,2.7,2.5,0,0,.05],
 [46.8,.2,6.2,3.9,0,0,.15],[50.4,.1,5.9,3.6,0,0,.10],[52.0,-3.2,2.3,1.7,-3.42,0,-.10],[56.9,-3.5,1.8,1.3,-3.42,0,-.25],[59.3,3.2,2.4,1.9,3.42,0,-.05],[61.4,3.5,2.1,1.5,3.42,0,-.18],[64.6,3.45,2.5,5.6,3.42,0,4.0],[67.4,3.2,2.0,5.2,3.42,0,3.95],[69.4,.2,2.3,1.8,0,0,-.12],[73.0,-.1,2.8,2.2,0,0,0],
 [76.0,-3.3,2.0,5.4,-3.42,0,3.85],[84.8,-3.5,2.9,6.2,-3.42,0,4.0],[88.6,-1.2,7.0,7.6,-.5,0,1.8],[92.6,0,13.0,8.2,0,0,.6],[97.7,.1,12.6,8.9,0,0,1.2],
 [100.5,-3.6,3.6,17.2,-3.75,0,13.35],[102.8,-3.5,4.3,17.7,-3.7,0,13.3],[105.4,.6,5.8,18.6,-.9,0,13.2],[107.4,3.2,4.2,17.0,2.6,0,13.2],[109.2,4.85,1.15,14.35,4.85,0,13.2],[111.4,4.6,2.2,15.4,4.2,0,13.2],[116.0,.6,8.4,20.2,.3,0,13.3],[122,.3,8.9,20.6,.25,0,13.3]];
const v3=new THREE.Vector3,pj=(x,y,z)=>{v3.set(x,y,z).project(S.c);return[(v3.x*.5+.5)*W,(.5-v3.y*.5)*H,v3.z<1]};
// hook({cam?, txt, lit:[x,y,z] lamp offset, key, amb, clean, bury, over})
function hook(o={}){if(o.strokes)lay(o.strokes);return{need,kind:'hook',use:'hook',tx:o.txt,text:o.txt?.length,f(t,a,b){if(!S||!S.s)build();const k=keys(t,o.cam||CAM),c=S.c;c.fov=o.fov||34;c.updateProjectionMatrix();c.position.set(k[0]+.018*Math.sin(t*.7),k[1]+.014*Math.sin(t*.9+1),k[2]+.012*Math.sin(t*.55));c.lookAt(k[3],k[4],k[5]);
 const far=c.position.z>9.5||o.count;S.bed.visible=far;S.men.visible=!!o.men;S.pm.hel.visible=!o.men;mask(t,o);S.U.sd.value=1;crown(t,o);if(far)count(t,o);else S.cnt.forEach(q=>q.q.visible=false);brush(t,o);grains(t,o);
 const ds=Math.hypot(k[0]-k[3],k[1],k[2]-k[5]),lo=o.lit||[-4.6-ds*.35,3.6+ds*.62,-2.4-ds*.2];S.key.position.set(k[3]+lo[0],lo[1],k[5]+lo[2]);S.key.target.position.set(k[3],0,k[5]);S.key.angle=o.ang||cl(.40+ds*.006,0,.6);S.key.intensity=(o.key??3.1)*(1+.03*nz(t*2.3));S.amb.intensity=o.amb??.95;S.s.fog.near=6+ds;S.s.fog.far=20+ds*2.2;
 R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.render(S.s,c);R.shadowMap.enabled=false;X.fillStyle='#140c06';X.fillRect(0,0,W,H);X.drawImage(R.domElement,0,0,W,H);motes(t,o.motes??24,'255,226,176');o.over?.(t,pj,a,b);kit.cards(t,o.txt)}}}
return Object.assign(hook,{zig,PAN,TC,cue,CAM,ST})}
