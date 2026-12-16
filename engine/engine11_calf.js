/* ===== engine11_calf.js (2026-12-14): Day 24 props. calf (golden calf on a stone base, g=glow), brokentab (two shattered tablets + dust), earrings (heap of gold hoops, g=0..1 fills), cleft (rock face with a crack that glows, g=glow), veil (blue-grey cloth), dustp (powder cloud). Loaded after engine10. ===== */
function calfP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.25)';ell(0,6,190,14);
 const gl=g===undefined?1:g;
 if(gl>0){const r=ctx.createRadialGradient(0,-210,20,0,-210,260);r.addColorStop(0,`rgba(255,220,110,${.45*gl})`);r.addColorStop(1,'rgba(255,220,110,0)');ctx.fillStyle=r;ctx.fillRect(-280,-480,560,560)}
 // stone base
 ctx.fillStyle='#9a8a74';ctx.strokeStyle=OUT;ctx.lineWidth=4;rr(-150,-90,300,90,6);ctx.fill();ctx.stroke();ctx.fillStyle='#b4a48c';rr(-130,-110,260,28,5);ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(60,40,20,.35)';ctx.lineWidth=2;for(const k of[-60,20,90]){ctx.beginPath();ctx.moveTo(k,-82);ctx.lineTo(k+6,-8);ctx.stroke()}
 // calf body
 ctx.strokeStyle=OUT;ctx.lineWidth=4.5;const G1='#f0c030',G2='#c8971a',G3='#fff0a0';
 ctx.fillStyle=G2;for(const lx of[-76,56]){rr(lx,-190,26,86,8);ctx.fill();ctx.stroke()} // back legs
 ctx.fillStyle=G1;ctx.beginPath();ctx.moveTo(-110,-250);ctx.quadraticCurveTo(-120,-190,-84,-176);ctx.lineTo(86,-176);ctx.quadraticCurveTo(122,-196,114,-250);ctx.quadraticCurveTo(100,-296,20,-300);ctx.quadraticCurveTo(-90,-300,-110,-250);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle=G1;for(const lx of[-100,82]){rr(lx,-190,28,86,8);ctx.fill();ctx.stroke()} // front legs
 // hooves
 ctx.fillStyle='#8a6a10';for(const lx of[-76,-100,56,82]){rr(lx-2,-110,32,14,4);ctx.fill();ctx.stroke()}
 // neck + head
 ctx.fillStyle=G1;ctx.beginPath();ctx.moveTo(78,-290);ctx.quadraticCurveTo(128,-330,166,-318);ctx.quadraticCurveTo(206,-312,214,-282);ctx.quadraticCurveTo(212,-250,176,-250);ctx.quadraticCurveTo(140,-252,120,-230);ctx.lineTo(96,-240);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle=G2;ctx.beginPath();ctx.moveTo(150,-318);ctx.quadraticCurveTo(138,-352,162,-362);ctx.quadraticCurveTo(160,-340,170,-322);ctx.closePath();ctx.fill();ctx.stroke(); // horn
 ctx.beginPath();ctx.moveTo(118,-312);ctx.quadraticCurveTo(100,-346,76,-344);ctx.quadraticCurveTo(94,-326,100,-306);ctx.closePath();ctx.fill();ctx.stroke(); // ear
 ctx.fillStyle='#3a2a08';ctx.beginPath();ctx.arc(170,-296,5.5,0,7);ctx.fill();ctx.beginPath();ctx.ellipse(206,-278,5,3.5,0,0,7);ctx.fill();
 // tail
 ctx.strokeStyle=OUT;ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(-108,-250);ctx.quadraticCurveTo(-150,-240,-140,-198);ctx.stroke();ctx.strokeStyle=G2;ctx.lineWidth=4;ctx.stroke();
 // shine
 ctx.fillStyle=G3;ctx.globalAlpha=.7;ctx.beginPath();ctx.ellipse(-20,-272,60,9,-.06,0,7);ctx.fill();ctx.beginPath();ctx.ellipse(150,-310,26,5,-.3,0,7);ctx.fill();ctx.globalAlpha=1;
 const sp=.5+.5*Math.sin(t*4);ctx.fillStyle=`rgba(255,255,255,${.3+.6*sp*gl})`;ctx.beginPath();ctx.arc(30,-280,5,0,7);ctx.fill();ctx.beginPath();ctx.arc(-70,-240,3.5,0,7);ctx.fill();
 ctx.restore()}
function brokentabP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.25)';ell(0,6,190,12);
 ctx.strokeStyle=OUT;ctx.lineWidth=4;
 const piece=(px,py,rot,pts,col)=>{ctx.save();ctx.translate(px,py);ctx.rotate(rot);ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)ctx.lineTo(pts[i][0],pts[i][1]);ctx.closePath();ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(70,55,40,.55)';ctx.lineWidth=2.4;for(let k=0;k<3;k++){ctx.beginPath();ctx.moveTo(pts[0][0]+14,pts[0][1]+22+k*22);ctx.lineTo(pts[1][0]-14,pts[0][1]+24+k*22);ctx.stroke()}ctx.restore()};
 piece(-80,-4,-.12,[[-70,0],[56,0],[44,-70],[-14,-118],[-60,-92]],'#c8c0b2');
 piece(40,-6,.18,[[-48,0],[70,0],[74,-80],[20,-64],[-30,-104]],'#bdb5a6');
 piece(-6,-4,-.5,[[-30,0],[24,0],[14,-34]],'#a8a090');
 ctx.fillStyle='#a8a090';for(const [qx,qy,qr] of[[-150,-6,10],[150,-4,12],[100,-10,8],[-120,-3,7]]){ctx.beginPath();ctx.moveTo(qx-qr,qy);ctx.lineTo(qx,qy-qr*1.3);ctx.lineTo(qx+qr,qy);ctx.closePath();ctx.fill();ctx.stroke()}
 const k=g===undefined?1:g;ctx.fillStyle='rgba(210,190,150,.45)';for(let i=0;i<6;i++){const u=(t*.5+i/6)%1;ctx.globalAlpha=Math.max(0,(1-u)*.5*k);ctx.beginPath();ctx.arc(-110+i*44,-20-u*60,10+u*22,0,7);ctx.fill()}
 ctx.globalAlpha=1;ctx.restore()}
function earringsP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,130,12);
 const n=Math.max(1,Math.round(14*(g===undefined?1:g)));
 for(let i=0;i<n;i++){const row=i<7?0:1,k=row?i-7:i,cx=row?-60+k*38:-90+k*30,cy=row?-48:-14-(k%2)*4;ctx.strokeStyle=OUT;ctx.lineWidth=11;ctx.beginPath();ctx.ellipse(cx,cy,22,16,(i%3-1)*.35,0,7);ctx.stroke();ctx.strokeStyle='#f0c030';ctx.lineWidth=6;ctx.stroke()}
 const sp=.5+.5*Math.sin(t*5);ctx.fillStyle=`rgba(255,250,200,${.4+.5*sp})`;ctx.beginPath();ctx.arc(-40,-58,4,0,7);ctx.fill();ctx.beginPath();ctx.arc(60,-34,3,0,7);ctx.fill();
 ctx.restore()}
function cleftP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.25)';ell(0,6,260,14);
 const gl=g===undefined?1:g;
 // jagged cliff face, split in the middle
 ctx.strokeStyle=OUT;ctx.lineWidth=5;
 const side=(sd)=>{ctx.beginPath();ctx.moveTo(sd*22,0);ctx.lineTo(sd*34,-150);ctx.lineTo(sd*18,-260);ctx.lineTo(sd*40,-420);ctx.lineTo(sd*110,-400);ctx.lineTo(sd*150,-470);ctx.lineTo(sd*210,-380);ctx.lineTo(sd*250,-260);ctx.lineTo(sd*270,0);ctx.closePath();ctx.fillStyle=sd<0?'#8c7258':'#7a6048';ctx.fill();ctx.stroke();
  ctx.strokeStyle='rgba(50,34,20,.4)';ctx.lineWidth=3;for(const q of[[sd*90,-60,sd*130,-150],[sd*170,-30,sd*210,-130],[sd*80,-250,sd*140,-300],[sd*190,-300,sd*230,-230]]){ctx.beginPath();ctx.moveTo(q[0],q[1]);ctx.lineTo(q[2],q[3]);ctx.stroke()}ctx.strokeStyle=OUT;ctx.lineWidth=5};
 // glow behind the crack
 ctx.save();ctx.beginPath();ctx.moveTo(-22,0);ctx.lineTo(-34,-150);ctx.lineTo(-18,-260);ctx.lineTo(-40,-420);ctx.lineTo(40,-420);ctx.lineTo(18,-260);ctx.lineTo(34,-150);ctx.lineTo(22,0);ctx.closePath();
 const r=ctx.createLinearGradient(0,-420,0,0);r.addColorStop(0,`rgba(255,246,200,${.95*gl})`);r.addColorStop(1,`rgba(255,200,90,${.45*gl})`);ctx.fillStyle='#2a1c12';ctx.fill();ctx.fillStyle=r;ctx.fill();ctx.restore();
 side(-1);side(1);
 ctx.restore()}
function veilP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.2)';ell(0,6,100,9);
 // cloth hanging from a rod
 ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.fillStyle='#6a4a2a';rr(-90,-240,180,12,5);ctx.fill();ctx.stroke();
 ctx.fillStyle='#7a8fb0';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-80,-228);ctx.lineTo(80,-228);ctx.lineTo(86,-30);ctx.quadraticCurveTo(60,-18,40,-30);ctx.quadraticCurveTo(20,-42,0,-30);ctx.quadraticCurveTo(-20,-18,-40,-30);ctx.quadraticCurveTo(-60,-42,-86,-30);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(30,40,70,.45)';ctx.lineWidth=2.5;for(const k of[-52,-18,18,52]){ctx.beginPath();ctx.moveTo(k,-222);ctx.quadraticCurveTo(k+6,-120,k-2,-34);ctx.stroke()}
 ctx.fillStyle='#e8c040';ctx.strokeStyle=OUT;ctx.lineWidth=3;for(let i=0;i<7;i++){ctx.beginPath();ctx.arc(-72+i*24,-26,4,0,7);ctx.fill();ctx.stroke()}
 ctx.restore()}
function powderP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.2)';ell(0,6,110,10);
 const k=g===undefined?1:g;ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='#d8b040';ctx.beginPath();ctx.moveTo(-100,0);ctx.quadraticCurveTo(-60,-56,0,-62);ctx.quadraticCurveTo(60,-56,100,0);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#f4d870';ctx.beginPath();ctx.moveTo(-60,-12);ctx.quadraticCurveTo(-30,-48,10,-54);ctx.quadraticCurveTo(-20,-30,-30,-12);ctx.fill();
 for(let i=0;i<26;i++){const u=(t*.35+i/26)%1,px=-70+(i*37%140)+u*160*k,py=-50-u*120*k+Math.sin(u*9+i)*14;ctx.globalAlpha=Math.max(0,(1-u)*.9);ctx.fillStyle=i%3?'#f0c030':'#fff2a0';ctx.beginPath();ctx.arc(px,py,2.5+(i%3),0,7);ctx.fill()}
 ctx.globalAlpha=1;ctx.restore()}
(function(){const _dp=drawProp;drawProp=function(p,st,t){const g=p.g===undefined?1:st.g;switch(p.t){
 case 'calf':calfP(st.x,st.y,st.s,g,t);return;
 case 'brokentab':brokentabP(st.x,st.y,st.s,g,t);return;
 case 'earrings':earringsP(st.x,st.y,st.s,g,t);return;
 case 'cleft':cleftP(st.x,st.y,st.s,g,t);return;
 case 'powder':powderP(st.x,st.y,st.s,g,t);return
 case 'veil':veilP(st.x,st.y,st.s,g,t);return}
 return _dp(p,st,t)};window.ENG11={v:'11.0'}})();
