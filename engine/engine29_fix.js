/* ===== engine29_fix.js (2026-12-29): fixes after the engine 22-28 review.
 - bearded faces: the speaking mouth is drawn ~20% bigger so lip-sync stays readable behind the beard
 - auto-spacing: two standing actors on the same ground line that overlap are nudged apart for the frame (scene key nospace:1 turns it off; skipped for crowds >6, actors with do/lin/sit)
 - mountain: irregular ridge, shaded facets, jagged snowline   - kneel: deeper bow (+.14)
 ===== */
(function(){
const _hd=head;head=function(o,h){window.__BRD=!!(o&&o.beard&&o.beard!=='none');try{return _hd.call(this,o,h)}finally{window.__BRD=0}};
const _mo=mouth;mouth=function(m,smile,laugh){if(window.__BRD&&m&&m!=='X'){ctx.save();ctx.translate(0,30);ctx.scale(1.22,1.2);ctx.translate(0,-30);_mo(m,smile,laugh);ctx.restore()}else _mo(m,smile,laugh)};
const _ds=drawScene;drawScene=function(sc,t){const A=sc.actors||[],sv=[];
 if(!sc.nospace&&A.length>1&&A.length<=6){const L=A.filter(a=>typeof a.x==='number'&&!a.sit&&!a.lin&&!(a.do&&a.do.length)).sort((p,q)=>p.x-q.x);
  for(let k=0;k<3;k++)for(let i=0;i<L.length-1;i++){const a=L[i],b=L[i+1];if(Math.abs((a.y||0)-(b.y||0))>70)continue;const need=125*((a.s||1)+(b.s||1))/2,dx=b.x-a.x;if(dx<need){const m=(need-dx)/2;if(!sv.some(q=>q[0]===a))sv.push([a,a.x]);if(!sv.some(q=>q[0]===b))sv.push([b,b.x]);a.x-=m;b.x+=m}}}
 try{return _ds(sc,t)}finally{for(const [a,x] of sv)a.x=x}};
const _ac=act;act=function(R,a,t,sc){R=_ac(R,a,t,sc);if(R.kn>.02)R.bow=(R.bow||0)+.14*R.kn;return R};
// ---- mountain ----
const _dp=drawProp;drawProp=function(p,st,t){if(!p||p.t!=='mountain')return _dp(p,st,t);
 const x=st.x,y=st.y,s=st.s,w=p.w||900,h=p.h||520,c=p.col||'#9a8468';let sd=(p.seed||7)*9301;const R=()=>(sd=(sd*9301+49297)%233280)/233280;
 const P=[[-w/2,0]];const pk=-w*.04;const N=14;for(let i=1;i<N;i++){const u=i/N,xx=-w/2+w*u;let hh;if(xx<pk)hh=Math.pow((xx+w/2)/(pk+w/2),.9);else hh=Math.pow(1-(xx-pk)/(w/2-pk),.85);hh*=h*(.93+R()*.1)*(i%2?.96:1.0);P.push([xx,-hh])}P.push([w/2,0]);
 const top=P.reduce((m,q)=>q[1]<m[1]?q:m,P[0]);ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.lineJoin='round';
 ctx.beginPath();P.forEach((q,i)=>i?ctx.lineTo(q[0],q[1]):ctx.moveTo(q[0],q[1]));ctx.closePath();ctx.fillStyle=c;ctx.fill();ctx.lineWidth=5;ctx.strokeStyle='rgba(70,50,32,.85)';ctx.stroke();
 ctx.save();ctx.clip();ctx.fillStyle='rgba(60,40,24,.34)';ctx.beginPath();ctx.moveTo(top[0],top[1]);ctx.lineTo(w*.25,-h*.1);ctx.lineTo(w*.5,0);ctx.lineTo(top[0]+w*.04,0);ctx.closePath();ctx.fill();
 ctx.strokeStyle='rgba(60,40,24,.35)';ctx.lineWidth=4;for(let i=0;i<6;i++){const u=-.35+i*.15;ctx.beginPath();ctx.moveTo(top[0]+u*w*.3,top[1]+h*(.25+R()*.1));ctx.lineTo(u*w*.9,-h*.04);ctx.stroke()}
 ctx.fillStyle='rgba(255,235,200,.13)';ctx.beginPath();ctx.moveTo(top[0],top[1]);ctx.lineTo(-w*.35,0);ctx.lineTo(top[0]-w*.15,0);ctx.closePath();ctx.fill();
 if(p.snow){ctx.fillStyle='#f6f6f2';ctx.beginPath();ctx.moveTo(top[0]-w*.19,top[1]+h*.3);for(let i=0;i<=7;i++){const u=i/7;ctx.lineTo(top[0]-w*.19+w*.38*u,top[1]+h*(.3+(i%2?.12:.03)+R()*.04))}ctx.lineTo(top[0]+w*.2,top[1]+h*.3);ctx.lineTo(top[0],top[1]-20);ctx.closePath();ctx.fill()}
 ctx.restore();ctx.restore()};
})();
