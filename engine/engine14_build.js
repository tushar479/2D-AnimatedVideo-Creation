/* ===== engine14_build.js (2026-12-16): Day 25 props. lampstand (gold, 7 flames, g=glow), laver (bronze basin on stand), tabframe (tabernacle seen from front: g=0..1 builds frames, then linen, then goat-hair roof), courtyard (white linen fence on silver posts, g=0..1), glorycloud (cloud over the tent with gold light, g=0..1), linen (stack of folded blue/purple/red curtains) ===== */
function lampstandP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.25)';ell(0,6,90,11);
 if(g>0){const r=ctx.createRadialGradient(0,-170,10,0,-170,260);r.addColorStop(0,`rgba(255,215,120,${.5*g})`);r.addColorStop(1,'rgba(255,215,120,0)');ctx.fillStyle=r;ctx.fillRect(-280,-440,560,520)}
 const G1='#f0c030',G2='#c8971a';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle=G2;
 ctx.beginPath();ctx.moveTo(-50,0);ctx.lineTo(50,0);ctx.lineTo(26,-30);ctx.lineTo(-26,-30);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.lineCap='round';ctx.strokeStyle=OUT;ctx.lineWidth=16;ctx.beginPath();ctx.moveTo(0,-28);ctx.lineTo(0,-250);ctx.stroke();ctx.strokeStyle=G1;ctx.lineWidth=9;ctx.beginPath();ctx.moveTo(0,-28);ctx.lineTo(0,-250);ctx.stroke();
 for(const k of[1,2,3]){const w=k*36,h=-170-k*12;for(const sg of[-1,1]){ctx.strokeStyle=OUT;ctx.lineWidth=14;ctx.beginPath();ctx.moveTo(0,-70);ctx.quadraticCurveTo(sg*w,-60,sg*w,h);ctx.stroke();ctx.strokeStyle=G1;ctx.lineWidth=7;ctx.stroke()}}
 ctx.fillStyle=G2;ctx.strokeStyle=OUT;ctx.lineWidth=3;for(const[bx,by]of[[0,-250],[-36,-182],[36,-182],[-72,-206],[72,-206],[-108,-230],[108,-230]]){rr(bx-11,by-2,22,12,4);ctx.fill();ctx.stroke();
  if(g>0){const fl=.85+Math.sin(t*11+bx)*.15;ctx.fillStyle=`rgba(255,170,50,${.95*g})`;ctx.beginPath();ctx.moveTo(bx-7,by-3);ctx.quadraticCurveTo(bx-9,by-26*fl,bx,by-38*fl);ctx.quadraticCurveTo(bx+9,by-26*fl,bx+7,by-3);ctx.closePath();ctx.fill();ctx.fillStyle=`rgba(255,240,170,${g})`;ctx.beginPath();ctx.ellipse(bx,by-12,3.2,8*fl,0,0,7);ctx.fill();ctx.fillStyle=G2}}
 ctx.restore()}
function laverP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.25)';ell(0,6,110,11);
 const B1='#c27a38',B2='#8e5424';ctx.strokeStyle=OUT;ctx.lineWidth=4.5;ctx.fillStyle=B2;ctx.beginPath();ctx.moveTo(-44,0);ctx.lineTo(44,0);ctx.lineTo(24,-100);ctx.lineTo(-24,-100);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle=B1;ctx.beginPath();ctx.moveTo(-100,-104);ctx.quadraticCurveTo(-92,-40+(-40),0,-40-60+0);ctx.closePath();
 ctx.beginPath();ctx.ellipse(0,-112,104,24,0,0,7);ctx.fillStyle=B2;ctx.fill();ctx.stroke();
 ctx.beginPath();ctx.moveTo(-100,-112);ctx.quadraticCurveTo(-96,-60,-56,-52);ctx.lineTo(56,-52);ctx.quadraticCurveTo(96,-60,100,-112);ctx.closePath();ctx.fillStyle=B1;ctx.fill();ctx.stroke();
 ctx.beginPath();ctx.ellipse(0,-112,100,20,0,0,7);ctx.fillStyle='#6fb4d8';ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.5)';ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(-10+Math.sin(t*2)*6,-112,40,7,0,0,Math.PI*1.2);ctx.stroke();
 ctx.restore()}
function courtyardP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.2)';ell(0,6,420,12);
 const n=9,W=840,gx=-W/2;const k=Math.max(0,Math.min(1,g));
 for(let i=0;i<n;i++){const u=i/(n-1);if(u>k+.001)continue;const px=gx+u*W;ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='#d8dde4';rr(px-6,-150,12,150,3);ctx.fill();ctx.stroke();ctx.fillStyle='#c8971a';ctx.beginPath();ctx.arc(px,-154,8,0,7);ctx.fill();ctx.stroke();
  if(i<n-1&&u+1/(n-1)<=k+.001){const nx=px+W/(n-1);ctx.fillStyle='#f4efe4';ctx.beginPath();ctx.moveTo(px+6,-142);ctx.quadraticCurveTo((px+nx)/2,-132+Math.sin(t*1.5+i)*3,nx-6,-142);ctx.lineTo(nx-6,-8);ctx.quadraticCurveTo((px+nx)/2,-2,px+6,-8);ctx.closePath();ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(120,100,80,.25)';ctx.lineWidth=2;for(let q=1;q<5;q++){const lx=px+6+q*(W/(n-1)-12)/5;ctx.beginPath();ctx.moveTo(lx,-136);ctx.lineTo(lx,-12);ctx.stroke()}}}
 ctx.restore()}
function tabframeP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,330,14);
 const k=Math.max(0,Math.min(1,g));const fr=Math.min(1,k/.45),ln=Math.max(0,Math.min(1,(k-.4)/.3)),rf=Math.max(0,Math.min(1,(k-.7)/.3));
 const N=7,W=560;
 if(fr>0){for(let i=0;i<N;i++){const u=i/(N-1);if(u>fr+.001)continue;const px=-W/2+u*W,hh=230*Math.min(1,(fr-u+1/N)*N);ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='#d6a040';rr(px-18,-hh,36,hh,3);ctx.fill();ctx.stroke();ctx.fillStyle='#c8971a';rr(px-24,-12,48,12,3);ctx.fill();ctx.stroke()}
  ctx.fillStyle='#d6a040';ctx.strokeStyle=OUT;ctx.lineWidth=3;if(fr>.5)for(const yy of[-170,-110,-50]){ctx.beginPath();ctx.rect(-W/2,yy,W*Math.min(1,(fr-.2)*1.2),9);ctx.fill();ctx.stroke()}}
 if(ln>0){const cols=['#3a64b4','#7a3a98','#b8302e'];const w=W/N*1.02;for(let i=0;i<N;i++){const u=i/(N-1);if(u>ln+.001)continue;ctx.fillStyle=cols[i%3];ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.globalAlpha=.9;rr(-W/2+u*W-w/2+4,-224,w-8,212,5);ctx.fill();ctx.stroke();ctx.fillStyle='rgba(240,200,60,.8)';ctx.beginPath();ctx.arc(-W/2+u*W,-170,10,0,7);ctx.fill();ctx.globalAlpha=1}}
 if(rf>0){ctx.fillStyle='#4a3a2e';ctx.strokeStyle=OUT;ctx.lineWidth=4.5;const rw=W/2+50,top=-224-80*rf;ctx.beginPath();ctx.moveTo(-rw*rf-0,-218);ctx.lineTo(-rw*rf+20,top);ctx.lineTo(rw*rf-20,top);ctx.lineTo(rw*rf,-218);ctx.closePath();ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(20,10,0,.4)';ctx.lineWidth=2;for(let q=-3;q<=3;q++){ctx.beginPath();ctx.moveTo(q*70*rf,top+2);ctx.lineTo(q*74*rf,-220);ctx.stroke()}}
 ctx.restore()}
function glorycloudP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);g=Math.max(0,Math.min(1,g));if(g<=0){ctx.restore();return}
 const r=ctx.createRadialGradient(0,-170,30,0,-170,560);r.addColorStop(0,`rgba(255,240,180,${.75*g})`);r.addColorStop(.5,`rgba(255,215,120,${.3*g})`);r.addColorStop(1,'rgba(255,215,120,0)');ctx.fillStyle=r;ctx.fillRect(-620,-760,1240,860);
 ctx.save();ctx.globalCompositeOperation='screen';for(let i=0;i<9;i++){const a=-Math.PI/2+(i-4)*.2;ctx.fillStyle=`rgba(255,235,170,${.13*g})`;ctx.beginPath();ctx.moveTo(0,-250);ctx.lineTo(Math.cos(a-.05)*820,-250+Math.sin(a-.05)*820);ctx.lineTo(Math.cos(a+.05)*820,-250+Math.sin(a+.05)*820);ctx.closePath();ctx.fill()}ctx.restore();
 for(let i=0;i<16;i++){const u=i/16,cx=-300+u*600+Math.sin(t*.4+i)*14,cy=-300-(i%3)*34-Math.sin(u*Math.PI)*70+Math.cos(t*.5+i*2)*6,rr0=70+(i*29%50);const gr=ctx.createRadialGradient(cx,cy,5,cx,cy,rr0);gr.addColorStop(0,`rgba(255,252,240,${.95*g})`);gr.addColorStop(1,`rgba(235,228,215,0)`);ctx.fillStyle=gr;ctx.beginPath();ctx.arc(cx,cy,rr0,0,7);ctx.fill()}
 for(let i=0;i<30;i++){const u=(t*.18+i/30)%1,px=-260+(i*53%520),py=-250-u*260;ctx.globalAlpha=Math.max(0,(1-u))*g;ctx.fillStyle='#fff2b0';ctx.beginPath();ctx.arc(px,py,2+(i%3),0,7);ctx.fill()}
 ctx.globalAlpha=1;ctx.restore()}
function linenP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,130,11);const cols=['#3a64b4','#7a3a98','#b8302e','#f4efe4'];ctx.strokeStyle=OUT;ctx.lineWidth=4;
 for(let i=0;i<4;i++){ctx.fillStyle=cols[i];rr(-110+i*6,-30-i*34,220-i*12,32,10);ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.25)';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-90+i*6,-18-i*34);ctx.lineTo(90-i*6,-18-i*34);ctx.stroke();ctx.strokeStyle=OUT;ctx.lineWidth=4}
 ctx.restore()}
(function(){const _dp=drawProp;drawProp=function(p,st,t){const g=p.g===undefined?1:st.g;switch(p.t){
 case 'lampstand':lampstandP(st.x,st.y,st.s,g,t);return;
 case 'laver':laverP(st.x,st.y,st.s,g,t);return;
 case 'courtyard':courtyardP(st.x,st.y,st.s,g,t);return;
 case 'tabframe':tabframeP(st.x,st.y,st.s,g,t);return;
 case 'glorycloud':glorycloudP(st.x,st.y,st.s,g,t);return;
 case 'linen':linenP(st.x,st.y,st.s,g,t);return}
 return _dp(p,st,t)};window.ENG14={v:'14.0'}})();
