import{common}from'./common.js';import{cal}from'../cal.js';
export default k=>{const{S,w,we,land,hook,K,glow,line,rule,scene,grade,write,side}=k,{E,rnd,mix,ease,pr,X,W,H,nz,cl}=K,C=common(k),{A,CL_,RL,RU,QB,name,word,note,num,doc,two,cite,medal}=C,Q=cal(k,C);
const D25=hook.gj(2026,12,25),D7=D25+13,D19=D25+25,D6=D25+12,{spin,XR,XL}=hook;
const DR=[1,1,1,1],PK=[['proc',.5,.45,1.1],['grotg',.36,.52,1.35],['armp',.5,.38,1.25],['armint',.5,.5,1.1]];
// both drums, lamp on, names showing
const EN=(id,o)=>hook({lamp:()=>1,doors:()=>DR,pics:PK,names:1,use:'engine'+id,...o});
const a0=w('Picture two people'),s7=w('seventh of January',0),s25=w('twenty-fifth of December',0);
S('Picture two people',()=>EN('2a',{cam:[[a0-.2,-3.2,1.4,6.2,-1.9,.3,.4],[a0+3.6,2.6,.7,6.4,1.4,.2,.6]],day:t=>spin(t,[[0,D7-9],[a0+.2,D7-9],[a0+2.6,D7],[999,D7]])}));
S('checking their calendars',()=>CL_('wr1'),.15);
S('The first one says',()=>EN('2b',{f:'y',cam:[[s7-2.2,2.9,.6,5.2,1.8,.1,1],[s7+2.6,1.72,.22,4.2,1.72,.03,1]],day:()=>D7}),.15);
S('The second one says',()=>EN('2c',{f:'y',cam:[[s25-2.2,-2.9,.6,5.2,-1.8,.1,1],[s25+2.6,-1.72,.22,4.2,-1.72,.03,1]],day:()=>D7}),.15);
S('Neither calendar is',()=>CL_('gear2'),.1);
S('just two different systems',()=>EN('2d',{cam:[[99.5,.6,1.0,8.8,0,.4,.6],[103.2,-.2,.4,7.0,0,.1,.8]],day:()=>D7}),.3);
S('a bit like temperature',()=>Q.thermo({t1:w('twenty degrees',0),t2:w('sixty-eight',0)}),.35);
S('Nobody has secretly',()=>CL_('xt1'),.1);
S('One is in Celsius',()=>Q.thermo({id:'2',still:1,from:90,zz:[1.05,1.0],t1:w('One is in',0),t2:w('the other in',0)}),.1);
S('Same warmth',()=>CL_('cand1'),.1);
S("what's happening with",()=>CL_('sn3'),.25);
S('For churches that still',()=>CL_('icon1'),.1);
const j5=w('twenty-fifth of December',0);
S('Christmas is still',()=>EN('2e',{cam:[[j5-1.6,-1.0,.5,5.0,-1.5,.08,1],[j5+2.3,-1.9,.25,4.2,-1.72,.03,1]],day:()=>D7}),.1);
S("It's just that their",()=>Q.tapes({g:t=>13*ease(pr(t,w("It's just that",.7),w('seventh of January',.1))),gap:t=>t>w('seventh of January',.1)?'13 days':'' }),.1);
S('Which solves part',()=>CL_('bel2'),.1);
S('But it raises',()=>A('clkF','.45,.35,1.5 .45,.36,2.1',{amb:.8}),.1);
S('Both calendars have',()=>A('calF','.45,.30,1.4 .45,.45,1.9',{amb:.85}),.1);
S('Both have leap',()=>A('calD','.45,.30,1.5 .5,.52,1.9',{amb:.85}),.1);
const td=w('So where did');
S('So where did',()=>EN('2f',{cam:[[td-.2,1.3,.5,6.6,1.0,.25,.8],[td+3.2,.5,.9,7.6,.7,.55,.6]],day:()=>D7,fly:(t,i)=>{const q=t-(td+.5+i*.11);if(q<0||q>2.4)return null;const f=q*q;return{s:hook.lab(hook.greg(D25+1+i))[0],p:[1.72+(i%2?1:-1)*(.5+1.5*rnd(i))*q*1.5,.1+3.4*q-1.7*f,1.6+.5*q*rnd(i+5)],r:[q*(1.5+2*rnd(i+3)),q*(rnd(i+7)-.5)*3,q*(rnd(i+9)-.5)*2]}}}),.1);
}
