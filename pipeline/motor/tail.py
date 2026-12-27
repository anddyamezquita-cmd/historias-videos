FN={k[2:]:v for k,v in list(globals().items()) if k.startswith('S_')}
def caption(c,T):
    gs=[]
    for p in CAP:
        cur=[]
        for i,w in enumerate(p['words']):
            cur.append(w);L=sum(len(x['w'])+1 for x in cur);nx=p['words'][i+1]['w'] if i+1<len(p['words']) else ''
            if not nx or L+len(nx)>19 or w['w'][-1] in ',.:?' :gs.append((cur,p['t1']));cur=[]
    a=None
    for i,(g,e) in enumerate(gs):
        if g[0]['t']-.04<=T:a=i
    if a is None:return
    g,e=gs[a]
    if T>e+.3:return
    sz=70;F=font(sz);sp=20;ws=[F.measureText(w['w']) for w in g];tot=sum(ws)+sp*(len(g)-1)
    if tot>940:sz*=940/tot;F=font(sz);ws=[F.measureText(w['w']) for w in g];tot=sum(ws)+sp*(len(g)-1)
    x=540-tot/2;y=440;act=max([i for i,w in enumerate(g) if w['t']-.04<=T] or [0])
    if T<=e+.12:rrect(c,x+sum(ws[:act])+sp*act-13,y-66,ws[act]+26,90,14,0x12998C,0)
    for w,q in zip(g,ws):text(c,w['w'],x,y,sz,0xFFDD33 if w['k'] else 0xFFFFFF,15,align=0);x+=q+sp
_top=None
def scene(c,i,T):
    c.save();FN[ORD[i]](c,max(0,T-ST[ORD[i]]));c.restore()
TR=.13
def frame(c,T):
    i=max(k for k,n in enumerate(ORD) if ST[n]<=T);t0=ST[ORD[i]];t1=ST[ORD[i+1]] if i+1<len(ORD) else 1e9
    d=0;hard=ORD[i]
    if i and T-t0<TR:d=1-(T-t0)/TR;off=d*d*W*.9
    elif t1-T<TR:d=1-(t1-T)/TR;off=-d*d*W*.9
    c.clear(col(0x05060F))
    if d>0:
        b=skia.ImageFilters.Blur(75*d+.1,0.1);c.saveLayer(None,skia.Paint(ImageFilter=b));
        for k in(0,1 if off<0 else -1):
            c.save();c.translate(off+k*W,0);c.clipRect(skia.Rect.MakeWH(W,H));scene(c,i,T);c.restore()
        c.restore()
    else:scene(c,i,T)
    c.drawRect(skia.Rect.MakeWH(W,560),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,560)],[col(0x05060F,.75),col(0x05060F,0)])))
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,960),1250,[col(0,0),col(0,.45)],[.55,1])))
    caption(c,T)
