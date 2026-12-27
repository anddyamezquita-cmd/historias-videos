import json,re,unicodedata,difflib,librosa
from faster_whisper import WhisperModel
P=json.load(open("phr.json"));y=librosa.load("voice.wav",sr=16000)[0]
m=WhisperModel("wm",compute_type="int8",cpu_threads=2)
s,_=m.transcribe(y,language="es",word_timestamps=True,beam_size=1)
W=[(w.word.strip(),w.start,w.end) for x in s for w in x.words]
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
ref=[(i,w) for i,p in enumerate(P) for w in p["text"].split()]
A=[nz(w) for _,w in ref];B=[nz(w[0]) for w in W];hit={}
for a,b,n in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
    for k in range(n): hit[a+k]=W[b+k][1]
print("match",len(hit),"/",len(A)); print(" ".join(w[0] for w in W))
g=0
for p in P:
    ws=p["text"].split();L=[len(w)+1.5 for w in ws];acc=0;T=[]
    for j,w in enumerate(ws):
        est=p["t0"]+(p["t1"]-p["t0"])*acc/sum(L);acc+=L[j]
        h=hit.get(g+j)
        if j==0: h=p["t0"]
        T.append(h if h is not None and abs(h-est)<.6 else est)
    for j in range(1,len(T)):T[j]=max(T[j],T[j-1]+.06)
    k={nz(x) for x in p["kw"].split()}
    p["words"]=[dict(w=w,t=T[j],k=nz(w) in k) for j,w in enumerate(ws)];g+=len(ws)
json.dump(P,open("cap.json","w"),ensure_ascii=False)
