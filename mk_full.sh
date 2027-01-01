cd "$(dirname "$0")"
python3 - <<'PY'
import os
h=open('engine.html').read()
i=h.rindex('</script>')
files=[f for f in ('engine2.js','engine3_night.js','engine4_cinema.js','engine5_sinai.js','engine6_tabernacle.js','engine7_acting.js','engine8_places.js','engine9_priest.js','engine10_motion.js','engine11_calf.js','engine12_actions.js','engine13_intent.js','engine14_build.js','engine15_work.js','engine16_polish.js','engine17_offer.js','engine18_acting2.js','engine19_actions.js','engine20_weight.js','engine21_tear.js','engine22_actions2.js','engine22_draw.js','engine23_bible.js','engine24_gest.js','engine25_world.js','engine26_faces.js','engine27_scene.js','engine28_lip.js','engine29_fix.js','engine30_look.js') if os.path.exists(f)]
parts=[open(f).read() for f in files]
open('engine_full.html','w').write(h[:i]+'\n'+'\n'.join(parts)+'\n'+h[i:])
print('built engine_full.html from',files)
PY
