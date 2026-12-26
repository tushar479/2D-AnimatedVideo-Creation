/* ===== engine21_tear.js (2026-12-26): tearing clothes - the grief gesture you can SEE.
 a.do: [t0,'tear',dur,{side:'both'|'one'}]  both fists grab the collar/chest, jerk apart (body jolts, head tips back), cloth scraps fly,
       then the hands hang open. A jagged rip opens in the robe and STAYS (undershirt showing, loose flaps).
 Static for later scenes: a.torn:1 (rip already there). Costume stays the same colour; only the rip is drawn on top.
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const hs=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
const isT=D=>D[1]==='tear';
const _a=act;
act=function(R,a,t,sc){
 const T=(a.do||[]).find(isT);let a2=a;
 if(T){const L=(a.do||[]).filter(D=>!isT(D));a2=Object.create(a);a2.do=L}
 R=_a(R,a2,t,sc);
 if(T&&!sc.noact){const [t0,,d0]=T,d=d0||1.6,tt=t-t0;
  if(tt>-.25&&tt<d+.5){
   const g=sm((tt+.25)/.45)*(1-sm((tt-d)/.5));           // arms up to the collar and back down
   const pull=sm((tt-.35)/.22)*(1-sm((tt-(d*.55+.35))/.6)); // jerk apart
   const jolt=Math.exp(-Math.pow((tt-.5)/.12,2));
   const N=[36+pull*34,-140+pull*6],F=[26+pull*30,-136+pull*4];
   R.armN=[(R.armN?R.armN[0]:60)*(1-g)+N[0]*g,(R.armN?R.armN[1]:-40)*(1-g)+N[1]*g];
   R.armF=[(R.armF?R.armF[0]:60)*(1-g)+F[0]*g,(R.armF?R.armF[1]:-40)*(1-g)+F[1]*g];
   R.aw=Math.max(R.aw||0,g);R.noRelax=true;R.hpN=R.hpF='fist';R.hpW=Math.max(R.hpW||0,g);
   R.bow=(R.bow||0)+.06*g+.03*jolt;R.tilt=(R.tilt||0)-.05*pull;R.kn=Math.max(R.kn||0,.12*g+.1*jolt);
   R.ws=(R.ws||0)+Math.sin(tt*38)*1.6*pull
  }}
 const tornAt=T?T[0]+.45:(a.torn?-1e9:null);
 if(tornAt!==null){const tk=cl((t-tornAt)/.35,0,1);if(tk>0||a.torn){R.__tear={k:a.torn?1:tk,t0:T?T[0]:-99,t:t}}}
 return R};
const _pp=person;
person=function(o,p){_pp.call(this,o,p);const Z=p.__tear;if(!Z)return;
 const fs=p.face>=0?1:-1,bow=(p.bow||0)+(o.stoop||0),sit=p.sit||0,k=Z.k,tt=Z.t-Z.t0;
 ctx.save();if(p.kn>.02){ctx.translate(p.x,p.y);ctx.scale(1,1-.17*p.kn);ctx.translate(-p.x,-p.y)}
 ctx.translate(p.x,p.y);ctx.scale(p.s*fs,p.s);if(p.rot)ctx.rotate(p.rot);ctx.scale(o.w||1,o.h||1);
 ctx.translate(-bow*34,-198+sit*108+(p.breath||0)*2);ctx.rotate(bow*1.22);
 // rip: jagged opening from the collar down the chest (body space: x forward, y up is negative)
 const x0=10,y0=-152,L=100*k,P=[[0,0],[9,.14],[-4,.3],[11,.5],[-3,.68],[9,.85],[2,1]];
 ctx.lineJoin='round';
 ctx.beginPath();ctx.moveTo(x0-6,y0);for(const [dx,u] of P)ctx.lineTo(x0+dx*.9-8*(1-u)*.3,y0+u*L);
 for(let i=P.length-1;i>=0;i--){const [dx,u]=P[i];ctx.lineTo(x0+dx*.9+30*(.6+.4*Math.sin(u*5))*k,y0+u*L)}
 ctx.closePath();ctx.fillStyle='#e8d6b8';ctx.fill();ctx.strokeStyle='rgba(50,36,24,.9)';ctx.lineWidth=2.4;ctx.stroke();
 // inner shade of the undershirt
 ctx.fillStyle='rgba(120,90,60,.28)';ctx.beginPath();ctx.moveTo(x0+2,y0+4);ctx.lineTo(x0+14*k,y0+L*.55);ctx.lineTo(x0+4,y0+L*.9);ctx.closePath();ctx.fill();
 // loose flap hanging off the left edge of the rip
 if(k>.6){ctx.fillStyle=o.robe||'#7c6c58';ctx.strokeStyle='rgba(50,36,24,.9)';ctx.lineWidth=2.2;const sw=Math.sin(Z.t*3+p.x)*3;
  ctx.beginPath();ctx.moveTo(x0-4,y0+L*.25);ctx.lineTo(x0-20+sw,y0+L*.5);ctx.lineTo(x0-12+sw,y0+L*.72);ctx.lineTo(x0-2,y0+L*.55);ctx.closePath();ctx.fill();ctx.stroke()}
 // scraps flying during the tear
 if(tt>.4&&tt<1.3){const u=(tt-.4)/.9;ctx.fillStyle=o.robe||'#7c6c58';ctx.strokeStyle='rgba(50,36,24,.8)';ctx.lineWidth=1.5;
  for(let i=0;i<5;i++){const ang=-1.2+i*.6+hs(i)*.4,r=18+u*70*(.6+hs(i+3)),x=x0+Math.cos(ang)*r*1.1,y=y0+30+Math.sin(ang)*r*.8+u*u*50;ctx.save();ctx.translate(x,y);ctx.rotate(u*6+i);ctx.globalAlpha=1-u*.9;ctx.fillRect(-5,-3,10,6);ctx.strokeRect(-5,-3,10,6);ctx.restore()}}
 ctx.restore()};
window.ENG21={v:'21.0',acts:['tear']};
})();
