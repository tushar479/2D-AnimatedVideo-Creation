/* ===== engine23_bible.js (2026-12-26): Bible-story actions, effects, face, props.  a.do kinds (t0 scene-local, dur, opts):
 BIBLE  slaughter {who}        raise a knife, bring it down (no gore: the animal prop is the author's)    lightfire   kneel, strike, a fire grows and STAYS
        shofar                 horn to the lips, head back, sound rings        play {item:'harp'|'timbrel'}   strum / shake, notes float up
        write                  stylus scratches a clay tablet                  eat / drink {item}   hand to mouth, chewing / head back
        washfeet {who}         kneel at the feet, pour + rub, water drops      breakbread   pull the loaf apart, crumbs, two halves held out
 EFFECT heal                   golden burst; spots (a.spots) fade away         bleed {part:'head'|'arm'}   trickle      sweat   drops on the brow
        shiver                 hugs self, trembles, cold breath                 breath   cold breath puffs
 FACE   laugh   nod {n}   headshake {n}
 PROPS  {t:'flybird',path:[[t,x,y],..],white:1}  flapping bird along a path     {t:'sparks',x,y,s}  {t:'smoke',x,y,s}  rising particles
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const hs=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
const val=(v,t,d)=>v===undefined?d:KF(v,t,0);
const K23=new Set(['slaughter','lightfire','shofar','play','write','eat','drink','washfeet','breakbread','heal','bleed','sweat','shiver','breath','laugh','nod','headshake']);
const find=(sc,who)=>(sc.actors||[]).find(z=>z.id===who||z.char===who);
const win=(tt,d,a,b)=>Math.min(sm((tt+a)/a),sm((d+b-tt)/b));
const lerp2=(A,B,k)=>[A[0]+(B[0]-A[0])*k,A[1]+(B[1]-A[1])*k];
const _a=act;
act=function(R,a,t,sc){
 if(sc.noact||a.back)return _a(R,a,t,sc);
 const mine=(a.do||[]).filter(D=>K23.has(D[1]));
 if(!mine.length&&a.__e23===undefined)return _a(R,a,t,sc);
 a.__e23=1;
 if(a.__s0===undefined)a.__s0=a.spots===undefined?null:a.spots;
 let a2=a;
 if(mine.length){const Dl=(a.do||[]).filter(D=>!K23.has(D[1]));a2=Object.create(a);a2.do=Dl;
  for(const D of mine){const [t0,k,d0]=D,d=d0||1,o=D[3]||{},tt=t-t0;if(tt<-.8||tt>d+.9)continue;
   if(k==='washfeet'){const q=o.who&&find(sc,o.who);if(q){const qs=val(q.s,t,1),qf=Math.sign(val(q.face,t,1)||1);Dl.push([t0,'touch',d,{px:val(q.x,t,0)+qf*qs*52,py:val(q.y,t,0)-14*qs,hand:'N'}])}}}
  // heal: fade the spots
  const H=mine.filter(D=>D[1]==='heal').sort((p,q)=>p[0]-q[0]);
  if(H.length&&a.__s0!==null){let sp=val(a.__s0,t,0);for(const D of H){const tt=t-D[0],d=D[2]||1.5;if(tt>0)sp*=1-sm((tt-.2)/Math.max(.3,d-.2))}a2.spots=sp}}
 // washfeet approach
 let appr=0;const px=val(a.x,t,0);
 for(const D of mine){if(D[1]!=='washfeet')continue;const [t0,,d0]=D,d=d0||1,o=D[3]||{},tt=t-t0,q=o.who&&find(sc,o.who);if(!q||tt<-.8||tt>d+.9)continue;const dx=val(q.x,t,0)-px,so=150*val(a.s,t,1),sh=cl(Math.abs(dx)-so,0,300)*win(tt,d,.7,.5);appr+=Math.sign(dx)*sh}
 if(appr)R.x+=appr;
 R=_a(R,a2,t,sc);
 const s=R.s||1,E=R.__e22||(R.__e22={});let hold=undefined,holdSet=false;
 const arms=(N,F,w,hp)=>{const pN=R.armN||[60,-30],pF=R.armF||[50,-30];R.armN=lerp2(pN,N,cl(w,0,1));R.armF=lerp2(pF,F||N,cl(w,0,1));R.aw=Math.max(R.aw||0,w);R.noRelax=true;if(hp){R.hpN=R.hpF=hp;R.hpW=Math.max(R.hpW||0,w)}};
 const setHold=h=>{hold=h;holdSet=true};
 for(const D of mine){const [t0,k,d0]=D,d=d0||1,o=D[3]||{},tt=t-t0;
  if(k==='lightfire'&&tt>d*.5){E.fire=sm((tt-d*.5)/1.2)}  // persists
  if(tt<-.4||tt>d+.5)continue;const w=win(tt,d,.3,.3),u=cl(tt/d,0,1);
  switch(k){
  case 'slaughter':{setHold('knife');const up=sm(u/.45)*(1-sm((u-.5)/.12)),dn=sm((u-.5)/.14)*(1-sm((u-.85)/.15));arms([60+dn*54,-236+dn*176],[40,-80],Math.max(w,up),'grasp');R.bow=(R.bow||0)+.1*up+.16*dn;R.kn=Math.max(R.kn||0,.12*dn);break}
  case 'lightfire':{const f=win(tt,d,.4,.3);R.bow=(R.bow||0)+.45*f;R.kn=Math.max(R.kn||0,.5*f);const sw=Math.sin(t*14)*10;arms([96+sw,-14+Math.abs(sw)],[70-sw,-18],f,'grasp');E.spark=f;break}
  case 'shofar':{setHold('shofar');arms([44,-208],[30,-100],w,'grasp');R.tilt=(R.tilt||0)-.1*w;R.bow=(R.bow||0)-.04*w;E.sound=w;break}
  case 'play':{const it=o.item||'harp';setHold(it);const p1=Math.sin(t*(it==='timbrel'?16:9)),p2=Math.sin(t*9+2);
   if(it==='timbrel')arms([84,-150+p1*30],[60,-60],w,'open');else arms([74,-112+p1*10],[64,-100+p2*10],w,'grasp');E.notes=w;R.tilt=(R.tilt||0)+.03*Math.sin(t*3)*w;break}
  case 'write':{setHold('pen');R.bow=(R.bow||0)+.1*w;R.look=(R.look||0)+.3*w;arms([84+Math.sin(t*7)*10,-100+Math.sin(t*5.3)*7],[58,-88],w,'pinch');break}
  case 'eat':case 'drink':{const it=o.item||(k==='eat'?'bread':'cup');setHold(it);const c=(tt%1.4)/1.4,up=sm(c/.35)*(1-sm((c-.62)/.25));arms(lerp2([76,-110],[40,-206],up),[44,-70],w,'grasp');if(k==='drink')R.tilt=(R.tilt||0)-.1*up*w;else R.shake=(R.shake||0)+Math.sin(t*20)*1.4*up*w;break}
  case 'washfeet':{const f=win(tt,d,.5,.4);R.bow=(R.bow||0)+.5*f;R.kn=Math.max(R.kn||0,.8*f);R.sit=Math.max(R.sit||0,0);E.water=f;break}
  case 'breakbread':{const pre=u<.4?'bread':'bread2';setHold(pre);const pull=sm((u-.38)/.2);arms([66+pull*34,-112],[46-pull*12,-110],w,'grasp');if(u>.38&&u<.8)E.crumbs=(u-.38)/.4;break}
  case 'heal':{E.glow=Math.max(E.glow||0,win(tt,d,.4,.8));R.tilt=(R.tilt||0)-.04*w;break}
  case 'bleed':{E.bleed=w;E.bleedPart=o.part||'head';break}
  case 'sweat':{E.sweat=w;R.breath=(R.breath||0)+Math.sin(t*5)*2*w;break}
  case 'shiver':{arms([38,-106],[30,-98],w,'grasp');R.ws=(R.ws||0)+Math.sin(t*38)*2*w;R.bow=(R.bow||0)+.05*w;R.tilt=(R.tilt||0)+Math.sin(t*33)*.012*w;E.cold=w;break}
  case 'breath':{E.cold=w;break}
  case 'laugh':{R.laugh=t*23*w;R.shake=(R.shake||0)+Math.sin(t*27)*6*w;R.tilt=(R.tilt||0)-.07*w;R.bow=(R.bow||0)+.02*Math.sin(t*14)*w;R.smile=Math.max(R.smile||0,w);break}
  case 'nod':{const n=o.n||2;R.bow=(R.bow||0)+.045*Math.sin(Math.min(tt,n*.5)/.5*Math.PI*2)*w;break}
  case 'headshake':{const n=o.n||3;R.look=(R.look||0)+.8*Math.sin(Math.min(tt,n*.5)/.5*Math.PI*2)*w;break}
  }}
 if(holdSet){R.hold=hold;a.hold=hold}
 return R};
/* ----- overlays ----- */
const ST=(c,w)=>{ctx.strokeStyle=c;ctx.lineWidth=w};
const _pp=person;
person=function(o,p){_pp.call(this,o,p);const E=p.__e22;if(!E||!(E.fire||E.spark||E.sound||E.notes||E.water||E.crumbs||E.bleed||E.sweat||E.cold||E.glow))return;
 const M0=ctx.getTransform();
 const fs=p.face>=0?1:-1,bt=Math.abs(p.face),bow=(p.bow||0)+(o.stoop||0),sit=p.sit||0,hsz=o.head||1,t=p.ct||0;
 ctx.save();ctx.translate(p.x,p.y);ctx.scale(p.s*fs,p.s);if(p.rot)ctx.rotate(p.rot);ctx.scale(o.w||1,o.h||1);
 const upper=fn=>{ctx.save();ctx.translate(-bow*34+bt*6,-198+sit*108+(p.breath||0)*2);ctx.rotate(bow*1.22);fn();ctx.restore()};
 const head=fn=>upper(()=>{ctx.translate((p.look||0)*4+bt*7,-212-(hsz-1)*50);ctx.rotate((p.tilt||0)-bow*.25);ctx.scale(hsz,hsz);fn()});
 const ar=p.armN||[60,-30];
 const flame=(x,y,k)=>{const fl=1+.1*Math.sin(t*17);ctx.save();ctx.translate(x,y);ctx.scale(k,k);ctx.fillStyle='#7a5a32';ctx.strokeStyle=OUT;ctx.lineWidth=3;for(const a of [-.5,.5]){ctx.save();ctx.rotate(a);ctx.beginPath();ctx.roundRect(-34,-8,68,14,6);ctx.fill();ctx.stroke();ctx.restore()}
  const g=ctx.createRadialGradient(0,-40,4,0,-40,70*fl);g.addColorStop(0,'rgba(255,245,170,.95)');g.addColorStop(.45,'rgba(255,160,40,.85)');g.addColorStop(1,'rgba(255,90,10,0)');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(-34,0);ctx.quadraticCurveTo(-40,-60*fl,0,-110*fl);ctx.quadraticCurveTo(40,-60*fl,34,0);ctx.closePath();ctx.fill();ctx.restore()};
 if(E.fire>.02)flame(150,-6,E.fire*1.1);
 if(E.spark>.1)upper(()=>{ctx.fillStyle='rgba(255,220,120,.9)';for(let i=0;i<5;i++){const u=((t*3+i/5)%1);ctx.beginPath();ctx.arc(ar[0]+Math.sin(i*2.3)*12,ar[1]+u*(196-ar[1])*.9,2.6*(1-u)+1,0,7);ctx.fill()}});
 if(E.sound>.05)upper(()=>{const bx=ar[0]+96,by=ar[1]+40;ST('rgba(255,255,255,.85)',3.5);for(let i=0;i<3;i++){const u=((t*1.6+i/3)%1);ctx.globalAlpha=(1-u)*E.sound;ctx.beginPath();ctx.arc(bx,by,18+u*80,-.7,.7);ctx.stroke()}ctx.globalAlpha=1});
 if(E.notes>.05)upper(()=>{ctx.fillStyle='rgba(120,70,30,.9)';for(let i=0;i<3;i++){const u=((t*.7+i/3)%1);ctx.globalAlpha=Math.sin(u*Math.PI)*E.notes;ctx.font=`bold ${34+i*6}px serif`;ctx.fillText(i%2?'\u266B':'\u266A',ar[0]+20+Math.sin(u*5+i)*28,ar[1]-30-u*150)}ctx.globalAlpha=1});
 if(E.water>.05)upper(()=>{ST('rgba(150,205,245,.9)',4);ctx.fillStyle='rgba(170,215,250,.9)';for(let i=0;i<5;i++){const u=((t*2.2+i/5)%1);ctx.beginPath();ctx.ellipse(ar[0]+Math.sin(i*2.1)*8,ar[1]+14+u*(196-ar[1]-14),3,6,0,0,7);ctx.fill()}});
 if(E.crumbs>0)upper(()=>{ctx.fillStyle='#c89a52';for(let i=0;i<9;i++){const u=cl(E.crumbs+i*.02,0,1);ctx.beginPath();ctx.arc(70+Math.sin(i*5.1)*30*u,-110+u*u*260*(.5+hs(i)),3,0,7);ctx.fill()}});
 if(E.bleed>.05)(E.bleedPart==='arm'?upper:head)(()=>{ST('rgba(170,20,20,.95)',4);ctx.fillStyle='rgba(170,20,20,.95)';const x0=E.bleedPart==='arm'?ar[0]+4:30,y0=E.bleedPart==='arm'?ar[1]+10:-70,L=(E.bleedPart==='arm'?120:60)*E.bleed;ctx.beginPath();ctx.moveTo(x0,y0);ctx.quadraticCurveTo(x0+4,y0+L*.5,x0+1,y0+L);ctx.stroke();ctx.beginPath();ctx.arc(x0+1,y0+L+4,4,0,7);ctx.fill()});
 if(E.sweat>.05)head(()=>{ctx.fillStyle='rgba(190,230,250,.95)';ctx.strokeStyle='rgba(80,130,170,.8)';ctx.lineWidth=1.4;for(let i=0;i<3;i++){const u=((t*.9+i/3)%1);const x=-30+i*28,y=-62+u*70;ctx.beginPath();ctx.ellipse(x,y,4,7,0,0,7);ctx.fill();ctx.stroke()}});
 if(E.cold>.05)head(()=>{for(let i=0;i<3;i++){const u=((t*.8+i/3)%1);ctx.globalAlpha=(1-u)*E.cold*.8;ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(60+u*70,30-u*26,8+u*20,0,7);ctx.fill()}ctx.globalAlpha=1});
 if(E.glow>.05){const gg=E.glow;ctx.save();ctx.translate(0,-250);const g=ctx.createRadialGradient(0,0,20,0,0,300);g.addColorStop(0,`rgba(255,240,170,${.5*gg})`);g.addColorStop(1,'rgba(255,230,140,0)');ctx.fillStyle=g;ctx.fillRect(-300,-300,600,600);ctx.fillStyle=`rgba(255,246,190,${.95*gg})`;for(let i=0;i<12;i++){const u=((t*.5+i/12)%1);ctx.beginPath();ctx.arc(Math.sin(i*2.7)*120,150-u*400,3.4*(1-u)+1.2,0,7);ctx.fill()}ctx.restore()}
 ctx.restore()};
/* ----- props: flybird, sparks, smoke ----- */
const PR={
 flybird(x,y,s,st,t,p){const P=p.path||[[0,0,0]];let i=0;while(i<P.length-2&&t>P[i+1][0])i++;const A=P[i],B=P[Math.min(i+1,P.length-1)],u=B[0]>A[0]?cl((t-A[0])/(B[0]-A[0]),0,1):0;
  const px=A[1]+(B[1]-A[1])*u,py=A[2]+(B[2]-A[2])*u-Math.sin(u*Math.PI)*(p.arc||0),dir=B[1]>=A[1]?1:-1,fl=Math.sin(t*(p.flap||13));
  ctx.save();ctx.translate(px,py);ctx.scale(s*dir,s);ctx.rotate(-Math.atan2(A[2]-B[2],Math.abs(B[1]-A[1])+1)*.5*0+(-.12*(B[2]-A[2]>0?-1:1)));
  const body=p.white===0?'#6a5a4a':'#fbfbf8',wing=p.white===0?'#8a7a6a':'#ffffff';ctx.fillStyle=body;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,0,34,15,0,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.ellipse(32,-8,11,10,0,0,7);ctx.fill();ctx.stroke();
  ctx.fillStyle='#e8a43a';ctx.beginPath();ctx.moveTo(41,-8);ctx.lineTo(54,-5);ctx.lineTo(41,-3);ctx.closePath();ctx.fill();ctx.fillStyle='#222';ctx.beginPath();ctx.arc(34,-10,2,0,7);ctx.fill();
  ctx.fillStyle=body;ctx.beginPath();ctx.moveTo(-34,0);ctx.lineTo(-62,6);ctx.lineTo(-58,-4);ctx.closePath();ctx.fill();ctx.stroke();
  for(const sg of [1,-1]){ctx.save();ctx.translate(-4,-6);ctx.rotate(sg*0+(-1.0+fl*.9));ctx.fillStyle=wing;ctx.beginPath();ctx.moveTo(0,0);ctx.bezierCurveTo(-20,-60,30,-92,70,-70);ctx.bezierCurveTo(48,-48,26,-20,0,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();break}
  ctx.restore()},
 sparks(x,y,s,st,t,p){ctx.save();ctx.translate(x,y);ctx.scale(s,s);for(let i=0;i<14;i++){const u=((t*.8+i/14)%1),h=hs(i+1);ctx.fillStyle=`rgba(255,${180+h*60|0},80,${1-u})`;ctx.beginPath();ctx.arc((h-.5)*70+Math.sin(t*3+i)*12,-u*240,3*(1-u)+1,0,7);ctx.fill()}ctx.restore()},
 smoke(x,y,s,st,t,p){ctx.save();ctx.translate(x,y);ctx.scale(s,s);for(let i=0;i<9;i++){const u=((t*.25+i/9)%1);ctx.fillStyle=`rgba(190,185,180,${.5*(1-u)})`;ctx.beginPath();ctx.arc(Math.sin(i*2.1+t)*18*u+u*20,-u*300,12+u*40,0,7);ctx.fill()}ctx.restore()}
};
{const _dp=drawProp;drawProp=function(p,st,t){const f=PR[p.t];if(f){f(st.x,st.y,st.s,st,t,p);return}return _dp(p,st,t)}}
window.HOLDX=window.HOLDX||{};
HOLDX.timbrel=(hn,nT,fT,p,bow)=>{ctx.translate(hn[0]+6,hn[1]-10);ctx.fillStyle='#d9a45a';ctx.strokeStyle=OUT;ctx.lineWidth=3.4;ctx.beginPath();ctx.arc(0,0,34,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#f4e2b0';ctx.beginPath();ctx.arc(0,0,24,0,7);ctx.fill();ctx.fillStyle='#e8c040';for(let i=0;i<6;i++){const a=i*1.047+(p.ct||0)*3;ctx.beginPath();ctx.arc(Math.cos(a)*34,Math.sin(a)*34,4,0,7);ctx.fill()}};
window.ENG23={v:'23.0',kinds:[...K23],props:Object.keys(PR)};
})();
