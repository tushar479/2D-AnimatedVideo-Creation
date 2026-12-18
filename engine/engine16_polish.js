/* ===== engine16_polish.js (2026-12-17): lip-sync readability. Open mouths are 22% bigger and get a soft dark halo so they do not vanish under beards/moustaches; closed mouths (A/X) get a small press line so consonant closures read. (Attach by actor id lives in engine12: prop.attach.id.) ===== */
(function(){const _m=mouth;
mouth=function(m,smile,laugh){
 if(m&&m!=='X'&&m!=='A'||laugh>0){ctx.save();ctx.translate(0,30);ctx.fillStyle='rgba(60,26,18,.15)';ctx.beginPath();ctx.ellipse(0,5,21,12,0,0,7);ctx.fill();ctx.restore();
  ctx.save();ctx.translate(0,30);ctx.scale(1.22,1.22);ctx.translate(0,-30);_m(m,smile,laugh);ctx.restore();return}
 _m(m,smile,laugh)};
window.ENG16={v:'16.0'}})();
