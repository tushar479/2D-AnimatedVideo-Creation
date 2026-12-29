/* ===== engine26_faces.js (2026-12-28): face variety, hair, headwear, body types, clothing extras, new cast.
 CAST key  ft:{eyes:'almond'|'narrow'|'heavy'|'wide', nose:'broad'|'hooked'|'button'|'long'|'flat', ears:1.4, wr:0-3 (wrinkles), mark:'tattoo'|'birthmark'|'bruise'|'smudge'|'warpaint'|'scarL',
              hs:'topknot'|'braids'|'sidelocks'|'curls'|'receding'|'bun', hat:'dblcrown'|'priest'|'crest'|'kefiyeh'|'laurel'|'kingcrown'|'hood'|'wrap', hc:hair colour}
           jaw/head shape: fw, fh (face width/height) and bw (brow thickness) already existed.   body: w h head stoop   extras: preg:1  wings:1  tassels:1  mantle:'#hex'  patches:1  kinghem:1  belly:1
 any ft/field can also be set per scene with  costume:{ft:{...}}  on the actor.
 ===== */
(function(){
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));
const sk=(o,d)=>shade(o.skin&&o.skin[0]==='#'?o.skin:'#d9a070',d);
const _h=head;
head=function(o,h){const f=o.ft;const sv=o.nose;if(f&&f.nose)o.nose=.02;_h(o,h);if(f&&f.nose)o.nose=sv;if(!f)return;const T=h.turn||0,t=h.ct||0;
 ctx.save();ctx.lineCap='round';ctx.lineJoin='round';
 const faceT=fn=>{ctx.save();ctx.translate(T*17,0);ctx.scale(1-.14*Math.abs(T),1);fn();ctx.restore()};
 // ---- ears
 if(f.ears&&f.ears!==1){const k=f.ears;ctx.fillStyle=o.skin;ctx.strokeStyle=OUT;ctx.lineWidth=2.5;for(const sx of [-1,1]){ctx.beginPath();ctx.ellipse(sx*(54+4*k)+T*6,4,9*k,14*k,0,0,7);ctx.fill();ctx.stroke()}
   ctx.fillStyle=sk(o,-30);for(const sx of [-1,1]){ctx.beginPath();ctx.ellipse(sx*(54+4*k)+T*6,4,4*k,8*k,0,0,7);ctx.fill()}}
 // ---- eyes (lids drawn over the base eye)
 if(f.eyes&&f.eyes!=='round'){faceT(()=>{const bl=cl(Math.max(h.blink||0,0),0,1);const cover={almond:.42,narrow:.58,heavy:.5,wide:-.2}[f.eyes];if(cover===undefined||bl>.5)return;
   for(const sx of [-1,1]){const ex=sx*20+(h.look||0)*2.5,ey=-8;if(cover>0){ctx.fillStyle=sk(o,-6);ctx.beginPath();ctx.ellipse(ex,ey-11.5*(1-cover*1.6)-1,12.4,11.5*cover+1.5,0,Math.PI,0);ctx.closePath();ctx.fill();
     if(f.eyes==='almond'){ctx.beginPath();ctx.moveTo(ex-12,ey+1);ctx.lineTo(ex+sx*13,ey-3);ctx.lineTo(ex+sx*8,ey+1);ctx.closePath();ctx.fillStyle=sk(o,-6);ctx.fill()}
     ctx.strokeStyle='rgba(30,14,16,.9)';ctx.lineWidth=3.2;ctx.beginPath();ctx.moveTo(ex-11,ey-3+cover*3);ctx.quadraticCurveTo(ex,ey-13+cover*10,ex+11,ey-3+cover*3);ctx.stroke();
     if(f.eyes==='heavy'){ctx.strokeStyle='rgba(90,45,20,.35)';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(ex-10,ey-14);ctx.quadraticCurveTo(ex,ey-20,ex+10,ey-14);ctx.stroke()}}}})}
 // ---- nose
 if(f.nose){faceT(()=>{const cx=T*4,dk='rgba(90,45,20,.55)',d2=sk(o,-14);ctx.strokeStyle=dk;ctx.lineWidth=3;ctx.fillStyle='rgba(120,60,30,.12)';
   if(f.nose==='broad'){ctx.beginPath();ctx.moveTo(cx-3,-2);ctx.quadraticCurveTo(cx-4,10,cx-12,16);ctx.quadraticCurveTo(cx-2,24,cx+12,16);ctx.quadraticCurveTo(cx+6,10,cx+3,-2);ctx.fill();ctx.beginPath();ctx.moveTo(cx-12,16);ctx.quadraticCurveTo(cx-2,22,cx+12,16);ctx.stroke();ctx.fillStyle='rgba(60,25,10,.6)';ctx.beginPath();ctx.ellipse(cx-5,18,2.6,1.8,0,0,7);ctx.ellipse(cx+5,18,2.6,1.8,0,0,7);ctx.fill()}
   else if(f.nose==='hooked'){ctx.beginPath();ctx.moveTo(cx-1,-6);ctx.quadraticCurveTo(cx+14,6,cx+10,22);ctx.quadraticCurveTo(cx+2,26,cx-6,20);ctx.stroke();ctx.beginPath();ctx.moveTo(cx+10,22);ctx.quadraticCurveTo(cx+2,18,cx-6,20);ctx.stroke()}
   else if(f.nose==='button'){ctx.beginPath();ctx.moveTo(cx-6,16);ctx.quadraticCurveTo(cx,22,cx+6,16);ctx.stroke();ctx.fillStyle='rgba(60,25,10,.5)';ctx.beginPath();ctx.ellipse(cx-3,17,1.6,1.2,0,0,7);ctx.ellipse(cx+3,17,1.6,1.2,0,0,7);ctx.fill()}
   else if(f.nose==='long'){ctx.beginPath();ctx.moveTo(cx-2,-6);ctx.quadraticCurveTo(cx+10,14,cx+5,32);ctx.quadraticCurveTo(cx-2,36,cx-8,30);ctx.stroke()}
   else if(f.nose==='flat'){ctx.beginPath();ctx.moveTo(cx-10,16);ctx.quadraticCurveTo(cx,22,cx+10,16);ctx.stroke();ctx.beginPath();ctx.moveTo(cx-3,-2);ctx.lineTo(cx-4,14);ctx.stroke()}})}
 // ---- wrinkles by age
 if(f.wr){const k=cl(f.wr/3,0,1.3);faceT(()=>{ctx.strokeStyle='rgba(90,45,20,'+(.32*k)+')';ctx.lineWidth=2;for(let i=0;i<Math.min(3,f.wr);i++){ctx.beginPath();ctx.moveTo(-24,-46+i*7);ctx.quadraticCurveTo(0,-50+i*7,24,-46+i*7);ctx.stroke()}
   for(const sx of [-1,1]){ctx.beginPath();ctx.moveTo(sx*34,-6);ctx.lineTo(sx*44,-10);ctx.moveTo(sx*34,-1);ctx.lineTo(sx*45,0);ctx.moveTo(sx*33,4);ctx.lineTo(sx*43,10);ctx.stroke();
     ctx.beginPath();ctx.moveTo(sx*13,18);ctx.quadraticCurveTo(sx*22,30,sx*18,44);ctx.stroke();ctx.beginPath();ctx.ellipse(sx*20,6,10,3,0,.2,Math.PI-.2);ctx.stroke()}})}
 // ---- marks
 if(f.mark){faceT(()=>{const m=f.mark;ctx.save();
   if(m==='tattoo'){ctx.fillStyle='rgba(30,50,90,.8)';for(let i=0;i<3;i++){ctx.beginPath();ctx.arc(-8+i*8,50,2.4,0,7);ctx.fill()}ctx.strokeStyle='rgba(30,50,90,.8)';ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(-6,38);ctx.lineTo(-6,46);ctx.moveTo(6,38);ctx.lineTo(6,46);ctx.stroke()}
   else if(m==='birthmark'){ctx.fillStyle='rgba(130,60,40,.5)';ctx.beginPath();ctx.ellipse(-30,-18,8,6,.5,0,7);ctx.fill()}
   else if(m==='bruise'){ctx.fillStyle='rgba(100,60,130,.5)';ctx.beginPath();ctx.ellipse(24,2,15,9,0,0,7);ctx.fill();ctx.fillStyle='rgba(140,170,80,.3)';ctx.beginPath();ctx.ellipse(30,6,8,5,0,0,7);ctx.fill()}
   else if(m==='smudge'){ctx.fillStyle='rgba(50,40,35,.4)';ctx.beginPath();ctx.ellipse(-26,22,12,7,.3,0,7);ctx.ellipse(18,-14,8,5,0,0,7);ctx.fill()}
   else if(m==='warpaint'){ctx.strokeStyle='rgba(170,40,30,.85)';ctx.lineWidth=5;for(const sx of [-1,1]){for(let i=0;i<2;i++){ctx.beginPath();ctx.moveTo(sx*18,14+i*8);ctx.lineTo(sx*42,8+i*8);ctx.stroke()}}}
   else if(m==='scarL'){ctx.strokeStyle='rgba(130,50,40,.75)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-34,-22);ctx.lineTo(-24,16);ctx.stroke()}
   ctx.restore()})}
 // ---- hair styles
 const hc=f.hc||o.hair||'#2a1c12';
 if(f.hs){ctx.fillStyle=hc;ctx.strokeStyle=OUT;ctx.lineWidth=3;const hs=f.hs;
  if(hs==='receding'){ctx.save();ctx.fillStyle=sk(o,0);ctx.beginPath();ctx.ellipse(0,-50,38,18,0,0,7);ctx.fill();ctx.restore();ctx.fillStyle=hc;ctx.beginPath();ctx.ellipse(-46,-30,12,22,.2,0,7);ctx.ellipse(46,-30,12,22,-.2,0,7);ctx.fill()}
  if(hs==='topknot'){ctx.beginPath();ctx.arc(0,-82,17,0,7);ctx.fill();ctx.stroke();ctx.strokeStyle='#c0402c';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-14,-70);ctx.lineTo(14,-70);ctx.stroke()}
  if(hs==='bun'){ctx.beginPath();ctx.arc(0,-70,20,0,7);ctx.fill();ctx.stroke()}
  if(hs==='braids'){for(const sx of [-1,1]){for(let i=0;i<7;i++){ctx.beginPath();ctx.ellipse(sx*(58+Math.sin(i)*2+T*8),8+i*15,7,9,0,0,7);ctx.fill();ctx.stroke()}ctx.fillStyle='#c0402c';ctx.beginPath();ctx.arc(sx*(58+T*8),118,5,0,7);ctx.fill();ctx.fillStyle=hc}}
  if(hs==='sidelocks'){for(const sx of [-1,1]){const bx=sx*(47+T*7);for(const [lw,col] of [[9,OUT],[5,hc]]){ctx.lineWidth=lw;ctx.strokeStyle=col;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(bx,-6);ctx.bezierCurveTo(bx+sx*6,12,bx-sx*5,30,bx+sx*3,46);ctx.bezierCurveTo(bx+sx*10,56,bx-sx*6,62,bx-sx*2,52);ctx.stroke()}}}
  if(hs==='curls'){for(let i=0;i<9;i++){const a=Math.PI*(1.08+i/8*.84);ctx.beginPath();ctx.arc(Math.cos(a)*50,Math.sin(a)*50-6,11,0,7);ctx.fill();ctx.stroke()}for(const sx of [-1,1])for(let k=0;k<3;k++){ctx.beginPath();ctx.arc(sx*(56+T*6),0+k*20,10,0,7);ctx.fill();ctx.stroke()}}}
 // ---- headwear
 if(f.hat){const H=f.hat;ctx.lineWidth=3;ctx.strokeStyle=OUT;
  if(H==='dblcrown'){ctx.fillStyle='#f4eedc';ctx.beginPath();ctx.moveTo(-34,-52);ctx.quadraticCurveTo(-30,-150,0,-176);ctx.quadraticCurveTo(30,-150,34,-52);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#b8302a';ctx.beginPath();ctx.moveTo(-50,-46);ctx.lineTo(-44,-82);ctx.lineTo(-30,-82);ctx.lineTo(-30,-60);ctx.lineTo(30,-60);ctx.lineTo(30,-82);ctx.lineTo(44,-82);ctx.lineTo(50,-46);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#e0b030';ctx.fillRect(-50,-56,100,9);ctx.strokeRect(-50,-56,100,9)}
  if(H==='priest'){ctx.fillStyle='#f4efe2';ctx.beginPath();ctx.ellipse(0,-44,62,28,0,0,7);ctx.fill();ctx.stroke();ctx.beginPath();ctx.moveTo(-48,-52);ctx.quadraticCurveTo(-48,-108,0,-112);ctx.quadraticCurveTo(48,-108,48,-52);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#e0b030';ctx.fillRect(-26,-70,52,14);ctx.strokeRect(-26,-70,52,14);ctx.strokeStyle='#2a4a9a';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-50,-46);ctx.quadraticCurveTo(0,-34,50,-46);ctx.stroke()}
  if(H==='crest'){ctx.fillStyle='#a8743a';ctx.beginPath();ctx.moveTo(-58,-14);ctx.quadraticCurveTo(-64,-88,0,-92);ctx.quadraticCurveTo(64,-88,58,-14);ctx.lineTo(46,-26);ctx.quadraticCurveTo(0,-46,-46,-26);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#b8302a';ctx.beginPath();ctx.moveTo(-8,-90);ctx.quadraticCurveTo(0,-150-Math.sin(t*3)*3,8,-90);ctx.lineTo(44,-96);ctx.quadraticCurveTo(0,-170,-44,-96);ctx.closePath();ctx.fill();ctx.stroke();}
  if(H==='kefiyeh'){ctx.fillStyle='#f0e8d4';ctx.beginPath();ctx.moveTo(-60,-6);ctx.quadraticCurveTo(-66,-84,0,-86);ctx.quadraticCurveTo(66,-84,60,-6);ctx.lineTo(70,70);ctx.lineTo(48,66);ctx.lineTo(46,-6);ctx.quadraticCurveTo(0,-40,-46,-6);ctx.lineTo(-48,66);ctx.lineTo(-70,70);ctx.closePath();ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(60,60,110,.5)';ctx.lineWidth=2;for(let i=-3;i<=3;i++){ctx.beginPath();ctx.moveTo(i*16,-80+Math.abs(i)*4);ctx.lineTo(i*16+4,-30);ctx.stroke()}
   ctx.strokeStyle=OUT;ctx.lineWidth=8;ctx.beginPath();ctx.ellipse(0,-56,56,18,0,Math.PI*1.05,Math.PI*1.95);ctx.stroke();ctx.strokeStyle='#2a2018';ctx.lineWidth=5;ctx.stroke()}
  if(H==='laurel'){ctx.strokeStyle=OUT;ctx.lineWidth=2.5;for(let i=0;i<13;i++){const a=Math.PI*(1.04+i/12*.92),x=Math.cos(a)*54,y=Math.sin(a)*54-12;ctx.save();ctx.translate(x,y);ctx.rotate(a+Math.PI/2);ctx.fillStyle=i%2?'#4a8a3a':'#5f9e48';ctx.beginPath();ctx.ellipse(0,0,6,13,0,0,7);ctx.fill();ctx.stroke();ctx.restore()}}
  if(H==='kingcrown'){ctx.fillStyle='#e8b830';ctx.beginPath();ctx.moveTo(-54,-44);ctx.lineTo(-58,-96);ctx.lineTo(-30,-72);ctx.lineTo(-14,-108);ctx.lineTo(0,-76);ctx.lineTo(14,-108);ctx.lineTo(30,-72);ctx.lineTo(58,-96);ctx.lineTo(54,-44);ctx.closePath();ctx.fill();ctx.stroke();for(const [gx,gc] of [[-30,'#c0392b'],[0,'#2a6ab0'],[30,'#3a9a4a']]){ctx.fillStyle=gc;ctx.beginPath();ctx.arc(gx,-56,6,0,7);ctx.fill();ctx.stroke()}ctx.fillStyle='#fff';for(const gx of [-58,-14,14,58]){ctx.beginPath();ctx.arc(gx,gx>0?(gx>20?-98:-110):(gx<-20?-98:-110),4,0,7);ctx.fill();ctx.stroke()}}
  if(H==='hood'){ctx.fillStyle=o.robe2||'#6a5a48';ctx.beginPath();ctx.moveTo(-70,40);ctx.quadraticCurveTo(-82,-70,0,-92);ctx.quadraticCurveTo(82,-70,70,40);ctx.lineTo(54,30);ctx.quadraticCurveTo(0,-118,-54,30);ctx.closePath();ctx.fill();ctx.stroke()}
  if(H==='wrap'){ctx.fillStyle=f.hatc||'#b8503a';ctx.beginPath();ctx.ellipse(0,-50,58,26,0,Math.PI,0);ctx.closePath();ctx.fill();ctx.stroke();ctx.beginPath();ctx.moveTo(48,-52);ctx.quadraticCurveTo(70,-40,66,-10);ctx.lineTo(54,-14);ctx.quadraticCurveTo(58,-36,40,-46);ctx.closePath();ctx.fill();ctx.stroke()}}
 ctx.restore()};
// ---- body extras (drawn around person())
const _pp=person;
person=function(o,p){const x=o.preg||o.wings||o.tassels||o.mantle||o.patches||o.kinghem||o.belly;if(!x)return _pp.call(this,o,p);
 const fs=p.face>=0?1:-1,bt=Math.abs(p.face),bow=(p.bow||0)+(o.stoop||0),sit=p.sit||0,t=p.ct||0;
 const T=fn=>{ctx.save();ctx.translate(p.x,p.y);ctx.scale(p.s*fs,p.s);if(p.rot)ctx.rotate(p.rot);ctx.scale(o.w||1,o.h||1);fn();ctx.restore()};
 const U=fn=>T(()=>{ctx.translate(-bow*34+bt*6,-198+sit*108+(p.breath||0)*2);ctx.rotate(bow*1.22);fn()});
 if(o.wings)U(()=>{const fl=Math.sin(t*2.2)*.06;for(const [sc,al,rot] of [[1,1,-.05],[.85,.8,.1]]){ctx.save();ctx.translate(-26,-118);ctx.rotate(rot+fl);ctx.scale(-sc,sc);ctx.globalAlpha=al;
   for(let i=0;i<9;i++){const a=-1.25+i*.19;ctx.save();ctx.rotate(a-.3);ctx.fillStyle=i%2?'#f4f2ee':'#fff';ctx.strokeStyle='rgba(120,110,100,.8)';ctx.lineWidth=2.5;ctx.beginPath();ctx.ellipse(110-i*3,0,112-i*4,14+i*.6,0,0,7);ctx.fill();ctx.stroke();ctx.restore()}ctx.restore()}});
 _pp.call(this,o,p);
 if(o.preg||o.belly)U(()=>{const k=o.preg?1:.7;ctx.fillStyle=o.robe;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(38*(1-bt*.3),-54,34*k,42*k,0,0,7);ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(60,30,10,.2)';ctx.lineWidth=3;ctx.beginPath();ctx.arc(38*(1-bt*.3),-54,22*k,-.6,1.4);ctx.stroke();if(o.belt){ctx.fillStyle=o.belt;ctx.fillRect(18*(1-bt*.3),-84,38,10)}});
 if(o.mantle)U(()=>{ctx.fillStyle=o.mantle;ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-62,-130);ctx.quadraticCurveTo(0,-160,62,-130);ctx.lineTo(70,-40);ctx.quadraticCurveTo(0,-26,-70,-40);ctx.closePath();ctx.fill();ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.35)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-60,-46);ctx.lineTo(62,-46);ctx.stroke();ctx.strokeStyle=o.mantle2||'#e0b030';ctx.lineWidth=2.5;for(let i=-6;i<=6;i++){ctx.beginPath();ctx.moveTo(i*10,-40);ctx.lineTo(i*10+(i%2?2:-2),-24);ctx.stroke()}});
 if(o.tassels)T(()=>{const hh=Math.min(o.hem?o.hem:20,60);ctx.strokeStyle='#2a4a9a';ctx.lineWidth=3;for(const sx of [-1,1]){ctx.beginPath();ctx.moveTo(sx*(70-bt*14),-40);ctx.lineTo(sx*(70-bt*14),-14);ctx.stroke();ctx.fillStyle='#f4efe2';ctx.fillRect(sx*(70-bt*14)-3,-18,6,10)}});
 if(o.patches)U(()=>{ctx.fillStyle='rgba(70,60,50,.8)';ctx.strokeStyle=OUT;ctx.lineWidth=2;ctx.setLineDash([4,3]);for(const [x0,y0,w] of [[-30,-100,30],[10,-60,26],[-20,-30,24]]){ctx.beginPath();ctx.rect(x0,y0,w,w*.8);ctx.fill();ctx.stroke()}ctx.setLineDash([])});
 if(o.kinghem)T(()=>{ctx.fillStyle='#f4f0ea';ctx.strokeStyle=OUT;ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,-120,52,12,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#3a3a3a';for(let i=-4;i<=4;i++){ctx.beginPath();ctx.ellipse(i*11,-120,2.6,5,0,0,7);ctx.fill()}ctx.strokeStyle='#e8b830';ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(-76*(1-bt*.2),-8);ctx.lineTo(76*(1-bt*.2),-8);ctx.stroke()})};
// ---- new cast
const EY={almond:'almond',narrow:'narrow',heavy:'heavy',wide:'wide'};
Object.assign(CAST,{
 goliath:{skin:'#c98d5c',robe:'#8a6a3a',robe2:'#6a4e28',armor:'#a8743a',hair:'#1f140c',beard:'short',beardC:'#1f140c',belt:'#4a3020',w:1.4,h:1.45,head:.82,bw:9,ft:{eyes:'narrow',nose:'broad',ears:1.2,hat:'crest',mark:'scarL'},fw:1.1},
 dwarfman:{skin:'#d19868',robe:'#7a8a5a',robe2:'#566a3c',hair:'#2a1c12',short:1,beard:'short',beardC:'#2a1c12',belt:'#6a4a28',w:1.0,h:.72,head:1.25,ft:{nose:'button',eyes:'wide',hs:'curls'}},
 miriamOld:{skin:'#d5a070',robe:'#7a6a8a',robe2:'#5a4a6a',veil:'#d8cfe0',veil2:'#a898c0',hair:'#cfcac2',brow:'#cfcac2',fem:1,belt:'#8a7a9a',age:1,stoop:.07,h:.96,ft:{wr:3,nose:'long',eyes:'heavy',ears:1.2}},
 maryYoung:{skin:'#e0aa7c',robe:'#3a5a8a',robe2:'#284470',veil:'#f4efe6',veil2:'#c8b890',hair:'#3a2418',brow:'#3a2418',fem:1,belt:'#e0b050',ft:{eyes:'almond',nose:'button'},preg:1},
 pregWoman:{skin:'#d9a070',robe:'#b2644f',robe2:'#874636',veil:'#4a8c96',veil2:'#2f6670',hair:'#1f140c',brow:'#1f140c',fem:1,belt:'#e0b050',ft:{eyes:'wide',nose:'broad'},preg:1},
 angelWing:{skin:'#efc9a0',robe:'#fbf6ea',robe2:'#e5dcc4',hair:'#f4e8c8',long:1,glow:1,brow:'#c8b080',sash:'#f0d890',sash2:'#d8b860',wings:1,ft:{eyes:'almond'},h:1.08},
 kingWise:{skin:'#d9a878',robe:'#6a3a8a',robe2:'#4a2468',hair:'#2a1c12',beard:'short',beardC:'#2a1c12',brow:'#2a1c12',belt:'#e0b030',cloak:'#8a1c2c',cloak2:'#6a1420',kinghem:1,ft:{hat:'kingcrown',eyes:'heavy',nose:'long',ears:1.1}},
 kingShep:{skin:'#e3a878',robe:'#b8302a',robe2:'#8a2220',hair:'#8a3a1a',beard:'short',beardC:'#8a3a1a',brow:'#7a3216',belt:'#e0b030',kinghem:1,mantle:'#7a1c2a',ft:{hat:'kingcrown',nose:'hooked',eyes:'wide'},stoop:.02},
 pharaohDbl:{skin:'#b97c4c',robe:'#f4eedc',robe2:'#d8d0b4',beard:'pharaoh',collar:'#e0b848',kohl:1,sash:'#e0b030',sash2:'#b88a20',belt:'#e0b030',brow:'#14100c',hair:'#14100c',ft:{hat:'dblcrown',eyes:'almond',nose:'long'}},
 highPriest:{skin:'#d9a070',robe:'#f4efe2',robe2:'#d8d0b8',ephod:1,sash:'#2a4a9a',sash2:'#1f3a7a',hair:'#cfcac2',beard:'long',brow:'#cfcac2',belt:'#2a4a9a',age:1,tassels:1,ft:{hat:'priest',wr:2,nose:'hooked',eyes:'heavy'}},
 shepBoy:{skin:'#d19868',robe:'#a8854f',robe2:'#806438',hair:'#3a2418',short:1,brow:'#3a2418',belt:'#6a4a28',w:.9,h:.9,head:1.15,hem:130,slv:1,barefoot:1,ft:{hat:'kefiyeh',eyes:'wide',nose:'button',ears:1.4,mark:'smudge'}},
 beggarBlind:{skin:'#c98d5c',robe:'#6a5e4e',robe2:'#4e4438',hair:'#8a8780',beard:'short',beardC:'#8a8780',brow:'#8a8780',belt:'#3a2e22',blind:1,stoop:.1,age:1,patches:1,ft:{wr:3,hat:'hood',nose:'broad',mark:'smudge'}},
 mournerSack:{skin:'#c98d5c',robe:'#5a5248',robe2:'#3e382f',hair:'#2a1c12',short:1,brow:'#2a1c12',belt:'#2a2418',patches:1,ft:{hat:'hood',mark:'smudge',wr:1,eyes:'heavy'}},
 widow:{skin:'#d4986a',robe:'#2e2a34',robe2:'#1e1a24',veil:'#3a3440',veil2:'#2a242f',hair:'#8a8780',brow:'#8a8780',fem:1,belt:'#4a4452',age:1,stoop:.05,ft:{wr:2,eyes:'heavy',nose:'long'}},
 bride:{skin:'#e3ae80',robe:'#f6f0e4',robe2:'#e0d4b8',veil:'#fbf8f0',veil2:'#e0b050',hair:'#3a2418',brow:'#3a2418',fem:1,belt:'#e0b050',shawl:'#e8d8f0',ft:{eyes:'almond',nose:'button'}},
 fisherman:{skin:'#b97c4c',robe:'#8a8a70',robe2:'#6a6a54',hair:'#2a1c12',short:1,beard:'short',beardC:'#2a1c12',brow:'#2a1c12',belt:'#5a4030',hem:120,slv:1,barefoot:1,w:1.1,ft:{hat:'wrap',hatc:'#a8603a',nose:'broad',wr:1,eyes:'narrow'}},
 romanSoldier:{skin:'#e0a878',robe:'#b8302a',robe2:'#8a2220',armor:'#9a9a9a',hair:'#3a2418',brow:'#3a2418',belt:'#6a4020',hem:140,slv:1,w:1.08,ft:{hat:'crest',nose:'long',eyes:'narrow'}},
 philistine:{skin:'#c98d5c',robe:'#4a6a8a',robe2:'#34506e',armor:'#7a8a9a',hair:'#1f140c',beard:'short',beardC:'#1f140c',brow:'#1f140c',belt:'#2a2a30',w:1.15,ft:{hat:'crest',mark:'warpaint',nose:'hooked'}},
 nazirite:{skin:'#d9a070',robe:'#d8c9a0',robe2:'#b8a478',hair:'#2a1c12',beard:'long',beardC:'#2a1c12',brow:'#2a1c12',belt:'#6a4a28',w:1.18,h:1.06,ft:{hs:'braids',eyes:'wide',nose:'broad'}},
 hasidElder:{skin:'#e0aa7c',robe:'#3a3a48',robe2:'#2a2a36',hair:'#d4d0c8',beard:'long',brow:'#d4d0c8',belt:'#1a1a22',age:1,tassels:1,ft:{hs:'sidelocks',wr:2,nose:'hooked',eyes:'heavy'}},
 tradeWomanTat:{skin:'#b8784a',robe:'#a0402c',robe2:'#7a2e20',veil:'#d8a850',veil2:'#a07838',hair:'#1f140c',brow:'#1f140c',fem:1,belt:'#e0b050',ft:{mark:'tattoo',eyes:'almond',nose:'flat',ears:1.2}}
});
})();
