// Part 1: the opening. One unbroken journey along a Roman wall, then a glimpse of four pieces of evidence, and back to the carved word.
import{common}from'./common.js';
export default k=>{const{S,w,we,hook,vine,coin}=k,{A,RL}=common(k);
S(null,()=>hook({}));
S("a governor's very confused",()=>RL('tablt',2.0,'ember'),.1);
S('do some painless maths',()=>vine({id:'0',y:[[w('do some',-.1),60],[w('do some',2.2),300]],cam:[[.55,.52,1.12],[.60,.44,1.2]]}),.1);
S('meet a persecuting',()=>A('galh','.5,.40,1.05 .5,.36,1.4'),.1);
S('look closely at a coin',()=>coin({id:'0',keys:[[w('look closely',.3),0],[w("that doesn't",.5),1]]}),.1);
S('And by the end',()=>hook({}));
};
