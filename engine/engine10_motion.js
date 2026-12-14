/* ===== engine10_motion.js (2026-12-13): living bodies, gesture library, speech gestures, two-person moves, crowd group motion, vowel lip sync.
 Narrated scenes (the voice is off-screen): set a.narr=1 on the character the sentence is about, or sc.narrgest=1 (first actor) so their hands follow the narration words.
 Opt-outs: sc.nomotion=1 (whole file), a.nolife (body sway), a.autogest=0 (speech gestures), a.nolip=1 (old mouth).
 Links:  link:[[t0,t1,'handshake'|'holdhands'|'give'|'bless'|'pat'|'bowto'|'pointat',partnerChar,(role)]]  give: role 'give' (default) or 'take'.
 Crowd:  a.grp={k:'wave'|'sway'|'bow'|'lean'|'cheer'|'shudder', t0,t1, x0:originX, v:speed px/s, amp:1, period:2.4}  (beats2.crowdx(grp=...) sets it for everyone)  ===== */
(function(){
const H=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));
/* ---------- 1. gesture library (adds to GEST) ---------- */
Object.assign(GEST,{
 beat1:{hN:'relax',N:[96,-92],gN:.3,bow:.01,osc:t=>[Math.sin(t*5)*5,Math.abs(Math.sin(t*5))*-7]},
 beat2:{hN:'flat',N:[112,-104],F:[84,-86],gN:-.5,bow:.015,osc:t=>[Math.sin(t*4)*6,Math.sin(t*8)*-5]},
 open2:{hN:'open',N:[150,-118],F:[132,-116],gN:-1.5,gF:-1.5,bow:.02,osc:t=>[Math.sin(t*2)*4,Math.sin(t*3)*4]},
 palmsdown:{hN:'flat',N:[148,-96],F:[128,-94],gN:-.8,gF:-.8,bow:.03,osc:t=>[0,Math.sin(t*2.4)*6]},
 cupgive:{hN:'cup',N:[190,-104],F:[172,-100],gN:-1.5,gF:-1.5,bow:.04},
 receive:{hN:'cup',N:[160,-86],F:[146,-82],gN:-1.2,gF:-1.2,bow:.06},
 pray:{hN:'flat',N:[66,-176],F:[58,-178],gN:-.5,gF:-.5,bow:.1,faceok:1},
 think:{hN:'flat',N:[44,-198],gN:-.4,bow:.03,tilt:.06,faceok:1},
 stop:{hN:'open',N:[196,-170],gN:-2,tilt:-.05},
 sweep:{hN:'open',N:[210,-124],gN:-1.5,osc:t=>[Math.sin(t*1.6)*38,Math.sin(t*1.6)*-10]},
 count:{hN:'point',N:[176,-150],gN:1,osc:t=>[0,Math.floor(t*2.2)%2?-14:0]},
 fistup:{hN:'fist',N:[112,-216],gN:1.5,bow:-.02,tilt:-.05},
 welcome:{hN:'open',N:[196,-112],F:[176,-110],gN:-2,gF:-2,tilt:.05,bow:-.01},
 wave:{hN:'open',N:[118,-232],gN:-2,osc:t=>[Math.sin(t*8)*18,0]},
 covermouth:{hN:'flat',N:[30,-188],gN:-1,bow:.04,faceok:1},
 headhold:{hN:'claw',N:[20,-240],F:[8,-236],gN:1,gF:1,bow:.12,faceok:1},
 pointup:{hN:'point',N:[104,-252],gN:2,tilt:-.06},
 pointdown:{hN:'point',N:[130,-8],gN:2,bow:.05},
 oath:{hN:'open',N:[96,-214],gN:-2,tilt:-.03},
 chop:{hN:'flat',N:[168,-136],gN:-.5,osc:t=>[0,Math.abs(Math.sin(t*4))*30-12]},
 present:{hN:'open',N:[206,-92],F:[190,-88],gN:-1.5,gF:-1.5,bow:.02},
 rub:{hN:'flat',N:[74,-128],F:[60,-120],gN:-.3,gF:-.3,bow:.04,osc:t=>[Math.sin(t*6)*8,0]},
 hips:{hN:'fist',N:[46,-96],F:[34,-92],gN:.8,gF:.8,bow:-.02,tilt:-.03}
});
/* ---------- 2. body life: weight shift, breathing, head sway (everyone, always) ---------- */
const _a0=act;
act=function(R,a,t,sc){let a2=a;if(!sc.nomotion&&!a.talk&&!a.link&&!a.grp&&sc.actors&&sc.actors.length>1)a2=Object.assign(Object.create(a),{seed:(a.seed||0)+(sc.actors.indexOf(a)+1)*2.37});   /* desynchronise listeners: each gets its own phase */
 R=_a0(R,a2,t,sc);if(sc.noact||sc.nomotion||a.nolife||a.back)return R;const sd=(a.seed||0)*5.1+(a.x&&a.x.length?1:(a.x||0))*.0013,spk=a._spk;
 const walking=(typeof spdAt==='function')&&spdAt(a,t)>25;if(walking)return R;
 const k=R.sit?.6:1,ph=t*.42+sd;                                   /* slow weight shift: lean one way, hold, lean back */
 const shift=Math.sin(ph)+.35*Math.sin(ph*2.3+1.1);
 R.tilt=(R.tilt||0)+.013*k*shift;R.bow=(R.bow||0)+.006*k*Math.sin(t*.31+sd*1.7)+.004*Math.sin(t*1.7+sd);
 R.turn=(R.turn||0)+.035*Math.sin(t*.5+sd*.6)*k;R.breath=(R.breath||0)+Math.sin(t*1.9+sd)*.7;return R};
/* ---------- 3. speech gestures: hands move with the sentence ---------- */
const POOL_N=['beat1','beat2','open2','palmsdown','count','sweep','cupgive','think','beat1','chest','reach','present','beat2'];
const POOL_P=['welcome','open2','handsup','present','sweep','wave','fistup','pointup'];
const POOL_G=['plead','pray','headhold','palmsdown','beat1','rub','covermouth','open2'];
const POS={joy:1,hope:1,relief:1,awe:1,love:1},NEG={fear:1,grief:1,sad:1,anger:1,shame:1};
const phCache={};
function phrases(u,v){const key=u+'_'+v;if(phCache[key])return phCache[key];const ws=(window.WORDS||[]).filter(w=>w[0]>=u-.06&&w[1]<=v+.12);const P=[];let cur=[];
 for(const w of ws){cur.push(w);if(/[,.;:?!]$/.test(String(w[3]))||cur.length>=6){P.push(cur);cur=[]}}if(cur.length)P.push(cur);
 return phCache[key]=P.map(p=>({s:p[0][0],e:p[p.length-1][1],n:p.length,last:p[p.length-1][3]}))}
const _a1=act;
act=function(R,a,t,sc){R=_a1(R,a,t,sc);if(sc.noact||sc.nomotion||a.autogest===0||a.back||a.hold||(R.aw||0)>.05||R.sit>.5)return R;
 const n=sc.n0+t;let iv=null;for(const x of a.talk||[])if(n>=x[0]&&n<=x[1]){iv=x;break}if(!iv&&(a.narr||sc.narrgest&&sc.actors&&sc.actors[0]===a))iv=[sc.n0,sc.n0+(sc.dur||99)];if(!iv)return R;
 if(typeof spdAt==='function'&&spdAt(a,t)>25)return R;
 const P=phrases(iv[0],iv[1]);let pi=-1;for(let i=0;i<P.length;i++)if(n>=P[i].s-.15&&n<=P[i].e+.5)pi=i;if(pi<0)return R;const ph=P[pi];
 const seed=(a.seed||0)*13.7+iv[0];if(H(seed+pi*3.7)<.22||ph.e-ph.s<.5)return R;                     /* some phrases are spoken with no hands */
 const em=emoState(a,t),nm=em&&em.name,pool=POS[nm]?POOL_P:NEG[nm]?POOL_G:POOL_N;
 let gi=(Math.floor(H(seed+pi*1.9)*pool.length)+pi)%pool.length,prev=(Math.floor(H(seed+(pi-1)*1.9)*pool.length)+pi-1)%pool.length;if(pool[gi]===pool[prev])gi=(gi+1)%pool.length;
 const nameG=/\?$/.test(ph.last)?'open2':pool[gi],ts=ph.s-sc.n0+.05,dur=cl(ph.e-ph.s+.1,.8,2.6);
 applyGest(R,{gest:[[ts,nameG,dur]]},t);return R};
/* ---------- 4. two-person moves ---------- */
const PAIR={
 handshake:{D:236,N:()=>[116,-100],hp:'grasp',bow:.03},
 holdhands:{D:216,N:()=>[104,-102],F:()=>[104,-94],hp:'grasp',bow:.03},
 give:{D:262,N:r=>r==='take'?[120,-100]:[148,-112],F:r=>r==='take'?[106,-96]:[132,-108],hp:'cup',bow:.04,bowT:.06},
 bless:{D:176,N:r=>r==='take'?null:[158,-300],hp:'flat',bow:.03,bowT:.28,lyT:.3},
 pat:{D:190,N:r=>r==='take'?null:[150,-218],hp:'flat',bow:.03,osc:1},
 bowto:{D:310,N:()=>null,hp:'flat',bow:.3,ly:.35},
 pointat:{D:0,N:r=>r==='take'?null:[236,-130],hp:'point',bow:0}};
window.CIN=window.CIN||{};window.CIN.PAIR=PAIR;
const _a2=act;
act=function(R,a,t,sc){R=_a2(R,a,t,sc);if(sc.noact||sc.nomotion||!a.link)return R;
 for(const L of a.link){const K=PAIR[L[2]];if(!K||t<L[0]-.45||t>L[1]+.45)continue;
  const b=(sc.actors||[]).find(q=>q.char===L[3]&&q!==a);if(!b)continue;const w=Math.min(ease((t-L[0]+.45)/.45),ease((L[1]+.45-t)/.45));if(w<=0)continue;
  const bx=KF(b.x,t),dir=Math.sign(bx-R.x)||1,dist=Math.abs(bx-R.x),D=K.D*R.s,role=L[4]||'give',N=K.N(role),F=K.F?K.F(role):null;
  R.face=R.face+(dir-R.face)*w;if(K.D){const mv=(dist-D)*.5*w;R.x+=dir*mv}
  let o=[0,0];if(K.osc&&role!=='take')o=[0,Math.sin(t*7)*5];
  if(N){R.armN=[N[0]+o[0],N[1]+o[1]];R.armF=F?[F[0],F[1]]:R.armF||[60,-30];if(!F&&L[2]!=='pointat'&&L[2]!=='handshake')R.armF=R.armF;R.aw=Math.max(R.aw||0,w);R.noRelax=true;R.faceok=true;R.hpN=K.hp;if(F)R.hpF=K.hp;R.hpW=w}
  const isT=role==='take';R.bow=(R.bow||0)+((isT&&K.bowT!==undefined?K.bowT:K.bow)||0)*w;if(isT&&K.lyT)R.ly=(R.ly||0)+K.lyT*w;if(K.ly)R.ly=(R.ly||0)+K.ly*w}
 return R};
/* ---------- 5. crowd group motion ---------- */
const pulse=(u,wd)=>u<0||u>wd?0:Math.exp(-Math.pow((u-wd/2)/(wd/3.2),2));
const _a3=act;
act=function(R,a,t,sc){R=_a3(R,a,t,sc);const g=a.grp;if(!g||sc.noact||sc.nomotion)return R;const t0=g.t0||0,t1=g.t1===undefined?999:g.t1;if(t<t0-.2||t>t1+1.2)return R;
 const amp=(g.amp===undefined?1:g.amp)*Math.min(ease((t-t0+.2)/.4),ease((t1+1.2-t)/.8)),d=Math.abs((g.x0===undefined?960:g.x0)-R.x)/(g.v||500),u=t-t0-d,pd=g.period||2.4;
 switch(g.k){
  case 'wave':{const p=pulse(u%pd,.9)*amp;if(p>.05){R.armN=[112,-236];R.armF=[96,-238];R.aw=Math.max(R.aw||0,p);R.hpN='open';R.hpF='open';R.hpW=p;R.noRelax=true;R.tilt=(R.tilt||0)-.06*p}break}
  case 'sway':R.tilt=(R.tilt||0)+.07*amp*Math.sin((t-t0)*2*Math.PI/pd+R.x/230);R.bow=(R.bow||0)+.015*amp;break;
  case 'bow':{const p=pulse(u,1.6)*amp;R.bow=(R.bow||0)+.34*p;R.ly=(R.ly||0)+.3*p;break}
  case 'lean':{const dr=Math.sign((g.x0===undefined?960:g.x0)-R.x)||1;R.tilt=(R.tilt||0)+.06*amp*dr*R.face;R.bow=(R.bow||0)+.03*amp;break}
  case 'cheer':{const b=Math.abs(Math.sin((t-t0)*5.5+H(R.x)*6))*amp;R.y-=b*16*R.s;R.armN=[112,-238];R.armF=[100,-240];R.aw=Math.max(R.aw||0,amp);R.hpN='open';R.hpF='open';R.hpW=amp;R.noRelax=true;R.tilt=(R.tilt||0)-.05*amp;R.breath=(R.breath||0)+b*2;break}
  case 'shudder':{const p=pulse(u,1.4)*amp;R.shake=(R.shake||0)+3*p*Math.sin(t*38+R.x);R.bow=(R.bow||0)-.04*p;break}}
 return R};
/* ---------- 6. vowel lip sync (replaces talkMouth) ---------- */
const VOW={a:'D',e:'C',i:'C',o:'E',u:'F',y:'B'},CON={m:'A',b:'A',p:'A',f:'G',v:'G',l:'H',t:'H',d:'H',n:'H',w:'F',q:'F'};
function visemes(word){const s=String(word).toLowerCase().replace(/[^a-z]/g,'');const out=[];let i=0;
 while(i<s.length){const d=s.substr(i,2);let v,wt;
  if(d==='th'){v='H';wt=.5;i+=2}else if(d==='oo'||d==='ou'||d==='ew'){v='F';wt=1.4;i+=2}else if(d==='ee'||d==='ea'||d==='ie'){v='C';wt=1.2;i+=2}else if(d==='ai'||d==='ay'||d==='au'||d==='aw'){v='D';wt=1.3;i+=2}else if(d==='oa'||d==='ow'||d==='oi'){v='E';wt=1.3;i+=2}
  else if(d==='sh'||d==='ch'||d==='ph'){v=d==='ph'?'G':'B';wt=.6;i+=2}
  else{const c=s[i];if(VOW[c]){v=VOW[c];wt=1;if(c==='e'&&i===s.length-1&&s.length>2){i++;continue}}else{v=CON[c]||'B';wt=.5}i++}
  if(out.length&&out[out.length-1][0]===v&&(v==='H'||v==='B'))continue;out.push([v,wt])}
 return out.length?out:[['B',1]]}
const vzCache=new Map();
const _tm=talkMouth;
talkMouth=function(T,n){let on=false;for(const [x,y] of T)if(n>=x&&n<=y)on=true;if(!on)return 'X';
 let w=null;for(const x of WORDS){if(x[0]<=n&&n<x[1]){w=x;break}}if(!w)return 'X';
 let vz=vzCache.get(w);if(!vz){const v=visemes(w[3]);const tot=v.reduce((s,q)=>s+q[1],0);let c=0;vz=v.map(q=>{const a=c/tot;c+=q[1];return [a,c/tot,q[0]]});vzCache.set(w,vz)}
 const len=w[1]-w[0],u=(n-w[0])/len;if(u>.9)return 'A';                      /* lips close briefly between words */
 const uu=u/.9;for(const q of vz)if(uu>=q[0]&&uu<q[1])return q[2];return 'A'};
window.ENG10={v:'10.0',visemes,pairs:Object.keys(PAIR),grp:['wave','sway','bow','lean','cheer','shudder']};
})();
