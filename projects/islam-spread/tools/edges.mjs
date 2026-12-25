// node tools/edges.mjs : finds maps whose picture runs past the edge of the wide world sheet (dark empty corners). Patches kit.js in the browser only.
import{createRequire}from'node:module';import fs from'node:fs';const{chromium}=createRequire('/')('playwright');
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();
const src=fs.readFileSync('film/kit.js','utf8'),at="pose(q);const u=S.mt.uniforms;";if(!src.includes(at))throw'kit.js changed';
const hook=`pose(q);{const B=L['land:bg'].b,[x0,z0]=S.XY(B.W,B.N),[x1,z1]=S.XY(B.E,B.S),gh=S.h(q[0],q[1]),o0=S.c.position,r=[];S.c.updateProjectionMatrix();for(const n of[[-1,1],[0,1],[1,1],[-1,0],[1,0],[-1,-1],[0,-1],[1,-1]]){const v=V3(n[0],n[1],.5).unproject(S.c).sub(o0).normalize();if(v.y>=-.02)continue;const s=(gh-o0.y)/v.y,x=o0.x+v.x*s,z=o0.z+v.z*s,far=ds*(o.fn||1.5)+(ds*(o.ff||5)-ds*(o.fn||1.5))*.7;if((x<x0||x>x1||z<z0||z>z1)&&s<far)r.push((n[1]>0?'top':n[1]<0?'bottom':'')+(n[0]<0?'left':n[0]>0?'right':''))}window.__edge=r;window.__cam=q.slice(0,5).map(v=>+v.toFixed(1))}const u=S.mt.uniforms;`;
await p.route('**/kit.js*',r=>r.fulfill({contentType:'text/javascript',body:src.replace(at,hook)}));
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://localhost:8388/index.html?s=.1');await p.evaluate(()=>window.READY);
const L=(await p.evaluate(()=>window.shots())).filter(s=>s.kind=='land');let bad=0;
for(const s of L){const o=[];for(const t of[s.a+.4,(s.a+s.b)/2,s.b-.35]){const[e,c]=await p.evaluate(async t=>{window.__edge=null;await window.at(t);return[window.__edge,window.__cam]},t);if(e===null)o.push('?');else if(e.length)o.push(t.toFixed(1)+' '+e.join(',')+' cam '+c)}if(o.length){bad++;console.log('p'+s.part,'seg '+(s.a/42.833|0),s.at,s.use[0],'|',o.join(' | '))}}
console.log(L.length,'maps,',bad,'show an edge');await b.close();
