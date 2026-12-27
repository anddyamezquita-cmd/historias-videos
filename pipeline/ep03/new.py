def prints(c,t,k,y0=1880,n=6,rot=180):
    for i in range(n):
        a=cl((t-k-i*.12)/.15)
        if a>0:q=i/(n-1);footprint(c,540+(62 if i%2 else -62)*(1-q*.72)+math.sin(i)*8,lerp(y0,1440,q**.75),lerp(1.15,.3,q),rot+(8 if i%2 else -8),a,0x0E2018)
def S_hook(c,t):
    e=cue('hook','Te')-.1;f=cue('hook','Y')-.1
    if t<e:zoom(c,1.05+.03*t,540,1650);forest(c,t);prints(c,t+1,0,1800);T(c,'¡NO LAS SIGAS!',540,1090,t-cue('hook','no')+.05,RED,1,110,-4);T(c,'¿VES ESTAS HUELLAS?',540,1090,1,ORG,0,84,-3) if t<cue('hook','no')-.05 else None
    elif t<f:q=t-e;zoom(c,1+.12*q,540,1000);forest(c,t);prints(c,9,0);ciguapa(c,540,1500,1.15,dict(look=(0,.1),noblink=1,mouth='flat',brow=.3),t);fog(c,t,1450,.3);T(c,'TE ENGAÑAN',540,1640,q-.2,RED,1,92)
    else:q=t-f;void(c,t,0x120A06,0x5B3416);book(c,540,1180,1.0,ez(q/.5),lambda:art(t,c));T(c,'CASI NADIE LO SABE',540,680,q-.2,YEL);T(c,'AL FINAL',540,1600,q-.6,RED,1,80,3)
def art(t,c):
    r=random.Random(3)
    for i in range(11):rrect(c,50,-235+i*46,300-(r.random()*70),13,4,0x7A5B3C,0,a=.75)
    rrect(c,-365,-250,310,470,6,0xDFC68F,7);c.save();c.clipRect(skia.Rect.MakeXYWH(-361,-246,302,462));ciguapa(c,-210,190,.62,dict(mouth='flat',noblink=1),0);c.restore()
def S_night(c,t):
    b=cue('night','una')-.1
    if t<b:
        k=ez(t/b);c.save();c.translate(0,lerp(-120,40,k));zoom(c,1.12);forest(c,t,t*30);c.restore();T(c,'REPÚBLICA DOMINICANA',540,650,t-.05,0x1F4FA3,1,84);T(c,'DE NOCHE',540,800,t-cue('night','noche'),ORG,0,70,2)
        c.save();c.translate(540,940);k=pop((t-.35)/.3);c.scale(max(.01,k),max(.01,k));
        for x,y,f in((-130,-82,0x1F3F94),(14,-82,RED),(-130,12,RED),(14,12,0x1F3F94)):c.drawRect(skia.Rect.MakeXYWH(x,y,116,70),fill(f))
        c.drawRect(skia.Rect.MakeXYWH(-14,-82,28,164),fill(0xFFFFFF));c.drawRect(skia.Rect.MakeXYWH(-130,-12,260,24),fill(0xFFFFFF));c.drawRect(skia.Rect.MakeXYWH(-130,-82,260,164),line(INK,10));c.restore()
    else:
        q=t-b;zoom(c,1.02+.03*q);river(c,t);bank(c);k=ez(q/2.2);ciguapa(c,lerp(1000,600,k),1790,.92,dict(look=(-.6,.3),mouth='flat',walk=q*1.3 if k<1 else None,dir=-1),t);reeds(c,t);fog(c,t,1300,.2);T(c,'MUY PEQUEÑA',540,760,t-cue('night','pequeña'),ORG)
def S_hair(c,t):
    zoom(c,1+.03*t,540,1100);grad(c,[0x071A1C,0x2A7A6A,0x071A1C]);moon(c,540,980,390);rays(c,540,980,t,0xBFF0D8,.08);fog(c,t,1500,.2);k=ez(t/1.4);ciguapa(c,540,1800,1.72,dict(look=(math.sin(t*1.6)*.6,0),lid=.12,mouth='flat',tilt=math.sin(t)*4),t)
    T(c,'OJOS NEGROS',300,1230,t-cue('hair','ojos'),DRK,1,62,-5);T(c,'EL PELO ES SU VESTIDO',540,1620,t-cue('hair','vestido')+.6,ORG,0,84)
def S_feet(c,t):
    a=cue('feet','revés')-.08;shake(c,t,8*cl(1-(t-a)/.5) if t>a else 0);grad(c,[0x071A1C,0x236355,0x071A1C]) if t<a else (grad(c,[0x2A0410,0xA01830,0x2A0410]),rays(c,540,1250,t*2,0xFFC0C0,.12))
    c.drawRect(skia.Rect.MakeXYWH(-200,1500,1500,600),fill(0x1B3B2C));c.drawLine(-200,1500,1300,1500,line(INK,12));sk=CIG['skin'];z=1+.12*pop((t-a)/.3) if t>a else 1;zoom(c,z,540,1350)
    for sg in(-1,1):
        X=540+sg*165;c.drawLine(X,640,X,1420,line(INK,170));c.drawLine(X,640,X,1420,line(sk,146))
        shape(c,[(X-88,1400),(X-104,1530,X,1546),(X+104,1530,X+88,1400),(X,1350,X-88,1400)],sk,12);c.drawArc(skia.Rect.MakeXYWH(X-52,1420,104,90),20,140,False,line(INK,8,.6))
        for k in range(5):circ(c,X+(-2+k)*36,1392-(4-abs(k-2))*10,20,mix(sk,0,.12),8)
    c.save();shape(c,[(180,560),(900,560),(930,900),(800,860),(700,930),(590,870),(480,935),(370,870),(270,920),(150,890)],0x17131F,12);c.restore()
    T(c,'¡AL REVÉS!',540,700,t-a,YEL,0,130,-4)
    if t>cue('feet','talones')-.05:T(c,'TALONES ADELANTE',540,1660,t-cue('feet','talones'),ORG,0,70,2)
    if t>cue('feet','dedos')-.05:T(c,'DEDOS ATRÁS',540,1190,t-cue('feet','dedos'),RED,1,84,-3)
def S_track(c,t):
    b=cue('track','caminas')-.1;zoom(c,1.03);
    if t<b:forest(c,t,t*150);char(c,560,1720,1.35,MONT,dict(walk=t*1.7,look=(.4,.9),mouth='flat',brow=.4,armR=((50,60),(130,40)),itemR=lambda c,x,y:(glow(c,x,y+50,190,0xFFD27A,.7),rrect(c,x-26,y+14,52,70,10,0xFFE6A0,8))),t);[footprint(c,(x*170-t*150)%1500-200,1770+(x%2)*50,.7,-90,1) for x in range(9)];T(c,'NADIE LA ATRAPA',540,700,t-cue('track','nadie'),ORG)
    else:
        q=t-b;forest(c,t,80)
        for i in range(7):footprint(c,330+i*95,1600+(i%2)*46,.62,-90,1)
        char(c,250-q*28,1700,1.05,MONT,dict(flip=-1,walk=t*1.6,look=(.8,0),mouth='flat'),t);ciguapa(c,880+q*24,1700,.8,dict(walk=t*1.7,look=(.8,0),mouth='smile',dir=1),t)
        for X,Y,d,f,s,w in((250,800,-1,RED,'DONDE ESTUVO','estuvo'),(820,950,1,GRN,'A DONDE VA','va')):
            k=pop((t-cue('track',w)+.15)/.25)
            if k>0:c.save();c.translate(X,Y+90);c.scale(d*k,k);shape(c,[(-90,-22),(30,-22),(30,-60),(110,0),(30,60),(30,22),(-90,22)],f,10);c.restore();T(c,s,X+(40 if d<0 else -30),Y-20,t-cue('track',w)+.15,f,1,54)
def S_spell(c,t):
    g=cue('spell','grito')-.1;h=cue('spell','Y')-.1;p=cue('spell','pierde')-.15
    if t<h:
        zoom(c,1+.05*t);grad(c,[0x04141A,0x1F6470,0x04141A]);
        if t>g:waves(c,540,1250,t*1.5,5,140,0xCFFFF0,640);shake(c,t,7)
        ciguapa(c,540,1950,2.0,dict(mouth='o' if t>g else 'flat',look=(0,-.3),brow=-.5),t);T(c,'NO HABLA',540,1600,t-.1 if t<g else -1,DRK,1,92);T(c,'¡GRITA!',540,1600,t-g,YEL,0,120,-4)
    elif t<p:
        q=t-h;zoom(c,1+.03*q);forest(c,t,200);ciguapa(c,800,1720,1.12,dict(look=(-.9,0),lid=.2,mouth='flat'),t);char(c,300,1720,1.35,MONT,dict(look=(.9,.1),mouth='o' if q<1.6 else 'smile',browup=.6,noblink=1,eyes=1.15,tilt=math.sin(t*2)*4),t);k=cl((q-1.2)/.5)
        for i in range(5):r=(t*90+i*34)%170;c.drawCircle(lerp(740,390,(i+.5)/5),1130,18+r*.25,line(0xB9F5DD,7,k*(1-r/170)))
        T(c,'HECHIZADO',330,740,t-cue('spell','hechizado')+.1,0x7C4FA3,1,84)
    else:
        q=t-p;forest(c,t,200);k=ez(q/2);c.saveLayerAlpha(None,int(255*(1-k*.85)));char(c,540,lerp(1700,1450,k),lerp(1.2,.6,k),MONT,dict(back=1,walk=t*1.1),t);c.restore();fog(c,t,1380,.35);fog(c,t+7,1480,.3);c.drawRect(skia.Rect.MakeXYWH(-200,0,1500,H),fill(0x02080A,.35*k));T(c,'NO REGRESA',540,760,t-cue('spell','regresa')+.15,RED,1,100)
def S_horse(c,t):
    e=cue('horse','entra')-.2;h=cue('horse','trenzas')-.25
    if t<e:zoom(c,1.03);forest(c,t,300);tree(c,470,1700,2.1,0x0F2F2E);ciguapa(c,640+30*ez(t),1720,1.05,dict(look=(-.8,0),mouth='wave',brow=-1,tilt=8),t);tree(c,420,1760,2.3,0x143D36);T(c,'¿O ES TÍMIDA?',540,700,t-cue('horse','tímida')+.2,0xF08FB0)
    elif t<h:
        q=t-e;zoom(c,1.02+.02*q);grad(c,[0x3A2418,0x8A5A34,0x5B3A22]);rrect(c,90,640,330,330,8,0x0B1A38,20);moon(c,250,800,60);
        for y in(700,900):rrect(c,560,y,460,26,4,0x6B4128,9);[rrect(c,590+i*105,y-84,70,84,12,[RED,GRN,ORG,0x3E78C2][i],8) for i in range(4)]
        ciguapa(c,lerp(1000,640,ez(q/1.1)),1700,1.1,dict(look=(-.8,.3) if q<2 else (.8,-.2),mouth='smile',hands=(150,-330),walk=q*2 if q<1.1 else None,dir=-1),t);shape(c,[(-60,1420),(620,1420),(620,1500),(-60,1500)],0x7B4B2C,12);c.drawRect(skia.Rect.MakeXYWH(-60,1500,60+560,500),fill(0x5E3820));c.drawLine(560,1500,560,2000,line(INK,12))
        oval(c,240,1400,170,34,0xF2EFE6,9)
        for i in range(4):
            if q<1.6+i*.35:oval(c,150+i*60,1370,34,50,[0xF2C94C,0xE8A33A][i%2],7)
        T(c,'¡ROBA COMIDA!',540,1600,t-cue('horse','roba'),RED,1,84)
    else:q=t-h;zoom(c,1+.03*q);forest(c,t,400);horse(c,560,1700,1.35,t);ciguapa(c,880,1740,.95,dict(look=(-.7,-.4),mouth='smile',hands=(150,-440+math.sin(t*8)*14)),t);T(c,'LES HACE TRENZAS',540,700,t-cue('horse','trenzas'),ORG)
def S_dog(c,t):
    f=cue('dog','Pero')-.1;d=cue('dog','perro')-.2
    if t<d:q=t;zoom(c,1.03);forest(c,t,120);char(c,400,1720,1.35,MONT,dict(look=(.5,-.6),mouth='flat',browup=.8,armR=((40,60),(-10,-30)),armfront=(1,)),t);T(c,'¿SE PUEDE ATRAPAR?',540,680,t-.05,ORG);ciguapa(c,850,1500,.55,dict(look=(-.8,.1),mouth='smile'),t)
    elif t<f:
        zoom(c,1.03);forest(c,t,120+t*160,1);moon(c,800,640,lerp(105,170,ez((t-cue('dog','luna'))/.5)) if t>cue('dog','luna') else 105);dog(c,510,1720,1.75,t,run=1,bark=1);T(c,'BLANCO Y NEGRO',400,690,t-cue('dog','blanco'),WHT,0,66)
        k=pop((t-cue('dog','cinco'))/.3)
        if k>0:
            c.save();c.translate(260,1030);c.scale(k,k);circ(c,0,0,150,ORG,11);oval(c,0,44,58,48,INK,0)
            for i in range(5):q=math.radians(-160+i*35);c.drawCircle(88*math.cos(q),18+88*math.sin(q),22,fill(INK))
            c.restore();T(c,'5 DEDOS',260,1210,t-cue('dog','cinco')-.1,RED,1,60)
        T(c,'LUNA LLENA',760,880,t-cue('dog','llena')+.2,YEL,0,66,3)
    else:
        q=t-f;zoom(c,1+.03*q);void(c,t);ciguapa(c,540,1700,1.3,dict(mouth='sad',brow=-1.3,lid=.35,tears=1,look=(0,.5)),t);k=pop(q/.3)
        for i in range(8):x=170+i*106;c.drawLine(x,lerp(-300,760,k),x,lerp(-200,1730,k),line(INK,34));c.drawLine(x,lerp(-300,760,k),x,lerp(-200,1730,k),line(0x8B94A3,18))
        for y in(760,1730):c.drawLine(120,lerp(-200,y,k),960,lerp(-200,y,k),line(INK,44));c.drawLine(120,lerp(-200,y,k),960,lerp(-200,y,k),line(0x8B94A3,26))
        T(c,'NO SOBREVIVE',540,1560,t-cue('dog','sobrevive')+.2,RED,1,96)
def S_book(c,t):
    a=cue('book','Muchos')-.1;b=cue('book','Pero')-.1;d=cue('book','La')-.1
    if t<a:grad(c,[0x120A06,0xB0701E,0x120A06]);rays(c,540,1050,t*4,0xFFF0B0,.2);ciguapa(c,540,1950,2.0,dict(look=(0,0),noblink=1,mouth='flat'),t);T(c,'NADIE LO SABE',540,1560,t-.15,YEL,0,104,-4)
    elif t<b:
        q=t-a;zoom(c,1+.03*q);grad(c,[0x3A1E12,0xA85A2C,0x3A1E12]);c.save();c.translate(540,1130);c.scale(pop(q/.35),pop(q/.35));circ(c,0,0,370,0xB9A88C,14)
        for r in(320,250):c.drawCircle(0,0,r,line(0x6B5B48,9))
        for i in range(16):q2=i*math.tau/16;c.drawPath(poly([(330*math.cos(q2),330*math.sin(q2)),(262*math.cos(q2+.12),262*math.sin(q2+.12)),(262*math.cos(q2-.12),262*math.sin(q2-.12))]),fill(0x6B5B48))
        for sg in(-1,1):circ(c,sg*85,-50,52,0xD9CBB0,11);circ(c,sg*85,-50,18,0x4A3E32,0)
        c.drawPath(poly([(-120,90),(0,160,120,90)],False),line(0x4A3E32,16));c.restore();T(c,'¿LEYENDA TAÍNA?',540,670,t-cue('book','taína')+.2,ORG)
    elif t<d:
        q=t-b;void(c,t,0x120A06,0x5B3416);zoom(c,1+.012*q);book(c,540,1170,1.08,1,lambda:art(t,c));T(c,'PRIMER CUENTO CONOCIDO',540,650,t-cue('book','primer'),ORG,0,70);T(c,'1866',540,1610,t-cue('book','1866'),RED,1,150,3)
        if t>cue('book','Francisco')-.1:T(c,'F. J. ANGULO GURIDI',540,1740,t-cue('book','Francisco'),DRK,1,56,2)
    else:
        q=t-d;grad(c,[0x0B1530,0x27507A,0x0B1530]);wr=dict(DOC,coat=0x33384A,sleeve=0x33384A,lapel=0xE9E2CF,stache=1);char(c,300,1700,1.4,wr,dict(mouth='flat',look=(.4,-.5),armR=((40,70),(-20,0)),armfront=(1,)),t);char(c,790,1700,1.4,MONT,dict(mouth='talk',look=(-.8,0),armL=((-60,40),(-130,-20))),t);T(c,'¿LO INVENTÓ?',290,1330,t-cue('book','inventó')+.1,RED,1,62);T(c,'¿O YA EXISTÍA?',790,1430,t-cue('book','copió')+.1,GRN,1,58,3);T(c,'SE DISCUTE',540,1600,t-cue('book','discute')+.2,YEL,0,96)
def S_you(c,t):
    e=cue('you','mira')-.1
    if t<e:zoom(c,1.03);forest(c,t,t*90);prints(c,9,0,1860,6,180);char(c,540,1640,1.0,MONT,dict(back=1,walk=t*1.3),t);T(c,'HUELLAS PEQUEÑAS',540,700,t-cue('you','huellas'),ORG)
    else:q=t-e;zoom(c,1+.06*q);forest(c,t,200);ciguapa(c,790,1560,1.0*ez(q/.5)+.01,dict(look=(-.7,.4),noblink=1,mouth='flat',brow=.4),t);char(c,330,1960,1.7,MONT,dict(look=(-.1,.9),mouth='wave',brow=-1.2,browup=1,sweat=1),t);T(c,'¿HACIA DÓNDE APUNTAN?',540,660,t-cue('you','dónde')+.15,RED,1)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿ALGUIEN LA HA VISTO?','COMENTA TU HISTORIA',cue('cta','Cuéntalo'))
    else:zoom(c,1.05,540,1650);forest(c,t);prints(c,9,0,1800)
EV=[('crick',0,0),('wail','spell','grito',0),('boom','feet','revés',0),('sting','feet','revés',0),('bark','dog','perro',0),('bark','dog','negro',.2),('boom','book','Pero',0),('neigh','horse','caballos',-.1),('boom','hook','no',0)]
MU=dict(S=[146.83,174.61,196,220,261.63,293.66,349.23,440],seq=[0,None,3,5,None,4,3,None,1,2,3,None,0,None,2,None],beat=.38,drone=(73.4,73.8,110,146.8,155.6),pulse=1.05,drum=1)
