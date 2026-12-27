/* ===== engine22_actions2.js (2026-12-26): body, objects, close contact.  a.do kinds (t0 = scene-local s, dur s, opts):
 BODY   sitdown / standup {}                 sit down (legs fold) / stand back up; persists
        lie {dir:'back'|'front',sleep:1} / fall {dir} / getup   lie down or sleep (eyes shut, zzz) / drop to the ground / get up via a kneel
        stumble                              lurch, flail, recover
        flee                                 run-in-place pose: lean, look back, pumping arms (also move a.x fast)
        crawl / jump {h} / climb             hands-and-knees crawl / crouch-and-leap / hand-over-hand climb
 OBJECT pickup {item} / putdown {item}       bend, take (hold appears mid-way) / bend, leave it on the ground
        handover {who,item}                  both reach, the item passes from giver to receiver mid-way
        shouldercarry {item:'sack'}          heavy sack on the shoulder
        drag {} push {} pull {}              rope drag / hands-on push / pull
        dig / plant / reap                   spade (dirt flies) / seed + sprout / sickle sweeps, stalks fall
        knock {n}                            fist taps at head height, head turns to listen   opencurtain   both hands part a curtain/door
 CONTACT armaround / hug / kiss {part:'forehead'|'cheek'|'hand'} / layhands / whisper / liftup {who}   (the pair closes to touching distance)
        turnaway / refuse                    turns the body and face away, arms folded; refuse adds a stop palm + head shake
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const hs=x=>{const q=Math.sin(x*91.7+13.3)*43758.5453;return q-Math.floor(q)};
const val=(v,t,d)=>v===undefined?d:KF(v,t,0);
const K22=new Set(['sitdown','standup','lie','fall','getup','stumble','flee','crawl','jump','climb','pickup','putdown','handover','shouldercarry','drag','push','pull','dig','plant','reap','knock','opencurtain','armaround','hug','kiss','layhands','whisper','liftup','turnaway','refuse']);
const CT={armaround:120,hug:112,kiss:128,liftup:250,layhands:310,whisper:138,handover:260};
const find=(sc,who)=>(sc.actors||[]).find(z=>z.id===who||z.char===who);
const win=(tt,d,a,b)=>Math.min(sm((tt+a)/a),sm((d+b-tt)/b));
const lerp2=(A,B,k)=>[A[0]+(B[0]-A[0])*k,A[1]+(B[1]-A[1])*k];
function Gt(q,t,part){const qs=val(q.s,t,1),qx=val(q.x,t,0),qy=val(q.y,t,0),qf=Math.sign(val(q.face,t,1)||1);
 const P={head:[0,405],forehead:[34,425],cheek:[48,395],ear:[44,402],shoulder:[26,345],shoulderFar:[-30,345],back:[-30,300],back2:[-30,262],chest:[40,300],hand:[88,176],feet:[52,14],top:[8,452]}[part]||[0,300];
 return{x:qx+qf*qs*P[0],y:qy-P[1]*qs,qs,qf,qx,qy}}
function lvl(a,t,on,off,base){let L=base||0;const E=(a.do||[]).filter(D=>on.includes(D[1])||off.includes(D[1])).sort((p,q)=>p[0]-q[0]);let act=null;
 for(const D of E){if(t<D[0])break;const tg=on.includes(D[1])?1:0,d=Math.max(.2,D[2]||1),u=sm((t-D[0])/d);if(u<1)act={D,u,tg};L=L+(tg-L)*u;if(u<1)break}
 return [L,act]}
const ITEMS=['jar','bowl','bread','cup','fig','scroll','baby','sack','knife','spade','sickle','torch','pen','shofar','harp','wheat','rod','crook'];
function heldNow(a,t,sc){let h=a.__h0||null;const ev=[];
 for(const D of a.do||[]){const o=D[3]||{};if(D[1]==='pickup')ev.push([D[0]+(D[2]||1)*.5,o.item||'jar']);if(D[1]==='putdown')ev.push([D[0]+(D[2]||1)*.5,null]);if(D[1]==='handover')ev.push([D[0]+(D[2]||1)*.5,null]);
  if(D[1]==='shouldercarry')ev.push([D[0],o.item||'sack']);if(D[1]==='dig')ev.push([D[0],'spade']);if(D[1]==='reap')ev.push([D[0],'sickle'])}
 for(const q of sc.actors||[]){if(q===a)continue;for(const D of q.do||[])if(D[1]==='handover'){const o=D[3]||{};if(o.who===a.id||o.who===a.char)ev.push([D[0]+(D[2]||1)*.5,o.item||q.hold||'jar'])}}
 ev.sort((p,q)=>p[0]-q[0]);for(const e of ev)if(t>=e[0])h=e[1];return h}
const _a=act;
act=function(R,a,t,sc){
 if(sc.noact||a.back)return _a(R,a,t,sc);
 if(a.__h0===undefined)a.__h0=(typeof a.hold==='string')?a.hold:null;
 const mine=(a.do||[]).filter(D=>K22.has(D[1]));
 // incoming contact (the other person's hug / lift / etc. acts on me)
 const inc=[];for(const q of sc.actors||[]){if(q===a)continue;for(const D of q.do||[]){if(!K22.has(D[1]))continue;const o=D[3]||{};if(o.who&&(o.who===a.id||o.who===a.char))inc.push([q,D])}}
 const sitL=lvl(a,t,['sitdown'],['standup'],typeof a.sit==='number'?a.sit:0),lieL=lvl(a,t,['lie','fall'],['getup'],0);
 let a2=a,Dl=null;
 if(mine.length||inc.length){Dl=(a.do||[]).filter(D=>!K22.has(D[1]));a2=Object.create(a);a2.do=Dl}
 let appr=0;const px=val(a.x,t,0);
 const addT=(t0,d,pt,hand)=>Dl.push([t0,'touch',d,{px:pt.x,py:pt.y,hand}]);
 for(const D of mine){const [t0,k,d0]=D,d=d0||1,o=D[3]||{},tt=t-t0;if(tt<-.8||tt>d+.9)continue;const q=o.who?find(sc,o.who):null;
  if(q&&CT[k]){const w=win(tt,d,.7,.5),dx=val(q.x,t,0)-px,so=(k==='kiss'&&o.part==='hand'?215:CT[k])*val(a.s,t,1),sh=cl(Math.abs(dx)-so,0,300)*w;appr+=Math.sign(dx)*sh}
  if(!q)continue;
  if(k==='armaround')addT(t0,d,Gt(q,t,'shoulderFar'),'N');
  else if(k==='hug'){addT(t0,d,Gt(q,t,'back'),'N');addT(t0,d,Gt(q,t,'back2'),'F')}
  else if(k==='layhands'){const g=Gt(q,t,'top');addT(t0,d,{x:g.x-14*g.qs,y:g.y},'N');addT(t0,d,{x:g.x+10*g.qs,y:g.y+4*g.qs},'F')}
  else if(k==='kiss'){const g=Gt(q,t,o.part==='hand'?'hand':o.part==='cheek'?'cheek':'forehead');if(o.part==='hand')addT(t0,d,{x:g.x,y:g.y},'N')}
  else if(k==='liftup'){const g=Gt(q,t,'hand');addT(t0,d,{x:g.x,y:g.y-30*g.qs},'N')}
  else if(k==='handover'){const g=Gt(q,t,'chest');addT(t0,d,{x:g.x,y:g.y+30*g.qs},'N');addT(t0,d,{x:g.x,y:g.y+40*g.qs},'F')}
 }
 for(const [q,D] of inc){const [t0,k,d0]=D,d=d0||1,tt=t-t0;if(D[3].who&&k==='hug'&&tt>-.5&&tt<d+.5){const g=Gt(q,t,'back');addT(t0+.15,d,g,'N');addT(t0+.15,d,Gt(q,t,'back2'),'F')}}
 const R0=R;
 if(appr)R.x+=appr;
 R=_a(R,a2,t,sc);
 const fs=R.face>=0?1:-1,s=R.s||1,E22={};R.__e22=E22;
 const arms=(N,F,w,hp)=>{const pN=R.armN||[60,-30],pF=R.armF||[50,-30];R.armN=lerp2(pN,N,cl(w,0,1));R.armF=lerp2(pF,F||N,cl(w,0,1));R.aw=Math.max(R.aw||0,w);R.noRelax=true;if(hp){R.hpN=R.hpF=hp;R.hpW=Math.max(R.hpW||0,w)}};
 // ---- levels: sit, lie ----
 if(sitL[1]||sitL[0]>0||(a.do||[]).some(D=>D[1]==='sitdown'||D[1]==='standup')){R.sit=sitL[0];if(sitL[1])R.bow=(R.bow||0)+.1*Math.sin(Math.PI*sitL[1].u)}
 if(lieL[0]>0||lieL[1]){const o=(((a.do||[]).filter(D=>D[1]==='lie'||D[1]==='fall').sort((p,q)=>q[0]-p[0]).find(D=>t>=D[0])||[,,,{}])[3])||{},front=(o.dir||(((a.do||[]).find(D=>D[1]==='fall'&&t>=D[0]))?'front':'back'))==='front';
  const L=lieL[0],bounce=lieL[1]&&lieL[1].tg===1?Math.sin(Math.min(1,lieL[1].u*1.2)*Math.PI)*.07:0;
  R.rot=(R.rot||0)+(front?1.5:-1.5)*L+(front?1:-1)*bounce;R.y-=(front?30:44)*L*s;R.kn=Math.max(R.kn||0,L*.15);
  if(lieL[1]&&lieL[1].tg===0){R.kn=Math.max(R.kn||0,.6*Math.sin(Math.PI*lieL[1].u))}
  if(o.sleep&&L>.8){R.blink=1;R.breath=Math.sin(t*1.5)*4;E22.zzz=L;R.noRelax=true}
  if(lieL[1]&&lieL[1].tg===1&&lieL[1].u<.7&&lieL[1].D[1]==='fall')arms([96,-200],[84,-190],1-lieL[1].u,'open')}
 const inK=(k)=>mine.filter(D=>D[1]===k);
 for(const D of mine){const [t0,k,d0]=D,d=d0||1,o=D[3]||{},tt=t-t0;if(tt<-.4||tt>d+.5)continue;const w=win(tt,d,.3,.3),u=cl(tt/d,0,1);
  switch(k){
  case 'stumble':{const f=Math.sin(Math.PI*u);R.bow=(R.bow||0)+.2*f;R.tilt=(R.tilt||0)+.1*Math.sin(u*9)*(1-u);R.ws=(R.ws||0)+Math.sin(tt*22)*2*(1-u);arms([120*f+40,-180*f-20],[-70*f+30,-150*f-30],f,'open');R.kn=Math.max(R.kn||0,.18*f);break}
  case 'flee':{R.amp=Math.max(R.amp||0,.95*w);R.run=Math.max(R.run||0,1*w);R.phase=(R.phase||0)+t*13;R.bow=(R.bow||0)+.14*w;R.look=(R.look||0)-.9*w;
   const sw=Math.sin(t*13);arms([62+sw*54,-96+sw*22],[62-sw*54,-96-sw*22],w,'fist');R.noRelax=true;break}
  case 'crawl':{R.rot=(R.rot||0)+1.36*w;R.y-=50*s*w;R.kn=Math.max(R.kn||0,.1*w);const sw=Math.sin(t*4.5);arms([96+sw*18,-40+Math.max(0,sw)*30],[90-sw*18,-40+Math.max(0,-sw)*30],w,'flat');break}
  case 'jump':{const h=(o.h||150)*s,cr=sm(tt/.25)*(1-sm((tt-.25)/.1)),air=tt>.25&&tt<d-.25?Math.sin(Math.PI*(tt-.25)/(d-.5)):0,land=tt>d-.25?sm((tt-(d-.25))/.12)*(1-sm((tt-(d-.1))/.2)):0;
   R.kn=Math.max(R.kn||0,.3*cr+.25*land);R.bow=(R.bow||0)+.1*(cr+land);R.y-=h*air;arms([112,-236],[100,-238],Math.max(air,cr*.5),'open');if(air>0)R.amp=Math.max(R.amp||0,0);break}
  case 'climb':{const sw=Math.sin(t*3.2);R.amp=Math.max(R.amp||0,.45*w);R.phase=(R.phase||0)+t*4;arms([46,-262+sw*20],[38,-262-sw*20],w,'grasp');R.bow=(R.bow||0)-.04*w;R.noRelax=true;break}
  case 'pickup':case 'putdown':{const f=Math.sin(Math.PI*u),item=o.item||'jar';R.bow=(R.bow||0)+.42*f;R.kn=Math.max(R.kn||0,.4*f);arms([86,-18],[56,-30],f,'open');
   if(k==='putdown'&&u>.5)E22.gnd={item:o.item||a.__h0||'jar',x:80};break}
  case 'handover':{const f=win(tt,d,.4,.4);arms([100,-96],[94,-90],f,'cup');R.bow=(R.bow||0)+.05*f;break}
  case 'shouldercarry':{arms([30,-172],[20,-70],1,'grasp');R.bow=(R.bow||0)+.06;R.kn=Math.max(R.kn||0,.06);break}
  case 'drag':{const f=sm(tt/.3);R.bow=(R.bow||0)+.26*f;R.kn=Math.max(R.kn||0,.12*f);arms([-34,-70],[-20,-60],f,'grasp');R.ws=(R.ws||0)+Math.sin(t*7)*.8*f;E22.rope=f;break}
  case 'push':case 'pull':{const sg=k==='push'?1:-1,f=sm(tt/.3)*(1-sm((tt-d)/.3));R.bow=(R.bow||0)+.2*sg*f;R.kn=Math.max(R.kn||0,.14*f);arms([112,-112+Math.sin(t*5)*5*sg],[104,-120],f,'flat');R.ws=(R.ws||0)+Math.sin(t*6)*1.2*f;E22.crate=f*(o.item==='none'?0:1);break}
  case 'dig':{const c=Math.sin(t*4.6),dn=Math.max(0,c);R.bow=(R.bow||0)+(.18+.22*dn)*w;R.kn=Math.max(R.kn||0,.2*dn*w);arms([84+dn*24,-92+dn*70],[62+dn*20,-80+dn*60],w,'grasp');E22.dirt=dn*w;break}
  case 'plant':{R.bow=(R.bow||0)+.5*w;R.kn=Math.max(R.kn||0,.55*w);arms([96,-14],[56,-24],w,'pinch');E22.seed=tt;break}
  case 'reap':{const c=Math.sin(t*4),f=Math.max(0,c);R.bow=(R.bow||0)+.3*w;arms([70+f*70,-70+(1-f)*-40],[40,-70],w,'grasp');E22.reap=tt;break}
  case 'knock':{const n=o.n||3,pl=Math.max(0,Math.sin(Math.min(tt,n*.4)*Math.PI/.4));R.tilt=(R.tilt||0)+.05*w;arms([96+pl*14,-134],[40,-60],w,'fist');R.look=(R.look||0)+.5*w;if(tt<n*.4&&pl>.9)E22.knock=1;break}
  case 'opencurtain':{const f=sm((tt-.2)/.6),g=win(tt,d,.3,.3);E22.curtain=f;arms([40+60*f,-190],[30-10*f,-190+0],g,'flat');R.look=(R.look||0)+.2*g;break}
  case 'armaround':{const q=o.who&&find(sc,o.who);const w2=win(tt,d,.5,.5);R.tilt=(R.tilt||0)+.03*w2;R.bow=(R.bow||0)+.03*w2;break}
  case 'hug':{const w2=win(tt,d,.6,.5);R.tilt=(R.tilt||0)+.07*w2;R.bow=(R.bow||0)+.05*w2;break}
  case 'kiss':{const w2=win(tt,d,.5,.4),hand=o.part==='hand';R.bow=(R.bow||0)+(hand?.5:.2)*w2;R.tilt=(R.tilt||0)+.08*w2;if(hand)R.kn=Math.max(R.kn||0,.5*w2);break}
  case 'layhands':{const w2=win(tt,d,.6,.5);R.bow=(R.bow||0)+.04*w2;R.look=(R.look||0)+.2*w2;E22.glow=w2;break}
  case 'liftup':{const w2=win(tt,d,.5,.5);R.bow=(R.bow||0)+.16*w2;arms([100,-100],[60,-50],w2,'open');break}
  case 'whisper':{const w2=win(tt,d,.5,.4);R.bow=(R.bow||0)+.09*w2;R.tilt=(R.tilt||0)+.1*w2;arms([46,-204],[40,-60],w2,'cup');break}
  case 'turnaway':case 'refuse':{const w2=win(tt,d,.5,.5);R.face=R.face*(1-(k==='turnaway'?2:1.3)*sm(w2));R.turn=(R.turn||0)-.8*w2;R.look=(R.look||0)-.9*w2;R.tilt=(R.tilt||0)+.05*w2;
   if(k==='turnaway')arms([38,-112],[30,-106],w2,'fist');else{arms([108,-170],[34,-100],w2,'flat');R.look=(R.look||0)+.5*Math.sin(tt*12)*w2}break}
  }}
 // ---- reactions of the person being touched ----
 for(const [q,D] of inc){const [t0,k,d0]=D,d=d0||1,o=D[3]||{},tt=t-t0;if(tt<-.4||tt>d+.9)continue;const w=win(tt,d,.6,.5);
  if(k==='layhands'){R.kn=Math.max(R.kn||0,.55*w);R.bow=(R.bow||0)+.16*w;R.tilt=(R.tilt||0)-.03*w;E22.glow=Math.max(E22.glow||0,w)}
  else if(k==='kiss'){const dx=val(q.x,t,0)-val(a.x,t,0);R.tilt=(R.tilt||0)-.05*w;R.bow=(R.bow||0)+(o.part==='hand'?0:.08)*w;if(o.part==='hand')arms([96,-112],[40,-50],w,'flat')}
  else if(k==='hug'){R.tilt=(R.tilt||0)-.07*w;R.bow=(R.bow||0)+.05*w}
  else if(k==='armaround'){R.tilt=(R.tilt||0)-.04*w;R.bow=(R.bow||0)+.03*w}
  else if(k==='whisper'){R.tilt=(R.tilt||0)-.1*w;R.look=(R.look||0)+.4*w}
  else if(k==='liftup'){const r=sm((tt-.15)/Math.max(.3,d-.2));R.kn=(R.kn||0)*(1-r);R.rot=(R.rot||0)*(1-r);R.bow=(R.bow||0)*(1-.6*r);if(tt>-.2)arms([96,-104],[50,-60],w,'open')}
  else if(k==='handover'&&tt>-.2){arms([100,-92],[94,-86],w,'cup');R.bow=(R.bow||0)+.04*w}
 }
 // ---- hold items ----
 const h=heldNow(a,t,sc);if(h!==(a.hold||null)||mine.some(D=>D[1]==='putdown'||D[1]==='pickup'||D[1]==='handover')||(inc.some(([q,D])=>D[1]==='handover'))){R.hold=h||undefined;a.hold=h||null;if(h)R.noRelax=true}
 // ground items after putdown (last putdown wins until a later pickup)
 {let g=null;for(const D of (a.do||[]).slice().sort((p,q)=>p[0]-q[0])){const mid=D[0]+(D[2]||1)*.5;if(t<mid)continue;if(D[1]==='putdown')g={item:(D[3]||{}).item||a.__h0||'jar',x:80};if(D[1]==='pickup')g=null}if(g)E22.gnd=g}
 if(R.rot&&Math.abs(R.rot)>.4)E22.lying=1;
 R.__e22=E22;window.__E22=E22;return R};
window.ENG22={v:'22.0',kinds:[...K22]};
})();
