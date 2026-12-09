import json,numpy as np
from scipy import signal
from scipy.io import wavfile
SR=48000
L=json.load(open('data/lines.json'));WJ=json.load(open('data/words.json'));DUR=L['duration'];ls=[x['start'] for x in L['lines']];n=len(ls);assert n==38
sr,v=wavfile.read('data/narration.wav');v=v.astype(np.float64)
if v.ndim>1:v=v.mean(1)
if abs(v).max()>2:v/=32768
v=signal.resample_poly(v,SR//sr,1) if SR%sr==0 else signal.resample(v,int(len(v)*SR/sr))
N=int((DUR+.5)*SR);t=np.arange(N)/SR;rng=np.random.default_rng(16)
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
seq=[(0,2,Dm),(2,3,G),(3,5,Am),(5,6,C),(6,9,Em),(9,13,Dm),(13,14,Am),(14,17,C),(17,19,Dm),(19,20,G),(20,22,Am),(22,24,Em),(24,26,F),(26,29,C),(29,30,F),(30,31,Am),(31,32,Dm),(32,34,Em),(34,35,F),(35,38,Am)]
for a,b,ch in seq:pad(ch,sb(a),sb(b),.05,1.2,1.2)
plucks(sb(3),sb(5),.9,.03,1);plucks(sb(9),sb(13),.9,.03,2);plucks(sb(22),sb(24),1.0,.03,1);plucks(sb(29),sb(34),.9,.03,2);plucks(sb(36),DUR,.6,.05,1)
A=at9
def steps(a,b,gap,f,g):
    for s0 in np.arange(a,b,gap):thump(s0,f,g,.14)
def A(line,word,nth=0,d=0.0):
    try:return at9(line,word,nth)
    except Exception:return sb(line)+d
def chimes(fs,s0,gap,sc,g):
    for k,f in enumerate(fs):bell(f,s0+k*gap,sc,g)
steps=lambda a,b,gap,f,g:[thump(s0,f,g,.14) for s0 in np.arange(a,b,gap)]
chimes((587.3,740,880,1174.7),A(1,'story'),.35,2.4,.035)
bell(165,A(3,'brothers'),1.6,.04)
steps(A(4,'set'),A(4,'set')+2.2,.4,70,.03);bell(196,A(4,'sacrifices'),1.6,.04)
chimes((587.3,740,880,1174.7,1480),A(5,'afraid'),.3,2.6,.045)
steps(A(6,'went'),A(6,'went')+2.0,.4,70,.03)
steps(A(7,'chariot'),A(7,'chariot')+2.4,.3,70,.03);chimes((784,988,1174.7),A(7,'wept'),.3,2.2,.035)
chimes((784,988,1174.7,1568),A(8,'die'),.25,2.4,.04)
bell(147,A(9,'old'),1.4,.04)
chimes((659.3,784,988),A(10,'blessed'),.3,2.0,.035)
bell(147,A(11,'famine'),1.8,.05);bell(165,A(11,'starving'),1.6,.04)
chimes((587.3,740,880,1174.7),A(12,'saved'),.3,2.2,.04)
bell(165,A(13,'promise'),1.8,.04);bell(196,A(13,'canaan'),1.6,.03)
bell(165,A(14,'sick'),1.8,.04)
bell(988,A(15,'kissed'),1.6,.03)
chimes((659.3,784,988),A(16,'crossed'),.3,2.0,.04)
chimes((784,988,1174.7),A(17,'know'),.3,2.2,.04)
chimes((587.3,740,880,1174.7),A(18,'twelve'),.3,2.2,.035)
chimes((784,988,1174.7,1568,1976),A(19,'king'),.2,2.8,.045)
bell(147,A(20,'gone'),2.4,.055);thump(A(20,'gone'),55,.08,.4)
bell(165,A(21,'wept'),1.8,.04)
steps(A(22,'procession'),A(22,'procession')+3.6,.4,70,.03);bell(196,A(22,'buried'),1.8,.04)
bell(147,A(23,'worry'),1.6,.05)
bell(165,A(24,'servants'),1.6,.04)
chimes((784,988,1174.7,1568,1976),A(25,'good'),.2,2.8,.05)
chimes((659.3,784,988),A(26,'kindly'),.3,2.0,.035)
bell(196,A(27,'hundred'),1.6,.03)
chimes((587.3,740,880,1174.7),A(28,'promise'),.3,2.4,.04);bell(147,A(28,'coffin'),2.2,.05)
for k,s0 in enumerate(np.arange(sb(30)+1,sb(33),3.2)):bell([587.3,740,880,987.8][k%4],s0,1.6,.03)
chimes((659.3,784,988,1318.5),A(34,'goes'),.25,2.2,.04)
for s0 in np.sort(rng.uniform(sb(35),sb(36),int((sb(36)-sb(35))*1.6))):burst(s0,.06,1500,5000,.09)
for f,s0 in((587.3,sb(36)+.5),(880,sb(36)+.7),(1174.7,sb(37)+1)):bell(f,s0,1.1,.045)
out+=lp(nz,900)*win(0,sb(2),1,1)*.02
out*=(1-sm(DUR-2,DUR+.4,t))
V=np.zeros(N);V[:len(v)]=v[:N];w=int(.2*SR);c=np.cumsum(np.abs(V));env=np.zeros(N);env[w:]=(c[w:]-c[:-w])/w;env=np.roll(env,-w//2);env=np.clip(env/(np.percentile(env,95)+1e-9),0,1);out*=1-.55*env
mix=V/(abs(V).max()+1e-9)*.9+out/(abs(out).max()+1e-9)*.5;mix/=max(1,abs(mix).max()/.95)
wavfile.write('data/mix.wav',SR,(np.stack([mix,mix],1)*32767).astype(np.int16));print('audio ok',DUR)
