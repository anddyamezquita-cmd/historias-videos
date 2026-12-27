import numpy as np,soundfile as sf,librosa
from scenes import ORD,ST,END,cue
SR=44100;N=int(END*SR);rng=np.random.default_rng(1);t=np.arange(N)/SR
from scipy.signal import butter,sosfilt,fftconvolve
def flt(x,f,k):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
mus=np.zeros(N);fx=np.zeros(N)
def add(b,x,at,g=1):
    i=int(at*SR)
    if i<0 or i>=N:return
    n=min(len(x),N-i);b[i:i+n]+=x[:n]*g
# drone
for f,a in((55,.5),(55.4,.4),(82.4,.22),(110.3,.14),(116.5,.05)):mus+=a*np.sin(2*np.pi*f*t+rng.random()*6)*(1+.3*np.sin(2*np.pi*t*.07+f))
mus+=flt(rng.standard_normal(N),[200,700],'band')*.12*(1+.6*np.sin(2*np.pi*t*.11));mus*=.16
def koto(f,d=2.2):
    p=int(SR/f);n=int(d*SR);y=np.zeros(n);b=rng.uniform(-1,1,p);b=np.convolve(b,np.ones(4)/4,'same')
    for i in range(0,n,p):
        m=min(p,n-i);y[i:i+m]=b[:m];b=.996*(.5*b+.5*np.roll(b,1))
    return y*np.exp(-np.arange(n)/SR*1.3)
S=[220,233.08,293.66,329.63,349.23,440,466.16,587.33]
seq=[5,4,3,1,0,None,3,1, 5,6,5,3,4,None,1,0];K={i:koto(S[i]) for i in range(8)}
beat=.56;i=0;x=0.
calm=[(ST['reveal'],ST['name'])]
while x<END:
    s=seq[i%16]
    if s is not None and not any(a<x<b for a,b in calm):add(mus,K[s],x,.17 if i%4 else .24)
    i+=1;x+=beat
def thump(f=52,d=.35):
    q=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*q+18*(1-np.exp(-q*18))/18))*np.exp(-q*11)
x=ST['far']
while x<END:   # heartbeat / pulse
    fast=ST['ask']<x<ST['name'] or ST['you']<x<ST['cta'];add(mus,thump(),x,.42);add(mus,thump(48),x+.2,.28);x+=.62 if fast else 1.12
def whoosh(d=.42):
    n=int(d*SR);e=np.sin(np.linspace(0,np.pi,n))**2;return flt(rng.standard_normal(n),[500,3800],'band')*e
def popn():
    q=np.arange(int(.09*SR))/SR;return np.sin(2*np.pi*(420*q+2600*q*q))*np.exp(-q*38)
def boom():
    q=np.arange(int(1.6*SR))/SR;return np.sin(2*np.pi*(38*q+3*(1-np.exp(-q*9))))*np.exp(-q*2.6)+flt(rng.standard_normal(len(q)),900,'low')*np.exp(-q*9)*.8
def sting():
    q=np.arange(int(1.3*SR))/SR;return sum(np.sin(2*np.pi*f*q*(1+.004*np.sin(2*np.pi*6*q))) for f in(622,659,932,988,1319))*np.exp(-q*2.4)*.16
def slash():
    q=np.arange(int(.6*SR))/SR;return flt(rng.standard_normal(len(q)),[3000,9000],'band')*np.exp(-q*14)+.35*(np.sin(2*np.pi*3150*q)+np.sin(2*np.pi*4270*q))*np.exp(-q*7)
for k in ORD[1:]:add(fx,whoosh(),ST[k]-.21,.33)
for s,w,n,o in [('hook','bonita',0,0),('hook','no',0,0),('hook','Al',0,.15),('street','Japón',0,0),('street','1979',0,0),('far','abrigo',0,0),('far','pelo',0,0),('ask','Soy',0,0),('yes','sí',0,0),('rules','Si',0,0),('rules','Si',1,0),('run','cien',0,0),('samurai','infiel',0,0),('samurai','bonita',0,0),('map','Gifu',0,0),('map','unos',0,0),('map','todo',0,0),('patrol','patrullando',0,0),('patrol','nunca',0,0),('escape','sí',0,0),('escape','ni',0,0),('escape','más',0,0),('escape','huir',0,0),('escape','Otro',0,0),('escape','caramelos',0,0),('you','esta',0,0),('you','piensa',0,0),('cta','Qué',0,0),('cta','La',0,0)]:add(fx,popn(),ST[s]+cue(s,w,n)+o-.03,.3)
add(fx,boom(),0,.55);add(fx,sting(),0,.5)
b=ST['reveal']+cue('reveal','boca')-.05;add(fx,boom(),b,.8);add(fx,sting(),b,.95)
r=whoosh(1.2);add(fx,r*np.linspace(0,1,len(r))**2,b-1.2,.6)
add(fx,boom(),ST['run']+cue('run','delante')-.05,.6);add(fx,sting(),ST['run']+cue('run','delante')-.05,.45)
add(fx,boom(),ST['name'],.55);add(fx,slash(),ST['samurai']+cue('samurai','cortó')-.05,.5);add(fx,boom(),ST['map']+cue('map','miedo')-.05,.4)
v,_=librosa.load('voice.wav',sr=SR);v=flt(v,75,'high');v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=v/np.abs(v).max();v=np.tanh(v*1.9)/np.tanh(1.9)
env=np.sqrt(flt(v*v,3,'low').clip(0));duck=1-.45*np.clip(env/.18,0,1)
ir=rng.standard_normal(int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR*6);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(mus*.6+fx*.3,ir)[:N]
f=np.ones(N);n=int(.15*SR);f[-n:]=np.linspace(1,0,n)
out=np.stack([v*.8+duck*(mus+.35*wet)*1.0+fx*.6,v*.8+duck*(mus+.35*np.roll(wet,500))+fx*.6],1)*f[:,None]
sf.write('mix.wav',out/np.abs(out).max()*.95,SR)
