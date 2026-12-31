import{common}from'./common.js';
export default k=>{const{S,w,we,land,hook,K,glow,line,rule,scene,grade,write,side}=k,{E,rnd,mix,ease,pr,X,W,H,nz}=K,C=common(k),{A,CL_,RL,RU,QB,name,word,note}=C;
const D25=hook.gj(2026,12,25),D7=D25+13,D19=D25+25,D6=D25+12,{spin,XR,XL}=hook;
// 0 the machine is already running; it stops on the first Christmas
const c1=w('Christmas',0),b1=c1+.10,s2=w('about two weeks',0),b2=w('again',-.02),s3=w('about two weeks after',0),b3=w('third time',.15);
// the drum stops, the door opens, and we fly through it into Bethlehem; before the third date the drum asks the viewer to guess
const m1=4.5,m2=5.72,m3=8.72,m4=9.78,PA=[['xday',.45,.60,1.25],['bethgreek2',.55,.36,1.35],['armp',.5,.38,1.25],null];
const day=t=>spin(t,[[-1,D25-48],[c1-.75,D25-3],[c1,D25],[m2-.15,D25],[b2-.25,D7],[m4-.2,D7],[m4+.85,D19-1],[b3-.28,D19-1],[b3-.02,D19],[99,D19]]);
const H1=cam=>()=>hook({cam,day,right:j=>j==D19-1?['WHICH DATE?','']:hook.lab(hook.greg(j)),doors:t=>[E(t,b1+.05,b1+.6),E(t,b2+.02,b2+.55),E(t,b3+.05,b3+.55),0],bells:[[0,b1],[1,b2],[2,b3]],lamp:()=>.0,use:'engine1'+cam[0][0].toFixed(0),pics:PA,li:1.15});
S(null,H1([[0,2.75,.35,3.5,1.78,.05,1.2],[1.4,2.35,.10,4.0,1.72,.0,1.2],[c1-.45,1.72,.35,5.4,1.72,.12,1],[c1+.45,1.05,1.95,7.2,1.35,1.6,0],[m1-.05,XR-1,2.32,1.75,XR-1,2.30,0],[m1+.3,XR-1,2.32,1.1,XR-1,2.30,0]]));
S(m1,()=>A('xday','.45,.60,1.05 .5,.45,1.45',{L:[0,0,1.6,.4],amb:.7}));
S(m2,H1([[m2-.1,2.5,.5,4.4,1.78,.05,1],[b2-.35,2.0,.4,5.3,1.72,.2,1],[b2+.35,1.9,1.9,7.4,1.72,1.5,0],[m3-.05,XR,2.32,1.75,XR,2.30,0],[m3+.3,XR,2.32,1.1,XR,2.30,0]]));
S(m3,()=>A('bethgreek2','.55,.33,1.02 .55,.30,1.5',{amb:.95,L:[0,-.1,1.6,.4]}));
S(m4,H1([[m4-.1,1.0,.6,4.9,1.6,.05,1],[m4+.95,1.72,.20,3.9,1.72,.03,1],[b3-.2,1.72,.22,4.15,1.72,.03,1],[b3+.38,2.15,1.9,6.8,1.95,1.6,0],[12.75,XR+1,2.32,1.75,XR+1,2.30,0],[13.1,XR+1,2.32,1.1,XR+1,2.30,0]]));
S('The church is',()=>A('nave','.42,.62,1.05 .56,.55,1.5',{amb:1.0,L:[0,-.2,1.6,.4]}),.12);
S('built over the cave',()=>A('grotp','.5,.50,1.05 .5,.66,1.6',{amb:.8}),.15);
S('where tradition',()=>A('grotc','.5,.5,1.05 .42,.62,1.7',{amb:.6}),.15);
S('Jesus was born',()=>A('starc','.5,.62,1.25 .5,.80,2.5',{amb:.6,over:(t,pj,s,a)=>{const[x,y]=pj(.5,.80);glow(x,y,330,'255,220,140',.5*E(t,a+.3,a+1.1))}}),.2);
// the three doors, one after another; the drum turns to each date
const q1=w('Roman Catholics'),q2=w('Greek Orthodox'),q3=w('Armenian Christians'),d1=w('twenty-fifth of December',0),d2=w('seventh of January',0),d3=w('nineteenth of January',0);
const day2=t=>spin(t,[[0,D19],[q1-.6,D19],[q1+.9,D25],[q2-.15,D25],[q2+1.2,D7],[q3-.1,D7],[q3+1.1,D19],[99,D19]]);
const PK=[['proc',.5,.45,1.1],['grotg',.36,.52,1.35],['armp',.5,.38,1.25],null];
S('shared by',()=>hook({cam:[[18.6,3.9,2.5,4.6,2.6,2.2,.2],[20.2,2.0,2.5,4.9,1.8,2.2,.2],[21.5,.85,2.2,4.6,.75,2.05,.3]],day:day2,doors:t=>[1-.0*t,1,1,0],lamp:()=>0,use:'engine2',pics:PK}),.1);
S('Roman Catholics',()=>hook({cam:[[q1-.2,1.0,.55,5.8,1.2,.75,.6],[q1+1.6,1.25,.95,5.9,1.45,.95,.6]],day:day2,doors:t=>[1,E(t,99,100),0,0],lamp:()=>0,use:'engine3',pics:PK,bells:[[0,q1+.95]]}),.12);
S('twenty-fifth of December',()=>A('proc','.5,.55,1.1 .5,.70,1.7',{amb:.62}),.1);
S('Greek Orthodox',()=>hook({cam:[[q2-.2,2.5,.55,6.0,1.9,.95,.6],[q2+1.8,2.1,.95,5.9,1.72,1.0,.6]],day:day2,doors:t=>[1,E(t,q2+.2,q2+.9),0,0],lamp:()=>0,use:'engine4',pics:PK,bells:[[1,q2+1.25]]}),.12);
S('seventh of January',()=>A('bethgreek','.5,.52,1.0 .40,.50,1.16',{amb:.85}),.1);
S('And Armenian',()=>hook({cam:[[q3-.2,1.2,.5,5.9,2.0,.95,.6],[q3+1.8,1.7,.95,5.9,2.0,1.0,.6]],day:day2,doors:t=>[1,1,E(t,q3+.1,q3+.8),0],lamp:()=>0,use:'engine5',pics:PK,bells:[[2,q3+1.15]]}),.12);
S('nineteenth of January',()=>A('armp','.5,.36,1.05 .5,.27,1.6',{amb:.66}),.1);
S('Same town',()=>A('salz','.5,.45,1.05 .5,.36,1.25',{amb:.75}),.1);
S('Same church',()=>A('nave','.62,.45,1.3 .45,.60,1.05',{amb:1.0}),.08);
S('Same Jesus',()=>A('natA','.5,.42,1.6 .5,.36,2.1',{amb:.8}),.08);
const tc=w('Three Christmases');
S('Three Christmases',()=>hook({cam:[[tc-.2,.9,1.6,7.3,1.72,2.0,0],[tc+1.7,1.72,2.9,6.0,1.72,2.75,0]],day:()=>D19,doors:()=>[1,1,1,0],lamp:()=>0,use:'engine6',pics:PK,bells:[[0,tc+.05],[1,tc+.25],[2,tc+.45],[0,tc+.95],[1,tc+1.1]]}),.1);
S('And if you flew',()=>land('bar',[[0,38.0,34.5,7.5,-8,58],[1,41.5,37.2,5.6,6,50]],{ex:2.6,fog:[.10,.13,.18],tint:[1.0,.96,.90],routes:[[[[35.2,31.7],[37.6,35.2],[41.4,38.4],[44.5,40.18]],'#ffd27a',{d:2.4}]],labs:[['BETHLEHEM',35.2,31.7,37.7,50,'l'],['ARMENIA',44.5,40.18,38.9,56,'u']]}),.12);
S('most Armenian Christians there',()=>CL_('arm1'),.15);
const y6=w('sixth of January');
S('yet another date',()=>hook({cam:[[y6-1.2,.1,2.3,6.4,-1.0,2.3,.2],[y6-.1,-1.5,2.25,4.6,-1.72,2.2,.2],[y6+1.6,-1.72,2.3,3.7,-1.72,2.22,.2]],day:()=>D6,doors:t=>[1,1,1,E(t,y6-.35,y6+.35)],lamp:t=>.55*E(t,y6-1.2,y6-.2),use:'engine7',pics:[...PK.slice(0,3),['arm1b',.5,.5,1.1]].map((p,i)=>i==3?['armint',.5,.5,1.1]:p),bells:[[3,y6]]}),.15);
// four dates: four plates laid side by side, the question handed to the viewer
const f4=w('Four dates'),so=w("So what's going on"),ar=w('Are these Christians'),wr=w('Did somebody'),bd=w('Has Christianity');
const PL=[['25 DECEMBER',D25],['6 JANUARY',D6],['7 JANUARY',D7],['19 JANUARY',D19]];
const plates=(t,a,o={})=>{PL.forEach(([s],i)=>{const v=K.back(pr(t,o.at?.[i]??a+.1+i*.28,(o.at?.[i]??a+.1+i*.28)+.45));if(v<=0)return;const im=hook.plate(s).image,cw=790,ch=cw/4,x=W/2+(i%2?1:-1)*430+(o.dx?.(t,i)||0),y=H*.40+(i>1?1:0)*250+(1-v)*-180+(o.dy?.(t,i)||0),r=(o.r?.(t,i)||0)+[-.012,.010,.008,-.011][i];X.save();X.globalAlpha=K.cl(v*1.4);X.translate(x,y);X.rotate(r);X.shadowColor='rgba(0,0,0,.75)';X.shadowBlur=40;X.shadowOffsetY=18;X.drawImage(im,-cw/2,-ch/2,cw,ch);X.shadowColor='transparent';const hv=o.hot?.(t,i)||0;if(hv>0){X.globalCompositeOperation='screen';X.fillStyle=`rgba(255,196,90,${.30*hv})`;X.fillRect(-cw/2,-ch/2,cw,ch)}else if(o.dim){X.fillStyle=`rgba(10,6,4,${o.dim(t,i)})`;X.fillRect(-cw/2,-ch/2,cw,ch)}X.restore();if(hv>0)glow(x,y,560,'255,190,90',.38*hv)})};
S('Four dates',()=>scene((t,e,a,b)=>{grade('#06080f',.55,'source-over');X.save();const z=mix(1.10,1,ease(pr(t,a,a+2)));X.translate(W/2,H/2);X.scale(z,z);X.translate(-W/2,-H/2);
 // the light moves from date to date, then settles nowhere: which one is it?
 plates(t,a,{hot:(t,i)=>{const q=(t-so)*3.6;if(q<0||t>ar-.1)return 0;return[0,3,1,2][Math.floor(q)%4]==i?1:0},dim:(t,i)=>t>so-.05?.34:0,dx:(t,i)=>t>ar?(i%2?-1:1)*(26*Math.max(0,Math.sin((t-ar)*9.5+(i>1?1.5:0)))*(1-E(t,wr-.4,wr)))+7*nz(t*30+i*9)*(1-E(t,wr-.4,wr)):0,r:(t,i)=>(i==2&&t>wr+.2?Math.PI*K.back(pr(t,wr+.3,wr+.9)):0)+(t>ar&&t<wr?.02*nz(t*26+i*5):0)});X.restore()},{clip:'gear1',need:[],use:'plates',motes:18,text:1,z:[1.05,1.2],L:0,txt:[{t0:so,t1:ar-.1,kind:'word',big:'Which one is right?',px:92,y:118,x:960,al:'center'}]}),.1);
S('Has Christianity',()=>CL_('bday'),.12);
const it=w("Here's where it gets"),ru=w('Ask a Russian');
// the lamp travels along the shaft: a second drum has been turning in the dark all the time
S('for the same person',()=>hook({cam:[[it-1.6,2.5,.5,5.2,1.72,.2,1],[it-.2,1.9,.5,5.4,1.3,.15,1],[it+1.0,-.6,.5,5.8,-.9,.1,1],[ru+.2,-1.4,.35,5.4,-1.72,.05,1]],day:()=>D7,doors:()=>[1,1,1,1],lamp:t=>E(t,it+.1,it+1.4),use:'engine8',pics:[...PK.slice(0,3),['armint',.5,.5,1.1]],text:1}),.1);
S('Ask a Russian',()=>CL_('sn1'),.12);
S('they might tell you',()=>A('mosd','.35,.6,1.05 .62,.45,1.3',{amb:.8}),.12);
const r25=w('twenty-fifth of December');
S('twenty-fifth of December',()=>hook({cam:[[r25-.3,-2.6,.4,4.6,-1.8,.03,1],[r25+2.6,-1.72,.25,4.3,-1.72,.03,1]],day:()=>D7,lamp:()=>1,doors:()=>[1,1,1,1],use:'engine9'}),.5);
S('Even though',()=>CL_('phone2',{c:[.33,.42],z:[1.62,1.7]}),.12);
const r7=w('seventh of January');
S('seventh of January',()=>hook({cam:[[r7-.3,2.6,.4,4.6,1.8,.03,1],[r7+1.7,1.72,.25,4.3,1.72,.03,1]],day:()=>D7,lamp:()=>1,doors:()=>[1,1,1,1],use:'engine10'}),.45);
const sm=w("You're both looking"),two=w('two different dates');
S("You're both looking",()=>hook({cam:[[sm-.2,0,.7,8.6,0,.25,.6],[two,0,.35,7.2,0,.08,.8],[two+2.2,0,.25,6.6,0,.03,.8]],day:()=>D7,lamp:()=>1,doors:()=>[1,1,1,1],use:'engine11',over:(t,pj)=>{const v=E(t,sm+.35,sm+1.3);if(v>0){const[x0,y]=pj(-3.1,0,1.62),[x1]=pj(3.1,0,1.62),xm=(x0+x1)/2,hw=(x1-x0)/2*v;X.save();X.globalCompositeOperation='screen';const g=X.createLinearGradient(xm-hw,0,xm+hw,0);g.addColorStop(0,'rgba(255,60,50,0)');g.addColorStop(.08,'rgba(255,80,60,.9)');g.addColorStop(.92,'rgba(255,80,60,.9)');g.addColorStop(1,'rgba(255,60,50,0)');X.fillStyle=g;X.fillRect(xm-hw,y+70,2*hw,4);X.restore();glow(xm-hw,y+72,60,'255,120,90',.6*(1-E(t,sm+1.3,sm+1.8)));glow(xm+hw,y+72,60,'255,120,90',.6*(1-E(t,sm+1.3,sm+1.8)))}}}),.12);
S('To understand how',()=>CL_('clk3'),.12);
S('we need to look',()=>hook({cam:[[76,.5,1.1,4.2,0,.3,.4],[79.9,-.5,.35,2.7,0,.1,.5]],day:t=>D7+(t-75.8)*1.6,lamp:()=>1,doors:()=>[1,1,1,1],use:'engine12'}),.12);
S('every day without',()=>CL_('wr2'),.12);
const tc2=w('The calendar');
S('The calendar',()=>hook({cam:[[tc2-.3,.4,1.0,9.2,0,.95,0],[tc2+1.6,0,1.1,10.4,0,1.0,0]],day:t=>D7+6*E(t,tc2,tc2+1.2),lamp:()=>1,doors:()=>[1,1,1,1],use:'engine13',bells:[[0,tc2+.1],[1,tc2+.2],[2,tc2+.3],[3,tc2+.15]]}),.35);
}
