import{common}from'./common.js';import{cal}from'../cal.js';
export default k=>{const{S,w,we,land,hook,K,glow,line,rule,scene,grade,write,side}=k,{E,rnd,mix,ease,pr,X,W,H,nz,cl}=K,C=common(k),{A,CL_,RL,RU,QB,name,word,note,num,doc,two,cite,medal}=C,Q=cal(k,C);
const D25=hook.gj(2026,12,25),D7=D25+13,D19=D25+25,D6=D25+12,{spin,XR,XL}=hook;
const DR=[1,1,1,1],PK=[['proc',.5,.45,1.1],['grotg',.36,.52,1.35],['armp',.5,.38,1.25],['armint',.5,.5,1.1]];
// both drums, lamp on, names showing
const EN=(id,o)=>hook({lamp:()=>1,doors:()=>DR,pics:PK,names:1,use:'engine'+id,...o});
S("Now, Paul wasn't",()=>A('paulq','.45,.42,1.05 .5,.40,1.5',{amb:.92}));
S('but he did address',()=>A('wom3','.35,.5,1.2 .5,.45,1.6',{amb:.9}),.1);
const q1=w('One person regards'),q2=w('He who observes'),sc=w('Some Christians see');
S('In his letter to',()=>QB([C.quote('One person regards',q2-.95,['“One person regards a certain day above','the others, while someone else considers','every day alike. Each one should be','fully convinced in his own mind.”'],'Romans 14:5',{px:78,x:250,y:270,sd:0})],{id:'q1'}),.1);
S('And then',()=>QB([C.quote('He who observes',sc-.1,['“He who observes a special day','does so to the Lord.”'],'Romans 14:6',{px:88,x:250,y:430,sd:0})],{id:'q2'}),.1);
S('Some Christians see',()=>A('pmonk','.5,.4,1.05 .5,.3,1.5',{amb:.92}),.1);
S('Whether they apply',()=>CL_('priestc'),.1);
S("But I'd love",()=>CL_('famtree'),.1);
S('When does your family',()=>CL_('lunf'),.1);
S('And is there a',()=>CL_('brek2'),.1);
S('Let me know',()=>CL_('phone1',{from:70}),.08);
// like and subscribe: two enamel plates hung on the machine, pressed when the voice asks
const T0=w("And if you've now"),L0=w('give this a like',.45),B0=w('subscribe for more',.25),ST=w('So the next time'),TH=w('Thanks for watching'),END=K.DUR||1092.27;
const thumb=c=>{X.fillStyle=c;X.beginPath();X.roundRect(-62,-14,30,72,8);X.fill();X.beginPath();X.moveTo(-24,-10);X.lineTo(2,-62);X.quadraticCurveTo(26,-66,22,-36);X.lineTo(16,-14);X.lineTo(52,-14);X.quadraticCurveTo(68,-12,64,4);X.lineTo(52,46);X.quadraticCurveTo(48,58,34,58);X.lineTo(-24,58);X.closePath();X.fill()};
const buttons=(t,A0,l0,b0,G)=>{if(t<A0||G<=0)return;grade('#07050a',.55*E(t,A0,A0+.6)*G,'source-over');
 const pl=(h0,d,x,w_,h_,f)=>{const v=K.back(pr(t,A0+d,A0+d+.55)),on=E(t,h0,h0+.18),q=t-h0,pop=1-(q>=0?.08*Math.exp(-q*7)*Math.cos(q*16):0),sw=.05*Math.exp(-Math.max(0,t-A0-d)*1.6)*Math.sin((t-A0-d)*7);if(v<=0)return;X.save();X.globalAlpha=G*cl(v*1.6);X.translate(x,H*.60);X.save();X.translate(0,-H*.62*1);X.rotate(sw);X.strokeStyle='#c99a44';X.lineWidth=6;X.beginPath();for(const s of[-1,1]){X.moveTo(s*w_*.34,-200);X.lineTo(s*w_*.34,H*.62-h_/2)}X.stroke();X.translate(0,H*.62);X.scale(pop*v,pop*v);if(on>0)glow(0,0,w_*.8,'255,200,120',.5*on);Q.shd(60,14,26,.8);X.fillStyle=Q.brass(X,-w_/2,-h_/2,w_/2,h_/2);X.beginPath();X.roundRect(-w_/2-16,-h_/2-16,w_+32,h_+32,26);X.fill();Q.noS();const g=X.createLinearGradient(0,-h_/2,0,h_/2);g.addColorStop(0,on>.5?'#c5382c':'#f7ecd2');g.addColorStop(1,on>.5?'#8e1f1c':'#dcc79a');X.fillStyle=g;X.beginPath();X.roundRect(-w_/2,-h_/2,w_,h_,16);X.fill();f(on);X.restore();X.restore()};
 pl(L0==l0?l0:l0,0,520,250,230,on=>{X.save();X.scale(1.35,1.35);thumb(on>.5?'#fff1d2':'#5a2a18');X.restore()});
 pl(b0,.18,1130,860,190,on=>{Q.tx(on>.5?'SUBSCRIBED':'SUBSCRIBE',0,8,108,{c:on>.5?'#fff1d2':'#5a2a18',ls:8})})};
S("And if you've now",()=>CL_('water'),.1);
const EC=(id,o)=>hook({pics:PK,lamp:()=>1,names:0,use:'engine12'+id,...o});
S('brilliant fact to drop',()=>EC('a',{doors:()=>DR,cam:[[T0+1,-.6,1.4,9.6,0,1.0,0],[ST,.5,1.2,9.0,0,1.0,0]],day:()=>D7,over:t=>buttons(t,w('give this a',-.35),L0,B0,1-E(t,ST-.45,ST-.05))}),.1);
S('So the next time',()=>A('mosd','.62,.45,1.36 .48,.55,1.14',{amb:.85}),.05);
S('celebrate Christmas late',()=>A('snowB','.42,.55,1.35 .5,.5,1.05',{amb:.9}),.15);
S('you can tell them',()=>Q.clocks({id:'12',still:1,num:0,l:'One calendar',r:'Another calendar',day:t=>13*60/11/5*1.0,z:[1.0,1.08],spin:t=>(t-1084)*.02}),.1);
const rt=w("They're right on time"),dc=w('Just by a');
S("They're right on time",()=>EC('b',{doors:t=>[0,1,2,3].map(i=>E(t,rt+.1+i*.1,rt+.7+i*.1)),bells:[[0,rt+.35],[1,rt+.55],[2,rt+.75],[3,rt+.65],[0,dc+.4],[2,dc+.6]],cam:[[rt-.2,-1.8,.4,5.0,-1.6,.1,1],[dc-.1,0,.9,8.6,0,.6,.4],[END,0,1.1,10.2,0,1.0,0]],day:t=>spin(t,[[0,D7-1],[rt-.1,D7-1],[rt+.45,D7],[9999,D7]]),over:t=>buttons(t,TH-.35,TH+.35,TH+.65,1)}),.1);
}
