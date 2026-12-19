/* ===== engine18_acting2.js (2026-12-18): acting upgrade 2.
 1. touch action:  a.do=[[t0,'touch',dur,{px,py}]]  (world point)  or {who:'charName'|id, part:'head'|'shoulder'|'back', dx,dy}
    The body leans just enough to reach, the near hand lands flat on the target, presses, and lifts. Target is a world point,
    so a lamb / person / altar horn can be touched exactly. Optional hand:'F' for the far arm, bow:0..0.5 for a fixed lean.
 2. viseme lip sync v2: three samples (-40ms, now, +40ms) are blended so the mouth glides between shapes instead of snapping.
 3. speech emphasis: long or stressed words give a small head dip + brow lift; listeners give small "mm-hm" nods (per-actor style).
 4. per-actor style: amplitude, nod rate, blink and sway tempo derived from the actor (stable per actor).
 5. new quiet emotions (emo names): reverence, gratitude, hesitation, compassion, serenity, quietjoy.
 Opt-outs: a.nostyle=1, sc.nostyle=1, a.nolip2=1.
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),lp=(a,b,k)=>a+(b-a)*k,sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
/* ---- 5. quiet emotions ---- */
Object.assign(MOODS,{reverent:{br:.5,bry:-.1,ew:.78,sm:.12},grateful:{br:.5,bry:.3,ew:.9,sm:.6},hesitant:{br:1.1,bry:.2,ew:.95,sm:-.3},compassion:{br:1,bry:.1,ew:.9,sm:.25},serene:{br:.2,bry:0,ew:.82,sm:.35},quietjoy:{br:.2,bry:.2,ew:.92,sm:.65}});
Object.assign(EMO,{reverence:{mood:'reverent',bow:.1,tilt:.03,ly:.8},gratitude:{mood:'grateful',bow:.05,tilt:-.04,ly:-.15},hesitation:{mood:'hesitant',bow:.05,tilt:.06,ly:.4},compassion:{mood:'compassion',bow:.05,tilt:.08,ly:.3},serenity:{mood:'serene',tilt:-.03,ly:.2,breath:.5},quietjoy:{mood:'quietjoy',bow:-.02,tilt:-.04,bounce:.3}});
Object.assign(EMP,{reverence:'awe',gratitude:'tender',hesitation:'worry',compassion:'tender',serenity:'relief',quietjoy:'joy'});
/* ---- 4. per-actor style ---- */
const hs=s=>{let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))|0;return Math.abs(h)};
function style(a){if(a.__sty)return a.__sty;const h=hs((a.id||'')+(a.char||'')+(a.seed||0)),u=n=>((h>>n)&255)/255;
 return a.__sty={amp:.65+.7*u(0),nod:.7+.6*u(4),rate:.8+.5*u(8),hand:u(12)>.5?'N':'F'}}
/* ---- 2. viseme lip sync v2 ---- */
const S={X:[10,1.6],A:[10,1.5],B:[13,4],C:[14,9],D:[16,14],E:[9,9],F:[7,7],G:[13,4],H:[13,8]};
const _tm=talkMouth;
talkMouth=function(T,n){const c=_tm(T,n);if(c==='X'||c==='A')return c;
 const a=_tm(T,n-.04),b=_tm(T,n+.04);if(a===c&&b===c)return c;
 const g=x=>S[x==='X'?'A':x]||S.B;let w=(g(a)[0]+g(c)[0]*2+g(b)[0])/4,h=(g(a)[1]+g(c)[1]*2+g(b)[1])/4;
 if(h<3.2)return 'A';return '~'+c+','+w.toFixed(1)+','+h.toFixed(1)};
const _mo=mouth;
mouth=function(m,smile,laugh){if(typeof m==='string'&&m[0]==='~'){const [c,w,h]=m.slice(1).split(','),b=S[c]||S.B;
  ctx.save();ctx.translate(0,30);ctx.scale(+w/b[0],+h/b[1]);ctx.translate(0,-30);_mo(c,smile,laugh);ctx.restore();return}
 _mo(m,smile,laugh)};
/* ---- 1/3. act wrapper ---- */
function words(n){for(const x of WORDS){if(x[0]<=n&&n<x[1])return x}return null}
const isTalk=(a,n)=>{for(const T of a.talk||[])if(n>=T[0]&&n<=T[1])return true;return false};
function localTarget(R,bow,wx,wy,o){o=o||{};const ow=o.w||1,oh=o.h||1;const fs=R.face>=0?1:-1,bt=Math.abs(R.face),th=bow*1.22,sit=R.sit||0;
 const tx0=-bow*34+bt*6,ty0=-198+sit*108;const px=(wx-R.x)/(fs*R.s*ow)-tx0,py=(wy-R.y)/(R.s*oh)-ty0,c=Math.cos(th),s=Math.sin(th);
 return [c*px+s*py,-s*px+c*py,48*(1-bt*.6)+bt*8]}
const _a=act;
act=function(R,a,t,sc){R=_a(R,a,t,sc);if(sc.noact)return R;const n=sc.n0+t;
 /* touch */
 for(const D of a.do||[]){if(D[1]!=='touch')continue;const [t0,,d,o]=D,tt=t-t0;if(tt<-.45||tt>d+.45)continue;
  const w=Math.min(sm((tt+.45)/.45),sm((d+.45-tt)/.45)),u=cl(tt/d,0,1);let wx=o.px,wy=o.py;
  if(o.who){const q=(sc.actors||[]).find(z=>z.id===o.who||z.char===o.who);if(q){const qx=Array.isArray(q.x)?KF(q.x,t,0):q.x,qy=Array.isArray(q.y)?KF(q.y,t,0):q.y,qs=q.s||1;
    const up={head:318,shoulder:290,back:250}[o.part||'head'];wx=qx+(o.dx||0);wy=qy-up*qs+(o.dy||0)}}
  if(wx===undefined)continue;
  {const sx=R.x,sy=R.y-300*R.s,vx=wx-sx,vy=wy-sy,vl=Math.hypot(vx,vy)||1,sh=Math.min(40*R.s,vl*.4);wx-=vx/vl*sh;wy-=vy/vl*sh}   /* the palm extends past the wrist */
  const press=sm((u-.22)/.18)*(1-sm((u-.82)/.14));wy+=press*5*R.s;
  const co=(a.costume?{...(CAST[a.char]||{}),...a.costume}:(CAST[a.char]||{})),stp=co.stoop||0;const b0=(R.bow||0)+stp;let bow=o.bow!==undefined?o.bow:b0,ok=false;
  if(o.bow===undefined){let best=1e9;for(let b=Math.max(b0,.04);b<=.5;b+=.02){const L=localTarget(R,b,wx,wy,co),dd=Math.hypot(L[0]-L[2],L[1]+130);if(dd<=140){bow=b;ok=true;break}if(dd<best){best=dd;bow=b}}}
  const L=localTarget(R,bow,wx,wy,co);let dx=L[0]-L[2],dy=L[1]+130;const dd=Math.hypot(dx,dy);if(dd>150){dx*=150/dd;dy*=150/dd}
  if(dd>150&&w>.9)window.__TCH={char:a.char,t:+t.toFixed(2),over:+(dd-150).toFixed(1)};
  const tg=[L[2]+dx,-130+dy];window.__TD={wx,wy,bow,L,tg,x:R.x,y:R.y,s:R.s,face:R.face,rb:R.bow,w};const hn=o.hand==='F'?'armF':'armN',hp=o.hand==='F'?'hpF':'hpN';
  R[hn]=tg;if(!R[o.hand==='F'?'armN':'armF'])R[o.hand==='F'?'armN':'armF']=[o.hand==='F'?60:-60,-30];
  R.aw=Math.max(R.aw||0,w);R.noRelax=true;R.faceok=true;R[hp]='flat';R.hpW=Math.max(R.hpW||0,w);
  R.bow=lp(R.bow||0,bow-stp+.03*press,w);R.tilt=(R.tilt||0)+.03*press*w}
 /* style: emphasis + listener nods */
 if(!sc.nostyle&&!a.nostyle&&!a.back&&!a.hold){const st=style(a);
  if(isTalk(a,n)){const wd=words(n);if(wd){const tx=String(wd[3]||''),L=tx.replace(/[^a-z]/gi,'').length,u=(n-wd[0])/Math.max(.1,wd[1]-wd[0]);
    if(L>=6||/[,.!?]$/.test(tx)){const p=Math.sin(Math.PI*cl(u*1.3,0,1));R.bow=(R.bow||0)+.028*st.nod*p;R.bry=(R.bry||0)+.32*p*st.amp}}}
  else{let spk=false;for(const x of sc.actors||[])if(x!==a&&isTalk(x,n))spk=true;
   if(spk&&(R.amp||0)<.05&&!R.sit){const per=2.6/st.rate,ph=((n+st.amp*3)%per)/per;if(ph<.16){const p=Math.sin(Math.PI*ph/.16);R.bow=(R.bow||0)+.03*st.nod*p;R.tilt=(R.tilt||0)+.012*p}}}}
 return R};
/* debug: world positions of the last hands drawn */
let _l=limb;limb=function(...g){const r=_l.apply(this,g);const M=ctx.getTransform(),H=window.__HW=window.__HW||[];window.__LA=[g[1],g[2],g[3],g[4],r[0],r[1]];H.push([M.a*r[0]+M.c*r[1]+M.e,M.b*r[0]+M.d*r[1]+M.f]);if(H.length>40)H.shift();return r};
let _pp=person;person=function(o,p){window.__PP={M:(m=>[m.a,m.b,m.c,m.d,m.e,m.f])(ctx.getTransform()),x:p.x,y:p.y,s:p.s,sit:p.sit,bow:p.bow,breath:p.breath,limp:p.limp,rot:p.rot,face:p.face,amp:p.amp};return _pp.call(this,o,p)};
window.ENG18={v:'18.0',touch:1,visemes2:1,emos:['reverence','gratitude','hesitation','compassion','serenity','quietjoy']};
})();
