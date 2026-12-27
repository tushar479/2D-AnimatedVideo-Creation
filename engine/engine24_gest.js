/* ===== engine24_gest.js (2026-12-27): more gestures, feelings, emotion blends.
 GEST  clap wipetears scratchhead handtoear shadeeyes armsfolded facepalm dismiss beatbreast handforehead wipebrow stretch holdbelly salute pointself shush smackfist
 MOODS/EMO  guilt jealousy embarrassed bored confused longing contempt despair numb amused anxious excited disbelief defiant
 BLEND  emo:[[t,'joy+grief',k]]  -> any 2-3 emotions joined with '+' play at once (smiling through tears = 'joy+grief')
 ===== */
Object.assign(GEST,{
 clap:{hN:'flat',hF:'flat',N:[84,-126],F:[60,-122],gN:-1,gF:-1,bow:.02,osc:t=>[Math.abs(Math.sin(t*7))*20,0],oscF:t=>[-Math.abs(Math.sin(t*7))*20,0]},
 wipetears:{hN:'flat',N:[48,-200],gN:-1,bow:.1,tilt:.06,faceok:1,osc:t=>[Math.sin(t*6)*6,Math.sin(t*6)*3]},
 scratchhead:{hN:'claw',N:[22,-284],gN:1,bow:.02,tilt:.12,faceok:1,osc:t=>[Math.sin(t*10)*14,Math.sin(t*10)*7]},
 handtoear:{hN:'cup',N:[58,-216],gN:-1,tilt:.14,faceok:1},
 shadeeyes:{hN:'flat',N:[44,-250],gN:-1,tilt:-.05,bow:-.02,faceok:1},
 armsfolded:{hN:'grasp',hF:'grasp',N:[-22,-100],F:[34,-94],gN:.5,gF:.5,bow:.0,tilt:-.04},
 facepalm:{hN:'flat',N:[40,-214],gN:-1,bow:.14,tilt:.1,faceok:1},
 dismiss:{hN:'flat',N:[168,-112],gN:-1,bow:-.02,tilt:-.05,osc:t=>[Math.sin(t*8)*22,Math.abs(Math.sin(t*8))*-8]},
 beatbreast:{hN:'fist',N:[50,-124],gN:1.5,bow:.08,tilt:.06,osc:t=>[-Math.abs(Math.sin(t*6))*12,0]},
 handforehead:{hN:'flat',N:[34,-246],gN:-1,bow:.1,tilt:-.1,faceok:1},
 wipebrow:{hN:'flat',N:[42,-252],gN:-1,bow:.06,faceok:1,osc:t=>[Math.sin(t*5)*22,0]},
 stretch:{hN:'open',hF:'open',N:[118,-292],F:[-86,-292],gN:-1,gF:-1,bow:-.1,tilt:-.14,faceok:1},
 holdbelly:{hN:'flat',hF:'flat',N:[56,-62],F:[40,-64],gN:-1,gF:-1,bow:.13},
 salute:{hN:'flat',N:[50,-250],gN:-1,bow:-.05,tilt:-.03,faceok:1},
 pointself:{hN:'point',N:[58,-122],gN:2,bow:.03,tilt:.05},
 shush:{hN:'point',N:[44,-194],gN:2,bow:.02,faceok:1},
 smackfist:{hN:'fist',hF:'flat',N:[72,-102],F:[64,-100],gN:1.5,gF:-1,bow:.06,osc:t=>[-Math.abs(Math.sin(t*5))*14,0]}
});
{const _ag=applyGest;applyGest=function(R,a,t){_ag(R,a,t);const L=a.gest;if(!L)return;let best=null,bw=0;for(const g of L){const w=gestW(g,t);if(w>bw){bw=w;best=g}}
 if(!best||bw<=0)return;const G=GEST[best[1]];if(!G||!G.oscF||!R.armF)return;const u=t-best[0],o=G.osc?G.osc(u):[0,0],of=G.oscF(u);
 R.armF=[R.armF[0]+(of[0]-o[0])*Math.min(1,bw),R.armF[1]+(of[1]-o[1])*Math.min(1,bw)]}}
Object.assign(MOODS,{
 guilt:{br:1.1,bry:-.2,ew:.85,sm:-.6},jealousy:{br:-.6,bry:0,ew:.85,sm:-.5,ba:.8},embarrassed:{br:.8,bry:.2,ew:.9,sm:.4},bored:{br:0,bry:-.5,ew:.65,sm:-.2},
 confused:{br:.9,bry:.4,ew:1.05,sm:-.3,ba:.9},longing:{br:1,bry:.3,ew:.95,sm:-.1},contempt:{br:-.4,bry:-.2,ew:.8,sm:.3,ba:1},despair:{br:1.6,bry:-.3,ew:.7,sm:-1.4},
 numb:{br:0,bry:-.4,ew:.78,sm:-.2},amused:{br:-.1,bry:.3,ew:1,sm:.8},anxious:{br:1.2,bry:.6,ew:1.25,sm:-.6},excited:{br:0,bry:.8,ew:1.3,sm:1,m:'B'},
 disbelief:{br:.5,bry:.9,ew:1.3,sm:-.1,ba:.6},defiant:{br:-1,bry:-.2,ew:.9,sm:.1}});
Object.assign(EMO,{
 guilt:{mood:'guilt',bow:.14,tilt:.08,ly:.9},jealousy:{mood:'jealousy',tilt:.06,ly:-.3},embarrassed:{mood:'embarrassed',bow:.08,tilt:.1,ly:.7},bored:{mood:'bored',bow:.04,tilt:.1,ly:.3},
 confused:{mood:'confused',tilt:.14},longing:{mood:'longing',tilt:-.08,ly:-.4,bow:-.02},contempt:{mood:'contempt',tilt:-.1,bow:-.03},despair:{mood:'despair',bow:.2,tilt:.12,ly:1,breath:1.2,cry:.5},
 numb:{mood:'numb',bow:.06,ly:.2},amused:{mood:'amused',tilt:-.05,bounce:.4},anxious:{mood:'anxious',bow:.08,shake:1.4,breath:1.6},excited:{mood:'excited',bounce:1.4,bow:-.05},
 disbelief:{mood:'disbelief',bow:-.06,tilt:.1},defiant:{mood:'defiant',bow:-.04,tilt:-.08}});
Object.assign(EMP,{guilt:'sad',despair:'sad',anxious:'worry',excited:'joy',amused:'joy',longing:'sad',embarrassed:'worry',numb:'sad',jealousy:'worry',confused:'worry',disbelief:'surprise'});
{const _ev=emoVec;emoVec=function(name,k){if(!name||typeof name!=='string'||name.indexOf('+')<0)return _ev(name,k);
 const ps=name.split('+'),w=[1,.8,.6],r={...ZE,m:null};r.ew=0;let n=0;
 const sms=[];ps.forEach((p,i)=>{const v=_ev(p,k);sms.push(v.sm);n++;for(const f of Object.keys(ZE))r[f]+=(v[f]-ZE[f])*w[i]*(f==='ew'?1:1);if(v.m&&!r.m)r.m=v.m});
 r.ew=1+r.ew;{const pos=Math.max(0,...sms);r.sm=pos>.05?pos*.85:sms.reduce((a,b)=>a+b,0)}const cap=(v,a)=>Math.max(-a,Math.min(a,v));
 for(const f of ['br','bry','ba','sm'])r[f]=cap(r[f],1.8);r.ew=Math.max(.65,Math.min(1.5,r.ew));r.bow=cap(r.bow,.3);r.tilt=cap(r.tilt,.25);r.ly=cap(r.ly,1.2);r.cry=cap(r.cry,1.2);return r}}
