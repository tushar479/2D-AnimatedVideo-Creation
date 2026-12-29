#!/usr/bin/env python3
"""acttest4.py name1,name2,..  (or 'all')  -> /tmp/t22/<group>.jpg  contact sheet of engine 22/23 actions (4 frames each).  tests are defined in TESTS below."""
import json,sys,subprocess,os,asyncio
from PIL import Image,ImageDraw
def A(ch,x,face,**k):
    d={"char":ch,"seed":3.1,"s":1.0,"y":925,"x":x,"face":face,"aw":[[0,0]]};d.update(k);return d
TESTS={}
def T(name,actors,dur=3.0,props=None,bg='desert',**ex):TESTS[name]=(actors,dur,props or [],bg,ex)
D=lambda t0,k,d,**o:[t0,k,d,o]
T('sitdown',[A('thinMan',960,.5,do=[D(.3,'sitdown',1.0),D(2.0,'standup',.9)])])
T('lie_sleep',[A('hebWorker',960,.5,do=[D(.3,'lie',1.0,sleep=1)])])
T('fall_getup',[A('hebWorker',960,.5,do=[D(.3,'fall',.7,dir='front'),D(1.8,'getup',1.1)])])
T('stumble',[A('thinMan',960,.5,do=[D(.4,'stumble',1.4)])])
T('flee',[A('hebSlave1',[[0,500],[3,1500]],.8,do=[D(.2,'flee',2.8)])])
T('crawl',[A('thinMan',[[0,800],[3,1100]],.8,do=[D(.2,'crawl',2.8)])])
T('jump',[A('childA',960,.5,do=[D(.3,'jump',1.5,h=170)])])
T('climb',[A('hebWorker',960,.5,y=925,do=[D(.2,'climb',2.8)])])
T('pickup_put',[A('hebWorker',900,.5,do=[D(.3,'pickup',1.2,item='jar'),D(2.0,'putdown',1.0,item='jar')])])
T('handover',[A('hebMother',760,.5,hold='bread',do=[D(.4,'handover',1.6,who='hebWorker',item='bread')]),A('hebWorker',1160,-.5)])
T('shouldercarry',[A('heavyMan',960,.5,do=[D(.2,'shouldercarry',2.8,item='sack')])])
T('drag',[A('hebWorker',960,.5,do=[D(.2,'drag',2.8)])])
T('push',[A('hebWorker',900,.5,do=[D(.2,'push',2.8)])])
T('dig',[A('hebWorker',900,.5,do=[D(.2,'dig',2.8)])])
T('plant',[A('thinMan',900,.5,do=[D(.2,'plant',2.8)])])
T('reap',[A('hebWorker',800,.5,do=[D(.2,'reap',2.8)])])
T('knock',[A('thinMan',900,.5,do=[D(.2,'knock',2.0,n=3)])],props=[{"t":"door","x":1120,"y":920,"s":1.0}])
T('opencurtain',[A('hebWorker',960,.5,do=[D(.2,'opencurtain',2.4)])])
T('armaround',[A('hebWorker',800,.5,do=[D(.3,'armaround',2.2,who='thinMan')]),A('thinMan',1050,.5)])
T('hug',[A('hebMother',760,.5,do=[D(.3,'hug',2.4,who='childA')]),A('childA',1100,-.5)])
T('kiss_forehead',[A('hebMother',780,.5,do=[D(.3,'kiss',2.0,who='childA',part='forehead')]),A('childA',1060,-.5)])
T('kiss_hand',[A('thinMan',800,.5,do=[D(.3,'kiss',2.0,who='mosesOld',part='hand')]),A('mosesOld',1090,-.5)])
T('layhands',[A('mosesOld',780,.5,do=[D(.3,'layhands',2.4,who='thinMan')]),A('thinMan',1110,-.5)])
T('whisper',[A('hebWorker',800,.5,do=[D(.3,'whisper',2.2,who='thinMan')]),A('thinMan',1060,-.5)])
T('liftup',[A('mosesOld',780,.5,do=[D(.4,'liftup',2.0,who='thinMan')]),A('thinMan',1120,-.5,do=[D(0,'prostrate',0,depth=.5)])])
T('turnaway',[A('hebWorker',960,.5,do=[D(.3,'turnaway',2.4)])])
T('refuse',[A('hebWorker',960,.5,do=[D(.3,'refuse',2.4)])])

T('slaughter',[A('b3',800,.5,do=[D(.3,'slaughter',2.2)])],props=[{"t":"sheep","x":1100,"y":925,"s":1.0}])
T('lightfire',[A('hebWorker',860,.5,do=[D(.2,'lightfire',2.6)])])
T('shofar',[A('thinMan',900,.5,do=[D(.2,'shofar',2.6)])])
T('play_harp',[A('hebWorker',900,.5,do=[D(.2,'play',2.6,item='harp')])])
T('play_timbrel',[A('girlA',900,.5,do=[D(.2,'play',2.6,item='timbrel')])])
T('write',[A('thinMan',900,.5,do=[D(.2,'write',2.6)])])
T('eat',[A('hebWorker',900,.5,do=[D(.2,'eat',2.6,item='bread')])])
T('drink',[A('hebWorker',900,.5,do=[D(.2,'drink',2.6,item='cup')])])
T('washfeet',[A('thinMan',800,.5,do=[D(.3,'washfeet',2.4,who='mosesOld')]),A('mosesOld',1090,-.5)])
T('breakbread',[A('thinMan',900,.5,do=[D(.2,'breakbread',2.8)])])
T('heal',[A('thinMan',900,.5,spots=1,do=[D(.3,'heal',2.4)])])
T('bleed',[A('hebWorker',900,.5,do=[D(.2,'bleed',2.6,part='head')])])
T('sweat',[A('hebWorker',900,.5,do=[D(.2,'sweat',2.6)])])
T('shiver',[A('hebWorker',900,.5,do=[D(.2,'shiver',2.6)])])
T('laugh',[A('hebWorker',900,.5,do=[D(.2,'laugh',2.6)])])
T('nod_shake',[A('hebWorker',800,.5,do=[D(.2,'nod',1.2,n=2),D(1.6,'headshake',1.2,n=2)])])
T('flybird',[A('thinMan',700,.5)],props=[{"t":"flybird","x":0,"y":0,"s":1.0,"white":1,"arc":60,"path":[[0,900,500],[3,1700,260]]}])
T('sparks_smoke',[A('hebWorker',700,.5)],props=[{"t":"sparks","x":1200,"y":900,"s":1.0},{"t":"smoke","x":1500,"y":900,"s":1.0}])

G=lambda n,**k:T('g_'+n,[A('hebWorker',900,.5,gest=[[.2,n,2.4]],**k)])
for _g in 'clap wipetears scratchhead handtoear shadeeyes armsfolded facepalm dismiss beatbreast handforehead wipebrow stretch holdbelly salute pointself shush smackfist'.split():G(_g)
for _e in 'guilt jealousy embarrassed bored confused longing contempt despair numb amused anxious excited disbelief defiant joy+grief fear+resolve anger+shame'.split():
    T('e_'+_e,[A('thinMan',900,.5,emo=[[.1,_e,1]],zoom=1)],dur=1.6)
P=lambda n,pp,**k:T('p_'+n,[A('thinMan',620,.5)],props=pp,**k)
P('animals',[{"t":"goat","x":1000,"y":925,"s":1},{"t":"horse","x":1300,"y":925,"s":1},{"t":"lion","x":1600,"y":925,"s":1}])
P('objects',[{"t":"millstone","x":1000,"y":925,"s":1},{"t":"plow","x":1250,"y":925,"s":1},{"t":"loom","x":1500,"y":925,"s":1},{"t":"table","x":1750,"y":925,"s":1}])
P('objects2',[{"t":"net","x":1000,"y":925,"s":1},{"t":"stool","x":1200,"y":925,"s":1},{"t":"lamp","x":1350,"y":925,"s":1},{"t":"winepress","x":1550,"y":925,"s":1},{"t":"palm","x":1800,"y":925,"s":1}])
P('built',[{"t":"city","x":1100,"y":700,"s":.8,"w":1400},{"t":"wall","x":1100,"y":925,"s":.8,"w":600},{"t":"gate","x":1650,"y":925,"s":.8}])
P('land',[{"t":"mountain","x":1100,"y":720,"s":1,"snow":1},{"t":"fish","x":1500,"y":820,"s":1},{"t":"water","x":960,"y":880,"s":1}])
P('weather',[{"t":"storm","k":1},{"t":"rain","k":1},{"t":"lightning","at":[0.3,1.2],"bx":[800,1300]},{"t":"windlines","k":1}])

FC='goliath dwarfman miriamOld maryYoung kingWise kingShep pharaohDbl highPriest shepBoy beggarBlind mournerSack widow bride fisherman romanSoldier philistine nazirite hasidElder tradeWomanTat angelWing'.split()
for _c in FC:T('f_'+_c,[A(_c,900,.5)],dur=1.6)
def LU(name,chars):T('l_'+name,[A(c,260+i*200,.5,s=.9) for i,c in enumerate(chars)],dur=1.6)
LU('a',['goliath','dwarfman','pregWoman','angelWing','kingWise','kingShep','pharaohDbl','highPriest','widow'])
LU('b',['shepBoy','beggarBlind','mournerSack','bride','fisherman','romanSoldier','philistine','nazirite','hasidElder'])
T('s_sil',[A('moses',700,.5),A('aaron',1000,-.5)],dur=2.0,sil={"sun":[1300,560]})
T('s_dusk_fire',[A('hebWorker',800,.5),A('thinMan',1000,-.5)],dur=2.0,grade='dusk',fire={"x":900,"y":900,"k":1})
T('s_night',[A('hebWorker',900,.5)],dur=2.0,grade='night',fire={"x":1100,"y":900,"k":1},props=[{"t":"sparks","x":1100,"y":900,"s":1}])
T('s_rack',[A('hebWorker',900,.5)],dur=2.0,rack=[[0,0],[2,12]],drift={"z":.15,"x":40})
T('s_diag1',[],dur=2.0,props=[{"t":"ftree","x":0,"y":0,"s":1,"nodes":[["Abraham",960,200,-1],["Isaac",640,420,0],["Ishmael",1280,420,0],["Jacob",480,640,1],["Esau",800,640,1]]}])
T('s_diag2',[],dur=2.4,props=[{"t":"timeline","x":0,"y":0,"s":1,"x0":200,"x1":1720,"y":540,"marks":[[0,"Creation"],[.3,"Flood"],[.6,"Abraham"],[1,"Exodus"]],"t0":.2,"dur":1.8},{"t":"counter","x":960,"y":200,"s":1,"from":0,"to":603550,"t0":.2,"dur":1.8,"label":"men of war"}])
T('s_diag3',[],dur=2.4,props=[{"t":"routemap","x":0,"y":0,"s":1,"pts":[[300,700,"Ur"],[700,520,"Haran"],[1100,640,"Canaan"],[1500,820,"Egypt"]],"t0":.2,"dur":2},{"t":"fitcard","x":960,"y":160,"s":1,"text":"The Longest Journey of Abraham's Life","w":1500,"h":190}])
T('s_light',[A('moses',700,.5)],dur=2.0,props=[{"t":"lightfig","x":1200,"y":920,"s":1}])
T('s_ride_horse',[A('philistine',1000,.5,y=925-205,s=1.0)],dur=1.6,props=[{"t":"horse","x":1000,"y":925,"s":1.0}])
T('s_ride_camel',[A('maryYoung',1000,.5,y=925-215,s=1.0)],dur=1.6,props=[{"t":"camel","x":1000,"y":925,"s":1.7}])
T('s_ride_donkey',[A('maryYoung',1000,.5,y=925-125,s=1.0)],dur=1.6,props=[{"t":"donkey","x":1000,"y":925,"s":1.5}])
async def main(names,pref):
    from playwright.async_api import async_playwright
    sc=[];t=0.0
    for n in names:
        ac,dur,props,bg,ex=TESTS[n];sc.append({**ex,"t0":t,"dur":dur,"n0":t,"nocut":1,"bg":bg,"opt":{},"props":props,"cam":({"z":3.0,"x":-60,"y":-130} if n.startswith(("e_","f_")) else {}),"actors":json.loads(json.dumps(ac))});t+=dur+.2
    json.dump({"scenes":sc},open('/home/claude/proto/t22.json','w'))
    os.makedirs('/tmp/t22',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1920,'height':1080})
        pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8766/engine_full.html?day=t22.json&words=words_day27.json');await pg.wait_for_function('window.ENG&&window.ENG.ready',timeout=60000)
        W,H=480,270;sheet=Image.new('RGB',(W*4,H*len(names)))
        for i,n in enumerate(names):
            s=sc[i]
            for j,f in enumerate((.12,.35,.6,.88)):
                await pg.evaluate(f'ENG.render({s["t0"]+s["dur"]*f})');await pg.screenshot(path='/tmp/t22/_f.jpg',type='jpeg',quality=72)
                im=Image.open('/tmp/t22/_f.jpg').resize((W,H));sheet.paste(im,(j*W,i*H))
            ImageDraw.Draw(sheet).text((6,i*H+4),n,fill=(255,255,0))
        sheet.save(f'/tmp/t22/{pref}.jpg');await b.close()
T('f_beardtalk',[A('abraham',1000,.5,talk=[[0,9]])],dur=2.0)
T('s_space',[A('abraham',930,.5),A('jacobM',990,-.5)],dur=1.2)
T('s_ride_camel2',[A('maryYoung',1000,.5,y=925-205,s=1.0)],dur=1.6,props=[{"t":"camel","x":1000,"y":925,"s":1.7}])
T('s_combo',[A('hasidElder',700,.6,talk=[[0,9]],gest=[[.3,'beatbreast',1.5]],ft={'mark':'smudge'}),A('goliath',1300,-.6,s=1.0,emo=[[.2,'contempt',1]]),A('shepBoy',1000,.2,emo=[[.2,'defiant',1]],y=925)],dur=2.0,props=[{"t":"mountain","x":1500,"y":760,"s":1.2,"snow":1},{"t":"horse","x":300,"y":925,"s":1.0},{"t":"palm","x":120,"y":900,"s":1.0}],grade='dusk',fire={'x':1000,'y':900,'k':1},drift={'z':.08,'x':40,'y':0},rack=[[0,0],[1,6]])
names=list(TESTS) if sys.argv[1]=='all' else sys.argv[1].split(',')
asyncio.run(main(names,sys.argv[2] if len(sys.argv)>2 else 'sheet'))
