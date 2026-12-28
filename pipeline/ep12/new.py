def bcab(c,t,g=None,gp=None,mp=None,man=None):cabin(c,t,g,gp,mp,0,man or TAX)
def S_hook(c,t):
    n=cue('hook','no')-.1;f=cue('hook','final')-.35
    if t<n:zoom(c,1+.05*t);balroad(c,t,.7);T(c,'ESTA CALLE...',540,1640,1,ORG,0,110)
    elif t<f:q=t-n;shake(c,t,5);zoom(c,1+.06*q,540,1000);rmirror(c,t,MAR if q>.5 else None,dict(look=(0,0)));T(c,'¡NO MIRES EL ESPEJO!',540,1480,q,RED,1)
    else:q=t-f;void(c,t);k=pop(q/.3);newspaper(c,540,1120,1.05*k,'EL DIARIO','¿Quién la inventó?',-4,MAR);T(c,'¿TODO ES INVENTO?',540,650,q-.2,YEL);T(c,'AL FINAL',540,1610,q-.6,RED,1,84,3)
def S_street(c,t):
    a=cue('street','Una')-.1;b=cue('street','Allí')-.1
    if t<a:zoom(c,1.03);blocks(c,t,1);[palm(c,x,1500,1.1,0x1E5B45,10) for x in(120,960)];T(c,'FILIPINAS',540,640,t-.05,0x1F4FA3,1,130);T(c,'AVENIDA BALETE',540,810,t-cue('street','Avenida')+.1,YEL,0,84,2)
    elif t<b:zoom(c,1.03);balroad(c,t,.5);T(c,'OSCURA',540,680,t-cue('street','oscura')+.1,DRK,1,110)
    else:q=t-b;zoom(c,1+.03*q);grad(c,[0x050B1D,0x1A4A44,0x0B1A18]);fog(c,t,1500,.4);floor(c,1640,0x1B3B2C);balete(c,540,1700,1.6);[(circ(c,x-24,y,15,0xF2EA1E,0),circ(c,x+24,y,15,0xF2EA1E,0),circ(c,x-24,y,6,INK,0),circ(c,x+24,y,6,INK,0)) for i,(x,y) in enumerate(((420,1330),(640,1280),(540,1470),(340,1540),(740,1500))) if t>cue('street','casa')+i*.12-.3 and math.sin(t*2+i)>-.9];T(c,'CASA DE ESPÍRITUS',540,1770,t-cue('street','casa')+.1,0x7C4FA3,1)
def S_taxi(c,t):
    s=cue('taxi','Se')-.1;u=cue('taxi','sube')-.2
    if t<s:k=ez(t/2);zoom(c,1+.05*k,760,1400);balroad(c,t,max(.05,.7-k*.6));glow(c,800,1250,360,0xDDE8FF,.5);char(c,800,1720,1.1,MAR,dict(noblink=1,mouth='flat',look=(-.6,0),armL=((-60,-10),(-100,-150))),t);T(c,'DE BLANCO',400,760,t-cue('taxi','blanco')+.1,WHT,0,84)
    elif t<u:balroad(c,t,.02);char(c,880,1700,1.1,MAR,dict(noblink=1,mouth='flat',look=(-.8,0)),t);taxi(c,lerp(-300,420,ez((t-s)/.6)),1780,1.25,t)
    else:q=t-u;bcab(c,t,MAR,dict(noblink=1,mouth='flat',look=(-.3,.1),lid=.1),dict(look=(.7,-.4),mouth='smile'));T(c,'NI UNA PALABRA',540,1600,t-cue('taxi','palabra')+.3,DRK,1,96)
def S_mirror(c,t):
    r=cue('mirror','Un')-.1;f=cue('mirror','Frena')-.1;n=cue('mirror','no')-.1
    if t<r:bcab(c,t,MAR,dict(noblink=1,mouth='flat',look=(-.4,-.2)),dict(look=(.4,-.9),mouth='flat',browup=.6))
    elif t<f:q=t-r;zoom(c,1+.12*q,540,1000);rmirror(c,t,MAR,dict(look=(0,0),lid=0,eyes=1.15));T(c,'TE OBSERVA',540,1480,t-cue('mirror','observa')+.2,RED,1,110)
    elif t<n:q=t-f;shake(c,t,14*cl(1-q/.8));balroad(c,t*.2,0);taxi(c,540,1760,1.45,t);T(c,'¡FRENA!',540,700,q,YEL,0,130,-4)
    else:q=t-n;bcab(c,t,None,None,dict(look=(.95,-.5),mouth='o',brow=-1.4,browup=1.2,eyes=1.25,sweat=1,noblink=1));T(c,'¡NADIE!',745,1200,q,RED,1,104)
def S_captain(c,t):
    a=cue('captain','Un')-.1;l=cue('captain','cerró')-.3;v=cue('captain','Cuando')-.1;p=cue('captain','Y',2)-.1
    if t<a:balroad(c,t,.1);[taxi(c,x,y,s,t+x) for x,y,s in((300,1480,.7),(780,1560,.85),(400,1800,1.1))];T(c,'NO SOLO TAXISTAS',540,680,t-.2,ORG)
    elif t<l:q=t-a;zoom(c,1+.03*q);balroad(c,t,.05);patrol(c,540,1780,1.35,t);char(c,540,1480 if 0 else 1700,1.2,CAPI,dict(mouth='talk',look=(0,0),brow=.4),t) if 0 else None;T(c,'UN CAPITÁN',540,690,t-cue('captain','capitán')+.1,0x1F4FA3,1,110)
    elif t<v:q=t-l;bcab(c,t,MAR,dict(noblink=1,mouth='flat',look=(-.3,.1)),dict(look=(0,-.2),mouth='flat',brow=.4),CAPI);T(c,'PUERTAS CON SEGURO',540,1600,t-cue('captain','cerró')+.1,DRK,1)
    elif t<p:bcab(c,t,None,None,dict(look=(.95,-.5),mouth='o',brow=-1.4,browup=1.2,eyes=1.25,sweat=1,noblink=1),CAPI);T(c,'¡YA NO ESTABA!',540,1600,t-cue('captain','no',1)+.1,RED,1,104)
    else:q=t-p;zoom(c,1+.04*q);grad(c,[0x12060C,0x8E1526,0x12060C]);rays(c,540,1100,t*2,0xFFC0C0,.12);lock2(c,540,1180,1.7);T(c,'SEGUÍAN CERRADAS',540,680,t-cue('captain','seguían')+.1,YEL)
def lock2(c,x,y,s):c.save();c.translate(x,y);c.scale(s,s);c.drawArc(skia.Rect.MakeXYWH(-90,-220,180,240),180,180,False,line(INK,54));c.drawArc(skia.Rect.MakeXYWH(-90,-220,180,240),180,180,False,line(0xC8CDD6,30));[c.drawLine(X,-100,X,-60,line(0xC8CDD6,30)) for X in(-90,90)];rrect(c,-150,-80,300,240,30,0xF2C22E,14);circ(c,0,20,30,INK,0);rrect(c,-12,20,24,70,8,INK,0);c.restore()
def patrol(c,x,y,s,t):
    car(c,x,y,s,t,0xF4F6FA);c.save();c.translate(x,y);c.scale(s,s);rrect(c,-318,-128,560,46,4,0x1F4FA3,0);text(c,'POLICÍA',-30,-90,42,0xFFFFFF,0)
    b=int(t*5)%2;rrect(c,-70,-296,66,36,8,0xFF3A4A if b else 0x7A1420,8);rrect(c,4,-296,66,36,8,0x1F3A7A if b else 0x4A9AFF,8);glow(c,-40 if b else 40,-280,170,0xFF3A4A if b else 0x4A9AFF,.6);c.restore()
def S_who(c,t):
    u=cue('who','una')-.3;o=cue('who','Otros')-.1
    if t<u:grad(c,[0x0B1020,0x32476E,0x0B1020]);char(c,540,2050,2.15,MAR,dict(mouth='flat',noblink=1),t);T(c,'¿QUIÉN ERA?',540,1610,t-.05,YEL,0,120)
    elif t<o:zoom(c,1.03);balroad(c,t,.02);char(c,760,1700,1.05,dict(MAR,skin=0xE2B890,hairc=0x231619,browc=0x231619),dict(mouth='o',brow=-1.4,look=(-.9,0),eyes=1.15,noblink=1),t);k=ez((t-cue('who','atropellada')+.5)/.5);taxi(c,lerp(-500,250,k),1780,1.2,t);T(c,'¿ATROPELLADA?',540,700,t-cue('who','atropellada')+.1,RED,1,104)
    else:zoom(c,1.03);balroad(c,t,.1);char(c,540,1720,1.2,dict(MAR,skin=0xE2B890,hairc=0x231619,browc=0x231619,coat=0xF4F6FA,gown=0x3E5A8A),dict(back=1,walk=t*1.1),t);fog(c,t,1600,.4);T(c,'¿UNA ESTUDIANTE?',540,700,t-cue('who','estudiante')+.1,ORG)
def S_bandit(c,t):
    a=cue('bandit','asaltantes')-.5;LAD=dict(CAZ,sombrero=None,stache=0,shirt=0x2A2A34,hairc=0x17131F)
    if t<a:zoom(c,1.03);balroad(c,t,.1);[char(c,x-(t*70 if x<500 else -t*70),1760,1.25,s,dict(mouth='wave',brow=-1.2,look=(.8 if x<500 else -.8,0),walk=t*1.8,sweat=1),t) for x,s in((330,PER),(760,TAX))];T(c,'PARA ALEJAR A LA GENTE',540,690,t-cue('bandit','alejar')+.1,ORG)
    else:zoom(c,1.03);balroad(c,t,.02);[(char(c,x,1760,1.35,dict(LAD,seed=i),dict(mouth='grin',brow=1.1,look=(l,0)),t),rrect(c,x-190,1760-1.35*668,380,86,20,0x17131F,8),[circ(c,x+sg*62,1760-1.35*640+22,24,0xFFFFFF,6) or circ(c,x+sg*62+l*8,1760-1.35*640+22,10,INK,0) for sg in(-1,1)]) for i,(x,l) in enumerate(((300,.6),(780,-.6)))];T(c,'¡ASALTANTES!',540,690,t-a-.3,RED,1,110)
def desk(c,t):grad(c,[0x24303A,0x6A8A8A,0x24303A]);[rrect(c,80+i*330,620,260,200,6,0xF4E6B0,9) for i in range(3)];floor(c,1500,0x4A3A34)
def S_twist(c,t):
    p=cue('twist','un')-.1;i=cue('twist','inventaron')-.2;n=cue('twist','Pero')-.1;o=cue('twist','O')-.1
    if t<p:grad(c,[0x120A06,0xB0701E,0x120A06]);rays(c,540,1050,t*4,0xFFF0B0,.2);char(c,540,2050,2.1,MAR,dict(mouth='flat',noblink=1),t);T(c,'EL GIRO',540,1610,t-.2,YEL,0,130)
    elif t<n:
        zoom(c,1.02);desk(c,t);[char(c,x,1700,1.25,s,dict(mouth='grin' if t>i else 'talk',look=(l,-.1),lid=.2 if t>i else 0),t) for x,s,l in((210,dict(PER,shirt=0x9AC0D8,seed=1.1),.7),(540,PER,0),(870,dict(PER,shirt=0xE8B0A0,hairc=0x4A3020,seed=2.2),-.7))];rrect(c,-60,1500,1200,600,10,0x7A5236,13);rrect(c,400,1400,280,150,16,0x2A2F3E,12);rrect(c,430,1310,220,120,4,0xFFFFFF,9);[rrect(c,430+j*44,1480,30,24,6,0xDDE3EA,0) for j in range(5)]
        T(c,'¡LA INVENTARON!',540,680,t-i-.1,RED,1,100);T(c,'UN DÍA SIN NOTICIAS',540,1720,t-cue('twist','noticias')+.4,ORG)
    elif t<o:q=t-n;zoom(c,1+.02*q);void(c,t,0x1A120A,0x5B4324);newspaper(c,540,1120,1.08,'CONFESIÓN','Fue mentira',-4,MAR);T(c,'SIN PRUEBAS',540,1610,t-cue('twist','probar')+.1,RED,1,120,-3,'x')
    else:q=t-o;zoom(c,1+.05*q);balroad(c,t,.05);glow(c,540,1150,500,0xDDE8FF,.4);char(c,540,1700,1.3,MAR,dict(mouth='smile',noblink=1,look=(0,0)),t);T(c,'¿Y SI LA MENTIRA...',540,640,t-cue('twist','mentira')+.1,ORG);T(c,'...ES LA LEYENDA?',540,1640,t-cue('twist','leyenda')+.3,0x7C4FA3,1)
def S_you(c,t):
    f=cue('you','frío')-.1;n=cue('you','no')-.1
    if t<n:bcab(c,t,MAR if t>f+.5 else None,dict(noblink=1,mouth='flat',look=(-.5,.1)),dict(look=(0,0) if t<f else (.3,-.3),mouth='flat' if t<f else 'wave',brow=-.8,sweat=t>f,tilt=math.sin(t*40)*1.5 if t>f else 0),PER);T(c,'FRÍO EN LA NUCA',540,1600,t-f,0x2F7FB5,1,96)
    else:q=t-n;shake(c,t,8);zoom(c,1+.10*q,540,1000);rmirror(c,t,MAR,dict(look=(0,0),eyes=1.25));T(c,'¡NO MIRES!',540,1480,q,RED,1,130,-4)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿QUÉ CALLE EVITAS?','DIME TU CIUDAD',cue('cta','Escríbelo'))
    else:balroad(c,t,.7);T(c,'ESTA CALLE...',540,1640,1,ORG,0,110)
EV=[('engine','hook',0,0),('boom','hook','no',0),('sting','hook','espejo',0),('wail','street','espíritus',0),('engine','taxi',0,0),('skid','taxi','detiene',0),('sting','mirror','observa',0),('boom','mirror','pálido',0),('skid','mirror','Frena',0),('boom','mirror','nadie',0),('knock','captain','cerró',.1),('boom','captain','estaba',0),('knock','captain','cerradas',0),('skid','who','atropellada',-.3),('boom','bandit','asaltantes',0),('boom','twist','inventaron',0),('chop','twist','probar',0),('wail','twist','leyenda',0),('engine','you',0,0),('sting','you','no',0),('boom','you','no',0)]
MU=dict(S=[174.61,207.65,220,261.63,349.23,329.63,415.3,440],seq=[0,None,1,None,3,None,2,1,0,None,5,None,4,None,3,None],beat=.34,drone=(43.65,87.3,87.8,130.8,103.8),pulse=1.02,drum=0)
