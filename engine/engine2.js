function HOLDAT(h,t){if(!h)return null;if(!Array.isArray(h))return h;let r=null;for(const [u,v] of h){if(t>=u)r=v}return r}
/* ===== engine2: props, new backgrounds, cards, overrides ===== */
const sm=(a,b,x)=>{const y=clamp((x-a)/(b-a),0,1);return y*y*(3-2*y)};
function rr(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.lineTo(x+w-r,y);ctx.quadraticCurveTo(x+w,y,x+w,y+r);ctx.lineTo(x+w,y+h-r);ctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);ctx.lineTo(x+r,y+h);ctx.quadraticCurveTo(x,y+h,x,y+h-r);ctx.lineTo(x,y+r);ctx.quadraticCurveTo(x,y,x+r,y);ctx.closePath()}
/* ---- sky presets ---- */
const SKY={
 day:['#f2b878','#f8d9a0','#fdeccd'],sunset:['#e07a5a','#f2a672','#fbd8a0'],dawn:['#8a7ab0','#f0a890','#fbdcb0'],harsh:['#f6e2b4','#fbefcf','#fff6e0'],
 gold:['#d9a05a','#f0c888','#fbe2b4'],night:['#0b1030','#241c4a','#6a4a6a']};
function skyNight(T,o){const g=ctx.createLinearGradient(0,0,0,H*.75);g.addColorStop(0,'#070b22');g.addColorStop(.55,'#1c1a46');g.addColorStop(1,'#5a3f62');ctx.fillStyle=g;ctx.fillRect(-800,-400,W+2400,H+800);
 const R=rng(9);for(let i=0;i<170;i++){const x=R()*W,y=R()*H*.7,r=.8+R()*2.2,tw=.5+.5*Math.sin(T*(1+R()*2)+i);ctx.fillStyle=`rgba(255,246,220,${.35+.65*tw})`;ell(x,y,r,r)}
 const mg=ctx.createRadialGradient(1500,200,10,1500,200,260);mg.addColorStop(0,'rgba(255,248,220,.5)');mg.addColorStop(1,'rgba(255,248,220,0)');ctx.fillStyle=mg;ctx.fillRect(1100,-100,800,600);ctx.fillStyle='#f6efd8';ell(1500,200,44,44);ctx.fillStyle='rgba(180,170,150,.5)';ell(1488,190,10,10);ell(1514,212,7,7)}
function skyX(T,o){if(o.sky==='night'){skyNight(T,o);return}const p=SKY[o.sky||'day'];skyBg(T,o.top||p[0],o.mid||p[1],o.bot||p[2],o.sx||420,o.sy||420)}
/* ---- scenery pieces ---- */
function rock(x,y,s,col){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle=col||'#9a7e5e';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(-60,0);ctx.quadraticCurveTo(-64,-40,-24,-52);ctx.quadraticCurveTo(14,-66,50,-38);ctx.quadraticCurveTo(70,-10,60,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='rgba(255,230,180,.25)';ctx.beginPath();ctx.moveTo(-40,-30);ctx.quadraticCurveTo(-20,-52,14,-50);ctx.quadraticCurveTo(-10,-40,-40,-30);ctx.fill();ctx.restore()}
function scrub(x,y,s,t,col){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=col||'#7a6a3a';ctx.lineWidth=4;ctx.lineCap='round';for(let i=0;i<9;i++){const a=-Math.PI/2+(i-4)*.26,L=60+(i%3)*22,sw=Math.sin(t*1.4+i)*4;ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(Math.cos(a)*L*.5+sw,Math.sin(a)*L*.5,Math.cos(a)*L+sw*1.5,Math.sin(a)*L);ctx.stroke();ctx.fillStyle=i%2?'#8a7a44':'#6f7a40';ell(Math.cos(a)*L+sw*1.5,Math.sin(a)*L,9,6)}ctx.restore()}
function flame(x,y,s,t,a=1){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.globalAlpha=a;const gl=ctx.createRadialGradient(0,-30,5,0,-30,160);gl.addColorStop(0,'rgba(255,170,70,.55)');gl.addColorStop(1,'rgba(255,120,40,0)');ctx.fillStyle=gl;ctx.fillRect(-170,-200,340,340);
 for(let i=0;i<5;i++){const fh=62+Math.sin(t*13+i*2.1)*16-Math.abs(i-2)*14,fx=(i-2)*13;ctx.fillStyle=['#d8420f','#ef6a1a','#f59a2a','#fcc84a','#fff0a0'][Math.abs(i-2)+0>4?4:Math.abs(i-2)];ctx.beginPath();ctx.moveTo(fx-12,0);ctx.quadraticCurveTo(fx-16,-fh*.6,fx+Math.sin(t*9+i)*5,-fh);ctx.quadraticCurveTo(fx+16,-fh*.5,fx+12,0);ctx.fill()}
 ctx.fillStyle='#fff3b0';ell(0,-14,10,16);ctx.globalAlpha=1;for(let i=0;i<8;i++){const u=((t*.5+i/8)%1);ctx.fillStyle=`rgba(190,180,170,${.3*(1-u)})`;ell(Math.sin(u*5+i)*18,-80-u*260,14+u*36,12+u*30)}ctx.restore()}
function donkey(x,y,s,fs,ph,load,mv){ctx.save();ctx.translate(x,y);ctx.scale(s*fs,s);ctx.fillStyle='rgba(60,30,0,.25)';ell(10,6,96,14);
 const b='#938a7e',d='#6e665c';
 for(const [lx,k] of [[-54,0],[-34,1],[40,1],[60,0]]){const sw=Math.sin(ph+k*Math.PI)*18*mv;ctx.fillStyle=lx<0?d:b;ctx.strokeStyle=OUT;ctx.lineWidth=2;ctx.beginPath();ctx.roundRect(lx-7+sw*.6,-62-Math.max(0,sw)*.3,14,64,6);ctx.fill();ctx.stroke();ctx.fillStyle='#3a2a1e';ctx.fillRect(lx-8+sw*.6,-4,16,8)}
 ctx.fillStyle=b;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,-88,84,44,0,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle='#cfc4b0';ctx.beginPath();ctx.ellipse(0,-66,64,16,0,0,7);ctx.fill();
 ctx.fillStyle=b;ctx.beginPath();ctx.moveTo(50,-104);ctx.quadraticCurveTo(84,-134,96,-156);ctx.lineTo(128,-134);ctx.quadraticCurveTo(112,-100,80,-62);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.beginPath();ctx.ellipse(124,-136,36,22,.55,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#d8cdb8';ell(146,-124,17,12,.55);ctx.fillStyle='#2a1c12';ell(150,-124,3,3);ell(112,-142,4.5,4.5);
 ctx.fillStyle=b;ctx.strokeStyle=OUT;ctx.beginPath();ctx.ellipse(100,-168,9,26,-.3,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.ellipse(116,-166,9,26,.25,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle=d;ctx.beginPath();ctx.moveTo(60,-150);ctx.quadraticCurveTo(80,-146,100,-152);ctx.quadraticCurveTo(80,-126,60,-120);ctx.fill();ctx.strokeStyle=d;ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(-82,-96);ctx.quadraticCurveTo(-106,-80,-100,-48);ctx.stroke();
 if(load){ctx.fillStyle='#8a4a3a';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(-46,-124);ctx.quadraticCurveTo(0,-140,46,-124);ctx.lineTo(50,-84);ctx.lineTo(-50,-84);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#6a4a2c';for(let i=0;i<7;i++){ctx.beginPath();ctx.roundRect(-52+i*14,-156+(i%2)*8,12,44,5);ctx.fill();ctx.stroke()}ctx.strokeStyle='#cdb880';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-50,-128);ctx.lineTo(52,-124);ctx.stroke()}
 ctx.restore()}
function ramP(x,y,s,fs,t,caught){ctx.save();ctx.translate(x,y);ctx.scale(s*fs,s);ctx.fillStyle='rgba(60,30,0,.25)';ell(0,6,70,12);
 ctx.fillStyle='#4a3a2a';for(const lx of [-34,-14,18,38])ctx.fillRect(lx-4,-46,8,50);
 const wob=caught?Math.sin(t*7)*2:0;ctx.fillStyle='#f4ecdc';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;for(const [cx,cy,r] of [[-30,-64,26],[-6,-78,28],[22,-68,28],[-14,-50,26],[16,-48,26],[-42,-50,20],[40,-52,18]]){ctx.beginPath();ctx.arc(cx,cy+wob,r,0,7);ctx.fill();ctx.stroke()}
 ctx.fillStyle='#3a2a1e';ctx.beginPath();ctx.ellipse(54,-70+wob,20,15,.2,0,7);ctx.fill();ctx.fillStyle='#fff';ell(58,-74+wob,3,3);
 ctx.strokeStyle='#8a6a3a';ctx.lineWidth=8;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(44,-82+wob);ctx.bezierCurveTo(34,-112+wob,8,-112+wob,10,-86+wob);ctx.bezierCurveTo(12,-70+wob,30,-72+wob,34,-84+wob);ctx.stroke();ctx.restore()}

function camel(x,y,s,fs,ph,load,mv,kn,dr){kn=kn||0;dr=dr||0;ctx.save();ctx.translate(x,y);ctx.scale(s*fs,s);ctx.fillStyle='rgba(60,30,0,.25)';ell(0,6,120,14);
 const b='#c79a5e',d='#a47a44',L=(1-kn)*92+kn*30;
 for(const [lx,k] of [[-62,0],[-40,1],[52,1],[74,0]]){const sw=Math.sin(ph+k*Math.PI)*22*mv*(1-kn);ctx.fillStyle=lx<0?d:b;ctx.strokeStyle=OUT;ctx.lineWidth=2;ctx.beginPath();ctx.roundRect(lx-8+sw*.6,-L-Math.max(0,sw)*.3,16,L+2,7);ctx.fill();ctx.stroke();ctx.fillStyle='#5a4028';ctx.fillRect(lx-9+sw*.6,-4,18,8)}
 const by=-L-46;
 ctx.fillStyle=b;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,by,92,40,0,0,7);ctx.fill();ctx.stroke();
 ctx.beginPath();ctx.ellipse(-10,by-44,32,34,0,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle='#dcc08a';ctx.beginPath();ctx.ellipse(0,by+18,70,14,0,0,7);ctx.fill();
 ctx.save();ctx.translate(76,by-6);ctx.rotate(dr*1.25);ctx.translate(-76,-(by-6));ctx.fillStyle=b;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(60,by-10);ctx.bezierCurveTo(104,by-20,96,by-86,116,by-112);ctx.lineTo(146,by-100);ctx.bezierCurveTo(130,by-70,140,by-16,92,by+22);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.beginPath();ctx.ellipse(142,by-108,34,19,.3,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#dcc08a';ell(164,by-102,14,11,.3);ctx.fillStyle='#2a1c12';ell(168,by-104,3,3);ell(130,by-116,4.5,4.5);ctx.fillStyle=b;ell(112,by-124,7,10,-.4);ctx.restore();
 ctx.strokeStyle=d;ctx.lineWidth=7;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-90,by-10);ctx.quadraticCurveTo(-112,by+10,-104,by+40);ctx.stroke();
 ctx.fillStyle='#a8483a';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(-60,by-52);ctx.quadraticCurveTo(0,by-30,60,by-52);ctx.lineTo(64,by+28);ctx.quadraticCurveTo(0,by+46,-64,by+28);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.strokeStyle='#e0b050';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-62,by-30);ctx.quadraticCurveTo(0,by-8,62,by-30);ctx.stroke();
 if(load){ctx.fillStyle='#d8c090';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;ctx.beginPath();ctx.roundRect(-52,by-90,46,52,10);ctx.fill();ctx.stroke();ctx.fillStyle='#7a5a3a';ctx.beginPath();ctx.roundRect(8,by-82,42,44,10);ctx.fill();ctx.stroke()}
 ctx.restore()}
function jarP(x,y,s,tilt){ctx.save();ctx.translate(x,y);ctx.rotate(tilt||0);ctx.scale(s,s);ctx.fillStyle='#b46a44';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-16,-86);ctx.quadraticCurveTo(-52,-60,-40,-20);ctx.quadraticCurveTo(-30,0,0,0);ctx.quadraticCurveTo(30,0,40,-20);ctx.quadraticCurveTo(52,-60,16,-86);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#8a4c2c';ctx.beginPath();ctx.ellipse(0,-88,18,6,0,0,7);ctx.fill();ctx.stroke();ctx.strokeStyle='#e8c070';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-42,-44);ctx.quadraticCurveTo(0,-30,42,-44);ctx.stroke();ctx.restore()}
function potP(x,y,s,t,fire){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(60,30,0,.28)';ell(0,6,70,12);
 ctx.strokeStyle='#3a2a1e';ctx.lineWidth=8;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-60,0);ctx.lineTo(-20,-30);ctx.moveTo(60,0);ctx.lineTo(20,-30);ctx.moveTo(-60,-6);ctx.lineTo(60,-6);ctx.stroke();
 if(fire>0)flame(0,-6,.7*fire,t,fire);
 ctx.fillStyle='#4a3a32';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-50,-88);ctx.quadraticCurveTo(-64,-30,0,-26);ctx.quadraticCurveTo(64,-30,50,-88);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#b8402a';ctx.beginPath();ctx.ellipse(0,-88,50,12,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='rgba(255,200,150,.35)';ell(-12,-90,18,4);
 for(let i=0;i<4;i++){const u=((t*.45+i/4)%1);ctx.fillStyle=`rgba(255,240,230,${.35*(1-u)})`;ell(Math.sin(u*4+i)*12-20+i*13,-100-u*90,10+u*14,8+u*10)}ctx.restore()}
function wheat(x,y,s,t,g,th){if(g<=0)return;ctx.save();ctx.translate(x,y);ctx.scale(s,s);const R=rng(11);ctx.lineCap='round';for(let i=0;i<46;i++){const px=(i-23)*11+R()*6,h=(50+R()*40)*(.3+.7*g),sw=Math.sin(t*1.6+i*.7)*5;ctx.strokeStyle=th?'#6e6a58':'#b8963a';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(px,0);ctx.quadraticCurveTo(px+sw*.4,-h*.5,px+sw,-h);ctx.stroke();ctx.fillStyle=th?'#8f8a72':'#e0b850';ctx.strokeStyle=th?'#4e4a3c':'#8a6a20';ctx.lineWidth=1.5;ctx.beginPath();ctx.ellipse(px+sw,-h-9,5,12,sw*.04,0,7);ctx.fill();ctx.stroke()}ctx.restore()}
function mound(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#8a6a44';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-120,0);ctx.quadraticCurveTo(-60,-70,0,-64);ctx.quadraticCurveTo(70,-60,120,0);ctx.quadraticCurveTo(0,16,-120,0);ctx.fill();ctx.stroke();ctx.fillStyle='#6a4e30';for(const [a,b] of [[-50,-20],[10,-34],[52,-14],[-12,-8]])ell(a,b,14,6);ctx.restore()}
function goldP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle='#f0c030';ctx.lineWidth=7;ctx.beginPath();ctx.ellipse(-30,0,20,12,0,0,7);ctx.stroke();ctx.beginPath();ctx.ellipse(18,6,20,12,0,0,7);ctx.stroke();ctx.beginPath();ctx.ellipse(52,-12,10,10,0,0,7);ctx.stroke();ctx.fillStyle='#fff6c0';const k=.5+.5*Math.sin(t*5);ell(-40,-8,3+k*3,3+k*3);ell(60,-18,2+k*3,2+k*3);ctx.restore()}

function lamb(x,y,s,fs,t,dr,seed,goat,pat){dr=dr||0;ctx.save();ctx.translate(x,y);ctx.scale(s*fs,s);ctx.fillStyle='rgba(60,30,0,.25)';ell(0,4,48,8);
 const wool=goat?'#a47c52':(pat==='dark'?'#6a5038':'#f2ecdc'),wd=goat?'#7c5a36':(pat==='dark'?'#4a3626':'#d8cfb8'),dk='#3c2e22',w=Math.sin(t*3+seed)*1.5;
 for(const lx of [-26,-14,16,28]){ctx.fillStyle=dk;ctx.fillRect(lx-3,-34,6,34)}
 ctx.fillStyle=wool;ctx.strokeStyle=OUT;ctx.lineWidth=2.5;for(const [ex,ey,r] of [[-26,-50,20],[-10,-60,22],[10,-60,22],[26,-52,20],[0,-44,24],[-18,-42,18],[18,-42,18]]){ctx.beginPath();ctx.arc(ex,ey+w*.2,r,0,7);ctx.fill();ctx.stroke()}
 ctx.fillStyle=wool;for(const [ex,ey,r] of [[-26,-50,18],[-10,-60,20],[10,-60,20],[26,-52,18],[0,-44,22]]){ctx.beginPath();ctx.arc(ex,ey+w*.2,r,0,7);ctx.fill()}
 if(pat==='spot'||pat==='stripe'){ctx.fillStyle='#6a4a30';for(const [ex,ey,r] of [[-22,-54,6],[-4,-66,7],[14,-62,6],[24,-48,5],[2,-46,7],[-16,-42,5],[18,-40,5],[-8,-56,4]]){ctx.beginPath();ctx.arc(ex,ey,r,0,7);ctx.fill()}}
 if(pat==='stripe'){ctx.strokeStyle='#6a4a30';ctx.lineWidth=4;ctx.lineCap='round';for(const ex of [-20,-6,8,22]){ctx.beginPath();ctx.moveTo(ex,-74);ctx.lineTo(ex+3,-34);ctx.stroke()}}
 ctx.fillStyle=wd;ell(-34,-44,8,6);
 ctx.save();ctx.translate(30,-56);ctx.rotate(dr*1.0);ctx.strokeStyle=OUT;ctx.lineWidth=2.5;ctx.fillStyle=dk;ctx.beginPath();ctx.ellipse(16,6,17,12,.2,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.ellipse(8,-4,16,22,-.5,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#fff';ell(20,2,3.2,3.2);ctx.fillStyle='#000';ell(21,2,1.6,1.6);ctx.fillStyle=dk;ell(2,-12,10,5,-.4);if(goat){ctx.strokeStyle='#d8c8a0';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(6,-20);ctx.quadraticCurveTo(0,-34,-8,-30);ctx.stroke()}ctx.restore();ctx.restore()}
function troughP(x,y,s,t,dr){dr=dr||0;ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(60,30,0,.25)';ell(0,6,130,12);
 ctx.fillStyle='#6a4a2c';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-120,-52);ctx.lineTo(-104,0);ctx.lineTo(104,0);ctx.lineTo(120,-52);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#8a6840';ctx.fillRect(-114,-40,228,6);
 ctx.fillStyle='#4a8ab8';ctx.beginPath();ctx.ellipse(0,-50,110,9,0,0,7);ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(255,255,255,.6)';ctx.lineWidth=2;const r=dr>0.05?1:0;for(let i=0;i<3;i++){const u=((t*.9+i/3)%1);ctx.globalAlpha=.7*(1-u)*r;ctx.beginPath();ctx.ellipse(-40+i*40,-50,10+u*28,2+u*5,0,0,7);ctx.stroke()}ctx.globalAlpha=1;ctx.restore()}
function streamP(x,y,s,t,len,al,oil){if(!(al>0))return;ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.globalAlpha=Math.min(1,al);ctx.fillStyle=oil?'rgba(235,190,60,.95)':'rgba(150,205,240,.9)';for(let i=0;i<10;i++){const u=((t*2.2+i/10)%1);ctx.beginPath();ctx.ellipse(Math.sin(i*2.1)*2+u*10,u*len,3.6,8,0,0,7);ctx.fill()}ctx.strokeStyle=oil?'rgba(240,205,90,.6)':'rgba(180,220,245,.5)';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(5,len*.4,10,len);ctx.stroke();ctx.restore()}
function labelP(x,y,s,txt,al,col,t){if(!(al>0))return;ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.globalAlpha=Math.min(1,al);ctx.font='bold 92px Georgia,serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineWidth=10;ctx.strokeStyle='rgba(30,16,4,.85)';ctx.lineJoin='round';ctx.strokeText(txt,0,0);ctx.fillStyle=col||'#ffd75a';ctx.fillText(txt,0,0);ctx.restore()}
function heartP(x,y,s,al,t){if(!(al>0))return;ctx.save();ctx.translate(x,y-Math.sin(t*2)*8);const k=s*(1+.08*Math.sin(t*6));ctx.scale(k,k);ctx.globalAlpha=Math.min(1,al);ctx.fillStyle='#e04868';ctx.strokeStyle='#7a1c34';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(0,30);ctx.bezierCurveTo(-60,-8,-34,-56,0,-24);ctx.bezierCurveTo(34,-56,60,-8,0,30);ctx.fill();ctx.stroke();ctx.restore()}
function bowlP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#7a5230';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-34,-14);ctx.quadraticCurveTo(-30,16,0,18);ctx.quadraticCurveTo(30,16,34,-14);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#b85a30';ctx.beginPath();ctx.ellipse(0,-14,34,9,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#d88a50';for(const [a,b] of [[-14,-18],[4,-20],[16,-17]])ell(a,b,8,5);ctx.strokeStyle='rgba(255,255,255,.35)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-8,-26);ctx.quadraticCurveTo(-16,-40,-6,-52);ctx.moveTo(10,-26);ctx.quadraticCurveTo(2,-42,12,-56);ctx.stroke();ctx.restore()}
function cupP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#c89a60';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-18,-30);ctx.lineTo(-13,0);ctx.lineTo(13,0);ctx.lineTo(18,-30);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#5a9ac8';ctx.beginPath();ctx.ellipse(0,-30,18,5,0,0,7);ctx.fill();ctx.stroke();ctx.restore()}
function sleeperP(x,y,s,t,o,noz){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const br=Math.sin(t*1.6)*2.5;ctx.fillStyle='rgba(40,20,0,.3)';ell(120,6,190,14);
 ctx.fillStyle='#6f6a62';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-70,0);ctx.quadraticCurveTo(-76,-44,-40,-50);ctx.quadraticCurveTo(0,-56,14,0);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle=o.robe;ctx.beginPath();ctx.moveTo(14,-6);ctx.quadraticCurveTo(80,-60-br,170,-50-br);ctx.quadraticCurveTo(250,-44,296,-14);ctx.lineTo(300,0);ctx.lineTo(14,0);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle=o.robe2;ctx.beginPath();ctx.moveTo(120,-52-br);ctx.quadraticCurveTo(200,-48,290,-12);ctx.lineTo(296,0);ctx.lineTo(150,0);ctx.closePath();ctx.fill();
 ctx.fillStyle=o.skin;ctx.beginPath();ctx.ellipse(310,-10,16,10,0,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle=o.skin;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(-28,-78,46,42,-.2,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle=o.hair;ctx.beginPath();ctx.ellipse(-36,-96,48,30,-.2,Math.PI,Math.PI*2);ctx.fill();
 ctx.strokeStyle='#2a1810';ctx.lineWidth=3;ctx.lineCap='round';ctx.beginPath();ctx.arc(-12,-78,9,.15,Math.PI-.15);ctx.stroke();ctx.beginPath();ctx.arc(-42,-72,9,.15,Math.PI-.15);ctx.stroke();
 ctx.strokeStyle='rgba(90,45,20,.6)';ctx.beginPath();ctx.arc(-28,-60,7,.2,Math.PI-.2);ctx.stroke();
 ctx.fillStyle=o.skin;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(46,-48-br,40,17,-.15,0,7);ctx.fill();ctx.stroke();
 ctx.font='bold 40px serif';ctx.textAlign='center';if(!noz)for(let i=0;i<3;i++){const u=((t*.35+i/3)%1);ctx.fillStyle=`rgba(255,255,255,${.85*(1-u)})`;ctx.fillText('Z',-6+u*50+i*12,-130-u*110);}
 ctx.restore()}
function ladderP(x0,y0,x1,y1,t,al){if(!(al>0))return;ctx.save();ctx.globalAlpha=Math.min(1,al);
 const dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy),nx=-dy/L,ny=dx/L;
 const gl=ctx.createLinearGradient(x0,y0,x1,y1);gl.addColorStop(0,'rgba(255,230,160,.18)');gl.addColorStop(1,'rgba(255,250,220,.7)');
 ctx.fillStyle=gl;ctx.beginPath();ctx.moveTo(x0-nx*150,y0-ny*150);ctx.lineTo(x1-nx*40,y1-ny*40);ctx.lineTo(x1+nx*40,y1+ny*40);ctx.lineTo(x0+nx*150,y0+ny*150);ctx.closePath();ctx.fill();
 for(const sd of [-1,1]){ctx.strokeStyle='rgba(255,246,210,.95)';ctx.lineWidth=10;ctx.beginPath();ctx.moveTo(x0+sd*nx*110,y0+sd*ny*110);ctx.lineTo(x1+sd*nx*26,y1+sd*ny*26);ctx.stroke();ctx.strokeStyle='rgba(255,215,120,.6)';ctx.lineWidth=18;ctx.stroke()}
 for(let i=0;i<=16;i++){const u=i/16,k=Math.pow(u,.85),w=110*(1-k)+26*k,cx=x0+dx*k,cy=y0+dy*k;ctx.strokeStyle='rgba(255,244,205,.95)';ctx.lineWidth=9-5*u;ctx.beginPath();ctx.moveTo(cx-nx*w,cy-ny*w);ctx.lineTo(cx+nx*w,cy+ny*w);ctx.stroke()}
 const lg=ctx.createRadialGradient(x1,y1,10,x1,y1,300);lg.addColorStop(0,'rgba(255,252,230,.95)');lg.addColorStop(1,'rgba(255,240,190,0)');ctx.fillStyle=lg;ctx.fillRect(x1-320,y1-320,640,640);ctx.restore()}
function pillarP(x,y,s,oil,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(60,30,0,.28)';ell(0,6,80,12);ctx.fillStyle='#8a8478';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;ctx.beginPath();ctx.moveTo(-44,0);ctx.quadraticCurveTo(-52,-130,-30,-210);ctx.quadraticCurveTo(0,-232,30,-208);ctx.quadraticCurveTo(52,-130,44,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='rgba(255,255,255,.14)';ctx.beginPath();ctx.ellipse(-16,-130,10,70,0,0,7);ctx.fill();
 if(oil>0){ctx.fillStyle='rgba(235,195,70,'+Math.min(1,oil)+')';ctx.beginPath();ctx.moveTo(-30,-208);ctx.quadraticCurveTo(0,-232,30,-208);ctx.lineTo(26,-190);ctx.quadraticCurveTo(14,-170,10,-196);ctx.quadraticCurveTo(0,-150,-8,-190);ctx.quadraticCurveTo(-20,-176,-30,-190);ctx.closePath();ctx.fill();const u=((t*.8)%1);ctx.fillStyle='rgba(235,195,70,'+(1-u)*Math.min(1,oil)+')';ell(-8,-170+u*80,4,7)}ctx.restore()}
function thicket(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const R=rng(4);ctx.lineCap='round';for(let i=0;i<46;i++){const a=-Math.PI*(.05+R()*.9),L=60+R()*90,sw=Math.sin(t*1.2+i)*3;ctx.strokeStyle=['#4a3a22','#5a4a2a','#3a2c18'][i%3];ctx.lineWidth=2.5+R()*3;ctx.beginPath();ctx.moveTo((R()-.5)*60,0);ctx.quadraticCurveTo(Math.cos(a)*L*.5+sw,Math.sin(a)*L*.5,Math.cos(a)*L+sw*1.5,Math.sin(a)*L);ctx.stroke();if(i%2){ctx.strokeStyle='#8a7a44';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(Math.cos(a)*L+sw*1.5,Math.sin(a)*L);ctx.lineTo(Math.cos(a)*L+sw*1.5+8,Math.sin(a)*L-8);ctx.stroke()}}ctx.fillStyle='#6f7a40';for(let i=0;i<14;i++)ell((R()-.5)*150,-20-R()*120,10,6);ctx.restore()}
function altarP(x,y,s,fire,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(60,30,0,.28)';ell(0,6,150,16);
 const cols=['#a89878','#968668','#b8a888','#8a7a5c'];ctx.strokeStyle=OUT;ctx.lineWidth=3;
 const rows=[[-110,0,220,44],[-96,-44,192,42],[-78,-84,156,40]];rows.forEach((r,i)=>{ctx.fillStyle=cols[i%4];rr(r[0],r[1]-r[3],r[2],r[3],10);ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(60,40,20,.3)';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(r[0]+r[2]*.35,r[1]-r[3]);ctx.lineTo(r[0]+r[2]*.35,r[1]);ctx.moveTo(r[0]+r[2]*.7,r[1]-r[3]);ctx.lineTo(r[0]+r[2]*.7,r[1]);ctx.stroke();ctx.strokeStyle=OUT;ctx.lineWidth=3});
 ctx.fillStyle='#6a4a2c';for(let i=0;i<6;i++){ctx.save();ctx.translate(-60+i*24,-130+(i%2)*6);ctx.rotate(-.1+i*.04);ctx.beginPath();ctx.roundRect(-8,-6,16,110,6);ctx.fill();ctx.stroke();ctx.restore()}
 if(fire>0)flame(0,-132,1.5*fire,t,fire);ctx.restore()}
function wellP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(60,30,0,.28)';ell(0,8,150,18);
 ctx.strokeStyle='#5a3a22';ctx.lineWidth=14;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(-100,-20);ctx.lineTo(-100,-250);ctx.moveTo(100,-20);ctx.lineTo(100,-250);ctx.moveTo(-116,-250);ctx.lineTo(116,-250);ctx.stroke();
 ctx.strokeStyle='#b8a070';ctx.lineWidth=4;const bx=Math.sin(t*1.2)*5;ctx.beginPath();ctx.moveTo(bx,-250);ctx.lineTo(bx,-170);ctx.stroke();ctx.fillStyle='#8a5a38';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(bx-22,-170);ctx.lineTo(bx+22,-170);ctx.lineTo(bx+16,-130);ctx.lineTo(bx-16,-130);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#8f8068';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,-30,132,34,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#1c2630';ctx.beginPath();ctx.ellipse(0,-34,106,24,0,0,7);ctx.fill();ctx.fillStyle='rgba(110,170,210,.5)';ctx.beginPath();ctx.ellipse(-10,-30,60,10,0,0,7);ctx.fill();
 ctx.fillStyle='#a89878';ctx.beginPath();ctx.moveTo(-132,-30);ctx.lineTo(-132,0);ctx.quadraticCurveTo(0,40,132,0);ctx.lineTo(132,-30);ctx.quadraticCurveTo(0,20,-132,-30);ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(60,40,20,.35)';ctx.lineWidth=2;for(let i=-3;i<=3;i++){ctx.beginPath();ctx.moveTo(i*38,-14);ctx.lineTo(i*38+4,8);ctx.stroke()}ctx.restore()}
function sapling(x,y,s,g,t){if(g<=0)return;ctx.save();ctx.translate(x,y);ctx.scale(s*(.25+.75*g),s*(.25+.75*g));ctx.fillStyle='#5a3c28';ctx.beginPath();ctx.moveTo(-10,0);ctx.quadraticCurveTo(-6,-90,-14,-150);ctx.lineTo(14,-150);ctx.quadraticCurveTo(4,-80,12,0);ctx.fill();const R=rng(8);for(let i=0;i<34;i++){const a=R()*7,r=Math.sqrt(R());ctx.fillStyle=['#6f9a48','#86b058','#5c8a3a'][i%3];ell(Math.cos(a)*r*110+Math.sin(t*1.3+i)*3,-190+Math.sin(a)*r*70,26,16,R())}ctx.restore()}
function skinP(x,y,s,full){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#8a5a3a';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(0,-52);ctx.quadraticCurveTo(-34,-30,-26,0);ctx.quadraticCurveTo(0,14,26,0);ctx.quadraticCurveTo(34,-30,0,-52);ctx.fill();ctx.stroke();ctx.fillStyle='#6a4228';ell(0,-52,8,6);ctx.strokeStyle='#cdb880';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-18,-20);ctx.lineTo(18,-20);ctx.stroke();ctx.restore()}
function breadP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#c9a46a';ctx.strokeStyle=OUT;ctx.lineWidth=2;for(const [bx,by] of [[0,0],[26,-10],[-24,-8]]){ctx.beginPath();ctx.ellipse(bx,by,24,12,0,0,7);ctx.fill();ctx.stroke()}ctx.restore()}
function silverP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);for(let i=0;i<14;i++){const a=(i*47)%360,cx=Math.cos(a)*34+i%3*6,cy=-(i%4)*8-Math.abs(Math.sin(a))*8;ctx.fillStyle=['#d8d8e0','#bcbcc8','#eaeaf0'][i%3];ctx.strokeStyle=OUT;ctx.lineWidth=1.5;ctx.beginPath();ctx.ellipse(cx,cy,14,6,0,0,7);ctx.fill();ctx.stroke()}ctx.restore()}
function beamP(x,y0,y1,w,a,t){ctx.save();ctx.globalCompositeOperation='screen';const g=ctx.createLinearGradient(0,y0,0,y1);g.addColorStop(0,`rgba(255,250,220,${a})`);g.addColorStop(1,`rgba(255,230,170,${a*.15})`);ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(x-w*.25,y0);ctx.lineTo(x+w*.25,y0);ctx.lineTo(x+w*(.9+.05*Math.sin(t*2)),y1);ctx.lineTo(x-w*(.9+.05*Math.sin(t*2)),y1);ctx.fill();ctx.restore()}
function cairn(x,y,s){rock(x,y,s,'#a89878')}
/* ---- backgrounds ---- */
function hillYf(x){return 820-390*sm(200,1550,x)}
function bgMountain(T,cam,o){skyX(T,{sky:o.sky||'sunset',sx:o.sx||1500,sy:o.sy||330});
 hillLayer(cam,.1,470,120,'#a98aa8',1,1);hillLayer(cam,.2,540,110,'#8f7098',2,1);hillLayer(cam,.35,600,90,'#7a5f80',3,1);
 ctx.save();ctx.translate(cam*-.05,0);
 // main mountain
 const g=ctx.createLinearGradient(0,380,0,H);g.addColorStop(0,'#b88c5a');g.addColorStop(1,'#7a5a3a');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(-800,H+100);for(let x=-800;x<=W+1500;x+=30){const yy=hillYf(x)+Math.sin(x*.02)*6;ctx.lineTo(x,yy)}ctx.lineTo(W+1500,H+100);ctx.fill();
 ctx.strokeStyle='rgba(60,35,15,.35)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-800,hillYf(-300)+6);for(let x=-800;x<=W+1500;x+=30)ctx.lineTo(x,hillYf(x)+8);ctx.stroke();
 // path
 ctx.strokeStyle='rgba(235,205,150,.7)';ctx.lineWidth=26;ctx.lineCap='round';ctx.beginPath();for(let x=-300;x<=1620;x+=30){const yy=hillYf(x)+40;if(x===-300)ctx.moveTo(x,yy);else ctx.lineTo(x,yy)}ctx.stroke();
 const R=rng(33);for(let i=0;i<14;i++){const x=R()*1800-100;rock(x,hillYf(x)+80+R()*120,.5+R()*.6,'#8a6a4a')}
 for(let i=0;i<8;i++){const x=R()*1700;scrub(x,hillYf(x)+60+R()*60,.8+R()*.5,T)}
 ctx.restore()}
function bgGate(T,cam,o){skyX(T,{sky:o.sky||'gold',sx:o.sx||300,sy:o.sy||380});hillLayer(cam,.15,520,70,'#d9a874',1,1);
 // palms
 const palm=(x,y,s)=>{ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#6a4a2a';ctx.beginPath();ctx.moveTo(-10,0);ctx.quadraticCurveTo(-6,-120,-18,-230);ctx.lineTo(10,-230);ctx.quadraticCurveTo(2,-110,10,0);ctx.fill();ctx.strokeStyle='#4f7a3a';ctx.lineWidth=11;ctx.lineCap='round';for(let i=0;i<7;i++){const a=-Math.PI*(.05+i/6*.9),sw=Math.sin(T*1.3+i)*6;ctx.beginPath();ctx.moveTo(-4,-230);ctx.quadraticCurveTo(Math.cos(a)*70+sw,-230+Math.sin(a)*60-20,Math.cos(a)*120+sw*1.5,-230+Math.sin(a)*40+60);ctx.stroke()}ctx.restore()};
 ctx.save();ctx.translate(cam*.6,0);palm(160,740,1);palm(1830,730,.9);ctx.restore();
 // wall + gate
 ctx.save();ctx.translate(cam*.2,0);const wg=ctx.createLinearGradient(0,300,0,760);wg.addColorStop(0,'#d9b27a');wg.addColorStop(1,'#b98a56');ctx.fillStyle=wg;ctx.strokeStyle=OUT;ctx.lineWidth=4;
 ctx.beginPath();ctx.rect(520,330,1500,430);ctx.fill();ctx.stroke();for(let i=0;i<14;i++){ctx.fillStyle='#d9b27a';ctx.fillRect(520+i*110,296,64,40);ctx.strokeRect(520+i*110,296,64,40)}
 ctx.strokeStyle='rgba(90,55,25,.28)';ctx.lineWidth=2;for(let y=360;y<760;y+=34){ctx.beginPath();ctx.moveTo(520,y);ctx.lineTo(2020,y);ctx.stroke();for(let x=520+(y%68?0:55);x<2020;x+=110){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x,y+34);ctx.stroke()}}
 ctx.fillStyle='#d2a56c';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.rect(1000,230,220,530);ctx.fill();ctx.stroke();ctx.beginPath();ctx.rect(1010,200,200,36);ctx.fill();ctx.stroke();
 ctx.fillStyle='#2a1a10';ctx.beginPath();ctx.moveTo(1040,760);ctx.lineTo(1040,520);ctx.quadraticCurveTo(1110,440,1180,520);ctx.lineTo(1180,760);ctx.closePath();ctx.fill();ctx.fillStyle='rgba(255,190,100,.25)';ctx.beginPath();ctx.moveTo(1050,760);ctx.lineTo(1050,540);ctx.quadraticCurveTo(1110,470,1170,540);ctx.lineTo(1170,760);ctx.fill();ctx.restore();
 const g=ctx.createLinearGradient(0,740,0,H);g.addColorStop(0,'#d6aa72');g.addColorStop(1,'#a8723e');ctx.fillStyle=g;ctx.fillRect(-800,740,W+2400,H+400-740);
 ctx.strokeStyle='rgba(120,70,30,.25)';ctx.lineWidth=3;for(let i=0;i<30;i++){const R=rng(i+3);const x=R()*W,y=770+R()*300;ctx.beginPath();ctx.moveTo(x,y);ctx.quadraticCurveTo(x+30,y-6,x+70,y);ctx.stroke()}
 ctx.fillStyle='#9a7a52';ctx.strokeStyle=OUT;ctx.lineWidth=3;for(const bx of [300,1500]){rr(bx,800,260,46,8);ctx.fill();ctx.stroke();ctx.fillRect(bx+20,846,26,40);ctx.fillRect(bx+214,846,26,40)}}
function bgField(T,cam,o){skyX(T,{sky:o.sky||'day',sx:o.sx||420,sy:o.sy||400});hillLayer(cam,.15,520,80,'#e1b27c',1,1);hillLayer(cam,.3,590,60,'#cf9764',2,1);
 // hillside with cave
 if(o.nocave){}else{ctx.save();ctx.translate(cam*-.05,0);const g=ctx.createLinearGradient(0,380,0,760);g.addColorStop(0,'#b88c5a');g.addColorStop(1,'#946a3e');ctx.fillStyle=g;ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(1000,760);ctx.quadraticCurveTo(1100,400,1500,380);ctx.quadraticCurveTo(1900,380,2100,760);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#120a05';ctx.beginPath();ctx.moveTo(1380,760);ctx.quadraticCurveTo(1370,560,1500,540);ctx.quadraticCurveTo(1640,560,1630,760);ctx.closePath();ctx.fill();ctx.strokeStyle='#6a4a30';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(1370,760);ctx.quadraticCurveTo(1360,540,1500,520);ctx.quadraticCurveTo(1650,540,1640,760);ctx.stroke();
 for(const [x,y,s] of [[1200,640,.9],[1840,640,.8]])rock(x,y,s,'#9a7a56');ctx.restore();}
 // trees + ground
 ctx.save();ctx.translate(cam*(1-.5),0);for(const [x,y,s] of [[260,720,1.1],[700,704,.9],[2000,716,1]])olive(x,y,s,T);ctx.restore();
 const gg=ctx.createLinearGradient(0,700,0,H);gg.addColorStop(0,'#c8b074');gg.addColorStop(.5,'#b89a5c');gg.addColorStop(1,'#8a6a3a');ctx.fillStyle=gg;ctx.fillRect(-800,720,W+2400,H+400-720);
 for(let i=0;i<30;i++){const R=rng(i+9);tuft(R()*W,760+R()*300,.8+R()*.8,T,i,'#9a8a4a')}
 const R2=rng(5);for(let i=0;i<26;i++){const x=R2()*W,y=780+R2()*280;ctx.fillStyle=['#e8d85a','#f4f0e0','#d86a8a'][i%3];ell(x,y,5,5)}}
function bgWild(T,cam,o){skyX(T,{sky:'harsh',sx:o.sx||1400,sy:o.sy||260,top:'#f9ecc4',mid:'#fcf2d6',bot:'#fff8e8'});
 hillLayer(cam,.12,540,70,'#ecd7a8',1,1);hillLayer(cam,.3,610,60,'#dcbf8a',2,1);hillLayer(cam,.5,660,40,'#c9a46e',3,0);
 const g=ctx.createLinearGradient(0,680,0,H);g.addColorStop(0,'#ead2a0');g.addColorStop(.5,'#d8b87c');g.addColorStop(1,'#b89258');ctx.fillStyle=g;ctx.fillRect(-800,680,W+2400,H+400-680);
 const R=rng(61);for(let i=0;i<14;i++){const x=R()*W,y=720+R()*320;rock(x,y,.4+R()*.6,'#b8a07a')}
 for(let i=0;i<10;i++){const x=R()*W,y=720+R()*320;scrub(x,y,.7+R()*.6,T,'#8a7a4a')}
 scrub(o.shadeX||260,o.shadeY||830,2.1,T,'#7a6a3a');
 // heat shimmer
 ctx.save();ctx.globalAlpha=.07;ctx.fillStyle='#fff';for(let i=0;i<6;i++){const y=640+i*40+Math.sin(T*2+i)*6;ctx.fillRect(-800,y,W+600,8)}ctx.restore()}
function bgNightCamp(T,cam,o){skyNight(T,o);hillLayer(cam,.15,560,70,'#2a2040',1,0);hillLayer(cam,.3,620,50,'#221a36',2,0);
 const g=ctx.createLinearGradient(0,700,0,H);g.addColorStop(0,'#3a2a3a');g.addColorStop(1,'#241a26');ctx.fillStyle=g;ctx.fillRect(-800,700,W+2400,H+400-700);
 if(!o.bare)oak(o.oakx||230,860,1.1,T);ctx.fillStyle='rgba(8,6,20,.45)';ctx.fillRect(-800,-400,W+2400,H+800);
 if(!o.bare){tentW(o.tentx||560,842,.9,T);ctx.fillStyle='rgba(8,6,20,.35)';ctx.fillRect(400,520,400,340)}}
function bgFamily(kind,T,cam,o){
 if(kind==='camp')bgDesert(T,cam,o);else if(kind==='interior')bgInterior(T,cam);else if(kind==='chamber')bgChamber(T,cam,o);else if(kind==='throne')bgThrone(T,cam,o);else if(kind==='prison')bgPrison(T,cam,o);else if(kind==='temple')bgTemple(T,cam,o);else if(kind==='sea')bgSea(T,cam,o);else if(kind==='cave')bgCave(T,cam,o);
 else if(kind==='mountain')bgMountain(T,cam,o);else if(kind==='gate')bgGate(T,cam,o);else if(kind==='field')bgField(T,cam,o);else if(kind==='wild')bgWild(T,cam,o);else if(kind==='night')bgNightCamp(T,cam,o);else bgDesert(T,cam,o)}
/* override bgDesert sky to honor presets */
const _skyBg=skyBg;
/* ---- cards ---- */
function cardBase(t,hue){const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0e1a46');g.addColorStop(1,'#1c2a66');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 ctx.save();ctx.translate(W/2,H*.42);for(let i=0;i<18;i++){const a=i/18*Math.PI*2+t*.03;ctx.fillStyle='rgba(120,150,255,.05)';ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.cos(a)*2400,Math.sin(a)*2400);ctx.lineTo(Math.cos(a+.1)*2400,Math.sin(a+.1)*2400);ctx.fill()}ctx.restore();
 const R=rng(17);for(let i=0;i<70;i++){const x=R()*W,y=R()*H,r=1+R()*2.6,tw=.4+.6*Math.abs(Math.sin(t*(.6+R())+i));ctx.fillStyle=`rgba(255,244,210,${.5*tw})`;ell(x,y,r,r)}}
function wrap(text,maxW,font){ctx.font=font;const ws=text.split(' ');const L=[];let cur='';for(const w of ws){const tst=cur?cur+' '+w:w;if(ctx.measureText(tst).width>maxW&&cur){L.push(cur);cur=w}else cur=tst}if(cur)L.push(cur);if(L.length>1){const q=L[L.length-1].split(' '),p=L[L.length-2].split(' ');if(q.length===1&&p.length>2){q.unshift(p.pop());L[L.length-2]=p.join(' ');L[L.length-1]=q.join(' ')}}return L}
function ctext(s,x,y,font,fill,sw){let _k=1;if(window._ci!==undefined){_k=ease(clamp((window._ct-.15-window._ci*.17)/.55,0,1));window._ci++;ctx.save();ctx.globalAlpha*=_k;ctx.translate(0,(1-_k)*22)}ctx.font=font;ctx.textAlign='center';ctx.textBaseline='middle';if(sw){ctx.lineWidth=sw;ctx.strokeStyle='rgba(8,12,40,.8)';ctx.lineJoin='round';ctx.strokeText(s,x,y)}ctx.fillStyle=fill;ctx.fillText(s,x,y);ctx.textAlign='left';if(window._ci!==undefined)ctx.restore()}
const SERIF='"DejaVu Serif",Georgia,serif',SANS='"DejaVu Sans",sans-serif';
function cardDeco(C,t){if(C.kind==='subscribe')return;const gl=ctx.createRadialGradient(W/2,H*.46,60,W/2,H*.46,H*.8);gl.addColorStop(0,'rgba(120,150,255,.20)');gl.addColorStop(1,'rgba(120,150,255,0)');ctx.fillStyle=gl;ctx.fillRect(0,0,W,H);
 const m=46,k=ease(clamp(t/1.1,0,1));ctx.save();ctx.strokeStyle='rgba(255,208,74,.75)';ctx.lineWidth=3;ctx.globalAlpha*=k;ctx.strokeRect(m,m,W-2*m,H-2*m);ctx.lineWidth=1.5;ctx.strokeRect(m+14,m+14,W-2*m-28,H-2*m-28);
 for(const [cx,cy,sx,sy] of [[m,m,1,1],[W-m,m,-1,1],[m,H-m,1,-1],[W-m,H-m,-1,-1]]){ctx.save();ctx.translate(cx,cy);ctx.scale(sx,sy);ctx.fillStyle='#ffd04a';ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(46,0);ctx.lineTo(0,46);ctx.closePath();ctx.globalAlpha*=.9;ctx.fill();ctx.restore()}
 ctx.restore()}
function divider(y,t,w){const k=ease(clamp((t-.5)/.8,0,1))*w;ctx.save();const g=ctx.createLinearGradient(W/2-k,0,W/2+k,0);g.addColorStop(0,'rgba(255,208,74,0)');g.addColorStop(.5,'rgba(255,208,74,.95)');g.addColorStop(1,'rgba(255,208,74,0)');ctx.fillStyle=g;ctx.fillRect(W/2-k,y,2*k,4);ctx.fillStyle='#ffd04a';ctx.beginPath();ctx.moveTo(W/2,y-9);ctx.lineTo(W/2+10,y+2);ctx.lineTo(W/2,y+13);ctx.lineTo(W/2-10,y+2);ctx.closePath();ctx.globalAlpha*=ease(clamp((t-.7)/.5,0,1));ctx.fill();ctx.restore()}
function drawCard(sc,t){const C=sc.card;if(C.under){drawScene(C.under,t);ctx.fillStyle='rgba(10,16,44,.88)';ctx.fillRect(0,0,W,H);cardDeco(C,t)}else{cardBase(t);cardDeco(C,t)}const a=ease(t/.5);ctx.save();ctx.globalAlpha=a;window._ci=0;window._ct=t;if(C.kind==='verse'){ctx.save();ctx.font='bold 260px '+SERIF;ctx.fillStyle='rgba(255,208,74,.16)';ctx.fillText('\u201C',150,420);ctx.fillText('\u201D',W-300,H-300);ctx.restore();divider(250,t,260)}else if(C.kind==='title'){divider(760,t,420)}else if(C.kind==='point'){divider(300,t,200)}
 if(C.kind==='title'){ctext('BIBLE IN 365 DAYS',W/2,300,'bold 40px '+SANS,'rgba(190,205,255,.8)');ctx.letterSpacing='';ctext(C.day,W/2,470,'bold 250px '+SERIF,'#eef1ff',0);ctext(C.sub,W/2,690,'bold 44px '+SANS,'rgba(190,205,255,.85)')}
 else if(C.kind==='verse'){ctext(C.ref,W/2,200,'bold 54px '+SANS,'#ffd04a');const L=wrap(C.text,1480,'italic 64px '+SERIF);const y0=480-L.length*45;L.forEach((l,i)=>ctext(l,W/2,y0+i*92,'italic 64px '+SERIF,'#fff',0));ctext(C.ver===undefined?'KJV':C.ver,W/2,y0+L.length*92+60,'bold 40px '+SANS,'rgba(190,205,255,.7)')}
 else if(C.kind==='point'){if(C.tag)ctext(C.tag,W/2,230,'bold 46px '+SANS,'#ffd04a');const L=C.head.split('\n').flatMap(h=>wrap(h,1500,'bold 92px '+SERIF));const y0=480-L.length*60;L.forEach((l,i)=>ctext(l,W/2,y0+i*118,'bold 92px '+SERIF,'#fff',0));if(C.sub){const S=wrap(C.sub,1400,'52px '+SANS);S.forEach((l,i)=>ctext(l,W/2,y0+L.length*118+70+i*62,'52px '+SANS,'rgba(215,224,255,.95)',0))}}
 else if(C.kind==='prayer'){ctext("LET'S PRAY",W/2,300,'bold 110px '+SERIF,'#ffd04a');const R=rng(3);const fl=.8+Math.sin(t*9)*.1;const gl=ctx.createRadialGradient(W/2,620,10,W/2,620,320);gl.addColorStop(0,`rgba(255,200,110,${.5*fl})`);gl.addColorStop(1,'rgba(255,200,110,0)');ctx.fillStyle=gl;ctx.fillRect(0,300,W,700);ctx.fillStyle='#f4ecd8';rr(W/2-26,640,52,150,10);ctx.fill();ctx.fillStyle='#ffb43a';ctx.beginPath();ctx.moveTo(W/2-14,640);ctx.quadraticCurveTo(W/2-18,600+Math.sin(t*11)*4,W/2+Math.sin(t*8)*4,560);ctx.quadraticCurveTo(W/2+18,600,W/2+14,640);ctx.fill();ctx.fillStyle='#fff6c0';ell(W/2,622,6,16)}
 else if(C.kind==='preview'){ctext('TOMORROW',W/2,260,'bold 46px '+SANS,'rgba(190,205,255,.85)');ctext(C.day,W/2,420,'bold 170px '+SERIF,'#eef1ff',0);ctext(C.gen,W/2,590,'bold 56px '+SANS,'#ffd04a');const L=wrap(C.sub,1400,'50px '+SANS);L.forEach((l,i)=>ctext(l,W/2,700+i*66,'50px '+SANS,'rgba(205,215,255,.92)',0))}
 else if(C.kind==='subscribe'){ctext('If this video encouraged you,',W/2,330,'bold 58px '+SERIF,'#fff',0);ctext('please subscribe to our channel.',W/2,410,'bold 58px '+SERIF,'#fff',0);const bp=1+Math.sin(t*3)*.02;ctx.save();ctx.translate(W/2,540);ctx.scale(bp,bp);ctx.fillStyle='#d62d2d';ctx.strokeStyle='#fff';ctx.lineWidth=4;rr(-170,-44,340,88,44);ctx.fill();ctx.stroke();ctext('SUBSCRIBE',0,2,'bold 40px '+SERIF,'#fff',0);ctx.restore();ctext('For more stories, subscribe to our YouTube',W/2,690,'bold 40px '+SERIF,'rgba(235,238,255,.92)',0);ctext('HALLELUJAH AMEN PRODUCTIONS',W/2,790,'bold 76px '+SERIF,'#ffd04a',0)}
 window._ci=undefined;ctx.restore();vig(.3)}
/* ---- scene drawing (overrides) ---- */

function rodP(x,y,s,a){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.rotate(-.1);ctx.lineCap='round';ctx.fillStyle='rgba(60,30,0,.25)';ell(0,4,26,6);
 for(const [c,w] of [[OUT,15],['#7a5a34',10]]){ctx.strokeStyle=c;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,-180);ctx.stroke()}
 const n=7;for(let i=0;i<n;i++){if((i+1)/n<=a+.001){ctx.strokeStyle='#f6eed6';ctx.lineWidth=10;ctx.beginPath();ctx.moveTo(0,-8-i*25);ctx.lineTo(0,-22-i*25);ctx.stroke()}}
 ctx.strokeStyle='#5a8a3a';ctx.lineWidth=5;for(const q of [-1,1]){ctx.beginPath();ctx.moveTo(0,-180);ctx.quadraticCurveTo(q*14,-196,q*22,-188);ctx.stroke()}ctx.restore()}
function hoopP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=OUT;ctx.lineWidth=9;ctx.beginPath();ctx.arc(0,-14,14,0,7);ctx.stroke();ctx.strokeStyle='#ffd24a';ctx.lineWidth=5;ctx.beginPath();ctx.arc(0,-14,14,0,7);ctx.stroke();ctx.strokeStyle='#fff6c0';ctx.lineWidth=2;ctx.beginPath();ctx.arc(0,-14,14,3.6,4.5);ctx.stroke();ctx.restore()}
function holeP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#8a6a40';ctx.beginPath();ctx.ellipse(0,0,78,22,0,0,7);ctx.fill();ctx.fillStyle='#24160a';ctx.beginPath();ctx.ellipse(0,2,64,15,0,0,7);ctx.fill();ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,0,78,22,0,0,7);ctx.stroke();ctx.restore()}
function idolP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#d8b04a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-16,0);ctx.lineTo(-11,-34);ctx.lineTo(11,-34);ctx.lineTo(16,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.beginPath();ctx.arc(0,-48,12,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#8a6a20';ell(-4,-50,2,2);ell(4,-50,2,2);ctx.restore()}
function bagP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#a8784a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-34,0);ctx.quadraticCurveTo(-52,-44,-22,-66);ctx.lineTo(22,-66);ctx.quadraticCurveTo(52,-44,34,0);ctx.quadraticCurveTo(0,10,-34,0);ctx.fill();ctx.stroke();ctx.strokeStyle='#6a4a28';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-22,-62);ctx.quadraticCurveTo(0,-52,22,-62);ctx.stroke();ctx.restore()}
function coffinP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(30,12,0,.3)';ctx.beginPath();ctx.ellipse(0,6,150,14,0,0,7);ctx.fill();const g=ctx.createLinearGradient(0,-90,0,0);g.addColorStop(0,'#8a5a32');g.addColorStop(1,'#5e3a1c');ctx.fillStyle=g;ctx.strokeStyle='rgba(30,14,16,.95)';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-130,0);ctx.lineTo(-150,-84);ctx.lineTo(150,-84);ctx.lineTo(130,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#d9a93a';ctx.fillRect(-140,-84,280,14);ctx.strokeRect(-140,-84,280,14);ctx.fillRect(-4,-70,8,70);for(const k of[-90,90]){ctx.fillRect(k-4,-70,8,70)}ctx.fillStyle='#f0c850';ctx.beginPath();ctx.ellipse(0,-42,14,18,0,0,7);ctx.fill();ctx.stroke();ctx.restore()}
function bgChamber(T,cam,o){
 let g=ctx.createLinearGradient(0,0,0,760);g.addColorStop(0,'#c99c64');g.addColorStop(1,'#a8764a');ctx.fillStyle=g;ctx.fillRect(-800,-400,W+2400,1160);
 ctx.save();ctx.translate(cam*.08,0);
 ctx.strokeStyle='rgba(90,50,20,.13)';ctx.lineWidth=2;for(let y=40;y<740;y+=70){ctx.beginPath();ctx.moveTo(-300,y);ctx.lineTo(W+300,y);ctx.stroke();for(let x=-300+((y/70)%2)*90;x<W+300;x+=180){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x,y+70);ctx.stroke()}}
 const R=rng(9);
 for(const wx of [330,960,1590]){const sk=ctx.createLinearGradient(0,170,0,540);sk.addColorStop(0,'#242a62');sk.addColorStop(.55,'#7a5a9a');sk.addColorStop(1,'#f0a870');
  ctx.fillStyle=sk;ctx.beginPath();ctx.moveTo(wx-95,560);ctx.lineTo(wx-95,290);ctx.quadraticCurveTo(wx-95,170,wx,170);ctx.quadraticCurveTo(wx+95,170,wx+95,290);ctx.lineTo(wx+95,560);ctx.closePath();ctx.fill();
  ctx.fillStyle='rgba(255,244,210,.8)';for(let i=0;i<7;i++)ell(wx-70+R()*140,190+R()*150,1.6,1.6);
  ctx.strokeStyle='#6a4424';ctx.lineWidth=14;ctx.stroke();ctx.fillStyle='#7a5030';ctx.fillRect(wx-112,556,224,18);
  ctx.fillStyle='rgba(255,208,150,.09)';ctx.beginPath();ctx.moveTo(wx-90,574);ctx.lineTo(wx+90,574);ctx.lineTo(wx+260,980);ctx.lineTo(wx-60,980);ctx.fill()}
 ctx.restore();
 for(const cx0 of [140,645,1275,1780]){const cg=ctx.createLinearGradient(cx0-44,0,cx0+44,0);cg.addColorStop(0,'#b88a58');cg.addColorStop(.45,'#e0b880');cg.addColorStop(1,'#8a5e38');ctx.fillStyle=cg;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.fillRect(cx0-42,70,84,670);ctx.strokeRect(cx0-42,70,84,670);
  ctx.fillStyle='#d6a868';ctx.fillRect(cx0-62,40,124,40);ctx.strokeRect(cx0-62,40,124,40);ctx.fillRect(cx0-58,730,116,26);ctx.strokeRect(cx0-58,730,116,26);
  ctx.strokeStyle='rgba(60,30,10,.2)';ctx.lineWidth=2;for(const k of[-20,0,20]){ctx.beginPath();ctx.moveTo(cx0+k,90);ctx.lineTo(cx0+k,720);ctx.stroke()}}
 for(const [dx,sg] of [[0,1],[W,-1]]){ctx.fillStyle='#7e2a34';ctx.beginPath();ctx.moveTo(dx,0);ctx.lineTo(dx+sg*210,0);ctx.quadraticCurveTo(dx+sg*120,300,dx+sg*170,740);ctx.lineTo(dx,760);ctx.closePath();ctx.fill();ctx.strokeStyle='#e0b848';ctx.lineWidth=6;ctx.stroke();
  ctx.strokeStyle='rgba(30,0,10,.3)';ctx.lineWidth=4;for(let k=1;k<4;k++){ctx.beginPath();ctx.moveTo(dx+sg*k*45,0);ctx.quadraticCurveTo(dx+sg*(k*28+20),360,dx+sg*(k*40+10),740);ctx.stroke()}}
 g=ctx.createLinearGradient(0,740,0,H);g.addColorStop(0,'#8e5e3a');g.addColorStop(1,'#4e301c');ctx.fillStyle=g;ctx.fillRect(-800,740,W+2400,H-740);
 ctx.strokeStyle='rgba(30,12,0,.22)';ctx.lineWidth=2;for(let i=-10;i<=30;i++){ctx.beginPath();ctx.moveTo(960+(i-10)*40,740);ctx.lineTo(960+(i-10)*190,H);ctx.stroke()}for(let k=0;k<6;k++){const y=740+Math.pow(k/5,1.7)*340;ctx.beginPath();ctx.moveTo(-800,y);ctx.lineTo(W+1600,y);ctx.stroke()}
 ctx.fillStyle='#6e2630';ctx.beginPath();ctx.moveTo(240,880);ctx.lineTo(1680,880);ctx.lineTo(1860,1080);ctx.lineTo(60,1080);ctx.closePath();ctx.fill();ctx.strokeStyle='#d8aa48';ctx.lineWidth=6;ctx.stroke();
 ctx.strokeStyle='rgba(230,190,90,.55)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(300,902);ctx.lineTo(1620,902);ctx.lineTo(1780,1054);ctx.lineTo(140,1054);ctx.closePath();ctx.stroke();
 for(const lx of [520,1400]){const lf=.8+Math.sin(T*12+lx)*.1;ctx.strokeStyle='#6a4a30';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(lx,0);ctx.lineTo(lx,200);ctx.stroke();ctx.fillStyle='#d9a840';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(lx-28,222);ctx.quadraticCurveTo(lx,262,lx+28,222);ctx.lineTo(lx+20,206);ctx.lineTo(lx-20,206);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle=`rgba(255,196,90,${.95*lf})`;ell(lx,200,8,14);const lg=ctx.createRadialGradient(lx,210,5,lx,210,330);lg.addColorStop(0,`rgba(255,196,110,${.40*lf})`);lg.addColorStop(1,'rgba(255,196,110,0)');ctx.fillStyle=lg;ctx.fillRect(lx-340,0,680,700)}
}

const THM={egypt:{w0:'#e6c88e',w1:'#c9a06a',fr:'#244f94',ca:'#1f4a8a',cap:'#4a9a5a',gold:'#e0b848'},babylon:{w0:'#d9b48a',w1:'#a8784c',fr:'#1d7a9a',ca:'#7a1e3a',cap:'#d6a848',gold:'#f0c860'},persia:{w0:'#ecdcc4',w1:'#c8b496',fr:'#6a2a7a',ca:'#5a1f6a',cap:'#e0b848',gold:'#f0d070'},assyria:{w0:'#c8a878',w1:'#8a6a44',fr:'#7a2a1e',ca:'#5a2a1e',cap:'#b8903a',gold:'#e0b030'}};
function bgThrone(T,cam,o){const TH=THM[o.theme||'egypt']||THM.egypt;
 let g=ctx.createLinearGradient(0,0,0,760);g.addColorStop(0,TH.w0);g.addColorStop(1,TH.w1);ctx.fillStyle=g;ctx.fillRect(-800,-400,W+2400,1160);
 ctx.save();ctx.translate(cam*.08,0);
 ctx.strokeStyle='rgba(90,50,20,.12)';ctx.lineWidth=2;for(let y=150;y<740;y+=70){ctx.beginPath();ctx.moveTo(-300,y);ctx.lineTo(W+300,y);ctx.stroke();for(let x=-300+((y/70)%2)*90;x<W+300;x+=180){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x,y+70);ctx.stroke()}}
 // painted frieze
 ctx.fillStyle=TH.fr;ctx.fillRect(-300,40,W+600,92);ctx.fillStyle='#e0b848';ctx.fillRect(-300,34,W+600,10);ctx.fillRect(-300,128,W+600,10);
 for(let x=-280;x<W+300;x+=84){ctx.fillStyle='#e0b848';ctx.beginPath();ctx.moveTo(x,86);ctx.lineTo(x+20,60);ctx.lineTo(x+40,86);ctx.lineTo(x+20,112);ctx.closePath();ctx.fill();ctx.fillStyle='#c0402c';ell(x+20,86,6,6);ctx.fillStyle='#e8d8a8';ctx.fillRect(x+54,70,16,6);ctx.fillRect(x+54,96,16,6)}
 const R=rng(9);
 for(const wx of [330,960,1590]){const sk=ctx.createLinearGradient(0,200,0,560);sk.addColorStop(0,'#74b4ea');sk.addColorStop(.7,'#bfe0f4');sk.addColorStop(1,'#fbeec0');
  ctx.fillStyle=sk;ctx.beginPath();ctx.moveTo(wx-90,560);ctx.lineTo(wx-90,320);ctx.lineTo(wx+90,320);ctx.lineTo(wx+90,560);ctx.closePath();ctx.fill();
  ctx.fillStyle='#f8f0d8';ctx.beginPath();ctx.moveTo(wx-90,470);ctx.lineTo(wx-40,470);ctx.lineTo(wx-40,420);ctx.lineTo(wx+10,420);ctx.lineTo(wx+10,470);ctx.lineTo(wx+90,470);ctx.lineTo(wx+90,560);ctx.lineTo(wx-90,560);ctx.closePath();ctx.fill();
  ctx.strokeStyle='#8a6030';ctx.lineWidth=14;ctx.strokeRect(wx-90,320,180,240);ctx.fillStyle='#7a5030';ctx.fillRect(wx-108,556,216,18);
  ctx.fillStyle='rgba(255,236,170,.12)';ctx.beginPath();ctx.moveTo(wx-90,574);ctx.lineTo(wx+90,574);ctx.lineTo(wx+270,990);ctx.lineTo(wx-60,990);ctx.fill()}
 ctx.restore();
 for(const cx0 of [140,645,1275,1780]){const cg=ctx.createLinearGradient(cx0-44,0,cx0+44,0);cg.addColorStop(0,'#c09a64');cg.addColorStop(.45,'#ecc98e');cg.addColorStop(1,'#9a7242');ctx.fillStyle=cg;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.fillRect(cx0-40,150,80,580);ctx.strokeRect(cx0-40,150,80,580);
  for(const [by,col] of [[190,TH.fr],[250,'#e0b848'],[640,'#e0b848'],[690,TH.fr]]){ctx.fillStyle=col;ctx.fillRect(cx0-40,by,80,18)}
  ctx.fillStyle=TH.cap;ctx.beginPath();ctx.ellipse(cx0,150,66,40,0,Math.PI,0);ctx.fill();ctx.stroke();ctx.fillStyle='#d6a848';ctx.fillRect(cx0-70,138,140,20);ctx.strokeRect(cx0-70,138,140,20);ctx.fillRect(cx0-60,730,120,26);ctx.strokeRect(cx0-60,730,120,26)}
 g=ctx.createLinearGradient(0,740,0,H);g.addColorStop(0,'#b88a58');g.addColorStop(1,'#6a4a2a');ctx.fillStyle=g;ctx.fillRect(-800,740,W+2400,H-740);
 ctx.strokeStyle='rgba(30,12,0,.2)';ctx.lineWidth=2;for(let i=-10;i<=30;i++){ctx.beginPath();ctx.moveTo(960+(i-10)*40,740);ctx.lineTo(960+(i-10)*190,H);ctx.stroke()}for(let k=0;k<6;k++){const y=740+Math.pow(k/5,1.7)*340;ctx.beginPath();ctx.moveTo(-800,y);ctx.lineTo(W+1600,y);ctx.stroke()}
 // royal carpet running toward the throne (right side)
 ctx.fillStyle=TH.ca;ctx.beginPath();ctx.moveTo(100,892);ctx.lineTo(1900,892);ctx.lineTo(1960,1080);ctx.lineTo(0,1080);ctx.closePath();ctx.fill();ctx.strokeStyle='#e0b848';ctx.lineWidth=7;ctx.stroke();
 ctx.fillStyle='#e0b848';for(let x=160;x<1860;x+=110){ctx.beginPath();ctx.moveTo(x,930);ctx.lineTo(x+24,950);ctx.lineTo(x,970);ctx.lineTo(x-24,950);ctx.closePath();ctx.fill()}
 // braziers
 for(const bx of [500,1060]){ctx.fillStyle='#d9a840';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(bx-8,745);ctx.lineTo(bx+8,745);ctx.lineTo(bx+16,690);ctx.lineTo(bx-16,690);ctx.closePath();ctx.fill();ctx.stroke();ctx.beginPath();ctx.ellipse(bx,690,34,10,0,0,7);ctx.fill();ctx.stroke();flame(bx,690,.5,T,1)}
}
function throneP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 ctx.fillStyle='rgba(30,12,0,.3)';ctx.beginPath();ctx.ellipse(0,6,270,16,0,0,7);ctx.fill();
 ctx.strokeStyle=OUT;ctx.lineWidth=3.5;
 ctx.fillStyle='#d8bc88';rr(-250,-34,500,34,6);ctx.fill();ctx.stroke();ctx.fillStyle='#e8d0a0';rr(-210,-66,420,34,6);ctx.fill();ctx.stroke();
 ctx.fillStyle='#e0b848';ctx.fillRect(-250,-34,500,6);ctx.fillRect(-210,-66,420,6);
 ctx.fillStyle='#1f4a8a';ctx.fillRect(-60,-34,120,34);ctx.strokeRect(-60,-34,120,34);
 // chair back
 ctx.fillStyle='#d9a840';ctx.beginPath();ctx.moveTo(-100,-66);ctx.lineTo(-100,-400);ctx.quadraticCurveTo(-100,-450,0,-450);ctx.quadraticCurveTo(100,-450,100,-400);ctx.lineTo(100,-66);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#244f94';ctx.beginPath();ctx.moveTo(-72,-90);ctx.lineTo(-72,-396);ctx.quadraticCurveTo(-72,-420,0,-420);ctx.quadraticCurveTo(72,-420,72,-396);ctx.lineTo(72,-90);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#f0d070';for(let k=0;k<5;k++){ctx.beginPath();ctx.moveTo(0,-110-k*58);ctx.lineTo(16,-132-k*58);ctx.lineTo(0,-154-k*58);ctx.lineTo(-16,-132-k*58);ctx.closePath();ctx.fill()}
 ctx.fillStyle='#e0b848';ell(0,-452,30,30);ctx.fillStyle='#c0402c';ell(0,-452,16,16);
 // armrests with lion-paw feet
 for(const sg of [-1,1]){ctx.fillStyle='#d9a840';rr(sg*128-26,-176,52,112,10);ctx.fill();ctx.stroke();ctx.fillStyle='#e8c860';ell(sg*128,-176,32,12);ctx.strokeStyle=OUT;ctx.lineWidth=3}
 ctx.restore()}

/* ===== 2026-11-28 new places: prison, temple (tabernacle), sea/river, cave ===== */
function bgPrison(T,cam,o){
 let g=ctx.createLinearGradient(0,0,0,760);g.addColorStop(0,'#4a4654');g.addColorStop(1,'#2c2834');ctx.fillStyle=g;ctx.fillRect(-800,-400,W+2400,1160);
 ctx.save();ctx.translate(cam*.08,0);ctx.strokeStyle='rgba(10,8,16,.55)';ctx.lineWidth=3;const R=rng(14);
 for(let y=0;y<760;y+=80){ctx.beginPath();ctx.moveTo(-300,y);ctx.lineTo(W+300,y);ctx.stroke();for(let x=-300+((y/80)%2)*110;x<W+300;x+=220){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x,y+80);ctx.stroke();if(R()<.25){ctx.fillStyle='rgba(120,130,110,.18)';ctx.fillRect(x+6,y+6,200,66)}}}
 // high barred window + light shaft
 const wx=960;ctx.fillStyle='#8ab4d8';ctx.fillRect(wx-90,120,180,230);const wg=ctx.createLinearGradient(0,120,0,350);wg.addColorStop(0,'#9ec4e4');wg.addColorStop(1,'#e8e0c0');ctx.fillStyle=wg;ctx.fillRect(wx-90,120,180,230);
 ctx.strokeStyle='#1a1820';ctx.lineWidth=11;for(let i=-2;i<=2;i++){ctx.beginPath();ctx.moveTo(wx+i*36,120);ctx.lineTo(wx+i*36,350);ctx.stroke()}ctx.beginPath();ctx.moveTo(wx-90,235);ctx.lineTo(wx+90,235);ctx.stroke();ctx.lineWidth=14;ctx.strokeRect(wx-96,114,192,242);
 ctx.fillStyle='rgba(255,240,190,.11)';ctx.beginPath();ctx.moveTo(wx-90,350);ctx.lineTo(wx+90,350);ctx.lineTo(wx+420,930);ctx.lineTo(wx-120,930);ctx.fill();
 // hanging chains and shackles
 for(const cx0 of [330,1560]){ctx.strokeStyle='#15131a';ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(cx0,40);ctx.lineTo(cx0,120);ctx.stroke();for(let k=0;k<7;k++){ctx.strokeStyle=k%2?'#2a2830':'#6a6870';ctx.lineWidth=7;ctx.beginPath();ctx.ellipse(cx0,140+k*30,9,15,0,0,7);ctx.stroke()}ctx.fillStyle='#4a4850';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.arc(cx0,372,22,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#1a1820';ell(cx0,372,11,11)}
 ctx.restore();
 // iron door on the right
 ctx.fillStyle='#2a2630';ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(1660,760);ctx.lineTo(1660,330);ctx.quadraticCurveTo(1760,250,1860,330);ctx.lineTo(1860,760);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.strokeStyle='#5a5860';ctx.lineWidth=10;for(let i=0;i<5;i++){ctx.beginPath();ctx.moveTo(1680+i*42,330+Math.abs(2-i)*12);ctx.lineTo(1680+i*42,760);ctx.stroke()}
 g=ctx.createLinearGradient(0,740,0,H);g.addColorStop(0,'#4e4a58');g.addColorStop(1,'#26232e');ctx.fillStyle=g;ctx.fillRect(-800,740,W+2400,H-740);
 ctx.strokeStyle='rgba(10,8,16,.5)';ctx.lineWidth=3;for(let k=0;k<6;k++){const y=740+Math.pow(k/5,1.7)*340;ctx.beginPath();ctx.moveTo(-800,y);ctx.lineTo(W+1600,y);ctx.stroke()}for(let i=-10;i<=30;i++){ctx.beginPath();ctx.moveTo(960+(i-10)*40,740);ctx.lineTo(960+(i-10)*190,H);ctx.stroke()}
 // straw
 ctx.strokeStyle='#b8a050';ctx.lineWidth=3;const R2=rng(5);for(let i=0;i<90;i++){const x=300+R2()*1000,y=900+R2()*160,a=R2()*3;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+Math.cos(a)*24,y+Math.sin(a)*8);ctx.stroke()}
 // torches
 for(const tx of [560,1420]){torchP(tx,640,1,T)}
}
function torchP(x,y,s,T){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#4a2e1a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-9,0);ctx.lineTo(9,0);ctx.lineTo(12,-70);ctx.lineTo(-12,-70);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#2a2830';ctx.fillRect(-16,-80,32,12);flame(0,-80,.5,T,1);ctx.restore()}
function bgTemple(T,cam,o){
 let g=ctx.createLinearGradient(0,0,0,760);g.addColorStop(0,'#2a1c3a');g.addColorStop(1,'#5a3a30');ctx.fillStyle=g;ctx.fillRect(-800,-400,W+2400,1160);
 ctx.save();ctx.translate(cam*.08,0);
 // great veil: blue, purple, scarlet bands with gold cherubim motifs
 const vx=560,vw=800;for(let i=0;i<8;i++){ctx.fillStyle=['#2a4a9a','#6a2a8a','#b02a3a','#2a4a9a'][i%4];ctx.fillRect(vx+i*vw/8,60,vw/8+1,690)}
 ctx.fillStyle='rgba(0,0,0,.18)';for(let i=0;i<8;i++){ctx.beginPath();ctx.moveTo(vx+i*vw/8,60);ctx.quadraticCurveTo(vx+i*vw/8+14,400,vx+i*vw/8,750);ctx.lineTo(vx+i*vw/8+10,750);ctx.quadraticCurveTo(vx+i*vw/8+24,400,vx+i*vw/8+10,60);ctx.fill()}
 ctx.strokeStyle='#e0b848';ctx.lineWidth=8;ctx.strokeRect(vx,60,vw,690);ctx.fillStyle='#e0b848';for(const [cx0,cy0] of [[760,260],[1160,260],[760,520],[1160,520]]){ctx.beginPath();ctx.moveTo(cx0,cy0-46);ctx.quadraticCurveTo(cx0+60,cy0-30,cx0+50,cy0+40);ctx.lineTo(cx0,cy0+20);ctx.lineTo(cx0-50,cy0+40);ctx.quadraticCurveTo(cx0-60,cy0-30,cx0,cy0-46);ctx.fill()}
 ctx.fillStyle='#f0d070';ell(960,390,40,40);ctx.fillStyle='#b02a3a';ell(960,390,20,20);
 ctx.restore();
 // gold pillars
 for(const cx0 of [150,470,1450,1770]){const cg=ctx.createLinearGradient(cx0-40,0,cx0+40,0);cg.addColorStop(0,'#b08828');cg.addColorStop(.45,'#f0d070');cg.addColorStop(1,'#8a6618');ctx.fillStyle=cg;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.fillRect(cx0-38,60,76,680);ctx.strokeRect(cx0-38,60,76,680);ctx.fillStyle='#5a3a20';ctx.fillRect(cx0-56,730,112,28);ctx.strokeRect(cx0-56,730,112,28);ctx.fillRect(cx0-56,40,112,28);ctx.strokeRect(cx0-56,40,112,28)}
 // light shafts from above
 ctx.save();ctx.globalCompositeOperation='screen';for(const lx of [300,960,1620]){const lg=ctx.createLinearGradient(0,0,0,900);lg.addColorStop(0,'rgba(255,230,160,.22)');lg.addColorStop(1,'rgba(255,230,160,0)');ctx.fillStyle=lg;ctx.beginPath();ctx.moveTo(lx-60,0);ctx.lineTo(lx+60,0);ctx.lineTo(lx+260,950);ctx.lineTo(lx-200,950);ctx.fill()}ctx.restore();
 g=ctx.createLinearGradient(0,740,0,H);g.addColorStop(0,'#8a7050');g.addColorStop(1,'#4a3a28');ctx.fillStyle=g;ctx.fillRect(-800,740,W+2400,H-740);
 ctx.strokeStyle='rgba(30,16,0,.25)';ctx.lineWidth=2;for(let k=0;k<6;k++){const y=740+Math.pow(k/5,1.7)*340;ctx.beginPath();ctx.moveTo(-800,y);ctx.lineTo(W+1600,y);ctx.stroke()}for(let i=-10;i<=30;i++){ctx.beginPath();ctx.moveTo(960+(i-10)*40,740);ctx.lineTo(960+(i-10)*190,H);ctx.stroke()}
 menorahP(330,780,.9,T);menorahP(1590,780,.9,T);
}
function menorahP(x,y,s,T){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(30,12,0,.3)';ell(0,4,70,10);ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.fillStyle='#e0b030';
 ctx.beginPath();ctx.moveTo(-34,0);ctx.lineTo(34,0);ctx.lineTo(18,-26);ctx.lineTo(-18,-26);ctx.closePath();ctx.fill();ctx.stroke();ctx.lineWidth=10;ctx.strokeStyle=OUT;ctx.beginPath();ctx.moveTo(0,-26);ctx.lineTo(0,-190);ctx.stroke();ctx.lineWidth=6;ctx.strokeStyle='#e0b030';ctx.beginPath();ctx.moveTo(0,-26);ctx.lineTo(0,-190);ctx.stroke();
 for(const k of [1,2,3]){const w=k*30;ctx.lineWidth=10;ctx.strokeStyle=OUT;ctx.beginPath();ctx.moveTo(0,-30);ctx.quadraticCurveTo(-w,-30,-w,-150-k*8);ctx.moveTo(0,-30);ctx.quadraticCurveTo(w,-30,w,-150-k*8);ctx.stroke();ctx.lineWidth=6;ctx.strokeStyle='#e0b030';ctx.beginPath();ctx.moveTo(0,-30);ctx.quadraticCurveTo(-w,-30,-w,-150-k*8);ctx.moveTo(0,-30);ctx.quadraticCurveTo(w,-30,w,-150-k*8);ctx.stroke()}
 for(const [fx,fy] of [[0,-198],[-30,-158],[30,-158],[-60,-166],[60,-166],[-90,-174],[90,-174]]){const fl=.8+Math.sin(T*10+fx)*.15;ctx.fillStyle='rgba(255,170,60,.9)';ctx.beginPath();ctx.moveTo(fx-6,fy);ctx.quadraticCurveTo(fx-8,fy-14*fl,fx,fy-26*fl);ctx.quadraticCurveTo(fx+8,fy-14*fl,fx+6,fy);ctx.fill();const gl=ctx.createRadialGradient(fx,fy-12,2,fx,fy-12,40);gl.addColorStop(0,'rgba(255,210,120,.35)');gl.addColorStop(1,'rgba(255,210,120,0)');ctx.fillStyle=gl;ctx.fillRect(fx-40,fy-52,80,80)}ctx.restore()}
function bgSea(T,cam,o){
 skyX(T,{sky:o.sky||'day',sx:o.sx||1500,sy:o.sy||300});
 const hz=o.river?600:560;
 if(!o.river){hillLayer(cam,.1,hz-20,40,'#bfa88a',1,1)}
 // water
 let g=ctx.createLinearGradient(0,hz,0,H);g.addColorStop(0,o.river?'#5a9ab0':'#3a86b4');g.addColorStop(1,o.river?'#2a5a78':'#1a4a78');ctx.fillStyle=g;ctx.fillRect(-800,hz,W+2400,H-hz);
 ctx.strokeStyle='rgba(255,255,255,.38)';ctx.lineWidth=3;ctx.lineCap='round';const R=rng(21);for(let i=0;i<46;i++){const k=R(),y=hz+14+k*k*(o.river?330:300),sp=(1+k*3),x=((R()*(W+300)+T*18*sp)%(W+400))-120,wl=24+k*60;ctx.globalAlpha=.25+.5*k;ctx.beginPath();ctx.moveTo(x,y);ctx.quadraticCurveTo(x+wl*.5,y-4-k*6,x+wl,y);ctx.stroke()}ctx.globalAlpha=1;
 ctx.fillStyle='rgba(255,240,200,.2)';ctx.beginPath();ctx.moveTo(o.sx||1500,hz);ctx.lineTo((o.sx||1500)-70,H);ctx.lineTo((o.sx||1500)+70,H);ctx.fill();
 if(o.parted){ // two walls of water with a dry path between (Red Sea)
  for(const sg of [-1,1]){const x0=sg<0?-800:1330;const wg=ctx.createLinearGradient(0,150,0,760);wg.addColorStop(0,'#5aa0d0');wg.addColorStop(1,'#1a4a80');ctx.fillStyle=wg;ctx.strokeStyle='rgba(255,255,255,.5)';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(x0,H);ctx.lineTo(x0,150);for(let x=0;x<=1+(sg<0?1:0)*0;x++){}
   ctx.lineTo(x0+(sg<0?W*.5+470:590),150+Math.sin(T)*6);ctx.lineTo(x0+(sg<0?W*.5+470:590),H);ctx.closePath();ctx.fill();ctx.stroke();
   for(let i=0;i<14;i++){const yy=190+i*46+Math.sin(T*1.5+i)*4;ctx.beginPath();ctx.moveTo(x0+(sg<0?100:20),yy);ctx.quadraticCurveTo(x0+300,yy-8,x0+(sg<0?W*.5+420:540),yy);ctx.stroke()}}
  g=ctx.createLinearGradient(0,hz,0,H);g.addColorStop(0,'#cdb078');g.addColorStop(1,'#9a7842');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(830,hz+10);ctx.lineTo(1130,hz+10);ctx.lineTo(1340,H);ctx.lineTo(620,H);ctx.closePath();ctx.fill();ctx.strokeStyle='rgba(255,255,255,.25)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(900,hz+60);ctx.lineTo(760,H);ctx.moveTo(1060,hz+60);ctx.lineTo(1200,H);ctx.stroke()}
 // shore
 const sy=o.river?840:820;g=ctx.createLinearGradient(0,sy,0,H);g.addColorStop(0,'#d8b880');g.addColorStop(1,'#a8844e');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(-800,H);ctx.lineTo(-800,sy+10);for(let x=-800;x<=W+1600;x+=60)ctx.lineTo(x,sy+Math.sin(x/130+T*.6)*8+(o.river?0:10));ctx.lineTo(W+1600,H);ctx.closePath();ctx.fill();
 ctx.strokeStyle='rgba(255,255,255,.7)';ctx.lineWidth=5;ctx.beginPath();for(let x=-800;x<=W+1600;x+=40){const yy=sy-4+Math.sin(x/130+T*.6)*8+(o.river?0:10);if(x===-800)ctx.moveTo(x,yy);else ctx.lineTo(x,yy)}ctx.stroke();
 if(o.river){ // reeds and a palm on the bank
  ctx.strokeStyle='#5a7a2a';ctx.lineWidth=5;const R3=rng(8);for(let i=0;i<40;i++){const x=R3()*W,h=70+R3()*80,sw=Math.sin(T*1.5+i)*5;ctx.beginPath();ctx.moveTo(x,sy+14);ctx.quadraticCurveTo(x+sw*.5,sy-h*.5,x+sw,sy-h);ctx.stroke();ctx.fillStyle='#7a5a2a';ctx.fillRect(x+sw-3,sy-h-14,6,22)}}
}
function bgCave(T,cam,o){
 let g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#1c1612');g.addColorStop(1,'#3a2c20');ctx.fillStyle=g;ctx.fillRect(-800,-400,W+2400,H+800);
 ctx.save();ctx.translate(cam*.08,0);const R=rng(33);
 // far rock wall
 ctx.fillStyle='#2e241c';ctx.beginPath();ctx.moveTo(-300,760);for(let x=-300;x<=W+300;x+=70)ctx.lineTo(x,330+Math.sin(x/160)*90+R()*40);ctx.lineTo(W+300,760);ctx.fill();
 // opening with daylight
 const ox=o.lightx||1500;const og=ctx.createRadialGradient(ox,430,10,ox,430,360);og.addColorStop(0,'rgba(255,238,190,1)');og.addColorStop(.5,'rgba(255,214,140,.75)');og.addColorStop(1,'rgba(255,200,120,0)');ctx.fillStyle=og;ctx.fillRect(ox-380,60,760,760);
 ctx.fillStyle='#e8d098';ctx.beginPath();ctx.moveTo(ox-150,760);ctx.lineTo(ox-150,420);ctx.quadraticCurveTo(ox-140,190,ox,180);ctx.quadraticCurveTo(ox+140,190,ox+150,420);ctx.lineTo(ox+150,760);ctx.closePath();ctx.fill();ctx.strokeStyle='#14100c';ctx.lineWidth=26;ctx.stroke();ctx.fillStyle='#c8b078';ctx.fillRect(ox-150,640,300,120);
 ctx.restore();
 // side rock masses and stalactites
 for(const [x0,sg] of [[0,1],[W,-1]]){ctx.fillStyle='#241b14';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(x0,0);ctx.lineTo(x0+sg*380,0);ctx.quadraticCurveTo(x0+sg*250,200,x0+sg*300,420);ctx.quadraticCurveTo(x0+sg*180,620,x0+sg*260,780);ctx.lineTo(x0,780);ctx.closePath();ctx.fill();ctx.stroke()}
 ctx.fillStyle='#2a2018';ctx.strokeStyle=OUT;ctx.lineWidth=3;const R2=rng(4);for(let i=0;i<16;i++){const x=260+i*86+R2()*30,h=60+R2()*150;ctx.beginPath();ctx.moveTo(x-26,0);ctx.lineTo(x+26,0);ctx.lineTo(x+4,h);ctx.closePath();ctx.fill();ctx.stroke()}
 g=ctx.createLinearGradient(0,740,0,H);g.addColorStop(0,'#5a4630');g.addColorStop(1,'#2a1e14');ctx.fillStyle=g;ctx.fillRect(-800,740,W+2400,H-740);
 const R3=rng(9);for(let i=0;i<16;i++){rock(R3()*W,800+R3()*240,.5+R3()*.7,'#3a2e22')}
 if(o.fire){const fx=o.firex||960;flame(fx,910,1.9,T,1)}
 ctx.fillStyle='rgba(8,4,2,.35)';ctx.fillRect(-800,-400,W+2400,H+800);
}
function boatP(x,y,s,t,fs){ctx.save();ctx.translate(x,y+Math.sin(t*1.6)*4);ctx.scale(s*fs,s);ctx.fillStyle='#8a5a30';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-170,-60);ctx.quadraticCurveTo(-150,10,-60,24);ctx.lineTo(70,24);ctx.quadraticCurveTo(150,10,190,-70);ctx.quadraticCurveTo(0,-30,-170,-60);ctx.closePath();ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(40,20,0,.4)';ctx.lineWidth=3;for(let i=0;i<5;i++){ctx.beginPath();ctx.moveTo(-120+i*50,-48);ctx.lineTo(-100+i*46,16);ctx.stroke()}ctx.fillStyle='#d8b87a';ctx.fillRect(-168,-66,360,12);ctx.strokeRect(-168,-66,360,12);ctx.restore()}
function basketP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(30,12,0,.28)';ell(0,6,70,10);ctx.fillStyle='#b8904a';ctx.strokeStyle=OUT;ctx.lineWidth=3.5;ctx.beginPath();ctx.moveTo(-60,-46);ctx.quadraticCurveTo(-66,0,0,4);ctx.quadraticCurveTo(66,0,60,-46);ctx.closePath();ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(80,50,10,.5)';ctx.lineWidth=2.5;for(let k=0;k<4;k++){ctx.beginPath();ctx.moveTo(-60+k*3,-40+k*10);ctx.quadraticCurveTo(0,-34+k*10+8,60-k*3,-40+k*10);ctx.stroke()}for(let k=-3;k<=3;k++){ctx.beginPath();ctx.moveTo(k*17,-44);ctx.lineTo(k*14,0);ctx.stroke()}ctx.fillStyle='#f4ecd8';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,-48,60,14,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#ebb084';ctx.beginPath();ctx.arc(0,-62,22,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#3a2418';ell(-8,-64,2.6,3.2);ell(8,-64,2.6,3.2);ctx.restore()}
function bedP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(30,12,0,.3)';ctx.beginPath();ctx.ellipse(0,6,250,18,0,0,7);ctx.fill();
 ctx.strokeStyle=OUT;ctx.lineWidth=4;const wood=(a,b,c,d,col)=>{ctx.fillStyle=col||'#7a4a24';ctx.fillRect(a,b,c,d);ctx.strokeRect(a,b,c,d)};
 for(const lx of[-190,-120,120,190])wood(lx-9,-58,18,58);
 wood(-210,-86,420,30,'#8a5a30');
 ctx.fillStyle='#f0e4c8';ctx.beginPath();ctx.roundRect(-198,-124,396,42,16);ctx.fill();ctx.stroke();
 wood(-232,-250,30,196,'#6a3e1c');ctx.fillStyle='#d9a840';ctx.beginPath();ctx.arc(-217,-262,15,0,7);ctx.fill();ctx.stroke();
 wood(204,-150,26,96,'#6a3e1c');
 ctx.fillStyle='#fbf3df';ctx.beginPath();ctx.ellipse(-140,-142,64,28,-.08,0,7);ctx.fill();ctx.stroke();
 ctx.restore()}
function blanketP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#7e2a3c';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-50,-122);ctx.quadraticCurveTo(-30,-146,10,-140);ctx.lineTo(188,-138);ctx.quadraticCurveTo(206,-136,206,-118);ctx.lineTo(206,-72);ctx.quadraticCurveTo(110,-52,0,-66);ctx.quadraticCurveTo(-40,-72,-52,-90);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle='#e0b848';ctx.beginPath();ctx.moveTo(-46,-112);ctx.quadraticCurveTo(-28,-132,12,-126);ctx.lineTo(188,-124);ctx.lineTo(200,-112);ctx.lineTo(-44,-100);ctx.closePath();ctx.fill();
 ctx.strokeStyle='rgba(30,0,10,.28)';ctx.lineWidth=3;for(const k of[40,100,160]){ctx.beginPath();ctx.moveTo(k,-100);ctx.quadraticCurveTo(k+6,-86,k-4,-62);ctx.stroke()}ctx.restore()}
function cairnP(x,y,s,g){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const R=[[-90,0,.8],[-30,0,.9],[30,0,.9],[90,0,.8],[-60,-40,.8],[0,-44,.9],[60,-40,.8],[-28,-84,.75],[32,-84,.75],[2,-124,.7]];const n=R.length,k=Math.max(0,Math.min(1,g))*n;
 R.forEach((r,i)=>{const u=Math.max(0,Math.min(1,k-i));if(u<=0)return;ctx.save();ctx.translate(r[0],r[1]-(1-u)*70);ctx.globalAlpha=Math.min(1,u*3);ctx.scale(r[2]*.8,r[2]*.8);ctx.fillStyle=['#8a8478','#9a9488','#7c766a'][i%3];ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-60,0);ctx.quadraticCurveTo(-64,-40,-24,-52);ctx.quadraticCurveTo(14,-66,50,-38);ctx.quadraticCurveTo(70,-10,60,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore()});ctx.restore()}
function cowP(x,y,s,fs,t,seed){ctx.save();ctx.translate(x,y);ctx.scale(s*fs,s);ctx.fillStyle='rgba(60,30,0,.25)';ell(0,4,80,10);const w=Math.sin(t*2+seed)*2;
 ctx.fillStyle='#4a3626';for(const lx of [-46,-28,34,52]){ctx.fillRect(lx-5,-44,10,44)}
 ctx.fillStyle='#f4efe4';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,-72,70,36,0,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle='#6a4a30';ell(-24,-82,18,13);ell(20,-60,16,12);ell(40,-90,10,8);
 ctx.save();ctx.translate(66,-84+w);ctx.fillStyle='#f4efe4';ctx.beginPath();ctx.ellipse(18,8,26,19,.3,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e8a8a0';ctx.beginPath();ctx.ellipse(34,14,13,10,.3,0,7);ctx.fill();ctx.fillStyle='#6a4a30';ell(2,-6,12,8,-.5);ctx.fillStyle='#fff';ell(22,2,3.5,3.5);ctx.fillStyle='#000';ell(23,2,1.8,1.8);ctx.strokeStyle='#e8dcc0';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(8,-8);ctx.quadraticCurveTo(4,-26,-4,-24);ctx.stroke();ctx.restore();
 ctx.strokeStyle='#4a3626';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-68,-80);ctx.quadraticCurveTo(-84,-60,-76,-34);ctx.stroke();ctx.restore()}
function riverP(x,y,s,t,bl){bl=bl||0;const mx=(a,b)=>Math.round(a+(b-a)*bl);ctx.save();const g=ctx.createLinearGradient(0,y-70,0,y+60);g.addColorStop(0,`rgba(${mx(90,170)},${mx(150,24)},${mx(200,24)},.8)`);g.addColorStop(1,`rgba(${mx(40,110)},${mx(90,10)},${mx(140,14)},.92)`);ctx.fillStyle=g;ctx.fillRect(-100,y-70,2120,150);ctx.strokeStyle='rgba(255,255,255,.55)';ctx.lineWidth=4;ctx.lineCap='round';for(let i=0;i<22;i++){const wx=((i*97+t*40*(1+(i%3)*.4))%2100)-60,wy=y-50+((i*37)%110);ctx.beginPath();ctx.moveTo(wx,wy);ctx.quadraticCurveTo(wx+16,wy-6,wx+34,wy);ctx.stroke()}ctx.restore()}
function propState(p,t){const g=k=>KF(p[k],t,0);return {x:g('x'),y:g('y'),s:p.s===undefined?1:g('s'),face:p.face===undefined?1:g('face'),g:g('g'),fire:g('fire'),mv:g('mv'),ph:g('ph'),a:g('a'),dr:g('dr')}}
function sunP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle='#ffcf4a';ctx.lineWidth=7;for(let i=0;i<12;i++){const a=i/12*6.283+t*.4;ctx.beginPath();ctx.moveTo(Math.cos(a)*40,Math.sin(a)*40);ctx.lineTo(Math.cos(a)*62,Math.sin(a)*62);ctx.stroke()}ctx.fillStyle='#ffd24a';ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.beginPath();ctx.arc(0,0,34,0,7);ctx.fill();ctx.stroke();ctx.restore()}
function moonP(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#f3efd8';ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.beginPath();ctx.arc(0,0,34,.5,6.28-.5+.0);ctx.arc(14,-4,28,5.5,.8,true);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore()}
function starP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.rotate(Math.sin(t*1.3)*.15);ctx.fillStyle='#ffe27a';ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.beginPath();for(let i=0;i<10;i++){const r=i%2?15:34,a=-1.5708+i*.6283;ctx.lineTo(Math.cos(a)*r,Math.sin(a)*r)}ctx.closePath();ctx.fill();ctx.stroke();ctx.restore()}
function coatP(x,y,s,a){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineJoin='round';const body=()=>{ctx.beginPath();ctx.moveTo(-26,-70);ctx.lineTo(-70,-50);ctx.lineTo(-62,-20);ctx.lineTo(-34,-34);ctx.lineTo(-38,40);ctx.lineTo(38,40);ctx.lineTo(34,-34);ctx.lineTo(62,-20);ctx.lineTo(70,-50);ctx.lineTo(26,-70);ctx.quadraticCurveTo(0,-56,-26,-70);ctx.closePath()};body();ctx.fillStyle='#d6422c';ctx.fill();ctx.save();ctx.clip();const cs=['#f2d36a','#2e78c8','#4aa84a','#f2d36a','#2e78c8'];for(let i=0;i<5;i++){ctx.fillStyle=cs[i];ctx.fillRect(-90+i*38,-80,14,140)}if(a>0){ctx.fillStyle='rgba(120,10,10,'+Math.min(1,a*.9)+')';ctx.fillRect(-90,-80+(1-a)*110,180,160)}ctx.restore();body();ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.stroke();ctx.restore()}
function barsP(x,y,s,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineCap='round';const n=9,sp=86;for(let i=0;i<n;i++){const bx=(i-(n-1)/2)*sp;ctx.strokeStyle=OUT;ctx.lineWidth=20;ctx.beginPath();ctx.moveTo(bx,-1000);ctx.lineTo(bx,0);ctx.stroke();ctx.strokeStyle='#4a4a56';ctx.lineWidth=13;ctx.beginPath();ctx.moveTo(bx,-1000);ctx.lineTo(bx,0);ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.18)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(bx-3,-1000);ctx.lineTo(bx-3,0);ctx.stroke()}
 for(const ry of [-860,-420]){ctx.strokeStyle=OUT;ctx.lineWidth=24;ctx.beginPath();ctx.moveTo(-(n-1)/2*sp-20,ry);ctx.lineTo((n-1)/2*sp+20,ry);ctx.stroke();ctx.strokeStyle='#3c3c46';ctx.lineWidth=16;ctx.beginPath();ctx.moveTo(-(n-1)/2*sp-20,ry);ctx.lineTo((n-1)/2*sp+20,ry);ctx.stroke()}ctx.restore()}
function vineP(x,y,s,t,g){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineCap='round';ctx.lineJoin='round';
 const br=[[-150,-210],[0,-260],[150,-210]];ctx.strokeStyle=OUT;ctx.lineWidth=14;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,-120);ctx.stroke();ctx.strokeStyle='#5a7a2a';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,-120);ctx.stroke();
 br.forEach(([bx,by],i)=>{ctx.strokeStyle=OUT;ctx.lineWidth=14;ctx.beginPath();ctx.moveTo(0,-120);ctx.quadraticCurveTo(bx*.4,-190,bx,by);ctx.stroke();ctx.strokeStyle='#5a7a2a';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(0,-120);ctx.quadraticCurveTo(bx*.4,-190,bx,by);ctx.stroke();
  ctx.fillStyle='#4f9a3a';ctx.strokeStyle=OUT;ctx.lineWidth=3;for(const [lx,ly] of [[bx-22,by-8],[bx+24,by-14]]){ctx.beginPath();ctx.ellipse(lx,ly,26,16,i-1,0,7);ctx.fill();ctx.stroke()}
  const gr=g===undefined?1:g;for(let k=0;k<7;k++){const gx=bx+((k%3)-1)*15,gy=by+20+Math.floor(k/3)*15;ctx.fillStyle=k%2?'#7a3a9a':'#6a2a8a';ctx.strokeStyle=OUT;ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(gx,gy,11*gr+.1,0,7);ctx.fill();ctx.stroke()}});ctx.restore()}
function chariotP(x,y,s,t,mv){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineJoin='round';const rot=(mv||0)*.06;
 ctx.fillStyle='#e8b830';ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-120,-150);ctx.lineTo(120,-150);ctx.lineTo(100,-40);ctx.lineTo(-110,-40);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#c0392b';ctx.fillRect(-116,-152,232,16);ctx.strokeRect(-116,-152,232,16);
 for(const wx of [-70,70]){ctx.save();ctx.translate(wx,-40);ctx.rotate(rot);ctx.fillStyle='#8a5a2a';ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.beginPath();ctx.arc(0,0,52,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e8c070';ctx.beginPath();ctx.arc(0,0,38,0,7);ctx.fill();ctx.stroke();ctx.strokeStyle='#8a5a2a';ctx.lineWidth=6;for(let i=0;i<6;i++){ctx.save();ctx.rotate(i*Math.PI/3);ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(38,0);ctx.stroke();ctx.restore()}ctx.restore()}ctx.restore()}
function wagonP(x,y,s,t,mv){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(60,30,0,.28)';ell(0,8,170,16);ctx.fillStyle='#8a5a34';ctx.strokeStyle=OUT;ctx.lineWidth=4;rr(-130,-120,260,70,10);ctx.fill();ctx.stroke();ctx.fillStyle='#b8905a';rr(-120,-112,240,16,6);ctx.fill();for(const [bx,by,c] of [[-60,-150,'#d8c090'],[10,-156,'#c8b078'],[70,-146,'#d8c090']]){ctx.fillStyle=c;ctx.beginPath();ctx.ellipse(bx,by,34,34,0,0,7);ctx.fill();ctx.stroke()}ctx.fillStyle='#6a4a2c';ctx.beginPath();ctx.moveTo(130,-100);ctx.lineTo(220,-86);ctx.lineTo(220,-76);ctx.lineTo(130,-86);ctx.fill();ctx.stroke();for(const wx of [-70,70]){ctx.save();ctx.translate(wx,-36);ctx.rotate((mv||0)*t*3);ctx.fillStyle='#5a3a22';ctx.beginPath();ctx.arc(0,0,40,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#c89a5a';ctx.beginPath();ctx.arc(0,0,30,0,7);ctx.fill();ctx.strokeStyle='#5a3a22';ctx.lineWidth=5;for(let i=0;i<4;i++){ctx.rotate(Math.PI/4);ctx.beginPath();ctx.moveTo(-30,0);ctx.lineTo(30,0);ctx.stroke()}ctx.restore()}ctx.restore()}

function bushP(x,y,s,t,g){const f=g===undefined?1:g;ctx.save();
 if(f>.01){const gl=ctx.createRadialGradient(x,y-150*s,10,x,y-150*s,330*s);gl.addColorStop(0,'rgba(255,200,80,'+(.55*f)+')');gl.addColorStop(1,'rgba(255,140,40,0)');ctx.fillStyle=gl;ctx.fillRect(x-340*s,y-480*s,680*s,520*s)}
 thicket(x,y,s*1.25,t);
 if(f>.01){for(const [dx,dy,k] of [[-70,-120,.9],[0,-190,1.25],[70,-130,1],[-30,-70,.8],[40,-60,.8],[-100,-60,.7],[100,-70,.7]])flame(x+dx*s,y+dy*s,s*.85*k,t+dx*.01,f)}ctx.restore()}
function brickP(x,y,s,a){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.globalAlpha=a===undefined?1:a;ctx.lineJoin='round';
 const rows=[5,4,3,2,1];rows.forEach((n,r)=>{for(let i=0;i<n;i++){const bx=(i-(n-1)/2)*74,by=-r*34;ctx.fillStyle=(i+r)%2?'#c08a56':'#b07848';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.rect(bx-34,by-32,68,30);ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(90,50,20,.45)';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(bx-26,by-22);ctx.lineTo(bx+10,by-22);ctx.stroke()}});ctx.restore()}
function snakeP(x,y,s,t,a){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.globalAlpha=a===undefined?1:a;ctx.lineCap='round';ctx.lineJoin='round';
 const pts=[];for(let i=0;i<=24;i++){const u=i/24;pts.push([-150+u*300,-14-Math.sin(u*9+t*5)*22*(1-u*.35)-u*u*50])}
 const path=()=>{ctx.beginPath();pts.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]))};
 ctx.strokeStyle=OUT;ctx.lineWidth=36;path();ctx.stroke();ctx.strokeStyle='#4f9a3a';ctx.lineWidth=26;path();ctx.stroke();ctx.strokeStyle='#8acb5a';ctx.lineWidth=8;path();ctx.stroke();
 const h=pts[pts.length-1];ctx.fillStyle='#4f9a3a';ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.beginPath();ctx.ellipse(h[0]+14,h[1]-4,26,19,-.3,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(h[0]+20,h[1]-12,6,0,7);ctx.fill();ctx.fillStyle='#111';ctx.beginPath();ctx.arc(h[0]+22,h[1]-12,3,0,7);ctx.fill();
 ctx.strokeStyle='#d02030';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(h[0]+38,h[1]-2);ctx.lineTo(h[0]+58,h[1]+1);ctx.moveTo(h[0]+52,h[1]);ctx.lineTo(h[0]+62,h[1]-6);ctx.moveTo(h[0]+52,h[1]);ctx.lineTo(h[0]+62,h[1]+6);ctx.stroke();ctx.restore()}

function frogP(x,y,s,t,seed){const hop=Math.max(0,Math.sin(t*5+seed*2.3));ctx.save();ctx.translate(x,y-hop*34*s);ctx.scale(s,s);ctx.fillStyle='rgba(40,20,0,.25)';ell(0,hop*34+4,30,6);
 ctx.fillStyle='#5aa83a';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(-20,-6,22,12,-.5-hop*.4,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.ellipse(20,-6,22,12,.5+hop*.4,0,7);ctx.fill();ctx.stroke();
 ctx.beginPath();ctx.ellipse(0,-24,32,24,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#b8e07a';ctx.beginPath();ctx.ellipse(0,-14,20,12,0,0,7);ctx.fill();
 for(const sx of [-14,14]){ctx.fillStyle='#5aa83a';ctx.beginPath();ctx.arc(sx,-46,11,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#fff';ell(sx,-47,6,6);ctx.fillStyle='#111';ell(sx,-46,3,3)}
 ctx.strokeStyle='#2a5a18';ctx.lineWidth=3;ctx.beginPath();ctx.arc(0,-26,14,.2,2.9);ctx.stroke();ctx.restore()}
function swarmP(x,y,s,t,n,col,rad){const R=rng(7+(n|0));ctx.save();ctx.fillStyle=col||'#2a2218';for(let i=0;i<n;i++){const a=R()*6.28+t*(1.5+R()*3)*(i%2?1:-1),r=Math.sqrt(R())*rad*s,px=x+Math.cos(a)*r*1.4,py=y+Math.sin(a*1.3+i)*r*.8;ctx.beginPath();ctx.ellipse(px,py,3.5*s,2.4*s,a,0,7);ctx.fill();ctx.strokeStyle='rgba(255,255,255,.55)';ctx.lineWidth=1.5;ctx.beginPath();ctx.ellipse(px-1,py-4*s,4*s,2*s,.5+Math.sin(t*40+i),0,7);ctx.stroke()}ctx.restore()}
function hailP(t,a){if(!(a>0.01))return;ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=Math.min(1,a);ctx.fillStyle='rgba(20,28,60,'+Math.min(.45,a*.45)+')';ctx.fillRect(0,0,W,H);const R=rng(3);for(let i=0;i<150;i++){const sp=900+R()*700,x0=R()*W*1.2,ph=R(),yy=((t*sp+ph*H*2)%(H+200))-100,xx=x0-yy*.25,r=5+R()*8;ctx.fillStyle='rgba(240,248,255,.95)';ctx.strokeStyle='rgba(120,150,190,.8)';ctx.lineWidth=2;ctx.beginPath();ctx.arc(xx,yy,r,0,7);ctx.fill();ctx.stroke()}ctx.restore()}
function boltP(x,t,a){if(!(a>.02))return;ctx.save();ctx.globalAlpha=Math.min(1,a);const R=rng(Math.floor(t*6)+5);ctx.strokeStyle='#fffbd0';ctx.shadowColor='#bcd0ff';ctx.shadowBlur=30;ctx.lineWidth=9;ctx.lineJoin='miter';ctx.beginPath();let px=x,py=-40;ctx.moveTo(px,py);while(py<760){px+=(R()-.5)*120;py+=60+R()*60;ctx.lineTo(px,py)}ctx.stroke();ctx.lineWidth=3;ctx.strokeStyle='#fff';ctx.stroke();ctx.restore()}
function boilsP(x,y,s,a){if(!(a>0))return;ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.globalAlpha=Math.min(1,a);const R=rng(12);for(const [bx,by,r] of [[-12,-330,7],[14,-318,8],[-4,-296,6],[-60,-270,9],[56,-262,9],[-34,-230,8],[30,-212,9],[-8,-180,10],[-52,-150,8],[44,-132,9],[-20,-110,8]]){ctx.fillStyle='#a8322a';ctx.strokeStyle='#5a1410';ctx.lineWidth=2;ctx.beginPath();ctx.arc(bx,by,r,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e8b090';ell(bx-2,by-3,r*.35,r*.3)}ctx.restore()}
function doorP(x,y,s,g){g=g===undefined?1:g;ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 ctx.fillStyle='rgba(60,30,0,.28)';ell(0,6,190,14);
 ctx.fillStyle='#c9a574';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.rect(-230,-420,460,420);ctx.fill();ctx.stroke();
 ctx.strokeStyle='rgba(90,60,30,.35)';ctx.lineWidth=2;for(let r=0;r<7;r++){const yy=-60-r*58;ctx.beginPath();ctx.moveTo(-230,yy);ctx.lineTo(-120,yy);ctx.moveTo(120,yy);ctx.lineTo(230,yy);ctx.stroke()}
 ctx.fillStyle='#2a1a10';ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.beginPath();ctx.rect(-100,-330,200,330);ctx.fill();ctx.stroke();
 ctx.fillStyle='#6a4a2a';ctx.beginPath();ctx.rect(-124,-350,248,24);ctx.fill();ctx.stroke();
 ctx.fillStyle='#6a4a2a';for(const sg of [-1,1]){ctx.beginPath();ctx.rect(sg<0?-124:100,-330,24,330);ctx.fill();ctx.stroke()}
 const bl=(a,b,c,d)=>{ctx.fillStyle='#b01818';ctx.strokeStyle='#600808';ctx.lineWidth=2;ctx.beginPath();ctx.rect(a,b,c,d);ctx.fill();ctx.stroke()};
 const gl=Math.max(0,Math.min(1,g/.4)),gr=Math.max(0,Math.min(1,(g-.4)/.3)),gt=Math.max(0,Math.min(1,(g-.7)/.3));
 if(gl>0)bl(-122,-330,20,330*gl);if(gr>0)bl(102,-330,20,330*gr);if(gt>0)bl(-122,-348,244*gt,20);
 if(gl>0){ctx.fillStyle='#b01818';for(const dx of [-112,112]){ctx.beginPath();ctx.ellipse(dx,-330+330*gl+4,6,9,0,0,7);ctx.fill()}}
 ctx.restore()}
function cpillarP(x,y,s,fire,t){fire=fire===undefined?0:fire;ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 const top=-980;
 if(fire<1){ctx.globalAlpha=1-fire;const R=rng(5);for(let i=0;i<26;i++){const k=i/25,cy=-k*930,r=70+Math.sin(k*9)*18+k*10,sw=Math.sin(t*.7+i)*14;ctx.fillStyle=k%.2<.1?'#f4f4f4':'#dcdce2';ctx.strokeStyle='rgba(120,120,140,.5)';ctx.lineWidth=2;ctx.beginPath();ctx.arc(sw+(R()-.5)*34,cy,r,0,7);ctx.fill();ctx.stroke()}
  ctx.fillStyle='rgba(255,255,255,.35)';ctx.beginPath();ctx.ellipse(-24,-460,22,360,0,0,7);ctx.fill();ctx.globalAlpha=1}
 if(fire>0){ctx.globalAlpha=fire;const gl=ctx.createRadialGradient(0,-420,20,0,-420,520);gl.addColorStop(0,'rgba(255,190,70,.55)');gl.addColorStop(1,'rgba(255,120,20,0)');ctx.fillStyle=gl;ctx.fillRect(-520,-950,1040,1050);
  for(let i=0;i<22;i++){const k=i/21,cy=-k*920,w=62*(1-k*.35)+Math.sin(t*9+i*1.7)*10,sw=Math.sin(t*5+i*.9)*18;ctx.fillStyle=i%2?'#ff8a1c':'#ffc23a';ctx.beginPath();ctx.ellipse(sw,cy,w,70,0,0,7);ctx.fill()}
  ctx.fillStyle='#fff2b0';ctx.beginPath();ctx.ellipse(0,-380,22,330,0,0,7);ctx.fill();ctx.globalAlpha=1}
 ctx.restore()}
function surgeP(x,y,s,g,t){g=Math.max(0,Math.min(1,g===undefined?0:g));if(g<.005)return;ctx.save();
 const top=H-g*(H-170),x0=600,x1=1360;
 const wg=ctx.createLinearGradient(0,150,0,760);wg.addColorStop(0,'#5aa0d0');wg.addColorStop(1,'#1a4a80');ctx.fillStyle=wg;
 const cr=xx=>top+Math.sin(xx/55+t*7)*16-Math.abs(Math.sin(xx/130+t*3))*14;
 ctx.beginPath();ctx.moveTo(x0,H+20);ctx.lineTo(x0,cr(x0));for(let xx=x0;xx<=x1;xx+=30)ctx.lineTo(xx,cr(xx));ctx.lineTo(x1,H+20);ctx.closePath();ctx.fill();
 ctx.strokeStyle='rgba(255,255,255,.85)';ctx.lineWidth=5;ctx.beginPath();for(let xx=x0;xx<=x1;xx+=30){if(xx===x0)ctx.moveTo(xx,cr(xx));else ctx.lineTo(xx,cr(xx))}ctx.stroke();
 ctx.fillStyle='rgba(255,255,255,.8)';const R=rng(31);for(let i=0;i<26;i++){const xx=x0+R()*(x1-x0),yy=cr(xx)-R()*10;ctx.beginPath();ctx.arc(xx,yy,6+R()*12,0,7);ctx.fill()}
 ctx.strokeStyle='rgba(255,255,255,.5)';ctx.lineWidth=4;for(let i=0;i<14;i++){const yy=top+30+i*46;if(yy>H)break;ctx.beginPath();ctx.moveTo(x0+20,yy);ctx.quadraticCurveTo((x0+x1)/2,yy-8+Math.sin(t*1.5+i)*4,x1-20,yy);ctx.stroke()}
 ctx.restore()}
function drawProp(p,st,t){if(p.dead&&p.t!=='cow'&&['donkey','camel','sheep','ram'].includes(p.t)){const k=p.dead===true?1:(st.g===undefined?1:st.g);ctx.save();ctx.translate(st.x,st.y);ctx.rotate(-1.35*k);ctx.translate(-st.x,-st.y);const q=Object.assign({},p,{dead:0});drawProp(q,Object.assign({},st,{ph:0,mv:0}),k>.5?0:t);ctx.restore();return}switch(p.t){
 case 'door':doorP(st.x,st.y,st.s,st.g);break;case 'cpillar':cpillarP(st.x,st.y,st.s,st.g,t);break;case 'surge':surgeP(st.x,st.y,st.s,st.g,t);break;case 'frog':frogP(st.x,st.y,st.s,t,p.seed||0);break;case 'swarm':swarmP(st.x,st.y,st.s,t,p.n||40,p.col,p.rad||200);break;case 'hail':hailP(t,st.a===undefined?1:st.a);break;case 'bolt':boltP(st.x,t,st.a);break;case 'boils':boilsP(st.x,st.y,st.s,st.a===undefined?1:st.a);break;
 case 'bush':bushP(st.x,st.y,st.s,t,st.g);break;case 'bricks':brickP(st.x,st.y,st.s,st.a);break;case 'snake':snakeP(st.x,st.y,st.s,t,st.a);break;
 case 'wagon':wagonP(st.x,st.y,st.s,t,st.mv);break;case 'bars':barsP(st.x,st.y,st.s,t);break;case 'vine':vineP(st.x,st.y,st.s,t,p.g===undefined?1:st.g);break;case 'chariot':chariotP(st.x,st.y,st.s,t,st.mv);break;
 case 'donkey':donkey(st.x,st.y,st.s,st.face>=0?1:-1,st.ph,p.load,st.mv);break;case 'ram':ramP(st.x,st.y,st.s,st.face>=0?1:-1,t,p.caught);break;case 'altar':altarP(st.x,st.y,st.s,st.fire,t);break;
 case 'well':wellP(st.x,st.y,st.s,t);break;case 'coffin':coffinP(st.x,st.y,st.s);break;case 'bed':bedP(st.x,st.y,st.s);break;case 'throne':throneP(st.x,st.y,st.s);break;case 'boat':boatP(st.x,st.y,st.s,t,st.face>=0?1:-1);break;case 'basket':basketP(st.x,st.y,st.s,t);break;case 'menorah':menorahP(st.x,st.y,st.s,t);break;case 'torch':torchP(st.x,st.y,st.s,t);break;case 'blanket':blanketP(st.x,st.y,st.s);break;case 'sapling':sapling(st.x,st.y,st.s,st.g,t);break;case 'skin':skinP(st.x,st.y,st.s);break;case 'bread':breadP(st.x,st.y,st.s);break;case 'silver':silverP(st.x,st.y,st.s,t);break;case 'camel':camel(st.x,st.y,st.s,st.face>=0?1:-1,st.ph,p.load,st.mv,st.g,st.dr);break;case 'lamb':lamb(st.x,st.y,st.s,st.face>=0?1:-1,t,st.dr,p.seed||0,p.goat,p.pat);break;case 'rod':rodP(st.x,st.y,st.s,st.a);break;case 'idol':idolP(st.x,st.y,st.s);break;case 'hoop':hoopP(st.x,st.y,st.s);break;case 'sun':sunP(st.x,st.y,st.s,t);break;case 'moon':moonP(st.x,st.y,st.s);break;case 'star':starP(st.x,st.y,st.s,t);break;case 'coat':coatP(st.x,st.y,st.s,st.a===undefined?0:st.a);break;case 'hole':holeP(st.x,st.y,st.s);break;case 'bag':bagP(st.x,st.y,st.s);break;case 'cairn':cairnP(st.x,st.y,st.s,st.g);break;case 'cow':{const cw=()=>{if(p.dead){ctx.save();ctx.translate(st.x,st.y);ctx.rotate(-1.35*(p.dead===true?1:st.g));ctx.translate(-st.x,-st.y);cowP(st.x,st.y,st.s,st.face>=0?1:-1,0,p.seed||0);ctx.restore()}else cowP(st.x,st.y,st.s,st.face>=0?1:-1,t,p.seed||0)};if(p.thin||p.fat){ctx.save();if(p.thin)ctx.filter='grayscale(.85) brightness(.8)';ctx.translate(st.x,st.y);ctx.scale(p.thin?.5:1.22,p.thin?1.04:1.12);ctx.translate(-st.x,-st.y);cw();ctx.restore()}else cw()}break;case 'river':riverP(st.x,st.y,st.s,t,st.g);break;case 'trough':troughP(st.x,st.y,st.s,t,st.dr);break;case 'stream':streamP(st.x,st.y,st.s,t,p.len||120,st.a);break;case 'bowl':bowlP(st.x,st.y,st.s);break;case 'sleeper':sleeperP(st.x,st.y,st.s,t,typeof p.col==='string'?(CAST[p.col]||Object.assign({},CAST.jacob,{robe:p.col,robe2:p.col})):(p.col||CAST.jacob),p.noz);break;case 'ladder':ladderP(st.x,st.y,p.x1,p.y1,t,p.a===undefined?1:st.a);break;case 'pillar':pillarP(st.x,st.y,st.s,st.fire,t);break;case 'cup':cupP(st.x,st.y,st.s);break;case 'label':labelP(st.x,st.y,st.s,p.text,p.a===undefined?1:st.a,p.col,t);break;case 'heart':heartP(st.x,st.y,st.s,p.a===undefined?1:st.a,t);break;case 'jar':jarP(st.x,st.y,st.s,st.a);break;case 'pot':potP(st.x,st.y,st.s,t,st.fire);break;case 'wheat':{const wh=()=>wheat(st.x,st.y,st.s,t,p.g===undefined?1:st.g,p.thin);if(p.thin){ctx.save();ctx.translate(st.x,st.y);ctx.scale(.45,.75);ctx.translate(-st.x,-st.y);wh();ctx.restore()}else wh()}break;case 'mound':mound(st.x,st.y,st.s);break;case 'gold':goldP(st.x,st.y,st.s,t);break;
 case 'thicket':thicket(st.x,st.y,st.s,t);break;case 'flame':flame(st.x,st.y,st.s,t,st.fire||1);break;case 'sheep':sheep(st.x,st.y,st.s,t,p.seed||0);break;case 'rock':rock(st.x,st.y,st.s,p.col);break;case 'scrub':scrub(st.x,st.y,st.s,t,p.col);break}}

function fgSil(T,cam){ctx.save();ctx.translate(cam*-.7,0);ctx.filter='blur(7px)';ctx.fillStyle='rgba(58,34,18,.88)';
 for(const [x,s] of [[-40,1.0],[1960,1.2],[1500,.7]]){ctx.save();ctx.translate(x,1170);ctx.scale(s,s);ctx.beginPath();ctx.moveTo(-180,0);ctx.quadraticCurveTo(-150,-120,-40,-150);ctx.quadraticCurveTo(70,-170,160,-70);ctx.quadraticCurveTo(200,-20,220,0);ctx.fill();ctx.restore()}
 for(let i=0;i<9;i++){const x=(i*233+60)%1900,hh=150+(i*57)%130,sw=Math.sin(T*.9+i)*10;ctx.beginPath();ctx.moveTo(x-14,1180);ctx.quadraticCurveTo(x+sw,1180-hh*.6,x+sw*2+8,1180-hh);ctx.quadraticCurveTo(x+sw+14,1180-hh*.5,x+16,1180);ctx.fill()}
 ctx.filter='none';ctx.restore()}
function mist(T){const g=ctx.createLinearGradient(0,520,0,760);g.addColorStop(0,'rgba(255,236,200,0)');g.addColorStop(.5,'rgba(255,236,200,.16)');g.addColorStop(1,'rgba(255,236,200,0)');ctx.fillStyle=g;ctx.fillRect(-200,500,W+400,280)}
function grade(){
 if(!window._g1){window._g1=document.createElement('canvas');window._g1.width=W;window._g1.height=H}
 const o=window._g1.getContext('2d');o.setTransform(1,0,0,1,0,0);o.clearRect(0,0,W,H);o.drawImage(c,0,0);
 ctx.save();ctx.setTransform(1,0,0,1,0,0);
 ctx.filter='contrast(1.1) saturate(1.14) brightness(.98)';ctx.drawImage(window._g1,0,0);ctx.filter='none';
 if(!window._g2){window._g2=document.createElement('canvas');window._g2.width=W/4;window._g2.height=H/4}const q=window._g2.getContext('2d');q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,W/4,H/4);q.filter='brightness(1.15) contrast(1.6) blur(5px)';q.drawImage(window._g1,0,0,W/4,H/4);q.filter='none';ctx.globalCompositeOperation='screen';ctx.globalAlpha=.28;ctx.drawImage(window._g2,0,0,W,H);ctx.globalAlpha=1;
 ctx.globalCompositeOperation='multiply';const g=ctx.createRadialGradient(W/2,H/2,H*.38,W/2,H/2,H*.95);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(1,'rgba(150,120,105,1)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 ctx.globalCompositeOperation='source-over';ctx.restore()}
const GCLS={joy:'warm',relief:'warm',love:'warm',hope:'warm',pride:'warm',fear:'cold',grief:'cold',shame:'cold',worry:'cold',weary:'cold',plead:'cold',suspicion:'cold',anger:'hot',shock:'hot',awe:'holy',resolve:'hot'};
const GNAME={joy:'warm',glory:'holy',dread:'cold',wrath:'hot',plague:'hot'};
function moodGrade(sc,t){if(sc.card||sc.grade===0)return;const w={warm:0,cold:0,hot:0,holy:0};
 for(const a of sc.actors||[]){if(a.exit)continue;const E=emoState(a,t);if(E&&E.name&&GCLS[E.name])w[GCLS[E.name]]=Math.max(w[GCLS[E.name]],E.k*.8)}
 if(typeof sc.grade==='string'&&GNAME[sc.grade])w[GNAME[sc.grade]]=Math.max(w[GNAME[sc.grade]],.8);else if(sc.grade&&typeof sc.grade==='object')for(const k in sc.grade)w[k]=sc.grade[k];
 ctx.save();
 if(w.warm>.02){ctx.globalCompositeOperation='soft-light';ctx.fillStyle=`rgba(255,184,100,${.42*w.warm})`;ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='screen';ctx.fillStyle=`rgba(255,214,150,${.05*w.warm})`;ctx.fillRect(0,0,W,H)}
 if(w.cold>.02){ctx.globalCompositeOperation='saturation';ctx.fillStyle=`rgba(128,128,128,${.38*w.cold})`;ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='multiply';ctx.fillStyle=`rgba(168,184,222,${.3*w.cold})`;ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='source-over';vig(.22*w.cold)}
 if(w.hot>.02){ctx.globalCompositeOperation='soft-light';ctx.fillStyle=`rgba(230,72,40,${.45*w.hot})`;ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='source-over';vig(.25*w.hot)}
 if(w.holy>.02){ctx.globalCompositeOperation='screen';const g=ctx.createRadialGradient(W/2,H*.25,40,W/2,H*.25,H*.9);g.addColorStop(0,`rgba(255,244,210,${.3*w.holy})`);g.addColorStop(1,'rgba(255,244,210,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H)}
 ctx.restore()}
const BGL={interior:[[520,250,.7]],chamber:[[520,210,.6],[1400,210,.6]],throne:[[500,690,.5],[1060,690,.5]],prison:[[560,560,.6],[1420,560,.6]],temple:[[330,600,.5],[1590,600,.5]]};
const SUNX={camp:420,field:420,wild:1400,mountain:1500,gate:300,sea:1500,night:1500};
function sceneLights(sc,t){const L=[],o=sc.opt||{},bg=sc.bg==='desert'?'camp':sc.bg;
 if(BGL[bg])for(const l of BGL[bg])L.push({x:l[0],y:l[1],k:l[2]*(.9+.1*Math.sin(t*12+l[0])),kind:'fire'});
 else if(bg!=='cave'){const sx=o.sx!==undefined?o.sx:(SUNX[bg]||420),sy=o.sy!==undefined?o.sy:380;L.push({x:sx,y:sy,k:bg==='night'?.35:1,kind:bg==='night'?'moon':'sun'})}
 for(const p of sc.props||[]){const st=propState(p,t);let k=0;if(p.t==='flame')k=(st.fire||1);else if(p.t==='torch')k=.7;else if(p.t==='pot'||p.t==='altar'||p.t==='pillar')k=st.fire||0;else if(p.t==='bush')k=st.g===undefined?1:st.g;if(k>.05)L.push({x:st.x,y:st.y-90*(st.s||1),k:Math.min(1,k)*(.88+.12*Math.sin(t*13+st.x)),kind:'fire',big:1})}
 if(bg==='cave'&&o.fire)L.push({x:o.firex||960,y:830,k:1,kind:'fire',big:1});
 return L}
function lightFor(L,x){let best=null,bs=0;for(const l of L){const sc=l.k/(1+Math.abs(l.x-x)/(l.kind==='sun'?4000:700));if(sc>bs){bs=sc;best=l}}return best}
function lightGlow(L){ctx.save();for(const l of L){if(l.kind!=='fire'||l.k<.05)continue;const r=(l.big?560:420)*(.9+.1*l.k);ctx.globalCompositeOperation='soft-light';let g=ctx.createRadialGradient(l.x,l.y,10,l.x,l.y,r);g.addColorStop(0,`rgba(255,176,84,${.62*l.k})`);g.addColorStop(1,'rgba(255,150,60,0)');ctx.fillStyle=g;ctx.fillRect(l.x-r,l.y-r,2*r,2*r);ctx.globalCompositeOperation='screen';g=ctx.createRadialGradient(l.x,l.y,5,l.x,l.y,r*.55);g.addColorStop(0,`rgba(255,196,110,${.16*l.k})`);g.addColorStop(1,'rgba(255,170,80,0)');ctx.fillStyle=g;ctx.fillRect(l.x-r,l.y-r,2*r,2*r)}ctx.restore()}
function lightWrap(sc){if(sc.light===0||sc.card)return;const L=sc.light||{};const dir=L.dir===undefined?(sc._ldir||-1):L.dir;ctx.save();ctx.globalCompositeOperation='soft-light';const g=ctx.createLinearGradient(dir<0?0:W,0,dir<0?W:0,H*.6);g.addColorStop(0,L.warm||'rgba(255,196,120,.42)');g.addColorStop(.55,'rgba(128,128,128,0)');g.addColorStop(1,L.cool||'rgba(70,90,150,.34)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.restore()}
function autoFrame(sc,t){const xs=[],ys=[];for(const a of sc.actors||[]){if(a.exit)continue;const s=actorState(a,t,sc);if(s.x<-150||s.x>W+150)continue;xs.push(s.x-120*s.s,s.x+120*s.s);ys.push(s.y-(s.sit?330-108:330)*s.s,s.y)}
 for(const p of sc.props||[]){if(p.t==='label'||p.t==='sun'||p.t==='moon'||p.t==='star')continue;const st=propState(p,t);if((st.a!==undefined&&st.a<.3)||st.s<.06||st.x<-250||st.x>W+250)continue;const hw=({wagon:190,donkey:150,camel:170,cow:130,sheep:90,trough:130,altar:110,bed:210,blanket:0,throne:0,boat:190,basket:70,menorah:90,torch:20,river:0,pillar:60,hoop:30})[p.t];const w=(hw===undefined?70:hw)*st.s;if(!w)continue;xs.push(st.x-w,st.x+w);ys.push(st.y-110*st.s,st.y)}
 if(!xs.length)return null;const x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);const fr=sc.frame===true?{}:sc.frame;const mx=fr.mx||150,my=fr.my||150;
 const z=clamp(Math.min(W/(x1-x0+2*mx),(H-330)/(y1-y0+my)),fr.zmin||1,fr.zmax||1.45);return {z,cx:(x0+x1)/2-W/2,cy:((y0+y1)/2)-(H/2-70)}}

/* ===== 2026-12-02 camera director: sc.dir = [{t,z,who,dy,ax,ay,g,x,y}] glide between shots, tracking actors ===== */
function dirState(sc,sh,tt,base){
 let z=sh.z===undefined?1:sh.z,cx,cy;const LIFT=sc.lift===undefined?70:sc.lift;
 if(sh.who){const a=(sc.actors||[]).find(q=>q.char===sh.who);if(a){const s=actorState(a,tt,sc);const fx=s.x,fy=s.y-(sh.dy===undefined?300:sh.dy)*s.s;cx=fx-(sh.ax||0)*W/z-W/2;cy=fy-(sh.ay||0)*H/z-H/2-LIFT;return {z,cx,cy}}}
 if(sh.x!==undefined){cx=sh.x-W/2;cy=(sh.y===undefined?H/2:sh.y)-H/2-LIFT;return {z,cx,cy}}
 return {z:base.z,cx:base.cx,cy:base.cy}}
function dirCam(sc,tl,t,base){
 const D=sc.dir;let i=-1;for(let k=0;k<D.length;k++)if(tl>=D[k].t)i=k;
 if(i<0)return Object.assign({focus:null},base);
 const sh=D[i],pv=i>0?D[i-1]:null;
 const T=dirState(sc,sh,tl,base),P=pv?dirState(sc,pv,tl,base):base;
 const g=sh.g||.9,u=clamp((tl-sh.t)/g,0,1),e=u*u*(3-2*u);
 const lz=Math.exp(Math.log(P.z)*(1-e)+Math.log(T.z)*e);
 const creep=1+(sh.creep===undefined?.04:sh.creep)*clamp((tl-sh.t)/3.2,0,1);
 return {z:lz*creep,cx:P.cx+(T.cx-P.cx)*e,cy:P.cy+(T.cy-P.cy)*e,focus:(e>.02&&sh.who)?sh.who:(pv&&pv.who&&e<=.98?pv.who:null)}}
function drawScene(sc,t){
 const tl=t-(sc.toff||0);let cz=sc.cam?KF(sc.cam.z||1,tl,1):1+.05*Math.min(1,tl/Math.max(1,sc.dur)),cx=KF(sc.cam&&sc.cam.x||0,tl,1),cy=KF(sc.cam&&sc.cam.y||0,tl,1);
 if(sc.frame&&!sc.cam){const f=autoFrame(sc,t);if(f){const k=ease(clamp(tl/.9,0,1));cz=lerp(1,f.z,k)*(1+.03*Math.min(1,tl/Math.max(1,sc.dur)));cx=f.cx*k*.9;cy=clamp(f.cy,-120,120)*k}}

 let FOC=null;if(sc.dir&&sc.dir.length){const r=dirCam(sc,tl,t,{z:cz,cx:cx,cy:cy});cz=r.z;cx=r.cx+Math.sin(t*.7)*5;cy=r.cy+Math.cos(t*.55)*3.5;FOC=r.focus}
 const pz=sc.hard?1+.11*Math.pow(Math.max(0,1-tl/.17),2):1;const sk=sc.shake?KF(sc.shake,t,1):0;
 ctx.save();ctx.translate(sk*Math.sin(t*83),sk*.8*Math.cos(t*71));ctx.translate(W/2,H/2);ctx.scale(cz*pz,cz*pz);ctx.translate(-W/2-cx,-H/2-cy-(sc.lift===undefined?70:sc.lift));
 window.PZ={z:cz*pz,cx:W/2+cx,cy:H/2+cy+(sc.lift===undefined?70:sc.lift)};const LGS=sceneLights(sc,t);{const sn=LGS.find(l=>l.kind==='sun'||l.kind==='moon');sc._ldir=sn?(sn.x<960?-1:1):-1}
 bgFamily(sc.bg==='desert'?'camp':sc.bg,t,cx+((sc.cam&&sc.cam.x)?0:(sc.drift===undefined?70:sc.drift)*(clamp(tl/Math.max(1,sc.dur),0,1)-.5)),sc.opt||{});
 if(sc.rays)rays(t,sc.rays,.03);
 {const bl=(sc.blur===undefined?5:sc.blur)+(cz>1.3?(cz-1.3)*4:0);if(bl>0){if(!window._oc){window._oc=document.createElement('canvas');window._oc.width=W;window._oc.height=H}const o=window._oc.getContext('2d');o.setTransform(1,0,0,1,0,0);o.clearRect(0,0,W,H);o.drawImage(c,0,0);ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.filter='blur('+(bl*cz).toFixed(1)+'px)';ctx.drawImage(window._oc,-30,-30,W+60,H+60);ctx.filter='none';ctx.restore()}}
 if(!sc.nomist)mist(t);
 const items=[];window.VIS={cz:cz*pz,props:[],actors:[],card:false,react:(FOC&&cz>1.12)?FOC:(sc.react||null)};const SPX=(x,y)=>[W/2+cz*pz*(x-W/2-cx),H/2+cz*pz*(y-H/2-cy-(sc.lift===undefined?70:sc.lift))];const OKR=(sx,sy,lim)=>sx>40&&sx<W-40&&sy>50&&sy<(lim||930);
 const LBL=[];for(const p of (sc.props||[])){const st=propState(p,t);if(p.t==='label'){const vo={t:'label',s:st.s,sx:st.x,sy:st.y,lw:String(p.text).length*56*st.s,lh:92*st.s,la:(st.a===undefined?1:st.a),ok:st.s>.06&&(st.a===undefined||st.a>.3)};window.VIS.props.push(vo);LBL.push([p,st,vo]);continue}{const q=SPX(st.x,st.y);window.VIS.props.push({t:p.t,s:st.s,wy:st.y,sx:q[0],sy:q[1],ok:st.s>.06&&OKR(q[0],q[1])})}items.push({y:st.y+(p.dy||0),f:()=>drawProp(p,st,t)})}
 const pf=[];
 const POLE=[];
 for(const a of sc.actors||[]){const s=actorState(a,t,sc);{const lt=lightFor(LGS,s.x);if(lt&&!(s.sit>.5)){const dx=s.x-lt.x,sg=dx>=0?1:-1;s.shd=sg*Math.max(lt.kind==='fire'?.3:.35,Math.min(1,Math.abs(dx)/(lt.kind==='fire'?400:300)));s.shl=lt.kind==='fire'?.85:(lt.kind==='moon'?.8:1)}if(s.lp)POLE.push(s)}const fbv=(FOC&&cz>1.4&&a.char!==FOC)?Math.min(4,(cz-1.4)*5):0;{const q=SPX(s.x,s.y),hq=SPX(s.x,s.y-300*s.s);const arm=s.armN&&s.aw>0.3?s.armN:null;window.VIS.actors.push({char:a.char,exit:!!a.exit,s:s.s,wy:s.y,rot:s.rot||0,cz:cz*pz,bx0:(Math.abs(s.rot||0)>.8?Math.min(q[0],q[0]+(s.face>=0?1:-1)*Math.sign(s.rot)*340*s.s*cz*pz)-40:q[0]-90*s.s*cz*pz),bx1:(Math.abs(s.rot||0)>.8?Math.max(q[0],q[0]+(s.face>=0?1:-1)*Math.sign(s.rot)*340*s.s*cz*pz)+40:q[0]+90*s.s*cz*pz),by0:(Math.abs(s.rot||0)>.8?q[1]-110*s.s*cz*pz:q[1]-500*s.s*cz*pz),by1:q[1]+10,sit:s.sit||0,hold:HOLDAT(a.hold,t),br:s.br,ew:s.ew,armY:arm?arm[1]:null,armX:arm?arm[0]:null,smile:s.smile,sq:s.sq,cry:s.cry,bow:s.bow,sx:q[0],sy:q[1],hx0:q[0]-85*s.s*cz*pz,hx1:q[0]+85*s.s*cz*pz,hy0:q[1]-(490-108*(s.sit||0))*s.s*cz*pz,hy1:q[1]-100*s.s*cz*pz,ok:s.s>.06&&OKR(q[0],hq[1]+60,900)})}items.push({y:s.y,f:()=>{const M=ctx;let O=null;if(fbv>.3){if(!window._ab){window._ab=document.createElement('canvas');window._ab.width=W;window._ab.height=H}O=window._ab.getContext('2d');O.setTransform(1,0,0,1,0,0);O.globalAlpha=1;O.filter='none';O.clearRect(0,0,W,H);O.setTransform(M.getTransform());ctx=O}ctx.save();if(a.carry)s.carry=a.carry;{const hv=HOLDAT(a.hold,t);if(hv)s.hold=hv}const sy=a.sy?KF(a.sy,t,1):1;if(sy!==1){ctx.save();ctx.translate(s.x,s.y);ctx.scale(1/Math.sqrt(sy),sy);ctx.translate(-s.x,-s.y);person(a.costume?Object.assign({},CAST[a.char],a.costume):CAST[a.char],s);ctx.restore()}else person(a.costume?Object.assign({},CAST[a.char],a.costume):CAST[a.char],s);ctx.restore();if(O){ctx=M;M.save();M.setTransform(1,0,0,1,0,0);M.filter='blur('+fbv.toFixed(1)+'px)';M.drawImage(window._ab,0,0);M.filter='none';M.restore()}}});
  if(s.run>.35){const step=.19;for(let u=Math.floor(Math.max(0,t-.8)/step)*step;u<=t;u+=step){const r=clamp((Math.abs(KF(a.x,u+.04)-KF(a.x,u-.04))/.08/KF(a.s,u)-260)/260,0,1);if(r>.35)pf.push({t:u,x:KF(a.x,u)-KF(a.s,u)*20*Math.sign(KF(a.face,u)||1),y:KF(a.y,u)+6,d:Math.sign(KF(a.face,u)||1)})}}}
 POLE.sort((p,q)=>p.x-q.x);for(let i=0;i+1<POLE.length;i+=2){const A=POLE[i],B=POLE[i+1];items.push({y:Math.max(A.y,B.y)+1,f:()=>poleP(A.lp[0],A.lp[1],B.lp[0],B.lp[1],t)})}
 items.sort((p,q)=>p.y-q.y);for(const it of items)it.f();
 puffs(pf,t);lightGlow(LGS);
 if(sc.bg==='desert'||sc.bg==='camp'){fgDesert(t,cx);if(!sc.nofg)fgSil(t,cx)}
 for(const b of sc.beams||[]){const a=KF(b.a,t,0);if(a>.01)beamP(KF(b.x,t,0),KF(b.y0,t,0),KF(b.y1,t,0),KF(b.w,t,0),a,t)}
 ctx.restore();for(const [p,st,vo] of LBL){const lw=vo.lw,lh=vo.lh;for(const a of window.VIS.actors){if(a.exit||a.sit===undefined)continue;const ox=Math.min(st.x+lw/2,a.hx1)-Math.max(st.x-lw/2,a.hx0),oy=Math.min(st.y+lh/2,a.hy1)-Math.max(st.y-lh/2,a.hy0);if(ox>0&&oy>0){const ny=a.hy0-lh/2-14;if(ny>=lh/2+16)st.y=ny;else{st.y=Math.min(H-300,a.hy1+lh/2+6);if(st.y-lh/2<a.hy1-60){st.s*=.8;st.y=a.hy1+lh*.4+6}}vo.sy=st.y}}drawProp(p,st,t)}dust(t,sc.dust||45,.5);lightWrap(sc);vig(sc.vig||.5);moodGrade(sc,t);
 if(sc.tint){ctx.fillStyle=sc.tint;ctx.fillRect(0,0,W,H)}
 if(sc.flash){const f=KF(sc.flash,t,1);if(f>0){ctx.fillStyle=`rgba(255,250,225,${f})`;ctx.fillRect(0,0,W,H)}}
}
function render(T){
 ctx.clearRect(0,0,W,H);const sc=DAY.scenes.find(s=>T>=s.t0&&T<s.t0+s.dur)||DAY.scenes[DAY.scenes.length-1];const t=T-sc.t0+(sc.toff||0);
 if(sc.card){window.VIS={card:true,props:[],actors:[]};drawCard(sc,t)}else drawScene(sc,t);
 if(!sc.card)grade();
 for(const s of DAY.scenes){const J=s.t0;if(J>0&&!s.hard&&!(s.card&&s.card.nofade)){const d=Math.abs(T-J);if(d<.3){ctx.fillStyle=`rgba(10,4,0,${(1-d/.3)*.9})`;ctx.fillRect(0,0,W,H)}}}
 if(!(sc.card&&sc.card.kind==='subscribe')){const ng=ctx.createLinearGradient(0,H-260,0,H);ng.addColorStop(0,'rgba(0,0,0,0)');ng.addColorStop(1,'rgba(10,4,0,.55)');ctx.fillStyle=ng;ctx.fillRect(0,H-260,W,260);caps(sc.n0+(T-sc.t0))}
}
window.ENG.cardInfo=function(T){const sc=DAY.scenes.find(s=>T>=s.t0&&T<s.t0+s.dur);if(!sc||!sc.card)return null;const C=sc.card;let bot=0,maxw=0;const meas=(l,f)=>{ctx.font=f;maxw=Math.max(maxw,ctx.measureText(l).width)};
 if(C.kind==='verse'){const L=wrap(C.text,1480,'italic 64px '+SERIF);L.forEach(l=>meas(l,'italic 64px '+SERIF));bot=480-L.length*45+L.length*92+60}
 else if(C.kind==='point'){const L=C.head.split('\n').flatMap(h=>wrap(h,1500,'bold 92px '+SERIF));L.forEach(l=>meas(l,'bold 92px '+SERIF));const y0=480-L.length*60;bot=y0+L.length*118;if(C.sub){const S=wrap(C.sub,1400,'52px '+SANS);S.forEach(l=>meas(l,'52px '+SANS));bot=y0+L.length*118+70+(S.length-1)*62+30}}
 else if(C.kind==='preview'){const L=wrap(C.sub,1400,'50px '+SANS);L.forEach(l=>meas(l,'50px '+SANS));bot=700+(L.length-1)*66+30}
 else if(C.kind==='title'){bot=720;meas(C.day,'bold 250px '+SERIF);meas(C.sub||'','bold 44px '+SANS)}
 else bot=800;return {kind:C.kind,bot,maxw}};
