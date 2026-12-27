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
def S_hook(c,t):
    e=cue('hook','Al')
    if t<e:
        zoom(c,1+.07*t/3,540,900);grad(c,[0x1A0710,0x6E1326,0x1A0710],[0,.55,1]);rays(c,540,1050,t,0xFF3B4E,.13)
        k=cue('hook','bonita')
        char(c,540,2230,2.5,WOMAN,dict(mask=1,lid=.28 if t<k else 0,look=(math.sin(t*1.4)*.8 if t<k else 0,.1),tilt=lerp(0,9,ez((t-.4)/1.8)),browup=.5,noblink=1),t)
        rain(c,t,.25,0xFFB0B8)
        tag(c,'¡NO RESPONDAS!',540,1560,t-cue('hook','no')+.05,0xD8263C,0xFFFFFF,92,-4)
        if t<k:tag(c,'¿SOY BONITA?',540,1560,1,0xF2B632,INK,92,-4)
    else:
        q=t-e;void(c,q);street(c,'night',500,t);fog(c,t)
        char(c,400,1660,1.45,KID,dict(walk=t*2.6,look=(.8,-.1),mouth='o',brow=-1,sweat=1,browup=1),t);tag(c,'CÓMO ESCAPAR',540,640,q-.15,0x2BA85A,0xFFFFFF,80,-3);tag(c,'AL FINAL',540,800,q-.4,0xF2B632,INK,64,2)
def S_street(c,t):
    zoom(c,1.02+.012*t);street(c,'dusk',120+t*95,t)
    char(c,540,1650,1.36,KID,dict(walk=t*1.35,look=(.5+.4*math.sin(t),0),mouth='smile' if t<cue('street','noche')-1 else 'flat',browup=.4,brow=-.3 if t>3 else 0),t)
    n=ez((t-cue('street','ya'))/1.6);c.drawRect(skia.Rect.MakeXYWH(-W,-100,W*3,H*2),fill(0x0A1230,.5*n))
    tag(c,'JAPÓN',540,620,t-.05,0xD8263C,0xFFFFFF,110,-3)
    tag(c,'1979',540,785,t-cue('street','1979'),0xF2B632,INK,84,3)
def S_far(c,t):
    e=cue('far','con')
    if t<e:
        zoom(c,1+.09*t,620,1250);street(c,'night',700,t);lamp(c,690,1400,t)
        char(c,690,1400,.62,WOMAN,dict(mask=1,lid=.3,noblink=1),0);fog(c,t,1330,.2)
        char(c,300,1790,1.35,KID,dict(back=1,walk=t*.8 if t<1.2 else None),t)
    else:
        q=t-e;pan=ez(q/3.2);grad(c,[0x0A0F24,0x1E2F55,0x0A0F24]);c.translate(0,lerp(-820,170,pan));glow(c,540,900,700,0xFFE9A0,.28);rain(c,t,.2)
        char(c,540,1980,2.1,WOMAN,dict(mask=1,lid=.3,look=(0,.2),noblink=1),t)
        c.translate(0,-lerp(-820,170,pan))
        tag(c,'ABRIGO ROJO',300,1560,q-.15,0xD8263C,0xFFFFFF,58,-4);tag(c,'PELO NEGRO',760,1430,t-cue('far','pelo'),0x2A2433,0xFFFFFF,58,4)
        tag(c,'¿QUÉ ESCONDE?',540,640,t-cue('far','cubierta')+.3,0xF2B632,INK,76,-2)
def two(c,t,wx,lean,kp,wp,z=1):
    zoom(c,z,560,1200);street(c,'night',430,t);fog(c,t,1480,.14)
    char(c,wx,1690,1.38,WOMAN,dict(dict(mask=1,lid=.25,look=(-.8,.6),lean=lean,tilt=lean*.7),**wp),t);char(c,300,1700,1.3,KID,dict(dict(look=(.8,-.7),browup=1,brow=-1,mouth='o'),**kp),t)
def S_ask(c,t):
    k=ez(t/1.1);b=cue('ask','inclina');q=cue('ask','Soy');c.save()
    two(c,t,lerp(1180,770,k),-12*ez((t-b)/.7),{},dict(walk=t*1.5 if t<1.1 else None),1+.05*ez((t-q)/.5));c.restore()
    if t>q-.05:bubble(c,'¿SOY BONITA?',640,745,t-q+.05,84,1)
def S_yes(c,t):
    zoom(c,1+.05*t);grad(c,[0x0B1530,0x27507A,0x0B1530]);rain(c,t,.25);sh=math.sin(t*50)*4
    c.translate(sh,0);char(c,540,1960,2.7,KID,dict(look=(.2,-.7),brow=-1.3,browup=1.2,mouth='wave' if t<cue('yes','sí')-.05 else 'talk',sweat=1,eyes=1.12,noblink=1,armL=((-10,60),(50,20)),armR=((10,60),(-50,20)),armfront=(0,1)),t);c.translate(-sh,0)
    o=skia.Paint(Color=col(0,.42));c.drawPath(poly([(760,2000),(700,900),(1000,520,1200,600),(1200,2000)]),o)
    bubble(c,'S-sí...',330,800,t-cue('yes','sí')+.1,96,1)
def S_reveal(c,t):
    m=cue('reveal','baja');b=cue('reveal','boca');n=cue('reveal','ahora')-.25;k=ez((t-m)/.75);r=pop((t-b+.05)/.35)
    shake(c,t,9*cl(1-(t-b)/.7) if t>b else 0);zoom(c,1.0+.05*t/2+(.13*r if t>b else 0),540,1100)
    if t<b-.05:grad(c,[0x0A0F24,0x233A66,0x0A0F24])
    else:grad(c,[0x24040B,0xB01A30,0x24040B]);rays(c,540,1080,t*3,0xFFD0A0,.15)
    p=dict(noblink=1,look=(0,0),lid=.3 if t<b else 0,eyes=1 if t<b else 1.12,brow=0 if t<b else .8,mouth='slit' if t>b-.05 else 'none',open=.25 if t<n else .35+.65*abs(math.sin((t-n)*9)) if t<n+.7 else .7,tilt=10*ez((t-n)/.3))
    p.update(mask=1,maskdy=0 if t<m else 0) if t<b-.05 else None
    if t<b-.05:p['maskdy']=k*.22
    hx=lerp(170,64,ez((t-m+.5)/.5));p['armR']=((90,130),(-40+0*hx,lerp(150,-60+k*28,ez((t-m+.6)/.5))));p['armfront']=(1,)
    if t>b:p['armR']=None;p['armfront']=None
    char(c,540,2330,2.75,WOMAN,p,t)
    if b-.05<t<b+.12:c.drawRect(skia.Rect.MakeXYWH(-W,-H,W*3,H*3),fill(0xFFFFFF,1-(t-b+.05)/.17))
    tag(c,'¿Y AHORA?',540,1560,t-n,0xF2EA1E,INK,120,-4)
def panel(c,y0,y1,fn):
    c.save();c.clipRect(skia.Rect.MakeLTRB(-40,y0,W+40,y1));fn();c.restore()
def S_rules(c,t):
    s=cue('rules','Si',1);on2=pop((t-s+.1)/.3)
    def A():
        grad(c,[0x5A0C1B,0xA81E33,0x3A0812],None,1200);c.save();c.translate(0,0);char(c,330,1390,1.42,KID,dict(brow=-1.2,browup=1,mouth='sad',look=(.8,-.4),sweat=1),t);char(c,790,1460,1.18,WOMAN,dict(mouth='slit',open=.5,brow=1.2,look=(-.8,.2),noblink=1),t);c.restore()
        if t>cue('rules','mata'):c.drawRect(skia.Rect.MakeXYWH(-40,0,1200,1300),fill(0x000000,.55*ez((t-cue('rules','mata'))/.25)))
    def B():
        c.save();c.translate((1-on2)*W*1.35,0);grad(c,[0x10263F,0x10263F,0x2A6079],None);rain(c,t,.25)
        char(c,540,2120,1.95,KID,dict(mask=1,brow=-1.2,browup=1,look=(math.sin(t*3)*.5,-.2)),t);c.restore()
    grad(c,[0x120A18,0x120A18]);text(c,'?',540,1640,380,0x3A2A44);panel(c,0,1130,A);panel(c,1130,H,B)
    c.drawLine(-20,1150,W+20,1110,line(INK,44));c.drawLine(-20,1150,W+20,1110,line(0xF2EA1E,16))
    tag(c,'SI DICES NO',540,620,t-.1,0xD8263C,0xFFFFFF,80,-2,'x');tag(c,'SI DICES SÍ',540,1270,t-s,0xD8263C,0xFFFFFF,80,2,'x')
def S_run(c,t):
    b=cue('run','delante');d=cue('run','Dicen');sp=t*620
    if t<d-.08:
        zoom(c,1.04);street(c,'night',(sp)%1100 if t<b else (b*620)%1100,t)
        if t<b:
            for i in range(9):
                y=600+i*120;x=(1-((t*2.4+i*.37)%1))*1500-200;c.drawLine(x,y,x+230,y,line(0xFFFFFF,6,.5))
        char(c,350 if t<b else 330,1690,1.4,KID,dict(walk=t*3.2 if t<b else None,lean=9 if t<b else -8,look=(-.8,0) if t<b-.4 else (.9,-.4),mouth='o',brow=-1.3,browup=1,sweat=1,eyes=1.1),t)
        k=pop((t-b+.08)/.2)
        if k>0:char(c,lerp(1400,800,k),1700,1.4,WOMAN,dict(mouth='slit',open=.6,look=(-.7,.4),brow=.8,noblink=1,armL=((-80,40),(-190,-10))),t);tag(c,'¡DELANTE DE TI!',540,700,t-b,0xD8263C,0xFFFFFF,82,-3)
    else:
        q=t-d;street(c,'night',(sp*2)%1100,t);c.drawRect(skia.Rect.MakeXYWH(-W,0,W*3,H),fill(0x0A1230,.35))
        for i in range(16):
            y=560+i*75;x=(1-((t*3.4+i*.37)%1))*1600-300;c.drawLine(x,y,x+330,y,line(0xFFFFFF,7,.45))
        for i in(3,2,1):
            c.saveLayerAlpha(skia.Rect.MakeWH(W,H),40+20*(3-i));char(c,540-i*110,1690,1.42,WOMAN,dict(walk=t*4-i*.08,lean=16,noblink=1),t);c.restore()
        char(c,560,1690,1.42,WOMAN,dict(walk=t*4,lean=16,mouth='slit',open=.6,look=(.6,0),brow=1,noblink=1),t)
        tag(c,'100 METROS',540,650,t-cue('run','cien'),0xF2B632,INK,88,-3);tag(c,'%.1f s'%min(6,max(0,(t-cue('run','cien'))*4)),230,850,t-cue('run','cien')-.15,0x2A2433,0xFFFFFF,84,2)
def S_name(c,t):
    zoom(c,1+.03*t,540,1000);grad(c,[0x12060C,0x8E1526,0x12060C]);circ(c,540,1010,430,0xE8E2D2,0);rays(c,540,1010,t,0xFF5A6A,.10)
    char(c,540,1880,1.75,WOMAN,dict(mouth='slit',open=.5+.1*math.sin(t*3),brow=.9,look=(0,0),noblink=1,tilt=math.sin(t*1.2)*5),t)
    k=ez(t/.3);c.save();c.translate((1-k)*-1300,0);c.drawPath(poly([(-30,1450),(1110,1395),(1110,1775),(-30,1830)]),fill(0x1D1826));
    for a,b in((1450,1395),(1830,1775)):c.drawLine(-30,a,1110,b,line(0xF2EA1E,16))
    c.save();c.rotate(-2.76,540,1610);text(c,'KUCHISAKE-ONNA',540,1610,96,0xF2EA1E,16,'Montserrat')
    if t>cue('name','la')-.1:text(c,'la mujer de la boca cortada',540,1705,58,0xFFFFFF,12)
    c.restore();c.restore()
    for i,ch in enumerate('口裂け女'):text(c,ch,130,690+i*150,130*max(.01,pop((t-.3-i*.1)/.25)),0xFFFFFF,16,'JP')
def room(c,t,dark=0):
    grad(c,[0x5B3A2A,0xC98E55,0xE7BE86],[0,.45,1]);
    for i in range(4):
        x=-20+i*285;rrect(c,x,560,275,830,4,0xFBEFD2,10)
        for k in range(1,3):c.drawLine(x+k*92,560,x+k*92,1240,line(0x6B3F27,8))
        for k in range(1,5):c.drawLine(x,560+k*138,x+275,560+k*138,line(0x6B3F27,8))
        c.drawRect(skia.Rect.MakeXYWH(x,1250,275,140),fill(0xB57A45))
    glow(c,540,900,520,0xFFE0A0,.5);c.drawRect(skia.Rect.MakeXYWH(-200,1390,W+400,600),fill(0xA9B86A));c.drawLine(-200,1390,W+200,1390,line(INK,12))
    for x in(100,540,980):c.drawLine(540+(x-540)*.9,1394,540+(x-540)*2.1,1990,line(0x4E5A2E,14))
    c.drawLine(-200,1600,W+200,1600,line(0x4E5A2E,10))
    if dark:c.drawRect(skia.Rect.MakeXYWH(-200,0,W+400,H),fill(0x180810,dark))
def S_samurai(c,t):
    i=cue('samurai','Él');k=cue('samurai','cortó');d=cue('samurai','Quién')
    if t<i-.05:
        zoom(c,1+.03*t);room(c,t);char(c,740,1720,1.4,SAM,dict(mouth='smile',look=(-.5,0)),t);char(c,370,1720,1.33,KIMW,dict(mouth='smile',look=(.6,-.2),armR=((40,90),(10,130)),armL=((-40,90),(-6,130)),armfront=(0,1)),t)
        tag(c,'UNA VERSIÓN CUENTA...',540,650,t-.1,0xF2EFE6,INK,60,-2);tag(c,'SAMURÁI',760,1610,t-cue('samurai','samurái')+.1,0x2F4D73,0xFFFFFF,62,-3)
    elif t<k-.05:
        zoom(c,1.06+.04*(t-i));room(c,t,.45);char(c,760,1720,1.42,SAM,dict(mouth='sad',brow=1.6,look=(-.8,0),armL=((-90,30),(-210,-10))),t);char(c,310,1720,1.33,KIMW,dict(mouth='sad',brow=-1.3,look=(.8,-.2),browup=1),t);tag(c,'¿INFIEL?',540,690,t-cue('samurai','infiel')+.05,0xD8263C,0xFFFFFF,92,-4)
    elif t<k+.55:
        q=t-k+.05;grad(c,[0x0D0508,0x0D0508] if q>.09 else [0xFFFFFF,0xFFFFFF]);w=70*cl(1-q/.6)
        c.drawPath(poly([(-50,1480),(540+w,1040+w),(1130,560),(540-w,1040-w)]),fill(0xF6F1FF));c.drawPath(poly([(-50,1500),(540,1075),(1130,575)],False),line(0xD8263C,10))
    else:
        q=t-k-.55;zoom(c,1+.03*q);grad(c,[0x14060C,0x6A1022,0x14060C]);circ(c,540,1000,400,0xC72A3E,0)
        r=random.Random(5)
        for j in range(22):
            y=(r.random()*H+q*190+0)%H;x=r.random()*W+math.sin(q*2+j)*40;c.save();c.translate(x,y);c.rotate(q*90+j*40);c.drawOval(skia.Rect.MakeXYWH(-13,-7,26,14),fill(0xFFB9C8));c.restore()
        char(c,540,1790,1.62,KIMW,dict(back=1,tilt=-6),t);
        if t>d-.1:bubble(c,'¿Quién te va a',540,640,t-d+.1,66,-1,0x1D1826,0xFFFFFF) if 0 else (tag(c,'¿BONITA... AHORA?',540,690,t-cue('samurai','bonita')+.1,0xD8263C,0xFFFFFF,78,-3))
JP=[ # simplified islands
 [(880,560),(905,640),(990,690),(960,740),(880,745),(830,800),(800,770),(815,700),(850,650)],
 [(815,825),(860,850),(850,930),(835,1020),(800,1110),(790,1190),(740,1215),(690,1225),(640,1260),(610,1320),(575,1265),(500,1265),(400,1290),(330,1320),(320,1275),(400,1225),(500,1200),(570,1190),(620,1130),(650,1085),(660,1130),(720,1085),(770,1000),(790,900)],
 [(400,1325),(480,1300),(520,1320),(480,1370),(420,1400),(395,1365)],
 [(235,1320),(310,1325),(355,1370),(330,1450),(290,1520),(250,1490),(255,1420),(215,1380)]]
def S_map(c,t):
    r=cue('map','rumor')-.25;g=cue('map','Gifu');s=cue('map','unos')
    if t<r-.08:
        zoom(c,1+.05*t);void(c,t,0x1A0A12,0x5B1830)
        c.save();c.translate(540,1130);c.rotate(-4+math.sin(t)*1);k=pop((t-.05)/.35);c.scale(k,k)
        rrect(c,-400,-400,800,860,10,0xEDE3CB,11);rrect(c,-360,-365,720,120,4,0x1D1826,0);text(c,'NOTICIAS 1979',0,-280,76,0xEDE3CB)
        rrect(c,-360,-215,400,390,4,0x8E8A86,7);c.save();c.clipRect(skia.Rect.MakeXYWH(-360,-215,400,390));char(c,-160,480,1.25,dict(WOMAN,coat=0x55525A,sleeve=0x55525A,skin=0xD8D5D0,iris=INK,lapel=0x444),dict(mask=1,lid=.25,noblink=1),t);c.restore()
        for i in range(8):rrect(c,70,-205+i*50,290-(i%3)*50,20,4,0x9B927F,0)
        for i in range(4):rrect(c,-360,210+i*50,720-(i%2)*160,20,4,0x9B927F,0)
        c.restore();tag(c,'EL MIEDO FUE REAL',540,650,t-cue('map','miedo'),0xD8263C,0xFFFFFF,80,-3)
    else:
        zoom(c,1+.012*(t-r),600,1050);grad(c,[0x0E2A44,0x1F5B78,0x0E2A44])
        for i in range(12):c.drawPath(poly([(0,560+i*105),(270,540+i*105,540,560+i*105),(810,580+i*105,1080,560+i*105)],False),line(0x6FB4CC,4,.2))
        gx,gy=650,1175
        rr=ez((t-s)/2.6)*900
        for I in JP:
            c.save();c.translate(0,0);p=poly(I);c.drawPath(p,line(INK,26));c.drawPath(p,fill(0xE9DDB8));c.clipPath(p,skia.ClipOp.kIntersect,True)
            if rr>0:c.drawCircle(gx,gy,rr,fill(0xD8263C,.95));c.drawCircle(gx,gy,rr,line(0xFF9AA5,10))
            c.restore();c.drawPath(p,line(INK,9))
        if t>g-.1:
            k=pop((t-g+.1)/.3)
            for i in range(3):
                q=(t*.8+i/3)%1;c.drawCircle(gx,gy,20+q*120,line(0xFFFFFF,6,1-q))
            c.save();c.translate(gx,gy-(1-k)*200);shape(c,[(0,0),(-50,-60,-42,-95),(0,-160,42,-95),(50,-60,0,0)],0xF2B632,9);circ(c,0,-95,18,0xFFFFFF,7);c.restore()
            tag(c,'GIFU',420,1050,t-g,0xF2B632,INK,66,-3);tag(c,'FINALES DE 1978',400,660,t-cue('map','finales'),0x2A2433,0xFFFFFF,60,-2)
        tag(c,'EN 6 MESES',330,790,t-s,0xD8263C,0xFFFFFF,76,-3)
        tag(c,'¡TODO JAPÓN!',600,1640,t-cue('map','todo'),0xF2EA1E,INK,96,-3)
def torch(ang):
    def f(c,x,y):
        c.save();c.translate(x,y);c.rotate(ang);c.drawPath(poly([(50,-20),(800,-190),(800,190),(50,20)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(50,0),(800,0)],[col(0xFFF1B0,.6),col(0xFFF1B0,0)])));rrect(c,-24,-16,76,32,8,0x33384A,7);rrect(c,44,-24,24,48,5,0xFFE68A,7);c.restore()
    return f
def S_patrol(c,t):
    n=cue('patrol','niños')-.15;f=cue('patrol','Pero')-.1
    if t<n:
        zoom(c,1.03);street(c,'night',100+t*60,t);w=t*1.2
        char(c,330,1690,1.4,DAD,dict(walk=w,brow=1,look=(-.8,0),armL=((-40,70),(-120,50)),itemL=torch(176+9*math.sin(t*2))),t)
        char(c,700,1700,1.36,TEACH,dict(walk=w+.3,brow=.5,look=(.8,0),mouth='o',armR=((40,70),(130,40)),itemR=torch(-6-8*math.sin(t*1.7))),t)
        tag(c,'PATRULLAS',540,620,t-cue('patrol','patrullando'),0xF2B632,INK,88,-3)
    elif t<f:
        q=t-n;zoom(c,1.02);street(c,'dusk',300+q*70,t);w=t*1.5
        a=[dict(KID,skin=0xE8B78E,shirt=0xD9534F,bag=0x2B3E63,seed=2),KID,dict(KID,hair='bun',cap=0xF7C933,shirt=0xF08FB0,bag=0xC23B4E,seed=3.1,lash=1),dict(KID,shirt=0x57A667,skin=0xF5D3B3,bag=0x33384A,seed=.9)]
        for i,s in enumerate(a):char(c,180+i*235,1640+(i%2)*55,1.12,s,dict(walk=w+i*.23,look=(.6 if i%2 else -.6,0),mouth=['flat','wave','o','flat'][i],brow=-.7),t)
        tag(c,'TODOS EN GRUPO',540,720,q-.35,0x2BA85A,0xFFFFFF,80,-2)
    else:
        q=t-f;zoom(c,1+.05*q,690,1200);street(c,'night',700,t);lamp(c,690,1500,t)
        a=1-ez((q-.5)/.9)
        if a>0:c.saveLayerAlpha(skia.Rect.MakeXYWH(-50,0,1200,H),int(255*a));char(c,690,1500,.95,WOMAN,dict(mask=1,lid=.3,noblink=1),t);c.restore()
        fog(c,t,1430,.25);tag(c,'NUNCA LA ENCONTRARON',540,700,t-cue('patrol','nunca'),0xD8263C,0xFFFFFF,58,-3)
        if q>1.3:text(c,'?',690,1330,240*pop((q-1.3)/.3),0xF2EA1E,24)
def candy(c,x,y,r,h,a=0):
    c.save();c.translate(x,y);c.rotate(a)
    for s in(-1,1):shape(c,[(s*r*.8,0),(s*r*1.9,-r*.7),(s*r*1.7,0),(s*r*1.9,r*.7)],h,6)
    circ(c,0,0,r,h,7);c.drawCircle(-r*.3,-r*.35,r*.2,fill(0xFFFFFF,.8));c.restore()
def S_escape(c,t):
    n=cue('escape','No');m=cue('escape','más')-.1;d=cue('escape','Mientras')-.12;k=cue('escape','Otro')-.1;L=cue('escape','Lánzale')-.1
    if t<m:
        zoom(c,1+.02*t);void(c,t);char(c,540,1700,1.3,KID,dict(look=(math.sin(t*2)*.9,-.6),mouth='flat',browup=1,armR=((60,50),(6,-20)) ,armfront=(1,)),t)
        tag(c,'CÓMO ESCAPAR',540,650,t-.05,0x2BA85A,0xFFFFFF,88,-3)
        for x,s,w in((260,'SÍ','sí'),(820,'NO','ni')):
            q=pop((t-cue('escape',w)+.1)/.28)
            if q>0:c.save();c.translate(x+(-30 if x<500 else 30),960);c.scale(q,q);c.rotate(-5 if x<500 else 5);rrect(c,-150,-120,300,240,28,0x3D5566,12);text(c,s,0,42,130,0xFFFFFF,14);mark(c,110,-105,56,'x');c.restore()
    elif t<d:
        q=t-m;grad(c,[0x06301B,0x1E8A4D,0x06301B]);rays(c,540,1200,t*2,0xF2EA1E,.13);char(c,540,1760,1.75,KID,dict(mouth='talk',brow=.5,look=(.2,-.3),armL=((-80,30),(-120,-70)),armR=((80,30),(120,-70))),t)
        tag(c,'MÁS O MENOS',540,820,q,0x2BA85A,0xFFFFFF,96,-3,'v')
    elif t<k:
        q=t-d;h=cue('escape','segundos')-.1
        zoom(c,1.03);street(c,'night',300,t);x=340 if t<h else 340-(t-h)*330
        char(c,770,1700,1.4,WOMAN,dict(mouth='slit',open=.15,look=(math.sin(t*6)*.8,-.5),brow=-1,browup=1,tilt=math.sin(t*3)*9,armR=((60,60),(-6,-40)),armfront=(1,)),t)
        for i in range(3):
            y=(t*.5+i/3)%1;text(c,'?',620+i*150,1010-y*170,120,[0xF2EA1E,0xFFFFFF,0xF2B632][i],18,a=1-y)
        if t<h:char(c,x,1700,1.35,KID,dict(look=(.8,-.6),mouth='smile',browup=.5),t)
        else:char(c,x,1700,1.35,KID,dict(flip=-1,walk=t*3.2,lean=10,look=(.7,0),mouth='grin',browup=1),t)
        tag(c,'¡CORRE!',400,760,t-cue('escape','huir')+.1,0xF2EA1E,INK,110,-4)
    else:
        zoom(c,1.03);street(c,'night',300,t)
        if t<L:
            void(c,t);char(c,540,1700,1.65,KID,dict(mouth='grin',brow=.6,look=(0,-.1),armL=((-70,60),(-120,-20)),itemL=lambda c,x,y:candy(c,x-10,y-55,34,0xF2A03A,-20),armR=((70,60),(120,-20)),itemR=lambda c,x,y:candy(c,x+10,y-55,34,0xD8263C,20)),t);tag(c,'¿OTRO TRUCO?',540,760,t-k,0xF2B632,INK,88,-3)
        else:
            q=t-L;g=cue('escape','corre')-L
            char(c,780,1700,1.4,WOMAN,dict(mouth='slit',open=.2,look=(-.6,1),lean=-14*ez((q-.6)/.5),tilt=-20*ez((q-.6)/.5),lid=.2,armL=((-50,100),(-90,200))),t)
            r=random.Random(8)
            for i in range(9):
                ox,oy=390,1330;tx,ty=560+r.random()*330,1705+r.random()*70;u=cl((q-.12-i*.05)/.55);candy(c,lerp(ox,tx,u),lerp(oy,ty,u)-math.sin(u*math.pi)*330,26,[0xF2A03A,0xF2B632,0xD8263C][i%3],u*360+i*30) if u>0 else None
            if q<g:char(c,300,1700,1.35,KID,dict(mouth='grin',look=(.8,0),armR=((60,-10),(110,-60 if q<.4 else 40))),t)
            else:char(c,300-(q-g)*330,1700,1.35,KID,dict(flip=-1,walk=t*3.4,lean=10,look=(.6,0),mouth='grin'),t)
            tag(c,'CARAMELOS',390,690,t-cue('escape','caramelos')+.1,0xF2A03A,INK,92,-3)
def S_you(c,t):
    e=cue('you','hace');zoom(c,1+.022*t,540,1000)
    if t<e:
        grad(c,[0x1C2547,0x2C3867,0x1C2547]);rrect(c,190,600,700,760,10,0x0B1530,16)
        c.save();c.clipRect(skia.Rect.MakeXYWH(198,608,684,744));street(c,'night',820,t);rain(c,t,.4);k=ez((t-.7)/1.6);char(c,lerp(1100,540,k),1880,1.75,WOMAN,dict(mask=1,lid=.2,look=(0,0),noblink=1,walk=t*.7 if k<1 else None),t);c.restore()
        c.drawLine(540,600,540,1360,line(INK,24));c.drawLine(190,960,890,960,line(INK,24));c.drawLine(540,600,540,1360,line(0xCFC4AE,10));c.drawLine(190,960,890,960,line(0xCFC4AE,10));c.drawRect(skia.Rect.MakeXYWH(190,600,700,760),line(INK,36));c.drawRect(skia.Rect.MakeXYWH(190,600,700,760),line(0xCFC4AE,18))
        for s in(-1,1):shape(c,[(540+s*600,520),(540+s*330,520),(540+s*330,900,540+s*440,1440),(540+s*600,1440)],0x7D2F45,11)
        rrect(c,-60,1520,1200,480,40,0x4E7F8C,12);rrect(c,300,1440,480,150,60,0xF2EFE6,11)
        c.save();c.translate(540,1450);circ(c,0,0,140,0xD9A878,10);shape(c,[(-146,20),(-160,-160,0,-156),(160,-160,146,20),(0,60,-146,20)],0x2A1C1F,10);c.restore();rrect(c,-60,1560,1200,440,40,0x5F97A5,12)
        tag(c,'ESTA NOCHE',540,1660,t-cue('you','esta'),0xF2B632,INK,80,-3)
    else:
        q=t-e;grad(c,[0x05060F,0x1B2A4E,0x05060F]);rain(c,t,.25);zoom(c,1+.12*ez(q/2.5),540,1080)
        char(c,540,2560,3.1,WOMAN,dict(mask=1,lid=.12,look=(0,0),noblink=1,tilt=6*math.sin(t*.8)),t);tag(c,'PIENSA BIEN...',540,1540,t-cue('you','piensa'),0xD8263C,0xFFFFFF,96,-3)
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
        tag(c,'¿Y EN TU PAÍS?',540,660,t-.15,0xF2EA1E,INK,92,-3);tag(c,'COMENTA TU LEYENDA',540,1625,t-cue('cta','La')+.1,0x2BA85A,0xFFFFFF,70,2)
    else:
        q=t-r;grad(c,[0x1A0710,0x6E1326,0x1A0710],[0,.55,1]);rays(c,540,1050,t,0xFF3B4E,.13);char(c,540,2230,2.5,WOMAN,dict(mask=1,lid=.28,look=(0,.1),browup=.5,noblink=1),0);rain(c,t,.25,0xFFB0B8)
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
