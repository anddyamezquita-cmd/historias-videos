RF=lambda sp,p,x=540,s=1.5,y=1950:(lambda t:lambda c:char(c,x,y,s,sp,dict(dict(noblink=1),**p),t))
def B(c,t,refs=(),**k):bath(c,t,(lambda:[f(t)(c) for f in refs]) if refs else None,**k)
def cot(c,x,y,s):
    for sg in(-1,1):circ(c,x+sg*15*s,y,15*s,0xFFFFFF,5)
def LO(c,x,y,s,p,t):char(c,x,y,s,LOI,dict(dict(noblink=1,mouth='flat'),**p),t);cot(c,x,y-548*s,s*.9)
def LR(p={},x=540,s=1.5,y=1950):return lambda t:lambda c:LO(c,x,y,s,p,t)
def S_hook(c,t):
    n=cue('hook','tres')-.1;f=cue('hook','final')-.35
    if t<f:zoom(c,1+.05*t,540,940);shake(c,t,4 if t>1.2 else 0);B(c,t,(LR(dict(look=(0,0))),) if t>.5 else (),dark=1);T(c,'¡NUNCA LA LLAMES!',540,1560,1,RED,1);k=sum(t>n+i*.16 for i in range(3));[text(c,'!',280+i*260,520,130,0xF2EA1E,18) for i in range(0)];T(c,'3 VECES',540,1720,t-n,YEL,0,96,3)
    else:q=t-f;void(c,t);c.save();c.translate(540,1120);k=pop(q/.3);c.scale(k,k);rrect(c,-270,-350,540,680,14,0xC9A24A,14);rrect(c,-215,-295,430,570,8,0x3A2A40,10);text(c,'?',0,130,400,0xF2EA1E,30);c.restore();T(c,'¿QUIÉN FUE?',540,650,q-.15,YEL,0,110);T(c,'AL FINAL',540,1590,q-.5,RED,1,84,3)
def S_school(c,t):
    s=cue('school','Suena')-.1;r=cue('school','Tres')-.1;d=cue('school','cierran')-.1
    if t<r:
        zoom(c,1.03);grad(c,[0x5AB0E0,0xBFE6F2,0xF4F0D8],[0,.5,.7]);floor(c,1500,0x8AC07A);mansion(c,540,1500,1.12);T(c,'BRASIL',540,640,t-.05,0x2BA85A,1,130)
        if t>s:[char(c,150+i*195,1800+(i%2)*50-abs(math.sin(t*6+i))*40,1.0,x,dict(mouth='grin',armL=((-70,-10),(-90,-110)),armR=((70,-10),(90,-110))),t) for i,x in enumerate((GU1,dict(NIN,shirt=0xF4F6FA),GU3,dict(NIN,skin=0x9A6440,hairc=0x17131F,shirt=0xF4F6FA),GU2))];T(c,'¡RIIING!',800,800,t-cue('school','timbre')+.1,YEL,0,84,8)
    else:B(c,t,(RF(GU1,dict(mouth='smile'),340,1.2,1500),RF(GU3,dict(mouth='grin'),540,1.2,1500),RF(GU2,dict(mouth='smile'),740,1.2,1500)),dark=t>d);T(c,'PUERTA CERRADA',540,1740,t-d,RED,1)
def S_ritual(c,t):
    b=cue('ritual','Bajar')-.1;m=cue('ritual','Mirarse')-.1;R=[cue('ritual','Rubia',i)-.05 for i in range(3)]
    if t<b:B(c,t,(RF(GU1,dict(mouth='flat',brow=-.6),360,1.2,1500),RF(GU3,dict(mouth='flat'),560,1.2,1500),RF(GU2,dict(mouth='wave',brow=-1),760,1.2,1500)),dark=1);T(c,'EL RITUAL',540,1740,t-.1,0x7C4FA3,1,110)
    elif t<m:
        q=t-b;zoom(c,1.03);grad(c,[0x1A3A44,0x4E8E94,0x1A3A44]);rrect(c,300,600,480,300,24,0xF4F6F9,13);c.drawLine(700,860,700,1130,line(INK,16));c.drawLine(700,860,700,1130+abs(math.sin(q*5))*60,line(0xC8CDD6,8));circ(c,700,1160+abs(math.sin(q*5))*60,34,0xF2C22E,9);rrect(c,480,890,90,360,8,0xE2E8EE,11);shape(c,[(330,1260),(750,1260),(720,1500,640,1580),(440,1580),(360,1500,330,1260)],0xF4F6F9,13);oval(c,540,1260,220,50,0x8CCBFF,12)
        [T(c,str(i+1),230+0*i,1000+i*170,q-.2-i*.4,[ORG,ORG,RED][i],0 if i<2 else 1,100,-4) for i in range(3)];T(c,'CADENA x3',540,1720,q-.1,WHT,0,96)
    else:
        k=sum(t>=x for x in R);zoom(c,1+.05*k,540,940);shake(c,t,3*k);B(c,t,(RF(GU1,dict(mouth='talk' if k else 'flat',brow=-1,look=(0,0),eyes=1+.08*k),540,1.9,1740),),dark=1)
        if k:T(c,'RUBIA DEL BAÑO',540,1560,t-R[0],0xF2EA1E);T(c,['1','2','3'][k-1],540,1740,t-R[k-1],[ORG,ORG,RED][k-1],k==3,130,0)
def S_appear(c,t):
    p=cue('appear','Pálida')-.1;a=cue('appear','algodón')-.2
    if t<p:q=t-cue('appear','aparece')+.1;shake(c,t,12*cl(1-q/.8) if q>0 else 0);B(c,t,((LR(dict(look=(0,.2)),650,1.75,1960),) if q>0 else ())+(RF(GU1,dict(mouth='o',brow=-1.4,browup=1,eyes=1.2,look=(.7,-.4)),390,1.5,1640),),dark=1);T(c,'¡DETRÁS DE TI!',540,1570,q-.2,RED,1,110,-4)
    else:zoom(c,1+.04*(t-p)+(.25*ez((t-a)/.4) if t>a else 0),540,840);grad(c,[0x0B2A34,0x5FA0A8,0x0B2A34]);rays(c,540,900,t*2,0xFFFFFF,.08);LO(c,540,2190,2.3,dict(look=(0,0)),t);T(c,'ALGODÓN EN LA NARIZ',540,1330,t-a-.1,YEL)
def S_fear(c,t):
    h=cue('fear','hasta')-.1
    if t<h:zoom(c,1.03);grad(c,[0x5B3A08,0xF2B632,0x5B3A08]);floor(c,1560,0xB0803A);[char(c,x+math.sin(t*22+x)*7,1760,1.35,s,dict(mouth='wave',brow=-1.2,sweat=1,look=(math.sin(t*3+x)*.6,0),armL=((-30,60),(10,90)),armR=((30,60),(-10,90)),armfront=(0,1)),t) for x,s in((220,dict(NIN,shirt=0xF4F6FA)),(540,GU3),(860,GU2))];T(c,'¡A AGUANTARSE!',540,700,t-cue('fear','aguantaban')+.1,RED,1,90)
    else:grad(c,[0x5AB0E0,0xBFE6F2,0xF4F0D8],[0,.5,.7]);floor(c,1500,0x8AC07A);rrect(c,620,1060,420,440,4,0xE9A86A,13);shape(c,[(570,1070),(830,860),(1090,1070)],0xA8523A,13);rrect(c,750,1250,150,250,4,0x6B4128,11);char(c,300+min(1,(t-h)/1.5)*220,1790,1.25,dict(NIN,shirt=0xF4F6FA),dict(walk=t*4,mouth='wave',sweat=1,look=(.9,0),lean=12),t);T(c,'HASTA SU CASA',540,690,t-h-.3,ORG,0,100)
def pframe(c,x,y,s,f):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-300,-380,600,760,16,0xC9A24A,15);rrect(c,-240,-320,480,640,8,0x3A4A40,10);c.save();c.clipRect(skia.Rect.MakeXYWH(-236,-316,472,632));f(c);c.restore();c.restore()
def S_who(c,t):
    m=cue('who','Muchos')-.1;s=cue('who','Se')-.1;p=cue('who','París')-.5;d=cue('who','murió')-.1;w=cue('who','Nunca')-.1
    if t<m:B(c,t,(LR(),),dark=1);T(c,'¿QUIÉN ERA?',540,1570,t-.05,YEL,0,120)
    elif t<s:q=t-m;void(c,t,0x120A06,0x5B3416);zoom(c,1+.02*q);pframe(c,540,1080,1.05*pop(q/.3),lambda c:char(c,0,790,1.55,MAU,dict(mouth='flat',noblink=1),0));T(c,'UNA JOVEN REAL',540,620,q-.5,RED,1);T(c,'MARÍA AUGUSTA',540,1590,t-cue('who','María')+.1,YEL)
    elif t<p:zoom(c,1.03);grad(c,[0x3A2430,0x8A5A6A,0x3A2430]);floor(c,1560,0x5A3A30);char(c,320,1740,1.35,MAU,dict(mouth='sad',brow=-1,look=(-.5,.3)),t);char(c,780,1740,1.4,dict(POL,stache=1,hairc=0x8A8A90),dict(mouth='flat',brow=.6,look=(-.6,0)),t);T(c,'POR OBLIGACIÓN',540,690,t-cue('who','obligación')+.2,DRK,1,96)
    elif t<d:
        zoom(c,1.03);grad(c,[0x5A3A7A,0xE8906A,0xF6D08A],[0,.5,.7]);c.drawPath(poly([(780,1500),(850,1100),(880,640),(910,1100),(980,1500)],False),line(INK,40));c.drawPath(poly([(780,1500),(850,1100),(880,640),(910,1100),(980,1500)],False),line(0x5A4A5A,20));[c.drawLine(a,y,b,y,line(INK,26)) for a,b,y in((820,940,1330),(845,915,1110))];floor(c,1500,0x7A6A6A);char(c,360,1740,1.4,MAU,dict(mouth='smile',look=(.8,-.3),walk=t*1.4),t);T(c,'ESCAPÓ A PARÍS',540,1600 if 0 else 560,t-cue('who','París')+.2,GRN,1,96)
    else:
        q=t-d;zoom(c,1+.02*q);void(c,t);pframe(c,540,1080,1.05,lambda c:char(c,0,790,1.55,MAU,dict(mouth='flat',lid=1,noblink=1),0));c.drawPath(poly([(690,700),(860,870),(860,790),(770,700)]),fill(0x07040E));T(c,'1891',540,1590,t-cue('who','1891')+.1,RED,1,140) if t<w else T(c,'¿DE QUÉ MURIÓ?',540,1590,t-w,YEL,0,104)
def S_glass(c,t):
    y=cue('glass','Y')-.1;u=cue('glass','urna')-.3
    if t<y:zoom(c,1.02);grad(c,[0x1A2A50,0xB86A5A,0xE8B87A],[0,.5,.68]);c.drawRect(skia.Rect.MakeXYWH(-200,1330,1500,800),fill(0x2A5A85));c.drawLine(-200,1330,1300,1330,line(INK,11));c.save();c.translate(lerp(1000,480,ez(t/3)),1430);c.rotate(math.sin(t*1.5)*1.5);shape(c,[(-400,-110),(420,-150),(330,60),(-330,60)],0x2A2430,13);rrect(c,-260,-200,470,90,8,0xE8E2D0,11);[rrect(c,X,-380,70,190,6,0xB5452F,11) for X in(-160,-20)];c.restore();[c.drawCircle(lerp(1000,480,ez(t/3))-120+i*60,1000-i*60,40+i*14,fill(0x6A6470,.5)) for i in range(5)];T(c,'VOLVIÓ A BRASIL',540,690,t-cue('glass','volvió')+.1,0x2BA85A,1,96)
    else:
        q=t-y;zoom(c,1+.03*q);grad(c,[0x24141A,0x6A3A3E,0x24141A]);rrect(c,120,640,260,340,8,0x0E1626,16);moon(c,250,790,50);floor(c,1500,0x4A2E26);rrect(c,140,1500,800,130,10,0x6B4128,13)
        k=ez((t-u+.6)/.5);c.save();c.translate(540,1390);c.save();c.translate(-190,-10);c.rotate(-86);head(c,92,MAU,dict(lid=1,mouth='flat',noblink=1),0);c.restore();shape(c,[(-110,90),(-100,-60,60,-80),(300,-70,340,90)],0x7A2E4A,11);c.restore()
        for i in range(8):circ(c,200+i*96,1492,26,[0xFFFFFF,0xF4E6EA][i%2],7)
        c.drawRoundRect(skia.Rect.MakeXYWH(170,1190,740,310),90,90,fill(0xCFF0FF,.22*k));c.drawRoundRect(skia.Rect.MakeXYWH(170,1190,740,310),90,90,line(0xDDF6FF,14*max(k,.01)));c.drawLine(250,1260,420,1230,line(0xFFFFFF,12,.7*k))
        char(c,870,1830,1.2,dict(MAU,hairc=0x9A9AA2,coat=0x1D1826,sleeve=0x1D1826,gown=0x1D1826,seed=2.6),dict(mouth='sad',brow=-1.2,look=(-.8,.4),tears=1),t);T(c,'URNA DE CRISTAL',540,690,t-u,WHT,0,96)
def S_house(c,t):
    a=cue('house','1902')-.3;s=cue('house','Catorce')-.1;g=cue('house','Y',1)-.1
    if t<a:grad(c,[0x120A06,0xB0701E,0x120A06]);rays(c,540,1050,t*4,0xFFF0B0,.2);LO(c,540,2090,2.1,{},t);T(c,'LO EXTRAÑO...',540,1610,t-.1,YEL,0,110)
    elif t<s:zoom(c,1.03);grad(c,[0x5AB0E0,0xBFE6F2,0xF4F0D8],[0,.5,.7]);floor(c,1500,0x8AC07A);e=cue('house','escuela')-.2;mansion(c,540,1500,1.15,0,t,'ESCOLA' if t>e else 'CASA');T(c,'1902',540,680,t-cue('house','1902')+.1,RED,1,130);T(c,'¡UNA ESCUELA!',540,1640,t-e,GRN,1,104)
    elif t<g:q=t-s;shake(c,t,5 if t>cue('house','incendió')-.2 else 0);zoom(c,1.03);grad(c,[0x1A0A10,0x5B2018,0xC8542A],[0,.5,.75]);floor(c,1500,0x3A2A24);mansion(c,540,1500,1.15,t>cue('house','incendió')-.2,t);T(c,'14 AÑOS DESPUÉS',540,620,q-.05,ORG);T(c,'¡INCENDIO!',540,1640,t-cue('house','incendió')+.1,RED,1,120)
    else:zoom(c,1+.05*(t-g),540,1450);o=cue('house','abrían')-.1;B(c,t,(),dark=1,drip_=t>o);T(c,'SE ABRÍAN SOLOS',540,1740,t-o,0x2F7FB5,1)
def S_truth(c,t):
    h=cue('truth','Los')-.1;d=cue('truth','De')-.1
    if t<h:B(c,t,(LR(),),dark=1);T(c,'¿ERA ELLA?',540,1570,t,YEL,0,120)
    elif t<d:zoom(c,1.03);grad(c,[0x24303A,0x5A7A8A,0x24303A]);[rrect(c,60+i*130,620,100,300,4,[RED,GRN,ORG,0x3E78C2,0x7C4FA3,0xE9D9B0,0x8A5A34,0x2BA8A0][i],9) for i in range(8)];rrect(c,-60,920,1200,34,4,0x6B4128,11);floor(c,1560,0x5A4438);char(c,300,1760,1.4,dict(PER,shirt=0x7A5A3A,hairc=0xB5B5BC,browc=0x95959C),dict(mouth='talk',brow=.8,look=(.8,0),armR=((60,10),(130,-60))),t);char(c,790,1760,1.4,dict(DOC,hair='bun',lash=1),dict(mouth='talk',brow=.8,look=(-.8,0),armL=((-60,10),(-130,-60))),t);T(c,'NO HAY ACUERDO',540,1620,t-cue('truth','no')+.1,ORG,0,96)
    else:q=t-d;void(c,t,0x120A06,0x5B3416);pframe(c,540,1080,1.05,lambda c:char(c,0,790,1.55,MAU,dict(mouth='smile',noblink=1),0));T(c,'¡NI ERA RUBIA!',540,1590,t-cue('truth','ni')+.1,RED,1,110,-3,'x')
def S_you(c,t):
    g=cue('you','abre')-.1;n=cue('you','no')-.1;zoom(c,1+.05*t,540,1200);B(c,t,(LR(dict(look=(0,.3)),540,1.5),) if t>n-.3 else (),dark=1,drip_=t>g);T(c,'SE ABRE UN GRIFO...',540,1650,t-g,0x2F7FB5,1) if t<n else T(c,'¡NO MIRES!',540,1640,t-n,RED,1,110,-4)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿A QUIÉN LLAMABAN?','CUÉNTALO ABAJO',cue('cta','Escríbelo'))
    else:B(c,t,(),dark=1);T(c,'¡NUNCA LA LLAMES!',540,1560,1,RED,1)
EV=[('drip','hook',0,.2),('drip','hook',0,1.3),('boom','hook','tres',0),('bell','school','timbre',-.2),('knock','school','cierran',0),('flush','ritual','Bajar',0),('boom','ritual','Rubia',0),('boom','ritual','Rubia',0,1),('boom','ritual','Rubia',0,2),('sting','appear','aparece',0),('boom','appear','aparece',0),('sting','appear','algodón',0),('boom','who','murió',0),('waves','glass',0,0),('ting','glass','cristal',0),('boom','house','incendió',0),('fire','house','incendió',0),('drip','house','solos',-.4),('drip','house','solos',.2),('drip','you','abre',0),('drip','you','abre',.5),('sting','you','no',0),('boom','you','no',0),('wail','ritual','Rubia',.7,2)]
MU=dict(S=[261.63,311.13,392,415.3,523.25,493.88,349.23,293.66],seq=[0,2,4,2,5,2,4,2,3,2,6,1,7,None,5,None],beat=.24,drone=(65.4,65.9,98,130.8,155.6),pulse=.96,drum=0)
