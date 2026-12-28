import json,re,sys,numpy as np,librosa,soundfile as sf
from piper import PiperVoice,SynthesisConfig
LS=float(sys.argv[1]);v=PiperVoice.load("voices/es_ES-davefx-medium.onnx",config_path="voices/lat.json")
S=json.load(open("script.json"));sr=v.config.sample_rate;t=.15;buf=[np.zeros(int(.15*sr))];info=[]
def say(s):
    for a,b in(("1939","mil novecientos treinta y nueve"),("1979","mil novecientos setenta y nueve"),("1976","mil novecientos setenta y seis"),("1891","mil ochocientos noventa y uno"),("1902","mil novecientos dos"),("Jerry","Yerri"),("Mary","Meri"),("1866","mil ochocientos sesenta y seis"),("1927","mil novecientos veintisiete"),("2006","dos mil seis"),("1602","mil seiscientos dos"),("Guridi","Guridi"),("Seúl","Seúl")):s=s.replace(a,b)
    return s
for n,txt,kw,pz in S:
    for ph in re.split(r'(?<=[.?:!])\s+',txt):
        a=np.concatenate([x.audio_float_array for x in v.synthesize(say(ph),SynthesisConfig(length_scale=LS,noise_scale=.75,noise_w_scale=.85))]);a,_=librosa.effects.trim(a,top_db=38)
        info.append(dict(scene=n,text=ph,kw=kw,t0=t,t1=t+len(a)/sr));g=.28 if ph[-1]==':' else .34
        z=np.zeros(int(g*sr));buf+=[a,z];t+=(len(a)+len(z))/sr
    z=np.zeros(int((0 if n=='cta' else .55 if pz else .16)*sr));buf.append(z);t+=len(z)/sr
a=np.concatenate(buf);sf.write("voice.wav",a/abs(a).max()*.9,sr);json.dump(info,open("phr.json","w"),ensure_ascii=False);print(sys.argv[1],"dur",round(t,1))
