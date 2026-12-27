import json,wave,numpy as np,re
from piper import PiperVoice,SynthesisConfig
import librosa,soundfile as sf
c=json.load(open("voices/es_ES-davefx-medium.onnx.json")); c["espeak"]["voice"]="es-419"
json.dump(c,open("voices/lat.json","w"))
v=PiperVoice.load("voices/es_ES-davefx-medium.onnx",config_path="voices/lat.json")
S=json.load(open("script.json")); out=[];t=0.15;sr=v.config.sample_rate;buf=[np.zeros(int(.15*sr))];info=[]
say=lambda s:s.replace("XVI","dieciséis").replace("1979","mil novecientos setenta y nueve").replace("1978","mil novecientos setenta y ocho").replace("Gifu","Guifu").replace("Kuchisake-onna","Kuchisaque onna")
for k,(n,txt,kw) in enumerate(S):
    st=t
    for ph in re.split(r'(?<=[.?:!])\s+',txt):
        a=np.concatenate([x.audio_float_array for x in v.synthesize(say(ph),SynthesisConfig(length_scale=1.04,noise_scale=.75,noise_w_scale=.9))])
        a,_=librosa.effects.trim(a,top_db=38)
        info.append(dict(scene=n,text=ph,kw=kw,t0=t,t1=t+len(a)/sr))
        g=.22 if ph[-1]!=':' else .28
        if n=='cry': g=.45
        buf+=[a,np.zeros(int(g*sr))]; t+=(len(a)+int(g*sr))/sr
    e=.55 if n in('cry','curse','rule') else (.0 if n=='cta' else .17);buf.append(np.zeros(int(e*sr)));t+=int(e*sr)/sr
a=np.concatenate(buf);sf.write("voice.wav",a/abs(a).max()*.9,sr)
json.dump(info,open("phr.json","w"),ensure_ascii=False,indent=0);print("dur",t)
for i in info: print(round(i['t0'],2),round(i['t1'],2),i['scene'],i['text'])
