/* ===== engine6_tabernacle.js (2026-12-10): tabernacle props + courtyard background. Loaded after engine5. ===== */
const GOLD1='#f0c640',GOLD2='#c8962a',GOLD3='#8a5e14';
function goldG(x0,y0,x1,y1){const g=ctx.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,'#ffe58a');g.addColorStop(.5,GOLD1);g.addColorStop(1,GOLD2);return g}
function cherubP(sx,t){ // side-view golden cherub, wings raised, bowed face (sx=+1 faces right)
 ctx.save();ctx.scale(sx,1);ctx.fillStyle=goldG(-30,-120,30,0);ctx.strokeStyle=OUT;ctx.lineWidth=3;
 ctx.beginPath();ctx.moveTo(-16,0);ctx.lineTo(-12,-48);ctx.quadraticCurveTo(-14,-80,2,-86);ctx.quadraticCurveTo(22,-84,22,-66);ctx.lineTo(14,-50);ctx.lineTo(18,0);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.beginPath();ctx.arc(8,-92,15,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle=OUT;ctx.beginPath();ctx.arc(14,-94,2.2,0,7);ctx.fill();
 const fl=Math.sin(t*2)*.03;
 for(const k of [0,1]){ctx.fillStyle=k?GOLD2:goldG(-60,-200,0,-20);ctx.beginPath();ctx.moveTo(-8,-62);
  ctx.bezierCurveTo(-70-k*14,-96-k*8,-86-k*10,-170+fl*100,-30-k*6,-206+k*10);ctx.bezierCurveTo(-34,-150,-12,-110,6,-72);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.strokeStyle='rgba(120,80,10,.55)';ctx.lineWidth=2;for(let i=1;i<4;i++){ctx.beginPath();ctx.moveTo(-10-i*5,-70-i*10);ctx.quadraticCurveTo(-48-k*8,-110-i*14,-34-k*5,-186+i*4);ctx.stroke()}ctx.strokeStyle=OUT;ctx.lineWidth=3}
 ctx.restore()}
function arkP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 if(g>0){const r=ctx.createRadialGradient(0,-120,10,0,-120,360);r.addColorStop(0,`rgba(255,235,150,${.75*g})`);r.addColorStop(1,'rgba(255,200,80,0)');ctx.fillStyle=r;ctx.fillRect(-380,-500,760,700)}
 ctx.fillStyle='rgba(40,20,0,.28)';ell(0,6,190,14);
 // carrying poles + rings
 ctx.strokeStyle='#6a4a22';ctx.lineWidth=9;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-232,-14);ctx.lineTo(232,-14);ctx.stroke();ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-232,-20);ctx.lineTo(232,-20);ctx.moveTo(-232,-8);ctx.lineTo(232,-8);ctx.stroke();
 // chest
 ctx.fillStyle=goldG(-160,-100,160,0);ctx.strokeStyle=OUT;ctx.lineWidth=4;rr(-160,-100,320,92,8);ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(120,80,10,.6)';ctx.lineWidth=3;for(const yy of [-80,-52,-28]){ctx.beginPath();ctx.moveTo(-148,yy);ctx.lineTo(148,yy);ctx.stroke()}
 ctx.fillStyle=GOLD2;ctx.strokeStyle=OUT;ctx.lineWidth=3;for(const xx of [-146,146]){ctx.beginPath();ctx.arc(xx,-18,9,0,7);ctx.fill();ctx.stroke()}
 // mercy seat lid + cherubim
 ctx.fillStyle=goldG(-170,-116,170,-96);ctx.strokeStyle=OUT;ctx.lineWidth=4;rr(-172,-118,344,22,6);ctx.fill();ctx.stroke();
 ctx.save();ctx.translate(-100,-114);cherubP(1,t);ctx.restore();ctx.save();ctx.translate(100,-114);cherubP(-1,t);ctx.restore();
 ctx.restore()}
function tabtableP(x,y,s,g){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.25)';ell(0,6,130,10);
 ctx.fillStyle=goldG(-120,-130,120,-110);ctx.strokeStyle=OUT;ctx.lineWidth=3.5;
 for(const sx of [-1,1]){rr(sx*98-8,-112,16,112,4);ctx.fill();ctx.stroke()}
 rr(-124,-130,248,20,6);ctx.fill();ctx.stroke();
 const n=Math.round(12*Math.max(0,Math.min(1,g)));
 for(let i=0;i<n;i++){const r=i<6?0:1,c=i%6;ctx.fillStyle=r?'#d9a85a':'#e6b96a';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;rr(-100+c*34,-168-r*30,30,26,9);ctx.fill();ctx.stroke()}
 ctx.restore()}
function baltarP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.28)';ell(0,6,120,12);
 ctx.strokeStyle='#6a4a22';ctx.lineWidth=8;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-150,-34);ctx.lineTo(150,-34);ctx.stroke();
 ctx.fillStyle='#b4783a';ctx.strokeStyle=OUT;ctx.lineWidth=4;rr(-92,-108,184,106,6);ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(60,30,10,.55)';ctx.lineWidth=3;for(let i=-70;i<=70;i+=28){ctx.beginPath();ctx.moveTo(i,-100);ctx.lineTo(i,-10);ctx.stroke()}
 ctx.fillStyle='#c98a48';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;for(const sx of [-1,1]){ctx.beginPath();ctx.moveTo(sx*92,-108);ctx.lineTo(sx*92,-142);ctx.lineTo(sx*76,-108);ctx.closePath();ctx.fill();ctx.stroke()}
 if(g>0){for(const [dx,s2] of [[-30,1],[8,1.3],[40,.9]])flame(dx,-112,s2*g,t+dx,1)}
 ctx.restore()}
function yarnsP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,190,12);
 const cols=[['#2f5fa8','#4f86d6'],['#6a3a98','#8c5cc0'],['#c02830','#e04a50'],['#f4eedc','#fffaf0']];
 cols.forEach((c,i)=>{const cx=-135+i*90;ctx.fillStyle=c[0];ctx.strokeStyle=OUT;ctx.lineWidth=3.5;rr(cx-30,-72,60,70,24);ctx.fill();ctx.stroke();
  ctx.strokeStyle=c[1];ctx.lineWidth=3;for(let k=0;k<4;k++){ctx.beginPath();ctx.moveTo(cx-24,-62+k*15);ctx.quadraticCurveTo(cx,-54+k*15,cx+24,-62+k*15);ctx.stroke()}})
 ctx.restore()}
function gemsP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,6,110,10);
 ctx.fillStyle='#7a5a3a';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;rr(-100,-24,200,24,8);ctx.fill();ctx.stroke();
 [['#d03040',-66],['#2f9a5a',-22],['#3a70d8',22],['#f0c030',66]].forEach(([c,gx],i)=>{ctx.fillStyle=c;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(gx,-62);ctx.lineTo(gx+17,-42);ctx.lineTo(gx,-24);ctx.lineTo(gx-17,-42);ctx.closePath();ctx.fill();ctx.stroke();
  const sp=.5+.5*Math.sin(t*3+i*1.7);ctx.fillStyle=`rgba(255,255,255,${.35+.5*sp})`;ctx.beginPath();ctx.arc(gx-5,-48,3.2,0,7);ctx.fill()})
 ctx.restore()}
function acaciaP(x,y,s,g){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,4,130,10);
 ctx.fillStyle='#8a5e36';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-14,0);ctx.lineTo(-10,-110);ctx.lineTo(-34,-170);ctx.lineTo(-18,-166);ctx.lineTo(0,-130);ctx.lineTo(20,-176);ctx.lineTo(32,-168);ctx.lineTo(12,-108);ctx.lineTo(16,0);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#5e8a3e';for(const [cx,cy,rx] of [[-20,-196,84],[50,-180,64],[-84,-168,54]]){ctx.beginPath();ctx.ellipse(cx,cy,rx,28,0,0,7);ctx.fill();ctx.stroke()}
 ctx.restore()}
function planksP(x,y,s,g){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.22)';ell(0,4,150,10);
 for(let i=0;i<5;i++){const px=-110+i*56;ctx.fillStyle=['#a8743e','#966535','#b68146'][i%3];ctx.strokeStyle=OUT;ctx.lineWidth=3.5;rr(px-20,-210,40,210,5);ctx.fill();ctx.stroke();
  ctx.fillStyle=goldG(px-20,-210,px+20,-190);rr(px-20,-210,40,16,4);ctx.fill();ctx.stroke()}
 ctx.restore()}
function bgTabernacle(T,cam,o){const night=o.sky==='night';
 skyX(T,{sky:o.sky||'day',sx:o.sx||420,sy:o.sy||300});
 hillLayer(cam,.1,640,50,night?'#2a2040':'#d6b8a0',3,night?0:1);
 const gg=ctx.createLinearGradient(0,700,0,H);if(night){gg.addColorStop(0,'#3a2c3c');gg.addColorStop(1,'#1d1520')}else{gg.addColorStop(0,'#dcc08a');gg.addColorStop(1,'#a07a46')}
 ctx.fillStyle=gg;ctx.fillRect(-800,700,W+2400,H);
 const R=rng(31);for(let i=0;i<9;i++)rock(R()*W,760+R()*300,.3+R()*.5,night?'#3a2e44':'#bb9a72');
 // the Tent: goat-hair roof over blue/purple/scarlet linen, at the back of a white-curtained courtyard
 const tx=o.tx||1180,tb=o.dim?800:800;
 ctx.save();ctx.translate(cam*-.04,0);
 const ex=o.open?0:1;
 ctx.fillStyle=night?'#2a2430':'#4a3a30';ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(tx-360,tb);ctx.lineTo(tx-360,tb-190);ctx.lineTo(tx-300,tb-218);ctx.lineTo(tx+300,tb-218);ctx.lineTo(tx+360,tb-190);ctx.lineTo(tx+360,tb);ctx.closePath();ctx.fill();ctx.stroke();
 const bands=['#2f5fa8','#6a3a98','#c02830','#f4eedc'];for(let i=0;i<8;i++){ctx.fillStyle=bands[i%4];ctx.globalAlpha=night?.45:.9;ctx.fillRect(tx-352+i*88,tb-186,88,186);ctx.globalAlpha=1}
 ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.strokeRect(tx-352,tb-186,704,186);
 ctx.fillStyle=night?'#17121c':'#2a1c28';rr(tx-70,tb-150,140,150,6);ctx.fill();ctx.stroke(); // entrance veil
 ctx.fillStyle='rgba(255,220,120,.18)';if(o.glow!==0){const r=ctx.createRadialGradient(tx,tb-120,10,tx,tb-120,420);r.addColorStop(0,`rgba(255,230,140,${.55})`);r.addColorStop(1,'rgba(255,200,80,0)');ctx.fillStyle=r;ctx.fillRect(tx-440,tb-520,880,700)}
 ctx.restore();
 // courtyard fence: white linen on bronze posts
 ctx.save();ctx.translate(cam*-.02,0);const fy=870;
 ctx.fillStyle=night?'rgba(180,176,200,.55)':'rgba(250,246,234,.96)';ctx.strokeStyle=OUT;ctx.lineWidth=4;
 for(const [a,b] of [[tx-560,tx-120],[tx+120,tx+560]]){ctx.beginPath();ctx.rect(a,fy-110,b-a,110);ctx.fill();ctx.stroke()}
 ctx.strokeStyle='rgba(90,80,70,.35)';ctx.lineWidth=2;for(let x=tx-560;x<tx+560;x+=22){if(x>tx-120&&x<tx+120)continue;ctx.beginPath();ctx.moveTo(x,fy-108);ctx.lineTo(x,fy-2);ctx.stroke()}
 ctx.fillStyle='#b4783a';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;for(let x=tx-560;x<=tx+560;x+=110){if(x>tx-120&&x<tx+120)continue;rr(x-6,fy-130,12,134,4);ctx.fill();ctx.stroke()}
 ctx.restore();
 if(night){ctx.fillStyle='rgba(8,6,20,.28)';ctx.fillRect(-800,-400,W+2400,H+800)}
}
(function(){const _dp=drawProp,_bf=bgFamily;
 drawProp=function(p,st,t){switch(p.t){
  case 'ark':arkP(st.x,st.y,st.s,p.g===undefined?0:st.g,t);return;
  case 'tabtable':tabtableP(st.x,st.y,st.s,p.g===undefined?1:st.g);return;
  case 'baltar':baltarP(st.x,st.y,st.s,p.fire===undefined?0:(typeof p.fire==='number'&&!Array.isArray(p.fire)?p.fire:st.fire||1),t);return;
  case 'yarns':yarnsP(st.x,st.y,st.s,t);return;
  case 'gems':gemsP(st.x,st.y,st.s,t);return;
  case 'acacia':acaciaP(st.x,st.y,st.s,st.g);return;
  case 'planks':planksP(st.x,st.y,st.s,st.g);return}
  return _dp(p,st,t)};
 bgFamily=function(kind,T,cam,o){if(kind==='tabernacle'){bgTabernacle(T,cam,o||{});return}return _bf(kind,T,cam,o)};
})();
