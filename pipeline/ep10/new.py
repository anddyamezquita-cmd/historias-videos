def hold(c,x,y,s,t):
    """manos juntas, primer plano"""
    c.save();c.translate(x,y);c.scale(s,s);c.drawLine(-560,60,-90,10,line(INK,170));c.drawLine(-560,60,-90,10,line(0x39506E,144));c.drawLine(560,60,90,10,line(INK,150));c.drawLine(560,60,90,10,line(0xF4F6FA,124));circ(c,-66,0,104,0xEFC8A2,13);circ(c,72,0,92,0xBFD8EA,13)
    for i in range(4):rrect(c,-40+i*2,-70+i*36,130,34,17,0xBFD8EA,9)
    c.restore()
def dancers(c,t,x=540,y=1740,s=1.35,pj=None,pm=None):
    w=math.sin(t*2)*30;char(c,x-180+w,y,s,JER,dict(dict(mouth='smile',look=(.8,0),tilt=math.sin(t*2)*5,armR=((70,0),(120,-60))),**(pj or {})),t);char(c,x+190+w,y,s*.97,MAR,dict(dict(mouth='flat',look=(-.6,.1),tilt=math.sin(t*2)*5,armL=((-70,0),(-130,-60)),noblink=1),**(pm or {})),t)
def S_hook(c,t):
    m=cue('hook','manos')-.35;n=cue('hook','no')-.08;f=cue('hook','final')-.35
    if t<m:zoom(c,1+.05*t);ball(c,t);dancers(c,t);T(c,'¿BAILAS CON ELLA?',540,1620,1,ORG)
    elif t<f:q=t-m;shake(c,t,8*cl(1-(t-n)/.5) if t>n else 0);zoom(c,1+.04*q);grad(c,[0x0B2540,0x5FA4D0,0x0B2540]);rays(c,540,1080,t,0xFFFFFF,.12);hold(c,540,1080,1.0,t);[c.drawCircle((i*173)%1080,(i*211+t*130)%H,4+i%6,fill(0xFFFFFF,.8)) for i in range(34)];T(c,'MANOS HELADAS',540,700,q-.05,WHT,0,100);T(c,'¡NO LA LLEVES!',540,1560,t-n,RED,1,110,-4)
    else:q=t-f;zoom(c,1.02+.03*q);gate(c,t);T(c,'¿QUÉ HALLÓ LA POLICÍA?',540,620,q-.2,YEL);T(c,'AL FINAL',540,1690,q-.6,RED,1,84,3)
def S_dance(c,t):
    u=cue('dance','Un')-.1;b=cue('dance','Bailan')-.1;e=cue('dance','Ella')-.1;s=cue('dance','sus')-.1
    if t<u:c.save();c.translate(0,-20*t);blocks(c,t,1);c.restore();T(c,'CHICAGO',540,640,t-.05,RED,1,130);T(c,'1939',540,810,t-cue('dance','1939')+.1,YEL,0,110,2)
    elif t<b:zoom(c,1.03);ball(c,t);char(c,290,1740,1.4,JER,dict(mouth='grin',look=(.9,0),browup=.6),t);glow(c,790,1000,420,0xFFF6D0,.35);char(c,lerp(1200,790,ez((t-cue('dance','conoce'))/.6)),1740,1.35,MAR,dict(mouth='flat',look=(-.7,0),lid=.1),t);T(c,'JERRY',280,1600,t-cue('dance','Jerry')+.1,0x1F4FA3,1,76);T(c,'UNA RUBIA',790,1600,t-cue('dance','rubia')+.1,WHT,0,68,3)
    elif t<e:zoom(c,1.03);ball(c,t);dancers(c,t*1.4);T(c,'TODA LA NOCHE',540,1620,t-cue('dance','toda')+.1,ORG,0,96)
    elif t<s:zoom(c,1+.03*(t-e));grad(c,[0x24102E,0x7A2E4A,0x24102E]);char(c,540,1990,2.05,MAR,dict(mouth='flat',look=(math.sin(t)*.3,.1),lid=.15,noblink=1),t);T(c,'CASI NO HABLA',540,1610,t-cue('dance','no')+.1,DRK,1,96)
    else:q=t-s;zoom(c,1+.04*q);grad(c,[0x0B2540,0x5FA4D0,0x0B2540]);hold(c,540,1080,1.05,t);[c.drawCircle((i*173)%1080,(i*211+t*130)%H,4+i%6,fill(0xFFFFFF,.8)) for i in range(34)];T(c,'FRÍAS COMO EL HIELO',540,1540,t-cue('dance','hielo')+.4,0x2F7FB5,1)
def S_ride(c,t):
    d=cue('ride','De')-.1;m=cue('ride','Él')-.1;z=cue('ride','Es')-.1
    if t<d:road(c,t,.9);car(c,480,1720,1.35,t,0x5A2E3E);T(c,'«LLÉVAME»',540,690,t-cue('ride','lleve')+.2,0xF08FB0,0,104)
    elif t<m:q=t-d;zoom(c,1.1+.03*q,740,1200);cabin(c,t,MAR,dict(noblink=1,mouth='talk' if t>cue('ride','Para')-.1 else 'flat',look=(-.2,0)),dict(look=(.8,-.5),mouth='flat',browup=.7),0,JER);bubble(c,'Para aquí.',700,720,t-cue('ride','Para')+.1,72,1)
    elif t<z:cabin(c,t,MAR,dict(noblink=1,mouth='flat',look=(-.9,0)),dict(look=(-.95,-.1),mouth='flat',browup=1,eyes=1.1,noblink=1),0,JER)
    else:q=t-z;shake(c,t,8*cl(1-q/.6));zoom(c,1+.05*q);gate(c,t);T(c,'¡ES UN CEMENTERIO!',540,620,q-.1,RED,1)
def S_bye(c,t):
    a=cue('bye','A')-.1;w=cue('bye','Camina')-.1;v=cue('bye','desvanece')-.3
    if t<a:zoom(c,1.03);gate(c,t);car(c,120,1740,1.2,t*0,0x5A2E3E);char(c,760,1780,1.25,MAR,dict(mouth='flat',look=(-.7,0),noblink=1),t)
    elif t<w:q=t-a;zoom(c,1+.03*q);grad(c,[0x0B1020,0x32476E,0x0B1020]);char(c,540,2100,2.3,MAR,dict(mouth='talk',look=(0,0),noblink=1,lid=.1),t);T(c,'NO PUEDES SEGUIRME',540,1610,t-cue('bye','no'),DRK,1)
    else:q=t-w;zoom(c,1+.03*q);gate(c,t);k=ez(q/2);al=1-ez((t-v)/.8);c.saveLayerAlpha(None,int(255*al));glow(c,540,1200,300,0xDDE8FF,.4);char(c,540,lerp(1840,1640,k),lerp(1.3,.85,k),MAR,dict(back=1,walk=t*1.1 if k<1 else None),t);c.restore();[c.drawCircle(540+math.cos(i*2.4)*(60+220*(1-al)),1250+math.sin(i*1.7)*300-160*(1-al),12*al+3,fill(0xEAF4FF,.8*al*(1-al)*4)) for i in range(26)];T(c,'SE DESVANECE',540,620,t-v-.2,0x7C4FA3,1,100)
def S_name(c,t):
    d=cue('name','Dicen')-.1
    if t<d:zoom(c,1+.03*t);gate(c,t);glow(c,540,1200,420,0xDDE8FF,.4);char(c,540,1800,1.35,MAR,dict(mouth='flat',noblink=1),t);T(c,'MARY',540,1630,t-cue('name','Mary')+.1,YEL,0,130)
    else:q=t-d;road(c,t,.1);rain(c,t,.4);a=cue('name','atropellada');c.save();char(c,540,1660,1.05,MAR,dict(back=1,walk=t),t);c.restore();k=ez((t-a+.5)/.6);[glow(c,540+sg*170*max(k,.1),1420,520*k,0xFFF6D0,.95*k) for sg in(-1,1)] if t>a-.5 else None;T(c,'ATROPELLADA',540,690,t-a-.1,RED,1,110);T(c,'AL VOLVER DE UN BAILE',540,1690,t-cue('name','baile')+.4,DRK,1)
def S_taxi(c,t):
    r=cue('taxi','una')-.1;d=cue('taxi','desapareció')-.15
    if t<r:zoom(c,1.03);blocks(c,t,1);[c.drawCircle((i*173+math.sin(t+i)*30)%1080,(i*211+t*170)%H,5+i%6,fill(0xFFFFFF,.85)) for i in range(40)];taxi(c,lerp(-300,540,ez(t/1)),1740,1.4,t);T(c,'40 AÑOS DESPUÉS',540,690,t-.1,ORG);T(c,'1979',540,860,t-cue('taxi','1979')+.1,RED,1,110,3)
    elif t<d:zoom(c,1.03);blocks(c,t,1);c.drawRect(skia.Rect.MakeXYWH(-300,1370,1700,900),fill(0xE4ECF6));taxi(c,230,1760,1.25,t);char(c,800,1780,1.3,MAR,dict(mouth='flat',look=(-.7,0),noblink=1,armL=((-70,10),(-150,-60))),t);[c.drawCircle((i*173+math.sin(t+i)*30)%1080,(i*211+t*170)%H,5+i%6,fill(0xFFFFFF,.85)) for i in range(50)];T(c,'SIN ABRIGO',540,690,t-cue('taxi','sin')+.1,WHT,0,100)
    else:q=t-d;al=1-ez(q/.6);cabin(c,t,None,None,dict(look=(.9,-.5),mouth='o',brow=-1.3,browup=1,eyes=1.2,noblink=1,sweat=1),0,TAX);c.saveLayerAlpha(None,int(255*al));char(c,745,1870,1.45,MAR,dict(noblink=1,mouth='flat'),t) if al>.02 else None;c.restore();T(c,'¡DESAPARECIÓ!',540,1600,q-.3,RED,1,110)
def S_bars(c,t):
    a=cue('bars','Agosto')-.1;u=cue('bars','Un')-.1;l=cue('bars','Llega')-.1;p=cue('bars','Pero')-.1;m=cue('bars','marcas')-.2
    if t<a:grad(c,[0x120A06,0xB0701E,0x120A06]);rays(c,540,1050,t*4,0xFFF0B0,.2);c.save();c.translate(108,240);c.scale(.8,.8);gate(c,t) if 0 else None;c.restore();lock(c,540,1120,1.6);T(c,'LA PUERTA',540,1580,t-.1,YEL,0,120)
    elif t<l:zoom(c,1+.02*(t-a));gate(c,t);(glow(c,540,1200,330,0xDDE8FF,.5),c.save(),c.clipRect(skia.Rect.MakeXYWH(200,900,680,600)),char(c,540,1640,1.0,MAR,dict(mouth='sad',brow=-1,noblink=1,armL=((-50,0),(-60,-110)),armR=((50,0),(60,-110))),t),c.restore(),[c.drawLine(180+i*60,960,180+i*60,1470,line(INK,26)) or c.drawLine(180+i*60,960,180+i*60,1470,line(0x59627A,14)) for i in range(13)]) if t>u else None;T(c,'AGOSTO DE 1976',540,620,t-a,RED,1);T(c,'¿UNA MUJER ENCERRADA?',540,1690,t-cue('bars','encerrada')+.1,DRK,1)
    elif t<p:zoom(c,1.03);gate(c,t);char(c,330,1880,1.35,dict(CAPI,shirt=0x2A3A5A),dict(back=0,mouth='flat',brow=.5,look=(.8,-.3),armR=((70,-10),(140,-40)),itemR=lambda c,x,y:(c.drawPath(poly([(x+20,y-20),(x+600,y-260),(x+600,y+160)]),fill(0xFFF1B0,.3)),rrect(c,x-20,y-20,80,36,8,0x222230,8))),t);T(c,'NO HAY NADIE',540,620,t-cue('bars','no')+.1,DRK,1,104)
    else:q=t-p;shake(c,t,7*cl(1-(t-m)/.5) if t>m else 0);zoom(c,1.1+.5*ez((t-m)/.4),540,1200);gate(c,t,1,0,t>cue('bars','quemados')-.1);T(c,'DOBLADOS Y QUEMADOS',540,640,t-cue('bars','doblados'),RED,1) if t<m else T(c,'¿MANOS?',540,1420,t-cue('bars','manos')+.25,YEL,0,96,-4)
def lock(c,x,y,s):c.save();c.translate(x,y);c.scale(s,s);c.drawArc(skia.Rect.MakeXYWH(-90,-220,180,240),180,180,False,line(INK,54));c.drawArc(skia.Rect.MakeXYWH(-90,-220,180,240),180,180,False,line(0xC8CDD6,30));c.drawLine(-90,-100,-90,-60,line(0xC8CDD6,30));c.drawLine(90,-100,90,-60,line(0xC8CDD6,30));rrect(c,-150,-80,300,240,30,0xF2C22E,14);circ(c,0,20,30,INK,0);rrect(c,-12,20,24,70,8,INK,0);c.restore()
def truck(c,x,y,s,t):
    c.save();c.translate(x,y+math.sin(t*18)*2);c.scale(s,s);rrect(c,-420,-380,520,330,12,0xE8E2D0,13);shape(c,[(110,-50),(110,-290),(230,-290),(320,-180),(340,-50)],0xB5452F,13);shape(c,[(150,-180),(150,-255),(220,-255),(280,-180)],0xBFE0F0,9)
    for X in(-310,-150,220):circ(c,X,-40,66,0x22222C,11);circ(c,X,-40,28,0xC8CDD6,7)
    c.restore()
def S_truck(c,t):
    m=cue('truck','Muchos')-.1
    if t<m:zoom(c,1.02);gate(c,t);truck(c,lerp(-600,430,ez(t/1.2)),1850,1.15,t);T(c,'¿UN CAMIÓN?',540,620,t-cue('truck','camión')+.2,ORG,0,110)
    else:grad(c,[0x24102E,0x6A3A6A,0x24102E]);[char(c,x,1760,1.25,s,dict(mouth='flat',brow=b,look=(l,-.2),lid=.25),t) for x,s,b,l in((200,TAX,.6,.6),(540,dict(OTHER,legs=0x333A55),.9,0),(880,JER,.4,-.6))];T(c,'NO LO CREYERON',540,680,t-cue('truck','no')+.1,RED,1,100,-3,'x')
def S_you(c,t):
    b=cue('you','tócale')-.1
    if t<b:zoom(c,1.03);ball(c,t);dancers(c,t);T(c,'SI SALES A BAILAR...',540,1620,t-.8,ORG)
    else:q=t-b;zoom(c,1+.05*q);grad(c,[0x0B2540,0x5FA4D0,0x0B2540]);rays(c,540,1080,t,0xFFFFFF,.12);hold(c,540,1080,1.05,t);T(c,'TÓCALE LAS MANOS',540,1540,q,RED,1)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿TÚ LA LLEVARÍAS?','ESCRÍBELO ABAJO',cue('cta','Escríbelo'))
    else:ball(c,t);dancers(c,0);T(c,'¿BAILAS CON ELLA?',540,1620,1,ORG)
EV=[('boom','hook','heladas',0),('boom','hook','no',0),('boom','dance','frías',0),('engine','ride',0,0),('skid','ride','Para',.3),('boom','ride','Es',0),('sting','ride','Es',0),('wail','bye','desvanece',-.2),('skid','name','atropellada',-.4),('engine','taxi',0,0),('sting','taxi','desapareció',0),('boom','taxi','desapareció',0),('creak','bars','puerta',.1),('boom','bars','doblados',0),('creak','bars','doblados',0),('sting','bars','manos',0),('engine','truck',0,0),('boom','you','manos',0),('wail','bars','encerrada',0)]
MU=dict(S=[196,233.08,293.66,349.23,392,466.16,220,277.18],seq=[0,2,4,None,3,2,1,None,6,7,3,None,2,None,1,None],beat=.36,drone=(49,98,98.5,146.8,116.5),pulse=1.44,drum=0)
