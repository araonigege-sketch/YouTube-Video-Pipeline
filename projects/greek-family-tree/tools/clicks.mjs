// node tools/clicks.mjs : the calendar machine's own movements -> build/clicks.json (each day that passes, each bell, each door), so sound.py plays exactly what is seen. Patches hook.js in the browser only.
import{createRequire}from'node:module';import fs from'node:fs';const{chromium}=createRequire('/')('playwright');const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
const src=fs.readFileSync('film/hook.js','utf8'),at="done:o.done,f(t,a,b){";if(src.split(at).length!=2)throw'hook.js changed';
await p.route('**/hook.js*',r=>r.fulfill({contentType:'text/javascript',body:src.replace(at,at+'if(window.HK){window.HK.o=o;return}')}));
await p.goto('http://localhost:8388/index.html?s=.1');await p.evaluate(()=>window.READY);
const R=await p.evaluate(async()=>{const out=[];for(const s of window.shots().filter(s=>s.kind=='hook')){window.HK={};try{await window.at(s.a+.3)}catch(e){}const o=window.HK.o;if(!o){out.push({a:s.a,b:s.b,use:s.use,miss:1});continue}
 const dl=o.dayL||o.day,dr=o.dayR||o.day,k={a:s.a,b:s.b,use:s.use,R:[],L:[],bells:(o.bells||[]).filter(q=>q[1]>s.a-.1&&q[1]<s.b),doors:[]};
 for(const[f,n]of[[dr,'R'],[dl,'L']]){let v=f(s.a);for(let t=s.a;t<s.b;t+=1/240){const w=f(t);if(Math.floor(w+.5)!=Math.floor(v+.5))k[n].push([+t.toFixed(3),+(Math.abs(w-v)*240).toFixed(1)]);v=w}}
 let d=o.doors?o.doors(s.a):[0,0,0,0];for(let t=s.a;t<s.b;t+=1/60){const e=o.doors?o.doors(t):d;e.forEach((q,i)=>{if((d[i]||0)<.02&&q>=.02)k.doors.push([i,+t.toFixed(3)])});d=e}out.push(k)}return out});
fs.writeFileSync('build/clicks.json',JSON.stringify(R));for(const k of R)console.log(k.a.toFixed(1),(k.b-k.a).toFixed(1),k.use+'',k.miss?'MISSED':`R ${k.R.length} L ${k.L.length} bells ${k.bells.map(q=>q[0]+'@'+q[1].toFixed(1))} doors ${k.doors.map(q=>q[0]+'@'+q[1].toFixed(1))}`);await b.close();
