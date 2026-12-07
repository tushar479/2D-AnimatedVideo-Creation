import json,numpy as np
from scipy import signal
from scipy.io import wavfile
SR=48000
L=json.load(open('data/lines.json'));WJ=json.load(open('data/words.json'));DUR=L['duration'];ls=[x['start'] for x in L['lines']];n=len(ls);assert n==35
sr,v=wavfile.read('data/narration.wav');v=v.astype(np.float64)
if v.ndim>1:v=v.mean(1)
if abs(v).max()>2:v/=32768
v=signal.resample_poly(v,SR//sr,1) if SR%sr==0 else signal.resample(v,int(len(v)*SR/sr))
N=int((DUR+.5)*SR);t=np.arange(N)/SR;rng=np.random.default_rng(19)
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

seq=[(0,2,Dm),(2,3,G),(3,4,Am),(4,7,Dm),(7,8,Am),(8,9,Dm),(9,10,Em),(10,13,C),(13,14,Dm),(14,16,Em),(16,17,G),(17,19,Am),(19,21,Dm),(21,23,G),(23,25,Em),(25,26,C),(26,27,G),(27,30,Dm),(30,31,F),(31,32,Am),(32,33,Dm),(33,35,F)]
for a,b,ch in seq:pad(ch,sb(a),sb(b),.05,1.2,1.2)
plucks(sb(3),sb(4),.9,.03,1);plucks(sb(10),sb(13),.9,.03,2);plucks(sb(27),sb(30),.9,.03,2);plucks(sb(33),DUR,.6,.05,1)
def A(line,word,nth=0,d=0.0):
    try:return at9(line,word,nth)
    except Exception:return sb(line)+d
steps=lambda a,b,gap,f,g:[thump(s0,f,g,.14) for s0 in np.arange(a,b,gap)]
def chimes(fs,s0,gap,sc,g):
    for k,f in enumerate(fs):bell(f,s0+k*gap,sc,g)

thump(A(0,'morning'),55,.1,.5);chimes((587.3,740,880,1174.7),A(0,'free'),.3,2.4,.04)
bell(147,A(1,'sea'),1.8,.04)
for s0 in np.arange(A(4,'locusts'),A(4,'locusts')+2.5,.07):burst(s0,.05,2500,5500,.03)
for s0 in np.arange(A(5,'clouds'),A(5,'clouds')+4.5,.06):burst(s0,.05,2500,5500,.035)
burst(A(5,'wind'),1.2,150,900,.08)
bell(131,A(6,'sinned'),2.0,.05);burst(A(6,'swept'),1.4,200,1500,.1)
thump(A(7,'darkness'),45,.14,.9);bell(98,A(7,'darkness'),3.0,.06);chimes((784,988,1174.7),A(7,'light'),.3,2.2,.04)
bell(131,A(8,'die'),2.0,.05)
thump(A(9,'midnight'),50,.12,.8);bell(110,A(9,'cry'),2.4,.05)
chimes((659.3,784,988),A(10,'lamb'),.3,2.2,.04);bell(131,A(10,'blood'),2.0,.045)
chimes((784,988,1174.7,1568),A(12,'pass'),.3,2.4,.045)
thump(A(13,'midnight'),48,.16,1.0);burst(A(13,'midnight'),.6,60,400,.14);bell(98,A(13,'cry'),2.6,.06);chimes((659.3,784,988),A(13,'safe'),.3,2.2,.04)
steps(A(15,'six'),A(15,'six')+3.0,.5,70,.03);chimes((587.3,740,880),A(15,'bones'),.3,2.2,.035)
chimes((659.3,784,988,1318.5),A(16,'cloud'),.3,2.4,.04);burst(A(16,'fire'),.8,200,1200,.07)
steps(A(17,'chariots'),A(17,'chariots')+2.5,.22,85,.04)
bell(131,A(18,'trapped'),2.2,.05)
chimes((659.3,784,988),A(19,'stand'),.3,2.2,.04);chimes((784,988,1174.7,1568),A(19,'fight'),.3,2.4,.045)
burst(A(21,'wind'),2.0,150,900,.08);thump(A(21,'split'),42,.16,1.0);burst(A(21,'split'),1.0,80,1500,.14)
chimes((587.3,740,880,1174.7),A(22,'walked'),.3,2.6,.04)
steps(A(23,'stuck'),A(23,'stuck')+1.5,.25,65,.05);bell(147,A(23,'run'),1.8,.05)
burst(A(24,'rushed'),2.5,60,900,.2);thump(A(24,'rushed'),40,.16,1.2);bell(98,A(24,'left'),3.0,.05)
chimes((587.3,740,880,1174.7,1480),A(25,'believed'),.25,2.8,.045)
for k,s0 in enumerate(np.arange(sb(30)+1,sb(32),3.2)):bell([587.3,740,880,987.8][k%4],s0,1.6,.03)
chimes((659.3,784,988,1318.5),A(31,'never'),.25,2.2,.04)
for s0 in np.sort(rng.uniform(sb(33),sb(34),int((sb(34)-sb(33))*1.6))):burst(s0,.06,1500,5000,.09)
for f,s0 in((587.3,sb(34)+.5),(880,sb(34)+.7),(1174.7,sb(34)+1.5)):bell(f,s0,1.1,.045)
out+=lp(nz,900)*win(0,sb(2),1,1)*.02
out*=(1-sm(DUR-2,DUR+.4,t))
V=np.zeros(N);V[:len(v)]=v[:N];w=int(.2*SR);c=np.cumsum(np.abs(V));env=np.zeros(N);env[w:]=(c[w:]-c[:-w])/w;env=np.roll(env,-w//2);env=np.clip(env/(np.percentile(env,95)+1e-9),0,1);out*=1-.55*env
mix=V/(abs(V).max()+1e-9)*.9+out/(abs(out).max()+1e-9)*.5;mix/=max(1,abs(mix).max()/.95)
wavfile.write('data/mix.wav',SR,(np.stack([mix,mix],1)*32767).astype(np.int16));print('audio ok',DUR)
