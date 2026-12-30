// Part 10: plague and care, and Julian's complaint.
import{common}from'./common.js';
export default k=>{const{S,w,we,land,K}=k,{E,rnd}=K,C=common(k),{A,CL_,RL,RU,QB,name,word,note,quote,two}=C;
const PL=[[29.9,31.2],[31.25,29.9],[32.5,31],[35.2,31.8],[34.9,32.5],[21.86,32.8],[35.2,33.3],[33.9,35.2],[36.16,36.2],[34.9,36.9],[30.7,36.9],[24.95,35.06],[27.34,37.94],[27.14,38.42],[23.73,37.97],[22.6,37.8],[14.3,32.64],[22.94,40.64],[32.86,39.93],[29.92,40.77],[15.28,37.07],[36.95,40.59],[28.98,41.01],[10.63,35.83],[10.3,36.85],[17.94,40.63],[14.3,40.85],[12.5,41.9],[7.75,36.9],[16.5,43.5],[6.6,36.37],[9.1,39.2]]; // Roman cities, roughly in order of distance from Alexandria
S(null,()=>CL_('sick1x'));
S('Around the middle of',()=>land('med',[[0,28,33,6.0,-6,54],[1,18,38,8.2,4,58]],{ex:4,fog:[.05,.05,.07],tint:[.60,.52,.48],over:(t,pj,a)=>{PL.forEach(([x,y],i)=>{const v=E(t,a+.3+i*.1,a+1.1+i*.1);if(v>0){const[p,q]=pj(x,y);k.glow(p,q,150,'190,40,20',.50*v);k.glow(p,q,46,'255,110,60',.75*v)}})}}));
S('Historians call it the',()=>A('nBish','.36,.24,1.4 .34,.20,1.7',{txt:[word('Historians call','Its origins','Plague of Cyprian',['named after the bishop of Carthage'])]}));
S('Its origins exact',()=>A('laz1','.5,.5,1.05 .5,.45,1.35'));
S('The bishop of Alexandria',()=>land('egy',[[0,30.6,30.4,3.4,-8,50],[1,30.1,31.0,2.6,6,50]],{ex:4,fog:[.10,.08,.07],labs:[['Alexandria',29.92,31.2,w('of Alexandria',.0),60]]}));
S('wrote about what he',()=>CL_('write3'),.1);
S('Many of the Christians',()=>A('visit3','.5,.5,1.05 .5,.45,1.35'));
S('They visited the sick',()=>A('visit1','.5,.5,1.05 .5,.45,1.35'));
S('and some caught the',()=>CL_('candl1'),.1);
S('He contrasted their',()=>A('tobit','.5,.5,1.05 .5,.45,1.35'));
S('leaving the dead',()=>A('funin','.5,.5,1.05 .5,.45,1.35'),.1);
S('Dionysius was hardly',()=>CL_('write8'));
S("and charity wasn't unique",()=>A('nTempl','.5,.5,1.05 .5,.45,1.35'),.1);
S('Stark has argued',()=>cite2());
S("but we can't reliably",()=>RL('gljug',2.1,'night'),.1);
S('What we can say',()=>A('nPhys','.5,.5,1.05 .5,.5,1.4'));
S('belonging to a group',()=>RL('gltea',2.1,'night'),.1);
S('and stay with you',()=>CL_('sick2x'),.1);
S('Christians understood such',()=>A('visit2','.5,.5,1.05 .5,.45,1.35'));
S("In Matthew's Gospel",()=>RL('gosbk',2.3,'ember'));
S('For I was hungry',()=>QB([quote('For I was',we('took Me in',.4),['“For I was hungry and you gave Me','something to eat, I was thirsty and','you gave Me something to drink, I was','a stranger and you took Me in.”'],'Matthew 25:35',{px:64,x:210,y:330,sd:0})]));
S('And some particularly',()=>A('nChal','.5,.40,1.05 .5,.36,1.4'));
S('In the 360s',()=>RU('empi',[28.95,41.0],361,w('an emperor named',-.45),'AD 361',['Julian becomes','sole emperor'],{px:180}));
S("tried to revive Rome's",()=>A('julsa','.42,.14,1.3 .40,.11,1.7',{txt:[word('tried to revive','In a surviving','Julian',['emperor AD 361–363, later called “the Apostate”'])]}),-0.2);
S('In a surviving letter',()=>A('nLett','.5,.5,1.05 .35,.45,1.6'));
S('through its kindness to',()=>A('feed1','.5,.5,1.05 .5,.45,1.35'),.1);
S('Then comes the observation',()=>CL_('candl5'));
S('These impious Galileans',()=>QB([quote('These impious',we('communities too',.3),['“These impious Galileans support','not only their own poor,','but ours as well.”'],'Letter to Arsacius, attributed to Julian',{px:76,x:210,y:360,sd:0})],{id:'j',tn:'rgba(30,10,8,.72)'}));
S('Julian wanted the priests',()=>A('nVeil','.5,.42,1.05 .5,.40,1.35'));
S('When an opponent of',()=>A('nJuli','.5,.5,1.05 .5,.45,1.35'));
S('to learn from you',()=>A('feed2','.5,.5,1.05 .5,.45,1.35'),.1);
function cite2(){return C.cite('Princeton University Press','1996',['The Rise of Christianity,','chapter 4: Epidemics, Networks,','and Conversion'],'Rodney Stark',{px:76,h0:w('Christian care',-.2),h1:w('Christian care',1.4)})}
};
