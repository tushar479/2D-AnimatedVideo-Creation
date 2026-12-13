/* ===== engine9_priest.js (2026-12-13): priestly props. ephod, breastplate (12 stones), pbell (blue robe, bells+pomegranates), goldplate (turban + HOLY TO THE LORD), incense (altar+smoke), shekel (silver coin stack). Loaded after engine8. ===== */
const GEM12=[['#d03040','#2f9a5a','#3a70d8'],['#f0c030','#7a5ac0','#e08a3a'],['#c8e8f0','#a05a30','#4a8a6a'],['#2a3a8a','#30a0a0','#c040a0']];
function ephodP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,150,12);ctx.strokeStyle=OUT;ctx.lineWidth=4;
 // apron body, bands
 const bands=['#2e78c8','#7a4ab0','#c8302a','#e8c040'];ctx.beginPath();ctx.moveTo(-90,-250);ctx.lineTo(90,-250);ctx.lineTo(110,0);ctx.lineTo(-110,0);ctx.closePath();ctx.fillStyle='#f4ecd8';ctx.fill();ctx.stroke();
 ctx.save();ctx.clip();for(let i=0;i<10;i++){ctx.fillStyle=bands[i%4];ctx.globalAlpha=.9;ctx.fillRect(-120,-250+i*27,240,13)}ctx.restore();ctx.globalAlpha=1;
 // gold belt
 ctx.fillStyle='#e0b030';rr(-104,-120,208,30,6);ctx.fill();ctx.stroke();
 // shoulder straps + onyx stones with six names each
 for(const sd of [-1,1]){ctx.fillStyle='#e8c040';ctx.beginPath();ctx.moveTo(sd*52,-250);ctx.lineTo(sd*90,-250);ctx.lineTo(sd*84,-300);ctx.lineTo(sd*48,-300);ctx.closePath();ctx.fill();ctx.stroke();
  const a=g===undefined?1:Math.min(1,g*2);ctx.fillStyle='#1a1a22';ctx.beginPath();ctx.ellipse(sd*66,-322,36,26,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e8c040';ctx.beginPath();ctx.ellipse(sd*66,-322,40,30,0,0,7);ctx.globalAlpha=.0;ctx.fill();ctx.globalAlpha=1;
  ctx.strokeStyle='#f0d070';ctx.lineWidth=2.4;for(let k=0;k<6;k++){ctx.beginPath();ctx.moveTo(sd*66-22,-336+k*6.4);ctx.lineTo(sd*66-22+30+(k%3)*4,-336+k*6.4);ctx.stroke()}ctx.strokeStyle=OUT;ctx.lineWidth=4;
  const sp=.5+.5*Math.sin(t*3+sd);ctx.fillStyle=`rgba(255,255,255,${.25+.4*sp})`;ctx.beginPath();ctx.arc(sd*66+16,-332,4,0,7);ctx.fill()}
 ctx.restore()}
function breastP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.2)';ell(0,6,130,10);
 ctx.fillStyle='#e8c040';ctx.strokeStyle=OUT;ctx.lineWidth=4;rr(-130,-310,260,320,14);ctx.fill();ctx.stroke();ctx.fillStyle='#f4ecd8';rr(-114,-294,228,288,10);ctx.fill();ctx.stroke();
 const n=g===undefined?12:Math.round(12*Math.max(0,Math.min(1,g)));let c=0;
 for(let r=0;r<4;r++)for(let k=0;k<3;k++){if(c++>=n)continue;const gx=-72+k*72,gy=-252+r*72,col=GEM12[r][k];ctx.fillStyle='#e8c040';ctx.strokeStyle=OUT;ctx.lineWidth=3;rr(gx-28,gy-28,56,56,8);ctx.fill();ctx.stroke();
  ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(gx,gy-22);ctx.lineTo(gx+22,gy);ctx.lineTo(gx,gy+22);ctx.lineTo(gx-22,gy);ctx.closePath();ctx.fill();ctx.stroke();const sp=.5+.5*Math.sin(t*3+c*1.3);ctx.fillStyle=`rgba(255,255,255,${.3+.5*sp})`;ctx.beginPath();ctx.arc(gx-7,gy-8,3.5,0,7);ctx.fill()}
 ctx.restore()}
function pbellP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.2)';ell(0,6,150,12);
 ctx.fillStyle='#2e68c0';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-60,-300);ctx.quadraticCurveTo(0,-280,60,-300);ctx.lineTo(130,-190);ctx.lineTo(110,-170);ctx.lineTo(100,-10);ctx.lineTo(-100,-10);ctx.lineTo(-110,-170);ctx.lineTo(-130,-190);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#1c4a98';ctx.beginPath();ctx.ellipse(0,-300,36,12,0,0,7);ctx.fill();ctx.stroke();
 const sw=Math.sin(t*5)*(g>.5?.18:0);
 for(let i=0;i<5;i++){const bx=-80+i*40,pom=i%2===0;ctx.save();ctx.translate(bx,-10);
  if(pom){ctx.fillStyle=['#7a4ab0','#c8302a','#e8c040'][(i/2|0)%3];ctx.beginPath();ctx.arc(0,18,20,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e8c040';ctx.beginPath();ctx.moveTo(-8,2);ctx.lineTo(0,-6);ctx.lineTo(8,2);ctx.closePath();ctx.fill();ctx.stroke()}
  else{ctx.rotate(sw*(i%4<2?1:-1));ctx.fillStyle='#f0c030';ctx.beginPath();ctx.moveTo(-6,0);ctx.lineTo(6,0);ctx.quadraticCurveTo(22,20,18,34);ctx.lineTo(-18,34);ctx.quadraticCurveTo(-22,20,-6,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#8a6a10';ctx.beginPath();ctx.arc(0,36,5,0,7);ctx.fill()}
  ctx.restore()}
 ctx.restore()}
function goldplateP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.2)';ell(0,6,130,10);
 // turban
 ctx.fillStyle='#f4ecd8';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.ellipse(0,-120,120,90,0,Math.PI,0);ctx.lineTo(120,-100);ctx.quadraticCurveTo(0,-70,-120,-100);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(120,100,70,.5)';ctx.lineWidth=3;for(let k=0;k<4;k++){ctx.beginPath();ctx.ellipse(0,-130,100-k*8,70-k*14,0,Math.PI,0);ctx.stroke()}
 ctx.strokeStyle=OUT;ctx.lineWidth=4;const a=g===undefined?1:g;ctx.fillStyle='#f0c030';ctx.globalAlpha=Math.max(.001,Math.min(1,a*1.6));rr(-100,-136,200,52,8);ctx.fill();ctx.stroke();
 ctx.fillStyle='#3a2a08';ctx.font='bold 17px Georgia,serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('HOLY TO THE LORD',0,-110);
 const sp=.5+.5*Math.sin(t*2.6);ctx.fillStyle=`rgba(255,255,255,${.15+.25*sp})`;rr(-100,-136,200,20,8);ctx.fill();ctx.globalAlpha=1;ctx.restore()}
function incenseP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,100,10);
 ctx.fillStyle='#e0b030';ctx.strokeStyle=OUT;ctx.lineWidth=4;rr(-70,-150,140,150,6);ctx.fill();ctx.stroke();rr(-84,-166,168,22,6);ctx.fill();ctx.stroke();
 for(const sd of[-1,1]){ctx.beginPath();ctx.moveTo(sd*84,-166);ctx.lineTo(sd*84,-196);ctx.lineTo(sd*70,-166);ctx.closePath();ctx.fill();ctx.stroke()}
 ctx.fillStyle='#c09020';rr(-46,-130,92,40,4);ctx.fill();ctx.stroke();
 ctx.fillStyle='#e8ece0';ctx.strokeStyle='rgba(60,50,40,.4)';ctx.lineWidth=2;const k=g===undefined?1:g;
 for(let i=0;i<9;i++){const u=(t*.4+i/9)%1,py=-176-u*210*k,px=Math.sin(u*7+i)*26*(.4+u);ctx.globalAlpha=Math.max(0,(1-u)*.6*k);ctx.beginPath();ctx.arc(px,py,12+u*30,0,7);ctx.fill()}
 ctx.globalAlpha=1;ctx.restore()}
function shekelP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.2)';ell(0,6,110,10);
 const n=Math.max(1,Math.round(5*(g===undefined?1:g)));for(let i=0;i<n;i++){const cx=-60+i*30,cy=-14-(i%2)*6;ctx.fillStyle='#d8dce4';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;ctx.beginPath();ctx.ellipse(cx,cy,34,34,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#9aa0ac';ctx.beginPath();ctx.ellipse(cx,cy,22,22,0,0,7);ctx.stroke();ctx.font='bold 20px Georgia,serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='#6a7080';ctx.fillText('½',cx,cy+1)}
 ctx.restore()}
(function(){const _dp=drawProp;drawProp=function(p,st,t){switch(p.t){
 case 'ephod':ephodP(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return;
 case 'breastplate':breastP(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return;
 case 'pbell':pbellP(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return;
 case 'goldplate':goldplateP(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return;
 case 'incense':incenseP(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return;
 case 'shekel':shekelP(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return}
 return _dp(p,st,t)};window.ENG9={v:'9.0'}})();
