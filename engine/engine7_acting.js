/* ===== engine7_acting.js (2026-12-11): real two-shots / over-the-shoulder, listening reactions, richer crowds, new characters. Loaded after engine6. =====
 Scene key  sc.shot = {type:'ots', fg:'moses', bg:'aaron', side:'L'|'R'}   fg = back of head + shoulder, blurred, darker, bottom corner; bg = faces camera
            sc.shot = {type:'two', a:'moses', b:'aaron', cx:960, gap:420}  two people facing each other, chest-up framing
 Actor key  a.live: 0..2 listening-reaction intensity (default 1; 0 = off).  Automatic for every non-walking actor.
 Cast       xa0..xa59 deterministic extras (kid: i%6==5, fem: i%5 in 1,3, elder: i%9==4);  amalekite, amalekite2, amalekiteChief, canaanite, canaanite2, egVizier, egPriest, midianite */
(function(){
const _as=actorState,_person=person,_head=head,_act=act,_draw=drawScene;
/* ---------- cast ---------- */
const SK=['#f0c49a','#e3ae80','#d9a070','#c98d5c','#b87a4c','#9a6238'],ROBE=['#b85a4a','#5a8aa8','#6a7a5a','#c49a62','#8a4a3a','#7a5a8a','#d8bf86','#4f7a6a','#a8683a','#6a86b8','#c07a5a','#7a8a4a','#9a5a6a','#d4a85a'],HR=['#1f140c','#2a1c12','#3a2418','#4a2f1e','#1a1410'],VEIL=['#f0e6d2','#d8c8b0','#c8a868','#e8d0a8','#b8c8d0','#d8a860'];
const pk=(arr,i,m)=>arr[Math.floor(hsh(i*m+.37)*arr.length)];
const dk=(h,k)=>{const n=parseInt(h.slice(1),16);const f=v=>Math.max(0,Math.min(255,Math.round(v*k)));return '#'+((1<<24)|(f(n>>16)<<16)|(f((n>>8)&255)<<8)|f(n&255)).toString(16).slice(1)};
for(let i=0;i<60;i++){const kid=i%6===5,fem=[1,3].includes(i%5),old=i%9===4,robe=pk(ROBE,i,3.1),hair=old?'#d4d0c8':pk(HR,i,5.3);
 const c={skin:pk(SK,i,7.7),robe,robe2:dk(robe,.74),hair,brow:hair,belt:pk(['#e0b050','#6a4a28','#8a6a3a','#c8a050'],i,9.9)};
 if(fem){c.fem=1;c.veil=pk(VEIL,i,2.2);c.veil2=dk(c.veil,.8);if(i%2)c.shawl=pk(ROBE,i,4.4)}else{c.short=1;if(old){c.beard='long';c.beardC=hair;c.age=1;c.stoop=.06;c.staff=1}else if(hsh(i*1.9)<.5){c.beard='short';c.beardC=hair}if(hsh(i*8.1)<.25)c.turban=pk(['#e0d0a8','#b8503a','#4a6a9a','#c8b070'],i,6.6)}
 if(kid){Object.assign(c,{w:.82,h:.74,head:1.34});delete c.beard;delete c.age;delete c.staff;delete c.stoop;delete c.turban}
 if(old&&fem){c.age=1;c.stoop=.08;c.hair='#d4d0c8'}
 CAST['xa'+i]=c}
Object.assign(CAST,{
 amalekite:{skin:'#a8703e',robe:'#3a2e2a',robe2:'#2a201c',hair:'#120c08',beard:'short',beardC:'#120c08',turban:'#7a2a24',cloak:'#5a2a22',cloak2:'#3e1c18',brow:'#0e0a06',belt:'#1e1410',short:1},
 amalekite2:{skin:'#b07a48',robe:'#5a4a38',robe2:'#3e3226',hair:'#1a100a',beard:'short',beardC:'#1a100a',helmet:1,cloak:'#3a3a3a',cloak2:'#262626',brow:'#120c08',belt:'#2a1e14'},
 amalekiteChief:{skin:'#9a6238',robe:'#2a2226',robe2:'#1a1418',hair:'#0e0a08',beard:'long',beardC:'#0e0a08',turban:'#1e1e2a',crown:0,sash:'#8a2a24',sash2:'#661e1a',cloak:'#7a2a24',cloak2:'#541c18',brow:'#0a0806',belt:'#c8a050',w:1.12,h:1.02},
 canaanite:{skin:'#c98d5c',robe:'#4a6aa0',robe2:'#34507e',hair:'#1f140c',beard:'short',beardC:'#1f140c',turban:'#e8e0c8',brow:'#1f140c',belt:'#d8b040',short:1},
 canaanite2:{skin:'#d19868',robe:'#a0503a',robe2:'#7a3a28',hair:'#2a1c12',short:1,beard:'short',beardC:'#2a1c12',brow:'#2a1c12',belt:'#d8b040',cloak:'#c8a050',cloak2:'#a08038'},
 midianite:{skin:'#c98d5c',robe:'#c07a3a',robe2:'#8e5426',hair:'#20140c',beard:'short',beardC:'#20140c',turban:'#4a8c96',brow:'#20140c',belt:'#e0b050',short:1},
 egVizier:{skin:'#c98d5c',robe:'#f4eedc',robe2:'#d8d0b4',hair:'#14100c',short:1,brow:'#14100c',sash:'#2e78c8',sash2:'#d8b030',cloak:'#d8b030',cloak2:'#b0901c',belt:'#d8b030',crown:1},
 egPriest:{skin:'#bf8458',robe:'#f6f2e4',robe2:'#dcd4bc',hair:'#14100c',short:1,brow:'#14100c',sash:'#d8b030',sash2:'#b0901c',belt:'#d8b030',cloak:'#c8a030',cloak2:'#a08020'}});
/* ---------- back view (head seen from behind) ---------- */
let BACK=null;
actorState=function(a,t,sc){const R=_as(a,t,sc);if(a.back)R.back=1;return R};
let _bk=null,_bs=null,_bm=null;
person=function(o,p){if(!p.back)return _person(o,p);
 if(!_bk){_bk=document.createElement('canvas');_bk.width=W;_bk.height=H;_bs=document.createElement('canvas');_bs.width=W>>2;_bs.height=H>>2;_bm=document.createElement('canvas');_bm.width=W>>1;_bm.height=H>>1}
 const M=ctx,O=_bk.getContext('2d');O.setTransform(1,0,0,1,0,0);O.globalCompositeOperation='source-over';O.globalAlpha=1;O.clearRect(0,0,W,H);O.setTransform(M.getTransform());ctx=O;BACK=o;
 try{_person(o,p)}finally{ctx=M;BACK=null}
 O.setTransform(1,0,0,1,0,0);O.globalCompositeOperation='source-atop';O.fillStyle='rgba(10,8,20,.36)';O.fillRect(0,0,W,H);O.globalCompositeOperation='source-over';
 const S=_bs.getContext('2d');S.clearRect(0,0,_bs.width,_bs.height);S.imageSmoothingEnabled=true;S.drawImage(_bk,0,0,_bs.width,_bs.height);
 const Q=_bm.getContext('2d');Q.clearRect(0,0,_bm.width,_bm.height);Q.imageSmoothingEnabled=true;Q.imageSmoothingQuality='high';Q.drawImage(_bs,0,0,_bm.width,_bm.height);
 M.save();M.setTransform(1,0,0,1,0,0);M.imageSmoothingEnabled=true;M.imageSmoothingQuality='high';M.drawImage(_bm,0,0,W,H);M.restore()};
head=function(o,h){_head(o,h);if(!BACK)return;
 const base=BACK.turban||BACK.cloth||BACK.veil||BACK.hair||'#2a1c12';ctx.save();ctx.lineJoin='round';ctx.fillStyle=BACK.robe||'#7a6a5a';ctx.strokeStyle=OUT;ctx.lineWidth=3;
 ctx.beginPath();ctx.moveTo(-36,40);ctx.lineTo(-44,118);ctx.lineTo(44,118);ctx.lineTo(36,40);ctx.closePath();ctx.fill();ctx.stroke();
 ctx.fillStyle=BACK.skin;ctx.beginPath();ctx.ellipse(-52,6,10,15,0,0,7);ctx.ellipse(52,6,10,15,0,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle=base;ctx.beginPath();ctx.ellipse(0,-2,55,61,0,0,7);ctx.fill();ctx.stroke();
 ctx.fillStyle='rgba(255,255,255,.14)';ctx.beginPath();ctx.ellipse(-16,-24,26,16,-.4,0,7);ctx.fill();
 if(BACK.turban||BACK.helmet){ctx.strokeStyle='rgba(0,0,0,.28)';ctx.lineWidth=3;for(let k=-1;k<=1;k++){ctx.beginPath();ctx.moveTo(-50,k*18);ctx.quadraticCurveTo(0,k*18+16,50,k*18);ctx.stroke()}}
 ctx.restore()};
/* ---------- listening reactions ---------- */
const POS={joy:1,hope:1,relief:1,awe:1,love:1},NEG={fear:1,grief:1,worry:1,shame:1,anger:1,plead:1,weary:1,shock:1};
act=function(R,a,t,sc){R=_act(R,a,t,sc);if(sc.noact||sc.noreact||a.noreact||a.back)return R;const lv=a.live===undefined?1:a.live;if(!lv||R.amp>.3)return R;
 const n=sc.n0+t,seed=a.seed||0;let me=false;if(a.talk)for(const [u,v] of a.talk)if(n>=u&&n<=v)me=true;if(me)return R;
 let sp=null;for(const b of sc.actors||[]){if(b===a||b.exit||!b.talk)continue;for(const [u,v] of b.talk)if(n>=u&&n<=v)sp=b}
 const L=2.4+2.2*hsh(seed*3.1+.5),ph=t/L+hsh(seed*1.7)*3,idx=Math.floor(ph),p=ph-idx,u=Math.min(1,Math.max(0,(p-.08)/.55)),bump=Math.sin(Math.PI*u),k=Math.floor(hsh(seed*7.3+idx*3.17)*7);
 const fl=R.face>=0?1:-1;let near=null,nd=1e9;for(const b of sc.actors||[]){if(b===a||b.exit)continue;const d=Math.abs(KF(b.x,t)-R.x);if(d<nd){nd=d;near=b}}
 const tgt=sp||near,dir=tgt?(Math.sign(KF(tgt.x,t)-R.x)*fl||1):(hsh(idx*1.3+seed)<.5?1:-1);
 let em=null;if(sp){const SE=emoState(sp,t-.3);em=SE&&SE.k>.2?SE.name:null}
 const pos=em&&POS[em],neg=em&&NEG[em],q=lv*(sp?1:.7);
 if(k===0||k===1){R.bow=(R.bow||0)+(.03*(k?Math.abs(Math.sin(u*Math.PI*2)):bump))*q*(neg?.6:1)}                 /* nod / double nod */
 else if(k===2){R.tilt=(R.tilt||0)+.05*bump*q*dir*.0+.05*bump*q;R.bry=(R.bry||0)+.35*bump*q}                       /* curious head tilt + brow raise */
 else if(k===3){R.look+=.6*dir*bump*q*(sp?-1:1)*.5;R.turn=(R.turn||0)+.1*bump*q}                                   /* glance off and back */
 else if(k===4){R.ly=(R.ly||0)-.35*bump*q;R.bow=(R.bow||0)+.015*bump*q}                                            /* thoughtful look down */
 if(pos&&bump>.2&&Math.abs(R.smile||0)<.5)R.smile=(R.smile||0)+.5*bump*q;                                          /* shares the good news */
 if(neg&&bump>.2){R.br=(R.br||0)+.5*bump*q;R.bow=(R.bow||0)+.02*bump*q}                                            /* feels the bad news */
 return R};

/* ---------- helping someone up: link:[[t0,t1,'raise','partnerChar','up'|'down']]  ('up' = the helper, 'down' = the one being helped; give the helped one kneel:[[0,1],[3,1],[4.5,0]]) ---------- */
const _act7=act;
act=function(R,a,t,sc){R=_act7(R,a,t,sc);const L=(a.link||[]).find(l=>l[2]==='raise'&&t>=l[0]-.4&&t<=l[1]+.4);if(!L)return R;
 const b=(sc.actors||[]).find(q=>q.char===L[3]&&q!==a);if(!b)return R;const w=Math.min(ease((t-L[0]+.4)/.4),ease((L[1]+.4-t)/.4));if(w<=0)return R;
 const bx=KF(b.x,t),dir=Math.sign(bx-R.x)||1,kn=b.kneel!==undefined?KF(b.kneel,t,1):0,me=KF(a.kneel,t,1)||0,D=218*R.s,dist=Math.abs(bx-R.x);
 R.face=R.face+(dir-R.face)*w;R.x+=dir*(dist-D)*.5*w;
 const up=L[4]!=='down';R.armN=up?[122,-96-14*kn]:[116,-118+26*(1-me)];R.armF=up?[104,-88-14*kn]:[98,-108+26*(1-me)];
 R.aw=Math.max(R.aw||0,w);R.noRelax=true;R.faceok=true;R.hpN='grasp';R.hpF='grasp';R.hpW=w;
 if(up){R.bow=(R.bow||0)+(.05+.2*kn)*w}else{R.bow=(R.bow||0)+.06*w;R.ly=(R.ly||0)+.25*w*me}
 return R};
/* ---------- shot framing ---------- */
drawScene=function(sc,t){const S=sc.shot;if(!S)return _draw(sc,t);
 const by=c=>(sc.actors||[]).findIndex(a=>a.char===c);let acts=sc.actors.slice();const ia=by(S.fg||S.a),ib=by(S.bg||S.b);if(ia<0||ib<0)return _draw(sc,t);
 const A=Object.assign({},acts[ia]),B=Object.assign({},acts[ib]);
 if(S.type==='ots'){const L=S.side!=='R';A.back=1;A.x=L?150:1770;A.y=1190;A.s=1.75;A.face=L?.4:-.4;A.sit=0;A.link=undefined;A.talk=undefined;
  B.x=L?1180:740;B.y=980;B.s=1.12;B.face=L?-.8:.8}
 else{const cx=S.cx||960,g=(S.gap||420)/2;A.x=cx-g;B.x=cx+g;A.y=B.y=1030;A.s=B.s=1.25;A.face=.82;B.face=-.82}
 acts[ia]=A;acts[ib]=B;return _draw(Object.assign({},sc,{actors:acts}),t)};
window.ENG7={v:'7.0'};
})();
/* ---- camera polish (opt-in: sc.polish=1). Densifies sc.cam keyframes with smootherstep so pushes/pans ease in and out instead of moving at constant speed. ---- */
(function(){const _ds=drawScene;const sm=u=>u*u*u*(u*(u*6-15)+10);
 function dens(k){if(!Array.isArray(k)||k.length<2||typeof k[0]!=='object'||k.__d)return k;const o=[];for(let i=0;i<k.length-1;i++){const a=k[i],b=k[i+1];o.push(a);if(b[0]-a[0]>.4)for(let j=1;j<8;j++){const u=j/8;o.push([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*sm(u)])}}o.push(k[k.length-1]);o.__d=1;return o}
 drawScene=function(sc,t,...r){if(sc&&sc.polish&&sc.cam&&!sc._pol){sc._pol=1;for(const c of ['x','y','z'])if(sc.cam[c])sc.cam[c]=dens(sc.cam[c])}return _ds.call(this,sc,t,...r)};
 window.ENG7=Object.assign(window.ENG7||{},{v:'7.1',polish:1})})();
/* ---- label safe area (always on): labels are screen-space; keep the whole text inside a 70px margin ---- */
(function(){const _dp=drawProp;drawProp=function(p,st,t){if(p&&p.t==='label'&&p.text&&st){const hw=String(p.text).length*56*st.s/2+70,hh=46*st.s+60;const x=Math.max(hw,Math.min(W-hw,st.x)),y=Math.max(hh,Math.min(H-hh,st.y));if(x!==st.x||y!==st.y)st=Object.assign({},st,{x,y})}return _dp.call(this,p,st,t)}})();
/* ---- camera guard (opt-in: sc.guard=1, scenes with sc.cam): shrink zoom / shift so every live actor's head and feet stay inside the frame ---- */
(function(){const _ds=drawScene;
 drawScene=function(sc,t,...r){if(!(sc&&sc.guard&&sc.cam&&!sc.dir))return _ds.call(this,sc,t,...r);
  const tl=t-(sc.toff||0),lift=sc.lift===undefined?70:sc.lift;let z=KF(sc.cam.z||1,tl,1),cx=KF(sc.cam.x||0,tl,1),cy=KF(sc.cam.y||0,tl,1);
  const pts=[];for(const a of sc.actors||[]){if(a.exit||a.back)continue;const s=actorState(a,t,sc);if(s.x<-150||s.x>W+150)continue;pts.push([s.x,s.y-(s.sit?222:330)*s.s,120*s.s],[s.x,s.y,120*s.s])}
  if(pts.length){const M=70,sx=(x,z,cx)=>W/2+z*(x-W/2-cx),sy=(y,z,cy)=>H/2+z*(y-H/2-cy-lift);
   for(let it=0;it<8;it++){let bad=0;for(const [x,y,hw] of pts){const X=sx(x,z,cx),Y=sy(y,z,cy);if(X-hw*z<M||X+hw*z>W-M||Y<M*.6||Y>H-M*.6)bad=1}
    if(!bad)break;
    // first try shifting to centre the group, then zoom out
    const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);cx=(Math.min(...xs)+Math.max(...xs))/2-W/2;cy=Math.min(Math.max((Math.min(...ys)+Math.max(...pts.map(p=>p[1])))/2-H/2-lift,-120),0);z=Math.max(1,z*.93)}}
  const old=sc.cam;sc.cam={z:[[0,z]],x:[[0,cx]],y:[[0,cy]]};try{return _ds.call(this,sc,t,...r)}finally{sc.cam=old}};
 window.ENG7=Object.assign(window.ENG7||{},{v:'7.2',guard:1,labelsafe:1})})();
