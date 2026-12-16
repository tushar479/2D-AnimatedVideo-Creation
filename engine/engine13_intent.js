/* ===== engine13_intent.js (2026-12-16): intent and weight. Loaded after engine12.
 1. Walking with intent: while an actor walks, body/head/bounce follow `a.intent` or the current emotion (anger, fear, worry, grief, weary, shame, joy, resolve, awe, hope, sneak, proud).  Opt-out: a.nointent=1.
 2. Eye contact: scenes with 2+ principals (non-extras) get automatic gaze at the nearest principal with natural glance-aways (down for shame/grief/fear, away for fear/anger, up for awe).  Opt-out: sc.noeyes=1 or a.noeyes=1; authored a.gaze/a.look always wins.
 3. Full-body weight: a.weight=[[t,kind,dur]] kinds: recoil, surge, sag, rise, bounce, brace, stagger, collapse, impact.  Big emotion keys (k>=.85: shock, fear, anger, grief, shame, awe, relief, joy) trigger the matching one automatically (a.noweight2=1 to skip); a white flash >=.4 makes everyone recoil.
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)},lp=(a,b,k)=>a+(b-a)*k;
const hs=x=>{x=Math.sin(x*127.1+311.7)*43758.5453;return x-Math.floor(x)};
/* ---- 1. walk intent ---- */
const STY={
 anger:{bow:.09,tilt:-.025,look:.5,ly:-.05,bob:3.5,fist:1},rage:'anger',
 fear:{bow:.1,ly:.1,scan:.55,bob:1,hands:[[52,-132],[44,-128]]},worry:{bow:.06,ly:.08,scan:.3,bob:.5,hands:[[56,-120],[50,-116]]},sneak:{bow:.12,kn:.12,scan:.5,bob:0},
 grief:{bow:.15,ly:.75,bob:0,tilt:.02},weary:'grief',shame:{bow:.12,ly:.7,bob:0},sad:'grief',
 joy:{bow:-.02,ly:-.18,bob:7,sway:.035},love:{ly:-.1,bob:3,sway:.02},
 resolve:{bow:.015,ly:-.12,look:.3,bob:2,fist:1},determined:'resolve',proud:{bow:-.04,ly:-.2,bob:2.5},
 awe:{bow:-.025,ly:-.35,look:.2,bob:1},hope:{ly:-.14,bob:2},plead:{bow:.05,ly:-.2,bob:.5}};
const sty=n=>{let s=STY[n];if(typeof s==='string')s=STY[s];return s||null};
const _a=act;
act=function(R,a,t,sc){R=_a(R,a,t,sc);
 if(!sc.noact&&!a.nointent&&!a.back&&(R.amp||0)>.1){const em=emoState(a,t),S=sty(a.intent||(em&&em.name));
  if(S){const w=cl(((R.amp||0)-.08)/.35,0,1)*(a.intent?1:(em?cl(em.k===undefined?1:em.k,0,1):.5)),fs=R.face>=0?1:-1,sd=(a.seed||0)*3.1;
   R.bow=(R.bow||0)+(S.bow||0)*w*1.7;R.tilt=(R.tilt||0)+((S.tilt||0)*1.5+(S.sway?S.sway*1.5*Math.sin(R.phase*.5+sd):0))*w;R.ly=(R.ly||0)+(S.ly||0)*w*1.3;
   if(S.hands&&!(R.aw>.05)){R.armN=S.hands[0];R.armF=S.hands[1];R.aw=Math.max(R.aw||0,.85*w);R.noRelax=true;R.hpN=R.hpF=S.hp||'grasp';R.hpW=w}
   else if(S.fist&&!(R.aw>.05)){R.hpN=R.hpF='fist';R.hpW=w}
   if(S.look)R.look=(R.look||0)+S.look*w*(hs(sd)>.5?1:.85);
   if(S.scan){R.look=(R.look||0)+S.scan*w*Math.sin(t*2.6+sd);R.turn=(R.turn||0)+.1*S.scan*w*Math.sin(t*2.6+sd)}
   if(S.bob)R.y-=Math.abs(Math.sin(R.phase))*S.bob*1.5*w*(R.s||1);
   if(S.kn)R.kn=(R.kn||0)+S.kn*w}}
 return weightA(R,a,t,sc)};
/* ---- 3. weight ---- */
const AUTO={shock:'recoil',fear:'recoil',anger:'surge',rage:'surge',grief:'sag',shame:'sag',weary:'sag',awe:'rise',relief:'rise',joy:'bounce',love:'rise',hope:'rise'};
const env=(u,a)=>u<a?u/a:Math.exp(-(u-a)*3.2);
const WK={recoil:{d:.9,f:u=>{const e=env(u,.12);return{bow:-.2*e,tilt:-.1*e,dx:-30*e,kn:.08*e}}},
 surge:{d:1.0,f:u=>{const a=sm(u/.18)*(1-sm((u-.5)/.5)*.6);return{bow:.17*a,kn:.14*(1-sm(u/.15))+.05*a,dx:16*a,tilt:-.03*a}}},
 sag:{d:1.6,f:u=>{const a=sm(u/.5)*(1-.35*sm((u-.5)/.5));return{bow:.16*a,tilt:.05*a,kn:.12*a}}},
 rise:{d:1.2,f:u=>{const a=sm(u/.3)*(1-.5*sm((u-.4)/.6));return{bow:-.06*a,tilt:-.02*a}}},
 bounce:{d:1.1,f:u=>{const a=Math.max(0,Math.sin(u*Math.PI*3))*(1-u);return{kn:.08*a,bow:-.02*a}}},
 brace:{d:1.2,f:u=>{const a=sm(u/.2)*(1-.5*sm((u-.5)/.5));return{kn:.16*a,bow:.1*a,tilt:.02*a}}},
 stagger:{d:1.3,f:u=>{const a=(1-u)*(1-u);return{dx:-34*Math.sin(u*Math.PI*.9)*(1-u*.4),tilt:-.1*Math.sin(u*Math.PI*2)*a,bow:-.05*a,kn:.06*Math.max(0,Math.sin(u*Math.PI*4))*a}}},
 collapse:{d:1.5,f:u=>{const a=sm(u/.8);return{bow:.42*a,kn:.32*a,tilt:.07*a}}},
 impact:{d:.7,f:u=>{const e=env(u,.06);return{kn:.2*e,bow:.1*e,tilt:.03*Math.sin(u*40)*e}}}};
window.CIN.WK=WK;
function events(a,sc){if(a._wev)return a._wev;const L=[];for(const w of a.weight||[])L.push(w.slice());
 if(!a.noweight2&&!a.nolife){let pv=null;for(const e of a.emo||[]){const k=e[2]===undefined?1:e[2],n=e[1];if(k>=.85&&AUTO[n]&&n!==pv&&e[0]>.6)L.push([e[0]+.05,AUTO[n],WK[AUTO[n]].d]);pv=n}}
 if(sc.flash){let i=0;const idx=(sc.actors||[]).indexOf(a);for(let j=1;j<sc.flash.length;j++)if(sc.flash[j][1]>=.4&&sc.flash[j][0]>0&&sc.flash[j][1]>=sc.flash[j-1][1])L.push([sc.flash[j][0]+.03*idx+hs((a.seed||0)*5+idx)*.12,'recoil',.9])}
 return a._wev=L}
function weightA(R,a,t,sc){if(sc.noact||a.back||a.nolife)return R;const fs=R.face>=0?1:-1;if(R.bow>.26)R.bow=.26;
 for(const [t0,kind,d0] of events(a,sc)){const K=WK[kind];if(!K)continue;const d=d0||K.d,u=(t-t0)/d;if(u<0||u>1)continue;const r=K.f(u);
  R.bow=(R.bow||0)+(r.bow||0);R.tilt=(R.tilt||0)+(r.tilt||0);R.kn=(R.kn||0)+(r.kn||0);if(r.dx)R.x+=fs*r.dx}
 if(R.bow>.34)R.bow=.34;return R}
/* ---- 2. eye contact ---- */
const AWAYN={shame:'down',grief:'down',weary:'down',sad:'down',fear:'away',worry:'away',anger:'cam',awe:'up',hope:'up'};
const AVOID={shame:.5,grief:.45,fear:.4,worry:.3,weary:.3,sad:.4,anger:.06,love:.1,resolve:.12,plead:.12,awe:.2};
const _as=actorState,IMAP={sneak:'worry',proud:'resolve',determined:'resolve',rage:'anger',sad:'grief'};
actorState=function(a,t,sc){if(a&&a.intent&&!a.emo)a.emo=[[0,IMAP[a.intent]||a.intent,.85]];if(sc&&!sc._eyes){sc._eyes=1;if(!sc.noeyes&&!sc.card){const pr=(sc.actors||[]).filter(x=>x&&!/^xa\d/.test(x.char||'')&&!x.grp&&!x.back&&!x.exit);
   if(pr.length>=2)for(const x of pr){if(x.gaze&&x.gaze.length||x.look!==undefined||x.noeyes)continue;
    let near=null,nd=1e9;for(const b of pr){if(b===x)continue;const d=Math.abs(KF(b.x,0)-KF(x.x,0));if(d<nd){nd=d;near=b}}if(!near)continue;
    const dur=sc.dur||8,K=[[0,near.char]];let u=.4+hs((x.seed||0)*7)*.8,i=0;
    while(u<dur-.5){const em=emoState(x,u),n=em&&em.name,av=AVOID[n]===undefined?.28:AVOID[n];i++;
     if(hs((x.seed||0)*9+i*2.3)<av){const aw=AWAYN[n]||(hs(i+x.seed)>.5?'down':'away'),l=.5+hs(i*1.7+(x.seed||0))*.8;K.push([+u.toFixed(2),aw]);u+=l;K.push([+u.toFixed(2),near.char])}
     u+=1.5+hs(i*3.1+(x.seed||0)*2)*1.8}
    x.gaze=K}}}
 return _as(a,t,sc)};
window.ENG13={v:'13.0',walk:Object.keys(STY),weight:Object.keys(WK)};
})();
