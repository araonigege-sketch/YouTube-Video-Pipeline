import{common}from'./common.js';import{cal}from'../cal.js';
export default k=>{const{S,w,we,land,hook,K,glow,line,rule,scene,grade,write,side}=k,{E,rnd,mix,ease,pr,X,W,H,nz,cl}=K,C=common(k),{A,CL_,RL,RU,QB,name,word,note,num,doc,two,cite,medal}=C,Q=cal(k,C);
const D25=hook.gj(2026,12,25),D7=D25+13,D19=D25+25,D6=D25+12,{spin,XR,XL}=hook;
const DR=[1,1,1,1],PK=[['proc',.5,.45,1.1],['grotg',.36,.52,1.35],['armp',.5,.38,1.25],['armint',.5,.5,1.1]];
// both drums, lamp on, names showing
const EN=(id,o)=>hook({lamp:()=>1,doors:()=>DR,pics:PK,names:1,use:'engine'+id,...o});
const MAR21=86;// days from 25 December to 21 March
S('Christian calculations for',()=>A('calE','.5,.22,1.25 .60,.27,1.7',{amb:.88}));
S('use the twenty-first',()=>Q.sunTape({tag:'Spring equinox',c:()=>MAR21}),.1);
S('But the real equinox',()=>A('sund3','.45,.5,1.15 .5,.62,1.7',{amb:.85}),.1);
S("creeping earlier in",()=>A('astr','.5,.55,1.1 .5,.58,1.6',{amb:.85}),.1);
S('By the 1500s',()=>Q.sunTape({id:'2',clip:'sunr2',tag:'Spring equinox',still:1,c:t=>MAR21-10*ease(pr(t,w('By the 1500s',.2),w('tenth or eleventh',.6)))}),.1);
S("The church's calendar was",()=>A('sphm','.27,.55,1.3 .30,.52,1.9',{amb:.9}),.1);
S('So the church did',()=>CL_('rome'),.1);
const dl=w('It deleted ten');
S('a bit mad',()=>Q.month({title:'OCTOBER 1582',first:0,days:31,cut:[5,14],t0:dl+.12,st:.075,join:dl+1.2,z:[1.02,1.10]}),.25);
S('In 1582',()=>RU('ital',[12.5,41.9],1582,w('In 1582',-.35),'AD 1582',['Pope Gregory XIII','changes the calendar'],{px:170}),.12);
S('Gregory the Thirteenth',()=>A('gregm','.5,.45,1.05 .5,.42,1.5',{amb:.88}),.1);
S('issued a papal decree',()=>doc('bull',[[578,430,1.25],[560,720,1.75]],{hi:[[240,752,436,792]],h0:w('Inter gravissimas',-.1),h1:w('Inter gravissimas',.75),id:'bull'}),.1);
S('The new system was',()=>A('gregtomb','.5,.5,1.05 .35,.42,1.6',{amb:.85}),.1);
S('and championed by',()=>A('clav','.5,.30,1.3 .5,.20,1.9',{amb:.85}),.1);
S('And in the countries',()=>land('eur',[[0,4,44,12,-6,56],[1,8,44,9.5,6,54]],{ex:3,fog:[.08,.10,.15],tint:[.80,.80,.82],over:(t,pj,a)=>{[[12.5,41.9],[-3.7,40.4],[-9.1,38.7],[21,52.2]].forEach((c,i)=>{const v=E(t,a+.4+i*.35,a+.9+i*.35);if(v>0){const[x,y]=pj(...c);glow(x,y,170,'255,196,100',.8*v);glow(x,y,26,'255,246,220',v)}})}}),.1);
// the engine drops ten dates between Thursday and Friday
const t4=w('Thursday the fourth'),t15=w('fifteenth of October',.0),vz=w('The dates just');
const OL=j=>[`${j<=4?j:j+10} OCTOBER`];
S('Thursday the fourth',()=>EN('4a',{names:0,lamp:()=>0,right:OL,cam:[[t4-.2,2.5,.6,5.2,1.8,.1,1],[t4+4.8,1.5,.3,4.3,1.72,.03,1]],day:t=>4+ease(pr(t,t15-.55,t15-.05)),dayL:()=>4}),.1);
S('No one lost',()=>A('danc','.5,.58,1.1 .55,.62,1.6',{amb:.88}),.1);
S('The dates just',()=>EN('4b',{names:0,lamp:()=>0,right:OL,cam:[[vz-.2,1.9,.4,6.4,1.72,.35,1],[vz+2.6,2.3,1.1,7.4,1.8,.75,.8]],day:()=>5,fly:(t,i)=>{const q=t-(vz+.1+i*.09);if(q<0||q>2.3)return null;return{s:`${5+i} OCTOBER`,p:[1.72+(i%2?1:-1)*(.4+1.5*rnd(i+2))*q*1.5,.2+3.3*q-1.7*q*q,1.6+.5*q*rnd(i+5)],r:[q*(1.2+2*rnd(i+3)),q*(rnd(i+7)-.5)*3,q*(rnd(i+9)-.5)*2]}}}),.1);
S('But spare a thought',()=>A('fam1','.36,.42,1.35 .34,.38,1.6',{amb:.9}),.1);
S('was the tenth of',()=>CL_('bday2',{L:0}),.2);
S('Sorry',()=>scene((t,e,a,b)=>{const q=ease(pr(t,w('Not this year',-.1),w('Not this year',.25)));grade('#040305',.92*q,'source-over')},{clip:'bday2',from:112,use:'bday2b',z:[1.12,1.2],L:0}),.08);
S('Gregory also changed',()=>A('calG','.35,.20,1.35 .40,.32,1.8',{amb:.85}),.1);
S("same mistake wouldn't",()=>A('clkG','.5,.55,1.4 .5,.60,2.1',{amb:.85}),.1);
const y7=w('like 1700',0),y8=w('1800',0),y9=w('and 1900',0),ls=w('Leap years still');
S('Leap years still',()=>Q.cents({at:[ls+1.2,ls+1.4,ls+1.6,ls+1.8,ls+2.0],drop:{1700:y7+.35,1800:y8+.3,1900:y9+.35}}),.1);
S('Those would only',()=>A('apian','.5,.62,1.3 .5,.60,1.9',{amb:.88}),.1);
const z20=w('So 2000 was');
S('So 2000 was',()=>Q.cents({id:'2',z:[1.02,.98],at:[0,0,0,0,0],drop:{1700:0,1800:0,1900:0,2100:w('2100',.25)},leap:{2000:z20+.45}}),.1);
S('That small tweak',()=>A('lunario','.5,.10,1.25 .5,.30,1.7',{amb:.92}),.1);
S("It's the Gregorian",()=>CL_('vat1'),.1);
S('the one most of',()=>CL_('nightc'),.1);
}
