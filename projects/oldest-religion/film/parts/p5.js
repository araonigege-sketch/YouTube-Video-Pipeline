// Part 5: Australia. No ceremonies, sacred designs or images of people from the communities: land, sea, sky and maps only.
import{common}from'./common.js';
export default k=>{const{S,w,we,art,clip,relic,land,cave,strata,scene,person,pose,rings,limb,line,rule,glow,ridge,grade,lay,frn,side,K}=k,{X,W,H,E,pr,mix,ease,win,nz,cl,outc,rnd,cv}=K,C=common(k);
const FG=[.07,.09,.13];
S(830.98,()=>clip('embers',{from:20,L:0,z:[1.1,1.25],over:(t)=>{glow(W*.5,H*1.08,1500,'255,96,30',.55+.06*Math.sin(t*2.3));glow(W*.46,H*1.1,800,'255,170,80',.4+.07*Math.sin(t*3.7))},motes:40,mcol:'255,150,70'}));
S('Not in the ground',()=>clip('milky2',{from:200,z:[1.18,1.02]}));
S('Most lists',()=>art('scribe15',[.35,.25,1.5],[.6,.45,1.8],{sweep:1}));
S('But what about knowledge',()=>C.camp({clip:'sunr2',from:240,id:51,seed:19,y:.80,who:[[.28,150,0,'long',0,0,1],[.38,96,0,'short',1,2],[.62,146,1,'short',0,1,1],[.71,92,1,'tuft',1,3],[.78,148,1,'bun',0,4]]}));
S('and in the land',()=>clip('outb3',{z:[1.02,1.14]}));
S('Take Australia',()=>land('aus',[[0,134,-24,17,-14,40],[1,134,-25,10.5,0,56]],{ex:14,sea:()=>0,fog:FG,dim:.95}));
S('for at least fifty',()=>clip('outb2',{z:[1.02,1.14],txt:[{t0:w('fifty',-.1),t1:w('Work at',.15),kind:'num',big:['50,000+','years'],px:140,y:330}]}));
S('Work at a rock',()=>land('aus',[[0,133.6,-15,6.0,-12,44],[1,132.9,-12.8,3.2,6,52]],{ex:14,sea:()=>0,fog:FG,dim:.95,labs:[['Madjedbebe',132.88,-12.50,w('Madjedbebe',-.1),62]]}));
S('as early as',()=>clip('stars1',{z:[1.02,1.14],txt:[{t0:w('sixty-five',-.1),t1:w('though that',.9),kind:'num',big:['65,000','years?'],px:150,y:330}]}));
S('though that date',()=>strata({y:[[0,4.2],[1,4.8]],ph:1,items:[]}));
S('Archaeological and genetic',()=>clip('coast2',{z:[1.02,1.14]}));
S('connections between Aboriginal',()=>land('aus',[[0,137,-28,7.6,20,46],[1,131,-22,8.6,-8,52]],{ex:14,sea:()=>0,fog:FG,dim:.95}));
S('And researchers describe',()=>clip('milky',{from:180,z:[1.14,1.02]}));
S("You'll often hear",()=>clip('sunr',{from:220,z:[1.02,1.12],txt:[{t0:w('the Dreaming',-.15),t1:w('But there',.1),kind:'word',big:'“the Dreaming”',px:110,small:['an English word for many traditions'],y:330}]}));
// hundreds of nations: lights spread evenly over the real land
const NAT=[];for(let i=0;NAT.length<300&&i<4000;i++){const lo=113+rnd(i)*41,la=-11-rnd(i+5000)*28;NAT.push([lo,la,i])}
const nations=(o)=>land('aus',o.cam,{ex:14,sea:()=>0,fog:FG,dim:o.dim||.62,over:(t,pj,a,b)=>{const L=k.L['land:aus'],B=L.b,m=x=>Math.asinh(Math.tan(x*Math.PI/180)),z=(lo,la)=>{const x=(lo-B.W)/(B.E-B.W),y=(m(B.N)-m(la))/(m(B.N)-m(B.S));return L.z[Math.round(y*(L.zh-1))*L.zw+Math.round(x*(L.zw-1))]};X.save();X.globalCompositeOperation='screen';for(const[lo,la,i]of NAT){if(z(lo,la)<3)continue;const v=o.t0==null?1:E(t,o.t0+rnd(i+9)*2.4,o.t0+.6+rnd(i+9)*2.4),of=o.hide&&rnd(i+77)<.45?1-E(t,o.hide+rnd(i+3)*1.6,o.hide+.8+rnd(i+3)*1.6):1;if(v*of<.02)continue;const p=pj(lo,la),h=rnd(i+31),c=h<.3?'255,190,96':h<.55?'255,140,90':h<.75?'150,210,230':'250,226,170',r=(30+16*rnd(i+4))*(1+.12*Math.sin(t*2+i));const g=X.createRadialGradient(p[0],p[1],0,p[0],p[1],r);g.addColorStop(0,`rgba(255,250,230,${v*of})`);g.addColorStop(.2,`rgba(${c},${.75*v*of})`);g.addColorStop(1,`rgba(${c},0)`);X.fillStyle=g;X.fillRect(p[0]-r,p[1]-r,2*r,2*r)}X.restore()}});
S("But there isn't one",()=>nations({cam:[[0,134,-25.5,13,-8,56],[1,134,-26,11,2,60]],t0:w("But there isn't one",.3)}));
S('each with its own',()=>nations({cam:[[0,139,-31,6.2,14,48],[1,142,-27,5.4,-6,52]]}));
S('and some of that',()=>nations({cam:[[0,130,-22,6.4,-12,50],[1,132,-20,7.4,4,54]],hide:w('and some of that',.5),dim:.5}));
S('And some of those stories',()=>clip('surf',{z:[1.02,1.14]}));
S('A geographer',()=>clip('coast3',{z:[1.02,1.12],txt:[{t0:w('Patrick Nunn',-.1),t1:w('collected stories',.1),kind:'name',big:'Patrick Nunn',small:['geographer'],px:84,x:110,y:260,sd:0},{t0:w('Nicholas Reid',-.1),t1:w('collected stories',.35),kind:'name',big:'Nicholas Reid',small:['linguist'],px:84,x:110,y:560}]}));
const CO=[[122.2,-17.9],[129.6,-14.9],[131,-12.3],[136.8,-12.2],[139.5,-17],[141.6,-12.6],[145.8,-16.9],[146.3,-18.9],[148.9,-20.3],[153.4,-27.5],[153.0,-30.3],[151.2,-33.9],[150.2,-37.1],[147.9,-37.9],[144.9,-38.0],[142.0,-38.4],[138.1,-35.6],[136,-34.8],[131.1,-31.5],[121.9,-33.9],[115.5,-32]];
S('collected stories from',()=>land('aus',[[0,134,-26,12.5,8,58],[1,134,-26,11.2,-4,60]],{ex:14,sea:()=>0,fog:FG,dim:.8,over:(t,pj,a)=>CO.forEach(([x,y],i)=>{const v=E(t,a+.3+i*.12,a+.7+i*.12);if(v<=0)return;const p=pj(x,y);glow(p[0],p[1],84,'255,200,100',v);X.globalAlpha=v;X.fillStyle='#fff3d0';X.beginPath();X.arc(p[0],p[1],7,0,7);X.fill();X.globalAlpha=1})}));
// the sea coming in over the real sea floor
const rise=t=>mix(-122,0,ease(pr(t,w('land stretched',.3),w('swallowed it',.5))));
S('Many describe',()=>{const f=(a0=>t=>mix(-122,-60,ease(pr(t,a0+.8,a0+4.2))))(w('Many describe'));return land('aus',[[0,140,-14,8.5,-24,38],[1,139,-13.5,6.6,-8,46]],{ex:14,deep:1,sea:f,fog:FG,dim:1.0})});
S('before the sea',()=>{const f=(a0=>t=>mix(-60,0,ease(pr(t,a0-.2,a0+2.0))))(w('before the sea'));return land('aus',[[0,145.6,-39.6,4.6,16,42],[1,145.6,-39.4,3.8,2,50]],{ex:14,deep:1,sea:f,fog:FG,dim:1.05})});
S("Australia's seas reached",()=>clip('great',{z:[1.02,1.14]}));
S('So if those stories',()=>clip('swell',{z:[1.02,1.16]}));
S("they've been passed",()=>C.camp({clip:'milky',from:60,id:52,seed:23,who:[[.30,152,0,'bun',0,0,1],[.40,96,0,'short',1,2],[.63,150,1,'long',0,1,1],[.71,92,1,'short',1,3]],txt:[{t0:w('seven thousand years',-.1),t1:w('Then there',.15),kind:'num',big:'7,000 years',px:140,small:['by word of mouth'],x:560,y:210,sd:0}]}));
S("Then there's Budj",()=>land('vic',[[0,142.5,-38.0,5.4,-16,46],[1,142.0,-38.1,2.6,4,52]],{ex:4,fog:[.10,.12,.16],dim:1.0,labs:[['Budj Bim',141.89,-38.08,w('Budj Bim',-.1),64]]}));
S('the Country of',()=>art('budj1',[.4,.5,1.05],[.58,.55,1.3],{txt:[{t0:w('the Gunditjmara',-.1),t1:w('There along',.1),kind:'word',big:'Gunditjmara',px:110,small:['Traditional Owners','of this Country'],y:380}]}));
S('There, along an old',()=>clip('stream3',{from:120,z:[1.2,1.05]}));
// eels moving through a stone channel, seen from above through real water
const eels=(o)=>scene((t,e,a)=>{const cy=x=>H*.5+70*Math.sin(x/420+1)+36*Math.sin(x/170);const wd=x=>150+34*Math.sin(x/260+2)-(x>W*.6?46*cl((x-W*.6)/260):0);for(const sd of[-1,1]){X.fillStyle='rgba(18,20,16,.80)';X.beginPath();X.moveTo(-10,sd<0?-10:H+10);for(let x=-10;x<=W+20;x+=20)X.lineTo(x,cy(x)+sd*(wd(x)+26));X.lineTo(W+20,sd<0?-10:H+10);X.fill()}for(let r=0;r<3;r++)for(const sd of[-1,1])for(let i=0;i<34;i++){const x=(i+rnd(i+r*50+(sd>0?900:0))*.6)*62-60,y=cy(x)+sd*(wd(x)+20+r*66+18*rnd(i+r*7)),q=38+22*rnd(i+r*90+(sd>0?300:0)),v=46+34*rnd(i+r*31);X.save();X.translate(x,y);X.rotate(rnd(i+r)*3);const g=X.createRadialGradient(-q*.3,-q*.35,q*.1,0,0,q*1.1);g.addColorStop(0,`rgb(${v*1.75|0},${v*1.6|0},${v*1.35|0})`);g.addColorStop(1,`rgb(${v*.45|0},${v*.42|0},${v*.38|0})`);X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=14;X.shadowOffsetY=8;X.fillStyle=g;X.beginPath();for(let j=0;j<9;j++){const an=j/9*6.283,R=q*(.82+.3*rnd(i*9+j+r*70));j?X.lineTo(Math.cos(an)*R*1.12,Math.sin(an)*R*.86):X.moveTo(Math.cos(an)*R*1.12,Math.sin(an)*R*.86)}X.closePath();X.fill();X.restore()}for(let i=0;i<(o.n||7);i++){const sp=88+30*rnd(i+4),L=250+70*rnd(i+8),x0=((sp*(t+20)+rnd(i)*2600)%2500)-300,off=(rnd(i+17)-.5)*170;X.save();X.lineCap='round';X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=10;X.shadowOffsetX=16;X.shadowOffsetY=24;const P=[];for(let j=0;j<=26;j++){const u=j/26,x=x0-u*L;P.push([x,cy(x)+off*(wd(x)-30)/150+20*(.25+u)*Math.sin(u*9-t*6-i*2)])}for(let j=26;j>0;j--){const u=j/26;X.lineWidth=26*Math.pow(Math.sin(Math.min(1,(1-u)*1.0+.06)*1.45),.8)*(u<.1?.72+u*2.8:1)+2;X.strokeStyle=`rgb(${30+12*rnd(i)|0},${31+8*rnd(i)|0},22)`;X.beginPath();X.moveTo(...P[j]);X.lineTo(...P[j-1]);X.stroke();X.shadowColor='transparent'}X.lineWidth=5;X.strokeStyle='rgba(150,156,120,.4)';X.beginPath();P.slice(1,20).forEach((p,j)=>j?X.lineTo(p[0],p[1]-6):X.moveTo(p[0],p[1]-6));X.stroke();X.restore()}},{clip:'stream2',from:o.from||0,z:o.z||[1.2,1.3],use:'eels'+(o.from||0),tint:'#7fa08a',ta:.6,txt:o.txt,motes:8});
S('the Gunditjmara built',()=>eels({n:7}));
S('Parts of that system',()=>art('budj2',[.45,.45,1.1],[.55,.6,1.35],{txt:[{t0:w('sixty-six',-.1),t1:w('and some of it',.3),kind:'num',big:['6,600','years'],px:150,y:330}]}));
S('and some of it still',()=>clip('stream',{from:120,z:[1.14,1.02]}));
S('UNESCO made it',()=>art('budj3',[.45,.5,1.25],[.55,.45,1.5],{txt:[{t0:w('a World Heritage',-.1),t1:w('And the Gunditjmara tell',.1),kind:'num',big:'2019',px:170,small:['UNESCO World Heritage'],y:390}]}));
S('And the Gunditjmara tell',()=>clip('milky2',{from:60,z:[1.02,1.16]}));
S('In places like',()=>land('vic',[[0,141.9,-38.0,1.9,20,38],[1,142.1,-38.2,2.6,-10,46]],{ex:4,fog:[.10,.12,.16],dim:1.0}));
S('spiritual traditions',()=>eels({n:9,from:140,z:[1.3,1.2]}));
S('But we have to be',()=>clip('outb2',{from:150,z:[1.2,1.05]}));
S('People living on',()=>land('aus',[[0,128,-24,7.4,-20,44],[1,140,-25,7.0,8,48]],{ex:14,sea:()=>0,fog:FG,dim:.9}));
S('belief has stayed',()=>strata({y:[[0,4.9],[1,3.9]],ph:0,items:[]}));
S('Traditions grow',()=>art('tree',[.5,.72,1.1],[.5,.28,1.2]));
S('At the same time',()=>relic([{k:'tab12',h:2.7,ry:[-.5,.35],rz:.1}],{th:'lapis',cam:[[0,-.4,1.6,6.5,0,1.35,0],[1,.3,1.5,5.4,0,1.4,0]]}));
S('reliable than writing',()=>C.lesson({clip:'birds',from:120,id:5,x:.32}));
S("These aren't living",()=>clip('coast1',{z:[1.02,1.12]}));
S("They're living traditions",()=>clip('sunr2',{from:20,z:[1.02,1.14],L:0}));
};
