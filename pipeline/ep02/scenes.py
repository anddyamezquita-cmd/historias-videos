from rig import *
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
def S_hook(c,t):
    b=cue('hook','tienes');e=cue('hook','Y')-.1
    if t<b-.05:
        shake(c,t,3);zoom(c,1.03+.07*t,540,900);grad(c,[0x04101F,0x1C5470,0x04101F]);waves(c,540,1110,t,5,160);G_(c,540,2300,2.35,dict(mouth='talk',look=(.5*math.sin(t*1.5),-.2),tilt=6*math.sin(t*1.7)),t);rain(c,t,.28)
        tag(c,'¿LA OYES LEJOS?',540,1560,1 if t<.9 else 1,0xF2B632,INK,92,-4)
    elif t<e:
        q=t-b+.05;shake(c,t,12*cl(1-q/.4));zoom(c,1+.2*pop(q/.3),540,1100);grad(c,[0x2A0410,0xA01830,0x2A0410]);rays(c,540,1100,t*3,0xFFC0C0,.13);G_(c,540,2560,2.95,dict(mouth='o',look=(0,0),brow=1,eyes=1.15,veila=.2),t);tag(c,'¡CORRE!',540,1560,q,0xD8263C,0xFFFFFF,130,-4)
        if q<.1:c.drawRect(skia.Rect.MakeXYWH(-W,-H,W*3,H*3),fill(0xFFFFFF,1-q/.1))
    else:
        q=t-e;void(c,t,0x120A06,0x5B3416);book(c,540,1180,1.0,ez(q/.5),lambda:codexart(t,c));tag(c,'LO MÁS EXTRAÑO',540,680,q-.15,0xF2EA1E,INK,84,-3);tag(c,'AL FINAL',540,1600,q-.6,0xD8263C,0xFFFFFF,80,3)
def S_town(c,t):
    n=cue('town','Al')-.1;f=cue('town','Nadie')-.1
    if t<n:zoom(c,1.12-.05*t/2,560,1000);street(c,'dusk',520+t*30,t);tag(c,'MÉXICO',540,610,t-.05,0x2BA85A,0xFFFFFF,120,-3);tag(c,'ÉPOCA COLONIAL',540,790,t-cue('town','época'),0xF2B632,INK,70,2)
    elif t<f:
        q=t-n;zoom(c,1.03);street(c,'night',150+q*70,t);w=t*1.9
        for i,(s,x) in enumerate([(H1,190),(MARIA,470),(H2,730),(ABU,960)]):char(c,x-q*22,1680+(i%2)*40,1.2,s,dict(flip=-1,walk=w+i*.21,look=(.5,-.1),mouth=['o','wave','sad','flat'][i],brow=-.8,lean=4),t)
        k=q*3;tag(c,'¡TODOS ADENTRO!',540,700,t-cue('town','todos'),0xD8263C,0xFFFFFF,80,-3)
    else:q=t-f;zoom(c,1+.06*q,540,1200);street(c,'night',430,t);fog(c,t,1380,.3);fog(c,t+9,1500,.25);waves(c,540,1250,t,3,40,0xBFE6FF,500);tag(c,'¿LO ESCUCHAS?',540,760,q-.3,0x2A2433,0xFFFFFF,80,-2)
def S_cry(c,t):
    m=cue('cry','rostro')-.4;g=cue('cry','Ay')-.08
    if t<m:
        k=t/m;zoom(c,1+.05*t,560,1200);river(c,t);G_(c,lerp(980,620,ez(k)),1360,.78,dict(mouth='flat',lid=.3,look=(-.4,.2)),t);fog(c,t,1290,.25);bank(c);reeds(c,t);tag(c,'DE BLANCO',540,650,t-cue('cry','blanco'),0xEAF4FA,INK,84,-3)
    elif t<g:q=t-m;zoom(c,1+.05*q);grad(c,[0x04101F,0x1C4C66,0x04101F]);rain(c,t,.25);G_(c,540,2240,2.3,dict(mouth='sad',lid=.45,look=(0,.5),veila=.55,armL=((-20,95),(40,40)),armR=((20,95),(-40,40)),armfront=(0,1)),t);tag(c,'¿QUIÉN ES?',540,1560,q-.4,0xF2B632,INK,84,3)
    else:
        q=t-g;shake(c,t,12*cl(1-q/1.4));zoom(c,1+.14*pop(q/.35));grad(c,[0x04101F,0x2E7C98,0x04101F]);rays(c,540,1130,t*2,0xE6FAFF,.12);waves(c,540,1200,t*1.6,6,150,0xFFFFFF,700);G_(c,540,2230,2.3,dict(mouth='o',brow=-1.4,browup=1,look=(0,-.6),eyes=1.1,veila=.22,armL=((-90,-10),(-150,-150)),armR=((90,-10),(150,-150))),t)
        tag(c,'¡AY, MIS HIJOS!',540,1560,q,0xD8263C,0xFFFFFF,104,-4)
def S_love(c,t):
    d=cue('love','tuvo')-.1;a=cue('love','Pero')-.1
    if t<d:
        zoom(c,1+.03*t);street(c,'dusk',300,t);char(c,345,1700,1.4,MARIA,dict(mouth='smile',look=(.8,-.1),lid=.15),t);char(c,740,1700,1.42,GENT,dict(mouth='smile',look=(-.8,0),armL=((-70,60),(-150,30))),t)
        for i in range(6):q=(t*.45+i/6)%1;broken(c,545+math.sin(i*2+t)*45,1180-q*430,.35+.3*q,t,f=0xE0364C) if t>.5 else None
        tag(c,'UNA VERSIÓN CUENTA...',540,620,t-.1,0xF2EFE6,INK,60,-2)
    elif t<a:
        q=t-d;zoom(c,1.04);street(c,'dusk',300,t);char(c,230,1660,1.25,MARIA,dict(mouth='smile',look=(.6,.4)),t);char(c,850,1660,1.25,GENT,dict(mouth='flat',look=(.8,-.2)),t)
        for i,(s,x) in enumerate(((H1,440),(H2,640))):
            k=pop((q-.2-i*.22)/.3)
            if k>0:c.save();c.translate(x,1720);c.scale(k,k);char(c,0,-abs(math.sin(t*6+i))*22,1.05,s,dict(mouth='grin',browup=.5,look=(.2,-.3)),t);c.restore()
        tag(c,'DOS HIJOS',540,720,t-cue('love','dos'),0xF2B632,INK,88,-3)
    else:
        q=t-a;zoom(c,1.03);street(c,'night',300,t);char(c,700+q*75,1500,.92,GENT,dict(back=0,walk=t*1.3,look=(.8,0),mouth='smile'),t);char(c,900+q*75,1510,.88,OTHER,dict(walk=t*1.3+.2,mouth='smile',look=(-.7,0)),t);rain(c,t,.4)
        char(c,300,1760,1.5,MARIA,dict(mouth='sad',brow=-1.3,browup=.6,tears=1,look=(.8,-.1),armR=((26,80),(-50,40)),armfront=(1,)),t);k=pop((q-.3)/.3)
        if k>0:broken(c,585,930,1.15*k,t,1)
        tag(c,'LA ABANDONÓ',690,690,t-cue('love','abandonó'),0xD8263C,0xFFFFFF,72,-3)
def boat(c,x,y,s,f,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);shape(c,[(-90,0),(90,0),(55,50),(-55,50)],f,9);shape(c,[(0,-75),(52,0),(-52,0)],0xF7F1E2,9);c.restore()
def S_river(c,t):
    r=cue('river','Cuando')-.1;l=cue('river','corriente')-.35
    if t<r:
        k=t/r;zoom(c,1+.04*t,540,1300);river(c,t,0,1);bank(c);sc=lerp(1.25,1.08,k);y=lerp(1830,1730,k)
        char(c,540,y,sc,MARIA,dict(back=1,walk=t*.9),t)
        for x,s,h in((300,H1,0),(780,H2,.3)):char(c,x+(540-x)*.12*k,y+20,sc*.86,s,dict(back=1,walk=t*1.1+h),t)
        rain(c,t,.45);c.drawRect(skia.Rect.MakeXYWH(-W,0,W*3,H),fill(0x14040C,.28*k));tag(c,'DOLOR Y RABIA',540,690,t-cue('river','dolor'),0xD8263C,0xFFFFFF,84,-3)
    elif t<l:
        q=t-r;shake(c,t,5*cl(1-q));zoom(c,1+.09*q);grad(c,[0x0A0716,0x43314F,0x0A0716]);rain(c,t,.4);char(c,540,2220,2.35,MARIA,dict(mouth='o',brow=-1.5,browup=1.2,eyes=1.2,noblink=1,tears=1 if q>.8 else 0,look=(0,.2),armL=((-40,80),(-10,-40)),armR=((40,80),(10,-40)),armfront=(0,1)),t);tag(c,'DEMASIADO TARDE',540,1580,t-cue('river','tarde')+.1,0x2A2433,0xFFFFFF,72,-3)
    else:
        q=t-l;zoom(c,1.06+.03*q,640,1450);river(c,t);boat(c,430+q*150,1410+math.sin(t*3)*8,.95,0xC8323F,math.sin(t*2.3)*7);boat(c,640+q*175,1500+math.sin(t*3+1)*8,1.05,0xF2C94C,math.sin(t*2+1)*7);bank(c);reeds(c,t);fog(c,t,1300,.22);rain(c,t,.3)
def S_curse(c,t):
    y=cue('curse','Y')-.1
    river(c,t) if t<y else None
    if t<y:
        zoom(c,1);bank(c);char(c,540,1990,1.45,MARIA,dict(mouth='sad',lid=1,brow=-1.4,tears=1,tilt=12,lean=6,armL=((0,70),(60,10)),armR=((0,70),(-60,10)),armfront=(0,1)),t);rain(c,t,.45)
    else:
        q=t-y;k=ez(q/1.1);zoom(c,1+.03*q);river(c,t);fog(c,t,1300,.3);bank(c)
        if k<1:c.saveLayerAlpha(None,int(255*(1-k)));char(c,540,1990,1.45,MARIA,dict(mouth='sad',lid=1,tears=1,tilt=12,noblink=1),t);c.restore()
        G_(c,540+math.sin(q*1.3)*90*k,lerp(1990,1760,k),1.5,dict(mouth='wave',look=(math.sin(t*2.2)*.9,0),armL=((-80,30),(-170,-10)),armR=((80,30),(170,-10))),t,max(.02,k));tag(c,'CADA NOCHE',540,1610,t-cue('curse','cada'),0xEAF4FA,INK,88,-3)
def S_kids(c,t):
    s=cue('kids','si')-.1;p=cue('kids','Puede')-.1
    if t<s:zoom(c,1.03);street(c,'dusk',700,t);char(c,700,1700,1.4,ABU,dict(mouth='talk',brow=.8,look=(-.8,.5),armL=((-70,-10),(-80,-120))),t);char(c,310,1710,1.3,BOY,dict(mouth='flat',look=(.8,-.7),browup=1),t);tag(c,'LOS ABUELOS LO SABEN',540,650,t-cue('kids','abuelos'),0xF2B632,INK,64,-3)
    elif t<p:
        q=t-s;zoom(c,1+.03*q);river(c,t);bank(c);char(c,400,1800,1.35,BOY,dict(back=1),t);reeds(c,t);fog(c,t,1300,.25);k=pop((t-cue('kids','acerques'))/.3)
        if k>0:
            c.save();c.translate(740,960);c.scale(k,k);circ(c,0,0,170,0xF7F7FA,14);
            for j in(-50,0,50):c.drawPath(poly([(-100,j),(-50,j-32,0,j),(50,j+32,100,j)],False),line(0x2F7FB5,18))
            c.drawCircle(0,0,170,line(0xD8263C,34));c.drawLine(-118,-118,118,118,line(0xD8263C,34));c.restore()
        tag(c,'DE NOCHE NO',540,690,t-cue('kids','agua'),0xD8263C,0xFFFFFF,88,-3)
    else:
        q=t-p;zoom(c,1.04+.03*q);river(c,t);bank(c);G_(c,700,1700,1.6,dict(mouth='slit' if 0 else 'smile',look=(-.6,.9),lid=.2,tilt=-9,armL=((-90,40),(-215*ez(q/1.1),70))),t,ez(q/.5));char(c,350,1800,1.4,BOY,dict(mouth='wave',brow=-1.3,browup=1,sweat=1,look=(.9 if q>.7 else -.3,-.5),noblink=1),t);tag(c,'¿HIJO MÍO?',285,800,t-cue('kids','uno')+.1,0xEAF4FA,INK,66,-3)
def S_rule(c,t):
    a=cue('rule','Si');b=cue('rule','Pero')-.05;d=cue('rule','detrás')-.08
    if t<d:
        def A():
            grad(c,[0x06301B,0x1E8A4D,0x0B3A22],None,1200);waves(c,300,900,t,4,60,0xFFFFFF,260);G_(c,850,1090,.42,dict(mouth='talk'),t);char(c,300,1420,1.35,BOY,dict(mouth='flat',browup=1,look=(.8,0)),t)
        def B():
            grad(c,[0x3A0812,0x3A0812,0xA01830]);char(c,300,1990,1.35,BOY,dict(mouth='wave',brow=-1.2,browup=1,look=(-.8,0),sweat=1),t);waves(c,900,1560,t,3,16,0xFFD0D0,110)
        grad(c,[0x120A18,0x120A18]);panel(c,0,1130,A);text(c,'?',540,1640,380,0x3A2A44)
        if t>b-.1:c.save();c.translate((1-pop((t-b+.1)/.3))*W*1.35,0);panel(c,1130,H,B);c.restore()
        c.drawLine(-20,1150,W+20,1110,line(INK,44));c.drawLine(-20,1150,W+20,1110,line(0xF2EA1E,16));tag(c,'SE OYE CERCA',540,620,t-a,0x2BA85A,0xFFFFFF,80,-2,'v');tag(c,'SE OYE LEJOS',540,1270,t-b-.15,0xD8263C,0xFFFFFF,80,2,'x')
        if t<a:tag(c,'LA REGLA',540,900,t-.05,0xF2EA1E,INK,130,-4)
    else:
        q=t-d;shake(c,t,14*cl(1-q/.6));grad(c,[0x12040A,0x7A1226,0x12040A]);rays(c,540,1000,t*3,0xFFB0B0,.12);G_(c,540,2000,2.45,dict(mouth='o',brow=1.1,look=(0,.9),eyes=1.15,veila=.2,armL=((-70,60),(-190,40)),armR=((70,60),(190,40))),t);char(c,540,2130,1.75,BOY,dict(mouth='wave',brow=-1.5,browup=1.2,eyes=1.15,noblink=1,sweat=1,look=(math.sin(t*9)*.6,-.7)),t);tag(c,'¡DETRÁS DE TI!',540,1150,q,0xD8263C,0xFFFFFF,100,-4)
def S_codex(c,t):
    h=cue('codex','habla')-.1;g=cue('codex','Hijitos')-.35;s=cue('codex','Era')-.1;z=cue('codex','Algunos')-.1
    if t<h:
        zoom(c,1+.02*t);void(c,t,0x120A06,0x5B3416);book(c,540,1170,1.1,ez((t-.2)/.7),lambda:codexart(t,c));tag(c,'CÓDICE FLORENTINO',540,680,t-cue('codex','Códice'),0xF2B632,INK,74,-3);tag(c,'SIGLO XVI',540,1610,t-cue('codex','siglo'),0xB5322F,0xFFFFFF,92,3)
    elif t<g:
        q=t-h;zoom(c,1+.025*q,540,1000);temple(c,t);G_(c,lerp(900,540,ez(q/2.4)),1660,1.15,dict(mouth='wave',look=(-.5,0)),t);fog(c,t,1560,.25);tag(c,'ANTES DE LOS ESPAÑOLES',540,600,t-cue('codex','antes'),0xD8263C,0xFFFFFF,56,-3)
    elif t<s:
        q=t-g;shake(c,t,5);zoom(c,1.1+.03*q);temple(c,t);waves(c,540,1150,t*1.3,5,120,0xFFE0B0,600);G_(c,540,1920,1.8,dict(mouth='talk',brow=-1.4,browup=1,look=(0,-.6),armL=((-90,-10),(-150,-140)),armR=((90,-10),(150,-140))),t);tag(c,'«HIJITOS MÍOS...»',540,1610,t-cue('codex','Hijitos'),0xF2EA1E,INK,88,-3)
    elif t<z:
        q=t-s;shake(c,t,4+3*q);zoom(c,1+.04*q,540,1000);temple(c,t);c.drawRect(skia.Rect.MakeXYWH(-W,0,W*3,H),fill(0xA01810,.22+.1*math.sin(t*6)))
        r=random.Random(6)
        for i in range(40):y=1700-((t*170*(.6+r.random())+r.random()*1300)%1300);c.drawCircle(r.random()*1080+math.sin(t*2+i)*30,y,3+r.random()*6,fill(0xFFB24A,.8))
        text(c,'6',540,1300,560*max(.01,pop((t-cue('codex','sexto'))/.3)),0xF2EA1E,30);tag(c,'SEXTO PRESAGIO',540,1540,t-cue('codex','presagio'),0xD8263C,0xFFFFFF,90,-3)
    else:
        q=t-z;zoom(c,1+.03*q);grad(c,[0x0A1A14,0x1E6A50,0x0A1A14]);circ(c,540,1010,410,0xE8D2A0,0);rays(c,540,1010,t,0xF2B632,.12)
        P=[(540+math.sin(i*.55+t*2)*(150-i*1.2)+0,1330+i*13) for i in range(38)]
        for w,f in((120,INK),(100,0x2FA36B)):c.drawPath(poly(P,False),line(f,w))
        for i in range(2,37,3):c.drawCircle(P[i][0],P[i][1],16,fill(0xF2C94C))
        c.save();c.clipRect(skia.Rect.MakeXYWH(-200,0,1500,1400));char(c,540,1760,1.6,dict(GHOST,ghost=0,gown=0x2FA36B,veil=0,skin=0xB9764A,scl=0xFFFFFF,iris=0x2FA36B,tearc=0x7CC4FF,lidc=0x9A5F3B,flower=0xD8263C),dict(brow=.6,mouth='flat',look=(math.sin(t*2)*.4,0),armL=((-90,20),(-160,-90)),armR=((90,20),(160,-90))),t);c.restore()
        tag(c,'CIHUACÓATL',540,1540,t-cue('codex','Cihuacóatl'),0xF2EA1E,INK,108,-3);tag(c,'LA MUJER SERPIENTE',540,1690,t-cue('codex','mujer',-1),0x2A2433,0xFFFFFF,62,2)
def S_you(c,t):
    e=cue('you','no')-.1;zoom(c,1+.022*t,540,1000)
    if t<e:
        grad(c,[0x1C2547,0x2C3867,0x1C2547]);rrect(c,190,600,700,760,10,0x0B1530,16);c.save();c.clipRect(skia.Rect.MakeXYWH(198,608,684,744));street(c,'night',820,t);rain(c,t,.4);waves(c,760,1080,t,4,10,0xEAF4FA,170);c.restore()
        c.drawLine(540,600,540,1360,line(INK,24));c.drawLine(190,960,890,960,line(INK,24));c.drawLine(540,600,540,1360,line(0xCFC4AE,10));c.drawLine(190,960,890,960,line(0xCFC4AE,10));c.drawRect(skia.Rect.MakeXYWH(190,600,700,760),line(INK,36));c.drawRect(skia.Rect.MakeXYWH(190,600,700,760),line(0xCFC4AE,18))
        for s in(-1,1):shape(c,[(540+s*600,520),(540+s*330,520),(540+s*330,900,540+s*440,1440),(540+s*600,1440)],0x7D2F45,11)
        char(c,540,1990,1.5,BOY,dict(mouth='wave',brow=-1.1,browup=1,look=(math.sin(t*2)*.9,-.2),sweat=1),t);rrect(c,-60,1700,1200,440,40,0x5F97A5,12);tag(c,'UN LLANTO MUY LEJOS',540,1745,t-cue('you','llanto'),0xF2B632,INK,64,-3)
    else:
        q=t-e;grad(c,[0x05060F,0x1B2A4E,0x05060F]);rain(c,t,.25);G_(c,650,2120,2.2,dict(mouth='flat',look=(-.3,.8),lid=.15),t,ez(q/.7),.5);char(c,330,2280,1.9,BOY,dict(mouth='wave',brow=-1.5,browup=1.2,eyes=1.15,sweat=1,noblink=1,look=(.2,.1)),t);tag(c,'NO MIRES ATRÁS',560,1225,t-cue('you','mires'),0xD8263C,0xFFFFFF,96,-3)
def S_cta(c,t):
    r=cue('cta','Y')-.1;grad(c,[0x07131F,0x1B4256,0x07131F])
    for x,y,s in STARS:c.drawCircle(x-100,y*2,s,fill(0xFFFFFF,.4+.4*abs(math.sin(t+x))))
    if t<r:
        glow(c,540,1130,620,0x4FC3E0,.4);circ(c,540,1130,390,0x2F7FB5,13);c.save();c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeXYWH(150,740,780,780)),skia.ClipOp.kIntersect,True)
        L=[[(0,820),(150,790),(260,860),(190,960),(120,1010),(150,1060),(90,1040),(20,930)],[(150,1070),(260,1090),(300,1170),(230,1300),(190,1430),(150,1300),(120,1160)],[(480,830),(600,800),(640,880),(560,930),(470,920)],[(480,960),(620,960),(700,1080),(620,1200),(590,1330),(530,1220),(510,1110),(450,1060)],[(650,800),(900,780),(1000,880),(930,1010),(850,1110),(780,1000),(690,980)],[(890,1230),(1010,1210),(1040,1310),(920,1340)]]
        o=-(t*110)%1150
        for dx in(o-1150,o,o+1150):
            c.save();c.translate(dx,0)
            for I in L:c.drawPath(poly(I),fill(0x6FBF73));c.drawPath(poly(I),line(INK,8))
            c.restore()
        c.drawCircle(700,1200,480,line(0x000000,190,.13));c.restore();c.drawCircle(540,1130,390,line(INK,13))
        for i,(x,y) in enumerate([(390,960),(640,1010),(500,1270),(740,1220),(330,1180)]):
            k=pop((t-.2-i*.16)/.25)
            if k>0:c.save();c.translate(x,y-18*abs(math.sin(t*3+i)));c.scale(k,k);shape(c,[(0,0),(-46,-56,-40,-90),(0,-150,40,-90),(46,-56,0,0)],[0xD8263C,0xF2B632,0xF2EA1E,0x2BA85A,0xF08FB0][i],9);text(c,'?',0,-72,58,0xFFFFFF,10);c.restore()
        tag(c,'¿LA ESCUCHAN AHÍ?',540,660,t-.15,0xF2EA1E,INK,74,-3);tag(c,'COMENTA TU PAÍS',540,1625,t-cue('cta','Escríbelo')+.1,0x2BA85A,0xFFFFFF,70,2)
    else:
        zoom(c,1.03,540,900);grad(c,[0x04101F,0x1C5470,0x04101F]);waves(c,540,1110,t,5,160);G_(c,540,2300,2.35,dict(mouth='flat',look=(0,-.2)),0);rain(c,t,.28)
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
