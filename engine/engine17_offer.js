/* ===== engine17_offer.js (2026-12-17): Day 26 props. doves (two white doves in a small woven cage, g=1; g=2 no cage), saltbowl (bowl of salt crystals), ashpan (pan of grey ash with a shovel) ===== */
function doveD(x,y,s,fl,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=OUT;ctx.lineWidth=3.5;ctx.fillStyle='#fbfaf6';
 const b=Math.sin(t*3+x)*2;ctx.beginPath();ctx.ellipse(0,-30+b,30,22,-.1,0,7);ctx.fill();ctx.stroke();
 ctx.beginPath();ctx.arc(26,-48+b,13,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e0a040';ctx.beginPath();ctx.moveTo(37,-50+b);ctx.lineTo(48,-46+b);ctx.lineTo(37,-43+b);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#1a1410';ctx.beginPath();ctx.arc(29,-51+b,2.2,0,7);ctx.fill();
 ctx.fillStyle='#e8e6e0';ctx.beginPath();ctx.moveTo(-28,-34+b);ctx.quadraticCurveTo(-62,-26+b,-52,-8+b);ctx.quadraticCurveTo(-34,-12+b,-14,-22+b);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#e8e6e0';ctx.beginPath();ctx.moveTo(-4,-44+b);ctx.quadraticCurveTo(-8,-70+b-(fl?Math.sin(t*9)*8:0),22,-60+b);ctx.quadraticCurveTo(14,-48+b,8,-40+b);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore()}
function dovesP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,95,10);
 doveD(-34,-2,1,0,t);doveD(34,-2,.9,0,t+1);
 if(g<2){ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='rgba(190,150,90,.28)';ctx.beginPath();ctx.moveTo(-84,0);ctx.lineTo(-76,-86);ctx.quadraticCurveTo(0,-112,76,-86);ctx.lineTo(84,0);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.strokeStyle='#a07a3a';ctx.lineWidth=3;for(let i=-3;i<=3;i++){ctx.beginPath();ctx.moveTo(i*24,-96+Math.abs(i)*2);ctx.lineTo(i*26,0);ctx.stroke()}}
 ctx.restore()}
function saltbowlP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,70,9);ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='#a8683a';
 ctx.beginPath();ctx.moveTo(-60,-46);ctx.quadraticCurveTo(-54,2,0,2);ctx.quadraticCurveTo(54,2,60,-46);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#f6f3ee';ctx.beginPath();ctx.ellipse(0,-48,60,14,0,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle='#dcd8d0';for(let i=0;i<9;i++){ctx.beginPath();ctx.arc(-40+i*10,-50+Math.sin(i*2)*5,3,0,7);ctx.fill()}ctx.restore()}
function ashpanP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,100,10);ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='#8e5424';
 ctx.beginPath();ctx.moveTo(-90,-40);ctx.lineTo(-70,0);ctx.lineTo(70,0);ctx.lineTo(90,-40);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#8a8884';ctx.beginPath();ctx.ellipse(0,-40,90,16,0,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle='#6e6c68';for(let i=0;i<7;i++){ctx.beginPath();ctx.ellipse(-50+i*17,-40+Math.sin(i*3)*4,8,4,0,0,7);ctx.fill()}
 ctx.fillStyle='rgba(120,118,114,.45)';for(let i=0;i<4;i++){const u=(t*.3+i/4)%1;ctx.globalAlpha=1-u;ctx.beginPath();ctx.arc(-30+i*22+Math.sin(t+i)*6,-56-u*50,6+u*8,0,7);ctx.fill()}ctx.globalAlpha=1;ctx.restore()}
(function(){const _dp=drawProp;drawProp=function(p,st,t){const g=p.g===undefined?1:st.g;switch(p.t){case 'doves':dovesP(st.x,st.y,st.s,g,t);return;case 'saltbowl':saltbowlP(st.x,st.y,st.s,g,t);return;case 'ashpan':ashpanP(st.x,st.y,st.s,g,t);return}return _dp(p,st,t)};window.ENG17={v:'17.0'}})();
