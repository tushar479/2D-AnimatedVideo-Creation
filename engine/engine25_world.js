/* ===== engine25_world.js (2026-12-27): more animals, props, scenery, weather.  scene props: {t:'goat',x,y,s}  (x,y = ground point)
 ANIMALS goat horse lion fish           OBJECTS millstone plow loom net table stool lamp winepress palm
 BUILT   wall {w} gate {w} city {w}      LAND  mountain {w,h,col}
 WEATHER rain {k 0-1}  lightning {at:[t,..]}  windlines {k}  storm {k}  (full-screen; x,y ignored)   WATER water {w,h}  (flood / sea surface; y = surface level)
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));
const hs=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
const O=(c,w)=>{ctx.strokeStyle=OUT;ctx.lineWidth=w||3;ctx.fillStyle=c};
const FS=(c,w)=>{O(c,w);ctx.fill();ctx.stroke()};
const E=(x,y,rx,ry,c,rot)=>{ctx.beginPath();ctx.ellipse(x,y,rx,ry,rot||0,0,7);FS(c)};
const leg=(x,y,h,w,c)=>{ctx.beginPath();ctx.roundRect(x-w/2,y,w,h,w/3);FS(c)};
const PR={
 goat(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s*1.3,s*1.3);const b=Math.sin(t*3)*1.5,c='#e8e0d0',d='#b8ac98';
  for(const lx of [-34,-22,26,38])leg(lx,-50,50,9,d);E(0,-76+b,50,26,c);E(0,-60+b,40,14,'#f4eee2');
  ctx.beginPath();ctx.moveTo(40,-86+b);ctx.lineTo(64,-122+b);ctx.lineTo(80,-114+b);ctx.lineTo(62,-76+b);ctx.closePath();FS(c);
  E(76,-114+b,19,14,c,-.3);ctx.strokeStyle='#5a4a30';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(70,-124+b);ctx.quadraticCurveTo(60,-152+b,40,-150+b);ctx.stroke();
  ctx.beginPath();ctx.moveTo(78,-126+b);ctx.quadraticCurveTo(76,-154+b,58,-158+b);ctx.stroke();
  ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(84,-104+b);ctx.lineTo(80,-84+b);ctx.lineTo(90,-102+b);ctx.fill();ctx.fillStyle='#222';ctx.beginPath();ctx.arc(80,-118+b,2.4,0,7);ctx.fill();
  E(-48,-88+b,7,12,c,-.5);ctx.restore()},
 horse(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s*1.7,s*1.7);const b=Math.sin(t*2.4)*2,c='#8a5a38',d='#5e3a22',sw=Math.sin(t*2)*6;
  for(const [lx,k] of [[-60,0],[-42,1],[48,1],[66,0]]){ctx.beginPath();ctx.moveTo(lx,-96);ctx.lineTo(lx+(k?4:-2),-4);ctx.lineTo(lx+(k?14:8),-4);ctx.lineTo(lx+12,-96);ctx.closePath();FS(k?d:c)}
  ctx.beginPath();ctx.moveTo(-78,-130+b);ctx.quadraticCurveTo(-110+sw,-120,-100+sw,-40);ctx.lineTo(-88+sw,-46);ctx.quadraticCurveTo(-92,-110,-70,-110+b);ctx.closePath();FS('#3a2416');
  E(0,-112+b,84,38,c);ctx.beginPath();ctx.moveTo(50,-128+b);ctx.quadraticCurveTo(74,-190+b,96,-206+b);ctx.lineTo(122,-186+b);ctx.quadraticCurveTo(90,-150+b,84,-96+b);ctx.closePath();FS(c);
  E(116,-186+b,30,17,c,.55);ctx.fillStyle='#222';ctx.beginPath();ctx.arc(112,-196+b,2.6,0,7);ctx.fill();
  ctx.beginPath();ctx.moveTo(96,-206+b);ctx.lineTo(100,-228+b);ctx.lineTo(108,-204+b);ctx.closePath();FS(c);
  ctx.strokeStyle='#3a2416';ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(60,-196+b);ctx.quadraticCurveTo(58,-160+b,62,-130+b);ctx.stroke();ctx.restore()},
 lion(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s*1.35,s*1.35);const b=Math.sin(t*2)*1.5,c='#d6a258',d='#a87a38';
  ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-70,-70);ctx.quadraticCurveTo(-120,-80+Math.sin(t*2)*8,-116,-30);ctx.strokeStyle='#a87a38';ctx.lineWidth=8;ctx.stroke();E(-116,-28,10,12,'#5a3a1c');
  for(const lx of [-48,-30,34,52])leg(lx,-48,48,16,lx>0?d:c);E(-4,-70+b,72,34,c);E(-4,-52+b,58,14,'#e6c27e');
  ctx.fillStyle='#8a5a22';ctx.beginPath();ctx.arc(66,-96+b,44,0,7);ctx.fill();ctx.stroke();E(70,-92+b,30,28,c);
  ctx.fillStyle='#fff';E(80,-80+b,12,8,'#e6c27e');E(88,-86+b,7,5,'#3a2416');ctx.fillStyle='#222';ctx.beginPath();ctx.arc(76,-100+b,3,0,7);ctx.arc(64,-100+b,3,0,7);ctx.fill();
  E(48,-124+b,8,8,d);E(86,-124+b,8,8,d);ctx.restore()},
 fish(x,y,s,st,t,p){ctx.save();ctx.translate(x+Math.sin(t*1.5+(p.seed||0))*20*s,y+Math.sin(t*2.2+(p.seed||0))*6*s);ctx.scale(s,s);const w=Math.sin(t*7)*8;const c=p.col||'#7aa8c8';
  ctx.beginPath();ctx.moveTo(-50,0);ctx.lineTo(-76,-18+w);ctx.lineTo(-76,18+w);ctx.closePath();FS('#5a88a8');
  ctx.beginPath();ctx.moveTo(-50,0);ctx.quadraticCurveTo(-8,-34,44,0);ctx.quadraticCurveTo(-8,34,-50,0);FS(c);
  ctx.fillStyle='rgba(255,255,255,.4)';ctx.beginPath();ctx.ellipse(-4,8,28,6,0,0,7);ctx.fill();ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(28,-4,5,0,7);ctx.fill();ctx.fillStyle='#111';ctx.beginPath();ctx.arc(29,-4,2.4,0,7);ctx.fill();ctx.restore()},
 millstone(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);E(0,-8,92,20,'#7a7468');ctx.beginPath();ctx.rect(-92,-34,184,26);FS('#8e887a');E(0,-34,92,20,'#a29c8c');E(0,-38,18,6,'#5a564c');
  ctx.strokeStyle=OUT;ctx.lineWidth=11;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(0,-40);ctx.lineTo(120,-96);ctx.stroke();ctx.strokeStyle='#8a6a3a';ctx.lineWidth=6;ctx.stroke();ctx.restore()},
 plow(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineCap='round';for(const [c,w] of [[OUT,14],['#8a6a3a',9]]){ctx.strokeStyle=c;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(-90,-150);ctx.lineTo(-40,-50);ctx.lineTo(60,-40);ctx.moveTo(60,-40);ctx.lineTo(200,-84);ctx.stroke()}
  ctx.beginPath();ctx.moveTo(40,-44);ctx.lineTo(84,-8);ctx.lineTo(24,-8);ctx.closePath();FS('#9aa0a8');ctx.restore()},
 loom(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineCap='round';for(const [c,w] of [[OUT,15],['#7a5a34',10]]){ctx.strokeStyle=c;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(-70,0);ctx.lineTo(-70,-250);ctx.moveTo(70,0);ctx.lineTo(70,-250);ctx.moveTo(-76,-240);ctx.lineTo(76,-240);ctx.moveTo(-76,-70);ctx.lineTo(76,-70);ctx.stroke()}
  ctx.strokeStyle='rgba(235,225,200,.9)';ctx.lineWidth=2;for(let i=-60;i<=60;i+=8){ctx.beginPath();ctx.moveTo(i,-236);ctx.lineTo(i,-74);ctx.stroke()}
  ctx.fillStyle='#b8503a';ctx.fillRect(-66,-120,132,50);ctx.fillStyle='#e0b040';ctx.fillRect(-66,-140,132,14);ctx.fillStyle='#4a6aa0';ctx.fillRect(-66,-160,132,10);ctx.restore()},
 net(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const sw=Math.sin(t*1.4)*5;ctx.strokeStyle='rgba(120,96,56,.95)';ctx.lineWidth=2.5;
  for(let i=0;i<=8;i++){ctx.beginPath();ctx.moveTo(-100+i*25,-200);ctx.quadraticCurveTo(-100+i*25+sw,-120,-60+i*15+sw,-20);ctx.stroke()}
  for(let j=0;j<=6;j++){const yy=-200+j*30;ctx.beginPath();ctx.moveTo(-100+j*6,yy);ctx.quadraticCurveTo(0+sw,yy+30,100-j*6,yy);ctx.stroke()}
  ctx.strokeStyle=OUT;ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(-104,-204);ctx.lineTo(104,-204);ctx.stroke();ctx.restore()},
 table(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.beginPath();ctx.roundRect(-110,-78,220,16,5);FS('#9a7440');for(const lx of [-92,84]){ctx.beginPath();ctx.rect(lx,-62,14,62);FS('#7a5a30')}
  E(-50,-86,30,9,'#d9a35a');E(10,-90,22,12,'#b5683a');E(34,-88,10,9,'#7a3a6a');E(54,-88,10,9,'#7a3a6a');E(70,-88,10,9,'#7a3a6a');ctx.restore()},
 stool(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.beginPath();ctx.roundRect(-34,-56,68,12,5);FS('#9a7440');for(const lx of [-26,18]){ctx.beginPath();ctx.rect(lx,-44,9,44);FS('#7a5a30')}ctx.restore()},
 lamp(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const fl=1+Math.sin(t*14)*.1;E(0,-14,34,14,'#a86a3a');ctx.beginPath();ctx.moveTo(24,-18);ctx.lineTo(52,-28);ctx.lineTo(40,-12);ctx.closePath();FS('#a86a3a');
  const g=ctx.createRadialGradient(52,-44,2,52,-44,70*fl);g.addColorStop(0,'rgba(255,230,140,.85)');g.addColorStop(1,'rgba(255,170,60,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(52,-44,70*fl,0,7);ctx.fill();
  ctx.fillStyle='#ffcc50';ctx.beginPath();ctx.moveTo(46,-30);ctx.quadraticCurveTo(44,-48*fl,52,-62*fl);ctx.quadraticCurveTo(62,-46*fl,58,-30);ctx.fill();ctx.restore()},
 winepress(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.beginPath();ctx.moveTo(-130,-80);ctx.lineTo(130,-80);ctx.lineTo(110,0);ctx.lineTo(-110,0);ctx.closePath();FS('#8a6238');
  E(0,-84,118,16,'#6a1c4a');for(let i=0;i<14;i++)E(-100+i*15+hs(i)*6,-88-hs(i+3)*8,9,8,i%2?'#7a2a6a':'#5a1a4a');
  ctx.lineCap='round';for(const [c,w] of [[OUT,18],['#7a5a34',12]]){ctx.strokeStyle=c;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(-120,-86);ctx.lineTo(-120,-220);ctx.lineTo(120,-220);ctx.lineTo(120,-86);ctx.moveTo(0,-220);ctx.lineTo(0,-120);ctx.stroke()}
  ctx.beginPath();ctx.rect(-70,-134,140,18);FS('#9a7440');ctx.restore()},
 palm(x,y,s,st,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const sw=Math.sin(t*1.2)*4;ctx.lineCap='round';for(const [c,w] of [[OUT,30],['#8a6a40',22]]){ctx.strokeStyle=c;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(26,-170,10+sw,-330);ctx.stroke()}
  ctx.strokeStyle='rgba(60,40,20,.35)';ctx.lineWidth=3;for(let i=0;i<9;i++){ctx.beginPath();ctx.moveTo(-10,-i*34-10);ctx.lineTo(24,-i*34-4);ctx.stroke()}
  ctx.save();ctx.translate(10+sw,-330);for(let i=0;i<7;i++){const a=-Math.PI*(.05+i/6*.9)+Math.sin(t*1.4+i)*.04;ctx.save();ctx.rotate(a-Math.PI/2+Math.PI/2*0);ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(80,-40,170,40);ctx.quadraticCurveTo(80,-14,0,6);ctx.closePath();FS(i%2?'#4a7a38':'#5f9046');ctx.restore()}
  ctx.fillStyle='#8a5a22';ctx.beginPath();ctx.arc(-4,8,9,0,7);ctx.arc(10,12,9,0,7);ctx.fill();ctx.restore();ctx.restore()},
 wall(x,y,s,st,t,p){const w=p.w||700,h=p.h||200;ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.beginPath();ctx.rect(-w/2,-h,w,h);FS('#b9a37c');ctx.strokeStyle='rgba(60,40,20,.35)';ctx.lineWidth=2.5;
  for(let r=0;r<h/36;r++){ctx.beginPath();ctx.moveTo(-w/2,-h+r*36);ctx.lineTo(w/2,-h+r*36);ctx.stroke();for(let c=(r%2)*40;c<w;c+=80){ctx.beginPath();ctx.moveTo(-w/2+c,-h+r*36);ctx.lineTo(-w/2+c,-h+r*36+36);ctx.stroke()}}
  ctx.fillStyle='#b9a37c';for(let c=0;c<w;c+=60){ctx.beginPath();ctx.rect(-w/2+c,-h-22,38,22);FS('#c4ae86')}ctx.restore()},
 gate(x,y,s,st,t,p){const w=p.w||360,h=p.h||300;ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.beginPath();ctx.rect(-w/2,-h,w,h);FS('#b9a37c');ctx.fillStyle='#2a1c12';ctx.beginPath();ctx.moveTo(-w*.28,0);ctx.lineTo(-w*.28,-h*.62);ctx.arc(0,-h*.62,w*.28,Math.PI,0);ctx.lineTo(w*.28,0);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='#b9a37c';for(let c=0;c<w;c+=60){ctx.beginPath();ctx.rect(-w/2+c,-h-22,38,22);FS('#c4ae86')}
  ctx.strokeStyle='rgba(60,40,20,.3)';ctx.lineWidth=2.5;for(let r=0;r<h/36;r++){ctx.beginPath();ctx.moveTo(-w/2,-h+r*36);ctx.lineTo(-w*.3,-h+r*36);ctx.moveTo(w*.3,-h+r*36);ctx.lineTo(w/2,-h+r*36);ctx.stroke()}ctx.restore()},
 city(x,y,s,st,t,p){const w=p.w||1400;ctx.save();ctx.translate(x,y);ctx.scale(s,s);const R=i=>hs(i+(p.seed||1)*7);let cx=-w/2;let i=0;while(cx<w/2){const bw=70+R(i)*80,bh=70+R(i+9)*130,c=['#c9b48a','#bfa97e','#d4c094','#b89f74'][i%4];
   ctx.beginPath();ctx.rect(cx,-bh,bw,bh);FS(c);ctx.fillStyle='#4a3a28';ctx.fillRect(cx+bw*.4,-bh*.45,bw*.2,bh*.3);ctx.fillRect(cx+bw*.15,-bh*.85,bw*.14,bh*.14);ctx.fillRect(cx+bw*.65,-bh*.85,bw*.14,bh*.14);
   if(R(i+3)>.8){ctx.beginPath();ctx.rect(cx+bw*.2,-bh-70,bw*.6,70);FS(c)}cx+=bw+8+R(i+5)*24;i++}ctx.restore()},
 mountain(x,y,s,st,t,p){const w=p.w||900,h=p.h||520,c=p.col||'#9a8468';ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.beginPath();ctx.moveTo(-w/2,0);ctx.lineTo(-w*.12,-h*.82);ctx.lineTo(-w*.04,-h);ctx.lineTo(w*.1,-h*.86);ctx.lineTo(w/2,0);ctx.closePath();FS(c);
  ctx.fillStyle='rgba(60,40,24,.3)';ctx.beginPath();ctx.moveTo(w*.04,-h*.99);ctx.lineTo(w*.1,-h*.86);ctx.lineTo(w/2,0);ctx.lineTo(w*.1,0);ctx.closePath();ctx.fill();
  if(p.snow){ctx.fillStyle='#f4f4f0';ctx.beginPath();ctx.moveTo(-w*.12,-h*.82);ctx.lineTo(-w*.04,-h);ctx.lineTo(w*.1,-h*.86);ctx.lineTo(w*.02,-h*.78);ctx.lineTo(-w*.04,-h*.84);ctx.closePath();ctx.fill()}ctx.restore()},
 water(x,y,s,st,t,p){const w=p.w||2800,h=p.h||520;ctx.save();ctx.translate(x,y);ctx.beginPath();ctx.moveTo(-w/2,h);ctx.lineTo(-w/2,0);for(let i=-w/2;i<=w/2;i+=40)ctx.lineTo(i,Math.sin(i*.013+t*1.8)*7+Math.sin(i*.031+t*2.6)*3);ctx.lineTo(w/2,h);ctx.closePath();
  const g=ctx.createLinearGradient(0,0,0,h);g.addColorStop(0,'rgba(90,150,190,.82)');g.addColorStop(1,'rgba(30,70,110,.95)');ctx.fillStyle=g;ctx.fill();ctx.strokeStyle='rgba(235,248,255,.7)';ctx.lineWidth=3;ctx.stroke();
  ctx.strokeStyle='rgba(255,255,255,.25)';ctx.lineWidth=2;for(let k=0;k<9;k++){const yy=24+k*30,off=(t*30+k*70)%200;ctx.beginPath();for(let i=-w/2+off-200;i<w/2;i+=200){ctx.moveTo(i,yy);ctx.quadraticCurveTo(i+50,yy-6,i+100,yy)}ctx.stroke()}ctx.restore()},
 rain(x,y,s,st,t,p){const k=p.k===undefined?1:p.k,n=Math.floor(160*k);ctx.save();ctx.fillStyle='rgba(40,50,70,'+(.18*k)+')';ctx.fillRect(-400,-300,2800,1800);ctx.strokeStyle='rgba(205,225,245,.65)';ctx.lineWidth=2.4;ctx.lineCap='round';
  for(let i=0;i<n;i++){const u=((t*1.7+hs(i)*3.1)%1),xx=-200+hs(i+1)*2400-u*120,yy=-100+u*1300;ctx.beginPath();ctx.moveTo(xx,yy);ctx.lineTo(xx-14,yy+46);ctx.stroke()}ctx.restore()},
 lightning(x,y,s,st,t,p){const A=p.at||[0.5];let f=0,bx=900;for(const a of A){const u=t-a;if(u>=0&&u<.45){f=Math.max(f,u<.08?1:u<.16?.1:u<.22?.8:Math.max(0,1-(u-.22)/.23));bx=(p.bx||[900])[A.indexOf(a)%(p.bx||[900]).length]}}
  if(f<=.01)return;ctx.save();ctx.fillStyle='rgba(235,240,255,'+(.55*f)+')';ctx.fillRect(-400,-300,2800,1800);ctx.strokeStyle='rgba(255,255,255,'+f+')';ctx.lineWidth=7;ctx.lineJoin='round';ctx.beginPath();let px=bx,py=-40;ctx.moveTo(px,py);for(let i=0;i<9;i++){px+=(hs(i+bx)-.5)*120;py+=90;ctx.lineTo(px,py)}ctx.stroke();ctx.restore()},
 windlines(x,y,s,st,t,p){const k=p.k===undefined?1:p.k;ctx.save();ctx.strokeStyle='rgba(255,255,255,'+(.4*k)+')';ctx.lineWidth=3;ctx.lineCap='round';for(let i=0;i<14;i++){const u=((t*.9+hs(i)*2)%1),xx=-300+u*2800,yy=100+hs(i+4)*800;ctx.beginPath();ctx.moveTo(xx,yy);ctx.quadraticCurveTo(xx+60,yy-14,xx+130,yy+4);ctx.stroke()}ctx.restore()},
 storm(x,y,s,st,t,p){const k=p.k===undefined?1:p.k;ctx.save();ctx.fillStyle='rgba(30,36,52,'+(.5*k)+')';ctx.fillRect(-400,-300,2800,1800);for(let i=0;i<7;i++){ctx.fillStyle='rgba(60,66,84,'+(.8*k)+')';const cx=(i*330+t*20)%2600-300;for(let j=0;j<4;j++){ctx.beginPath();ctx.ellipse(cx+j*90,80+(i%3)*40+Math.sin(j)*14,150,60,0,0,7);ctx.fill()}}ctx.restore()}
};
const _dp=drawProp;drawProp=function(p,st,t){const f=PR[p.t];if(f){f(st.x,st.y,st.s,st,t,p);return}return _dp(p,st,t)};
})();
