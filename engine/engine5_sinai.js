/* ===== engine5_sinai.js (2026-12-08): Mount Sinai background, covenant props, label auto-fit. Loaded LAST. ===== */
function bgSinai(T,cam,o){
 const night=o.sky==='night';
 skyX(T,{sky:o.sky||'day',sx:o.sx||1500,sy:o.sy||300});
 hillLayer(cam,.1,590,60,night?'#2a2040':'#cdb0a4',1,night?0:1);
 hillLayer(cam,.2,650,50,night?'#221a36':'#b8948a',2,night?0:1);
 ctx.save();ctx.translate(cam*-.06,0);
 const R=rng(77),base=800,px=o.peakx||1180,py=o.peaky||130;
 const top=[];top.push([300,base]);
 for(let i=1;i<=9;i++){const u=i/10,x=300+(px-300)*u,y=base-(base-py)*Math.pow(u,.8)+(R()-.5)*60*(1-u*.4);top.push([x,y])}
 top.push([px,py]);
 for(let i=1;i<=10;i++){const u=i/11,x=px+(2050-px)*u,y=py+(base-py)*Math.pow(u,1.25)+(R()-.5)*56*u;top.push([x,y])}
 top.push([2050,base]);
 const g=ctx.createLinearGradient(0,py,0,base);
 if(night){g.addColorStop(0,'#3a3050');g.addColorStop(1,'#16111f')}else{g.addColorStop(0,'#c18a66');g.addColorStop(1,'#6d4838')}
 ctx.fillStyle=g;ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.lineJoin='round';
 ctx.beginPath();ctx.moveTo(300,base+40);top.forEach(p=>ctx.lineTo(p[0],p[1]));ctx.lineTo(2050,base+40);ctx.closePath();ctx.fill();ctx.stroke();
 // lit left face + dark ridges
 ctx.fillStyle=night?'rgba(120,110,160,.16)':'rgba(255,220,170,.22)';ctx.beginPath();ctx.moveTo(300,base);top.slice(0,11).forEach(p=>ctx.lineTo(p[0],p[1]));ctx.lineTo(px-30,base);ctx.closePath();ctx.fill();
 ctx.strokeStyle=night?'rgba(5,3,12,.55)':'rgba(60,30,20,.42)';ctx.lineWidth=4;ctx.lineCap='round';
 for(let i=0;i<9;i++){const sx=px+(R()-.5)*420,sy=py+60+R()*140;ctx.beginPath();ctx.moveTo(sx,sy);ctx.quadraticCurveTo(sx+(R()-.5)*90,sy+160,sx+(R()-.5)*160,base-20-R()*80);ctx.stroke()}
 ctx.restore();
 // cloud wreath
 if(o.cloud!==0){ctx.save();ctx.translate(cam*-.06,0);const k=o.cloudk||1;
  for(let i=0;i<14;i++){const a=i/14,cx=px-260+a*520+Math.sin(T*.4+i)*14,cy=py+60+Math.sin(i*2.3)*40+Math.cos(T*.3+i)*8,r=(70+((i*37)%50))*k;
   ctx.fillStyle=night?'rgba(70,60,95,.88)':'rgba(240,234,238,.9)';ctx.beginPath();ctx.ellipse(cx,cy,r*1.2,r*.7,0,0,7);ctx.fill();
   ctx.fillStyle=night?'rgba(110,100,140,.5)':'rgba(255,255,255,.55)';ctx.beginPath();ctx.ellipse(cx-r*.2,cy-r*.2,r*.8,r*.4,0,0,7);ctx.fill()}
  ctx.restore()}
 if(o.fire){ctx.save();ctx.translate(cam*-.06,0);const f=.85+.15*Math.sin(T*11);
  const gl=ctx.createRadialGradient(px,py+90,10,px,py+90,520);gl.addColorStop(0,`rgba(255,170,60,${.65*f})`);gl.addColorStop(1,'rgba(255,120,30,0)');ctx.fillStyle=gl;ctx.fillRect(px-540,py-420,1080,1020);
  for(const [dx,dy,s] of [[-120,110,.9],[0,60,1.5],[130,120,1],[-40,150,.8],[70,170,.7]])flame(px+dx,py+dy,s,T+dx*.01,1);
  ctx.restore()}
 // plain
 const gg=ctx.createLinearGradient(0,base-20,0,H);
 if(night){gg.addColorStop(0,'#3a2c3c');gg.addColorStop(1,'#1d1520')}else{gg.addColorStop(0,'#d6b680');gg.addColorStop(.5,'#c29c64');gg.addColorStop(1,'#946c3e')}
 ctx.fillStyle=gg;ctx.fillRect(-800,base-20,W+2400,H+400-base+20);
 const R2=rng(61);for(let i=0;i<12;i++){rock(R2()*W,base+30+R2()*280,.35+R2()*.6,night?'#3a2e44':'#b49470')}
 for(let i=0;i<8;i++)scrub(R2()*W,base+60+R2()*240,.6+R2()*.5,T,night?'#4a4a3a':'#8a7a44');
 // camp far away, left
 if(o.camp!==0){for(let i=0;i<7;i++)tentW(60+i*90+(i%2)*14,base+16+(i%2)*10,.26,T);ctx.fillStyle=night?'rgba(8,6,20,.4)':'rgba(120,80,40,.12)';ctx.fillRect(0,base-30,720,120)}
 // boundary stakes before the mountain
 ctx.strokeStyle=night?'#6a5a4a':'#7a5a34';ctx.lineWidth=5;ctx.lineCap='round';for(let i=0;i<9;i++){const x=880+i*110,y=base+30+Math.sin(i)*6;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x,y-34);ctx.stroke()}
 if(night){ctx.fillStyle='rgba(8,6,20,.3)';ctx.fillRect(-800,-400,W+2400,H+800)}
}
function tabletsP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 if(g>0){const gl=ctx.createRadialGradient(0,-90,10,0,-90,260);gl.addColorStop(0,`rgba(255,226,140,${.7*g})`);gl.addColorStop(1,'rgba(255,200,90,0)');ctx.fillStyle=gl;ctx.fillRect(-280,-360,560,560)}
 for(const [sx,n,rom] of [[-62,0,['I','II','III','IV','V']],[62,1,['VI','VII','VIII','IX','X']]]){
  ctx.save();ctx.translate(sx,0);ctx.fillStyle='#b4b0a6';ctx.strokeStyle=OUT;ctx.lineWidth=4;
  ctx.beginPath();ctx.moveTo(-52,0);ctx.lineTo(-52,-140);ctx.quadraticCurveTo(-52,-196,0,-196);ctx.quadraticCurveTo(52,-196,52,-140);ctx.lineTo(52,0);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='rgba(255,255,255,.2)';ctx.beginPath();ctx.ellipse(-18,-110,10,70,0,0,7);ctx.fill();
  ctx.fillStyle='#4a4640';ctx.font='bold 17px serif';ctx.textAlign='left';ctx.textBaseline='middle';rom.forEach((r,i)=>{ctx.fillText(r,-40,-160+i*30);ctx.fillRect(-40+(r.length*11)+8,-161+i*30,40-r.length*5,3)});
  ctx.restore()}
 ctx.restore()}
function scrollP(x,y,s,g,t){g=Math.max(.05,Math.min(1,g));ctx.save();ctx.translate(x,y);ctx.scale(s,s);const w=210*g;
 ctx.fillStyle='rgba(60,30,0,.25)';ell(0,6,w+30,10);
 ctx.fillStyle='#ecdcb0';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;ctx.beginPath();ctx.rect(-w,-120,2*w,110);ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(90,60,30,.55)';ctx.lineWidth=3;for(let i=0;i<5;i++){ctx.beginPath();ctx.moveTo(-w+24,-100+i*20);ctx.lineTo(w-24-(i%2)*40,-100+i*20);ctx.stroke()}
 for(const sg of [-1,1]){ctx.fillStyle='#8a5a30';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;rr(sg*w-14,-134,28,138,12);ctx.fill();ctx.stroke()}
 ctx.restore()}
function pillars12P(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const n=Math.round(12*Math.max(0,Math.min(1,g)));
 for(let i=0;i<n;i++){const px=(i-5.5)*70,py=-Math.abs(i-5.5)*-4;ctx.fillStyle=['#a89878','#968668','#b8a888'][i%3];ctx.strokeStyle=OUT;ctx.lineWidth=3;
  ctx.beginPath();ctx.moveTo(px-22,py);ctx.lineTo(px-18,py-86);ctx.quadraticCurveTo(px,py-104,px+18,py-86);ctx.lineTo(px+22,py);ctx.closePath();ctx.fill();ctx.stroke()}
 ctx.restore()}
function basinP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(60,30,0,.25)';ell(0,4,52,8);
 ctx.fillStyle='#b9a24a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-46,-34);ctx.quadraticCurveTo(-40,2,0,4);ctx.quadraticCurveTo(40,2,46,-34);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle=`rgba(150,20,20,${.35+.6*Math.max(0,Math.min(1,g))})`;ctx.beginPath();ctx.ellipse(0,-34,46,10,0,0,7);ctx.fill();ctx.stroke();ctx.restore()}
(function(){
 const _dp=drawProp,_bf=bgFamily,_sl=sceneLights;
 drawProp=function(p,st,t){
  switch(p.t){
   case 'tablets':tabletsP(st.x,st.y,st.s,st.a===undefined?0:st.a,t);return;
   case 'scroll':scrollP(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return;
   case 'pillars12':pillars12P(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return;
   case 'basin':basinP(st.x,st.y,st.s,p.g===undefined?1:st.g,t);return}
  if(p.t==='label'&&p.text){const m=1560/(56*String(p.text).length);if(st.s>m)st=Object.assign({},st,{s:m})}
  return _dp(p,st,t)};
 bgFamily=function(kind,T,cam,o){if(kind==='sinai'){bgSinai(T,cam,o||{});return}return _bf(kind,T,cam,o)};
 sceneLights=function(sc,t){const L=_sl(sc,t),o=sc.opt||{};if(sc.bg==='sinai'&&o.fire)L.push({x:o.peakx||1180,y:260,k:.85*(.9+.1*Math.sin(t*12)),kind:'fire',big:1});return L};
})();
