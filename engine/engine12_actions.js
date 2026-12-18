/* ===== engine12_actions.js (2026-12-15): physical actions and turn-taking. Loaded after engine11.
 1. a.do=[[t0,kind,dur]]  kinds: throw (release at 46%), lift, grind, scatter, slam, shove, tear.  CIN.ACT[kind].rel = release fraction.
 2. prop.attach={char(or id: matches actor.id, use when two actors share a char),hand:'N'|'F',t0,t1,dx,dy,rot}  the prop is drawn in the actor's hand while t0<=t<=t1 (any prop type), then reverts to its own x/y keys (e.g. a throw arc).
 3. PAIR moves: confront (point vs defend), grab (hold and shake), shove2 (push, partner staggers).
 4. sc.dialogue=[[t0,t1,'char'],...] (scene-local seconds): speaker's mouth+hand gestures run, listeners look at the speaker.
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),lp=(a,b,k)=>a+(b-a)*k,sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const mix=(p,q,k)=>[lp(p[0],q[0],k),lp(p[1],q[1],k)];
/* ---- 1. actions ---- */
const ACT={
 throw:{rel:.46,f:(u,t)=>{const A=[96,-118],W=[-76,-236],Rl=[236,-104],E=[150,-26];let N,bow,hp='fist';
   if(u<.36){N=mix(A,W,sm(u/.36));bow=-.07*sm(u/.36)}else if(u<.46){N=mix(W,Rl,sm((u-.36)/.1));bow=lp(-.07,.22,sm((u-.36)/.1))}else{N=mix(Rl,E,sm((u-.46)/.54));bow=lp(.22,.06,sm((u-.46)/.54));hp='open'}
   return{N,F:[lp(40,150,sm(u*1.4)),lp(-150,-100,sm(u*1.4))],bow,hp,tilt:u<.46?-.04:.05}}},
 lift:{f:(u,t)=>({N:[96,lp(-130,-252,sm(u*2.2))],F:[84,lp(-130,-250,sm(u*2.2))],bow:-.05*sm(u*2),hp:'grasp',gN:.7,gF:.7,tilt:-.03})},
 grind:{f:(u,t)=>({N:[150+Math.cos(t*7)*14,-72+Math.sin(t*7)*14],F:[138+Math.cos(t*7+1.2)*12,-68+Math.sin(t*7+1.2)*12],bow:.2,hp:'fist'})},
 scatter:{f:(u,t)=>{const v=(u*2)%1;let N,hp;if(v<.4){N=mix([120,-90],[30,-60],sm(v/.4));hp='cup'}else{N=mix([30,-60],[250,-176],sm((v-.4)/.35));hp=v>.6?'open':'cup'}return{N,F:[40,-70],bow:.1+.08*sm(v),hp,tilt:.02}}},
 slam:{rel:.5,f:(u,t)=>{let N,F,bow;if(u<.45){N=mix([100,-120],[96,-254],sm(u/.45));F=mix([90,-120],[84,-252],sm(u/.45));bow=-.08*sm(u/.45)}else{const k=sm((u-.45)/.12);N=mix([96,-254],[190,-60],k);F=mix([84,-252],[176,-56],k);bow=lp(-.08,.2,k)}return{N,F,bow,hp:'fist'}}},
 shove:{f:(u,t)=>{const k=sm(u*2.4)*(1-sm((u-.7)/.3));return{N:mix([70,-80],[214,-132],k),F:mix([60,-80],[204,-130],k),bow:.16*k,hp:'flat'}}},
 tear:{f:(u,t)=>{const k=sm(u*2);return{N:[lp(80,150,k)+Math.sin(t*14)*3,-150],F:[lp(70,10,k)+Math.sin(t*14+1)*3,-152],bow:.1*k,hp:'grasp',tilt:.03*k}}}
};
window.CIN=window.CIN||{};window.CIN.ACT=ACT;
const _a=act;
act=function(R,a,t,sc){R=_a(R,a,t,sc);if(sc.noact||!a.do)return R;
 for(const D of a.do){const [t0,kind,d]=D,K=ACT[kind];if(!K)continue;const tt=t-t0;if(tt<-.3||tt>d+.35)continue;
  const w=Math.min(sm((tt+.3)/.3),sm((d+.35-tt)/.35)),u=cl(tt/d,0,1),r=K.f(u,t);
  const bl=(a,b)=>w>=1?b:a===undefined?b:lp(a,b,w);
  if(r.N){R.armN=r.N;R.armF=r.F||R.armF||[60,-30];R.aw=Math.max(R.aw||0,w);R.noRelax=true;R.faceok=true;R.hpN=r.hp;R.hpF=r.hp;R.hpW=w;if(r.gN!==undefined){R.gripN=r.gN;R.gripF=r.gF}}
  R.bow=(R.bow||0)+(r.bow||0)*w;R.tilt=(R.tilt||0)+(r.tilt||0)*w}
 for(const L of a.link||[])if(L[2]==='confront'&&L[4]==='take'&&t>=L[0]&&t<=L[1]){R.hpN='open';R.hpF='open'}
 return R};
/* ---- 2. hand tracking + attached props ---- */
let LH=[];const _limb=limb;
limb=function(...g){const r=_limb.apply(this,g);LH.push({h:r,M:ctx.getTransform()});return r};
const _as=actorState;actorState=function(a,t,sc){const R=_as(a,t,sc);R.__a=a;R.__sc=sc;R.__t=t;return R};
const _pe=person;
person=function(o,p){LH=[];_pe(o,p);const sc=p.__sc,a=p.__a;if(!sc||!a||LH.length<2)return;const t=p.__t;
 for(const pr of sc.props||[]){const at=pr.attach;if(!at||(at.id!==undefined?at.id!==a.id:at.char!==a.char)||t<at.t0||t>at.t1)continue;
  const hh=at.hand==='F'?LH[0]:LH[LH.length-1],fs=hh.M.a<0?-1:1;
  ctx.save();ctx.setTransform(hh.M);ctx.translate(hh.h[0]+(at.dx||0),hh.h[1]+(at.dy||0));if(fs<0)ctx.scale(-1,1);ctx.rotate((at.rot||0)*(fs<0?-1:1));
  const st=propState(pr,t);window.__ATT=pr;try{drawProp(pr,{x:0,y:0,s:(st.s||1)/(p.s||1),g:st.g,a:st.a===undefined?1:st.a,fire:st.fire,face:fs,mv:st.mv,ph:st.ph},t)}finally{window.__ATT=null;ctx.restore()}}};
const _dp=drawProp;
drawProp=function(p,st,t){if(p.attach&&window.__ATT!==p&&t>=p.attach.t0&&t<=p.attach.t1)return;return _dp(p,st,t)};
/* ---- 3. more two-person moves ---- */
const P=window.CIN.PAIR;
P.confront={D:300,N:r=>r==='take'?[88,-146]:[238,-152],F:r=>r==='take'?[76,-142]:null,hp:'point',hpT:'flat',bow:.07,bowT:-.05};
P.grab={D:232,N:r=>r==='take'?null:[168,-206],hp:'grasp',bow:.06,bowT:-.04,osc:1};
P.shove2={D:270,N:r=>r==='take'?[80,-110]:[216,-132],F:r=>r==='take'?null:[206,-130],hp:'flat',bow:.14,bowT:-.12};
/* ---- 4. dialogue turn-taking ---- */
const _as2=actorState;actorState=function(a,t,sc){if(sc&&sc.dialogue&&!sc._dlg){sc._dlg=1;const ac=sc.actors||[];
  for(const x of ac){const mine=sc.dialogue.filter(d=>d[2]===x.char);if(mine.length)x.talk=(x.talk||[]).concat(mine.map(d=>[sc.n0+d[0],sc.n0+d[1]]));
   const gz=sc.dialogue.filter(d=>d[2]!==x.char&&ac.some(q=>q.char===d[2])).map(d=>[d[0]+.25,d[2]]);if(gz.length&&!x.gaze)x.gaze=[[0,'cam']].concat(gz)}}
 return _as2(a,t,sc)};
window.ENG12={v:'12.0',actions:Object.keys(ACT),pairs:['confront','grab','shove2']};
})();
