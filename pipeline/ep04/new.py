def sleep(c,t,still=0,cov=0x5F97A5,look=None):bed(c,KJ,dict(lid=1,mouth='o' if math.sin(t*2)>0 and not still else 'flat',still=still,noblink=1),t,cov=cov)
def S_hook(c,t):
    e=cue('hook','En')-.1
    if t<e:zoom(c,1.05+.05*t,540,1400);kroom(c,t);sleep(c,t);fan(c,865,1640,1.15,t);wind(c,760,1220,t,520,-1);T(c,'¿DUERMES ASÍ?',540,1160 if 0 else 1760,1,RED,1,104,-4);T(c,'PUERTA CERRADA',560,1130,t-cue('hook','cerrada')+.1,ORG,0,64)
    else:q=t-e;shake(c,t,8*cl(1-q/.5));zoom(c,1+.05*q);grad(c,[0x1A0710,0x8E1526,0x1A0710]);rays(c,540,1050,t*2,0xFF8A96,.13);fan(c,540,1640,2.2,t,1);[c.drawLine(540+s*62-(20),950,540+s*62+20,990,line(INK,0)) for s in(-1,1)];T(c,'COREA DEL SUR',540,660,t-cue('hook','Corea'),0x1F4FA3,1,92);T(c,'¿Y SI NO DESPIERTAS?',540,1610,t-cue('hook','no')+.1,YEL,0,92)
def S_seoul(c,t):
    a=cue('seoul','Un')-.1;v=cue('seoul','ventana')-.5;f=cue('seoul','pone')-.15
    if t<a:c.save();c.translate(0,-30*t);seoul(c,t,-200,1300,1500);c.drawRect(skia.Rect.MakeXYWH(-200,1500,1500,900),fill(0x1C1E3C));c.restore();T(c,'SEÚL',540,640,t-.1,0x1F4FA3,1,120);T(c,'38° DE NOCHE' if 0 else '¡QUÉ CALOR!',540,1560,t-cue('seoul','calor'),RED,1,96,3);[wind(c,300+i*300,1000,t+i*.3,10,1,.25,0xFF9A7A) for i in range(2)]
    elif t<f:
        q=t-a;zoom(c,1.03);kroom(c,t);k=ez((t-v)/.6);c.drawRect(skia.Rect.MakeXYWH(147,617,int(366*k),396),fill(0x7D2F45)) if k>0 else None
        char(c,lerp(720,420,ez((t-v+.5)/.6)),1720,1.4,KJ,dict(look=(.8,0) if t<v else (-.6,-.2),mouth='wave',sweat=1,walk=t*2 if v-.5<t<v+.1 else None,armR=((60,20),(120,30)) if t<v-.5 else None,armL=((-50,0),(-90,-40)) if t>v else None),t);T(c,'PUERTA CERRADA',560,1190,t-cue('seoul','puerta'),ORG,0,60) if t<v else None;T(c,'VENTANA CERRADA',420,1120,t-cue('seoul','ventana'),ORG,0,60)
    else:q=t-f;zoom(c,1+.05*q,540,1350);kroom(c,t);c.drawRect(skia.Rect.MakeXYWH(147,617,366,396),fill(0x7D2F45));sleep(c,t);fan(c,865,1640,1.15,t,ez(q));wind(c,760,1220,t,520,-1);T(c,'DIRECTO A LA CARA',540,1760,t-cue('seoul','directo'),RED,1,84)
def S_knock(c,t):
    n=cue('knock','Nadie')-.1;K=[cue('knock','toca'),cue('knock','Una'),cue('knock','Dos'),cue('knock','Dos')+.35]
    if t<n:
        zoom(c,1.02);grad(c,[0xBFA98A,0xE8D6B0,0xB99B78]);c.drawRect(skia.Rect.MakeXYWH(-200,1500,1500,700),fill(0x9A7048));c.drawLine(-200,1500,1300,1500,line(INK,11));h=any(0<=t-k<.16 for k in K);c.save();c.translate(6 if h else 0,0);rrect(c,560,620,400,900,8,0x98643F,13);rrect(c,610,680,300,320,4,0x865634,8);rrect(c,610,1060,300,390,4,0x865634,8);circ(c,605,1100,22,0xD9A441,8);c.restore()
        kk=60 if h else 0;char(c,330,1730,1.42,KM,dict(look=(.9,-.1),mouth='talk' if t>1 else 'flat',brow=-.6,armR=((50,0),(110+kk*.4,-60))),t);
        for i,(s,x,y) in enumerate((('TOC',760,790),('TOC',700,950),('TOC',840,1110),('TOC',740,1270))):T(c,s,x,y,t-K[i],YEL,0,96,-8+i*6)
    else:q=t-n;zoom(c,1+.06*q,540,1400);kroom(c,t,0);sleep(c,0,1);fan(c,865,1640,1.15,t);wind(c,760,1220,t,520,-1,.4,0xFFFFFF);T(c,'SILENCIO...',540,1760,t-cue('knock','contesta'),DRK,1,96)
def S_name(c,t):
    d=cue('name','Y')-.1;zoom(c,1+.03*t);grad(c,[0x12060C,0x8E1526,0x12060C]);circ(c,540,1010,430,0xE8E2D2,0);rays(c,540,1010,t,0xFF5A6A,.10);fan(c,540,1600,2.15,t)
    k=ez(t/.3);c.save();c.translate((1-k)*-1300,0);c.drawPath(poly([(-30,1450),(1110,1395),(1110,1775),(-30,1830)]),fill(0x1D1826))
    for a,b in((1450,1395),(1830,1775)):c.drawLine(-30,a,1110,b,line(0xF2EA1E,16))
    c.save();c.rotate(-2.76,540,1610);text(c,'MUERTE POR',540,1585,96,0xF2EA1E,16);text(c,'VENTILADOR',540,1690,104,0xF2EA1E,16);c.restore();c.restore();T(c,'DURANTE DÉCADAS',540,650,t-cue('name','décadas')+.1,ORG)
def S_theory(c,t):
    b=cue('theory','vacío')-.45;d=cue('theory','congelaban')-.4
    if t<b:
        zoom(c,1.02);grad(c,[0x0B1530,0x2F6A90,0x0B1530]);fan(c,540,1700,1.9,t,1.3)
        for i in range(9):q=(t*.6+i/9)%1;a=i*2.4;r=lerp(520,40,q);x,y=540+r*math.cos(a+q*3),1000+r*math.sin(a+q*3);circ(c,x,y,lerp(64,14,q),0x8CCBFF,7,.9);text(c,'O₂' if 0 else 'O2',x,y+16*(1-q*.7),46*(1-q*.75),INK) if q<.85 else None
        T(c,'¿SE COME EL OXÍGENO?',540,1700,t-cue('theory','oxígeno')+.3,RED,1);T(c,'TEORÍA 1',250,640,t-.1,ORG,0,58)
    elif t<d:q=t-b;zoom(c,1+.05*q);grad(c,[0x1A0F2A,0x5B3A7A,0x1A0F2A]);char(c,700,2080,2.2,KJ,dict(mouth='o',brow=-1.4,browup=1,eyes=1.15,look=(-.8,.3),armL=((-10,60),(50,20)),armR=((10,60),(-50,20)),armfront=(0,1)),t);[c.drawCircle(300,1230,60+((t*200+i*70)%280),line(0xD9C0FF,9,1-((t*200+i*70)%280)/280)) for i in range(4)];circ(c,300,1230,64,0x07040E,8);T(c,'¿UN VACÍO?',540,1640,t-cue('theory','vacío'),0x7C4FA3,1,104);T(c,'TEORÍA 2',250,640,q-.1,ORG,0,58)
    else:
        q=t-d;zoom(c,1+.04*q);grad(c,[0x0B2540,0x7FC4E8,0x0B2540]);char(c,540+math.sin(t*46)*4,2060,2.2,dict(KJ,skin=0xA9CDE8),dict(mouth='wave',brow=-1.4,lid=.2,armL=((-10,60),(50,20)),armR=((10,60),(-50,20)),armfront=(0,1)),t)
        r=random.Random(2)
        for i in range(40):x,y=r.random()*1080,(r.random()*H+t*160)%H;c.drawCircle(x+math.sin(t+i)*20,y,4+r.random()*9,fill(0xFFFFFF,.85))
        for i in range(9):x=60+i*120;shape(c,[(x-40,560),(x+40,560),(x,560+90+(i*53)%110)],0xDFF4FF,8)
        T(c,'¿CONGELADO?',540,1640,t-cue('theory','congelaban')+.1,0x2F7FB5,1,104);T(c,'TEORÍA 3',250,740,q-.1,ORG,0,58)
def S_news(c,t):
    p=cue('news','Un')-.15;g=cue('news','2006')-.6
    if t<p:zoom(c,1.03);kroom(c,t,0);ab=dict(KM,hairc=0xD5D5DA,browc=0xB5B5BC,shirt=0x7A5A9A);char(c,540,1980,1.95,ab,dict(mouth='talk',brow=.8,look=(0,0),armR=((60,10),(80,-110))),t);T(c,'¿COSA DE ABUELAS?',540,650,t-cue('news','abuelas')+.2,ORG)
    elif t<g:q=t-p;void(c,t,0x1A120A,0x5B4324);zoom(c,1+.03*q);newspaper(c,540,1130,1.12*pop(q/.4),'JUNGOE ILBO','Extraño daño',-4+(1-ez(q/.5))*50);T(c,'1927',540,1660,t-cue('news','1927'),RED,1,150,3)
    else:q=t-g;zoom(c,1+.03*q);grad(c,[0x3A2A08,0xD9861E,0x3A2A08]);rays(c,540,1100,t,0xFFF0B0,.18);k=pop(q/.3);c.save();c.translate(540,1130);c.scale(k,k);shape(c,[(0,-400),(430,330),(-430,330)],0xF2C94C,24);fan(c,0,300,.95,t);c.restore();T(c,'2006',540,640,t-cue('news','2006'),RED,1,130);T(c,'PELIGRO DEL VERANO',540,1620,t-cue('news','peligros'),DRK,1)
def S_timer(c,t):
    a=cue('timer','temporizador')-.3;zoom(c,1.02);kroom(c,t)
    if t<a:sleep(c,t);fan(c,865,1640,1.15,t);T(c,'NADIE DORMÍA SIN...',540,1760,t-cue('timer','nadie'),ORG)
    else:
        q=t-a;c.drawRect(skia.Rect.MakeXYWH(-200,0,1500,H),fill(0x0A1230,.55));k=pop(q/.3);c.save();c.translate(540,1130);c.scale(k,k);circ(c,0,0,340,0xF4F6F9,16)
        for i in range(12):an=i*math.pi/6;c.drawLine(270*math.cos(an),270*math.sin(an),310*math.cos(an),310*math.sin(an),line(INK,10))
        an=lerp(200,-90,cl(q/2.6));c.drawArc(skia.Rect.MakeXYWH(-240,-240,480,480),-90,an+90,False,line(RED,44));circ(c,0,0,150,ORG,12);c.drawLine(0,0,130*math.cos(math.radians(an)),130*math.sin(math.radians(an)),line(INK,22));c.restore();T(c,'TEMPORIZADOR',540,650,q-.1,ORG,0,96);T(c,'¡CLIC!',540,1640,t-cue('timer','apagara'),YEL,0,130,4)
def S_truth(c,t):
    n=cue('truth','No')-.08;s=cue('truth','solo')-.15;m=cue('truth','Los')-.1
    if t<n:grad(c,[0x0B1530,0x27507A,0x0B1530]);char(c,540,2050,2.1,KJ,dict(mouth='flat',browup=1,look=(math.sin(t*4)*.7,-.4)),t);T(c,'¿ES VERDAD?',540,1600,t-.05,YEL,0,120)
    elif t<s:q=t-n;shake(c,t,10*cl(1-q/.4));grad(c,[0x2A0410,0xD8263C,0x2A0410]);rays(c,540,1050,t*2,0xFFFFFF,.12);k=pop(q/.25);c.save();c.translate(540,1130);c.scale(k,k);text(c,'NO',0,150,460,0xFFFFFF,40);c.restore();T(c,'NO GASTA OXÍGENO',540,1580,t-cue('truth','gasta')+.1,DRK,1)
    elif t<m:zoom(c,1.03);grad(c,[0x06303A,0x2BA8A0,0x06303A]);fan(c,250,1720,1.5,t);wind(c,430,1170,t,560,1,1,0xFFFFFF);char(c,850,1740,1.35,KJ,dict(mouth='grin',look=(-.8,0),lid=.2),t);T(c,'SOLO MUEVE EL AIRE',540,680,t-cue('truth','mueve')+.1,GRN,1)
    else:q=t-m;zoom(c,1+.02*q);grad(c,[0xBFE0E8,0xF2F8FA,0xA8CCD8]);c.drawRect(skia.Rect.MakeXYWH(-200,1500,1500,700),fill(0x86AAB8));c.drawLine(-200,1500,1300,1500,line(INK,11));char(c,330,1740,1.45,DOC,dict(mouth='talk',look=(.6,0),armR=((60,40),(140,-10))),t);char(c,800,1740,1.4,dict(DOC,hair='bun',lash=1,seed=2.7),dict(mouth='flat',look=(-.6,0),brow=.4),t);T(c,'SIN PRUEBAS',540,680,t-cue('truth','pruebas')+.2,RED,1,110,-3,'x')
def S_cause(c,t):
    h=cue('cause','Seguramente')-.1;v=cue('cause','El')-.1
    if t<h:zoom(c,1.03);void(c,t);char(c,540,1980,2.0,KM,dict(mouth='wave',brow=-1,look=(.3,-.4)),t);T(c,'¿DE QUÉ MURIERON?',540,1600,t-cue('cause','murieron')+.4,YEL)
    elif t<v:
        q=t-h;zoom(c,1+.02*q);grad(c,[0x16060E,0x5B1830,0x16060E]);broken(c,540,1080,3.0+.25*max(0,math.sin(t*7)),t);p=[(-20,1500)]
        for i in range(5):x=i*250;p+=[(x+80,1500),(x+110,1440),(x+145,1590),(x+180,1380),(x+215,1530),(x+240,1500)]
        c.save();c.clipRect(skia.Rect.MakeXYWH(0,1200,W*cl(q/2.2),700));c.drawPath(poly(p,False),line(0x6FFFC0,14));c.restore();T(c,'EL CORAZÓN',540,680,t-cue('cause','corazón')+.1,RED,1,104)
    else:q=t-v;zoom(c,1+.04*q,540,1300);kroom(c,t,0);sleep(c,0,1);fan(c,865,1640,1.15,t);wind(c,760,1220,t,520,-1,.35,0xFFFFFF);T(c,'SOLO ESTABA AHÍ',540,1760,t-cue('cause','ahí')+.1,DRK,1,92)
def S_you(c,t):
    p=cue('you','Pero')-.1;a=cue('you','apaga');n=cue('you','no',1)-.1
    if t<p:zoom(c,1.03);kroom(c,t);sleep(c,t);fan(c,865,1640,1.15,t);T(c,'DUERME TRANQUILO',540,1760,t-cue('you','tranquilo')+.2,GRN,1)
    elif t<n:q=t-p;zoom(c,1.03+.05*q,540,1300);kroom(c,t);c.drawRect(skia.Rect.MakeXYWH(-200,0,1500,H),fill(0x02040E,.5*ez((t-a)/.5)));sleep(c,t);sp=1-ez((t-a)/1.0);fan(c,865,1640,1.15,a+(t-a)*sp if t>a else t,sp);T(c,'SE APAGÓ SOLO...',540,1760,t-a-.2,RED,1)
    else:
        q=t-n;zoom(c,1+.09*q);grad(c,[0,0x0A1024,0]);char(c,540,2230,2.6,dict(KM,shirt=0x05060C,skin=0x0B0D18,hairc=0x05060C,legs=0,hair='long',coat=0x05060C,sleeve=0x05060C,gown=0x05060C,scl=0x05060C,iris=0xFF4A5A,lidc=0x0B0D18,lash=0,browc=0x05060C),dict(noblink=1,mouth='none',look=(0,.3)),t);T(c,'NO ABRAS LOS OJOS',540,1600,t-cue('you','abras'),RED,1,100)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿QUÉ TE PROHIBÍAN?','ESCRÍBELO ABAJO',cue('cta','Escríbelo'))
    else:zoom(c,1.05,540,1400);kroom(c,t);sleep(c,t);fan(c,865,1640,1.15,t);wind(c,760,1220,t,520,-1);T(c,'DIME LA VERDAD',540,1760,t-r-.1,YEL,0,96)
_K='knock'
EV=[('hum','hook',0,3.2),('hum','seoul','pone',2.4),('knock',_K,'toca',0),('knock',_K,'Una',0),('knock',_K,'Dos',0),('knock',_K,'Dos',.35),('hum',_K,'Nadie',1.6),('boom','name','muerte',0),('sting','hook','no',0),('boom','hook','no',0),('click','timer','apagara',0),('boom','truth','No',0),('beatfx','cause','problema',0),('click','you','apaga',0),('sting','you','abras',0),('boom','you','abras',0)]
MU=dict(S=[196,220,233.08,293.66,311.13,392,440,466.16],seq=[0,3,None,4,3,None,1,None,2,3,None,5,None,4,3,None],beat=.42,drone=(49,49.4,98,146.8,155.6),pulse=1.1,drum=0)
