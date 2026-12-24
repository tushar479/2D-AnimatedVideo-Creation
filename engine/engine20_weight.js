/* ===== engine20_weight.js (2026-12-24): body weight + walking that reads.
 Automatic (nothing to write):
  - START anticipation: ~.3 s before someone starts walking they rock back, then lean in (the scene is deterministic so we look ahead).
  - STOP settle: when a walk ends the body dips and recovers (knees, a small forward-then-back rock), not an instant freeze.
  - IDLE weight shift: standing people slowly shift weight foot to foot (tilt + tiny sway), each at their own rate. a.still=1 turns it off.
 Per actor:  a.load:'heavy'|'light'|'child'  (also automatic for hold:'jar'|'bowl'... no, only what you set) while walking/standing: knees sag, strain forward/back,
  waddle, shoulders drop; 'child' = leans back, arms cradle.
 a.do:  [t0,'step',dur,{dx}]  a 1-2 step shuffle of dx px (positive = toward facing direction) with real leg cycle and a settle;
        [t0,'strain',dur]  effort (lifting/pushing): knees bend, body shakes slightly, then release;
        [t0,'heave',dur]   lift a heavy thing: crouch, rise, brief tremble.
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const spd=(a,u)=>{const f=v=>Array.isArray(v)?KF(v,u,0):(v===undefined?0:v);return Math.abs(f(a.x)-0)&&0};
const xs=(a,u)=>Array.isArray(a.x)?KF(a.x,u,0):(a.x||0);
const sv=(a,u)=>Math.abs(xs(a,u+.05)-xs(a,u-.05))/.1;
const hs=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
const _a=act;
act=function(R,a,t,sc){R=_a(R,a,t,sc);
 if(sc.noact||a.back)return R;
 const sd=(a.seed||0)*3.1+(a.char?a.char.length:0),fs=R.face>=0?1:-1,s=R.s||1,moving=Array.isArray(a.x);
 let dBow=0,dKn=0,dTilt=0,dX=0,dLy=0;
 if(moving){const v0=sv(a,t),vp=sv(a,t-.4),vn=sv(a,t+.35),tp=sv(a,t-.15);
  const start=cl((vn-v0)/90,0,1)*(v0<60?1:.3);                      // about to start
  if(start>0){dBow+=.055*start;dX-=fs*7*start*(1-start)*2;dKn+=.04*start}
  const stop=cl((vp-v0)/90,0,1)*(1-cl(v0/40,0,1));                   // just stopped
  if(stop>0){const u=cl(1-stop,0,1);dKn+=.1*stop;dBow+=.03*stop;dTilt-=.025*stop;dX+=fs*3*stop}
  const run=cl(v0/260,0,1);if(run>.05){dBow+=.02*run}
 }
 if((R.amp||0)<.08&&!a.still&&!a.hold&&!R.noRelax){const k=.5+hs(sd)*.7,w=Math.sin(t*.55*k+sd);dTilt+=.014*w;dX+=fs*2.2*Math.sin(t*.55*k+sd+1.2);dKn+=.012*Math.max(0,-w)}
 if(a.load){const L=a.load,walk=cl((R.amp||0)/.4,0,1),ph=R.phase||0;
  if(L==='heavy'){dKn+=.1;dBow+=.07*walk+.03;R.ws=(R.ws||0)+2.6*Math.sin(ph)*walk;R.y-=Math.abs(Math.sin(ph))*-3*walk*s;dTilt+=.02*Math.sin(ph)*walk;if(!(R.aw>.05)){R.armN=[62,-92];R.armF=[54,-88];R.aw=Math.max(R.aw||0,.9);R.noRelax=true;R.hpN=R.hpF='grasp';R.hpW=1}}
  else if(L==='child'){dBow-=.07;dKn+=.03;dLy+=.1;if(!(R.aw>.05)){R.armN=[56,-118];R.armF=[44,-104];R.aw=Math.max(R.aw||0,.9);R.noRelax=true;R.hpN=R.hpF='cup';R.hpW=1}}
  else if(L==='light'){dBow+=.02;dKn+=.02}}
 for(const D of a.do||[]){const [t0,k,d]=D,tt=t-t0,o=D[3]||{};if(tt<-.1||tt>(d||1)+.8)continue;
  if(k==='strain'||k==='heave'){const w=Math.min(sm(tt/.35),sm(((d||1)+.6-tt)/.5));const trem=Math.sin(tt*38)*.012*w;
   dKn+=(k==='heave'?.2:.14)*w*(k==='heave'?(1-sm((tt-(d||1)*.45)/(d||1)*.5)*.8):1);dBow+=.12*w;dTilt+=trem;R.ws=(R.ws||0)+Math.sin(tt*30)*1.2*w;if(!(R.aw>.05)){R.armN=[70,-90];R.armF=[62,-86];R.aw=Math.max(R.aw||0,w);R.noRelax=true;R.hpN=R.hpF='grasp';R.hpW=w}}
  if(k==='step'){const dur=d||.9,u=cl(tt/dur,0,1),e=sm(u),dx=(o.dx===undefined?60:o.dx)*e;dX+=fs*dx;const mv=Math.sin(u*Math.PI);R.amp=Math.max(R.amp||0,.55*mv);R.phase=(R.phase||0)+u*Math.PI*3;dKn+=.05*sm((u-.8)/.2)*(1-sm((tt-dur-.2)/.5))}}
 R.bow=(R.bow||0)+dBow;R.kn=(R.kn||0)+dKn;R.tilt=(R.tilt||0)+dTilt;R.x+=dX;R.ly=(R.ly||0)+dLy;
 return R};
window.ENG20={v:'20.0'};
})();
