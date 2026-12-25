// Part 7: money and status. Scales, a ledger, a club door.
import{common,PC,BC,GC,RC,SC_}from'./common.js';
export default k=>{const{S,w,we,art,clip,relic,land,scene,cave,line,rule,glow,grade,TC,K}=k,{X,W,H,E,pr,mix,ease,cl}=K,C=common(k),{T,name,word,num,note,quote,power,geo,tl,two,yrs,tag,doc,town}=C;
const{person,pose,walk}=k;
S(null,()=>relic([{k:'bal2',h:2.9,ry:[-.4,.3]}],{th:'ember',cam:[[0,-.4,1.7,6.6,0,1.4,0],[1,.4,1.8,5.4,0,1.4,0]]}));
S('Depending on when',()=>art('pap3',[.5,.6,1.3],[.5,.4,1.1],{id:'y',dim:.5,over:t=>{[['no more jizya','no more jizya'],['better access to government jobs','better access'],['new chances of marriage','new opportunities'],['a place in the ruling community','a place in the']].forEach(([s,p],i)=>line('✓  '+s,230,H*.27+i*118,76,E(t,w(p,-.1),w(p,.35)),{col:'#e6f5dc'}))}}));
S("Though it didn't wipe",()=>art('dam3',[.4,.5,1.05],[.6,.45,1.3],{dim:.8,txt:[word('Taxes on land','And here','land tax',['could stay, Muslim or not'],{px:120,t1:w('convert or not',.4)})]}));
S("And here's the twist",()=>relic([{k:'bwt',h:2.4,ry:[.5,-.4]}],{th:'ochre',cam:[[0,.4,1.5,6.0,0,1.2,0],[1,-.3,1.6,4.8,0,1.2,0]]}));
S('In some parts of',()=>art('umm1',[.45,.5,1.05],[.55,.45,1.25],{}));
S('to resist the very',()=>art('bio1',[.5,.55,1.1],[.55,.5,1.35],{}));
// the treasury's page: coins leave as people convert
S("Think about it from",()=>scene((t,e,a,b)=>{const v=E(t,a+.1,a+.7),n=12,q=pr(t,w('Every convert',.2),w('less money',.6)),y0=H*.68;line('the treasury',W/2,H*.16,84,v,{al:'center',font:'Cz',col:GC});line('jizya paid in',W*.28,H*.84,54,v,{al:'center'});line('new Muslims',W*.74,H*.84,54,v,{al:'center',col:'#cdeec6'});for(let i=0;i<n;i++){const o=E(q,i*.06+.05,i*.06+.35),x=W*(.14+.026*i),h=0;const X0=mix(W*(.15+.047*(i%6)),W*(.60+.05*(i%6)),o),Y=y0-120*(i/6|0)-150*Math.sin(o*Math.PI)-(i/6|0?10:0);X.save();X.globalAlpha=v;if(o<.5){X.fillStyle='#e0ac46';X.beginPath();X.arc(X0,Y,40,0,7);X.fill();X.fillStyle='#8a5c18';X.beginPath();X.arc(X0,Y,31,0,7);X.fill();X.fillStyle='#f3cf78';X.beginPath();X.arc(X0-2,Y-2,29,0,7);X.fill()}else{person(X,X0,Y+58,34,pose('stand','look',.4),{hair:'turban',beard:i%2,wrap:1,col:'#a9dba2'})}X.restore()}},{clip:'dust',from:60,use:'treas',motes:14,text:1}));
S('So under the Umayyad',()=>power([[0,37,32,5.6,-4,58],[1,36.6,33,3.4,4,52]],{yr:710,tag:0,labs:[['Damascus',36.3,33.5,w('Damascus',-.3),66]],txt:[{t0:w('Umayyad',-.2),t1:w('some officials',.0),kind:'num',big:'661–750',small:['the Umayyad dynasty,','ruling from Damascus'],px:110,x:120,y:250}]}));
S('some officials kept',()=>art('umm4',[.4,.5,1.1],[.6,.5,1.35],{}));
S('And non-Arab converts',()=>art('maqG',[.5,.45,1.1],[.5,.4,1.3],{txt:[name('mawali','could still','mawali',['clients: converts tied','to an Arab tribe'],{px:120,t0:w('called mawali',-.5),t1:w('unequal treatment',.4)})]}));
// a club: people queue at a door, the treasurer keeps it nearly shut
const club=(o={})=>cave({cam:o.cam,fire:[.35,-.65,.78],k:3.4,use:'club'+(o.id||''),sh:(g,t,e)=>{g.fillStyle='#000';g.fillRect(1180,250,70,700);g.fillRect(1440,250,1400,700);g.fillRect(1180,250,400,90);const op=o.shut?mix(.75,.16,ease(pr(t,o.shut,o.shut+1.4))):.75;g.fillRect(1250,330,190*(1-op),570);[[300,150],[450,160],[600,148],[760,158]].forEach(([x,s],i)=>person(g,x+6*Math.sin(t*1.2+i),900,s,pose('stand','look',.4+.2*Math.sin(t*.9+i)),{hair:i%2?'turban':'short',beard:i%3>0,wrap:1}));const P=pose('stand','look',.4);person(g,1080,900,166,{...P,el:[.40,2.02],hn:[.80,2.28+.10*Math.sin(t*2)]},{hair:'turban',beard:1,wrap:1,flip:1});g.fillRect(-900,896,3800,600)},front:(t,e,a,b)=>o.over?.(t,e,a,b)});
S("It's a bit like",()=>club({id:'a',cam:[[0,.45,.5,1.08],[1,.52,.48,1.2]],over:t=>{line('members: low fees',W*.72,H*.13,60,E(t,w('members pay',-.1),w('members pay',.4)),{al:'center',col:'#d6f2cf'})}}));
S('so the treasurer',()=>club({id:'b',shut:w('quietly discourages',-.1),cam:[[0,.56,.47,1.35],[1,.60,.46,1.5]],over:t=>{line('outsiders: pay more',W*.32,H*.13,60,E(t,w('outsiders pay',-.2),w('outsiders pay',.3)),{al:'center',col:'#ffc79f'})}}));
S('The caliph Umar',()=>relic([{k:'dinU',h:1.9,p:[.9,.5,0],fly:1,ry:[-.35,.25]}],{th:'saffron',cam:[[0,-.2,1.6,6.6,.1,1.45,0],[1,.2,1.6,5.6,.1,1.45,0]],txt:[{t0:w('The caliph',.1),t1:w('attempted to',.6),kind:'name',big:'Umar II',small:['caliph, 717–720','and a coin of his reign'],px:104,x:120,y:280}]}));
S('attempted to address',()=>art('umm2',[.5,.5,1.05],[.52,.42,1.3],{}));
S('including the continued',()=>art('pap4',[.45,.6,1.3],[.5,.45,1.5],{id:'q'}));
S('The tension between',()=>C.pair({ref:'the faith',lines:['a community','open to everyone'],t0:w("the faith's",-.1),c:BC},{ref:'the budget',lines:['a treasury','that needs the tax'],t0:w("the state's",-.1),c:PC},{id:'t',clip:'dust',from:180,px:70}));
S('had become a very',()=>art('umm5',[.5,.5,1.05],[.5,.45,1.25],{}));
};
