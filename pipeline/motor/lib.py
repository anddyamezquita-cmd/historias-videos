from rig2 import *
import json,unicodedata,re
CAP=json.load(open('cap.json'))
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
ORD=[];ST={}
for p in CAP:
    if p['scene'] not in ST:ORD.append(p['scene']);ST[p['scene']]=p['t0']-.15
ST[ORD[0]]=0;END=CAP[-1]['t1']+.3
def cue(sc,w,n=0):
    L=[x['t'] for p in CAP if p['scene']==sc for x in p['words'] if nz(x['w'])==nz(w)]
    return L[n]-ST[sc]
rnd=random.Random(4)
STARS=[(rnd.random()*W*1.6,rnd.random()*900,rnd.random()*2.6+1) for _ in range(90)]
def grad(c,cs,ps=None,h=H,w=W*2):
    c.drawRect(skia.Rect.MakeXYWH(-w/4,0,w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,h)],[col(x) for x in cs],ps)))
def glow(c,x,y,r,h,a):
    c.drawCircle(x,y,r,skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),r,[col(h,a),col(h,0)])))
def roof(c,x,y,w,f):
    shape(c,[(x-34,y),(x+w*.16,y-95),(x+w*.84,y-95),(x+w+34,y)],f,9)
    for i in range(1,8):
        q=i/8;c.drawLine(lerp(x+w*.16,x+w*.84,q),y-90,lerp(x-20,x+w+20,q),y-6,line(INK,4,.55))
    rrect(c,x+w*.12,y-112,w*.76,24,10,f,8)
def mix(a,b,k):
    return sum(int(lerp((a>>s)&255,(b>>s)&255,k))<<s for s in(16,8,0))
def build(mode):
    N={'dusk':.18,'night':.62,'day':0}[mode];ov={'dusk':0x5A2A48,'night':0x0B1A38,'day':0}[mode];m=lambda x:mix(x,ov,N)
    lit=0xFFD874
    sf=skia.Surface(2200,H);c=sf.getCanvas();G=1330
    # far city
    r=random.Random(7)
    for i in range(22):
        h=r.randint(150,380);x=i*104;c.drawRect(skia.Rect.MakeXYWH(x,G-200-h,108,h+200),fill(m(0x7D8FB5),.55))
        for j in range(6):
            if r.random()<.35:c.drawRect(skia.Rect.MakeXYWH(x+20+(j%3)*26,G-170-h+j*38,14,18),fill(lit,.6 if mode!='day' else 0))
    cols=[0xE9D3A6,0xC96F5A,0x8FB9A8,0xD9B45B,0x9FB4D6,0xE5A08A,0xBFD0B0]
    x=-30
    for i in range(7):
        w=[330,300,350,290,340,310,330][i];h=[400,470,380,450,410,480,400][i];y=G-h
        c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),fill(m(cols[i])));c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),line(INK,9))
        for k in range(3):c.drawRect(skia.Rect.MakeXYWH(x,G-110+k*36,w,6),fill(INK,.18))
        roof(c,x,y,w,m(0x4C5B78 if i%2 else 0x7A4A48))
        on=(i%3!=1) and mode!='day'
        rrect(c,x+40,y+60,w-80,110,6,lit if on else m(0xA9D3E6),8)
        for k in range(1,4):c.drawLine(x+40+k*(w-80)/4,y+60,x+40+k*(w-80)/4,y+170,line(INK,6))
        c.drawLine(x+40,y+115,x+w-40,y+115,line(INK,6))
        rrect(c,x+w*.56,G-195,105,195,4,m(0x7B4B34),8);c.drawLine(x+w*.56+52,G-190,x+w*.56+52,G,line(INK,5))
        if i in(1,4): # noren shop curtain
            for k in range(4):rrect(c,x+30+k*32,G-200,32,70,3,m(0xB3282D),6)
            text(c,'店' ,x+92,G-215,54,0xFFFFFF,10,'JP')
        else:rrect(c,x+40,G-180,90,100,4,lit if on and i%2 else m(0x33506B),8)
        x+=w+14
    # sidewalk+road
    c.drawRect(skia.Rect.MakeXYWH(0,G,2200,60),fill(m(0xC9C4C0)));c.drawLine(0,G,2200,G,line(INK,9));c.drawLine(0,G+60,2200,G+60,line(INK,9))
    for k in range(0,2200,110):c.drawLine(k,G+4,k-24,G+58,line(INK,4,.5))
    c.drawRect(skia.Rect.MakeXYWH(0,G+64,2200,H),fill(m(0x5B6070)));
    for k in range(0,2200,260):rrect(c,k,G+330,150,20,4,m(0xF2EFE6),0)
    # vending machine
    rrect(c,1000,G-250,150,255,12,m(0xD8313C),9);rrect(c,1016,G-232,118,120,6,0xEAF7FF,7)
    for k in range(8):rrect(c,1024+(k%4)*27,G-222+(k//4)*54,19,42,5,[0x2FA36B,0xF2B632,0x3E78C2,0xD3263A][k%4],4)
    rrect(c,1030,G-60,90,34,6,0x2A2433,6)
    # poles
    for px in(250,900,1550,2130):
        c.drawLine(px,G+30,px,620,line(INK,38));c.drawLine(px,G+30,px,620,line(m(0x8B8078),22));
        c.drawLine(px-90,690,px+90,690,line(INK,24));c.drawLine(px-90,690,px+90,690,line(m(0x8B8078),12));rrect(c,px+16,740,46,80,8,m(0x9AA4B0),7)
    for a,b in((-400,250),(250,900),(900,1550),(1550,2130)):
        for d in(-80,0,80):c.drawPath(poly([(a+d,690),((a+b)/2+d,790+abs(d)/3,b+d,690)],False),line(INK,5))
    return sf.makeImageSnapshot()
_im={}
def street(c,mode,scroll=0,t=0,z=1):
    if mode not in _im:_im[mode]=build(mode)
    if mode=='dusk':grad(c,[0x2B2352,0x8C3B6B,0xF07B55,0xF9C27A],[0,.35,.6,.75])
    elif mode=='night':grad(c,[0x050B1D,0x10264A,0x23466B],[0,.45,.8])
    else:grad(c,[0x6EB8E8,0xCDEBFA,0xFFF3DC],[0,.5,.8])
    if mode!='day':
        for x,y,r in STARS:c.drawCircle(x-100,y,r,fill(0xFFFFFF,(.35+.5*abs(math.sin(t*1.5+x)))*(1 if mode=='night' else .5)))
    if mode=='night':
        glow(c,820,300,230,0xDDE8FF,.35);circ(c,820,300,70,0xF4EFD6,0);c.drawCircle(795,285,12,fill(0xD6CFAE));c.drawCircle(840,322,17,fill(0xD6CFAE))
    if mode=='dusk':glow(c,760,1010,420,0xFFE29A,.7);circ(c,760,1010,120,0xFFE9B0,0)
    s=(scroll%560) if scroll>560 else scroll
    c.drawImage(_im[mode],-scroll,0)
def lamp(c,x,gy,t,a=1):
    fl=1 if (t*1.3)%2>.14 else .35
    c.drawPath(poly([(x-60,gy-650),(x-210,gy+20),(x+210,gy+20),(x+60,gy-650)]),fill(0xFFE9A0,.20*fl*a));glow(c,x,gy-650,190,0xFFE9A0,.6*fl*a)
    c.drawLine(x+140,gy,x+140,gy-700,line(INK,28));c.drawLine(x+140,gy-700,x,gy-700,line(INK,28));c.drawLine(x+140,gy,x+140,gy-700,line(0x6A7080,13));c.drawLine(x+140,gy-700,x,gy-700,line(0x6A7080,13));rrect(c,x-62,gy-700,124,44,16,0xFFF3C4,8)
def rain(c,t,a=.3,h=0xA9D3E6):
    r=random.Random(3);p=line(h,3,a)
    for i in range(75):
        x=r.random()*1300;y=(r.random()*H+t*1500*(.8+r.random()*.4))%(H+100)-50;c.drawLine(x-y*.12,y,x-y*.12-8,y+55,p)
def void(c,t,a=0x07131F,b=0x1B4256):
    grad(c,[a,b,a],[0,.55,1]);rain(c,t,.22);glow(c,540,1150,650,0x3E8AA0,.35)
    c.drawRect(skia.Rect.MakeXYWH(0,1560,W,400),fill(0x040B14,.8))
def rays(c,x,y,t,h,a=.16,n=14):
    for i in range(n):
        q=i*math.tau/n+t*.15;c.drawPath(poly([(x,y),(x+2200*math.cos(q),y+2200*math.sin(q)),(x+2200*math.cos(q+.2),y+2200*math.sin(q+.2))]),fill(h,a))
def fog(c,t,y=1500,a=.18):
    for i in range(6):
        x=(i*330+t*60*(1+i%2))%1700-300;c.drawOval(skia.Rect.MakeXYWH(x,y+(i%3)*60,620,170),skia.Paint(Color=col(0xCFE3F2,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,45)))
def zoom(c,z,x=540,y=1100):c.translate(x,y);c.scale(z,z);c.translate(-x,-y)
def shake(c,t,a):
    if a>0:c.translate(math.sin(t*71)*a,math.cos(t*57)*a)
def panel(c,y0,y1,fn):
    c.save();c.clipRect(skia.Rect.MakeLTRB(-40,y0,W+40,y1));fn();c.restore()
def build(mode):
    N={'dusk':.16,'night':.6}[mode];ov={'dusk':0x5A2A48,'night':0x0B1A38}[mode];m=lambda x:mix(x,ov,N)
    sf=skia.Surface(2200,H);c=sf.getCanvas();G=1330;r=random.Random(2)
    # volcano + church
    c.drawPath(poly([(-100,G-250),(420,G-640),(520,G-640),(1100,G-250)]),fill(m(0x59638A)));c.drawPath(poly([(330,G-572),(420,G-640),(520,G-640),(610,G-576),(540,G-590),(470,G-560),(400,G-592)]),fill(m(0xF1F1F6)))
    def tower(x,y):
        rrect(c,x,y,130,520,4,m(0xE8CFA0),9);rrect(c,x-12,y+110,154,20,4,m(0xC9A66B),7);R=skia.Rect.MakeXYWH(x+32,y+28,66,80);c.drawRoundRect(R,33,33,fill(INK));circ(c,x+65,y+74,20,0xD9A441,6);c.drawArc(skia.Rect.MakeXYWH(x,y-70,130,140),180,180,True,fill(m(0xC4573D)));c.drawArc(skia.Rect.MakeXYWH(x,y-70,130,140),180,180,True,line(INK,9));c.drawLine(x+65,y-72,x+65,y-124,line(INK,9));c.drawLine(x+46,y-104,x+84,y-104,line(INK,9))
    rrect(c,1080,G-520,380,520,4,m(0xDDBF8C),9);circ(c,1270,G-400,48,m(0xFFD874),9);tower(990,G-640);tower(1420,G-640)
    cols=[0xE2A23B,0xC4573D,0x4C9A8B,0xD98CA0,0x5B82B8,0xE8D2A0,0xB5452F];x=-30
    for i in range(7):
        w=[330,300,350,290,340,310,330][i];h=[380,430,350,420,370,440,390][i];y=G-h;f=m(cols[i])
        c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),fill(f));c.drawRect(skia.Rect.MakeXYWH(x,G-80,w,80),fill(INK,.22));c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),line(INK,9));rrect(c,x-12,y-26,w+24,34,6,m(0xF1E4C8),8)
        for k in range(5):rrect(c,x+w*(k+.5)/5-13,y-58,26,34,4,f,7)
        lit=0xFFCF6B if (i%2==0) else m(0x3A3448)
        for bx in(.2,.62):
            X=x+w*bx;rrect(c,X,y+50,70,110,6,lit,8);c.drawLine(X+35,y+50,X+35,y+160,line(INK,5));rrect(c,X-14,y+130,98,44,4,0,0,a=0)
            for k in range(6):c.drawLine(X-10+k*18,y+128,X-10+k*18,y+172,line(INK,6))
            c.drawLine(X-16,y+126,X+86,y+126,line(INK,9));c.drawLine(X-16,y+174,X+86,y+174,line(INK,9))
        dx=x+w*.36;c.drawRoundRect(skia.Rect.MakeXYWH(dx,G-190,104,230),52,52,fill(m(0x6B4128)));c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,2200,G));c.drawRoundRect(skia.Rect.MakeXYWH(dx,G-190,104,230),52,52,line(INK,9));c.drawLine(dx+52,G-190,dx+52,G,line(INK,6));c.restore();circ(c,dx+38,G-80,6,0xD9A441,4)
        lx=x+w-34;c.drawLine(lx,y+200,lx,y+222,line(INK,7));
        if mode=='night' or 1:glow(c,lx,y+246,90,0xFFD27A,.55)
        rrect(c,lx-17,y+222,34,48,6,0xFFE6A0,7);x+=w
    c.drawRect(skia.Rect.MakeXYWH(0,G,2200,60),fill(m(0xC2AE93)));c.drawLine(0,G,2200,G,line(INK,9));c.drawLine(0,G+60,2200,G+60,line(INK,9));c.drawRect(skia.Rect.MakeXYWH(0,G+64,2200,H),fill(m(0x7D7068)))
    for j in range(9):
        for k in range(26):c.drawRoundRect(skia.Rect.MakeXYWH(k*92-(j%2)*46,G+74+j*62,80,48),22,22,fill(m(0x94867C if r.random()<.6 else 0x6F635C)))
    return sf.makeImageSnapshot()
def tree(c,x,y,s,f):
    c.drawLine(x,y,x,y-240*s,line(INK,38*s));c.drawLine(x,y,x,y-240*s,line(0x3B2C34,22*s))
    for dx,dy,r in((-60,-280,95),(60,-300,100),(0,-390,110)):circ(c,x+dx*s,y+dy*s,r*s,f,0)
def river(c,t,sc=0,tone=0):
    grad(c,[[0x050B1D,0x123050,0x2C6078],[0x1A0B22,0x5B2340,0xC1583F]][tone],[0,.45,.62])
    for x,y,r in STARS:c.drawCircle(x-100,y,r,fill(0xFFFFFF,.35+.5*abs(math.sin(t*1.5+x))))
    if not tone:glow(c,250,640,260,0xDDE8FF,.4);circ(c,250,640,88,0xF4EFD6,0);c.drawCircle(222,622,15,fill(0xD6CFAE));c.drawCircle(276,668,20,fill(0xD6CFAE))
    c.drawPath(poly([(-200,1200),(200,900),(330,960),(620,820),(900,980),(1300,860),(1300,1300),(-200,1300)]),fill([0x12294A,0x3D1A36][tone]))
    for i,(x,s) in enumerate([(60,1.05),(250,.8),(880,.9),(1050,1.15)]):tree(c,x-sc*.3,1290,s,[0x0F2B33,0x2A1A2E][tone])
    c.drawRect(skia.Rect.MakeXYWH(-300,1270,1700,40),fill([0x1C4038,0x4A2A34][tone]));c.drawLine(-300,1270,1400,1270,line(INK,9))
    c.drawRect(skia.Rect.MakeXYWH(-300,1310,1700,330),fill([0x1D5470,0x5A3350][tone]));c.drawLine(-300,1310,1400,1310,line(INK,9))
    if not tone:
        for k in range(7):q=math.sin(t*2+k)*22;c.drawLine(250-95+k*9+q,1335+k*40,250+95-k*9+q,1335+k*40,line(0xF4EFD6,11,.5))
    for k in range(16):
        x=(k*137+t*70*(1+k%3*.4))%1500-200;y=1340+(k*53)%280;c.drawPath(poly([(x,y),(x+35,y-14,x+70,y),(x+105,y+14,x+140,y)],False),line(0xA9DCEB,6,.45))
def bank(c):
    shape(c,[(-300,1640),(200,1590,540,1640),(900,1690,1400,1620),(1400,2300),(-300,2300)],0x2A4A3A,11)
    r=random.Random(4)
    for k in range(26):x=r.random()*1180-50;y=1660+r.random()*230;c.drawPath(poly([(x-14,y),(x-6,y-40),(x,y-6),(x+10,y-46),(x+16,y)],False),line(0x4E7D55,7))
def reeds(c,t):
    for i,x in enumerate((20,70,130,960,1020,1070)):
        h=360+(i*67)%130;s=math.sin(t*1.4+i)*14;c.drawPath(poly([(x,1960),(x+s*.3,1960-h*.5,x+s,1960-h)],False),line(INK,20));c.drawPath(poly([(x,1960),(x+s*.3,1960-h*.5,x+s,1960-h)],False),line(0x3E6B4A,10));rrect(c,x+s-14,1960-h-74,28,86,14,0x7A4A2C,7)
def G_(c,x,y,sc,p,t,a=1,glowa=.4):
    glow(c,x,y-430*sc,520*sc,0xBFE6FF,glowa*a)
    c.saveLayerAlpha(None,int(255*a)) if a<1 else c.save()
    char(c,x,y+math.sin(t*1.8)*14*sc-30*sc,sc,GHOST,dict(dict(noblink=1,tears=1,brow=-1),**p),t);c.restore()
def waves(c,x,y,t,n=4,r0=60,h=0xBFE6FF,sp=420):
    for i in range(n):q=(t*.8+i/n)%1;c.drawCircle(x,y,r0+q*sp,line(h,9*(1-q)+2,.7*(1-q)))
def broken(c,x,y,s,t,split=0,f=0xE0364C):
    c.save();c.translate(x,y);c.scale(s,s);H=[(0,70),(-110,0,-70,-60),(-30,-95,0,-40),(30,-95,70,-60),(110,0,0,70)];shape(c,H,f,9)
    if split:c.drawPath(poly([(0,-42),(-16,-12),(14,10),(-8,34),(0,70)],False),line(INK,11));
    c.restore()
def book(c,x,y,s,k,fn=None):
    c.save();c.translate(x,y);c.scale(s,s)
    rrect(c,-430,-330,860,660,24,0x6B2B22,12)
    for sg in(-1,1):
        w=400*k;shape(c,[(0,-290),(sg*w*.5,-325,sg*w,-290),(sg*w,290),(sg*w*.5,262,0,295)],0xEBD9AE,9)
    if k>.95 and fn:fn()
    c.restore()
def codexart(t,c):
    r=random.Random(3)
    for i in range(11):rrect(c,50,-235+i*46,300-(r.random()*70),13,4,0x7A5B3C,0,a=.75)
    rrect(c,-365,-250,310,470,6,0xDFC68F,7);c.save();c.clipRect(skia.Rect.MakeXYWH(-361,-246,302,462))
    for k in range(3):c.drawPath(poly([(-370,150+k*24),(-330,130+k*24,-290,150+k*24),(-250,170+k*24,-210,150+k*24),(-170,130+k*24,-130,150+k*24),(-90,170+k*24,-40,150+k*24)],False),line(0x2F7FA0,10))
    char(c,-210,160,.62,dict(OTHER,skin=0xB9764A,hair='long',hairc=0x2A1810,coat=0xF7F0DE,sleeve=0xF7F0DE,gown=0xB5452F),dict(mouth='o',brow=-1.2,tears=1,armL=((-60,-20),(-110,-110)),armR=((60,-20),(110,-110))),t);c.restore()
    for i in range(3):c.drawArc(skia.Rect.MakeXYWH(-130+i*16,-190-i*8,40,40),200,200,False,line(0x2F7FA0,7))
def temple(c,t):
    grad(c,[0x0A0716,0x3A1838,0xB24A32],[0,.45,.68])
    for x,y,r in STARS:c.drawCircle(x-100,y,r,fill(0xFFFFFF,.3+.5*abs(math.sin(t*1.5+x))))
    for i in range(5):y=1310-i*92;w=880-i*135;rrect(c,540-w/2,y-92,w,100,4,mix(0xB98A5A,0x2A1430,.45),9)
    for k in range(20):y=1310-k*23;c.drawLine(455,y,625,y,line(INK,6))
    c.drawLine(450,1312,450,850,line(INK,14));c.drawLine(630,1312,630,850,line(INK,14))
    for x,f in((410,0x2F7FA0),(570,0xB5322F)):rrect(c,x,740,110,115,4,f,9);rrect(c,x+34,780,42,75,4,INK,0);rrect(c,x-10,712,130,34,4,0xE8D2A0,8)
    for x in(130,950):
        rrect(c,x-40,1230,80,90,8,0x6B4A3A,9);f=math.sin(t*9+x)*12;glow(c,x,1180,190,0xFF9A3C,.6);shape(c,[(x-42,1232),(x-60,1160,x+f,1090),(x+60,1160,x+42,1232)],0xF2A03A,8);shape(c,[(x-20,1232),(x-26,1190,x+f*.5,1150),(x+26,1190,x+20,1232)],0xFFE27A,0)
    c.drawRect(skia.Rect.MakeXYWH(-300,1312,1700,700),fill(0x2A1A2E));c.drawLine(-300,1312,1400,1312,line(INK,9))
def moon(c,x,y,r=80,h=0xF4EFD6):
    glow(c,x,y,r*3.2,0xDDE8FF,.4);circ(c,x,y,r,h,0);c.drawCircle(x-r*.3,y-r*.2,r*.17,fill(0xD6CFAE));c.drawCircle(x+r*.3,y+r*.3,r*.24,fill(0xD6CFAE))
def stars(c,t,a=.5):
    for x,y,r in STARS:c.drawCircle(x-100,y,r,fill(0xFFFFFF,.3+a*abs(math.sin(t*1.5+x))))
def palm(c,x,y,s,f=0x1F5A45,sw=0):
    c.drawPath(poly([(x,y),(x+20*s,y-190*s,x+sw,y-380*s)],False),line(INK,34*s));c.drawPath(poly([(x,y),(x+20*s,y-190*s,x+sw,y-380*s)],False),line(0x6B4A38,20*s))
    for a in(-160,-125,-90,-55,-20,20,200):
        q=math.radians(a);ex,ey=x+sw+math.cos(q)*190*s,y-380*s+math.sin(q)*120*s+40*s;p=[(x+sw,y-380*s),((x+sw+ex)/2,y-380*s+math.sin(q)*150*s-30*s,ex,ey),((x+sw+ex)/2,y-380*s+math.sin(q)*110*s+26*s,x+sw,y-380*s)];shape(c,p,f,7)
def forest(c,t,sc=0,full=1):
    grad(c,[0x050B1D,0x123A50,0x2E6A70],[0,.45,.65]);stars(c,t);moon(c,800,640,105 if full else 75)
    for k,(h,yy,am) in enumerate(((0x1B3F57,980,230),(0x15344A,1110,170))):
        p=[(-200,1400)]
        for i in range(9):p.append((-200+i*200-sc*(.05+.05*k),yy-(am if i%2 else 0)+((i*37)%60)))
        p.append((1500,1400));c.drawPath(poly(p),fill(h))
    for i in range(12):x=(i*170-sc*.4)%2040-300;tree(c,x,1370,.95+.25*(i%3),[0x123A33,0x0F2F2E][i%2])
    for i in range(4):palm(c,(i*560+90-sc*.6)%2240-400,1400,1.0,0x1E5B45,math.sin(t+i)*10)
    c.drawRect(skia.Rect.MakeXYWH(-400,1370,2000,900),fill(0x1F4433));c.drawLine(-400,1370,1600,1370,line(INK,10))
    r=random.Random(4)
    for k in range(46):x=(r.random()*1500-sc)%1500-200;y=1420+r.random()*480;c.drawPath(poly([(x-14,y),(x-6,y-40),(x,y-6),(x+10,y-46),(x+16,y)],False),line(0x3A7050,7))
def llano(c,t,sc=0,flash=0):
    grad(c,[0x0B0F1F,0x26304A,0x5C5A6A,0x8A6A5A],[0,.35,.6,.7])
    for i in range(7):
        x=(i*290+t*18)%2000-400;c.drawOval(skia.Rect.MakeXYWH(x,480+(i%3)*110,560,170),skia.Paint(Color=col(0x141A2C,.75),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,28)))
    if flash>0:
        c.drawRect(skia.Rect.MakeXYWH(-400,0,2000,H),fill(0xDDE6FF,.45*flash));c.drawPath(poly([(760,540),(700,760),(770,770),(690,1040),(820,800),(752,792),(812,540)]),fill(0xFFF7D0,flash))
    for i in range(6):palm(c,(i*330+40-sc*.35)%1980-300,1300,.62+.12*(i%3),0x1C3D38,14+math.sin(t*2+i)*10)
    c.drawRect(skia.Rect.MakeXYWH(-400,1290,2000,900),fill(0x3E4A2E));c.drawLine(-400,1290,1600,1290,line(INK,10))
    c.drawPath(poly([(440,1290),(640,1290),(1250,2000),(-170,2000)]),fill(0x7A5E42));
    for sg in(0,1):c.drawPath(poly([(440+200*sg,1290),(-170+1420*sg,2000)],False),line(INK,8))
    r=random.Random(9)
    for k in range(44):
        x=(r.random()*1600-sc)%1600-260;y=1330+r.random()*560;w=100+(y-1290)*.95
        if abs(x-540)<w:continue
        g=math.sin(t*2.4+k)*9;c.drawPath(poly([(x-16,y),(x-10+g,y-60),(x,y-8),(x+6+g,y-74),(x+16,y)],False),line(0x7E8A4C,7))
def fan(c,x,y,s,t,sp=1,on=1):
    c.save();c.translate(x,y);c.scale(s,s);oval(c,0,0,120,26,0xDDE3EA,9);rrect(c,-15,-250,30,250,8,0xC4CCD6,9);rrect(c,-60,-40,120,34,12,0xF4F6F9,8)
    for i in range(3):circ(c,-34+i*34,-23,9,[0xD8263C,0x3E78C2,0x2BA85A][i],4)
    c.translate(0,-370);circ(c,0,0,165,0xEAF2F7,11,.55)
    n=4;a0=t*900*sp
    for k in range(3 if sp>.3 else 1):
        c.save();c.rotate(a0-k*14)
        for i in range(n):c.save();c.rotate(i*90);c.drawPath(poly([(0,0),(70,-70,140,-20),(120,40,0,0)]),fill(0x3E9BC8,.85 if k==0 else .3));c.restore()
        c.restore()
    for i in range(18):q=i*math.tau/18;c.drawLine(38*math.cos(q),38*math.sin(q),163*math.cos(q+.2),163*math.sin(q+.2),line(INK,3,.5))
    c.drawCircle(0,0,165,line(INK,11));c.drawCircle(0,0,110,line(INK,4,.5));circ(c,0,0,36,0xF4F6F9,8);c.restore()
def wind(c,x,y,t,L=600,d=1,a=.6,h=0xCFEFFF):
    for i in range(6):
        q=(t*1.3+i*.17)%1;yy=y-120+i*48;x0=x+d*q*L;c.drawPath(poly([(x0,yy),(x0+d*50,yy-22,x0+d*100,yy),(x0+d*150,yy+22,x0+d*200,yy)],False),line(h,8,a*math.sin(q*math.pi)))
def seoul(c,t,x0=-200,x1=1300,y=1350):
    grad(c,[0x0A1230,0x3A2A5E,0xD9705A],[0,.45,.72]);stars(c,t,.4);r=random.Random(12);x=x0;i=0
    c.drawPath(poly([(100,y),(540,y-420),(980,y)]),fill(0x2A2450));c.drawRect(skia.Rect.MakeXYWH(528,y-640,24,230),fill(0x4A4270));c.drawOval(skia.Rect.MakeXYWH(490,y-560,100,44),fill(0x6A5F98));c.drawLine(540,y-640,540,y-740,line(0xD8263C,8))
    while x<x1:
        w=r.randint(110,190);h=r.randint(240,620);rrect(c,x,y-h,w,h+40,4,[0x3B3F6B,0x2E3358,0x4A4678][i%3],8)
        for a in range(int(w/42)):
            for b in range(int(h/62)):
                if r.random()<.55:c.drawRect(skia.Rect.MakeXYWH(x+16+a*42,y-h+24+b*62,22,32),fill([0xFFD874,0xFF9A7A,0x9FE0FF][r.randint(0,2)],.85))
        x+=w+6;i+=1
def kroom(c,t,night=1,win=1):
    grad(c,[0x26345C,0x3E5488,0x26345C] if night else [0xBFDDE8,0xF4E9CF,0xE8D2A8]);
    c.save();c.clipRect(skia.Rect.MakeXYWH(130,600,400,430));c.save();c.translate(-120,-260);
    if win==0:grad(c,[0x0B0F1F,0x26304A,0x3A3428]);stars(c,t,.4);palm(c,420,1330,.8,0x1C3D38)
    elif night:seoul(c,t)
    else:grad(c,[0x7EC4F0,0xDFF3FA])
    c.restore();c.restore();c.drawRect(skia.Rect.MakeXYWH(130,600,400,430),line(INK,34));c.drawRect(skia.Rect.MakeXYWH(130,600,400,430),line(0xE8DCC4,18));c.drawLine(330,600,330,1030,line(INK,22));c.drawLine(330,600,330,1030,line(0xE8DCC4,10))
    rrect(c,760,640,260,760,6,0x7B4B34 if night else 0xA9744F,11);rrect(c,795,690,190,240,4,0x6B3F2B if night else 0x98643F,7);rrect(c,795,980,190,320,4,0x6B3F2B if night else 0x98643F,7);circ(c,800,1010+0,17,0xD9A441,7)
    c.drawRect(skia.Rect.MakeXYWH(-300,1400,1800,900),fill(0x4A3A44 if night else 0xC79A6A));c.drawLine(-300,1400,1500,1400,line(INK,11))
def bed(c,s,p,t,x=520,y=1600,cov=0x5F97A5):
    rrect(c,x-420,y-60,840,240,30,0x6B4A3A,11);rrect(c,x-400,y-110,800,170,40,0xF2EFE6,11);rrect(c,x-385,y-190,240,120,40,0xFFFFFF,10)
    c.save();c.translate(x-235,y-190);c.rotate(-84);head(c,104,s,p,t);c.restore();b=math.sin(t*2)*6 if not p.get('still') else 0
    shape(c,[(x-120,y+70),(x-130,y-120-b,x+60,y-170-b),(x+300,y-180-b,x+410,y-90),(x+410,y+70)],cov,11);c.drawPath(poly([(x-60,y-90),(x+100,y-60,x+380,y-60)],False),line(INK,6,.4))
def road(c,t,sp=1,curve=0,beam=1):
    grad(c,[0x060A18,0x16233F,0x2B3E5C],[0,.4,.62]);stars(c,t,.3);vx=540+curve*420
    c.drawPath(poly([(-300,1120),(100,980),(420,1080),(800,940),(1400,1100),(1400,1200),(-300,1200)]),fill(0x111C30))
    c.drawRect(skia.Rect.MakeXYWH(-400,1130,2000,1100),fill(0x1B2E2A))
    def P(z,o):  # z 0 near..1 far
        y=lerp(1980,1130,z);w=lerp(720,16,z);cx=540+(vx-540)*z*z;return cx+o*w,y
    L=[P(i/14,-1) for i in range(15)];Rr=[P(i/14,1) for i in range(15)][::-1];c.drawPath(poly(L+Rr),fill(0x3A3F4E));c.drawPath(poly(L,False),line(0xE8E4D8,10));c.drawPath(poly(Rr,False),line(0xE8E4D8,10))
    for i in range(7):
        q=1-((i/7+t*.55*sp)%1);z=q**.45 if q>0 else 0;a=P(z,-.02);b=P(min(1,z+.05),.02);c.drawLine(*a,*b,line(0xF2C94C,lerp(24,2,z)))
    for i in range(8):
        q=1-((i/8+t*.4*sp)%1);z=q**.4;x,y=P(z,-1.45 if i%2 else 1.45);s=lerp(1.9,.12,z);tree(c,x,y,s,0x16302C)
    if beam:c.drawPath(poly([(200,2000),(vx-150,1150),(vx+150,1150),(880,2000)]),fill(0xFFF1B0,.16))
def car(c,x,y,s,t,f=0x3E6FA8):
    c.save();c.translate(x,y+math.sin(t*20)*2);c.scale(s,s);c.drawPath(poly([(330,-70),(1100,-170),(1100,60)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(330,0),(1000,0)],[col(0xFFF1B0,.65),col(0xFFF1B0,0)])))
    shape(c,[(-330,-50),(-330,-140),(-210,-155),(-130,-260),(110,-260),(210,-155),(330,-130),(335,-50)],f,12);shape(c,[(-180,-158),(-112,-236),(-15,-236),(-15,-158)],0xBFE0F0,8);shape(c,[(12,-158),(12,-236),(98,-236),(168,-158)],0xBFE0F0,8)
    for x in(-200,205):circ(c,x,-45,62,0x22222C,10);circ(c,x,-45,28,0xC8CDD6,7)
    circ(c,318,-104,18,0xFFE68A,6);c.restore()
def cabin(c,t,girl=None,gp=None,mp=None,wet=0,man=None):
    """vista frontal: conductor delante, asiento trasero detras"""
    grad(c,[0x070B18,0x1A2745,0x0B1020]);
    rrect(c,120,620,840,430,60,0x16243E,14)
    for i in range(16):
        y=(i*71+t*900)%430;x=150+(i*137)%780;c.drawLine(x,620+y*.9,x-6,640+y*.9,line(0xA9D3E6,4,.5))
    rrect(c,40,1050,1000,420,60,0x5A3340,13);c.drawLine(540,1070,540,1460,line(INK,8))
    if girl:c.save();c.clipRect(skia.Rect.MakeLTRB(-100,0,1200,1500));char(c,745,1870,1.45,girl,gp or {},t);c.restore()
    if wet:
        for i in range(6):q=(t*.8+i/6)%1;c.drawCircle(690+(i%3)*50,1190+q*230,9*(1-q*.4),fill(0x8CCBFF,1-q*.6))
        oval(c,745,1440,170,26,0x5FA9D8,0,a=.6)
    c.save();char(c,330,2210,1.95,man or DRIVER,mp or {},t);c.restore()
    c.drawPath(poly([(-60,2000),(-60,1640),(540,1540,1140,1640),(1140,2000)]),fill(0x1B1D2B));c.drawPath(poly([(-60,1640),(540,1540,1140,1640)],False),line(INK,14))
    c.drawCircle(330,1800,190,line(INK,58));c.drawCircle(330,1800,190,line(0x4A4F63,34))
    for x in(40,1040):c.drawLine(x-(40 if x<500 else -40),560,x+(60 if x<500 else -60),1700,line(INK,70))
    rrect(c,430,560,220,74,26,0x2A2E3E,10);rrect(c,446,574,188,46,18,0x9FC0D6,5)
def footprint(c,x,y,s,rot,a=1,f=0x10241C):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p=poly([(-26,70),(-40,20,-34,-30),(-20,-62,24,-50),(44,-10,28,30),(20,84,-26,70)]);c.drawPath(p,fill(f,a));
    for i in range(5):c.drawCircle(-32+i*17,-70+abs(i-1.2)*7,12-i*1.2,fill(f,a))
    c.restore()
def dog(c,x,y,s,t,a=0xF4F4F2,b=0x1E1B26,run=0,bark=0,flip=1):
    c.save();c.translate(x,y);c.scale(s*flip,s);w=math.sin(t*14)*26 if run else 0
    for i,lx in enumerate((-95,-60,70,105)):c.drawLine(lx,-90,lx+(w if i%2 else -w),-8,line(INK,40));c.drawLine(lx,-90,lx+(w if i%2 else -w),-8,line(a if i%2 else b,26))
    c.drawPath(poly([(-130,-150),(-200,-190,-190,-250+math.sin(t*12)*18)],False),line(INK,36));c.drawPath(poly([(-130,-150),(-200,-190,-190,-250+math.sin(t*12)*18)],False),line(b,22))
    rrect(c,-150,-190,300,120,58,a,10);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-150,-190,300,120),58,58),skia.ClipOp.kIntersect,True);c.drawOval(skia.Rect.MakeXYWH(-90,-215,130,100),fill(b));c.restore();c.drawRoundRect(skia.Rect.MakeXYWH(-150,-190,300,120),58,58,line(INK,10))
    c.translate(150,-215);circ(c,0,0,78,a,10);shape(c,[(-60,-50),(-90,20,-62,50),(-30,10,-22,-66)],b,9);k=abs(math.sin(t*9))*26 if bark else 4
    if bark:shape(c,[(30,26),(100,30),(92,42+k),(40,50+k*.7)],0x7A1F2E,8)
    rrect(c,20,-8,92,42,20,a,9);circ(c,106,-2,14,INK,0);circ(c,14,-24,13,INK,0);c.drawCircle(10,-28,4,fill(0xFFFFFF));c.restore()
def horse(c,x,y,s,t,f=0x8A5A3A):
    c.save();c.translate(x,y);c.scale(s,s)
    for lx in(-150,-100,110,160):c.drawLine(lx,-200,lx,-10,line(INK,50));c.drawLine(lx,-200,lx,-10,line(f,34));rrect(c,lx-22,-24,44,26,6,INK,0)
    c.drawPath(poly([(-190,-330),(-280,-280,-250+math.sin(t*3)*20,-130)],False),line(INK,52));c.drawPath(poly([(-190,-330),(-280,-280,-250+math.sin(t*3)*20,-130)],False),line(0x2A1A18,36))
    rrect(c,-210,-370,420,200,90,f,11);shape(c,[(90,-290),(170,-560),(290,-560),(210,-240)],f,11);c.drawPath(poly([(110,-300),(196,-540)],False),line(f,30))
    shape(c,[(190,-640),(300,-640),(400,-520),(370,-470),(200,-520)],f,11);shape(c,[(205,-630),(215,-700),(245,-640)],f,9);circ(c,285,-590,15,INK,0);circ(c,372,-505,8,INK,0)
    for i in range(5):
        bx,by=lerp(180,85,i/4),lerp(-620,-330,i/4);c.drawLine(bx,by,bx-60,by+70,line(INK,30));
        for k in range(3):circ(c,bx-12-k*20,by+14+k*24,15,0x3A2420,5)
        circ(c,bx-66,by+80,9,[0xD8263C,0xF2C94C,0x2BA85A][i%3],4)
    c.restore()
def ciguapa(c,x,y,s,p,t,a=1):
    back=p.get('back');c.save();c.translate(x,y);glow(c,0,-300*s,380*s,0xBFF0D8,.22);c.drawOval(skia.Rect.MakeLTRB(-120*s,-16*s,120*s,22*s),fill(0,.3));c.scale(s,s);w=p.get('walk');sk=CIG['skin']
    f=math.sin(w*math.tau)*26 if w is not None else 0;d=p.get('dir',1)
    for sg in(-1,1):
        lx=sg*36;fx=lx+sg*f;c.drawLine(lx,-150,fx,-30,line(INK,50));c.drawLine(lx,-150,fx,-30,line(sk,34))
        # talon delante, dedos atras (d = hacia donde mira)
        shape(c,[(fx+d*26,-34),(fx+d*34,2),(fx-d*78,4),(fx-d*84,-20),(fx-d*24,-40)],sk,8)
        for k in range(4):circ(c,fx-d*(84-k*3),-16+k*6,7,sk,4)
    sw=math.sin(t*1.7)*12
    for g in(1,) :
        shape(c,[(-108,-430),(-150,-250,-150+sw,-96),(-110+sw,-60),(-70+sw,-92),(-30+sw,-56),(10+sw,-90),(56+sw,-58),(100+sw,-92),(150+sw,-96),(150,-250,108,-430)],CIG['hairc'],10)
        for k in(-.7,-.35,0,.35,.7):c.drawPath(poly([(k*100,-420),(k*130,-260,k*140+sw,-110)],False),line(0x3E3550,6))
    if p.get('hands'):
        for sg in(-1,1):limb(c,[(sg*92,-360),(sg*140,-300),(sg*p['hands'][0],p['hands'][1])],38,sk,sk,24)
    c.translate(p.get('hx',0),-500);c.rotate(p.get('tilt',0));headtop(c,118,CIG,p,t);c.restore()
CIG=dict(skin=0x7A4A32,hair='long',hairc=0x17131F,iris=0x101018,lidc=0x68402C,lash=1,seed=1.7)
MONT=dict(skin=0xC08A60,hair='short',hairc=0x231619,shirt=0xE9E2CF,legs=0x4C5A3A,shoe=0x4A3324,sombrero=0xD9B878,stache=1,seed=.8)
KJ=dict(skin=0xF0CBA4,hair='bowl',hairc=0x17131F,shirt=0x8FD0C8,stripe=0xFFFFFF,legs=0x47527A,shoe=0xF0CBA4,seed=.5)
KM=dict(skin=0xEFC8A2,hair='bun',hairc=0x2A2026,shirt=0xE58FA0,collar=1,legs=0x5A4A6A,shoe=0xF4F4F4,lash=1,seed=2.0)
DOC=dict(skin=0xE6BC94,hair='short',hairc=0x2A2026,coat=0xF7F8FA,sleeve=0xF7F8FA,lapel=0xDCE4EC,dress=1,legs=0x39445A,shoe=0x222230,seed=1.1)
SIL=dict(skin=0x8E8F86,hair='short',hairc=0x1A1A1E,shirt=0xCFC9B4,legs=0x5A5446,shoe=0x3A2A20,sombrero=0xC9A766,lg=560,seed=.7,scl=0x16161C,iris=0xF2D64C,lidc=0x74756C)
BOR=dict(skin=0xCB9468,hair='short',hairc=0x2A1B18,shirt=0xE8E2D0,legs=0x4A5870,shoe=0x5A3A28,sombrero=0xE0C48A,stache=1,seed=1.4)
DRIVER=dict(skin=0xE8BC94,hair='short',hairc=0x3A2620,shirt=0x4C7A5A,collar=1,legs=0x39445A,shoe=0x3A2A20,seed=.9)
CURVA=dict(skin=0xE6E4E8,hair='long',hairc=0x2A1D22,coat=0xF4F6FA,sleeve=0xF4F6FA,gown=0xDCE6EE,legs=0xE6E4E8,shoe=0xF4F6FA,iris=0x4A6A80,lash=1,lidc=0xCFCDD6,seed=1.6)
GUARD=dict(skin=0xE2B48A,hair='short',hairc=0x2A1B18,shirt=0x3F6B45,collar=1,tie=0x24402A,legs=0x34503A,shoe=0x17131F,stache=1,seed=2.3)
def sack(n=5):
    def f(c,x,y):
        c.save();c.translate(x,y);shape(c,[(-20,-20),(-150,40,-130,190),(0,270,110,180),(130,40,20,-20)],0x9A7B52,11);c.drawLine(-26,-18,26,-18,line(INK,16))
        for i in range(n):bone(c,-70+i*36,-40+(i%2)*-26,.5,-60+i*30)
        rrect(c,-62,70,52,48,6,0x7E6240,6);c.restore()
    return f
def bone(c,x,y,s,r=0,f=0xF3EBD6):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
    for w,h in((52,INK),(34,f)):
        c.drawLine(-70,0,70,0,line(h,w*.75))
        for sx in(-1,1):
            for sy in(-1,1):c.drawCircle(sx*84,sy*18,w*.5,fill(h))
    c.restore()
def notes(c,x,y,t,n=7,far=0):
    N=['do','re','mi','fa','sol','la','si']
    for i in range(n):
        k=pop((t-i*.0)/.2);yy=y-i*34+math.sin(t*4+i)*12;circ(c,x+i*118,yy,46,[0xF2EA1E,0xF2B632,0xF08FB0,0x6FD0C0,0x8CCBFF,0xB79CF0,0xFFFFFF][i],8);text(c,N[i],x+i*118,yy+14,40,INK)
def newspaper(c,x,y,s,title,sub,rot=-4,pic=None):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rrect(c,-400,-340,800,700,10,0xEDE3CB,11);rrect(c,-360,-305,720,120,4,0x1D1826,0);text(c,title,0,-222,64,0xEDE3CB);text(c,sub,0,-120,50,INK)
    for i in range(9):rrect(c,90,-80+i*44,270-(i%3)*46,18,4,0x9B927F,0)
    rrect(c,-360,-80,410,390,4,0x9A968E,7);c.save();c.clipRect(skia.Rect.MakeXYWH(-356,-76,402,382));(char(c,-155,560,.95,pic,dict(noblink=1,mouth="flat"),0) if pic else fan(c,-155,330,.75,0,0));c.restore();c.restore()
def clock(c,x,y,r,h,m):
    circ(c,x,y,r,0xFFFFFF,14)
    for i in range(12):q=i*math.pi/6;c.drawLine(x+r*.8*math.cos(q),y+r*.8*math.sin(q),x+r*.9*math.cos(q),y+r*.9*math.sin(q),line(INK,7))
    for a,l,w in((h/12+m/720,.5,14),(m/60,.75,9)):q=a*math.tau-math.pi/2;c.drawLine(x,y,x+r*l*math.cos(q),y+r*l*math.sin(q),line(INK,w))
def globe(c,t,t1,t2,t2at):
    grad(c,[0x07131F,0x1B4256,0x07131F]);stars(c,t)
    glow(c,540,1130,620,0x4FC3E0,.4);circ(c,540,1130,390,0x2F7FB5,13);c.save();c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeXYWH(150,740,780,780)),skia.ClipOp.kIntersect,True)
    L=[[(0,820),(150,790),(260,860),(190,960),(120,1010),(150,1060),(90,1040),(20,930)],[(150,1070),(260,1090),(300,1170),(230,1300),(190,1430),(150,1300),(120,1160)],[(480,830),(600,800),(640,880),(560,930),(470,920)],[(480,960),(620,960),(700,1080),(620,1200),(590,1330),(530,1220),(510,1110),(450,1060)],[(650,800),(900,780),(1000,880),(930,1010),(850,1110),(780,1000),(690,980)],[(890,1230),(1010,1210),(1040,1310),(920,1340)]]
    o=-(t*110)%1150
    for dx in(o-1150,o,o+1150):
        c.save();c.translate(dx,0)
        for I in L:c.drawPath(poly(I),fill(0x6FBF73));c.drawPath(poly(I),line(INK,8))
        c.restore()
    c.drawCircle(700,1200,480,line(0,190,.13));c.restore();c.drawCircle(540,1130,390,line(INK,13))
    for i,(x,y) in enumerate([(390,960),(640,1010),(500,1270),(740,1220),(330,1180)]):
        k=pop((t-.2-i*.16)/.25)
        if k>0:c.save();c.translate(x,y-18*abs(math.sin(t*3+i)));c.scale(k,k);shape(c,[(0,0),(-46,-56,-40,-90),(0,-150,40,-90),(46,-56,0,0)],[0xD8263C,0xF2B632,0xF2EA1E,0x2BA85A,0xF08FB0][i],9);text(c,'?',0,-72,58,0xFFFFFF,10);c.restore()
    fz=lambda s,m:min(m,m*860/(font(m).measureText(s)+70))
    tag(c,t1,540,660,t-.15,0xF2EA1E,INK,fz(t1,92),-3);tag(c,t2,540,1610,t-t2at,0x2BA85A,0xFFFFFF,fz(t2,70),2)
def T(c,s,x,y,t,f=0xF2B632,w=0,m=84,r=-3,icon=None):
    """rotulo que nunca se sale de la pantalla"""
    z=c.getTotalMatrix().getScaleX();xx=540+(x-540)*z;fw=font(m).measureText(s)+70+(m*1.15 if icon else 0);lim=(2*min(xx,W-xx)-60)/z;m=m*min(1,lim/fw) if fw>lim else m
    tag(c,s,x,y,t,f,0xFFFFFF if w else INK,m,r,icon)
RED,GRN,YEL,ORG,DRK,WHT=0xD8263C,0x2BA85A,0xF2EA1E,0xF2B632,0x2A2433,0xEAF4FA
# escenarios de la tanda 2 (episodios 7 a 12)
CAZ=dict(skin=0xC98F64,hair='short',hairc=0x2A1B18,shirt=0x8A6B3E,legs=0x4A5230,shoe=0x3A2A20,sombrero=0xB08A52,stache=1,seed=1.2)
PAT=dict(skin=0xD29A70,hair='long',hairc=0x1A1216,iris=0x3A2A20,lidc=0xB8845C,lash=1,seed=.9)
FIE=dict(PAT,skin=0x8A9A6A,scl=0xF2D64C,iris=0xC0182A,lidc=0x6E7C54)
NIN=dict(skin=0xF0CDAE,hair='bowl',hairc=0x7A5230,shirt=0x3E78C2,stripe=0xFFFFFF,legs=0x4A5870,shoe=0x5A3A28,kid=1,seed=.4)
NIA=dict(skin=0xF0CDAE,hair='long',hairc=0xB8803E,shirt=0xD8263C,collar=1,legs=0x39445A,shoe=0x222230,kid=1,lash=1,seed=1.9)
POL=dict(skin=0xE8C4A0,hair='short',hairc=0x3A2620,coat=0x3B4152,sleeve=0x3B4152,lapel=0x2A2F3E,legs=0x2A2F3E,shoe=0x17131F,seed=1.3)
DIA=dict(skin=0xB02A34,hair='short',hairc=0x120A10,coat=0x17131F,sleeve=0x17131F,lapel=0x7A1420,legs=0x17131F,shoe=0x17131F,scl=0xF2D64C,iris=0x17131F,lidc=0x8A1E28,seed=2.2)
VAM=dict(POL,skin=0xD6DCE6,coat=0x1D1826,sleeve=0x1D1826,lapel=0xB01A30,iris=0xC0182A,lidc=0xB4BAC8)
SOM=dict(POL,skin=0x0B0D18,hairc=0x05060C,coat=0x05060C,sleeve=0x05060C,lapel=0x0B0D18,legs=0x05060C,shoe=0x05060C,scl=0x05060C,iris=0xFF4A5A,lidc=0x0B0D18,browc=0x05060C)
MUJ=dict(skin=0xC48E66,hair='short',hairc=0x17131F,shirt=0xE8E2D0,legs=0x6A3A2A,shoe=0x3A2420,stache=1,seed=.6)
SIG=dict(skin=0xC48E66,hair='long',hairc=0x100C14,coat=0xF4F6FA,sleeve=0xF4F6FA,gown=0xDCE6EE,legs=0xC48E66,shoe=0xC48E66,lash=1,seed=1.4)
JER=dict(skin=0xEFC8A2,hair='short',hairc=0x4A3020,coat=0x39506E,sleeve=0x39506E,lapel=0xE9E2CF,tie=0xD8263C,legs=0x2A3850,shoe=0x17131F,seed=.8)
MAR=dict(CURVA,hairc=0xE8C860,skin=0xEFE6E2,iris=0x4A86B0,lidc=0xD8CCC8,browc=0xA88838,seed=1.1)
TAX=dict(skin=0xD9A87C,hair='short',hairc=0x17131F,shirt=0xF2C94C,collar=1,legs=0x39445A,shoe=0x222230,sombrero=None,seed=1.6)
LOI=dict(MAR,skin=0xE2E6EE,lidc=0xC6CCD8,seed=2.1)
GU1=dict(NIA,skin=0xB87A50,hairc=0x231619,shirt=0xF4F6FA,seed=.2);GU2=dict(NIA,skin=0xE2B088,hairc=0x6A3E22,shirt=0xF4F6FA,seed=1.0);GU3=dict(NIA,skin=0x8A5636,hair='bun',hairc=0x17131F,shirt=0xF4F6FA,seed=2.6)
MAU=dict(skin=0xF0D2B4,hair='bun',hairc=0x6A3A22,coat=0x7A2E4A,sleeve=0x7A2E4A,gown=0x5A2038,legs=0x5A2038,shoe=0x2A1A20,lash=1,seed=1.5)
CAPI=dict(skin=0xC99468,hair='short',hairc=0x17131F,shirt=0x3E5A8A,collar=1,tie=0x1D2A44,legs=0x2A3A5A,shoe=0x17131F,stache=1,seed=2.0)
PER=dict(skin=0xD9A87C,hair='short',hairc=0x2A2026,shirt=0xF4F0E4,collar=1,tie=0x7A4A2C,legs=0x5A4A3A,shoe=0x3A2A20,seed=.3)
def grt(c,cols,pos=None):grad(c,cols,pos)
def floor(c,y,f):c.drawRect(skia.Rect.MakeXYWH(-400,y,2000,1200),fill(f));c.drawLine(-400,y,1600,y,line(INK,11))
def pata(c,x,y,s,p,t,sp=None):
    """La Patasola: una sola pierna terminada en pezuna"""
    sp=sp or PAT;j=p.get('jump');h=0 if j is None else abs(math.sin(j*math.pi))*150
    c.save();c.translate(x,y);c.drawOval(skia.Rect.MakeLTRB(-90*s,-14*s,90*s,20*s),fill(0,.3));c.translate(0,-h*s);c.scale(s,s);c.rotate(p.get('lean',0))
    sk=sp['skin'];c.drawLine(0,-210,0,-50,line(INK,56));c.drawLine(0,-210,0,-50,line(sk,38))
    shape(c,[(-34,-64),(34,-64),(56,2),(6,2),(0,-26),(-6,2),(-56,2)],0x2A1E1C,9)
    sw=math.sin(t*2)*8;d=0xE9E2D2 if sp is PAT else 0x4A5038
    limb(c,[(-84,-440),(-130,-350),p.get('hl',(-120,-250))],40,d,sk,24);limb(c,[(84,-440),(130,-350),p.get('hr',(120,-250))],40,d,sk,24)
    shape(c,[(-86,-470),(-150+sw,-190),(-80+sw,-150),(-20+sw,-180),(40+sw,-146),(100+sw,-180),(150+sw,-190),(86,-470)],d,10)
    c.translate(0,-575);c.rotate(p.get('tilt',0));headtop(c,118,sp,p,t)
    if p.get('fang'):
        for sg in(-1,1):shape(c,[(sg*30-12,44),(sg*30+12,44),(sg*30,86)],0xFFFFFF,5)
    c.restore()
def hoofprint(c,x,y,s,a=1):
    c.save();c.translate(x,y);c.scale(s,s*.6)
    for sg in(-1,1):c.drawPath(poly([(sg*8,-60),(sg*56,-30,sg*50,50),(sg*20,70,sg*8,40)]),fill(0x0E2018,a))
    c.restore()
def cow(c,x,y,s,t,flip=1):
    c.save();c.translate(x,y+math.sin(t*2+x)*3);c.scale(s*flip,s)
    for lx in(-140,-90,90,140):c.drawLine(lx,-140,lx,-10,line(INK,46));c.drawLine(lx,-140,lx,-10,line(0xF4F1EA,30));rrect(c,lx-20,-22,40,24,6,INK,0)
    rrect(c,-190,-310,380,190,70,0xF4F1EA,11);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-185,-305,370,180),66,66),skia.ClipOp.kIntersect,True)
    for a,b,w,h in((-130,-330,150,120),(40,-250,120,150),(-190,-180,90,90)):c.drawOval(skia.Rect.MakeXYWH(a,b,w,h),fill(0x2A1E22))
    c.restore();c.translate(215,-320)
    for sg in(-1,1):shape(c,[(sg*40,-60),(sg*96,-110,sg*80,-140),(sg*60,-110,sg*20,-70)],0xEDE0C0,7);shape(c,[(sg*60,-40),(sg*130,-50),(sg*110,0),(sg*60,-10)],0xF4F1EA,8)
    circ(c,0,0,84,0xF4F1EA,10);oval(c,0,52,70,44,0xF0A8A8,9)
    for sg in(-1,1):circ(c,sg*32,-14,13,INK,0);circ(c,sg*24,52,8,INK,0)
    c.restore()
def blocks(c,t,night=0,sc=0):
    grad(c,[0x5E6E80,0xA8B4BC,0xD6D2C4] if not night else [0x070B18,0x1A2440,0x39405A],[0,.4,.68]);r=random.Random(5)
    for i in range(5):
        x=-260+i*300-sc*.3;h=560+(i%3)*130;f=[0x8E9094,0x9C968A,0x7E8890][i%3];rrect(c,x,1360-h,276,h+30,4,f if not night else mix(f,0x0A1024,.6),11)
        for a in range(4):
            for b in range(int(h/92)-1):c.drawRect(skia.Rect.MakeXYWH(x+26+a*62,1360-h+40+b*92,38,50),fill(([0xFFD874,0x141A2E][r.random()<.6]) if night else 0x55657A));c.drawRect(skia.Rect.MakeXYWH(x+26+a*62,1360-h+40+b*92,38,50),line(INK,5))
    floor(c,1360,0x7E7C78 if not night else 0x5A6280);c.drawRect(skia.Rect.MakeXYWH(-400,1470,2000,900),fill(0x4C4E56 if not night else 0x464D68));c.drawLine(-400,1470,1600,1470,line(INK,9))
def volga(c,x,y,s,t,beam=0,f=0x1A1B24):
    c.save();c.translate(x,y+math.sin(t*20)*2);c.scale(s,s)
    if beam:c.drawPath(poly([(350,-80),(1100,-170),(1100,60)]),fill(0xFFF1B0,.3))
    shape(c,[(-370,-50),(-380,-130),(-220,-155),(-140,-262),(100,-262),(190,-158),(360,-140),(372,-50)],f,12);c.drawLine(-360,-104,360,-104,line(0xDDE3EA,8))
    for w in([(-196,-158),(-126,-240),(-20,-240),(-20,-158)],[(4,-158),(4,-240),(90,-240),(160,-158)]):
        shape(c,w,0xF6F4EC,8)
        for k in range(4):q=(k+1)/5;c.drawLine(lerp(w[0][0],w[3][0],q),-160,lerp(w[1][0],w[2][0],q),-238,line(0xB8B4A8,5))
    for X in(-225,230):circ(c,X,-42,66,0x15161E,10);circ(c,X,-42,44,0xF4F4F2,7);circ(c,X,-42,18,0xC8CDD6,6)
    circ(c,352,-104,20,0xFFE68A,6);c.restore()
def volgaf(c,x,y,s,t,on=1):
    c.save();c.translate(x,y+math.sin(t*24)*2);c.scale(s,s)
    for X in(-230,230):rrect(c,X-52,-70,104,90,16,0x15161E,9)
    shape(c,[(-240,-300),(-180,-470),(180,-470),(240,-300)],0x1A1B24,12);shape(c,[(-200,-310),(-156,-440),(156,-440),(200,-310)],0xF6F4EC,8)
    for k in range(9):q=(k+1)/10;c.drawLine(lerp(-200,200,q),-312,lerp(-156,156,q),-438,line(0xB8B4A8,5))
    rrect(c,-310,-310,620,260,50,0x1A1B24,12);rrect(c,-150,-210,300,96,18,0xC8CDD6,9)
    for k in range(9):c.drawLine(-120+k*30,-202,-120+k*30,-122,line(INK,8))
    for X in(-228,228):
        if on:glow(c,X,-190,210,0xFFF1B0,.8)
        circ(c,X,-190,56,0xFFF6D0 if on else 0x9AA2B0,11)
    rrect(c,-330,-84,660,44,20,0xDDE3EA,10);c.restore()
def carwin(c,who,p,t,open=1,s=1.5):
    """ventanilla del conductor, de cerca"""
    grad(c,[0x05070F,0x141A2E,0x05070F]);c.drawRect(skia.Rect.MakeXYWH(-300,560,1700,1500),fill(0x15161E));c.drawRect(skia.Rect.MakeXYWH(90,640,900,640),fill(0x07080F));c.save();c.clipRect(skia.Rect.MakeXYWH(90,640,900,640))
    char(c,560,1830,s,who,dict(dict(noblink=1),**p),t);h=640*(1-open)
    if h>2:
        c.drawRect(skia.Rect.MakeXYWH(90,1280-h,900,h),fill(0xF6F4EC))
        for i in range(12):c.drawLine(120+i*78,1280-h,120+i*78,1280,line(0xB8B4A8,9))
        c.drawLine(90,1280-h,990,1280-h,line(INK,10))
    c.restore();c.drawRoundRect(skia.Rect.MakeXYWH(90,640,900,640),50,50,line(INK,40));c.drawRoundRect(skia.Rect.MakeXYWH(90,640,900,640),50,50,line(0xC8CDD6,18));c.drawLine(-300,1420,1400,1420,line(0xDDE3EA,18));rrect(c,680,1490,230,54,24,0xDDE3EA,10);c.drawLine(0,560,1400,560,line(INK,14))
def alley(c,t,sc=0):
    grad(c,[0x070B1E,0x1F2C52,0x3E4A6A],[0,.45,.7]);stars(c,t);moon(c,800,640,80)
    for i in range(4):
        for sg in(-1,1):
            X=540+sg*(600-i*120);w=150;h=900-i*170;f=[0xC9785A,0xD9A85A,0x7A9AA8,0xB86A7A][(i+(sg>0))%4];f=mix(f,0x0A1030,.45);rrect(c,X-w/2-(60 if sg<0 else 0),1330-h+i*18,w+60,h,4,f,10);yy=1330-h*.55;rrect(c,X-34,yy,68,96,34,0x141A2E if (i+sg)%2 else 0xFFD27A,8);shape(c,[(X-w/2-90,1330-h+i*18),(X+w/2+90,1330-h+i*18),(X+w/2+60,1290-h+i*18),(X-w/2-60,1290-h+i*18)],0x6A3428,8)
    floor(c,1330,0x4A4658);r=random.Random(3)
    for k in range(50):x,y=r.random()*1400-160,1360+r.random()*600;c.drawOval(skia.Rect.MakeXYWH(x,y,70,24),line(0x35324A,6))
def tanque(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-260,-190,520,200,16,0x9A968E,12);c.drawOval(skia.Rect.MakeXYWH(-236,-222,472,70),fill(0x3E86B0));c.drawOval(skia.Rect.MakeXYWH(-236,-222,472,70),line(INK,11))
    for i in range(3):c.drawOval(skia.Rect.MakeXYWH(-160+i*90+math.sin(t*2+i)*14,-200+i*8,80,14),line(0xBFE6FF,5,.8))
    for i in range(4):c.drawLine(-180+i*120,-150,-180+i*120,4,line(0x7A766E,6))
    c.restore()
def comb(c,x,y):
    c.save();c.translate(x,y);rrect(c,-60,-30,120,30,8,0xF2C22E,7)
    for i in range(6):c.drawLine(-48+i*19,0,-48+i*19,34,line(INK,10));c.drawLine(-48+i*19,0,-48+i*19,30,line(0xF2C22E,5))
    c.restore()
def horsehead(c,x,y,s,t,mouth=0):
    c.save();c.translate(x,y);c.scale(s,s);f=0x7A4A30
    shape(c,[(-190,-110),(-250,160,-200,420),(200,420),(250,160,190,-110),(0,-280,-190,-110)],0x100C14,10)
    for sg in(-1,1):shape(c,[(sg*60,-170),(sg*70,-300),(sg*150,-190),(sg*120,-120)],f,10)
    shape(c,[(-130,-150),(0,-210,130,-150),(150,-20,100,120),(120,300,0,310),(-120,300,-100,120),(-150,-20,-130,-150)],f,12)
    shape(c,[(-24,-170),(24,-170),(34,120),(-34,120)],0xE9DCC8,0);shape(c,[(-60,-180),(-10,-60),(10,-150),(40,-50),(70,-180),(0,-215,-60,-180)],0x100C14,7)
    oval(c,0,226,104,82,mix(f,0,.25),10)
    for sg in(-1,1):circ(c,sg*82,-40,42,0xFFF2C0,9);circ(c,sg*82,-40,17,0xC0182A,0);oval(c,sg*44,206,16,22,INK,0)
    if mouth:
        rrect(c,-66,250,132,30+mouth*46,18,0x7A1F2E,9)
        for i in range(5):rrect(c,-54+i*22,252,20,24,3,0xF4EFD6,5)
    c.restore()
def siguanaba(c,x,y,s,p,t):
    char(c,x,y,s,SIG,dict(dict(mouth='none',noblink=1),**p),t);horsehead(c,x,y-640*s,.95*s,t,p.get('m',0))
def cliff(c,t):
    grad(c,[0x070B1E,0x1F2C52,0x4A5A7A],[0,.45,.75]);stars(c,t);moon(c,800,640,90);c.drawPath(poly([(-200,1300),(160,1000),(420,1220),(760,960),(1300,1300),(1300,2000),(-200,2000)]),fill(0x16233E))
    fog(c,t,1500,.5);fog(c,t+5,1640,.5);shape(c,[(-200,1500),(560,1500),(620,1560),(560,1680),(610,1800),(540,2100),(-200,2100)],0x5A4A3E,12);c.drawPath(poly([(-200,1500),(560,1500)],False),line(0x3A7050,20))
def ball(c,t):
    grad(c,[0x24102E,0x7A2E4A,0xC8743C],[0,.5,.75]);
    for i in range(7):x=(i*200+math.sin(t+i)*60)%1200-60;y=620+(i*131)%600;c.drawCircle(x,y,34,fill(0xFFE9B0,.18+.14*math.sin(t*3+i)))
    for i in range(6):x=60+i*200;rrect(c,x-36,560,72,800,6,0x9A4A3A,9);c.drawLine(x-36,640,x+36,640,line(INK,7))
    c.drawLine(540,-20,540,560,line(INK,9));circ(c,540,640,92,0xDDE6F2,11)
    for i in range(5):c.drawLine(454,590+i*25,626,590+i*25,line(0x8A96AC,4))
    for i in range(7):c.drawLine(478+i*21,560,478+i*21,722,line(0x8A96AC,4))
    floor(c,1360,0x8A4A2C)
    for i in range(9):c.drawLine(540+(i-4)*140,1360,540+(i-4)*420,2100,line(0x6A3620,6))
def tomb(c,x,y,s,cross=0):
    c.save();c.translate(x,y);c.scale(s,s)
    if cross:rrect(c,-16,-170,32,180,4,0x8E96A4,8);rrect(c,-60,-130,120,30,4,0x8E96A4,8)
    else:shape(c,[(-60,10),(-60,-90),(-60,-150,0,-150),(60,-150,60,-90),(60,10)],0x9AA2B0,9);text(c,'R.I.P.',0,-70,34,0x4A5262)
    c.restore()
def gate(c,t,bent=0,z=0,burn=0):
    grad(c,[0x070B1E,0x1F2C52,0x3E5068],[0,.45,.7]);stars(c,t);moon(c,830,680,80)
    c.drawRect(skia.Rect.MakeXYWH(-400,1300,2000,900),fill(0x24382F))
    for i in range(7):tomb(c,120+i*150,1330+(i%2)*50,.8+.2*(i%3),i%3==1)
    fog(c,t,1330,.35)
    for i in range(13):
        x=180+i*60;b=0
        if bent and i in(5,6,7):b=(-46,0,46)[i-5]
        if bent and i==6:continue
        p=[(x,900),(x+b*2.2,1200,x,1500)];c.drawPath(poly(p,False),line(INK,30));c.drawPath(poly(p,False),line(0x59627A,16))
        if burn and i in(5,7):
            c.drawPath(poly([(x+b*.7,1080),(x+b*1.1,1200,x+b*.7,1320)],False),line(0x2A1410,18));glow(c,x+b,1200,90,0xFF7A2A,.5)
            for k in range(4):c.drawLine(x+b-26,1160+k*24,x+b+26,1156+k*24,line(0x120A08,14))
        shape(c,[(x-16,900),(x,850),(x+16,900)],0x59627A,7)
    for y in(960,1470):c.drawLine(150,y,930,y,line(INK,36));c.drawLine(150,y,930,y,line(0x59627A,20))
    for x in(100,980):rrect(c,x-75,800,150,740,6,0x8A8478,12);rrect(c,x-95,770,190,50,6,0xA8A294,11)
    rrect(c,190,700,700,120,14,0x2A2F3E,12);text(c,'RESURRECCIÓN',540,784,76,0xE9E2CF);c.drawLine(100,760,190,760,line(INK,16));c.drawLine(890,760,980,760,line(INK,16))
    c.drawRect(skia.Rect.MakeXYWH(-400,1540,2000,900),fill(0x3A3F4E));c.drawLine(-400,1540,1600,1540,line(INK,10))
def bath(c,t,ref=None,crack=0,drip_=0,dark=0,tap=1):
    grad(c,[0xA8D8D0,0xC8E8DE,0x8ABAB4] if not dark else [0x1A3A44,0x3E6E74,0x1A3A44]);
    for i in range(12):c.drawLine(i*110-60,0,i*110-60,1500,line(0x7AA8A4 if not dark else 0x24505A,5))
    for i in range(14):c.drawLine(-200,i*110,1400,i*110,line(0x7AA8A4 if not dark else 0x24505A,5))
    c.drawRect(skia.Rect.MakeXYWH(210,600,660,680),fill(0x0E1F2C if dark else 0xDDF2F4));c.save();c.clipRect(skia.Rect.MakeXYWH(210,600,660,680))
    if ref:ref()
    c.drawPath(poly([(230,900),(480,600),(560,600),(230,1000)]),fill(0xFFFFFF,.12))
    if crack:
        for a in range(9):q=a*.7;c.drawPath(poly([(540,940),(540+150*math.cos(q),940+150*math.sin(q)),(540+420*math.cos(q+.12),940+420*math.sin(q+.12))],False),line(0xFFFFFF,6))
    c.restore();c.drawRoundRect(skia.Rect.MakeXYWH(210,600,660,680),20,20,line(INK,44));c.drawRoundRect(skia.Rect.MakeXYWH(210,600,660,680),20,20,line(0xE8DCC4,24))
    shape(c,[(230,1470),(850,1470),(790,1640,540,1660),(290,1640,230,1470)],0xF4F6F9,13);rrect(c,460,1640,160,320,10,0xE2E8EE,12);oval(c,540,1480,270,30,0xC8D6E0,9)
    if tap:
        rrect(c,505,1360,70,110,12,0xC8CDD6,10);rrect(c,505,1350,70,40,12,0xC8CDD6,9)
        for sg in(-1,1):rrect(c,540+sg*90-28,1390,56,40,12,0xD8263C if sg<0 else 0x3E78C2,9)
        if drip_:c.drawLine(540,1400,540,1490+0,line(0x8CCBFF,26,.9));[c.drawCircle(540+math.cos(k*1.7)*60*((t*2+k*.2)%1),1480-40*((t*2+k*.2)%1),9,fill(0xBFE6FF)) for k in range(6)]
def mansion(c,x,y,s,fire=0,t=0,sign='ESCOLA'):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-420,-420,840,430,6,0xE9D9B0,13);shape(c,[(-470,-420),(0,-600),(470,-420)],0xA8523A,13)
    for i in range(6):
        if i in(2,3):continue
        for yy in(-370,-170):rrect(c,-380+i*134,yy,90,130,8,0xFF9A2A if fire else 0x55708A,9);c.drawLine(-335+i*134,yy,-335+i*134,yy+130,line(INK,6))
    rrect(c,-90,-190,180,200,8,0x6B4128,11);c.drawLine(0,-190,0,10,line(INK,8));rrect(c,-150,-370,300,90,10,0x2F5A38,9);text(c,sign,0,-304,60,0xFFFFFF)
    for X in(-170,170):rrect(c,X-22,-410,44,420,4,0xF6F0DC,9)
    if fire:
        for i in range(8):flame(c,-380+i*110,-400+(i%2)*60,1.1+.3*(i%3),t+i)
    c.restore()
def flame(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s*(1+.12*math.sin(t*11)));w=math.sin(t*9)*14
    shape(c,[(-60,20),(-90,-60,-30+w,-120),(-20+w,-90),(0+w,-190),(60+w,-120,50,-70),(66,-90),(90,-20,60,20)],0xF2702A,8);c.drawPath(poly([(-30,16),(-40,-40,0+w*.6,-100),(44,-40,30,16)]),fill(0xF2D64C));c.restore()
def balete(c,x,y,s,f=0x1B3A34):
    c.save();c.translate(x,y);c.scale(s,s);b=0x4A3A34
    for k in range(7):q=-150+k*50;c.drawPath(poly([(q*1.5,0),(q*.6,-240,q*.5,-560)],False),line(INK,46));
    for k in range(7):q=-150+k*50;c.drawPath(poly([(q*1.5,0),(q*.6,-240,q*.5,-560)],False),line(mix(b,0,.12*(k%2)),28))
    for a,bb,r in((-230,-640,190),(0,-740,230),(230,-640,190),(-90,-560,170),(110,-560,170)):circ(c,a,bb,r,f,0)
    for k in range(9):q=-300+k*75;c.drawPath(poly([(q,-560),(q+12,-420,q-6,-330-(k%3)*50)],False),line(mix(b,0,.3),7))
    c.restore()
def balroad(c,t,sp=1,beam=1):
    road(c,t,sp,0,beam)
    for i in range(6):
        q=1-((i/6+t*.3*sp)%1);z=q**.4;y=lerp(1980,1130,z);w=lerp(720,16,z);s=lerp(2.1,.12,z);balete(c,540+(-1.7 if i%2 else 1.7)*w,y,s)
    for i in range(7):circ(c,i*190-40,480+(i%2)*50+math.sin(t+i)*8,170,0x10261F,0)
def taxi(c,x,y,s,t):
    car(c,x,y,s,t,0xF2C22E);c.save();c.translate(x,y);c.scale(s,s);rrect(c,-60,-306,120,48,10,0xFFFFFF,8);text(c,'TAXI',0,-270,36,INK)
    for i in range(10):c.drawRect(skia.Rect.MakeXYWH(-150+i*30,-118+(i%2)*14,30,14),fill(INK))
    c.restore()
def rmirror(c,t,who=None,p=None,zoomin=1):
    """retrovisor gigante"""
    grad(c,[0x060A18,0x1A2745,0x060A18])
    for i in range(20):x=(i*137)%1080;y=(i*211+t*700)%H;c.drawLine(x,y,x-6,y+60,line(0xA9D3E6,4,.25))
    c.drawLine(540,480,540,760,line(INK,60));c.drawLine(540,480,540,760,line(0x3A3F52,34));rrect(c,70,740,940,560,110,0x2A2E3E,16);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(110,780,860,480),80,80),skia.ClipOp.kIntersect,True);grad(c,[0x0E1630,0x24345A,0x3A2430]);rrect(c,60,1120,960,300,60,0x5A3340,12)
    if who:char(c,540,1950,1.55,who,dict(dict(noblink=1,mouth='flat'),**(p or {})),t)
    c.restore();c.drawRoundRect(skia.Rect.MakeXYWH(110,780,860,480),80,80,line(INK,10));c.drawPath(poly([(170,1000),(330,790),(390,790),(170,1080)]),fill(0xFFFFFF,.12))
