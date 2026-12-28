/* ===== engine27_scene.js (2026-12-28): silhouette mode, colour grades, firelight, prop shadows, camera drift/shake/rack focus, idle behaviours, diagram props, light figure.
 scene keys   sil:{sun:[x,y],top,mid,bot}   grade:'dusk'|'dawn'|'night'|'storm'|'sepia'|'noon'     fire:{x,y,k}   drift:{z:.08,x:40,y:0,dur}   shake:{k:6,t0,t1}   rack:[[t,blurPx],..] (background blur)
 actor keys   noidle:1 (turn the automatic idle behaviours off)      prop key  shadow:1 (ground shadow for old props)
 props        ftree{nodes:[[name,x,y,parent]]}  timeline{x0,x1,y,marks:[[pos,label]],t0,dur}  counter{from,to,t0,dur,label}  routemap{pts:[[x,y,label]],t0,dur}  fitcard{text,w,h}  lightfig{}
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));
const hs=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
const OUTC='rgba(30,14,16,.95)';
// ---------- drawScene wrapper: camera drift/shake, grades, firelight ----------
const _ds=drawScene;
drawScene=function(sc,t){window.__SC=sc;window.__SILN=0;
 const c0=sc.cam;let patched=false;
 if(sc.drift||sc.shake){const c=c0||{};let z=KF(c.z||1,t,1),x=KF(c.x||0,t,1),y=KF(c.y||0,t,1);
  if(sc.drift){const u=cl(t/(sc.drift.dur||sc.dur||4),0,1),e=u*u*(3-2*u);z+=(sc.drift.z||0)*e;x+=(sc.drift.x||0)*e;y+=(sc.drift.y||0)*e}
  if(sc.shake&&t>=(sc.shake.t0||0)&&t<=(sc.shake.t1||99)){const k=(sc.shake.k||5)*Math.exp(-(t-(sc.shake.t0||0))*(sc.shake.decay||1.5));x+=Math.sin(t*61)*k;y+=Math.cos(t*47)*k*.7}
  sc.cam={z,x,y};patched=true}
 // rack focus amount for this frame
 window.__RB=sc.rack?KF(sc.rack,t,0):0;
 const cz=KF((sc.cam&&sc.cam.z)||1,t,1),cx=KF((sc.cam&&sc.cam.x)||0,t,1),cy=KF((sc.cam&&sc.cam.y)||0,t,1);
 _ds(sc,t);
 if(patched)sc.cam=c0;
 const S2=(x,y)=>[(x-W/2-cx)*cz+W/2,(y-H/2-cy)*cz+H/2];
 if(sc.fire){const f=sc.fire,fk=f.k===undefined?1:f.k,fl=.8+.2*Math.sin(t*17)+.08*Math.sin(t*29+1),[sx,sy]=S2(f.x,f.y),r=(f.r||520)*cz;
  ctx.save();let g=ctx.createRadialGradient(sx,sy,10,sx,sy,r);g.addColorStop(0,'rgba(255,170,70,'+(.55*fk*fl)+')');g.addColorStop(.5,'rgba(255,120,40,'+(.22*fk*fl)+')');g.addColorStop(1,'rgba(255,100,30,0)');
  ctx.globalCompositeOperation='overlay';ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='screen';g=ctx.createRadialGradient(sx,sy,5,sx,sy,r*.6);g.addColorStop(0,'rgba(255,150,60,'+(.22*fk*fl)+')');g.addColorStop(1,'rgba(255,120,40,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.restore()}
 if(sc.grade){const G={dusk:['#e0a080','rgba(120,50,110,.18)'],dawn:['#f6c8b4','rgba(255,170,120,.14)'],night:['#4c5c9c','rgba(20,30,90,.22)'],storm:['#7e8ea2','rgba(40,50,70,.2)'],sepia:['#d8bc98','rgba(120,80,30,.15)'],noon:['#fff6e0','rgba(255,240,180,.08)']}[sc.grade];
  if(G){ctx.save();ctx.globalCompositeOperation='multiply';ctx.fillStyle=G[0];ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='source-over';ctx.fillStyle=G[1];ctx.fillRect(0,0,W,H);ctx.restore()}}};
// ---------- rack focus: blur the backgrounds ----------
for(const n of Object.keys(window).filter(k=>/^bg[A-Z]/.test(k)&&typeof window[k]==='function')){const f=window[n];window[n]=function(){const b=window.__RB||0;if(b>.3){ctx.save();ctx.filter='blur('+b+'px)';const r=f.apply(this,arguments);ctx.restore();return r}return f.apply(this,arguments)}}
// ---------- silhouette ----------
const _p=person;
person=function(o,p){const S=window.__SC&&window.__SC.sil;if(!S)return _p.call(this,o,p);
 if(window.__SILN===0){window.__SILN=1;const sun=S.sun||[1300,560];ctx.save();const g=ctx.createLinearGradient(0,0,0,H*.85);g.addColorStop(0,S.top||'#2a1236');g.addColorStop(.55,S.mid||'#c4502a');g.addColorStop(1,S.bot||'#f8b848');ctx.fillStyle=g;ctx.fillRect(-900,-500,W+2700,H+1100);
  const r=ctx.createRadialGradient(sun[0],sun[1],10,sun[0],sun[1],520);r.addColorStop(0,'rgba(255,236,170,.95)');r.addColorStop(.25,'rgba(255,190,90,.5)');r.addColorStop(1,'rgba(255,140,50,0)');ctx.fillStyle=r;ctx.fillRect(-900,-500,W+2700,H+1100);ctx.fillStyle='#fff2c8';ctx.beginPath();ctx.arc(sun[0],sun[1],54,0,7);ctx.fill();
  ctx.fillStyle='#1a0e0e';ctx.beginPath();ctx.moveTo(-900,H);ctx.lineTo(-900,860);for(let x=-900;x<=W+1800;x+=60)ctx.lineTo(x,850+Math.sin(x/170)*16);ctx.lineTo(W+1800,H);ctx.fill();ctx.restore()}
 ctx.save();ctx.filter='brightness(0.04)';_p.call(this,o,p);ctx.restore()};
// ---------- prop shadows (new props + p.shadow) ----------
const SH={goat:80,horse:210,lion:130,goat:80,millstone:100,plow:90,loom:90,table:110,stool:36,lamp:40,winepress:130,palm:34};
const _dp=drawProp;
drawProp=function(p,st,t){const w=SH[p.t]||(p.shadow?(p.shw||80):0);if(w&&!window.__NOSH){const s=st.s||1;ctx.save();ctx.fillStyle='rgba(50,24,0,.22)';ctx.beginPath();ctx.ellipse(st.x+8*s,st.y+3,w*s,9*s,0,0,7);ctx.fill();ctx.restore()}return _dp(p,st,t)};
// ---------- idle behaviours ----------
const _a=act;
act=function(R,a,t,sc){R=_a(R,a,t,sc);if(a.noidle||sc.noidle||sc.noact||(R.amp||0)>.08||(R.sit||0)>.3||Math.abs(R.rot||0)>.1||(a.do&&a.do.some(D=>t>=D[0]-.3&&t<=D[0]+(D[2]||1)+.4))||(a.gest&&a.gest.some(g=>t>=g[0]-.2&&t<=g[0]+(g[2]||1.6)+.5)))return R;
 const sd=(a.seed||0)*7.3,per=4.6+hs(sd)*3.4,u0=t+sd*.6,k=Math.floor(u0/per),ph=u0-k*per,ty=Math.floor(hs(k*3.7+sd)*5),dir=hs(k+sd*2)>.5?1:-1,len=ty===3?.9:1.5;
 if(ph>=len)return R;const b=Math.pow(Math.sin(Math.PI*ph/len),2);
 if(ty===0){R.ws=(R.ws||0)+3.2*dir*b;R.bow=(R.bow||0)+.012*b;R.tilt=(R.tilt||0)+.02*dir*b}
 else if(ty===1){R.look=(R.look||0)+.7*dir*b;R.turn=(R.turn||0)+.18*dir*b}
 else if(ty===2){R.breath=(R.breath||0)+3.4*b;R.bow=(R.bow||0)-.012*b}
 else if(ty===3){R.tilt=(R.tilt||0)+.07*dir*b;R.bow=(R.bow||0)+.01*b}
 else{R.look=(R.look||0)-.5*dir*b;R.tilt=(R.tilt||0)-.03*dir*b;R.ws=(R.ws||0)-2*dir*b}
 return R};
// ---------- diagram / symbol props ----------
const FONT=sz=>'bold '+sz+'px "DejaVu Sans",sans-serif';
const box=(x,y,w,h,c,r)=>{ctx.beginPath();ctx.roundRect(x-w/2,y-h/2,w,h,r||12);ctx.fillStyle=c;ctx.fill();ctx.strokeStyle=OUTC;ctx.lineWidth=3;ctx.stroke()};
const fit=(txt,maxw,sz)=>{ctx.font=FONT(sz);while(ctx.measureText(txt).width>maxw&&sz>16){sz-=2;ctx.font=FONT(sz)}return sz};
const sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const PR={
 ftree(x,y,s,st,t,p){const N=p.nodes||[];ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.textAlign='center';ctx.textBaseline='middle';
  N.forEach((n,i)=>{const a=sm((t-(p.t0||0)-i*(p.gap||.45))/.35);if(a<=0)return;ctx.globalAlpha=a;const [nm,nx,ny,pi]=n;
   if(pi!==undefined&&pi>=0&&N[pi]){const [,px,py]=N[pi];ctx.strokeStyle='#5a3a22';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(px,py+35);ctx.lineTo(px,(py+ny)/2);ctx.lineTo(nx,(py+ny)/2);ctx.lineTo(nx,ny-35);ctx.stroke()}
   box(nx,ny,230,70,i===0?'#f0d890':'#f4ead0',14);const sz=fit(nm,205,36);ctx.fillStyle='#3a2414';ctx.font=FONT(sz);ctx.fillText(nm,nx,ny+1)});ctx.restore()},
 timeline(x,y,s,st,t,p){const x0=p.x0||200,x1=p.x1||1720,yy=p.y||540,u=sm((t-(p.t0||0))/(p.dur||2));ctx.save();ctx.textAlign='center';ctx.lineCap='round';
  ctx.strokeStyle=OUTC;ctx.lineWidth=14;ctx.beginPath();ctx.moveTo(x0,yy);ctx.lineTo(x1,yy);ctx.stroke();ctx.strokeStyle='#e8c070';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(x0,yy);ctx.lineTo(x0+(x1-x0)*u,yy);ctx.stroke();
  (p.marks||[]).forEach(([pos,lb],i)=>{const mx=x0+(x1-x0)*pos,on=u>=pos-.001;ctx.fillStyle=on?'#c0402c':'#8a7a62';ctx.strokeStyle=OUTC;ctx.lineWidth=3;ctx.beginPath();ctx.arc(mx,yy,14,0,7);ctx.fill();ctx.stroke();
   ctx.fillStyle='#fff';ctx.strokeStyle='rgba(20,8,0,.9)';ctx.lineWidth=7;ctx.font=FONT(fit(lb,260,40));const up=i%2?1:-1;ctx.strokeText(lb,mx,yy+up*60);ctx.fillText(lb,mx,yy+up*60)});ctx.restore()},
 counter(x,y,s,st,t,p){const u=sm((t-(p.t0||0))/(p.dur||2)),v=Math.round((p.from||0)+((p.to||0)-(p.from||0))*u);ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.textAlign='center';ctx.textBaseline='middle';
  const tx=v.toLocaleString('en-US');box(0,0,Math.max(300,tx.length*60+80),130,p.col||'#f4ead0',20);ctx.fillStyle='#3a2414';ctx.font=FONT(88);ctx.fillText(tx,0,-4);if(p.label){box(0,92,Math.max(260,p.label.length*22+60),52,'#e8c070',14);ctx.fillStyle='#3a2414';ctx.font=FONT(fit(p.label,Math.max(220,p.label.length*22),30));ctx.fillText(p.label,0,93)}ctx.restore()},
 routemap(x,y,s,st,t,p){const P=p.pts||[];if(P.length<2)return;const u=sm((t-(p.t0||0))/(p.dur||3))*(P.length-1);ctx.save();ctx.textAlign='center';ctx.lineCap='round';ctx.setLineDash([14,12]);
  let mx=P[0][0],my=P[0][1];for(let i=0;i<P.length-1;i++){const f=cl(u-i,0,1);if(f<=0)break;const [ax,ay]=P[i],[bx,by]=P[i+1];ctx.strokeStyle='#8a3a22';ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(ax,ay);ctx.lineTo(ax+(bx-ax)*f,ay+(by-ay)*f);ctx.stroke();mx=ax+(bx-ax)*f;my=ay+(by-ay)*f}ctx.setLineDash([]);
  P.forEach(([px,py,lb],i)=>{const on=u>=i-.001;ctx.fillStyle=on?'#c0402c':'#8a7a62';ctx.strokeStyle=OUTC;ctx.lineWidth=3;ctx.beginPath();ctx.arc(px,py,13,0,7);ctx.fill();ctx.stroke();if(lb){ctx.fillStyle='#fff';ctx.strokeStyle='rgba(20,8,0,.9)';ctx.lineWidth=7;ctx.font=FONT(fit(lb,220,30));ctx.strokeText(lb,px,py-30);ctx.fillText(lb,px,py-30)}});
  ctx.fillStyle='#f0c030';ctx.strokeStyle=OUTC;ctx.beginPath();ctx.arc(mx,my,9+Math.sin(t*8)*2,0,7);ctx.fill();ctx.stroke();ctx.restore()},
 fitcard(x,y,s,st,t,p){const w=p.w||900,h=p.h||200,tx=String(p.text||'');ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.textAlign='center';ctx.textBaseline='middle';box(0,0,w,h,p.col||'#f4ead0',22);
  let lines=[tx];const wd=tx.split(' ');if(wd.length>3){const m=Math.ceil(wd.length/2);lines=[wd.slice(0,m).join(' '),wd.slice(m).join(' ')]}
  const sz0=lines.length>1?Math.min(88,(h-40)/2.1):Math.min(96,h-60);let sz=sz0;for(const L of lines)sz=Math.min(sz,fit(L,w-60,sz0));ctx.font=FONT(sz);ctx.fillStyle=p.ink||'#3a2414';lines.forEach((L,i)=>ctx.fillText(L,0,(i-(lines.length-1)/2)*sz*1.12));ctx.restore()},
 lightfig(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const fl=1+Math.sin(t*2.4)*.05;ctx.globalCompositeOperation='screen';let g=ctx.createLinearGradient(0,-520,0,0);g.addColorStop(0,'rgba(255,248,210,0)');g.addColorStop(.35,'rgba(255,248,215,'+(.75*fl)+')');g.addColorStop(1,'rgba(255,236,170,.15)');
  ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(-60,0);ctx.quadraticCurveTo(-110*fl,-250,-34,-440);ctx.quadraticCurveTo(0,-500,34,-440);ctx.quadraticCurveTo(110*fl,-250,60,0);ctx.fill();
  const r=ctx.createRadialGradient(0,-260,10,0,-260,380);r.addColorStop(0,'rgba(255,244,200,.55)');r.addColorStop(1,'rgba(255,230,160,0)');ctx.fillStyle=r;ctx.fillRect(-400,-660,800,800);
  ctx.strokeStyle='rgba(255,250,225,.4)';ctx.lineWidth=3;for(let i=0;i<9;i++){const a=-Math.PI/2+(i-4)*.28+Math.sin(t*.8+i)*.03;ctx.beginPath();ctx.moveTo(Math.cos(a)*90,-260+Math.sin(a)*90);ctx.lineTo(Math.cos(a)*420,-260+Math.sin(a)*420);ctx.stroke()}ctx.restore()}
};
const _dp2=drawProp;drawProp=function(p,st,t){const f=PR[p.t];if(f){f(st.x,st.y,st.s,st,t,p);return}return _dp2(p,st,t)};
})();
