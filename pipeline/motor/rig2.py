import skia,math,random
W,H=1080,1920
INK=0xFF1D1826
def col(h,a=1.0):
    h=h&0xFFFFFF; return skia.Color((h>>16)&255,(h>>8)&255,h&255,int(255*max(0,min(1,a))))
def fill(h,a=1.0): return skia.Paint(Color=col(h,a),AntiAlias=True)
def line(h,w,a=1.0): return skia.Paint(Color=col(h,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def poly(pts,close=True):
    b=skia.PathBuilder() if hasattr(skia,'PathBuilder') and not hasattr(skia.Path,'moveTo') else skia.Path()
    b.moveTo(*pts[0])
    for p in pts[1:]:
        if len(p)==4:b.quadTo(*p)
        elif len(p)==6:b.cubicTo(*p)
        else:b.lineTo(*p)
    if close:b.close()
    return b.detach() if hasattr(b,'detach') else b
def shape(c,pts,f,o=9,a=1): 
    p=poly(pts); c.drawPath(p,fill(f,a))
    if o:c.drawPath(p,line(INK,o,a))
def rrect(c,x,y,w,h,r,f,o=8,oc=INK,a=1):
    R=skia.Rect.MakeXYWH(x,y,w,h); c.drawRoundRect(R,r,r,fill(f,a))
    if o:c.drawRoundRect(R,r,r,line(oc,o,a))
def circ(c,x,y,r,f,o=8,a=1):
    c.drawCircle(x,y,r,fill(f,a))
    if o:c.drawCircle(x,y,r,line(INK,o,a))
def oval(c,x,y,rx,ry,f,o=8,a=1):
    R=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry); c.drawOval(R,fill(f,a))
    if o:c.drawOval(R,line(INK,o,a))
_tf={}
def font(size,name='Montserrat',w=900):
    k=(name,w)
    if k not in _tf:
        t=skia.Typeface.MakeFromFile(f'fonts/{name}.ttf')
        fa=skia.FontArguments(); 
        co=skia.FontArguments.VariationPosition.Coordinates([skia.FontArguments.VariationPosition.Coordinate(0x77676874,float(w))])
        fa.setVariationDesignPosition(skia.FontArguments.VariationPosition(co)); _tf[k]=t.makeClone(fa)
    f=skia.Font(_tf[k],size); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def text(c,s,x,y,size,f=0xFFFFFF,o=0,name='Montserrat',w=900,align=.5,a=1):
    F=font(size,name,w); tw=F.measureText(s); x-=tw*align
    if o:c.drawString(s,x,y,F,line(INK,o,a))
    c.drawString(s,x,y,F,fill(f,a)); return tw
def cl(x,a=0,b=1): return max(a,min(b,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def pop(x):
    if x<=0:return 0
    if x>=1:return 1
    return 1+2.7*(x-1)**3+1.7*(x-1)**2
def lerp(a,b,t): return a+(b-a)*t
def tag(c,s,x,y,t,f=0xF2B632,tc=INK,size=62,rot=-3,icon=None):
    k=pop(t/.28)
    if k<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k)
    tw=font(size).measureText(s); ex=size*1.15 if icon else 0; w=tw+70+ex
    rrect(c,-w/2+5,-size*.8+9,w,size*1.6,20,0x0C0A14,0,a=.45)
    rrect(c,-w/2,-size*.8,w,size*1.6,20,f,0); c.drawRoundRect(skia.Rect.MakeXYWH(-w/2,-size*.8,w,size*1.6),20,20,line(INK,14)); c.drawRoundRect(skia.Rect.MakeXYWH(-w/2,-size*.8,w,size*1.6),20,20,line(0xFFFFFF,5))
    text(c,s,ex/2,size*.36,size,tc,14 if tc==0xFFFFFF else 0)
    if icon: mark(c,-w/2+35+size*.4,0,size*.5,icon)
    c.restore()
def mark(c,x,y,r,k):
    circ(c,x,y,r,0xFFFFFF,6)
    q=r*.45
    if k=='x':
        for s in(-1,1):c.drawLine(x-q,y-q*s,x+q,y+q*s,line(0xD8263C,r*.32))
    else:c.drawPath(poly([(x-q*1.1,y),(x-q*.2,y+q*.85),(x+q*1.2,y-q*.85)],False),line(0x22A455,r*.32))
def limb(c,pts,w,f,hand=None,hr=0,foot=None):
    p=poly(pts,False); c.drawPath(p,line(INK,w+16)); c.drawPath(p,line(f,w))
    if hand is not None:circ(c,*pts[-1],hr,hand,8)
def bubble(c,s,x,y,t,size=70,tail=-1,f=0xFFFFFF,tc=INK):
    k=pop(t/.28)
    if k<=0:return
    w=font(size).measureText(s)+90;h=size*1.9
    c.save();c.translate(x,y);c.scale(k,k)
    p=[(tail*40-24,h/2-6),(tail*95,h/2+64),(tail*40+30,h/2-6)]
    rrect(c,-w/2,-h/2,w,h,h/2,f,10);c.drawPath(poly(p),fill(f));c.drawPath(poly(p,False),line(INK,10))
    text(c,s,0,size*.36,size,tc);c.restore()
SCL=[0xFFFFFF]
def eye(c,x,y,r,look,lid,blink,iris=INK,wide=1):
    if blink or lid>=1:
        c.drawArc(skia.Rect.MakeLTRB(x-r,y-r*.5,x+r,y+r*.6),10,160,False,line(INK,8));return
    ry=r*1.12*wide
    c.save(); 
    cp=skia.RRect.MakeOval(skia.Rect.MakeLTRB(x-r,y-ry,x+r,y+ry)); c.clipRRect(cp,skia.ClipOp.kIntersect,True)
    c.drawRect(skia.Rect.MakeLTRB(x-r,y-ry,x+r,y+ry),fill(SCL[0]))
    px,py=x+look[0]*r*.38,y+look[1]*r*.4; c.drawCircle(px,py,r*.55,fill(iris)); c.drawCircle(px-r*.18,py-r*.2,r*.17,fill(0xFFFFFF))
    c.restore()
    oval(c,x,y,r,ry,0,8,0) ; c.drawOval(skia.Rect.MakeLTRB(x-r,y-ry,x+r,y+ry),line(INK,8))
    return px,py
def face(c,R,s,p,t):
    """head centred 0,0 radius R"""
    SCL[0]=s.get('scl',0xFFFFFF);look=p.get('look',(0,0));lid=p.get('lid',0);sk=s['skin']
    bl=(t*1.0+s.get('seed',0))%3.1<.12 and not p.get('noblink')
    ex,ey,er=R*.37,-R*.02,R*.25*p.get('eyes',1)
    for sg in(-1,1):
        eye(c,sg*ex,ey,er,look,lid,bl,s.get('iris',INK))
        if lid and not bl and lid<1:
            c.save();c.clipRect(skia.Rect.MakeLTRB(sg*ex-er-8,ey-er*1.12-8,sg*ex+er+8,ey-er*1.12+er*2.24*lid))
            c.drawOval(skia.Rect.MakeLTRB(sg*ex-er,ey-er*1.12,sg*ex+er,ey+er*1.12),fill(s.get('lidc',sk)));c.drawOval(skia.Rect.MakeLTRB(sg*ex-er,ey-er*1.12,sg*ex+er,ey+er*1.12),line(INK,8));c.restore()
            yl=ey-er*1.12+er*2.24*lid;hw=er*math.sqrt(max(0,1-((yl-ey)/(er*1.12))**2));c.drawLine(sg*ex-hw,yl,sg*ex+hw,yl,line(INK,9))
        if s.get('lash'):c.drawLine(sg*(ex+er*.9),ey-er*.5,sg*(ex+er*1.45),ey-er*.9,line(INK,8))
        b=p.get('brow',0); by=ey-er*1.55-p.get('browup',0)*R*.12
        c.drawLine(sg*(ex-er*.8),by+b*R*.12,sg*(ex+er*.8),by-b*R*.12,line(s.get('browc',INK),R*.085))
    if not p.get('mask',0)>.6: c.drawOval(skia.Rect.MakeLTRB(-R*.11,R*.2,R*.11,R*.36),fill(0x000000,.22))
    m=p.get('mouth','flat');my=R*.55
    if m=='flat':c.drawLine(-R*.18,my,R*.18,my,line(INK,9))
    elif m=='smile':c.drawArc(skia.Rect.MakeLTRB(-R*.26,my-R*.26,R*.26,my+R*.12),25,130,False,line(INK,9))
    elif m=='sad':c.drawArc(skia.Rect.MakeLTRB(-R*.22,my-R*.05,R*.22,my+R*.3),205,130,False,line(INK,9))
    elif m=='wave':c.drawPath(poly([(-R*.26,my),(-R*.13,my-R*.1,0,my),(R*.13,my+R*.1,R*.26,my-R*.02)],False),line(INK,9))
    elif m in('o','talk'):
        o=abs(math.sin(t*13)) if m=='talk' else 1
        oval(c,0,my,R*.15,R*(.05+.15*o),0x7A1F2E,8)
    elif m=='grin':
        q=poly([(-R*.3,my-R*.1),(0,my,R*.3,my-R*.1),(R*.25,my+R*.28,0,my+R*.28),(-R*.25,my+R*.28,-R*.3,my-R*.1)]);c.drawPath(q,fill(0x7A1F2E));c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeLTRB(-R,my-R*.1,R,my+R*.06),fill(0xFFFFFF));c.restore();c.drawPath(q,line(INK,9))
    elif m=='slit':
        k=p.get('open',1); 
        up=[(-R*.88,R*.12),(-R*.45,R*.5,0,R*.5),(R*.45,R*.5,R*.88,R*.12)]; lo=[(R*.5,R*(.55+.32*k),0,R*(.55+.34*k)),(-R*.5,R*(.55+.32*k),-R*.88,R*.12)]
        q=poly(up+lo);c.drawPath(q,fill(0x9E1B32));c.save();c.clipPath(q,skia.ClipOp.kIntersect,True)
        c.drawPath(poly([(-R*.88,R*.12),(-R*.45,R*.56,0,R*.56),(R*.45,R*.56,R*.88,R*.12)],False),line(0xF5EFE0,R*.13))
        if k>.4:c.drawPath(poly([(R*.8,R*.2),(R*.5,R*(.53+.32*k),0,R*(.53+.34*k)),(-R*.5,R*(.53+.32*k),-R*.8,R*.2)],False),line(0xF5EFE0,R*.1))
        for i in range(-7,8):c.drawLine(i*R*.11,0,i*R*.11,R,line(INK,4))
        c.restore();c.drawPath(q,line(INK,9))
    if p.get('tears'):
        tc=s.get('tearc',0x7CC4FF)
        for sg in(-1,1):
            L=R*(.62 if sg<0 else .5)*(.85+.15*math.sin(t*3+sg));x0=sg*ex
            c.drawLine(x0,ey+er*1.15,x0+sg*R*.03,ey+er*1.15+L,line(INK,R*.13));c.drawLine(x0,ey+er*1.15,x0+sg*R*.03,ey+er*1.15+L,line(tc,R*.07))
            q=(t*.9+sg*.25)%1;c.drawCircle(x0+sg*R*.03,ey+er*1.3+L+q*R*.4,R*.06,fill(tc,1-q))
    if p.get('sweat'):
        yy=(t*.8%1)*R*.5; c.drawPath(poly([(R*.78,-R*.55+yy),(R*.93,-R*.25+yy,R*.78,-R*.2+yy),(R*.63,-R*.25+yy,R*.78,-R*.55+yy)]),fill(0x8CCBFF));c.drawPath(poly([(R*.78,-R*.55+yy),(R*.93,-R*.25+yy,R*.78,-R*.2+yy),(R*.63,-R*.25+yy,R*.78,-R*.55+yy)]),line(INK,5))
    k=p.get('mask',0)
    if k>0:
        dy=p.get('maskdy',0)*R;c.save();c.translate(0,dy);c.rotate(p.get('maskdy',0)*10)
        for sg in(-1,1):c.drawPath(poly([(sg*R*.6,R*.3),(sg*R*.9,R*.1,sg*R*1.0,-R*.05)],False),line(0xE8E8EE,7))
        shape(c,[(-R*.66,R*.24),(0,R*.08,R*.66,R*.24),(R*.66,R*.72,0,R*.86),(-R*.66,R*.72,-R*.66,R*.24)],0xF4F4F7,9)
        for i in(.36,.5,.64):c.drawPath(poly([(-R*.5,R*i),(0,R*(i-.06),R*.5,R*i)],False),line(0xBFC3D1,5))
        c.restore()
def head(c,R,s,p,t):
    h=s.get('hair','bowl');hc=s.get('hairc',0x2A1C1F);sk=s['skin'];back=p.get('back')
    if h=='long':
        sw=math.sin(t*1.7)*R*.06
        shape(c,[(-R*1.02,0),(-R*1.15,-R*1.32,0,-R*1.3),(R*1.15,-R*1.32,R*1.02,0),(R*1.12,R*1.2,R*1.02+sw,R*2.35),(R*.4,R*2.5,0,R*2.35),(-R*.4,R*2.5,-R*1.02+sw,R*2.35),(-R*1.12,R*1.2,-R*1.02,0)],hc,9)
    if h=='bun':circ(c,0,-R*1.15,R*.33,hc)
    if h=='topknot':rrect(c,-R*.14,-R*1.42,R*.28,R*.5,R*.12,hc,8)
    for sg in(-1,1):
        if h!='long':circ(c,sg*R*.98,R*.08,R*.2,sk)
    circ(c,0,0,R,sk,10)
    c.save();c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeLTRB(-R,-R,R,R)),skia.ClipOp.kIntersect,True)
    if back:c.drawRect(skia.Rect.MakeLTRB(-R,-R,R,R*.55),fill(hc))
    elif h in('bowl','short','bun','topknot'):
        yh={'bowl':-.42,'short':-.58,'bun':-.5,'topknot':-.62}[h]*R
        c.drawPath(poly([(-R*1.1,-R*1.1),(R*1.1,-R*1.1),(R*1.1,yh+R*.3),(R*.5,yh-R*.05,0,yh),(-R*.5,yh-R*.05,-R*1.1,yh+R*.3)]),fill(hc))
        if h=='topknot':c.drawPath(poly([(-R*.4,-R*1.1),(R*.4,-R*1.1),(R*.3,yh),(-R*.3,yh)]),fill(sk))
    c.drawRect(skia.Rect.MakeLTRB(R*.42,-R,R,R),fill(0,.10))
    c.restore();c.drawCircle(0,0,R,line(INK,10))
    if h=='long' and not back:
        # fringe over face
        for sg in(-1,1):
            shape(c,[(0,-R*1.08),(sg*R*1.02,-R*1.05,sg*R*1.03,R*.25),(sg*R*.92,-R*.1,sg*R*.8,-R*.38),(sg*R*.45,-R*.5,0,-R*.93)],hc,7)
    if back and h=='long':circ(c,0,0,R*1.03,hc,9);shape(c,[(-R*1.02,0),(R*1.02,0),(R*1.02,R*2.3),(0,R*2.45),(-R*1.02,R*2.3)],hc,0)
    if s.get('cap'):
        shape(c,[(-R*1.02,-R*.4),(-R*1.0,-R*1.32,0,-R*1.32),(R*1.0,-R*1.32,R*1.02,-R*.4)],s['cap'],9)
        if not back:shape(c,[(-R*1.14,-R*.4),(0,-R*.72,R*1.14,-R*.4),(0,-R*.3,-R*1.14,-R*.4)],s['cap'],9)
    if s.get('glasses') and not back:pass
    if not back:face(c,R,s,p,t)
    if s.get('stache') and not back:
        for sg in(-1,1):shape(c,[(0,R*.42),(sg*R*.25,R*.26,sg*R*.42,R*.5),(sg*R*.2,R*.5,0,R*.42)],hc,0)
def char(c,x,y,sc,s,p,t):
    """feet at x,y. arms: ((elbow),(hand)) offsets from shoulder."""
    c.save();c.translate(x,y)
    c.drawOval(skia.Rect.MakeLTRB(-130*sc,-18*sc,130*sc,22*sc),fill(0,.28))
    c.scale(sc*(p.get('flip',1)),sc)
    kid=s.get('kid');lg=s.get('lg',105 if kid else 235);th=165 if kid else 270;tw=88 if kid else 112;R=118 if kid else 112
    wk=p.get('walk');bob=0;f=[0,0];lift=[0,0]
    if wk is not None:
        a=wk*math.tau;f=[math.sin(a)*(34 if kid else 60),-math.sin(a)*(34 if kid else 60)];lift=[max(0,math.cos(a))*26,max(0,-math.cos(a))*26];bob=-abs(math.cos(a))*12
    else:bob=math.sin(t*2.4+s.get('seed',0))*4
    hip=-lg;sh=hip-th+bob;lx=34 if kid else 42
    coat=s.get('coat');lw=46 if kid else 52
    for i,sg in (list(enumerate((-1,1))) if not s.get('ghost') else []):
        pts=[(sg*lx,hip+10),(sg*lx+f[i]*.5+(6 if wk is not None else 0),hip*.52-lift[i]*.6),(sg*lx+f[i],-22-lift[i])]
        limb(c,pts,lw,s.get('legs',0x2B3150));
        if s.get('shorts'):c.drawPath(poly(pts[:2],False),line(INK,lw+22));c.drawPath(poly(pts[:2],False),line(s['shorts'],lw+6))
        oval(c,pts[2][0]+(8 if wk is not None else sg*8),-14-lift[i],44,24,s.get('shoe',0xFFFFFF))
    if s.get('hair')=='long' and not p.get('back'):
        pass
    c.save();c.rotate(p.get('lean',0),0,hip) if hasattr(c,'rotate') else None
    if s.get('bag') and not p.get('back'):rrect(c,-tw*.98,sh+8,tw*1.96,th*.86,26,s['bag'],9)
    H0=(p.get('hx',0),sh-R*.82)
    # hair back layer for long
    if s.get('hair')=='long':
        c.save();c.translate(*H0);c.rotate(p.get('tilt',0));sw=math.sin(t*1.7)*8
        shape(c,[(-R*1.0,0),(-R*1.15,-R*1.3,0,-R*1.28),(R*1.15,-R*1.3,R*1.0,0),(R*1.1,R*1.2,R*.98+sw,R*2.3),(0,R*2.5,-R*.98+sw,R*2.3),(-R*1.1,R*1.2,-R*1.0,0)],s['hairc'],9);c.restore()
    sk=s['skin']
    rrect(c,-24,sh-40,48,60,10,sk,8)
    if coat:
        bw=tw*1.55 if s.get('dress')is None else tw*1.3; bt=hip*.42
        if s.get('ghost'):
            w=lambda k:math.sin(t*2.6+k)*16
            shape(c,[(-tw*.82,sh+14),(-tw*.6,sh-6,0,sh-4),(tw*.6,sh-6,tw*.82,sh+14),(tw*.86,hip-40),(bw*1.05,-60+w(0)),(bw*.75,-10+w(1),bw*.5,-70+w(2)),(bw*.25,10+w(3),0,-50+w(4)),(-bw*.25,20+w(5),-bw*.5,-60+w(6)),(-bw*.75,0+w(7),-bw*1.05,-50+w(8)),(-tw*.86,hip-40)],coat,9)
            for k in(-.45,0,.45):c.drawPath(poly([(k*tw*.8,hip-20),(k*bw*1.1,hip*.5,k*bw*1.3,-90+w(k*4))],False),line(0x9FB6C9,6))
        else:shape(c,[(-tw*.82,sh+14),(-tw*.6,sh-6,0,sh-4),(tw*.6,sh-6,tw*.82,sh+14),(tw*.86,hip-40),(bw,bt),(0,bt+22,-bw,bt),(-tw*.86,hip-40)],coat,9)
        if s.get('kimono'):
            c.drawPath(poly([(-tw*.4,sh),(tw*.15,sh+110),(tw*.15,bt+8)],False),line(INK,7));c.drawPath(poly([(tw*.4,sh),(0,sh+80)],False),line(INK,7));rrect(c,-tw*.9,hip-90,tw*1.8,64,8,s['kimono'],8)
        elif s.get('ghost') or s.get('gown'):
            c.drawPath(poly([(-tw*.45,sh),(0,sh+70,tw*.45,sh)],False),line(INK,7))
            if s.get('gown'):rrect(c,-tw*.92,hip-62,tw*1.84,34,8,s['gown'],7)
        else:
            c.drawLine(0,sh+20,0,bt+8,line(INK,7))
            rrect(c,-tw*.92,hip-62,tw*1.84,34,8,0x8E1526 if coat==0xD3263A else 0x222233,7)
            for sg in(-1,1):shape(c,[(sg*6,sh-4),(sg*62,sh-2),(sg*48,sh+70),(sg*6,sh+110)],s.get('lapel',0xB81D30),7)
    else:
        rrect(c,-tw,sh,tw*2,th+16,40,s['shirt'],9);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-tw,sh,tw*2,th+16),40,40),skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeLTRB(tw*.35,sh,tw,sh+400),fill(0,.13))
        if s.get('stripe'):c.drawRect(skia.Rect.MakeXYWH(-tw,sh+th*.42,tw*2,th*.18),fill(s['stripe']))
        c.restore();c.drawRoundRect(skia.Rect.MakeXYWH(-tw,sh,tw*2,th+16),40,40,line(INK,9))
        if s.get('collar') and not p.get('back'):
            for sg in(-1,1):shape(c,[(0,sh+6),(sg*46,sh-2),(sg*40,sh+38)],0xFFFFFF,6)
        if s.get('tie'):shape(c,[(-12,sh+22),(12,sh+22),(18,sh+120),(0,sh+145),(-18,sh+120)],s['tie'],6)
    if s.get('bag'):
        if p.get('back'):rrect(c,-tw*.8,sh+6,tw*1.6,th*.95,24,s['bag'],9);rrect(c,-tw*.8,sh+6,tw*1.6,th*.6,24,s['bag'],7);rrect(c,-14,sh+th*.52,28,34,6,0xF2C94C,6)
        else:
            for sg in(-1,1):c.drawLine(sg*tw*.55,sh+8,sg*tw*.6,sh+th*.75,line(INK,28));c.drawLine(sg*tw*.55,sh+10,sg*tw*.6,sh+th*.75,line(s['bag'],16))
    if s.get('sword'):c.drawLine(tw*.4,hip-70,tw*1.9,hip+40,line(INK,26));c.drawLine(tw*.4,hip-70,tw*1.9,hip+40,line(0x6B2B2B,14))
    aw=44 if kid else 52;L=th*.42
    dflt=[((-16,L),(-20,L*1.95)),((16,L),(20,L*1.95))]
    if wk is not None:
        q=math.sin(wk*math.tau)*L*.6;dflt=[((-14-q*.2,L),(-18-q,L*1.8)),((14+q*.2,L),(18+q,L*1.8))]
    A=[p.get('armL') or dflt[0],p.get('armR') or dflt[1]]
    def arm(i):
        sg=(-1,1)[i];sx,sy=sg*(tw-8),sh+38;e,h=A[i];cc=s.get('sleeve',coat or s.get('shirt'))
        pts=[(sx,sy),(sx+e[0],sy+e[1]),(sx+h[0],sy+h[1])]
        limb(c,pts,aw,sk if s.get('short') else cc,sk,aw*.56)
        if s.get('short'):
            q=[pts[0],(lerp(pts[0][0],pts[1][0],.75),lerp(pts[0][1],pts[1][1],.75))];limb(c,q,aw+8,cc)
        it=p.get('item'+'LR'[i])
        if it:it(c,*pts[2])
    late=p.get('armfront')
    for i in(0,1):
        if not(late and i in late):arm(i)
    c.save();c.translate(*H0);c.rotate(p.get('tilt',0));
    s2=dict(s)
    if s.get('hair')=='long':
        s2['hair']='longtop'
    headtop(c,R,s2,p,t) if s2.get('hair')=='longtop' else head(c,R,s2,p,t)
    if s.get('flower') and not p.get('back'):
        for k in range(5):circ(c,-R*.78+R*.16*math.cos(k*1.256),-R*.72+R*.16*math.sin(k*1.256),R*.13,s['flower'],5)
        circ(c,-R*.78,-R*.72,R*.1,0xF2C94C,5)
    if s.get('sombrero'):
        q=s['sombrero'];oval(c,0,-R*.6,R*1.62,R*.24,q,9);shape(c,[(-R*.72,-R*.62),(-R*.6,-R*1.45,0,-R*1.4),(R*.6,-R*1.45,R*.72,-R*.62),(0,-R*.48,-R*.72,-R*.62)],q,9);c.drawPath(poly([(-R*.7,-R*.72),(0,-R*.58,R*.7,-R*.72)],False),line(0xD9A441,R*.09))
    if s.get('veil'):
        v=math.sin(t*1.9)*10;q=poly([(-R*1.1,R*.1),(-R*1.2,-R*1.42,0,-R*1.4),(R*1.2,-R*1.42,R*1.1,R*.1),(R*1.3,R*1.2,R*1.45+v,R*2.2),(R*.7,R*1.95+v*.5,0,R*2.2),(-R*.7,R*1.95-v*.5,-R*1.45+v,R*2.2),(-R*1.3,R*1.2,-R*1.1,R*.1)]);c.drawPath(q,fill(0xE4F1FA,p.get('veila',.34)));c.drawPath(q,line(0xF4FAFF,7,.85))
    c.restore()
    if late:
        for i in late:arm(i)
    c.restore();c.restore()
def headtop(c,R,s,p,t):
    hc=s['hairc'];sk=s['skin']
    if p.get('back'):
        shape(c,[(-R*1.02,0),(-R*1.12,-R*1.3,0,-R*1.28),(R*1.12,-R*1.3,R*1.02,0),(R*1.1,R*1.2,R*1.0,R*2.3),(0,R*2.5,-R*1.0,R*2.3),(-R*1.1,R*1.2,-R*1.02,0)],hc,9)
        for i in(-.5,0,.5):c.drawLine(i*R,-R*.6,i*R*1.1,R*2,line(0x3A3346,6))
        return
    circ(c,0,0,R,sk,10);c.save();c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeLTRB(-R,-R,R,R)),skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeLTRB(R*.42,-R,R,R),fill(0,.10));c.restore()
    if p.get('mouth')!='slit':pass
    face(c,R,s,p,t)
    for sg in(-1,1):
        shape(c,[(0,-R*1.22),(sg*R*1.1,-R*1.3,sg*R*1.06,R*.35),(sg*R*.98,R*.0,sg*R*.86,-R*.3),(sg*R*.5,-R*.36,0,-R*.98)],hc,8)
        c.drawPath(poly([(sg*R*.25,-R*1.02),(sg*R*.75,-R*.9,sg*R*.92,-R*.45)],False),line(0x4A4258,6))
KID=dict(kid=1,skin=0xF0C39A,hair='bowl',hairc=0x2A1C1F,cap=0xF7C933,shirt=0x3E78C2,stripe=0xFFFFFF,collar=1,bag=0xB5322F,shorts=0x3A3F55,legs=0xF0C39A,short=1,seed=.4)
WOMAN=dict(skin=0xEFE3E0,hair='long',hairc=0x17131F,coat=0xD3263A,sleeve=0xD3263A,legs=0x17131F,shoe=0x17131F,iris=0x5B0F1C,lash=1,seed=1.7,lidc=0xD9C6C9)
KIMW=dict(WOMAN,coat=0x7C4FA3,sleeve=0x7C4FA3,kimono=0xF2C94C,dress=1,iris=INK)
SAM=dict(skin=0xDDAA80,hair='topknot',hairc=0x1B1720,coat=0x2F4D73,sleeve=0x2F4D73,kimono=0xC9C2B0,dress=1,sword=1,legs=0x2B2F3D,shoe=0xD8C49A,stache=1,seed=.9)
DAD=dict(skin=0xE8B78E,hair='short',hairc=0x241B22,shirt=0xF1EBDD,tie=0x2B7A78,legs=0x39445A,shoe=0x4A2C22,seed=2.2,stache=1)
TEACH=dict(skin=0xF2CBA6,hair='bun',hairc=0x3A2320,shirt=0x2E9C8F,collar=1,legs=0x4A3B5C,shoe=0x7A2E2E,lash=1,seed=1.1)

GHOST=dict(skin=0xD5E2EA,hair='long',hairc=0x141722,coat=0xE9F1F6,sleeve=0xE9F1F6,ghost=1,veil=1,iris=0xBFE9FF,scl=0x10131F,tearc=0x10131F,lidc=0xB7C8D4,seed=1.7)
MARIA=dict(skin=0xC98A5B,hair='long',hairc=0x1C1418,coat=0xF4EFE4,sleeve=0xF4EFE4,gown=0xC8323F,flower=0xD8263C,legs=0xC98A5B,shoe=0x5A3524,lash=1,seed=1.2)
GENT=dict(skin=0xE2B48A,hair='short',hairc=0x2A1B18,coat=0x26304F,sleeve=0x26304F,lapel=0xD9A441,dress=1,legs=0x1D2338,shoe=0x17131F,stache=1,sombrero=0x2A2130,seed=.6)
OTHER=dict(skin=0xEBC4A0,hair='bun',hairc=0x7A4527,coat=0x3E8A6E,sleeve=0x3E8A6E,gown=0xF2C94C,dress=1,legs=0x333,shoe=0x5A3524,lash=1,seed=2.6)
H1=dict(kid=1,skin=0xCF9565,hair='bowl',hairc=0x1F1518,shirt=0xF4EFE4,stripe=0xC8323F,shorts=0x7A5A3C,legs=0xCF9565,short=1,seed=.3)
H2=dict(H1,shirt=0xF2C94C,stripe=0x3E8A6E,hair='bun',lash=1,seed=2.1)
BOY=dict(kid=1,skin=0xC68B5C,hair='bowl',hairc=0x231619,shirt=0x2FA36B,stripe=0xFFFFFF,collar=1,shorts=0x3A3F55,legs=0xC68B5C,short=1,seed=.4)
ABU=dict(skin=0xB9835A,hair='short',hairc=0xD5D5DA,browc=0xC5C5CC,shirt=0xB5452F,stripe=0xF2B632,legs=0x4A3B32,shoe=0x3A2620,sombrero=0xD9B878,stache=1,seed=2.2)
