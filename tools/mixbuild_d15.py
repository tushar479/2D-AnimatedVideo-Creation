import json,numpy as np
from scipy import signal
from scipy.io import wavfile
SR=48000
L=json.load(open('data/lines.json'));WJ=json.load(open('data/words.json'));DUR=L['duration'];ls=[x['start'] for x in L['lines']];n=len(ls);assert n==37
sr,v=wavfile.read('data/narration.wav');v=v.astype(np.float64)
if v.ndim>1:v=v.mean(1)
if abs(v).max()>2:v/=32768
v=signal.resample_poly(v,SR//sr,1) if SR%sr==0 else signal.resample(v,int(len(v)*SR/sr))
N=int((DUR+.5)*SR);t=np.arange(N)/SR;rng=np.random.default_rng(15)
def sm(a,b,x):y=np.clip((x-a)/(b-a),0,1);return y*y*(3-2*y)
def win(a,b,fi=1.5,fo=1.5):return sm(a,a+fi,t)*(1-sm(b-fo,b,t))
B=[0]+[(L['lines'][i-1]['end']+ls[i])/2 for i in range(1,n)]+[DUR]
sb=lambda i:B[i]
out=np.zeros(N);nz=rng.standard_normal(N)
def lp(x,f):b,a=signal.butter(2,f/(SR/2),'low');return signal.lfilter(b,a,x)
def band(x,f0,f1):b,a=signal.butter(2,[f0/(SR/2),f1/(SR/2)],'band');return signal.lfilter(b,a,x)
def tone(f):return np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t+1)+.18*np.sin(2*np.pi*3.01*f*t)
def pad(ch,a,b,g=.05,fi=2,fo=2):
    env=win(a,b,fi,fo)
    for k,f in enumerate(ch):out.__iadd__(tone(f)*env*g*(1+.15*np.sin(2*np.pi*(.2+.05*k)*t)))

def bell(f,s0,sc,g):
    i0=int(s0*SR);i1=min(N,i0+int(4*SR))
    if i0>=N:return
    tt=np.arange(i1-i0)/SR;out[i0:i1]+=np.sin(2*np.pi*f*(tt+s0))*np.exp(-tt*sc)*g
pent=[293.7,329.6,370,440,493.9,587.3]
def plucks(a,b,gap,g,off=0):
    for k,s0 in enumerate(np.arange(a,b,gap)):
        f=pent[(k*3+1+off)%6];i0=int(s0*SR);i1=min(N,i0+int(1.2*SR))
        if i0>=N:break
        tt=np.arange(i1-i0)/SR;e=np.exp(-tt*5);out[i0:i1]+=(np.sin(2*np.pi*f*(tt+s0))*e*g+np.sin(2*np.pi*2*f*(tt+s0))*e*g*.25)

def at8(line,word,nth=0):
    v=wt(line,word,nth)
    if v is None:raise Exception(f'{line} {word}')
    return v
def wt(line,word,nth=0):
    import re;c=0
    for w in WJ:
        if w['line']==line and re.sub(r"[^a-z']","",w['w'].lower())==word:
            if c==nth:return w['s']
            c+=1
    return None
def burst(s0,d,f0,f1,g):
    i0=int(s0*SR);i1=min(N,i0+int(d*SR))
    if i0>=N or i1<=i0:return
    x=band(nz[i0:i1].copy(),f0,f1)*np.exp(-np.arange(i1-i0)/SR*(5/d));out[i0:i1]+=x*g
def thump(s0,f,g,d=.5):
    i0=int(s0*SR);i1=min(N,i0+int(d*SR))
    if i0>=N:return
    tt=np.arange(i1-i0)/SR;out[i0:i1]+=np.sin(2*np.pi*f*tt)*np.exp(-tt*9)*g

def at9(line,word,nth=0):
    import re
    c=0
    for w in WJ:
        if w['line']==line and re.sub(r"[^a-z']","",w['w'].lower())==word:
            if c==nth:return w['s']
            c+=1
    raise Exception(f'{line} {word}')

def at9(line,word,nth=0):
    import re;c=0
    for w in WJ:
        if w['line']==line and re.sub(r"[^a-z']","",w['w'].lower())==word:
            if c==nth:return w['s']
            c+=1
    raise Exception(f'{line} {word}')
Am=[110,164.8,220,261.6];C=[130.8,196,261.6,329.6];G=[98,196,246.9,392];Dm=[146.8,174.6,220,293.7];Em=[164.8,196,246.9,329.6];F=[87.3,174.6,220,261.6]
seq=[(0,2,Dm),(2,3,G),(3,5,Am),(5,9,C),(9,12,Dm),(12,16,Em),(16,19,Dm),(19,23,Am),(23,26,C),(26,28,G),(28,29,C),(29,30,F),(30,31,Am),(31,32,Dm),(32,34,Em),(34,35,F),(35,37,Am)]
for a,b,ch in seq:pad(ch,sb(a),sb(b),.05,1.2,1.2)

plucks(sb(3),sb(5),.9,.03,1);plucks(sb(10),sb(14),.9,.03,2);plucks(sb(22),sb(28),1.0,.03,1);plucks(sb(29),sb(33),.9,.03,2);plucks(sb(35),DUR,.6,.05,1)
A=at9
def steps(a,b,gap,f,g):
    for s0 in np.arange(a,b,gap):thump(s0,f,g,.14)

def A(line,word,nth=0,d=0.0):
    try:return at9(line,word,nth)
    except Exception:return sb(line)+d
def chimes(fs,s0,gap,sc,g):
    for k,f in enumerate(fs):bell(f,s0+k*gap,sc,g)
steps=lambda a,b,gap,f,g:[thump(s0,f,g,.14) for s0 in np.arange(a,b,gap)]
chimes((587.3,740,880,1174.7),A(1,'power'),.35,2.4,.035)
bell(147,A(3,'famine'),2.2,.05)
bell(196,A(4,'sent'),1.4,.04)
for k,f in enumerate((587.3,659.3,740)):bell(f,A(5,'bowed')+k*.3,2.0,.035)
bell(147,A(6,'spies'),1.4,.05);thump(A(6,'spies'),60,.09,.3)
bell(165,A(8,'prison'),1.6,.04);thump(A(8,'prison'),55,.09,.3)
bell(165,A(9,'wept'),1.8,.04)
chimes((1318.5,1568,1976),A(10,'silver'),.12,1.4,.03)
chimes((1318.5,1568),A(11,'silver'),.12,1.3,.03);bell(147,A(11,'hearts'),1.4,.05)
bell(147,A(12,'no'),1.6,.05)
chimes((659.3,784,988),A(13,'agreed'),.3,2.0,.03);chimes((1318.5,1568,1976),A(13,'gifts'),.12,1.3,.025)
chimes((784,988,1174.7),A(14,'moved'),.3,2.2,.035)
chimes((659.3,784,988),A(15,'peace'),.3,2.0,.03)
chimes((1046.5,1318.5,1568),A(16,'five'),.2,1.6,.03)
bell(196,A(17,'cup'),1.2,.04);bell(1568,A(17,'sack'),1.2,.03)
steps(A(18,'chased'),A(18,'chased')+1.8,.3,70,.03);bell(147,A(18,'tore'),1.4,.05)
bell(165,A(19,'slave'),1.8,.04)
bell(988,A(20,'wept'),1.8,.035)
burst(A(21,'joseph'),.35,2000,6000,.04);chimes((784,988,1174.7,1568,1976),A(21,'joseph'),.12,2.4,.045)
chimes((587.3,740,880,1174.7),A(22,'god'),.35,2.4,.04)
chimes((784,988,1174.7),A(23,'kissed'),.3,2.2,.035)
chimes((1046.5,1318.5,1568,1976),A(24,'pharaoh'),.2,2.0,.03)
steps(A(24,'wagons'),A(24,'wagons')+2.4,.4,70,.03);steps(A(25,'wagons'),A(25,'wagons')+2.4,.4,70,.03)
chimes((784,988,1174.7,1568),A(25,'alive'),.2,2.2,.04)
chimes((587.3,740,880,1174.7,1480),A(26,'enough'),.3,2.6,.045)
chimes((659.3,784,988,1318.5),A(27,'table'),.25,2.2,.04)
for k,s0 in enumerate(np.arange(sb(29)+1,sb(32),3.2)):bell([587.3,740,880,987.8][k%4],s0,1.6,.03)
for s0 in np.sort(rng.uniform(sb(34),sb(35),int((sb(35)-sb(34))*1.6))):burst(s0,.06,1500,5000,.09)
for f,s0 in((587.3,sb(35)+.5),(880,sb(35)+.7),(1174.7,sb(36)+1)):bell(f,s0,1.1,.045)
out+=lp(nz,900)*win(0,sb(2),1,1)*.02
out*=(1-sm(DUR-2,DUR+.4,t))
V=np.zeros(N);V[:len(v)]=v[:N];w=int(.2*SR);c=np.cumsum(np.abs(V));env=np.zeros(N);env[w:]=(c[w:]-c[:-w])/w;env=np.roll(env,-w//2);env=np.clip(env/(np.percentile(env,95)+1e-9),0,1);out*=1-.55*env
mix=V/(abs(V).max()+1e-9)*.9+out/(abs(out).max()+1e-9)*.5;mix/=max(1,abs(mix).max()/.95)
wavfile.write('data/mix.wav',SR,(np.stack([mix,mix],1)*32767).astype(np.int16));print('audio ok',DUR)
