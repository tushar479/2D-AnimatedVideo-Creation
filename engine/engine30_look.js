/* ===== engine30_look.js (2026-12-31): "richer look" layer. Lighting, textures, better goat, depth. Switch off with ?look=0 or window.__LOOK=0.
 1. person(): shaded in an offscreen pass: warm key light on the lit side, cool shade on the other, ground bounce, cloth weave, robe folds, warm rim light.
 2. goat: new drawn goat (fur gradients, shaggy beard, ridged curved horns, slit pupil, hooves, leg swing while it moves).
 3. depth: aerial haze between hill layers, sun glow + light shafts, ground grain and dune ripples, drifting dust and foreground bokeh, split-tone grade (warm top, cool bottom).
 window.__LKL = light side (-1 light from the left, 1 from the right). Only touches outdoor desert/camp backgrounds and persons bigger than ~0.5 scale. ===== */
(function(){
window.__LOOK=/[?&]look=0/.test(location.search)?0:1;window.__LKL=-1;
const mk=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c};
let _O=null,_R=null,_cloth=null,_grain=null;
function clothPat(){if(_cloth)return _cloth;const t=document.createElement('canvas');t.width=t.height=6;const g=t.getContext('2d');g.strokeStyle='rgba(0,0,0,.7)';g.lineWidth=1;g.beginPath();g.moveTo(0,6);g.lineTo(6,0);g.stroke();g.strokeStyle='rgba(255,255,255,.55)';g.beginPath();g.moveTo(0,0);g.lineTo(6,6);g.stroke();return _cloth=ctx.createPattern(t,'repeat')}
function grainPat(){if(_grain)return _grain;const t=document.createElement('canvas');t.width=t.height=160;const g=t.getContext('2d'),im=g.createImageData(160,160);let s=7;for(let i=0;i<160*160;i++){s=(s*16807)%2147483647;const v=(s%255);im.data[i*4]=im.data[i*4+1]=im.data[i*4+2]=v;im.data[i*4+3]=255}g.putImageData(im,0,0);return _grain=ctx.createPattern(t,'repeat')}

/* ---------- 1. character lighting ---------- */
const _pL=person;
person=function(o,p){
 if(!window.__LOOK||(window.__LKD&1024)||p.back||window.__LKB||!(p.s>0.5))return _pL(o,p);
 const M=ctx,m=M.getTransform(),sc=Math.hypot(m.a,m.b)||1;
 const cx=m.a*p.x+m.e,by=m.d*p.y+m.f,hh=640*p.s*sc,ww=200*p.s*sc;
 const x0=Math.max(0,Math.floor(cx-ww)),x1=Math.min(W,Math.ceil(cx+ww)),y0=Math.max(0,Math.floor(by-hh)),y1=Math.min(H,Math.ceil(by+50*p.s*sc));
 const w=x1-x0,h=y1-y0;if(w<30||h<30||(p.rot&&Math.abs(p.rot)>.5))return _pL(o,p);
 _O=_O||mk();_R=_R||mk();window.__LKO=_O;const O=_O.getContext('2d'),R=_R.getContext('2d');
 O.setTransform(1,0,0,1,0,0);O.globalCompositeOperation='source-over';O.globalAlpha=1;O.filter='none';O.clearRect(x0,y0,w,h);
 O.setTransform(m);ctx=O;window.__LKB=1;
 try{_pL(o,p)}finally{ctx=M;window.__LKB=0}
 const L=window.__LKL,u=p.s*sc;
 if(window.__LKD&4){M.save();M.setTransform(1,0,0,1,0,0);M.drawImage(_O,x0,y0,w,h,x0,y0,w,h);M.restore();return}
 O.setTransform(1,0,0,1,0,0);O.save();O.beginPath();O.rect(x0,y0,w,h);O.clip();O.globalCompositeOperation='source-atop';
 // key light across the body

 let g=O.createLinearGradient(cx+L*ww*.9,0,cx-L*ww*.9,0);g.addColorStop(0,'rgba(255,214,150,.15)');g.addColorStop(.5,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(120,75,95,.09)');O.fillStyle=g;if(!(window.__LKD&16))O.fillRect(x0,y0,w,h);
 // top light / ground bounce
 g=O.createLinearGradient(0,by-500*u,0,by);g.addColorStop(0,'rgba(255,240,215,.05)');g.addColorStop(.55,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(150,80,30,.13)');O.fillStyle=g;if(!(window.__LKD&32))O.fillRect(x0,y0,w,h);
 // cloth weave
 if(u>.5&&!(window.__LKD&1)){O.globalAlpha=.07;O.fillStyle=clothPat();O.fillRect(x0,y0,w,h);O.globalAlpha=1}
 // robe folds
 O.lineCap='round';if(!(window.__LKD&64))for(let i=-3;i<=3;i++){const sw=Math.sin(i*1.7+p.x*.01)*6*u;O.strokeStyle='rgba(70,35,10,.08)';O.lineWidth=5*u;O.beginPath();O.moveTo(cx+i*14*u,by-285*u);O.quadraticCurveTo(cx+i*24*u+sw,by-150*u,cx+i*36*u,by-12*u);O.stroke();
  O.strokeStyle='rgba(255,245,220,.07)';O.lineWidth=3*u;O.beginPath();O.moveTo(cx+i*14*u-L*6*u,by-285*u);O.quadraticCurveTo(cx+i*24*u+sw-L*6*u,by-150*u,cx+i*36*u-L*6*u,by-12*u);O.stroke()}
 O.globalCompositeOperation='source-atop';O.fillStyle='rgba(60,32,10,.20)';O.fillRect(cx-ww,by-34*u,ww*2,13*u);O.strokeStyle='rgba(255,236,190,.35)';O.lineWidth=Math.max(1,2*u);O.setLineDash([6*u,4*u]);O.beginPath();O.moveTo(cx-ww,by-28*u);O.lineTo(cx+ww,by-28*u);O.stroke();O.setLineDash([]);
 O.restore();
 if(window.__LKD&2){O.restore?0:0;M.save();M.setTransform(1,0,0,1,0,0);M.drawImage(_O,x0,y0,w,h,x0,y0,w,h);M.restore();return}
 // rim light on the lit edge
 const k=Math.max(3,6*u);R.setTransform(1,0,0,1,0,0);R.globalAlpha=1;R.globalCompositeOperation='source-over';R.clearRect(x0,y0,w,h);R.drawImage(_O,x0,y0,w,h,x0,y0,w,h);
 R.globalCompositeOperation='destination-out';R.drawImage(_O,x0,y0,w,h,x0-L*k,y0,w,h);R.globalCompositeOperation='source-in';R.fillStyle='rgba(255,226,160,.9)';R.fillRect(x0,y0,w,h);
 O.save();O.beginPath();O.rect(x0,y0,w,h);O.clip();O.globalCompositeOperation='source-atop';O.globalAlpha=.3;O.drawImage(_R,x0,y0,w,h,x0,y0,w,h);O.restore();
 M.save();M.setTransform(1,0,0,1,0,0);M.drawImage(_O,x0,y0,w,h,x0,y0,w,h);M.restore();
};


/* ---------- 4. faces: skin depth, cheeks, beard strands, hair sheen ---------- */
const _hd30=head;
head=function(o,h){_hd30(o,h);if(!window.__LOOK||(window.__LKD&2048)||window.__LKB&&0)return;
 try{
 const fw=o.fw||1,fh=o.fh||1,L=window.__LKL,T=h.turn||0;
 ctx.save();ctx.beginPath();ctx.ellipse(0,0,52*fw,58*fh,0,0,7);ctx.clip();
 // key light: forehead/cheek highlight on the lit side, shade on the other
 let g=ctx.createRadialGradient(L*22,-22,2,L*10,-6,70);g.addColorStop(0,'rgba(255,238,210,.20)');g.addColorStop(1,'rgba(255,238,210,0)');ctx.fillStyle=g;ctx.fillRect(-70,-70,140,140);
 g=ctx.createLinearGradient(-L*56,0,-L*8,0);g.addColorStop(0,'rgba(90,40,30,.20)');g.addColorStop(1,'rgba(90,40,30,0)');ctx.fillStyle=g;ctx.fillRect(-70,-70,140,140);
 // warm cheeks (only when no full beard covers them) and under-brow shade
 const bd=o.beard&&o.beard!=='none';
 if(!bd&&!o.veil){for(const sx of [-1,1]){const cxk=sx*28+T*8;g=ctx.createRadialGradient(cxk,16,1,cxk,16,17);g.addColorStop(0,'rgba(232,110,95,.20)');g.addColorStop(1,'rgba(232,110,95,0)');ctx.fillStyle=g;ctx.fillRect(cxk-20,-2,40,40)}}
 g=ctx.createLinearGradient(0,-22,0,-2);g.addColorStop(0,'rgba(70,35,20,.10)');g.addColorStop(1,'rgba(70,35,20,0)');ctx.fillStyle=g;ctx.fillRect(-54,-22,108,22);
 // chin / jaw shade
 g=ctx.createLinearGradient(0,34,0,60*fh);g.addColorStop(0,'rgba(70,35,20,0)');g.addColorStop(1,'rgba(70,35,20,.16)');ctx.fillStyle=g;ctx.fillRect(-60,30,120,40);
 // beard: strands + sheen
 if(bd&&o.beard!=='stubble'){ctx.lineCap='round';for(let i=-5;i<=5;i++){const bx=i*8+T*6;ctx.strokeStyle='rgba(0,0,0,.14)';ctx.lineWidth=1.8;ctx.beginPath();ctx.moveTo(bx*.9,16);ctx.quadraticCurveTo(bx*1.08+(i%2)*3,34,bx*.8,60);ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.08)';ctx.lineWidth=1.3;ctx.beginPath();ctx.moveTo(bx*.9+3,18);ctx.quadraticCurveTo(bx*1.08+(i%2)*3+3,34,bx*.8+3,58);ctx.stroke()}}
 ctx.restore();
 // hair sheen (short/long/curly hair only, no head-covering)
 if(o.hair&&!o.cloth&&!o.veil&&!o.turban&&!o.mitre&&!o.helmet&&!o.crown&&!o.nemes&&!o.wig&&(o.long||o.short||o.curly)){ctx.save();ctx.strokeStyle='rgba(255,255,255,.22)';ctx.lineWidth=5;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-34+L*-2,-50);ctx.quadraticCurveTo(-8*L-6,-66,26,-58);ctx.stroke();ctx.lineWidth=2;ctx.strokeStyle='rgba(255,255,255,.18)';ctx.beginPath();ctx.moveTo(-26,-44);ctx.quadraticCurveTo(0,-58,30,-48);ctx.stroke();ctx.restore()}
 }catch(e){}
};

/* ---------- 2. better goat ---------- */
function goat2(x,y,s,st,t){
 const OUTc=(typeof OUT!=='undefined'?OUT:'#3a2a1c');
 ctx.save();ctx.translate(x,y);ctx.scale(s*1.3,s*1.3);
 const ph=x*.075,b=Math.sin(t*2.6)*1.2,fur='#f1eadb',fur2='#cdbfa6',shade='#a8977c';
 const E=(cx,cy,rx,ry,fill,rot,lw)=>{ctx.beginPath();ctx.ellipse(cx,cy,rx,ry,rot||0,0,7);ctx.fillStyle=fill;ctx.fill();ctx.strokeStyle=OUTc;ctx.lineWidth=lw||3;ctx.stroke()};
 const grad=(cx,cy,r,c0,c1)=>{const g=ctx.createRadialGradient(cx-r*.3,cy-r*.4,r*.1,cx,cy,r*1.1);g.addColorStop(0,c0);g.addColorStop(1,c1);return g};
 // ground shadow
 ctx.fillStyle='rgba(60,35,15,.30)';ctx.beginPath();ctx.ellipse(4,2,74,9,0,0,7);ctx.fill();
 // legs: [hipx, swing, near]
 const leg=(hx,sw,near)=>{const kx=hx+sw*.35,fx=hx+sw;const pts=[[hx,-62+b],[kx,-32],[fx,-5]];
  for(const [lw,col] of [[12.5,OUTc],[9,near?fur:fur2]]){ctx.strokeStyle=col;ctx.lineWidth=lw;ctx.lineCap='round';ctx.lineJoin='round';ctx.beginPath();ctx.moveTo(pts[0][0],pts[0][1]);ctx.lineTo(pts[1][0],pts[1][1]);ctx.lineTo(pts[2][0],pts[2][1]);ctx.stroke()}
  ctx.fillStyle='#4a3a2a';ctx.beginPath();ctx.roundRect(fx-5.5,-8,11,9,2);ctx.fill()};
 const A=Math.sin(ph)*10,B=Math.sin(ph+Math.PI)*10;
 leg(-36,A*.8,0);leg(34,B*.8,0);
 // tail
 ctx.strokeStyle=OUTc;ctx.lineWidth=9;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-50,-88+b);ctx.lineTo(-60,-104+b);ctx.stroke();ctx.strokeStyle=fur;ctx.lineWidth=5.5;ctx.beginPath();ctx.moveTo(-50,-88+b);ctx.lineTo(-60,-104+b);ctx.stroke();
 // body
 ctx.beginPath();ctx.moveTo(-52,-78+b);ctx.bezierCurveTo(-56,-104+b,-22,-108+b,4,-104+b);ctx.bezierCurveTo(28,-102+b,46,-100+b,52,-92+b);ctx.bezierCurveTo(56,-70+b,40,-50+b,6,-50+b);ctx.bezierCurveTo(-30,-48+b,-56,-56+b,-52,-78+b);ctx.closePath();
 const bg=ctx.createLinearGradient(0,-108+b,0,-48+b);bg.addColorStop(0,fur);bg.addColorStop(.55,fur);bg.addColorStop(1,fur2);ctx.fillStyle=bg;ctx.fill();ctx.strokeStyle=OUTc;ctx.lineWidth=3;ctx.stroke();
 // fur shading + shaggy strokes
 ctx.save();ctx.clip();const sg=ctx.createLinearGradient(-50,0,56,0);sg.addColorStop(0,'rgba(255,230,180,.18)');sg.addColorStop(1,'rgba(70,45,90,.22)');ctx.fillStyle=sg;ctx.fillRect(-70,-120,140,90);
 ctx.strokeStyle='rgba(120,100,70,.35)';ctx.lineWidth=1.6;for(let i=0;i<16;i++){const fx=-44+i*6.2,fy=-62+Math.sin(i*2.3)*9+b;ctx.beginPath();ctx.moveTo(fx,fy-12);ctx.quadraticCurveTo(fx+3,fy,fx-2,fy+14);ctx.stroke()}
 ctx.restore();
 // shaggy belly fringe
 ctx.strokeStyle=OUTc;ctx.lineWidth=2;ctx.fillStyle=fur2;for(let i=0;i<9;i++){const fx=-34+i*8.5;ctx.beginPath();ctx.moveTo(fx-4,-51+b);ctx.lineTo(fx,-42+b+(i%2)*3);ctx.lineTo(fx+4,-51+b);ctx.fill();ctx.stroke()}
 // near legs (in front of body)
 leg(-24,B*.8,1);leg(44,A*.8,1);
 // neck
 ctx.beginPath();ctx.moveTo(34,-100+b);ctx.bezierCurveTo(52,-112+b,58,-128+b,66,-134+b);ctx.lineTo(86,-116+b);ctx.bezierCurveTo(74,-100+b,60,-80+b,50,-70+b);ctx.closePath();const ng=ctx.createLinearGradient(34,0,86,0);ng.addColorStop(0,fur);ng.addColorStop(1,fur2);ctx.fillStyle=ng;ctx.fill();ctx.strokeStyle=OUTc;ctx.lineWidth=3;ctx.stroke();
 // far ear
 E(62,-140+b,14,6,shade,-.5,2.5);
 // head
 ctx.save();ctx.translate(82,-126+b);ctx.rotate(.18);
 ctx.beginPath();ctx.moveTo(-14,-14);ctx.bezierCurveTo(4,-24,30,-16,40,-2);ctx.bezierCurveTo(46,6,40,14,30,16);ctx.bezierCurveTo(14,20,-8,14,-16,4);ctx.closePath();const hg=ctx.createLinearGradient(-14,-20,30,16);hg.addColorStop(0,fur);hg.addColorStop(1,fur2);ctx.fillStyle=hg;ctx.fill();ctx.strokeStyle=OUTc;ctx.lineWidth=3;ctx.stroke();
 // muzzle + nostril + mouth
 E(35,4,9,7.5,'#e6d7c0',0,2.2);ctx.fillStyle='#5a3a30';ctx.beginPath();ctx.ellipse(40,1,2.2,1.6,0,0,7);ctx.fill();ctx.strokeStyle='#5a3a30';ctx.lineWidth=1.8;ctx.beginPath();ctx.moveTo(27,9);ctx.quadraticCurveTo(34,13,41,9);ctx.stroke();
 // eye: amber with slit pupil
 ctx.fillStyle='#e8b23a';ctx.beginPath();ctx.ellipse(16,-4,6.2,5,0,0,7);ctx.fill();ctx.strokeStyle=OUTc;ctx.lineWidth=2;ctx.stroke();ctx.fillStyle='#1a1208';ctx.beginPath();ctx.roundRect(13.6,-6.6,4.6,4.4,2);ctx.fill();ctx.fillStyle='rgba(255,255,255,.85)';ctx.beginPath();ctx.arc(14.4,-6,1.2,0,7);ctx.fill();
 // beard: shaggy, hangs from the chin
 ctx.beginPath();ctx.moveTo(24,14);ctx.quadraticCurveTo(22,30+Math.sin(t*2)*1.2,30,42);ctx.quadraticCurveTo(34,28,38,14);ctx.closePath();ctx.fillStyle=fur2;ctx.fill();ctx.strokeStyle=OUTc;ctx.lineWidth=2.4;ctx.stroke();
 // horns: ridged, sweep back
 for(const [hx,off] of [[-2,0],[10,5]]){ctx.strokeStyle=OUTc;ctx.lineWidth=9.5;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(hx,-16);ctx.quadraticCurveTo(hx-10,-46-off,hx-34,-44-off);ctx.stroke();ctx.strokeStyle='#a98a5a';ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(hx,-16);ctx.quadraticCurveTo(hx-10,-46-off,hx-34,-44-off);ctx.stroke();
  ctx.strokeStyle='rgba(60,40,20,.6)';ctx.lineWidth=1.4;for(let i=1;i<6;i++){const q=i/6,qx=(1-q)*(1-q)*hx+2*q*(1-q)*(hx-10)+q*q*(hx-34),qy=(1-q)*(1-q)*-16+2*q*(1-q)*(-46-off)+q*q*(-44-off);ctx.beginPath();ctx.moveTo(qx-1,qy-4);ctx.lineTo(qx+1,qy+4);ctx.stroke()}}
 // near ear
 E(6,-8,15,6.5,fur2,.55,2.5);ctx.fillStyle='rgba(200,130,120,.55)';ctx.beginPath();ctx.ellipse(6,-8,9,3,.55,0,7);ctx.fill();
 ctx.restore();ctx.restore()}

const _dp30=drawProp;
drawProp=function(p,st,t){if(window.__LOOK&&p.t==='goat'&&!p.dead){goat2(st.x,st.y,st.s,st,t);return}return _dp30(p,st,t)};

/* ---------- 3. depth ---------- */
// aerial haze: distant hill layers melt into warm light
const _hl=hillLayer;
hillLayer=function(cam,k,base,amp,col,seed,hz){_hl(cam,k,base,amp,col,seed,hz);if(!window.__LOOK||k>=.55)return;
 ctx.save();const a=.34*(1-k/.55),y0=base-amp*1.7,g=ctx.createLinearGradient(0,y0,0,base+110);g.addColorStop(0,'rgba(255,236,200,0)');g.addColorStop(.6,`rgba(255,232,190,${a})`);g.addColorStop(1,'rgba(255,232,190,0)');ctx.fillStyle=g;ctx.fillRect(-800,y0,W+2400,base+110-y0);ctx.restore()};
// sun glow + shafts, ground grain, ripples, light gradient
const _bd=bgDesert;
bgDesert=function(T,cam,o){_bd(T,cam,o);if(!window.__LOOK)return;
 ctx.save();
 const sx=(o.sx===undefined?420:o.sx),sy=(o.sy===undefined?420:o.sy);
 // ground light + grain
 ctx.beginPath();ctx.rect(-800,660,W+2400,H-660);ctx.clip();
 let g=ctx.createLinearGradient(0,0,W,0);g.addColorStop(0,'rgba(255,220,150,.26)');g.addColorStop(.5,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(70,40,110,.25)');ctx.globalCompositeOperation='soft-light';ctx.fillStyle=g;ctx.fillRect(-800,660,W+2400,H-660);
 ctx.globalAlpha=.22;ctx.fillStyle=grainPat();ctx.fillRect(-800,660,W+2400,H-660);ctx.globalAlpha=1;
 // dune ripples: shaded + lit strokes
 ctx.globalCompositeOperation='source-over';for(let i=0;i<70;i++){const r1=Math.sin(i*12.9898)*43758.5453,r2=Math.sin(i*78.233)*12345.678,fx=(r1-Math.floor(r1))*W*1.2-100,fy=690+(r2-Math.floor(r2))*380,ln=40+fy*.06;ctx.lineWidth=2+(fy-690)/120;ctx.strokeStyle='rgba(110,60,25,.16)';ctx.beginPath();ctx.moveTo(fx,fy);ctx.quadraticCurveTo(fx+ln*.5,fy-5,fx+ln,fy);ctx.stroke();ctx.strokeStyle='rgba(255,235,190,.16)';ctx.beginPath();ctx.moveTo(fx,fy-3);ctx.quadraticCurveTo(fx+ln*.5,fy-8,fx+ln,fy-3);ctx.stroke()}
 ctx.restore();
 // sun glow + rays (additive)
 if(sx>-200&&sx<W+200){ctx.save();ctx.globalCompositeOperation='lighter';const gl=ctx.createRadialGradient(sx,sy,10,sx,sy,420);gl.addColorStop(0,'rgba(255,225,160,.20)');gl.addColorStop(.4,'rgba(255,200,120,.10)');gl.addColorStop(1,'rgba(255,190,110,0)');ctx.fillStyle=gl;ctx.fillRect(sx-450,sy-450,900,900);
  for(let i=0;i<7;i++){const a0=.28+i*.16,wd=.05+.02*Math.sin(i*3.1),al=.035+.02*Math.sin(T*.5+i*1.7),L=1700;const g2=ctx.createLinearGradient(sx,sy,sx+Math.cos(a0)*L,sy+Math.sin(a0)*L);g2.addColorStop(0,`rgba(255,226,160,${al*1.6})`);g2.addColorStop(1,'rgba(255,226,160,0)');ctx.fillStyle=g2;ctx.beginPath();ctx.moveTo(sx,sy);ctx.lineTo(sx+Math.cos(a0-wd)*L,sy+Math.sin(a0-wd)*L);ctx.lineTo(sx+Math.cos(a0+wd)*L,sy+Math.sin(a0+wd)*L);ctx.fill()}
  ctx.restore()}
};
// foreground dust motes + soft bokeh
const _fg=fgDesert;
fgDesert=function(T,cam){_fg(T,cam);if(!window.__LOOK||(window.__LKD&256))return;
 ctx.save();ctx.globalCompositeOperation='lighter';
 for(let i=0;i<46;i++){const r1=Math.sin(i*91.7+3.3)*43758.5,r2=Math.sin(i*47.3+9.1)*24634.6,r3=Math.sin(i*13.7+1.9)*9301.3,fr=a=>a-Math.floor(a);
  const x=((fr(r1)*W*1.1+T*(8+fr(r3)*16))%(W+120))-60,y=260+fr(r2)*700+Math.sin(T*.6+i)*14,rad=1+fr(r3)*2.2,al=.16+.26*fr(r1*r2);ctx.fillStyle=`rgba(255,236,190,${al})`;ctx.beginPath();ctx.arc(x,y,rad,0,7);ctx.fill()}
 for(let i=0;i<5;i++){const r=Math.sin(i*33.3+2)*1e4,fr=r-Math.floor(r),x=((fr*W*1.2+T*5*(1+i*.3))%(W+300))-150,y=520+((Math.sin(i*7.7)*1e3)%1+1)%1*420,rad=50+fr*60;const bg=ctx.createRadialGradient(x,y,0,x,y,rad);bg.addColorStop(0,'rgba(255,230,170,.025)');bg.addColorStop(1,'rgba(255,230,170,0)');ctx.fillStyle=bg;ctx.fillRect(x-rad,y-rad,rad*2,rad*2)}
 ctx.restore()};

/* ---------- 5. props: same light/shade/rim pass + material texture ---------- */
const _tex={};
function texPat(kind){if(_tex[kind])return _tex[kind];const t=document.createElement('canvas'),g=t.getContext('2d');
 if(kind==='wool'){t.width=t.height=16;g.strokeStyle='rgba(90,70,50,.9)';g.lineWidth=1.6;g.beginPath();g.arc(4,5,4,3.4,6.2);g.moveTo(12+4,12);g.arc(12,12,4,3.4,6.2);g.stroke();g.strokeStyle='rgba(255,255,255,.9)';g.beginPath();g.arc(5,3,3,3.6,5.2);g.moveTo(15,10);g.arc(13,10,3,3.6,5.2);g.stroke()}
 else if(kind==='stone'){t.width=64;t.height=32;g.strokeStyle='rgba(40,25,10,.9)';g.lineWidth=1.4;g.beginPath();g.moveTo(0,0.5);g.lineTo(64,0.5);g.moveTo(0,16.5);g.lineTo(64,16.5);g.moveTo(16.5,0);g.lineTo(16.5,16);g.moveTo(48.5,16);g.lineTo(48.5,32);g.stroke();g.strokeStyle='rgba(255,240,200,.7)';g.beginPath();g.moveTo(0,2);g.lineTo(64,2);g.moveTo(0,18);g.lineTo(64,18);g.stroke()}
 else{t.width=t.height=6;g.fillStyle='rgba(0,0,0,.6)';g.fillRect(1,1,1,1);g.fillRect(4,4,1,1);g.fillStyle='rgba(255,255,255,.6)';g.fillRect(3,1,1,1)}
 return _tex[kind]=ctx.createPattern(t,'repeat')}
function litProp(name,wb,hb,opt){
 const fn=window[name]||(typeof eval(name)==='function'?eval(name):null);if(!fn)return;
 const wrapped=function(x,y,s,...rest){
  if(!window.__LOOK||(window.__LKD&4096)||window.__LKB||!(s>0.25))return fn.call(this,x,y,s,...rest);
  const M=ctx,m=M.getTransform(),sc=Math.hypot(m.a,m.b)||1,cx=m.a*x+m.e,by=m.d*y+m.f,u=s*sc;
  const x0=Math.max(0,Math.floor(cx-wb*u)),x1=Math.min(W,Math.ceil(cx+wb*u)),y0=Math.max(0,Math.floor(by-hb*u)),y1=Math.min(H,Math.ceil(by+40*u)),w=x1-x0,h=y1-y0;
  if(w<20||h<20)return fn.call(this,x,y,s,...rest);
  _O=_O||mk();_R=_R||mk();const O=_O.getContext('2d'),R=_R.getContext('2d');
  O.setTransform(1,0,0,1,0,0);O.globalCompositeOperation='source-over';O.globalAlpha=1;O.filter='none';O.clearRect(x0,y0,w,h);O.setTransform(m);ctx=O;window.__LKB=1;
  let ret;try{ret=fn.call(this,x,y,s,...rest)}finally{ctx=M;window.__LKB=0}
  const L=window.__LKL;O.setTransform(1,0,0,1,0,0);O.save();O.beginPath();O.rect(x0,y0,w,h);O.clip();O.globalCompositeOperation='source-atop';
  let g=O.createLinearGradient(cx+L*wb*u*.8,0,cx-L*wb*u*.8,0);g.addColorStop(0,'rgba(255,214,150,.18)');g.addColorStop(.5,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(110,70,90,.14)');O.fillStyle=g;O.fillRect(x0,y0,w,h);
  g=O.createLinearGradient(0,by-hb*u*.7,0,by);g.addColorStop(0,'rgba(255,240,215,.06)');g.addColorStop(1,'rgba(120,70,30,.16)');O.fillStyle=g;O.fillRect(x0,y0,w,h);
  if(opt.tex){O.globalAlpha=opt.ta||.10;O.fillStyle=texPat(opt.tex);O.fillRect(x0,y0,w,h);O.globalAlpha=1}
  if(opt.shine){const ph=(((typeof window.__T==='number'?window.__T:0)*.25)%1);g=O.createLinearGradient(cx-wb*u*.6,by-hb*u*.7,cx+wb*u*.2,by-hb*u*.2);g.addColorStop(0,'rgba(255,250,200,0)');g.addColorStop(.45,'rgba(255,250,200,.30)');g.addColorStop(.6,'rgba(255,250,200,0)');O.fillStyle=g;O.fillRect(x0,y0,w,h)}
  O.restore();
  const k=Math.max(2.5,5*u);R.setTransform(1,0,0,1,0,0);R.globalAlpha=1;R.globalCompositeOperation='source-over';R.clearRect(x0,y0,w,h);R.drawImage(_O,x0,y0,w,h,x0,y0,w,h);R.globalCompositeOperation='destination-out';R.drawImage(_O,x0,y0,w,h,x0-L*k,y0,w,h);R.globalCompositeOperation='source-in';R.fillStyle='rgba(255,226,160,.9)';R.fillRect(x0,y0,w,h);
  O.save();O.beginPath();O.rect(x0,y0,w,h);O.clip();O.globalCompositeOperation='source-atop';O.globalAlpha=.3;O.drawImage(_R,x0,y0,w,h,x0,y0,w,h);O.restore();
  M.save();M.setTransform(1,0,0,1,0,0);M.drawImage(_O,x0,y0,w,h,x0,y0,w,h);M.restore();
  if(opt.glow){M.save();M.globalCompositeOperation='lighter';const gg=M.createRadialGradient(x,y-opt.glow[1]*s,4,x,y-opt.glow[1]*s,opt.glow[0]*s);gg.addColorStop(0,'rgba(255,170,70,.30)');gg.addColorStop(1,'rgba(255,120,30,0)');M.fillStyle=gg;M.fillRect(x-opt.glow[0]*s,y-opt.glow[1]*s-opt.glow[0]*s,opt.glow[0]*s*2,opt.glow[0]*s*2);M.restore()}
  return ret};
 try{window[name]=wrapped}catch(e){}
 try{eval(name+'=wrapped')}catch(e){}}

/* ---------- 5a. redrawn objects: young bull, bronze altar ---------- */
const _cow0=cowP;
cowP=function(x,y,s,fs,t,seed){if(!window.__LOOK)return _cow0(x,y,s,fs,t,seed);
 const sd=Math.abs(Math.floor((seed||0)*7))%3,coat=[['#b98a57','#8f6638','#d9b988'],['#6f4c34','#4a3222','#8f6a4c'],['#e9dcc2','#bfae8f','#fff6e2']][sd],w=Math.sin(t*1.8+(seed||0))*2,b=Math.sin(t*1.5)*1;
 const OUTc=(typeof OUT!=='undefined'?OUT:'#3a2a1c'),P=(fill)=>{ctx.fillStyle=fill;ctx.fill();ctx.strokeStyle=OUTc;ctx.lineWidth=3;ctx.stroke()};
 ctx.save();ctx.translate(x,y);ctx.scale(s*fs,s);
 ctx.fillStyle='rgba(60,30,0,.28)';ctx.beginPath();ctx.ellipse(0,4,92,10,0,0,7);ctx.fill();
 const leg=(lx,near)=>{ctx.strokeStyle=OUTc;ctx.lineWidth=21;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(lx,-58);ctx.lineTo(lx+(near?2:-2),-8);ctx.stroke();ctx.strokeStyle=near?coat[0]:coat[1];ctx.lineWidth=16;ctx.beginPath();ctx.moveTo(lx,-58);ctx.lineTo(lx+(near?2:-2),-8);ctx.stroke();ctx.fillStyle='#2b1f16';ctx.beginPath();ctx.roundRect(lx-8+(near?2:-2),-12,16,13,3);ctx.fill()};
 leg(-52,0);leg(40,0);
 // tail
 ctx.strokeStyle=OUTc;ctx.lineWidth=8;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-74,-92+b);ctx.quadraticCurveTo(-92,-70,-88+w,-34);ctx.stroke();ctx.strokeStyle=coat[1];ctx.lineWidth=4.5;ctx.beginPath();ctx.moveTo(-74,-92+b);ctx.quadraticCurveTo(-92,-70,-88+w,-34);ctx.stroke();ctx.fillStyle='#2b1f16';ctx.beginPath();ctx.ellipse(-88+w,-30,7,13,0,0,7);ctx.fill();
 // body with shoulder hump
 ctx.beginPath();ctx.moveTo(-76,-84+b);ctx.bezierCurveTo(-74,-116+b,-30,-118+b,0,-112+b);ctx.bezierCurveTo(24,-118+b,52,-132+b,64,-112+b);ctx.bezierCurveTo(84,-100+b,84,-70+b,66,-58+b);ctx.bezierCurveTo(30,-46+b,-30,-44+b,-62,-52+b);ctx.bezierCurveTo(-84,-58+b,-82,-76+b,-76,-84+b);ctx.closePath();
 const bg=ctx.createLinearGradient(0,-130+b,0,-44+b);bg.addColorStop(0,coat[2]);bg.addColorStop(.35,coat[0]);bg.addColorStop(1,coat[1]);P(bg);
 ctx.save();ctx.clip();ctx.strokeStyle='rgba(60,35,15,.22)';ctx.lineWidth=2;for(let i=0;i<22;i++){const fx=-70+i*7,fy=-84+Math.sin(i*1.9)*10+b;ctx.beginPath();ctx.moveTo(fx,fy-14);ctx.quadraticCurveTo(fx+3,fy,fx-2,fy+16);ctx.stroke()}ctx.fillStyle='rgba(30,15,5,.20)';ctx.beginPath();ctx.ellipse(0,-44+b,86,20,0,0,7);ctx.fill();ctx.restore();
 leg(-30,1);leg(58,1);
 // head, lowered, broad muzzle
 ctx.save();ctx.translate(84,-92+b+w*.4);ctx.rotate(.22);ctx.scale(1.15,1.15);
 ctx.beginPath();ctx.moveTo(-14,-22);ctx.bezierCurveTo(10,-30,34,-20,44,-2);ctx.bezierCurveTo(52,10,46,24,34,26);ctx.bezierCurveTo(14,30,-8,24,-18,8);ctx.closePath();const hg=ctx.createLinearGradient(-10,-24,40,26);hg.addColorStop(0,coat[0]);hg.addColorStop(1,coat[1]);P(hg);
 ctx.beginPath();ctx.ellipse(38,14,15,12,.2,0,7);P('#e3b3a0');ctx.fillStyle='#5a3028';ctx.beginPath();ctx.ellipse(42,12,2.6,2,0,0,7);ctx.fill();ctx.beginPath();ctx.ellipse(34,17,2.4,1.8,0,0,7);ctx.fill();
 // eye
 ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(14,-8,5.2,4.2,0,0,7);ctx.fill();ctx.strokeStyle=OUTc;ctx.lineWidth=1.8;ctx.stroke();ctx.fillStyle='#1a0f08';ctx.beginPath();ctx.arc(15.2,-8,2.8,0,7);ctx.fill();
 // horns
 for(const [hx,ho] of [[-4,0],[8,4]]){ctx.strokeStyle=OUTc;ctx.lineWidth=11;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(hx,-22);ctx.quadraticCurveTo(hx-12,-50-ho,hx+10,-62-ho);ctx.stroke();ctx.strokeStyle='#efe2c0';ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(hx,-22);ctx.quadraticCurveTo(hx-12,-50-ho,hx+10,-62-ho);ctx.stroke()}
 // ears
 ctx.fillStyle=coat[1];ctx.beginPath();ctx.ellipse(-16,-14,14,7,-.35,0,7);P(coat[1]);
 ctx.restore();ctx.restore()};

const _ba0=baltarP;
baltarP=function(x,y,s,g,t){if(!window.__LOOK)return _ba0(x,y,s,g,t);
 const OUTc=(typeof OUT!=='undefined'?OUT:'#3a2a1c');ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 ctx.fillStyle='rgba(40,20,0,.30)';ctx.beginPath();ctx.ellipse(0,6,130,13,0,0,7);ctx.fill();
 // carrying poles + rings
 ctx.strokeStyle='#5a3c1a';ctx.lineWidth=9;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-150,-34);ctx.lineTo(150,-34);ctx.stroke();ctx.strokeStyle='#8a5e30';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-150,-36);ctx.lineTo(150,-36);ctx.stroke();
 // far horns
 ctx.fillStyle='#b8763a';ctx.strokeStyle=OUTc;ctx.lineWidth=3;for(const sx of [-1,1]){ctx.beginPath();ctx.moveTo(sx*64,-116);ctx.quadraticCurveTo(sx*72,-136,sx*56,-140);ctx.lineTo(sx*52,-124);ctx.closePath();ctx.fill();ctx.stroke()}
 // body: bronze
 const bg=ctx.createLinearGradient(-92,-108,92,-2);bg.addColorStop(0,'#e0a35c');bg.addColorStop(.5,'#b9783a');bg.addColorStop(1,'#7f4d25');
 ctx.fillStyle=bg;ctx.strokeStyle=OUTc;ctx.lineWidth=4;ctx.beginPath();ctx.roundRect(-92,-108,184,106,6);ctx.fill();ctx.stroke();
 ctx.save();ctx.clip();ctx.strokeStyle='rgba(60,30,10,.35)';ctx.lineWidth=2;for(let r=0;r<3;r++)for(let i=-84;i<=84;i+=14){ctx.fillStyle='rgba(60,30,10,.45)';ctx.beginPath();ctx.arc(i+(r%2)*7,-84+r*30,2.3,0,7);ctx.fill();ctx.fillStyle='rgba(255,230,170,.35)';ctx.beginPath();ctx.arc(i+(r%2)*7-.8,-85+r*30,1,0,7);ctx.fill()}
 ctx.strokeStyle='rgba(50,25,8,.5)';ctx.lineWidth=2.5;for(const yy of [-68,-38]){ctx.beginPath();ctx.moveTo(-92,yy);ctx.lineTo(92,yy);ctx.stroke()}ctx.restore();
 // rim ledge + grate
 ctx.fillStyle='#d9a25e';ctx.strokeStyle=OUTc;ctx.lineWidth=3.5;ctx.beginPath();ctx.roundRect(-100,-120,200,16,4);ctx.fill();ctx.stroke();
 ctx.fillStyle='#2a1a10';ctx.beginPath();ctx.roundRect(-88,-118,176,8,3);ctx.fill();ctx.strokeStyle='#6a5a4a';ctx.lineWidth=1.6;for(let i=-80;i<=80;i+=10){ctx.beginPath();ctx.moveTo(i,-118);ctx.lineTo(i,-110);ctx.stroke()}
 if(g>0){const cg=ctx.createRadialGradient(0,-112,4,0,-112,90);cg.addColorStop(0,'rgba(255,150,40,'+Math.min(.6,.5*g)+')');cg.addColorStop(1,'rgba(255,90,20,0)');ctx.fillStyle=cg;ctx.fillRect(-100,-180,200,90)}
 // front horns (curled outward)
 for(const sx of [-1,1]){ctx.fillStyle='#d99a54';ctx.strokeStyle=OUTc;ctx.lineWidth=3.5;ctx.beginPath();ctx.moveTo(sx*92,-118);ctx.quadraticCurveTo(sx*100,-146,sx*84,-152);ctx.quadraticCurveTo(sx*88,-140,sx*76,-118);ctx.closePath();ctx.fill();ctx.stroke()}
 if(g>0){for(const [dx,s2] of [[-30,1],[8,1.3],[40,.9]])flame(dx,-116,s2*g,t+dx,1)}
 ctx.restore()};


/* ---------- 5b. detail passes: ark panels, lampstand sheen, goat-hair tent weave ---------- */
const _ark0=arkP;
arkP=function(x,y,s,g,t){_ark0(x,y,s,g,t);if(!window.__LOOK)return;
 ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 // embossed panel + studs + crown molding on the chest
 ctx.strokeStyle='rgba(255,246,190,.55)';ctx.lineWidth=2.4;ctx.beginPath();ctx.roundRect(-140,-90,280,66,6);ctx.stroke();ctx.strokeStyle='rgba(110,70,6,.55)';ctx.lineWidth=2;ctx.beginPath();ctx.roundRect(-136,-86,272,58,5);ctx.stroke();
 for(const [px,py] of [[-140,-90],[140,-90],[-140,-24],[140,-24],[0,-90],[0,-24],[-70,-90],[70,-90],[-70,-24],[70,-24]]){ctx.fillStyle='#fff0a8';ctx.beginPath();ctx.arc(px,py,4,0,7);ctx.fill();ctx.strokeStyle='rgba(110,70,6,.7)';ctx.lineWidth=1.4;ctx.stroke()}
 // diamond pattern inside the panel
 ctx.strokeStyle='rgba(120,80,10,.22)';ctx.lineWidth=1.6;for(let i=-120;i<=120;i+=40){ctx.beginPath();ctx.moveTo(i,-57);ctx.lineTo(i+20,-76);ctx.lineTo(i+40,-57);ctx.lineTo(i+20,-38);ctx.closePath();ctx.stroke()}
 // lid sparkle
 const sp=.5+.5*Math.sin((typeof t==='number'?t:0)*2.2);ctx.fillStyle=`rgba(255,255,230,${.25+.35*sp})`;ctx.beginPath();ctx.arc(-110,-108,3.2,0,7);ctx.fill();ctx.beginPath();ctx.arc(120,-108,2.6,0,7);ctx.fill();
 ctx.restore()};

const _ls0=lampstandP;
lampstandP=function(x,y,s,g,t){_ls0(x,y,s,g,t);if(!window.__LOOK)return;
 ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineCap='round';
 ctx.strokeStyle='rgba(255,250,205,.65)';ctx.lineWidth=2.6;ctx.beginPath();ctx.moveTo(-2.5,-34);ctx.lineTo(-2.5,-244);ctx.stroke();
 for(const k of [1,2,3]){const w=k*36,h=-170-k*12;for(const sg of [-1,1]){ctx.beginPath();ctx.moveTo(sg*1.5,-70);ctx.quadraticCurveTo(sg*w-sg*2.5,-62,sg*w-sg*2.5,h);ctx.strokeStyle='rgba(255,250,205,.5)';ctx.lineWidth=2.2;ctx.stroke()}}
 // knops: small bulges with a dark ring shadow
 for(const ky of [-60,-110,-150,-200]){ctx.fillStyle='#e8b428';ctx.strokeStyle='rgba(60,35,0,.8)';ctx.lineWidth=2.4;ctx.beginPath();ctx.ellipse(0,ky,11,6.5,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='rgba(255,250,210,.6)';ctx.beginPath();ctx.ellipse(-3,ky-1.6,4,1.8,0,0,7);ctx.fill()}
 ctx.restore()};

const _tw0=tentW;
tentW=function(x,y,s,t){_tw0(x,y,s,t);if(!window.__LOOK)return;
 ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 ctx.beginPath();ctx.moveTo(-270,0);ctx.lineTo(-170,-230);ctx.quadraticCurveTo(-20,-260,120,-262);ctx.lineTo(310,0);ctx.closePath();ctx.clip();
 // woven goat-hair bands
 for(let i=0;i<14;i++){const yy=-250+i*19;ctx.fillStyle=i%2?'rgba(20,10,4,.22)':'rgba(140,100,60,.10)';ctx.fillRect(-300,yy,640,9)}
 ctx.strokeStyle='rgba(0,0,0,.20)';ctx.lineWidth=1.3;for(let i=0;i<90;i++){const fx=-280+i*7;ctx.beginPath();ctx.moveTo(fx,-262);ctx.lineTo(fx-18,0);ctx.stroke()}
 // sun on the high side, shade low
 const g=ctx.createLinearGradient(-270,-260,310,0);g.addColorStop(0,'rgba(255,200,130,.20)');g.addColorStop(.6,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(30,10,40,.30)');ctx.fillStyle=g;ctx.fillRect(-300,-270,640,290);
 // patches
 ctx.fillStyle='rgba(92,64,40,.5)';ctx.strokeStyle='rgba(20,10,4,.6)';ctx.lineWidth=1.6;ctx.beginPath();ctx.roundRect(150,-130,48,36,4);ctx.fill();ctx.stroke();ctx.beginPath();ctx.roundRect(-170,-90,40,30,4);ctx.fill();ctx.stroke();
 ctx.restore();
 // guy ropes and pegs
 ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle='rgba(120,90,50,.85)';ctx.lineWidth=2.4;for(const [ax,ay,bx,by] of [[-170,-230,-330,34],[120,-262,336,30]]){ctx.beginPath();ctx.moveTo(ax,ay);ctx.quadraticCurveTo((ax+bx)/2,(ay+by)/2+14,bx,by);ctx.stroke();ctx.fillStyle='#6a4a30';ctx.beginPath();ctx.moveTo(bx-4,by-8);ctx.lineTo(bx+4,by-8);ctx.lineTo(bx,by+12);ctx.fill()}
 ctx.restore()};

litProp('lamb',150,160,{tex:'wool',ta:.13});
litProp('sheep',150,160,{tex:'wool',ta:.13});
litProp('cowP',200,220,{tex:'grain',ta:.10});
litProp('baltarP',480,460,{tex:'stone',ta:.16,glow:[220,150]});
litProp('arkP',420,460,{tex:'grain',ta:.06,shine:1});

/* ---------- 6. interiors and night: glow, shafts, floor light, embers ---------- */
function wrapBg(name,kind){let fn;try{fn=eval(name)}catch(e){return}if(typeof fn!=='function')return;
 const nw=function(T,cam,o){fn.call(this,T,cam,o);if(!window.__LOOK||(window.__LKD&8192))return;
  ctx.save();ctx.globalCompositeOperation='lighter';
  if(kind==='inside'){const gg=ctx.createRadialGradient(W/2,180,20,W/2,300,900);gg.addColorStop(0,'rgba(255,210,130,.16)');gg.addColorStop(1,'rgba(255,170,80,0)');ctx.fillStyle=gg;ctx.fillRect(0,0,W,H);
   for(let i=0;i<5;i++){const x=W*(.18+i*.16),wd=70+30*Math.sin(i*2.1),al=.035+.02*Math.sin(T*.6+i*1.3);const g2=ctx.createLinearGradient(x,0,x+160,H);g2.addColorStop(0,`rgba(255,226,160,${al*1.6})`);g2.addColorStop(1,'rgba(255,226,160,0)');ctx.fillStyle=g2;ctx.beginPath();ctx.moveTo(x-wd/2,0);ctx.lineTo(x+wd/2,0);ctx.lineTo(x+wd/2+200,H);ctx.lineTo(x-wd/2+200,H);ctx.fill()}}
  else{const gg=ctx.createRadialGradient(W*.75,160,10,W*.75,160,700);gg.addColorStop(0,'rgba(150,170,255,.16)');gg.addColorStop(1,'rgba(90,110,220,0)');ctx.fillStyle=gg;ctx.fillRect(0,0,W,H);}
  // drifting motes / embers / fireflies
  for(let i=0;i<34;i++){const a=Math.sin(i*91.7+3.3)*43758.5,b=Math.sin(i*47.3+9.1)*24634.6,c=Math.sin(i*13.7+1.9)*9301.3,fr=q=>q-Math.floor(q);const x=((fr(a)*W*1.1+T*(6+fr(c)*12))%(W+100))-50,y=(kind==='inside'?200:300)+fr(b)*650+Math.sin(T*.7+i)*16-(kind==='inside'?0:((T*10*fr(c))%120));
   ctx.fillStyle=kind==='inside'?`rgba(255,230,170,${.14+.22*fr(a*b)})`:`rgba(255,200,120,${.10+.2*fr(a*b)*(.6+.4*Math.sin(T*3+i))})`;ctx.beginPath();ctx.arc(x,y,1+fr(c)*2,0,7);ctx.fill()}
  ctx.restore();
  // floor light / depth vignette
  ctx.save();ctx.globalCompositeOperation='soft-light';const fg=ctx.createLinearGradient(0,0,0,H);fg.addColorStop(0,kind==='inside'?'rgba(255,200,130,.18)':'rgba(120,140,255,.16)');fg.addColorStop(.6,'rgba(255,255,255,0)');fg.addColorStop(1,'rgba(40,30,80,.26)');ctx.fillStyle=fg;ctx.fillRect(0,0,W,H);ctx.restore()};
 try{eval(name+'=nw')}catch(e){}}
for(const n of ['bgTemple','bgTabernacle','bgInterior','bgChamber','bgPalace','bgThrone','bgPrison','bgCave'])wrapBg(n,'inside');
for(const n of ['bgNightCamp','bgCityNight'])wrapBg(n,'night');

// split-tone grade over outdoor scenes: warm top, cool bottom
const _ds30=drawScene;
drawScene=function(sc,t){_ds30(sc,t);if(!window.__LOOK||(window.__LKD&512)||!(sc.bg==='desert'||sc.bg==='camp'))return;
 ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.globalCompositeOperation='soft-light';const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(255,190,110,.10)');g.addColorStop(.55,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(60,60,130,.12)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 // win back the colour the haze and glow take away
 _R=_R||mk();const R=_R.getContext('2d');R.setTransform(1,0,0,1,0,0);R.globalCompositeOperation='copy';R.filter='none';R.globalAlpha=1;R.drawImage(c,0,0);ctx.globalCompositeOperation='copy';ctx.filter='saturate(1.16) contrast(1.05)';ctx.drawImage(_R,0,0);ctx.filter='none';ctx.restore()};
})();
