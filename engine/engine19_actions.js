/* ===== engine19_actions.js (2026-12-23): narrated physical actions that must be SEEN.
 a.do entries (t0 = scene-local seconds, dur seconds). 'who' = id or char of the other actor.
  [t0,'pour',dur,{who,part:'head'|'hands',kind:'oil'|'water',keep:1}]  pourer holds a jar, tilts it over the target, a stream lands, the target kneels/bows,
        and (head+oil) the head keeps a gold sheen with drips; (hands+water) hands are held out and glisten wet. alias: 'anoint' (oil, head), 'wash' (water, hands)
  [t0,'dab',dur,{who,part:'ear'|'thumb'|'toe',col}]  dabber's hand lands on the spot; a blood/oil mark stays there afterwards
  [t0,'dress',dur,{who,item:'turban'|'breastplate'|'sash'|'ephod'|'crown'}]  dresser's hand at head/chest, the item settles onto the target and stays
  [t0,'prostrate',dur]  the actor itself goes down on its face (knees, torso forward, arms flat on the ground); dur=0 stays down to scene end
 Static state for later scenes: a.oiled:1, a.wet:1, a.marks:['ear',..], a.worn:['turban',..]
 New hold: a.hold='censer' (swinging chain, glowing coals, smoke).  Debug: window.__POUR={...}
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const val=(v,t,d)=>v===undefined?d:KF(v,t,0);
const ALIAS={anoint:'pour',wash:'pour'};
const kindOf=D=>ALIAS[D[1]]||D[1];
const isK=D=>['pour','anoint','wash','dab','dress','prostrate'].includes(D[1]);
const findA=(sc,who)=>(sc.actors||[]).find(z=>z.id===who||z.char===who);
function opts(D){const o=Object.assign({},D[3]||{});if(D[1]==='anoint'){o.part=o.part||'head';o.kind=o.kind||'oil'}if(D[1]==='wash'){o.part=o.part||'hands';o.kind=o.kind||'water'}
 o.part=o.part||(D[1]==='dab'?'ear':'head');o.kind=o.kind||(o.part==='hands'?'water':'oil');return o}
const win=(tt,d,a,b)=>Math.min(sm((tt+a)/a),sm((d+b-tt)/b));
/* ----- held censer ----- */
window.censerP=function(x,y,t){const sw=Math.sin(t*2.1)*.14,bx=x+Math.sin(sw)*72,by=y+Math.cos(sw)*72;ctx.save();ctx.lineCap='round';
 for(const [c,w] of [[OUT,6],['#d8b24a',3.2]]){ctx.strokeStyle=c;ctx.lineWidth=w;for(const k of [-12,0,12]){ctx.beginPath();ctx.moveTo(x+k*.3,y);ctx.lineTo(bx+k,by-18);ctx.stroke()}}
 ctx.fillStyle='#caa032';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(bx-30,by-18);ctx.quadraticCurveTo(bx-32,by+22,bx,by+24);ctx.quadraticCurveTo(bx+32,by+22,bx+30,by-18);ctx.closePath();ctx.fill();ctx.stroke();
 const g=ctx.createRadialGradient(bx,by-18,2,bx,by-18,30);g.addColorStop(0,'rgba(255,230,120,.95)');g.addColorStop(.5,'rgba(255,130,30,.8)');g.addColorStop(1,'rgba(255,80,10,0)');ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(bx,by-19,30,9,0,0,7);ctx.fill();
 for(let i=0;i<6;i++){const u=((t*.55+i/6)%1);ctx.fillStyle=`rgba(210,205,200,${.5*(1-u)})`;ctx.beginPath();ctx.arc(bx+Math.sin(i*2.3+t)*10*u,by-24-u*120,6+u*18,0,7);ctx.fill()}ctx.restore()};
/* ----- geometry of a target (scene-world) ----- */
function tgtGeom(q,t,sc,part,extraBow,kn){const qs=val(q.s,t,1),qx=val(q.x,t,0),qy=val(q.y,t,0),qf=Math.sign(val(q.face,t,1)||1);
 const bow=extraBow,th=bow*1.22,sq=1-.17*kn,
 hx=qx+qf*qs*(-bow*34+196*Math.sin(th)),up=(198+250*Math.cos(th))*sq*qs;
 if(part==='hands')return{x:qx+qf*qs*88,up:176*sq*qs,qs,qf,qx,qy};
 return{x:hx,up:up,qs,qf,qx,qy}}
/* ----- act wrapper ----- */
const _a=act;
act=function(R,a,t,sc){if(sc.noact)return _a(R,a,t,sc);
 const mine=(a.do||[]).filter(isK),done=[];let a2=a;const Dl=(a.do||[]).slice();let ptGrip=null,pr=null,appr=0,prD=1;
 for(const D of mine){const K=kindOf(D),[t0,,d]=D,o=opts(D),tt=t-t0;
  if(K==='prostrate'){prD=o.depth===undefined?1:o.depth;const dd=d||99;if(tt>-.3&&tt<dd+.6)pr=Math.max(pr||0,tt<0?0:Math.min(sm(tt/.9),dd<90?sm((dd+.6-tt)/.6):1));continue}
  if(tt<-.8||tt>d+.7)continue;const q=findA(sc,o.who);if(!q)continue;
  const tk=(K==='pour'&&o.part!=='hands')||(K==='dab'&&o.part!=='thumb')||K==='dress'?1:0,lowToe=K==='dab'&&o.part==='toe';
  const tb=(tk?.26:0)+(K==='pour'&&o.part!=='hands'?.14:(lowToe?.3:.05));
  let px,py,hold=null,grip=false;
  if(K==='pour'){const G=tgtGeom(q,t,sc,o.part,tb,tk),th=1.05,mouth=[G.x,G.up+(o.part==='hands'?60:100)*G.qs];const fs=Math.sign(val(a.face,t,1)||1)||1,s=val(a.s,t,1);
   px=mouth[0]-fs*66*s;py=val(a.y,t,0)-(mouth[1]-2*s);hold=o.kind==='water'?'jar':'jaroil';grip=true;
   const sw=sm((tt-.05)/.5)*(1-sm((tt-(d-.25))/.5));ptGrip={jt:th*sw,hold,plen:((o.part==='hands'?60:100)*G.qs)/s+30,oil:o.kind==='oil',w:win(tt,d,.7,.6)};window.__POUR={tt:+tt.toFixed(2),mouth,px,py,up:G.up}}
  else if(K==='dab'){const G=tgtGeom(q,t,sc,'head',tb,0),qs=G.qs;
   if(o.part==='ear'){px=G.x+G.qf*qs*44;py=G.qy-(G.up-8*qs)}else if(o.part==='toe'){px=G.qx+G.qf*qs*54;py=G.qy-10*qs}else{px=G.qx+G.qf*qs*(86+12);py=G.qy-(176*qs+10*qs)}}
  else if(K==='dress'){const G=tgtGeom(q,t,sc,'head',.05,0);if(o.item==='turban'||o.item==='crown'){px=G.x;py=G.qy-(G.up+20*G.qs)}else{px=G.qx+G.qf*G.qs*34;py=G.qy-250*G.qs}}
  if(px===undefined)continue;
  const R0={x:val(a.x,t,0)+appr,y:val(a.y,t,0),s:val(a.s,t,1)};{const sx=R0.x,sy=R0.y-300*R0.s,vx=px-sx,vy=py-sy,vl=Math.hypot(vx,vy)||1,sh=Math.min(40*R0.s,Math.max(0,vl-40)*.4);px+=vx/vl*sh;py+=vy/vl*sh}
  {const wA=win(tt,d,.7,.6),dx=(val(q.x,t,0)-val(a.x,t,0)),so=(K==='dab'&&o.part==='toe'?170:(K==='pour'&&o.part!=='hands'?330:235))*val(a.s,t,1),sh=cl(Math.abs(dx)-so,0,200)*wA;appr=(appr||0)+Math.sign(dx)*sh;px-=Math.sign(dx)*sh*0}
  Dl.push([t0,'touch',d,{px,py,hand:'N'}]);
  if(lowToe)done.push('toe');}
 if(mine.length||pr!==null){a2=Object.create(a);a2.do=Dl;if(pr!==null)a2.kneel=[[0,Math.max(pr,0)]]}
 if(appr)R.x+=appr;
 R=_a(R,a2,t,sc);
 if(ptGrip){R.hold=ptGrip.hold;R.jt=ptGrip.jt;R.plen=ptGrip.plen;R.gripN=.85;R.hpN=undefined;R.hpW=0}
 if(pr!==null&&pr>0){R.kn=Math.max(R.kn||0,pr);R.bow=(R.bow||0)+.5*pr;R.armN=[110*pr+(1-pr)*(R.armN?R.armN[0]:60),-10*pr+(1-pr)*(R.armN?R.armN[1]:-40)];R.armF=[96,-6];R.aw=Math.max(R.aw||0,pr);R.noRelax=true;R.tilt=(R.tilt||0)+.12*pr;R.rot=(R.rot||0)+(.2+.65*prD)*pr;R.kn=Math.max(R.kn||0,pr*(1-.5*prD))}
 /* target side + overlays */
 const sp=a.spots===undefined?0:val(a.spots,t,0);const ov={spots:sp,sheen:a.oiled?1:0,wet:a.wet?1:0,marks:(a.marks||[]).slice(),worn:(a.worn||[]).slice(),mk:{}};let any=!!(sp>0||a.oiled||a.wet||ov.marks.length||ov.worn.length);
 for(const q of sc.actors||[]){if(q===a)continue;for(const D of q.do||[]){if(!isK(D)||D[1]==='prostrate')continue;const o=opts(D);if(o.who!==a.id&&o.who!==a.char)continue;
  const K=kindOf(D),[t0,,d]=D,tt=t-t0;if(tt<-.8)continue;const w=tt>d+.7?0:win(tt,d,.7,.6);
  if(K==='pour'){const head=o.part!=='hands';if(w>0){if(head){R.kn=Math.max(R.kn||0,w);R.bow=(R.bow||0)+.14*w;R.tilt=(R.tilt||0)-.03*w}else{R.armN=[84,-40];R.armF=[76,-34];R.aw=Math.max(R.aw||0,w);R.noRelax=true;R.hpN='cup';R.hpF='cup';R.hpW=Math.max(R.hpW||0,w);R.bow=(R.bow||0)+.07*w}}
   if(w>0&&tt>.25&&tt<d-.1){ov.str=Math.max(ov.str||0,Math.min(1,sm((tt-.25)/.3)*sm((d-.1-tt)/.3)))*1;ov.strK=o.kind;ov.strH=head?0:1}
   const v=sm((tt-.9)/1.4);if(o.kind==='oil')ov.sheen=Math.max(ov.sheen,v);else{ov.wet=Math.max(ov.wet,sm((tt-.9)/.8)*(1-sm((tt-d-3)/3)*.8)*1)}any=true}
  else if(K==='dab'){if(w>0){if(o.part==='toe')R.bow=(R.bow||0)+.3*w;else if(o.part==='thumb'){R.armN=[86,-96];R.aw=Math.max(R.aw||0,w);R.noRelax=true;R.hpN='flat';R.hpW=Math.max(R.hpW||0,w)}else R.tilt=(R.tilt||0)+.06*w;R.bow=(R.bow||0)+.05*w}
   if(tt>d*.45){ov.marks.push(o.part);ov.mk[o.part]=o.col||'#a01818';any=true}}
  else if(K==='dress'){if(w>0)R.bow=(R.bow||0)+.03*w;ov.worn.push(o.item||'turban');ov.mk['w_'+(o.item||'turban')]=cl((tt-d*.35)/.9,0,1);any=true}}}
 if(any||ptGrip)R.__ov=ov;
 return R};
/* ----- person wrapper: overlays ----- */
const _pp=person;
person=function(o,p){_pp.call(this,o,p);const ov=p.__ov;if(!ov)return;
 const bt=Math.abs(p.face),fs=p.face>=0?1:-1,bow=(p.bow||0)+(o.stoop||0),sit=p.sit||0,hsz=o.head||1;
 ctx.save();if(p.kn>.02){ctx.translate(p.x,p.y);ctx.scale(1,1-.17*p.kn);ctx.translate(-p.x,-p.y)}
 ctx.translate(p.x,p.y);ctx.scale(p.s*fs,p.s);if(p.rot)ctx.rotate(p.rot);ctx.scale(o.w||1,o.h||1);
 const upper=fn=>{ctx.save();ctx.translate(-bow*34+bt*6,-198+sit*108+(p.breath||0)*2);ctx.rotate(bow*1.22);fn();ctx.restore()};
 const head=fn=>upper(()=>{ctx.translate((p.look||0)*4+bt*7,-212-(hsz-1)*50);ctx.rotate((p.tilt||0)-bow*.25);ctx.scale(hsz,hsz);fn()});
 const t=p.ct||0;
 for(const it of ov.worn){const k=ov.mk['w_'+it]===undefined?1:ov.mk['w_'+it];if(k<=0)continue;ctx.globalAlpha=Math.min(1,k*1.6);
  if(it==='turban'||it==='crown')head(()=>{ctx.translate(0,-(1-k)*90);ctx.fillStyle=it==='crown'?'#d8b030':'#f2eee2';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-58,-24);ctx.quadraticCurveTo(-64,-92,0,-94);ctx.quadraticCurveTo(64,-92,58,-24);ctx.quadraticCurveTo(0,-52,-58,-24);ctx.fill();ctx.stroke();ctx.strokeStyle='#d8b030';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-58,-30);ctx.quadraticCurveTo(0,-56,58,-30);ctx.stroke()});
  else upper(()=>{ctx.translate(0,-(1-k)*30);if(it==='breastplate'){ctx.fillStyle='#d8b030';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.roundRect(-40,-150,76,66,6);ctx.fill();ctx.stroke();const C=['#c0302a','#2a60c0','#2aa060','#e8d040'];for(let r=0;r<3;r++)for(let c=0;c<4;c++){ctx.fillStyle=C[(r+c)%4];ctx.beginPath();ctx.arc(-26+c*18,-136+r*20,6,0,7);ctx.fill();ctx.stroke()}}
   else{ctx.fillStyle=it==='ephod'?'#3a58b0':'#c0302a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.roundRect(-44,-84,90,18,5);ctx.fill();ctx.stroke()}});
  ctx.globalAlpha=1}
 if(ov.spots>.02){const v=ov.spots;ctx.globalAlpha=Math.min(1,v);const P=[[-30,-34,9,6],[22,-12,7,5],[-8,-62,8,5],[34,-46,6,4],[-36,6,7,5]];head(()=>{for(const [x,y,rx,ry] of P){ctx.fillStyle='rgba(236,222,208,.95)';ctx.strokeStyle='rgba(170,60,50,.85)';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(x,y,rx*1.2,ry*1.2,.3,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='rgba(205,90,80,.55)';ctx.beginPath();ctx.ellipse(x+1,y+1,rx*.5,ry*.5,.3,0,7);ctx.fill()}});
  upper(()=>{const ar=p.armN||[50,-60];for(const [dx,dy,r] of [[6,-6,7],[-10,12,6],[16,8,5]]){ctx.fillStyle='rgba(236,222,208,.95)';ctx.strokeStyle='rgba(170,60,50,.85)';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(ar[0]+dx,ar[1]+dy,r,r*.7,.2,0,7);ctx.fill();ctx.stroke()}});ctx.globalAlpha=1}
 if(ov.str>.02){const water=ov.strK!=='oil',al=ov.str,hands=ov.strH;ctx.save();
  const draw=()=>{ctx.globalAlpha=al;ctx.lineCap='round';for(const [c,w] of [[water?'rgba(120,180,225,.9)':'rgba(200,140,20,.95)',9],[water?'rgba(190,230,250,.95)':'rgba(255,225,110,.95)',5]]){ctx.strokeStyle=c;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(2,-190);ctx.lineTo(6,hands?-4:-64);ctx.stroke()}
   ctx.fillStyle=water?'rgba(190,230,250,.9)':'rgba(255,225,110,.95)';for(let i=0;i<8;i++){const u=((t*2.4+i/8)%1);ctx.beginPath();ctx.ellipse(2+Math.sin(i*2.1)*7,-190+u*(hands?186:126),3.4,6,0,0,7);ctx.fill()}
   const sp=(t*3)%1;for(let i=0;i<5;i++){const a=(i/5)*Math.PI+Math.PI;ctx.beginPath();ctx.arc(6+Math.cos(a)*(14+sp*26),(hands?-4:-64)+Math.sin(a)*(10+sp*22),2.6*(1-sp),0,7);ctx.fill()}ctx.globalAlpha=1};
  if(hands)upper(()=>{ctx.translate((p.armN||[84,-40])[0]-6,(p.armN||[84,-40])[1]+60);ctx.translate(0,-0);draw()});else head(()=>{draw()});ctx.restore()}
 if(ov.sheen>.02)head(()=>{const v=ov.sheen;ctx.globalAlpha=Math.min(1,v*1.2);const g=ctx.createLinearGradient(-50,-70,50,-20);g.addColorStop(0,'rgba(255,225,110,.0)');g.addColorStop(.3,'rgba(255,215,90,.85)');g.addColorStop(.6,'rgba(255,240,170,.9)');g.addColorStop(1,'rgba(230,170,40,.0)');
  ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(0,-44,54,30,0,Math.PI*1.02,Math.PI*1.98);ctx.fill();
  ctx.strokeStyle='rgba(240,190,60,.85)';ctx.lineCap='round';ctx.lineWidth=5;for(const [x0,x1,L] of [[-40,-46,52],[-12,-14,34],[34,40,46]]){const l=L*sm((v-.3)/.7);ctx.beginPath();ctx.moveTo(x0,-48);ctx.quadraticCurveTo(x0-4,-48+l*.5,x1,-48+l);ctx.stroke()}
  ctx.globalAlpha=1});
 if(ov.wet>.02)upper(()=>{const v=ov.wet;ctx.globalAlpha=.8*Math.min(1,v);ctx.fillStyle='rgba(150,205,245,.7)';const ar=p.armN||[80,-40];for(let i=0;i<5;i++){const u=((t*1.3+i/5)%1);ctx.beginPath();ctx.ellipse(ar[0]-8+i*5,ar[1]+14+u*38,2.6,4.6,0,0,7);ctx.fill()}ctx.globalAlpha=1});
 for(const m of ov.marks){const col=ov.mk[m]||'#a01818';ctx.fillStyle=col;ctx.strokeStyle='rgba(60,0,0,.8)';ctx.lineWidth=1.5;
  if(m==='ear')head(()=>{ctx.beginPath();ctx.ellipse(50+(p.turn||0)*6,4,8,12,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='rgba(255,255,255,.35)';ctx.beginPath();ctx.arc(48,-1,2.4,0,7);ctx.fill()});
  else if(m==='thumb')upper(()=>{const ar=p.armN||[86,-96];ctx.beginPath();ctx.arc(ar[0]+12,ar[1]-12,7,0,7);ctx.fill();ctx.stroke()});
  else if(m==='toe'){const bt2=bt;ctx.beginPath();ctx.arc(22*(1-bt2*.55)+34,-8,8,0,7);ctx.fill();ctx.stroke()}}
 ctx.restore()};

/* ----- engine 19 props: pig, rabbit, fish, eagle, housewall (mold spots) ----- */
const ol=(c,w)=>{ctx.strokeStyle=OUT;ctx.lineWidth=w||3;ctx.stroke()};
const P19={
 pig(x,y,s,st,t){const f=(st.face===undefined||st.face>=0)?1:-1;ctx.save();ctx.translate(x,y);ctx.scale(s*f,s);ctx.fillStyle='rgba(60,30,0,.22)';ell(0,4,78,10);
  for(const lx of[-38,-14,24,46]){ctx.fillStyle='#e8a2a0';ctx.beginPath();ctx.roundRect(lx-7,-34,14,34,5);ctx.fill();ol()}
  ctx.fillStyle='#f2b3b0';ctx.beginPath();ctx.ellipse(0,-58,68,44,0,0,7);ctx.fill();ol(0,3.5);
  ctx.strokeStyle='#d98a88';ctx.lineWidth=5;ctx.beginPath();ctx.arc(-70,-62,10,Math.PI*.2,Math.PI*1.9);ctx.stroke();
  ctx.fillStyle='#f2b3b0';ctx.beginPath();ctx.ellipse(62,-62,30,28,0,0,7);ctx.fill();ol(0,3.5);
  ctx.fillStyle='#e8908e';ctx.beginPath();ctx.moveTo(54,-86);ctx.lineTo(48,-108);ctx.lineTo(72,-90);ctx.closePath();ctx.fill();ol();
  ctx.fillStyle='#e8908e';ctx.beginPath();ctx.ellipse(88,-56,14,12,0,0,7);ctx.fill();ol();
  ctx.fillStyle='#7a3a3a';ell(85,-56,2.6,3.4);ell(93,-56,2.6,3.4);ctx.fillStyle='#2a1810';ell(68,-70,3.4,4);ctx.restore()},
 rabbit(x,y,s,st,t){const f=(st.face===undefined||st.face>=0)?1:-1;ctx.save();ctx.translate(x,y);ctx.scale(s*f,s);ctx.fillStyle='rgba(60,30,0,.22)';ell(0,4,46,7);
  ctx.fillStyle='#cfc4b4';ctx.beginPath();ctx.ellipse(0,-30,34,28,0,0,7);ctx.fill();ol();
  ctx.fillStyle='#f4efe6';ctx.beginPath();ctx.arc(-34,-30,10,0,7);ctx.fill();ol();
  ctx.fillStyle='#cfc4b4';ctx.beginPath();ctx.ellipse(30,-52,17,15,0,0,7);ctx.fill();ol();
  const e=Math.sin(t*2)*.05;for(const dx of[-4,10]){ctx.save();ctx.translate(26+dx,-62);ctx.rotate(-.12+e+dx*.01);ctx.fillStyle='#cfc4b4';ctx.beginPath();ctx.ellipse(0,-22,6.5,24,0,0,7);ctx.fill();ol();ctx.fillStyle='#e8b8b0';ctx.beginPath();ctx.ellipse(0,-22,3,17,0,0,7);ctx.fill();ctx.restore()}
  ctx.fillStyle='#2a1810';ell(36,-55,2.4,3);ctx.fillStyle='#e8908e';ell(46,-49,3,2.4);ctx.restore()},
 fish(x,y,s,st,t){const f=(st.face===undefined||st.face>=0)?1:-1;ctx.save();ctx.translate(x,y+Math.sin(t*2)*5);ctx.scale(s*f,s);
  ctx.fillStyle='#4a90c8';ctx.beginPath();ctx.moveTo(-58,0);ctx.quadraticCurveTo(-84,-26,-92,-4);ctx.quadraticCurveTo(-84,22,-58,0);ctx.fill();ol();
  ctx.fillStyle='#7ab8e0';ctx.beginPath();ctx.ellipse(0,0,62,32,0,0,7);ctx.fill();ol(0,3.5);
  ctx.fillStyle='#4a90c8';ctx.beginPath();ctx.moveTo(-8,-28);ctx.quadraticCurveTo(8,-52,26,-26);ctx.closePath();ctx.fill();ol();ctx.beginPath();ctx.moveTo(4,26);ctx.lineTo(16,44);ctx.lineTo(24,24);ctx.closePath();ctx.fill();ol();
  ctx.strokeStyle='rgba(30,70,110,.55)';ctx.lineWidth=2;for(let r=0;r<3;r++)for(let c=0;c<4;c++){ctx.beginPath();ctx.arc(-30+c*18+(r%2)*9,-12+r*12,8,Math.PI*.15,Math.PI*.85);ctx.stroke()}
  ctx.fillStyle='#fff';ell(40,-6,6,6);ctx.fillStyle='#1a1018';ell(42,-6,3,3);ctx.restore()},
 eagle(x,y,s,st,t){const f=(st.face===undefined||st.face>=0)?1:-1,fl=Math.sin(t*3.2);ctx.save();ctx.translate(x,y+fl*6);ctx.scale(s*f,s);
  for(const sg of[-1,1]){ctx.fillStyle='#6a4a2a';ctx.beginPath();ctx.moveTo(0,-6);ctx.quadraticCurveTo(sg*60,-70-fl*34,sg*128,-26-fl*50);ctx.quadraticCurveTo(sg*92,-10-fl*10,sg*70,6);ctx.quadraticCurveTo(sg*30,14,0,10);ctx.closePath();ctx.fill();ol(0,3)}
  ctx.fillStyle='#7a5632';ctx.beginPath();ctx.ellipse(0,4,24,34,0,0,7);ctx.fill();ol();
  ctx.fillStyle='#f4efe2';ctx.beginPath();ctx.arc(2,-34,17,0,7);ctx.fill();ol();
  ctx.fillStyle='#e8b030';ctx.beginPath();ctx.moveTo(14,-36);ctx.lineTo(32,-28);ctx.lineTo(14,-22);ctx.closePath();ctx.fill();ol();
  ctx.fillStyle='#1a1018';ell(8,-38,2.4,2.8);ctx.fillStyle='#6a4a2a';ctx.beginPath();ctx.moveTo(-12,34);ctx.lineTo(0,62);ctx.lineTo(12,34);ctx.closePath();ctx.fill();ol();ctx.restore()},
 housewall(x,y,s,st,t,p){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const k=p&&p.m!==undefined?p.m:1;
  ctx.fillStyle='#d8c8a0';ctx.beginPath();ctx.roundRect(-150,-250,300,250,6);ctx.fill();ol(0,4);
  ctx.strokeStyle='rgba(120,100,70,.5)';ctx.lineWidth=2.5;for(let r=0;r<5;r++){ctx.beginPath();ctx.moveTo(-150,-r*50);ctx.lineTo(150,-r*50);ctx.stroke();for(let c=0;c<6;c++){ctx.beginPath();ctx.moveTo(-150+c*55+(r%2)*27,-r*50);ctx.lineTo(-150+c*55+(r%2)*27,-r*50-50);ctx.stroke()}}
  ctx.fillStyle='#8a5a38';ctx.beginPath();ctx.roundRect(-34,-140,68,140,[34,34,0,0]);ctx.fill();ol();
  const sp=[[-100,-190,26,18,'#6aa04a'],[-74,-120,22,15,'#c05a48'],[84,-170,28,19,'#6aa04a'],[100,-84,22,15,'#c05a48'],[60,-220,18,12,'#c05a48'],[-110,-60,20,14,'#6aa04a']];
  for(const [px,py,rx,ry,c] of sp){ctx.globalAlpha=k;ctx.fillStyle=c;ctx.beginPath();ctx.ellipse(px,py,rx*(.6+.4*k),ry*(.6+.4*k),.3,0,7);ctx.fill();ctx.strokeStyle='rgba(30,50,20,.6)';ctx.lineWidth=2;ctx.stroke();ctx.globalAlpha=1}ctx.restore()}
};
{const _dp=drawProp;drawProp=function(p,st,t){const f=P19[p.t];if(f){f(st.x,st.y,st.s,st,t,p);return}return _dp(p,st,t)}}
window.ENG19={v:'19.0',acts:['pour','anoint','wash','dab','dress','prostrate'],holds:['censer'],props:['pig','rabbit','fish','eagle','housewall'],spots:1};
})();
