// node tools/render.mjs <start> <end> <out.mp4> : frames [start,end] from the page on :8388 straight into ffmpeg
import{createRequire}from'node:module';import{spawn}from'node:child_process';import{once}from'node:events';const{chromium}=createRequire('/')('playwright');
const[,,a,z,o]=process.argv;const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});
await p.goto('http://localhost:8388/index.html?s='+(process.env.S||1));await p.evaluate(()=>window.READY);
const N=z-a+1; // the last frames get a fixed quality: x264 starves the very last frame of a file
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-threads','1','-crf',process.env.CRF||'19','-maxrate','14M','-bufsize','28M','-g','60',...(N>8?['-x264-params',`zones=${N-3},${N-1},q=17`]:[]),'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',o],{stdio:['pipe','inherit','inherit']});
const t0=Date.now();for(let i=+a;i<=+z;i++){const d=await p.evaluate(i=>window.captureFrame(i),i);if(!f.stdin.write(Buffer.from(d.slice(d.indexOf(',')+1),'base64')))await once(f.stdin,'drain');if((i-a)%60==0)console.log(i,((Date.now()-t0)/(i-a+1)|0)+'ms/frame')}
f.stdin.end();const[c]=await once(f,'close');await b.close();console.log('done',c);process.exit(c);
