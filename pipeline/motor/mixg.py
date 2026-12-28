import sys;sys.path[:0]=['.','..']
import numpy as np,soundfile as sf,librosa,scenes as sc,lib,skia
from scenes import ORD,ST,END,cue,EV,MU
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;N=int(END*SR);rng=np.random.default_rng(1);tt=np.arange(N)/SR;P2=2*np.pi
flt=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x);ln=lambda d:np.arange(int(d*SR))/SR;nz=lambda n:rng.standard_normal(n)
mus=np.zeros(N);fx=np.zeros(N)
def add(b,x,at,g=1):
    i=int(at*SR)
    if i<0:x=x[-i:];i=0
    if i<N:n=min(len(x),N-i);b[i:i+n]+=x[:n]*g
# rotulos -> pops automaticos
tags={};orig=lib.tag;cur=[0]
def spy(c,s,x,y,t,*a,**k):
    if 0<t<.6 and s not in tags:tags[s]=cur[0]-t
sc.tag=lib.tag=spy;cv=skia.Surface(64,64).getCanvas()
for i in range(int(END/.25)):
    cur[0]=i*.25;k=max(j for j,n in enumerate(ORD) if ST[n]<=cur[0]);cv.save();sc.FN[ORD[k]](cv,cur[0]-ST[ORD[k]]);cv.restore()
for f,a in zip(MU['drone'],(.5,.4,.22,.14,.05)):mus+=a*np.sin(P2*f*tt+rng.random()*6)*(1+.3*np.sin(P2*tt*.07+f))
mus+=flt(nz(N),[200,700],'band')*.12*(1+.6*np.sin(P2*tt*.11));mus*=.16
def koto(f,d=2.2):
    p=int(SR/f);n=int(d*SR);y=np.zeros(n);b=np.convolve(rng.uniform(-1,1,p),np.ones(4)/4,'same')
    for i in range(0,n,p):m=min(p,n-i);y[i:i+m]=b[:m];b=.996*(.5*b+.5*np.roll(b,1))
    return y*np.exp(-np.arange(n)/SR*1.3)
K=[koto(f) for f in MU['S']];x=0.;i=0;sq=MU['seq']
def thump(f=52,d=.35):q=ln(d);return np.sin(P2*(f*q+(1-np.exp(-q*18))))*np.exp(-q*11)
def tam():q=ln(.22);return np.sin(P2*(150*q+3*(1-np.exp(-q*30))))*np.exp(-q*20)+flt(nz(len(q)),[1500,5000],'band')*np.exp(-q*40)*.3
while x<END:
    if sq[i%len(sq)] is not None:add(mus,K[sq[i%len(sq)]],x,.14 if i%4 else .22)
    if MU['drum'] and i%4 in(0,3):add(mus,tam(),x,.12)
    i+=1;x+=MU['beat']
x=ST[ORD[1]]
while x<END:add(mus,thump(),x,.36);add(mus,thump(48),x+.2,.24);x+=MU['pulse']
def whoosh(d=.42):n=int(d*SR);return flt(nz(n),[500,3800],'band')*np.sin(np.linspace(0,np.pi,n))**2
def popn():q=ln(.09);return np.sin(P2*(420*q+2600*q*q))*np.exp(-q*38)
def wh(fs,d,vib=.012):
    o=[]
    for f in fs:q=ln(d);e=np.minimum(1,q/.03)*np.minimum(1,(d-q)/.05);o.append((np.sin(P2*f*q+vib*f/6*np.sin(P2*6*q))+flt(nz(len(q)),[f*.9,f*1.1],'band')*.5)*e)
    return np.concatenate(o)
SC=[1046.5,1174.7,1318.5,1396.9,1568,1760,1975.5]
def rev(w,d=1.6,m=.8):r=nz(int(d*SR))*np.exp(-ln(d)*3);r/=np.sqrt((r**2).sum());o=fftconvolve(w,r);o*=np.abs(w).max()/np.abs(o).max();return o*m+np.pad(w,(0,len(o)-len(w)))*(1-m)
def wail(d=2.2,f0=540):
    n=int(d*SR);q=np.arange(n)/n;f=f0*(1+.28*np.sin(np.pi*q**.7)-.25*q)*(1+.02*np.sin(P2*5.5*np.arange(n)/SR)*q);p=P2*np.cumsum(f)/SR;return rev((np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p))*np.sin(np.pi*q)**.8)
def boom():q=ln(1.6);return np.sin(P2*(38*q+3*(1-np.exp(-q*9))))*np.exp(-q*2.6)+flt(nz(len(q)),900,'low')*np.exp(-q*9)*.8
def sting():q=ln(1.3);return sum(np.sin(P2*f*q*(1+.004*np.sin(P2*6*q))) for f in(622,659,932,988,1319))*np.exp(-q*2.4)*.16
def bark():
    q=ln(.2);b=(np.sign(np.sin(P2*(420*q-600*q*q)))*.5+nz(len(q))*.5)*np.sin(np.pi*q/.2)**.6;b=flt(b,[350,1900],'band');return np.concatenate([b,np.zeros(int(.14*SR)),b*.9])
def bones():
    o=np.zeros(int(1.2*SR))
    for k in range(9):q=ln(.07);f=rng.uniform(900,2100);w=(np.sin(P2*f*q)+.5*np.sin(P2*f*2.7*q))*np.exp(-q*70);a=int(rng.uniform(0,1.1)*SR);o[a:a+len(w)]+=w[:len(o)-a]
    return o
def thunder():q=ln(3);return flt(nz(len(q)),180,'low')*np.exp(-q*1.3)*(1+np.sin(P2*7*q)*.4)*4
def knock():q=ln(.16);return np.sin(P2*170*q)*np.exp(-q*34)+flt(nz(len(q)),[500,1800],'band')*np.exp(-q*60)*.6
def hum(d):q=ln(d);return (np.sin(P2*118*q)*.3+flt(nz(len(q)),[150,900],'band')*.7*(1+.25*np.sin(P2*13*q)))*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.3)
def bg(d,b):q=ln(d);return flt(nz(len(q)),b,'band')*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.3)
def skid():q=ln(.9);return (flt(nz(len(q)),[1500,3200],'band')+.3*np.sin(P2*(1900*q-300*q*q)))*np.exp(-q*2.4)
def drip():q=ln(.3);return rev(np.sin(P2*(900*q+1500*q*q))*np.exp(-q*24),1.2,.5)
def neigh():n=int(1.1*SR);q=np.arange(n)/n;f=900*(1-.55*q)*(1+.09*np.sin(P2*13*q*1.1));p=P2*np.cumsum(f)/SR;return flt(np.sign(np.sin(p))*.4+np.sin(p)*.6,[500,3000],'band')*np.sin(np.pi*q)**.5
def slash():q=ln(.6);return flt(nz(len(q)),[3000,9000],'band')*np.exp(-q*14)
def beatfx():o=np.zeros(int(2.6*SR));[add(o,thump(60),k*.85+j*.22,1) for k in range(3) for j in(0,1)];return o[:int(2.6*SR)]
def moo():n=int(1.3*SR);q=np.arange(n)/n;p=P2*np.cumsum(150+40*np.sin(np.pi*q))/SR;return flt(np.sign(np.sin(p)),[120,900],'band')*np.sin(np.pi*q)**.6
def chop():q=ln(.2);return np.sin(P2*240*q)*np.exp(-q*30)+flt(nz(len(q)),[900,4000],'band')*np.exp(-q*70)
def tick():
    o=np.zeros(int(3*SR))
    for k in range(6):q=ln(.05);w=np.sin(P2*(2100 if k%2 else 1600)*q)*np.exp(-q*90);a=int(k*.5*SR);o[a:a+len(w)]+=w
    return o
def ting():q=ln(1.2);return sum(np.sin(P2*f*q)*np.exp(-q*d) for f,d in((1760,3),(2640,4),(4400,7)))*.4
def bell():q=ln(1.2);return sum(np.sin(P2*f*q) for f in(1180,1770,2950))*(np.sin(P2*22*q)>-.2)*np.minimum(1,(1.2-q)/.3)*.35
def creak():n=int(1.1*SR);q=np.arange(n)/SR;p=P2*np.cumsum(260+120*np.sin(P2*1.1*q)+40*np.sin(P2*9*q))/SR;return flt(np.sign(np.sin(p))*(np.sin(P2*31*q)>-.3),[300,2600],'band')*np.sin(np.pi*q/1.1)
def flush():q=ln(2.4);return flt(nz(len(q)),[250,2600],'band')*np.minimum(1,q/.15)*np.exp(-q*1.3)
def fire():q=ln(3);return (flt(nz(len(q)),[200,1400],'band')+(rng.random(len(q))>.9994)*4)*np.minimum(1,q/.2)*np.minimum(1,(3-q)/.6)
G=dict(moo=(moo,.3),chop=(chop,.5),tick=(tick,.3),ting=(ting,.25),bell=(bell,.25),creak=(creak,.22),flush=(flush,.28),fire=(fire,.28),boom=(boom,.65),sting=(sting,.7),bark=(bark,.42),bones=(bones,.32),thunder=(thunder,.3),knock=(knock,.8),skid=(skid,.3),drip=(drip,.35),neigh=(neigh,.13),slash=(slash,.5),wail=(wail,.28),beatfx=(beatfx,.8),click=(lambda:knock()[:2500],.6),whist=(lambda:rev(wh(SC,.2),1.2,.4),.16),whistfar=(lambda:rev(wh(SC,.22),2,.95),.075))
for n in ORD[1:]:add(fx,whoosh(),ST[n]-.21,.3)
for v in tags.values():add(fx,popn(),v,.28)
add(fx,boom(),0,.4)
for e in EV:
    k,s=e[0],e[1]
    if k=='crick':
        c=np.sin(P2*4300*tt)*(np.sin(P2*28*tt)>0)*(np.sin(P2*1.3*tt)>.2);add(fx,flt(c,3000,'high'),0,.012);continue
    nx=ORD.index(s)+1;end=(ST[ORD[nx]] if nx<len(ORD) else END)-ST[s]
    at=ST[s]+(cue(s,e[2],e[4] if len(e)>4 else 0) if isinstance(e[2],str) else e[2])
    if k=='hum':add(fx,hum(e[3]),at,.1);continue
    if k=='rainfx':add(fx,bg(end,[900,6000]),ST[s],.05);continue
    if k=='waves':add(fx,bg(end,[150,1100])*(1+.6*np.sin(P2*.35*ln(end)[:len(bg(end,[150,1100]))])),ST[s],.07);continue
    if k=='engine':add(fx,bg(end,[60,220]),ST[s],.22);continue
    if k=='whist2':
        for w,f in zip(['Do','re','mi','fa','sol','la','si'],SC):add(fx,rev(wh([f],.3),1.2,.4),ST[s]+cue(s,w),.13)
        continue
    f,g=G[k];add(fx,f(),at+e[3]-(.05 if k in('boom','sting') else 0),g)
v,_=librosa.load('voice.wav',sr=SR);v=flt(v,75,'high');v=np.pad(v,(0,max(0,N-len(v))))[:N];v/=np.abs(v).max();v=np.tanh(v*1.9)/np.tanh(1.9)
env=np.sqrt(flt(v*v,3,'low').clip(0));duck=1-.5*np.clip(env/.18,0,1)
ir=nz(int(.9*SR))*np.exp(-ln(.9)*6);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(mus*.6+fx*.3,ir)[:N];f=np.ones(N);n=int(.15*SR);f[-n:]=np.linspace(1,0,n)
d2=1-.3*np.clip(env/.18,0,1)
o=np.stack([v*.8+duck*(mus+.35*wet)+fx*.6*d2,v*.8+duck*(mus+.35*np.roll(wet,500))+fx*.6*d2],1)*f[:,None];sf.write('mix.wav',o/np.abs(o).max()*.95,SR);print('ok',len(tags),'pops',round(END,1))
