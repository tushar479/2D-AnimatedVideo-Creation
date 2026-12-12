/* ===== engine4_cinema.js  (2026-12-05) =====
   Additive "make it look like a movie" layer. Loaded AFTER engine3_night.js. Only wraps functions, never edits earlier files.
   Scene-level keys (all optional, all ignored when absent so old days render exactly as before):
     sc.roll   : degrees (or keyframes) of camera dutch tilt, |roll|<=3 recommended
     sc.sil    : 1  -> actors drawn as dark silhouettes (use with a bright sky / fire behind them)
     sc.sym    : [{k:'dove'|'cross'|'lamp'|'crown', t0,t1, x,y, s, dim}]  symbolic image over the scene (screen space)
     sc.weather: 'rain'|'dust'|'wind'  (+ sc.wa intensity 0..1)
     sc.opt.life: ['birds','bats','crowd','caravan','flock','none']  living background (auto-picked for some outdoor scenes)
   Actor-level keys:
     a.prof  : 'elder'|'child'|'warrior'|'king'|'humble'|'proud'|'frail'|'woman' or {bow,tilt,sway,bounce,slow}
     a.kneel : keyframes 0..1 (kneeling squash + lean)
     a.link  : new kinds besides hug/hold/handoff/push/carry:  shield, support, lift, comfort, runhand
   Automatic (no keys): firelight/moonlight colour on actors, embers rising from every fire, listener nods. */
(function(){
const _person=person,_act=act,_links=applyLinks,_draw=drawScene,_fam=bgFamily,_lights=sceneLights;
const CIN=window.CIN={v:'4.0',lights:[],sc:null,sil:0,night:false,T:0};
const hexRe=/^#[0-9a-f]{6}$/i;
const WARM=[255,170,92],MOON=[150,176,236],SILC=[17,15,30];
function tintHex(h,rgb,k,flat){const n=parseInt(h.slice(1),16);let r=n>>16,g=(n>>8)&255,b=n&255;
 if(flat){r=rgb[0];g=rgb[1];b=rgb[2]}else{r=r*(1-k)+r*rgb[0]/255*k*1.12+k*10;g=g*(1-k)+g*rgb[1]/255*k*1.05;b=b*(1-k)+b*rgb[2]/255*k*.95}
 const f=v=>clamp(Math.round(v),0,255);return '#'+((1<<24)|(f(r)<<16)|(f(g)<<8)|f(b)).toString(16).slice(1)}
function tintCost(o,rgb,k,flat){const q={};for(const key in o){const v=o[key];q[key]=(typeof v==='string'&&hexRe.test(v))?tintHex(v,rgb,k,flat):v}return q}
person=function(o,p){
 if(CIN.sil){const M=ctx;if(!window._sb){window._sb=document.createElement('canvas');window._sb.width=W;window._sb.height=H}
  const O=window._sb.getContext('2d');O.setTransform(1,0,0,1,0,0);O.globalCompositeOperation='source-over';O.globalAlpha=1;O.filter='none';O.clearRect(0,0,W,H);O.setTransform(M.getTransform());ctx=O;
  try{_person(o,p)}finally{ctx=M}
  O.save();O.setTransform(1,0,0,1,0,0);O.globalCompositeOperation='source-in';O.fillStyle='rgb(17,15,30)';O.fillRect(0,0,W,H);O.restore();
  M.save();M.setTransform(1,0,0,1,0,0);M.drawImage(window._sb,0,0);M.restore();return}
 const lt=CIN.lights.length?lightFor(CIN.lights,p.x):null;
 if(lt&&!(p.sit>.5&&0)){
  if(lt.kind==='fire'){const d=Math.abs(lt.x-p.x),k=clamp(lt.k*(1-d/950),0,1)*.45;if(k>.03)o=tintCost(o,WARM,k)}
  else if(lt.kind==='moon'&&CIN.night)o=tintCost(o,MOON,.38)}
 if(p.kn>.02){ctx.save();ctx.translate(p.x,p.y);ctx.scale(1,1-.17*p.kn);ctx.translate(-p.x,-p.y);_person(o,p);ctx.restore();return}
 return _person(o,p)};
/* ---- acting profiles ---- */
const PROF={elder:{bow:.06,tilt:.02,sway:.5,slow:1},child:{bounce:1,tilt:.035},warrior:{bow:-.03,tilt:-.01,still:1},king:{bow:-.04,tilt:-.012,still:1},
 humble:{bow:.07,tilt:.045},proud:{bow:-.032,tilt:-.01},frail:{bow:.1,tilt:.045,sway:.8,slow:1},woman:{tilt:.028,sway:.3}};
function profOf(a){let p=a.prof;if(p===undefined){const c=CAST[a.char]||{};if(c.age&&c.fem)p='frail';else if(c.age)p='elder';else if(c.fem)p='woman';else if(c.kid||c.child)p='child'}
 return typeof p==='string'?(PROF[p]||null):(p||null)}
act=function(R,a,t,sc){R=_act(R,a,t,sc);if(sc.noact)return R;const P=profOf(a),seed=a.seed||0;
 if(P){R.bow=(R.bow||0)+(P.bow||0);R.tilt=(R.tilt||0)+(P.tilt||0)+(P.sway||0)*.018*Math.sin(t*(P.slow?.6:1.1)+seed*3);
  if(P.bounce)R.breath+=Math.abs(Math.sin(t*5.5+seed))*3.2;if(P.still)R.breath*=.55}
 const n=sc.n0+t;let sp=null;for(const b of sc.actors||[]){if(b===a||b.exit||!b.talk)continue;for(const [u,v] of b.talk)if(n>=u&&n<=v)sp=b}
 let me=false;if(a.talk)for(const [u,v] of a.talk)if(n>=u&&n<=v)me=true;
 if(me)R.bow=(R.bow||0)+Math.max(0,Math.sin(t*5.3+seed*2))*.014;                       /* speaker: small emphasis nods */
 else if(sp){const ph=((t*.37+seed*.173)%1);const nod=Math.exp(-Math.pow((ph-.5)*9,2));R.bow=(R.bow||0)+nod*.024;R.tilt=(R.tilt||0)+nod*.012}  /* listener: slow nods */
 R.kn=a.kneel!==undefined?KF(a.kneel,t,1):0;if(R.kn>.02)R.bow=(R.bow||0)+.26*R.kn;
 return R};
/* ---- new interaction moves (arm targets are in the partner's frame, same convention as LNK.hug) ---- */
const EXT=window.CIN.EXT={
 shield:{base:'hug',D:92,N:[-10,-176],F:[-24,-150],hp:'flat',bow:.16,tilt:.06},      /* shielding a child / covering someone */
 support:{base:'hug',D:96,N:[-38,-112],F:[-30,-84],hp:'grasp',bow:.05,tilt:.05},      /* arm round the back, holding someone up */
 lift:{base:'hug',D:98,N:[-22,-70],F:[-22,-40],hp:'grasp',bow:.13,tilt:.03},          /* helping someone up from the ground */
 comfort:{base:'hug',D:118,N:[8,-130],F:[-104,-82],hp:'flat',bow:.04,tilt:.05},       /* hand on the shoulder */
 runhand:{base:'hold',D:176,hp:'grasp'}};                                              /* running / walking hand in hand */
applyLinks=function(R,a,t,sc){
 if(!a.link)return _links(R,a,t,sc);
 const std=[],ext=[];for(const L of a.link)(EXT[L[2]]?ext:std).push(L);
 if(!ext.length)return _links(R,a,t,sc);
 if(std.length)_links(R,Object.assign({},a,{link:std}),t,sc);
 for(const L of ext){const K=EXT[L[2]],bs=K.base,sv=LNK[bs];LNK[bs]=Object.assign({},sv,K);
  try{_links(R,Object.assign({},a,{link:[[L[0],L[1],bs,L[3]]]}),t,sc)}finally{LNK[bs]=sv}}};
/* ---- lights hook (so person() knows the lights of the scene being drawn) ---- */
sceneLights=function(sc,t){const L=_lights(sc,t);CIN.lights=L;CIN.night=!!(sc.opt&&sc.opt.sky==='night');return L};
/* ---- living backgrounds ---- */
const OUTDOOR={camp:1,desert:1,field:1,wild:1,mountain:1,gate:1,sea:1,night:1};
const hs=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
function lifeList(sc,o,kind){if(o.life)return o.life==='none'?[]:o.life;if(!OUTDOOR[kind]||sc.weather)return [];
 const h=hs((sc.t0||0)*.37+1);const night=o.sky==='night';if(night)return h<.45?['bats']:[];return h<.4?['birds']:[]}
function birds(T,n,col){ctx.save();ctx.strokeStyle=col;ctx.lineWidth=3;ctx.lineCap='round';for(let i=0;i<n;i++){const sp=40+hs(i*3.1)*40,x=((hs(i)*W*1.3+T*sp+i*140)%(W+400))-200,y=110+hs(i*7.7)*220+Math.sin(T*.6+i)*26,fl=Math.sin(T*(7+hs(i)*3)+i*2)*10,s=.9+hs(i*5)*.7;
 ctx.beginPath();ctx.moveTo(x-14*s,y-fl*s*.6);ctx.quadraticCurveTo(x-6*s,y-7*s+fl*s*.4,x,y);ctx.quadraticCurveTo(x+6*s,y-7*s+fl*s*.4,x+14*s,y-fl*s*.6);ctx.stroke()}ctx.restore()}
function bats(T,n){ctx.save();ctx.fillStyle='rgba(8,6,16,.9)';for(let i=0;i<n;i++){const x=((hs(i)*W+T*(110+hs(i*3)*60)*(i%2?1:-1)+3000)%(W+300))-150,y=200+hs(i*9)*260+Math.sin(T*2.3+i*4)*50,fl=Math.sin(T*22+i)*9;
 ctx.beginPath();ctx.moveTo(x,y);ctx.quadraticCurveTo(x-14,y-8-fl,x-26,y+2);ctx.quadraticCurveTo(x-14,y-1,x-6,y+6);ctx.lineTo(x+6,y+6);ctx.quadraticCurveTo(x+14,y-1,x+26,y+2);ctx.quadraticCurveTo(x+14,y-8-fl,x,y);ctx.fill()}ctx.restore()}
function crowdFar(T,col,o){const hz=o.crowdY||700;ctx.save();ctx.fillStyle=col;for(let i=0;i<20;i++){const x=((hs(i*2.2)*W*1.2+T*(9+hs(i)*6)*(o.crowdDir||1))%(W+200))-100,b=Math.abs(Math.sin(T*3.1+i*1.7))*2.5,k=.9+hs(i*3)*.35,y=hz+hs(i*5)*34,h=46*k;
 ctx.beginPath();ctx.ellipse(x,y-h-b,6.5*k,7.5*k,0,0,7);ctx.fill();ctx.beginPath();ctx.moveTo(x-12*k,y-b);ctx.quadraticCurveTo(x-10*k,y-h*.7-b,x-5*k,y-h+7*k-b);ctx.lineTo(x+5*k,y-h+7*k-b);ctx.quadraticCurveTo(x+10*k,y-h*.7-b,x+12*k,y-b);ctx.closePath();ctx.fill()}ctx.restore()}
function caravanFar(T,col,o){if(typeof camel!=='function')return;const hz=o.crowdY||668;ctx.save();ctx.globalAlpha=.72;for(let i=0;i<5;i++){const x=((i*170+T*10)%(W+500))-250;camel(x,hz+i%2*8,.2,1,T*3+i,0,.5,0,0)}ctx.restore()}
function flockFar(T,o){if(typeof sheep!=='function')return;const hz=o.crowdY||700;ctx.save();ctx.globalAlpha=.8;for(let i=0;i<9;i++){const x=((hs(i)*W+T*5)%(W+200))-100,y=hz+hs(i*4)*40;sheep(x,y,.24,T,i)}ctx.restore()}
function embers(T,L){ctx.save();ctx.globalCompositeOperation='screen';for(const l of L){if(l.kind!=='fire'||l.k<.2)continue;const n=l.big?16:8;for(let i=0;i<n;i++){const u=((T*.45+hs(i*3.3+l.x)*1)%1),x=l.x+Math.sin(u*6+i*2)*30*u+(hs(i+l.x)-.5)*40,y=l.y+40-u*320*(.6+hs(i)*.6);ctx.fillStyle=`rgba(255,${150+u*90|0},60,${(1-u)*.9*l.k})`;ell(x,y,2.6*(1-u)+.6,2.6*(1-u)+.6)}}ctx.restore()}
bgFamily=function(kind,T,cam,o){_fam(kind,T,cam,o);const sc=CIN.sc;if(!sc||sc.card)return;
 const night=o.sky==='night',lf=lifeList(sc,o,kind==='desert'?'camp':kind);
 if(lf.includes('birds')&&!night)birds(T,5,'rgba(70,48,30,.75)');if(lf.includes('bats'))bats(T,6);
 if(lf.includes('crowd'))crowdFar(T,night?'rgba(14,10,26,.85)':'rgba(88,62,44,.55)',o);if(lf.includes('caravan'))caravanFar(T,'',o);if(lf.includes('flock'))flockFar(T,o);
 if(!o.noembers)embers(T,CIN.lights)};
/* ---- symbols, weather, roll, silhouette ---- */
function symDove(x,y,s,T){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const fl=Math.sin(T*6)*.5;ctx.fillStyle='#fffdf4';ctx.strokeStyle='rgba(120,110,90,.6)';ctx.lineWidth=2.5;
 for(const sg of [-1,1]){ctx.save();ctx.scale(sg,1);ctx.rotate(-.35-fl*.5);ctx.beginPath();ctx.moveTo(8,-6);ctx.quadraticCurveTo(70,-110,150,-70);ctx.quadraticCurveTo(110,-60,100,-30);ctx.quadraticCurveTo(70,-20,8,6);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore()}
 ctx.beginPath();ctx.ellipse(0,6,38,22,0,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.ellipse(30,-16,15,13,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#e8a040';ctx.beginPath();ctx.moveTo(42,-17);ctx.lineTo(58,-13);ctx.lineTo(42,-10);ctx.fill();ctx.fillStyle='#2a2018';ell(33,-19,2.4,2.4);
 ctx.beginPath();ctx.moveTo(-34,10);ctx.lineTo(-86,34);ctx.lineTo(-70,6);ctx.closePath();ctx.fillStyle='#fffdf4';ctx.fill();ctx.stroke();ctx.restore()}
function symCross(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#4a3020';ctx.strokeStyle='rgba(20,10,6,.9)';ctx.lineWidth=5;ctx.beginPath();ctx.rect(-22,-240,44,480);ctx.fill();ctx.stroke();ctx.beginPath();ctx.rect(-130,-150,260,42);ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(255,230,160,.18)';ctx.lineWidth=3;for(let i=0;i<6;i++){ctx.beginPath();ctx.moveTo(-14+i*5,-230);ctx.lineTo(-14+i*5+3,230);ctx.stroke()}ctx.restore()}
function symLamp(x,y,s,T){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#b8782e';ctx.strokeStyle='rgba(30,14,6,.9)';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-70,10);ctx.quadraticCurveTo(-80,60,-10,70);ctx.quadraticCurveTo(60,68,86,26);ctx.quadraticCurveTo(100,10,126,-6);ctx.quadraticCurveTo(100,0,70,-10);ctx.quadraticCurveTo(20,-30,-70,10);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();flame(x-70*s,y-4*s,.85*s,T,1)}
function symCrown(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle='#4a3a1c';ctx.lineWidth=14;ctx.lineCap='round';ctx.beginPath();ctx.ellipse(0,0,120,34,0,0,7);ctx.stroke();ctx.strokeStyle='#6b5428';ctx.lineWidth=7;ctx.beginPath();ctx.ellipse(0,0,120,34,0,0,7);ctx.stroke();ctx.strokeStyle='#2a2010';ctx.lineWidth=5;for(let i=0;i<18;i++){const a=i/18*6.283,px=Math.cos(a)*120,py=Math.sin(a)*34,d=i%2?-1:1;ctx.beginPath();ctx.moveTo(px,py);ctx.lineTo(px+Math.cos(a)*30*d*.5+8*d,py-34-(i%3)*10);ctx.stroke()}ctx.restore()}
function drawSym(sc,tl,T){for(const S of sc.sym||[]){const u=tl-S.t0,d=S.t1-S.t0;if(u<-.01||u>d)continue;const a=Math.min(ease(u/.55),ease((d-u)/.55)),s=(S.s||1)*(1+.04*u/Math.max(.5,d));
 ctx.save();const dim=S.dim===undefined?.38:S.dim;ctx.fillStyle=`rgba(6,6,18,${dim*a})`;ctx.fillRect(0,0,W,H);
 const gl=ctx.createRadialGradient(S.x,S.y,10,S.x,S.y,420*s);gl.addColorStop(0,`rgba(255,240,190,${.5*a})`);gl.addColorStop(1,'rgba(255,230,160,0)');ctx.globalCompositeOperation='screen';ctx.fillStyle=gl;ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='source-over';ctx.globalAlpha=a;
 const y=S.y-u*10;if(S.k==='dove')symDove(S.x,y,s,T);else if(S.k==='cross')symCross(S.x,y,s);else if(S.k==='lamp')symLamp(S.x,y,s,T);else if(S.k==='crown')symCrown(S.x,y,s);ctx.restore()}}
function drawWeather(sc,tl,T){const k=sc.weather;if(!k)return;const a=sc.wa===undefined?.8:KF(sc.wa,tl,1);if(a<=.01)return;ctx.save();
 if(k==='rain'){ctx.fillStyle=`rgba(24,34,70,${.22*a})`;ctx.fillRect(0,0,W,H);ctx.strokeStyle=`rgba(200,220,255,${.5*a})`;ctx.lineWidth=2;ctx.lineCap='round';const R=rng(5);for(let i=0;i<220;i++){const sp=1500+R()*900,x0=R()*W*1.3,ph=R(),y=((T*sp+ph*H*2)%(H+160))-80,x=x0-y*.22;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x-7,y+34);ctx.stroke()}}
 else if(k==='dust'||k==='wind'){ctx.fillStyle=`rgba(214,170,110,${(k==='dust'?.28:.08)*a})`;ctx.fillRect(0,0,W,H);ctx.strokeStyle=`rgba(236,206,150,${.5*a})`;ctx.lineWidth=2.5;ctx.lineCap='round';const R=rng(9),n=k==='dust'?160:60;for(let i=0;i<n;i++){const sp=700+R()*900,y0=R()*H,x=((T*sp+R()*W*2)%(W+400))-200,y=y0+Math.sin(T*2+i)*12;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+60+R()*60,y-6);ctx.stroke()}}
 ctx.restore()}
drawScene=function(sc,t){
 CIN.sc=sc;const tl=t-(sc.toff||0);CIN.sil=sc.sil?1:0;
 const roll=sc.roll?KF(sc.roll,tl,1):0;
 if(Math.abs(roll)>1e-3){ctx.save();ctx.translate(W/2,H/2);ctx.rotate(roll*Math.PI/180);const k=1+Math.abs(roll)*.034;ctx.scale(k,k);ctx.translate(-W/2,-H/2)}
 try{_draw(sc,t)}finally{CIN.sil=0;if(Math.abs(roll)>1e-3)ctx.restore()}
 if(sc.sym)drawSym(sc,tl,t);drawWeather(sc,tl,t)};
})();
