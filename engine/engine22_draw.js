/* ===== engine22_draw.js: held items (HOLDX) + overlays for engine22 actions. ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const hs=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
const ST=(c,w)=>{ctx.strokeStyle=c;ctx.lineWidth=w};
window.HOLDX={
 knife:(hn,nT,fT,p,bow)=>{ctx.translate(hn[0],hn[1]);ctx.rotate(-bow*1.22-.25);ctx.fillStyle='#6a4a2a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.roundRect(-5,-6,10,30,3);ctx.fill();ctx.stroke();
  ctx.fillStyle='#d6dae0';ctx.beginPath();ctx.moveTo(-6,-6);ctx.lineTo(6,-6);ctx.quadraticCurveTo(10,-40,2,-66);ctx.lineTo(-6,-10);ctx.closePath();ctx.fill();ctx.stroke()},
 sickle:(hn,nT,fT,p,bow)=>{ctx.translate(hn[0],hn[1]);ctx.rotate(-bow*1.22-.1);ST(OUT,11);ctx.beginPath();ctx.moveTo(0,26);ctx.lineTo(0,-30);ctx.stroke();ST('#7a5a32',6);ctx.beginPath();ctx.moveTo(0,26);ctx.lineTo(0,-30);ctx.stroke();
  ctx.fillStyle='#cfd4da';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(0,-30);ctx.bezierCurveTo(46,-40,70,-10,62,26);ctx.bezierCurveTo(56,-6,34,-20,0,-20);ctx.closePath();ctx.fill();ctx.stroke()},
 spade:(hn,nT,fT,p,bow)=>{ctx.translate(hn[0],hn[1]);ctx.rotate(-bow*1.22+.12);for(const [c,w] of [[OUT,12],['#8a6a3a',7]]){ST(c,w);ctx.beginPath();ctx.moveTo(-2,-130);ctx.lineTo(4,150);ctx.stroke()}
  ctx.fillStyle='#9aa0a8';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-18,150);ctx.lineTo(26,150);ctx.lineTo(18,196);ctx.lineTo(4,206);ctx.lineTo(-10,196);ctx.closePath();ctx.fill();ctx.stroke()},
 torch:(hn,nT,fT,p,bow)=>{ctx.translate(hn[0],hn[1]);ctx.rotate(-bow*1.22);for(const [c,w] of [[OUT,12],['#7a5a32',7]]){ST(c,w);ctx.beginPath();ctx.moveTo(0,50);ctx.lineTo(0,-60);ctx.stroke()}
  const t=p.ct||0,fl=1+.12*Math.sin(t*17);const g=ctx.createRadialGradient(0,-90,4,0,-90,52*fl);g.addColorStop(0,'rgba(255,240,150,.95)');g.addColorStop(.5,'rgba(255,150,40,.8)');g.addColorStop(1,'rgba(255,90,10,0)');ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(0,-90,34*fl,56*fl,0,0,7);ctx.fill()},
 shofar:(hn,nT,fT,p,bow)=>{ctx.translate(hn[0],hn[1]);ctx.rotate(-.3);ctx.fillStyle='#d8c08a';ctx.strokeStyle=OUT;ctx.lineWidth=3.2;ctx.beginPath();ctx.moveTo(-4,-8);ctx.bezierCurveTo(30,-16,70,-16,96,26);ctx.lineTo(80,40);ctx.bezierCurveTo(60,4,28,2,-4,10);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#8a6a3a';ctx.beginPath();ctx.ellipse(94,32,13,18,.6,0,7);ctx.fill();ctx.stroke()},
 harp:(hn,nT,fT,p,bow)=>{const cx=(hn[0]+fT[0])/2+6,cy=(hn[1]+fT[1])/2-10;ctx.translate(cx,cy);ctx.fillStyle='#b0803a';ctx.strokeStyle=OUT;ctx.lineWidth=3.2;ctx.beginPath();ctx.moveTo(-34,60);ctx.lineTo(-34,-52);ctx.quadraticCurveTo(0,-84,34,-52);ctx.lineTo(34,-30);ctx.lineTo(-20,60);ctx.closePath();ctx.fill();ctx.stroke();
  ST('rgba(250,240,200,.9)',1.8);for(let i=0;i<5;i++){const x=-26+i*11;ctx.beginPath();ctx.moveTo(x,-50+i*4);ctx.lineTo(x-4+i*3,58-i*4);ctx.stroke()}},
 pen:(hn,nT,fT,p,bow)=>{ctx.save();ctx.translate(hn[0],hn[1]);ST(OUT,6);ctx.beginPath();ctx.moveTo(0,10);ctx.lineTo(20,-32);ctx.stroke();ST('#e8d6a8',3);ctx.beginPath();ctx.moveTo(0,10);ctx.lineTo(20,-32);ctx.stroke();ctx.restore();
  ctx.translate(fT[0]+4,fT[1]-12);ctx.fillStyle='#d9b98a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.roundRect(-34,-44,74,64,5);ctx.fill();ctx.stroke();ST('rgba(90,60,30,.6)',2);for(let i=0;i<4;i++){ctx.beginPath();ctx.moveTo(-24,-30+i*13);ctx.lineTo(30-(i%2)*10,-30+i*13);ctx.stroke()}},
 sack:(hn,nT,fT,p,bow)=>{ctx.translate(hn[0]-6,hn[1]-34);ctx.fillStyle='#c9a66b';ctx.strokeStyle=OUT;ctx.lineWidth=3.4;ctx.beginPath();ctx.moveTo(-26,-34);ctx.bezierCurveTo(-60,-20,-58,40,-18,48);ctx.lineTo(26,48);ctx.bezierCurveTo(62,40,60,-20,28,-34);ctx.quadraticCurveTo(0,-50,-26,-34);ctx.closePath();ctx.fill();ctx.stroke();
  ST('#7a5a32',5);ctx.beginPath();ctx.moveTo(-24,-32);ctx.quadraticCurveTo(0,-20,26,-32);ctx.stroke()},
 wheat:(hn,nT,fT,p,bow)=>{ctx.translate(hn[0],hn[1]);for(let i=0;i<7;i++){const a=-.5+i*.17;ctx.save();ctx.rotate(a);ST('#b8913a',3);ctx.beginPath();ctx.moveTo(0,20);ctx.lineTo(0,-100);ctx.stroke();ctx.fillStyle='#e2b84a';for(let j=0;j<5;j++){ctx.beginPath();ctx.ellipse(j%2?5:-5,-100+j*-9,4,8,0,0,7);ctx.fill()}ctx.restore()}},
 bread2:(hn,nT,fT,p,bow)=>{for(const [h,f] of [[hn,1],[fT,-1]]){ctx.save();ctx.translate(h[0]+f*4,h[1]-6);ctx.fillStyle='#d8a85a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,0,30,17,f*.25,0,Math.PI*1.15);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#f0d08a';ctx.beginPath();ctx.ellipse(0,0,24,10,f*.25,Math.PI*1.15,Math.PI*2.1);ctx.fill();ctx.restore()}}
};
const _pp=person;
person=function(o,p){_pp.call(this,o,p);const E=p.__e22;if(!E)return;const M0=ctx.getTransform();
 const fs=p.face>=0?1:-1,bt=Math.abs(p.face),bow=(p.bow||0)+(o.stoop||0),sit=p.sit||0,hsz=o.head||1,t=p.ct||0;
 ctx.save();if(p.kn>.02&&!E.lying){ctx.translate(p.x,p.y);ctx.scale(1,1-.17*p.kn);ctx.translate(-p.x,-p.y)}
 ctx.translate(p.x,p.y);ctx.scale(p.s*fs,p.s);if(p.rot)ctx.rotate(p.rot);ctx.scale(o.w||1,o.h||1);
 const upper=fn=>{ctx.save();ctx.translate(-bow*34+bt*6,-198+sit*108+(p.breath||0)*2);ctx.rotate(bow*1.22);fn();ctx.restore()};
 const head=fn=>upper(()=>{ctx.translate((p.look||0)*4+bt*7,-212-(hsz-1)*50);ctx.rotate((p.tilt||0)-bow*.25);ctx.scale(hsz,hsz);fn()});
 const ar=p.armN||[60,-30];
 let zq=null;if(E.zzz>.05)head(()=>{const m=ctx.getTransform(),q=M0.inverse().transformPoint(new DOMPoint(m.e,m.f));zq=[q.x,q.y]});
 if(E.rope>.05)upper(()=>{ST(OUT,7);ctx.beginPath();ctx.moveTo(ar[0],ar[1]+8);ctx.quadraticCurveTo(ar[0]-120,ar[1]+120,-260,200);ctx.stroke();ST('#a07a44',3.5);ctx.beginPath();ctx.moveTo(ar[0],ar[1]+8);ctx.quadraticCurveTo(ar[0]-120,ar[1]+120,-260,200);ctx.stroke()});
 if(E.dirt>.1){for(let i=0;i<7;i++){const u=((t*2.2+i/7)%1);ctx.fillStyle=`rgba(110,80,50,${.8*(1-u)*E.dirt})`;ctx.beginPath();ctx.arc(150+Math.sin(i*3.1)*28+u*40,-8-u*90*(.6+hs(i)),5+hs(i+2)*4,0,7);ctx.fill()}ctx.fillStyle='rgba(110,80,50,.9)';ctx.beginPath();ctx.ellipse(160,-2,46,12,0,Math.PI,0);ctx.fill();ST(OUT,2.5);ctx.stroke()}
 if(E.seed!==undefined){const tt=E.seed;upper(()=>{ctx.fillStyle='#5a3a1a';for(let i=0;i<4;i++){const u=cl((tt-.3-i*.25)/.5,0,1);if(u>0&&u<1){ctx.beginPath();ctx.arc(ar[0]+u*10,ar[1]+u*(196-ar[1]),3.5,0,7);ctx.fill()}}});
  const g=sm((tt-1)/1.6);if(g>0){ctx.fillStyle='rgba(100,70,40,.9)';ctx.beginPath();ctx.ellipse(130,-2,30,8,0,0,7);ctx.fill();ST('#4a9a3a',5);ctx.beginPath();ctx.moveTo(130,-4);ctx.quadraticCurveTo(128,-60*g,134,-110*g);ctx.stroke();ctx.fillStyle='#6cc050';ctx.beginPath();ctx.ellipse(116,-84*g,24*g,11*g,-.5,0,7);ctx.fill();ctx.beginPath();ctx.ellipse(154,-104*g,24*g,11*g,.5,0,7);ctx.fill()}}
 if(E.reap!==undefined){const tt=E.reap;for(let i=0;i<6;i++){const x=120+i*26,fall=sm((tt-.5-i*.35)/.7);ctx.save();ctx.translate(x,-2);ctx.rotate(fall*(1.4+hs(i)*.2));ST('#b8913a',3.4);ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,-84);ctx.stroke();ctx.fillStyle='#e2b84a';for(let j=0;j<4;j++){ctx.beginPath();ctx.ellipse(j%2?4:-4,-84-j*8,3.6,7,0,0,7);ctx.fill()}ctx.restore()}}
 if(E.crate>.05){upper(()=>{const cx=ar[0]+16+Math.sin(t*6)*2;ctx.globalAlpha=E.crate;ctx.fillStyle='#b9b2a2';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;const y0=ar[1]-70;ctx.beginPath();ctx.roundRect(cx,y0,130,198-y0,4);ctx.fill();ctx.stroke();ST('rgba(60,50,36,.55)',2.5);for(let y=y0+50;y<198;y+=50){ctx.beginPath();ctx.moveTo(cx,y);ctx.lineTo(cx+130,y);ctx.stroke()}ctx.beginPath();ctx.moveTo(cx+65,y0);ctx.lineTo(cx+65,198);ctx.stroke();ctx.globalAlpha=1})}
 if(E.curtain!==undefined){const f=E.curtain,cx=330;for(const sg of [-1,1]){ctx.fillStyle='#8a2a2a';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;const x0=cx+sg*(10+f*105);ctx.beginPath();ctx.moveTo(x0,-440);ctx.lineTo(x0+sg*95,-440);ctx.lineTo(x0+sg*95,0);ctx.lineTo(x0,0);ctx.closePath();ctx.fill();ctx.stroke();ST('rgba(60,10,10,.6)',2.5);for(let i=1;i<4;i++){ctx.beginPath();ctx.moveTo(x0+sg*i*24,-440);ctx.lineTo(x0+sg*i*24,0);ctx.stroke()}}}
 if(E.knock){upper(()=>{ST('rgba(255,255,255,.9)',3);for(let i=0;i<3;i++){const a=-.9+i*.6;ctx.beginPath();ctx.moveTo(ar[0]+26+Math.cos(a)*14,ar[1]+Math.sin(a)*14);ctx.lineTo(ar[0]+26+Math.cos(a)*30,ar[1]+Math.sin(a)*30);ctx.stroke()}})}
 if(E.glow>.05){upper(()=>{const g=ctx.createRadialGradient(10,-120,10,10,-120,190);g.addColorStop(0,`rgba(255,235,150,${.2*E.glow})`);g.addColorStop(1,'rgba(255,220,120,0)');ctx.fillStyle=g;ctx.fillRect(-200,-330,420,420);ctx.fillStyle=`rgba(255,240,170,${.95*E.glow})`;for(let i=0;i<8;i++){const u=((t*.6+i/8)%1);ctx.beginPath();ctx.arc(Math.sin(i*2.7)*90,60-u*300,3.2*(1-u)+1,0,7);ctx.fill()}})}
 if(E.gnd){const it=E.gnd.item;ctx.save();ctx.translate(E.gnd.x+40,0);ctx.scale(1,1);
  if(it==='jar'||it==='jaroil'){if(window.jarP)jarP(0,0,.8,0)}else if(it==='bowl'){if(window.bowlP)bowlP(0,-8,1)}else if(it==='bread'){if(window.loafP)loafP(0,-6)}else if(it==='cup'){if(window.cupP)cupP(0,-6)}
  else if(window.HOLDX&&HOLDX[it]&&it==='sack'){HOLDX.sack([0,70],[0,0],[0,0],p,0)}
  else{ctx.fillStyle='#b99a64';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,-12,26,14,0,0,7);ctx.fill();ctx.stroke()}ctx.restore()}
 ctx.restore();
 if(zq){ctx.save();ctx.fillStyle='rgba(70,80,160,.9)';ctx.strokeStyle='rgba(255,255,255,.8)';ctx.lineWidth=3;for(let i=0;i<3;i++){const u=((t*.5+i/3)%1);ctx.globalAlpha=Math.sin(u*Math.PI)*E.zzz;const fz=(40+i*14)*p.s;ctx.font=`bold ${fz}px serif`;const x=zq[0]+(50+u*50+i*16)*p.s,y=zq[1]-(60+u*110)*p.s;ctx.strokeText('z',x,y);ctx.fillText('z',x,y)}ctx.restore()}};
window.ENG22.draw=1;
})();
