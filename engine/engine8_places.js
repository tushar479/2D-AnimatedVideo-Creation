/* ===== engine8_places.js (2026-12-11): bg kinds 'palace' (Egyptian hall), 'nile' (river bank with palms/reeds), 'seacross' (Red Sea parted, dry path), 'citynight' (walled mud-brick town at night).
 opts: palace {dais:0|1, night:1}  nile {sky:'day'|'dawn'|'dusk'|'night'}  seacross {cloud:1 (pillar of cloud behind), sky}  citynight {torches:0|1, moon:0|1} ===== */
function palmT(x,y,s,t,col){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=OUT;ctx.fillStyle='#8a6a40';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-9,0);ctx.quadraticCurveTo(-4,-90,10,-170);ctx.lineTo(20,-168);ctx.quadraticCurveTo(8,-86,11,0);ctx.closePath();ctx.fill();ctx.stroke();
 for(let i=0;i<7;i++){const a=-Math.PI*(.12+i*.13)+Math.sin(t*1.3+i)*.03,L=96+(i%2)*18;ctx.save();ctx.translate(15,-170);ctx.rotate(a-Math.PI*.5+.0);ctx.fillStyle=col||'#4f7a3a';ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(L*.5,-34,L,6);ctx.quadraticCurveTo(L*.5,-10,0,0);ctx.fill();ctx.stroke();ctx.restore()}ctx.restore()}
function reeds(x,y,s,t,col){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=col||'#5e7a3a';ctx.lineWidth=5;ctx.lineCap='round';for(let i=0;i<9;i++){const h=70+((i*37)%50),sw=Math.sin(t*1.6+i)*5+(i-4)*5;ctx.beginPath();ctx.moveTo(i*9-36,0);ctx.quadraticCurveTo(i*9-36+sw*.4,-h*.6,i*9-36+sw,-h);ctx.stroke()}ctx.restore()}
function bgPalace(T,cam,o){const night=o.night,R=rng(5);
 const wall=ctx.createLinearGradient(0,0,0,700);if(night){wall.addColorStop(0,'#1c1830');wall.addColorStop(1,'#322a44')}else{wall.addColorStop(0,'#e8cf98');wall.addColorStop(1,'#cfa66a')}
 ctx.fillStyle=wall;ctx.fillRect(-300,0,W+600,720);
 // painted frieze bands + glyphs
 const bands=[[110,'#2e78c8'],[150,'#c9a030'],[190,'#b83a2a']];for(const [y,c] of bands){ctx.fillStyle=c;ctx.globalAlpha=night?.5:.9;ctx.fillRect(-300,y,W+600,22);ctx.globalAlpha=1}
 ctx.strokeStyle=night?'rgba(140,120,170,.45)':'rgba(90,50,20,.5)';ctx.lineWidth=3;ctx.lineCap='round';for(let x=-200;x<W+300;x+=64){const k=(Math.floor(x/64)+99)%4;ctx.beginPath();if(k===0){ctx.arc(x+(cam*-.15%64),300,14,0,7)}else if(k===1){ctx.moveTo(x,290);ctx.lineTo(x+22,330);ctx.moveTo(x+22,290);ctx.lineTo(x,330)}else if(k===2){ctx.moveTo(x,330);ctx.quadraticCurveTo(x+12,270,x+26,330)}else{ctx.rect(x+4,290,20,40)}ctx.stroke()}
 // floor
 const fl=ctx.createLinearGradient(0,700,0,H);if(night){fl.addColorStop(0,'#2a2438');fl.addColorStop(1,'#1a1626')}else{fl.addColorStop(0,'#d9bd8a');fl.addColorStop(1,'#b08e58')}ctx.fillStyle=fl;ctx.fillRect(-300,700,W+600,H);
 ctx.strokeStyle='rgba(60,40,20,.28)';ctx.lineWidth=2;for(let i=-12;i<=12;i++){ctx.beginPath();ctx.moveTo(960+i*60,700);ctx.lineTo(960+i*260,H);ctx.stroke()}for(let k=1;k<6;k++){const y=700+Math.pow(k/6,1.7)*(H-700);ctx.beginPath();ctx.moveTo(-300,y);ctx.lineTo(W+300,y);ctx.stroke()}
 // columns: lotus capitals, striped shafts
 const col=(x,s)=>{ctx.save();ctx.translate(x+cam*-.1*s,700);ctx.scale(s,s);const sh=ctx.createLinearGradient(-40,0,40,0);sh.addColorStop(0,night?'#4a4068':'#d8b878');sh.addColorStop(.5,night?'#6a5c8a':'#f0d8a0');sh.addColorStop(1,night?'#3a3058':'#b08e54');ctx.fillStyle=sh;ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.rect(-40,-600,80,600);ctx.fill();ctx.stroke();
  [['#2e78c8',-540],['#c9a030',-470],['#b83a2a',-400],['#2e78c8',-330]].forEach(([c,y])=>{ctx.fillStyle=c;ctx.globalAlpha=night?.6:1;ctx.fillRect(-40,y,80,24);ctx.globalAlpha=1;ctx.strokeRect(-40,y,80,24)});
  ctx.fillStyle=night?'#5a4a78':'#c9a030';ctx.beginPath();ctx.moveTo(-40,-600);ctx.quadraticCurveTo(-92,-640,-70,-700);ctx.lineTo(70,-700);ctx.quadraticCurveTo(92,-640,40,-600);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#4f7a3a';for(let k=-2;k<=2;k++){ctx.beginPath();ctx.ellipse(k*26,-722,13,34,k*.12,0,7);ctx.fill();ctx.stroke()}
  ctx.fillStyle='#8a6a40';ctx.fillRect(-52,-24,104,24);ctx.strokeRect(-52,-24,104,24);ctx.restore()};
 for(const x of [60,1860])col(x,.82);for(const x of [420,1500])col(x,.68);
 // dais + steps
 if(o.dais!==0){ctx.fillStyle=night?'#4a4068':'#e0c488';ctx.strokeStyle=OUT;ctx.lineWidth=4;for(let k=0;k<3;k++){const w=520-k*70,y=800-k*28;ctx.fillRect(960-w/2,y,w,28);ctx.strokeRect(960-w/2,y,w,28)}}
 // braziers with fire
 for(const x of [300,1620]){ctx.fillStyle='#8a6a2a';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;ctx.beginPath();ctx.moveTo(x-28,800);ctx.lineTo(x+28,800);ctx.lineTo(x+14,760);ctx.lineTo(x-14,760);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillRect(x-6,800,12,60);flame(x,764,.9,T+x*.01,1)}
 if(night){ctx.fillStyle='rgba(8,6,20,.28)';ctx.fillRect(-300,0,W+600,H)}
 else{const g=ctx.createRadialGradient(960,0,40,960,0,900);g.addColorStop(0,'rgba(255,240,190,.45)');g.addColorStop(1,'rgba(255,240,190,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H)}}
function bgNile(T,cam,o){const night=o.sky==='night',sky=o.sky||'day';
 skyX(T,{sky:sky==='dusk'?'dusk':sky,sx:o.sx||420,sy:o.sy||300});
 hillLayer(cam,.08,640,36,night?'#2a2040':'#d9bc90',4,night?0:1);
 // far bank with palms
 ctx.fillStyle=night?'#2e2a36':'#c9a672';ctx.fillRect(-300,650,W+600,50);
 for(let i=0;i<9;i++)palmT(-100+i*250+((i*53)%70)+cam*-.05,690,.55+((i*13)%5)*.03,T,night?'#2a4a3a':'#5a8a44');
 // water
 const wg=ctx.createLinearGradient(0,700,0,H);if(night){wg.addColorStop(0,'#1c2a4a');wg.addColorStop(1,'#101a30')}else if(sky==='dusk'){wg.addColorStop(0,'#c8785a');wg.addColorStop(1,'#4a5a8a')}else{wg.addColorStop(0,'#7ac0d8');wg.addColorStop(1,'#2e78a8')}
 ctx.fillStyle=wg;ctx.fillRect(-300,700,W+600,H);
 ctx.strokeStyle=night?'rgba(180,200,255,.25)':'rgba(255,255,255,.4)';ctx.lineWidth=3;ctx.lineCap='round';for(let i=0;i<26;i++){const y=720+((i*47)%340),x=((i*211)%2200)-150+Math.sin(T*.6+i)*24,l=40+(i%4)*26;ctx.beginPath();ctx.moveTo(x,y);ctx.quadraticCurveTo(x+l/2,y-5,x+l,y);ctx.stroke()}
 // near bank, reeds
 ctx.fillStyle=night?'#2a2430':'#b89464';ctx.beginPath();ctx.moveTo(-300,H);ctx.lineTo(-300,930);ctx.quadraticCurveTo(500,900,1100,940);ctx.quadraticCurveTo(1600,970,2300,920);ctx.lineTo(2300,H);ctx.closePath();ctx.fill();
 for(const x of [60,200,1500,1780,1900])reeds(x,935+(x%40),1.1,T,night?'#3a4a3a':'#5e7a3a');
 if(night){ctx.fillStyle='rgba(8,6,20,.3)';ctx.fillRect(-300,0,W+600,H)}}
function bgSeaCross(T,cam,o){const night=o.sky==='night';
 skyX(T,{sky:o.sky||'day',sx:o.sx||960,sy:o.sy||260});
 if(o.cloud){const gl=ctx.createRadialGradient(960,420,10,960,420,520);gl.addColorStop(0,'rgba(255,255,255,.85)');gl.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=gl;ctx.fillRect(0,0,W,H);ctx.fillStyle=night?'rgba(70,60,95,.9)':'rgba(240,234,238,.95)';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(900,700);ctx.quadraticCurveTo(870,420,930,300);ctx.quadraticCurveTo(960,240,1000,300);ctx.quadraticCurveTo(1060,420,1020,700);ctx.closePath();ctx.fill();ctx.stroke()}
 // dry path (vanishing at the far shore)
 const pg=ctx.createLinearGradient(0,640,0,H);pg.addColorStop(0,night?'#4a3c48':'#d8bc88');pg.addColorStop(1,night?'#2a2030':'#a47e48');ctx.fillStyle=pg;ctx.fillRect(-300,640,W+600,H);
 ctx.fillStyle=night?'#20182a':'#c9a672';ctx.beginPath();ctx.moveTo(900,640);ctx.lineTo(1020,640);ctx.lineTo(1020+0,640);ctx.closePath();
 // two water walls: tall, translucent, with foam
 const wall=(side)=>{const x0=side<0?-300:2300,x1=side<0?780:1140;ctx.save();
  const g=ctx.createLinearGradient(side<0?0:W,0,side<0?780:1140,0);if(night){g.addColorStop(0,'#10204a');g.addColorStop(1,'#2a4a8a')}else{g.addColorStop(0,'#1a5aa0');g.addColorStop(.7,'#3a98c8');g.addColorStop(1,'#8ad4e8')}
  ctx.fillStyle=g;ctx.strokeStyle=OUT;ctx.lineWidth=5;const ih=side<0?780:1140,ib=side<0?-80:2000,sw=Math.sin(T*.9)*6;ctx.beginPath();ctx.moveTo(x0,-100);ctx.lineTo(ih+sw,-100);ctx.lineTo(ih+sw,640);ctx.lineTo(ib,H+40);ctx.lineTo(x0,H+40);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.clip();ctx.strokeStyle=night?'rgba(160,190,255,.25)':'rgba(255,255,255,.32)';ctx.lineWidth=4;for(let i=0;i<14;i++){const y=40+i*60+((T*30+i*40)%60);ctx.beginPath();ctx.moveTo(x0,y);ctx.bezierCurveTo(x0+300,y-24,x1-300,y+24,x1,y);ctx.stroke()}
  ctx.fillStyle='rgba(30,50,90,.55)';for(let i=0;i<5;i++){const fx=(side<0?150:1650)+((i*97)%300)-100,fy=200+i*110+Math.sin(T*.7+i)*10;ctx.beginPath();ctx.moveTo(fx,fy);ctx.quadraticCurveTo(fx+34,fy-14,fx+70,fy);ctx.quadraticCurveTo(fx+34,fy+14,fx,fy);ctx.fill();ctx.beginPath();ctx.moveTo(fx+(side<0?70:0),fy);ctx.lineTo(fx+(side<0?96:-26),fy-12);ctx.lineTo(fx+(side<0?96:-26),fy+12);ctx.fill()}
  ctx.restore()};
 wall(-1);wall(1);
 // wet sand sparkle + shells
 const R=rng(8);for(let i=0;i<12;i++)rock(700+R()*520,760+R()*280,.25+R()*.3,night?'#3a2e44':'#b49470');
 ctx.fillStyle='rgba(255,255,255,.35)';for(let i=0;i<8;i++){const a=(T*1.1+i*.8)%3;ctx.beginPath();ctx.arc(700+((i*137)%520),700+((i*71)%300),2.5*a,0,7);ctx.fill()}
 if(night){ctx.fillStyle='rgba(8,6,20,.25)';ctx.fillRect(-300,0,W+600,H)}}
function bgCityNight(T,cam,o){
 skyX(T,{sky:'night',sx:o.sx||1500,sy:o.sy||220});
 const R=rng(21);const gy=800;ctx.save();ctx.translate(cam*-.06,0);
 // far houses (flat roofs, lit windows)
 for(let i=0;i<22;i++){const x=-200+i*110+R()*30,w=84+R()*50,h=120+R()*170,y=gy-h;ctx.fillStyle=['#3a3050','#443858','#2e2844'][i%3];ctx.strokeStyle=OUT;ctx.lineWidth=3.5;ctx.fillRect(x,y,w,h+12);ctx.strokeRect(x,y,w,h+12);
  ctx.fillStyle='#2a2238';ctx.fillRect(x-6,y-8,w+12,10);
  const nw=1+Math.floor(R()*3);for(let k=0;k<nw;k++){const wx=x+14+k*(w-28)/Math.max(1,nw),wy=y+24+R()*(h-70),lit=R()<.7;ctx.fillStyle=lit?`rgba(255,${190+Math.floor(R()*40)},90,${.75+.2*Math.sin(T*3+i+k)})`:'#1a1626';ctx.fillRect(wx,wy,16,22);ctx.strokeRect(wx,wy,16,22);if(lit){const g=ctx.createRadialGradient(wx+8,wy+11,2,wx+8,wy+11,46);g.addColorStop(0,'rgba(255,190,90,.35)');g.addColorStop(1,'rgba(255,190,90,0)');ctx.fillStyle=g;ctx.fillRect(wx-40,wy-36,96,96)}}}
 // city wall + gate
 ctx.fillStyle='#4a3c58';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillRect(-300,gy-70,W+700,90);ctx.strokeRect(-300,gy-70,W+700,90);for(let x=-280;x<W+400;x+=64){ctx.fillRect(x,gy-96,36,28);ctx.strokeRect(x,gy-96,36,28)}
 ctx.fillStyle='#120e1c';ctx.beginPath();ctx.moveTo(880,gy+20);ctx.lineTo(880,gy-30);ctx.quadraticCurveTo(960,gy-110,1040,gy-30);ctx.lineTo(1040,gy+20);ctx.closePath();ctx.fill();ctx.stroke();
 if(o.torches!==0)for(const x of [840,1080]){ctx.fillStyle='#6a4a2a';ctx.fillRect(x-4,gy-60,8,56);flame(x,gy-62,.55,T+x*.01,1);const g=ctx.createRadialGradient(x,gy-70,4,x,gy-70,200);g.addColorStop(0,'rgba(255,170,80,.45)');g.addColorStop(1,'rgba(255,170,80,0)');ctx.fillStyle=g;ctx.fillRect(x-200,gy-270,400,400)}
 ctx.restore();
 const gg=ctx.createLinearGradient(0,gy,0,H);gg.addColorStop(0,'#3a2c3c');gg.addColorStop(1,'#1d1520');ctx.fillStyle=gg;ctx.fillRect(-300,gy+14,W+700,H);
 ctx.strokeStyle='rgba(120,100,140,.18)';ctx.lineWidth=2;for(let k=1;k<5;k++){const y=gy+14+Math.pow(k/5,1.6)*(H-gy);ctx.beginPath();ctx.moveTo(-300,y);ctx.lineTo(W+300,y);ctx.stroke()}
 ctx.fillStyle='rgba(8,6,20,.22)';ctx.fillRect(-300,0,W+700,H)}
(function(){const _bf=bgFamily;bgFamily=function(kind,T,cam,o){o=o||{};if(kind==='palace'){bgPalace(T,cam,o);return}if(kind==='nile'){bgNile(T,cam,o);return}if(kind==='seacross'){bgSeaCross(T,cam,o);return}if(kind==='citynight'){bgCityNight(T,cam,o);return}return _bf(kind,T,cam,o)}})();
