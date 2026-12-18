/* ===== engine15_work.js (2026-12-17): 1) 'determined/resolve' face is now calm (it read as a scowl). 2) work actions for a.do: hammer, saw, carry, spin (yarn), measure, sew, wave (greet), pray (hands up). 3) background life: extras (xa*) and anyone with a.life nod, shift weight, glance at a neighbour, so crowds are not statues. Opt-out: a.nolife2. ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v)),lp=(a,b,k)=>a+(b-a)*k,sm=k=>{k=cl(k,0,1);return k*k*(3-2*k)};
const mix=(p,q,k)=>[lp(p[0],q[0],k),lp(p[1],q[1],k)];
const A=window.CIN.ACT;
A.hammer={rel:.5,f:(u,t)=>{const v=((t*1.15)%1);let N,bow;if(v<.62){N=mix([110,-150],[84,-262],sm(v/.62));bow=-.07*sm(v/.62)}else{const k=sm((v-.62)/.14);N=mix([84,-262],[196,-70],k);bow=lp(-.07,.14,k)}
  return{N,F:[lp(120,150,.5),-110],bow,hp:'fist'}}};
A.saw={f:(u,t)=>{const s=Math.sin(t*6.5);return{N:[150+s*34,-96+s*4],F:[132+s*30,-90],bow:.14+.02*s,hp:'grasp',tilt:.01}}};
A.carry={f:(u,t)=>({N:[104,-92+Math.sin(t*5)*2],F:[96,-88+Math.sin(t*5+.5)*2],bow:-.06,hp:'grasp',gN:.8,gF:.8,tilt:-.015})};
A.spin={f:(u,t)=>({N:[130+Math.cos(t*9)*10,-80+Math.sin(t*9)*10],F:[96,-70+Math.sin(t*4.5)*3],bow:.12,hp:'cup',tilt:.03})};
A.measure={f:(u,t)=>{const k=.5+.5*Math.sin(t*1.6);return{N:[lp(120,210,k),-130],F:[lp(100,-30,k),-130],bow:.05,hp:'open'}}};
A.sew={f:(u,t)=>{const s=Math.sin(t*5);return{N:[120+s*12,-88+Math.max(0,s)*-18],F:[100,-82],bow:.16,hp:'grasp',tilt:.04}}};
A.wave={f:(u,t)=>({N:[130+Math.sin(t*7)*28,-250],F:[40,-90],bow:-.03,hp:'open',tilt:-.03})};
A.pray={f:(u,t)=>({N:[70,-210+Math.sin(t*1.6)*4],F:[60,-206+Math.sin(t*1.6)*4],bow:.1,hp:'flat',tilt:.05})};
const _a=act;
act=function(R,a,t,sc){R=_a(R,a,t,sc);
 if(a.nolife2||sc.noact||a.back||a.nolife)return R;
 const ex=/^xa\d/.test(a.char||'')||a.life;if(!ex||(R.amp||0)>.1||a.do&&a.do.length||(R.aw||0)>.2)return R;
 const sd=(a.seed||0)*91+(String(a.char).replace(/\D/g,'')|0)*7.3,per=4.2+((sd*3.7)%3.4),ph=((t+sd)%per)/per;
 if(ph<.1){const k=Math.sin(ph/.1*Math.PI);R.bow=(R.bow||0)+.07*k;R.tilt=(R.tilt||0)-.03*k}
 const n=Math.floor((t+sd)/per);if(n%3===1&&ph>.45&&ph<.75){const k=Math.sin((ph-.45)/.3*Math.PI);R.turn=(R.turn||0)+.18*k*((n%2)?1:-1);R.look=(R.look||0)+.3*k}
 R.sway=(R.sway||0)+Math.sin(t*.9+sd)*.012;
 return R};

/* tool props (attach to a hand via prop.attach): mallet, sawtool, spindle, cord */
function malletP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='#8a5a30';rr(-5,-70,10,90,3);ctx.fill();ctx.stroke();ctx.fillStyle='#6a6e76';rr(-30,-96,60,34,6);ctx.fill();ctx.stroke();ctx.restore()}
function sawtoolP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='#b8bec6';ctx.beginPath();ctx.moveTo(-10,-14);ctx.lineTo(110,-30);ctx.lineTo(110,10);ctx.lineTo(-10,10);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#8a5a30';rr(-34,-22,30,40,6);ctx.fill();ctx.stroke();ctx.restore()}
function spindleP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=OUT;ctx.lineWidth=4;ctx.fillStyle='#c9a060';rr(-4,-70,8,110,3);ctx.fill();ctx.stroke();ctx.fillStyle='#b8302e';ctx.beginPath();ctx.ellipse(0,-10,18,26,0,0,7);ctx.fill();ctx.stroke();ctx.strokeStyle='#d8b0a8';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(0,40);ctx.quadraticCurveTo(-30,70,-60,60);ctx.stroke();ctx.restore()}
function cordP(x,y,s,g,t){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle=OUT;ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(-90,0);ctx.lineTo(90,0);ctx.stroke();ctx.strokeStyle='#d8b86a';ctx.lineWidth=3.5;ctx.stroke();ctx.fillStyle='#8a5a30';for(const sx of[-90,90]){ctx.beginPath();ctx.arc(sx,0,8,0,7);ctx.fill();ctx.stroke()}ctx.restore()}
(function(){const _dp=drawProp;drawProp=function(p,st,t){const g=p.g===undefined?1:st.g;switch(p.t){case 'mallet':malletP(st.x,st.y,st.s,g,t);return;case 'sawtool':sawtoolP(st.x,st.y,st.s,g,t);return;case 'spindle':spindleP(st.x,st.y,st.s,g,t);return;case 'cord':cordP(st.x,st.y,st.s,g,t);return}return _dp(p,st,t)}})();
window.ENG15={v:'15.1'}})();
