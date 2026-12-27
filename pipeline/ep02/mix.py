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
S=[110,164.81,220,261.63,329.63,207.65,246.94,146.83,174.61,293.66]
seq=[0,3,4,0,2,3, 7,8,9,7,8,2, 1,5,6,1,6,4, 0,3,4,0,2,None];K={i:koto(S[i]) for i in range(10)}
beat=.46;i=0;x=0.
calm=[(ST['cry']+cue('cry','Y'),ST['love'])]
while x<END:
    s=seq[i%24]
    if s is not None and not any(a<x<b for a,b in calm):add(mus,K[s],x,.13 if i%3 else .22)
    i+=1;x+=beat
def thump(f=52,d=.35):
    q=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*q+18*(1-np.exp(-q*18))/18))*np.exp(-q*11)
x=ST['cry']
while x<END:   # heartbeat / pulse
    fast=ST['rule']<x<ST['codex'] or ST['you']<x<ST['cta'];add(mus,thump(),x,.42);add(mus,thump(48),x+.2,.28);x+=.62 if fast else 1.12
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
for s,w,n,o in [('town','México',0,0),('town','época',0,0),('town','todos',0,0),('cry','blanco',0,0),('love','dos',0,0),('love','abandonó',0,0),('river','dolor',0,0),('river','tarde',0,0),('curse','cada',0,0),('kids','abuelos',0,0),('kids','acerques',0,0),('kids','uno',0,0),('rule','Si',0,0),('rule','Pero',0,.1),('codex','Códice',0,0),('codex','siglo',0,0),('codex','antes',0,0),('codex','Hijitos',0,0),('codex','presagio',0,0),('codex','Cihuacóatl',0,0),('you','llanto',0,0),('you','mires',0,0),('cta','En',0,0),('cta','Escríbelo',0,0)]:add(fx,popn(),ST[s]+cue(s,w,n)+o-.03,.3)
def wail(d=2.4,f0=560):
    n=int(d*SR);q=np.arange(n)/n;f=f0*(1+.28*np.sin(np.pi*q**.7)-.25*q)*(1+.02*np.sin(2*np.pi*5.5*np.arange(n)/SR)*q)
    ph=2*np.pi*np.cumsum(f)/SR;w=np.sin(ph)+.45*np.sin(2*ph)+.2*np.sin(3*ph)+flt(rng.standard_normal(n),[600,1800],'band')*.3
    w*=np.sin(np.pi*q)**.8;r=rng.standard_normal(int(1.8*SR))*np.exp(-np.arange(int(1.8*SR))/SR*2.8);r/=np.sqrt((r**2).sum());o=fftconvolve(w,r);return (w@w)**.5/(o@o)**.5*o*.7+np.pad(w,(0,len(o)-n))*.3
def bell(f=196):
    q=np.arange(int(3*SR))/SR;return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*z) for k,a,z in((1,.8,1.1),(2.0,.5,1.6),(2.4,.45,2),(3.0,.3,2.6),(4.5,.2,4)))
def splash():
    n=int(1.5*SR);return flt(rng.standard_normal(n),[300,2500],'band')*np.exp(-np.arange(n)/SR*3)
wv=wail();add(fx,wv,0,.2);add(fx,wail(1.8,600),ST['cry']+cue('cry','Y')+.45,.26);add(fx,wail(2.4,500),ST['cry']+cue('cry','hijos')+.35,.42)
for tt,g in((ST['town']+cue('town','viene')-.2,.12),(ST['curse']+cue('curse','noche')+.2,.3),(ST['rule']+cue('rule','cerca'),.24),(ST['rule']+cue('rule','Pero')+.3,.07),(ST['codex']+cue('codex','lloraba'),.16),(ST['you']+cue('you','llanto'),.09)):add(fx,wail(2.1,540+rng.random()*70),tt,g)
for k in range(3):add(fx,bell(),ST['town']+cue('town','suenan')-.1+k*.85,.22)
b=ST['hook']+cue('hook','tienes')-.05;add(fx,boom(),b,.7);add(fx,sting(),b,.8)
b=ST['cry']+cue('cry','Ay')-.08;add(fx,boom(),b,.6);add(fx,sting(),b,.35)
add(fx,splash(),ST['river']+cue('river','corriente')-.3,.35);add(fx,boom(),ST['river']+cue('river','Cuando')-.1,.5)
b=ST['rule']+cue('rule','detrás')-.08;r=whoosh(1.1);add(fx,r*np.linspace(0,1,len(r))**2,b-1.1,.6);add(fx,boom(),b,.85);add(fx,sting(),b,.95)
add(fx,boom(),ST['codex']+cue('codex','Era')-.1,.7);add(fx,boom(),ST['codex']+cue('codex','Cihuacóatl')-.05,.5)
v,_=librosa.load('voice.wav',sr=SR);v=flt(v,75,'high');v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=v/np.abs(v).max();v=np.tanh(v*1.9)/np.tanh(1.9)
env=np.sqrt(flt(v*v,3,'low').clip(0));duck=1-.45*np.clip(env/.18,0,1)
ir=rng.standard_normal(int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR*6);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(mus*.6+fx*.3,ir)[:N]
f=np.ones(N);n=int(.15*SR);f[-n:]=np.linspace(1,0,n)
out=np.stack([v*.8+duck*(mus+.35*wet)*1.0+fx*.6,v*.8+duck*(mus+.35*np.roll(wet,500))+fx*.6],1)*f[:,None]
sf.write('mix.wav',out/np.abs(out).max()*.95,SR)
