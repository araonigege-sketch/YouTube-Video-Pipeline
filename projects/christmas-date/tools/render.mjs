// node tools/render.mjs <start> <end> <out.mp4> : frames [start,end] from the page on :8377 straight into ffmpeg
import{createRequire}from'node:module';import{spawn}from'node:child_process';import{once}from'node:events';const{chromium}=createRequire('/')('playwright');
const[,,a,z,o]=process.argv;const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});
await p.goto('http://localhost:8377/index.html?s=1');await p.evaluate(()=>window.READY);
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-threads','1','-crf','17','-maxrate','24M','-bufsize','48M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',o],{stdio:['pipe','inherit','inherit']});
const t0=Date.now();for(let i=+a;i<=+z;i++){const d=await p.evaluate(i=>window.captureFrame(i),i);if(!f.stdin.write(Buffer.from(d.slice(d.indexOf(',')+1),'base64')))await once(f.stdin,'drain');if((i-a)%60==0)console.log(i,((Date.now()-t0)/(i-a+1)|0)+'ms/frame')}
f.stdin.end();const[c]=await once(f,'close');await b.close();console.log('done',c);process.exit(c);
