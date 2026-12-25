// Part 8: when did people convert. Family trees, an S-curve, a town whose windows turn green.
import{common,PC,BC,GC,RC,SC_}from'./common.js';
export default k=>{const{S,w,we,art,clip,relic,land,scene,line,rule,glow,grade,TC,K}=k,{X,W,H,E,pr,mix,ease,cl,rnd}=K,C=common(k),{T,name,word,num,note,quote,power,geo,tl,two,yrs,tag,doc,town,branch}=C;
const{person,pose,walk}=k;
const SC=x=>1/(1+Math.exp(-(x-.5)*11));
// the S-curve; o.p share of the width drawn
const curveS=(o={})=>scene((t,e,a,b)=>{grade('#0a0605',.55,'source-over');const x0=W*.14,x1=W*.88,y0=H*.76,y1=H*.20,p=o.p(t),px=u=>mix(x0,x1,u),py=u=>mix(y0,y1,SC(u));X.fillStyle='#cfae70';X.fillRect(x0,y0,x1-x0,3);X.fillRect(x0,y1-30,3,y0-y1+30);X.save();X.beginPath();for(let i=0;i<=120*p;i++){const u=i/120;i?X.lineTo(px(u),py(u)):X.moveTo(px(u),py(u))}X.lineWidth=11;X.lineCap='round';X.strokeStyle='#8fe08c';X.shadowColor='rgba(120,240,130,.8)';X.shadowBlur=26;X.stroke();X.lineTo(px(p),y0);X.lineTo(x0,y0);X.shadowBlur=0;X.globalAlpha=.16;X.fillStyle='#8fe08c';X.fill();X.restore();glow(px(p),py(p),110,'200,255,190',.9);line('share of the population that is Muslim',x0+26,y1-24,44,1,{col:'#d6cbb0'});line(o.ax||'time',x1,y0+52,44,1,{al:'right',col:'#d6cbb0'});o.in?.(t,e,a,b,px,py)},{clip:'dust',from:o.from||0,use:'scv'+(o.id||''),motes:14,text:1,z:o.z,txt:o.txt});
// a family tree read through its names
const NM=[['Rustam',.50,.86],['Yazdan',.46,.70],['Rustam',.52,.55],['Muhammad',.47,.40],['Ahmad',.36,.25],['Ali',.62,.24]];
const tree=(o={})=>scene((t,e,a,b)=>{const z=mix(...(o.z||[1,1.06]),e);X.save();X.translate(W/2,H/2);X.scale(z,z);X.translate(-W/2,-H/2);const g=o.g?ease(pr(t,...o.g)):1;branch([[.50,1.04],[.47,.80],[.51,.55],[.47,.38]],g,['#7a8f4a','#93a75a'],34,2,7,t);branch([[.48,.42],[.44,.33],[.36,.24],[.27,.20]],cl(g*2-1),['#8fd08a','#a9e0a0'],18,5,4,t);branch([[.485,.42],[.53,.33],[.62,.25],[.72,.20]],cl(g*2-1),['#8fd08a','#a9e0a0'],18,8,4,t);NM.forEach(([s,x,y],i)=>{const m=i>2,v=E(t,o.t[i],o.t[i]+.45);if(v<=0)return;const X0=W*(i<3?x+.09:i==3?x+.10:x),Y=H*y-(i>3?64:0);glow(X0+(i<4?90:0),Y,200,m?'140,240,150':'255,200,120',.35*v);line(s,X0,Y,i==3?84:72,v,{font:'Cz',al:i<4?'left':'center',col:m?BC:'#ffcf96'})});o.over?.(t,e,a,b);X.restore()},{clip:'dusk',from:o.from||0,use:'tree'+(o.id||''),motes:18,text:1,z:[1.08,1.14],tint:'#5a5a6a',ta:.5,txt:o.txt});
S(null,()=>clip('ista2',{z:[1.02,1.12]}));
S("That's one of the hardest",()=>art('learn3',[.3,.5,1.1],[.6,.5,1.35],{id:'z'}));
S("because we don't have",()=>art('basra',[.5,.5,1.05],[.55,.45,1.3],{txt:[word('comprehensive','But in 1979',['no medieval census','of religions'],[],{px:78,t1:w('each faith',.5)})]}));
S('But in 1979',()=>art('bio2',[.5,.5,1.05],[.5,.45,1.3],{dim:.7,txt:[name('Richard Bulliet','published','Richard Bulliet',['historian, 1979:','“Conversion to Islam in','the Medieval Period”'],{px:84,t0:w('But in 1979',.1),t1:w('ingenious workaround',.6)})]}));
S('Medieval Muslim scholars',()=>art('bio4',[.5,.35,1.1],[.5,.6,1.35],{txt:[note('Medieval','some with',['a page of a medieval Arabic manuscript'],{y:790,t1:w('some with',.6)})]}));
S('some with family trees',()=>tree({id:'a',g:[w('some with',-.2),w('some with',2.2)],t:[1,1,1,1,1,1].map(()=>1e9)}));
S('Bulliet noticed',()=>art('wis1',[.5,.6,1.05],[.5,.5,1.3],{}));
S('A great-grandfather',()=>tree({id:'b',t:[w('great-grandfather',.1),w('old Persian',.3),w('Then, somewhere',.0),w('Muhammad, or',-.1),w('or Ahmad',.0),w('or Ali',.0)],z:[1,1.08]}));
S('By examining',()=>clip('call2',{z:[1.02,1.12]}));
S('he attempted to reconstruct',()=>art('astro',[.5,.6,1.2],[.5,.5,1.5],{}));
S('What his estimates',()=>curveS({id:'a',p:t=>ease(pr(t,w('What his',.2),w('S-shaped',.6))),txt:[]}));
S('Think about how',()=>clip('crowd',{z:[1.02,1.12]}));
S('First a few early',()=>curveS({id:'b',p:t=>{const A=w('First a few',0),B=w('Then a much',0),C_=w('Then a slower',0),D=w('gradually join',.4);return t<B?.34*pr(t,A,B):t<C_?mix(.34,.68,pr(t,B,C_)):mix(.68,1,pr(t,C_,D))},in:(t,e,a,b,px,py)=>{[['a few early adopters','early adopters',.16,-70],['a much bigger wave','much bigger',.40,-120],['the last to join','Then a slower',.80,-60]].forEach(([s,p,u,dy],i)=>line(s,px(u)+(i==1?-60:0),py(u)+dy,56,E(t,w(p,-.1),w(p,.4)),{al:i==1?'right':'center',col:'#f7efdc'}))}}));
S('His reconstruction suggests',()=>town({id:'g',p:t=>.05+.04*pr(t,w('His reconstruction'),w('before accelerating'))+.55*ease(pr(t,w('before accelerating',-.1),w('many regions',.5))),z:[1.02,1.14],over:t=>tag(t,'AD '+Math.round(mix(640,740,pr(t,w('His reconstruction'),w('before accelerating',-.1)))+180*ease(pr(t,w('before accelerating',-.1),w('many regions',.5)))),'',120,170,E(t,w('His reconstruction',.1),w('His reconstruction',.6)))}));
S('In Iraq, his',()=>tl({id:'q',a0:600,a1:1000,step:100,span:[[637,850,'more than 200 years',w('more than two',-.3),w('after the conquest',.4),BC,190]],marks:[[637,'637','conquest of Iraq',w('In Iraq',.2),PC,1],[850,'9th century',['a Muslim majority','in Bulliet’s estimate'],w('during the ninth',-.3),BC,1.9]],dk:.7}));
S('Egypt is even more',()=>art('philae',[.5,.55,1.1],[.5,.45,1.35],{}));
S('Some historians place',()=>tl({id:'e',a0:600,a1:1500,step:100,marks:[[641,'641','conquest of Egypt',w('Some historians',.2),PC,1],[1000,'a majority by now?','several centuries later',w('several centuries',-.2),BC,1],[1350,'14th century','or as late as this?',w('fourteenth century',-.4),GC,1.9]],span:[[641,1350,'',w('several centuries',-.2),w('fourteenth century',.2),BC,0]],dk:.7}));
S('And Egypt still has',()=>art('copb',[.4,.5,1.1],[.6,.45,1.3],{txt:[name('Coptic Christians',"These aren't",'the Copts',['Egypt’s Christians, today'],{px:104,t0:w('And Egypt',.2),t1:w('Christians today',.6)})]}));
S("These aren't surviving",()=>art('copm',[.5,.4,1.05],[.5,.35,1.3],{}));
S('built from sources',()=>art('learn2',[.5,.6,1.1],[.5,.5,1.3],{txt:[note('built from','And scholars',['mostly scholars, men and','city families'],{y:760})]}));
S('And scholars still',()=>curveS({id:'c',from:120,p:()=>1,z:[1.05,1.1],in:(t,e,a,b,px,py)=>{const v=E(t,w('still disagree',-.2),w('still disagree',.5));if(v<=0)return;X.save();X.globalAlpha=.8*v;X.lineWidth=5;X.setLineDash([16,14]);for(const[d,c]of[[-.13,'#ffd28a'],[.15,'#ffb487']]){X.strokeStyle=c;X.beginPath();for(let i=0;i<=100;i++){const u=i/100;i?X.lineTo(px(u),mix(H*.76,H*.20,SC(u-d))):X.moveTo(px(u),mix(H*.76,H*.20,SC(u-d)))}X.stroke()}X.restore();line('earlier?',px(.30),H*.38,56,v,{al:'right',col:'#ffd28a'});line('later?',px(.74),H*.52,56,v,{col:'#ffb487'})}}));
S('But the larger',()=>clip('hour2',{z:[1.02,1.12]}));
S('The religious transformation',()=>town({id:'h',from:30,p:t=>mix(.06,.92,pr(t,w('The religious',.1),w('not years',.3))),z:[1.05,1.16],over:t=>tag(t,'AD '+Math.round(mix(640,1100,pr(t,w('The religious',.1),w('not years',.3)))),'centuries, not years',120,170,E(t,w('The religious',.0),w('The religious',.4)))}));
S("Bulliet's approach",()=>art('bio3',[.5,.5,1.1],[.5,.55,1.35],{}));
S('the religion of the rulers',()=>art('cairov1',[.5,.55,1.05],[.5,.65,1.35],{}));
S('in the market, the courts',()=>art('cairov2',[.5,.65,1.1],[.5,.7,1.4],{}));
S('the schools and',()=>art('learn1',[.55,.68,1.7],[.6,.7,2.0],{id:'s'}));
S('Arabic was becoming',()=>clip('call',{z:[1.02,1.12]}));
S('For some people',()=>gateWalk());
function gateWalk(){return scene((t,e,a,b)=>{const y=H*.84;X.fillStyle='#070504';X.fillRect(0,y,W,H);const p=ease(pr(t,w('crossing a border',.2),w('joining a community',1.6)));X.save();X.globalAlpha=1-p;X.fillStyle='#070504';for(let x=W*.44;x<W*.52;x+=W*.04)X.fillRect(x,y-330,26,330);X.fillRect(W*.43,y-250,W*.11,16);X.fillRect(W*.43,y-130,W*.11,16);X.restore();for(let i=0;i<5;i++)person(X,W*(.66+.065*i),y+6,60+6*(i%2),pose('stand','look',.4+.2*Math.sin(t*.8+i)),{hair:i%2?'turban':'long',beard:i%2,wrap:1,flip:1,col:'#070504'});glow(W*.80,y-90,420,'255,205,130',.35+.35*p);const go=pr(t,w('joining a community',-.6),w('already becoming',1.0));person(X,mix(W*.30,W*.60,ease(go)),y+6,66,go>0&&go<1?k.walk(t*5,.09,0):pose('stand','look',.5),{hair:'short',beard:1,wrap:1,col:'#070504'})},{clip:'dusk',from:120,use:'join',motes:20,z:[1.06,1.14],text:0,L:0})}
};
