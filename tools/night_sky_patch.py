# Night-sky fix for engine-v3/engine2.js (apply to the restored engine2.js, then rebuild engine_full.html)
# Bug: bgFamily sent 'camp'/'desert' to bgDesert, which ignores o.sky, so NGT scenes drew in daylight.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'engine2.js'
j=open(p).read()
def rep(a,b):
    global j
    assert a in j,a[:60]; j=j.replace(a,b,1)
rep("if(kind==='camp')bgDesert(T,cam,o);",
    "if(kind==='camp'&&o.sky==='night')bgNightCamp(T,cam,o);else if(kind==='camp')bgDesert(T,cam,o);")
rep("else bgDesert(T,cam,o)}\n/* override",
    "else if(o.sky==='night')bgNightCamp(T,cam,o);else bgDesert(T,cam,o)}\n/* override")
# night sea: darken water + shore (end of bgSea, just before bgCave)
k=j.index("function bgCave(");seg=j[:k];last=seg.rindex("\n}\n")
seg=seg[:last]+"\n if(o.sky==='night'){ctx.fillStyle='rgba(6,10,44,.55)';ctx.fillRect(-800,hz-4,W+2400,H-hz+400)}"+seg[last:]
j=seg+j[k:]
# moon, not sun, as the light source in night scenes
rep("L.push({x:sx,y:sy,k:bg==='night'?.35:1,kind:bg==='night'?'moon':'sun'})",
    "{const nt=bg==='night'||o.sky==='night';L.push({x:sx,y:sy,k:nt?.35:1,kind:nt?'moon':'sun'})}")
open(p,'w').write(j);print('patched',p)
