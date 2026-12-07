/* ===== engine3_night.js (2026-12-04) — append AFTER engine2.js in engine_full.html (same <script>).
   Fixes: night scenes drew in daylight. bgDesert/bgWild ignored opt.sky, bgSea left water bright, light source stayed a sun.
   Uses wrappers, so engine.html / engine2.js stay untouched. */
(function(){
  const _fam=bgFamily,_sea=bgSea,_wild=bgWild,_lights=sceneLights;
  // camp/desert (drawScene maps 'desert' -> 'camp') with sky:'night' -> night camp backdrop (stars, moon, dark hills)
  bgFamily=function(kind,T,cam,o){
    if(o&&o.sky==='night'&&kind==='camp'){bgNightCamp(T,cam,Object.assign({bare:1},o));return}
    return _fam(kind,T,cam,o)};
  // wild ignored sky (hard-coded 'harsh')
  bgWild=function(T,cam,o){
    if(o&&o.sky==='night'){bgNightCamp(T,cam,Object.assign({bare:1},o));return}
    return _wild(T,cam,o)};
  // sea: night sky already worked, but water + shore stayed bright
  bgSea=function(T,cam,o){
    _sea(T,cam,o);
    if(o&&o.sky==='night'){const hz=o.river?600:560;ctx.fillStyle='rgba(6,10,44,.55)';ctx.fillRect(-800,hz-4,W+2400,H-hz+400)}};
  // moon (not sun) is the light source at night
  sceneLights=function(sc,t){
    const L=_lights(sc,t),o=sc.opt||{};
    if(o.sky==='night')for(const l of L)if(l.kind==='sun'){l.kind='moon';l.k=.35}
    return L};
})();
