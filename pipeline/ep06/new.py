def ghost(c,x,y,s,p,t,a=1):
    glow(c,x,y-430*s,480*s,0xBFE0FF,.35*a)
    c.saveLayerAlpha(None,int(255*a)) if a<1 else c.save()
    char(c,x,y,s,CURVA,dict(dict(noblink=1,mouth='flat',lid=.15),**p),t);c.restore()
def S_hook(c,t):
    n=cue('hook','no')-.1;f=cue('hook','Al',1)-.1 if 0 else cue('hook','final')-.35
    if t<n:zoom(c,1+.05*t);road(c,t,.12);rain(c,t,.45);ghost(c,560,1660,1.2,dict(armR=((70,20),(160,-20)),look=(-.2,.2)),t);T(c,'¿ME LLEVAS?',540,1700,1,ORG,0,104,-4)
    elif t<f:q=t-n;shake(c,t,5);zoom(c,1+.05*q,740,1100);cabin(c,t,CURVA,dict(noblink=1,mouth='flat',look=(-.2,.1),lid=.1),dict(look=(.6,-.6),mouth='wave',brow=-1.2,sweat=1));rain(c,t,.2);T(c,'¡NO MIRES ATRÁS!',540,1600,q,RED,1,104,-4)
    else:q=t-f;void(c,t,0x120A06,0x5B3416);clock(c,540,1120,300,(12-q*9)%12,(60-q*200)%60);T(c,'¿DESDE CUÁNDO?',540,660,q-.15,YEL);T(c,'AL FINAL',540,1580,q-.5,RED,1,84,3)
def S_road(c,t):
    m=cue('road','Un')-.1
    if t<m:zoom(c,1.03);road(c,t,.9,.5*math.sin(t*.8));rain(c,t,.5);T(c,'ESPAÑA',540,630,t-.05,RED,0 or 1,130);T(c,'MEDIANOCHE',540,800,t-cue('road','medianoche'),ORG,0,74,2)
    else:cabin(c,t,None,None,dict(look=(math.sin(t*1.4)*.4,0),lid=.3,mouth='flat'))
def S_girl(c,t):
    f=cue('girl','Él')-.1;s=cue('girl','ella')-.15
    if t<f:
        k=ez((t-.2)/2.2);zoom(c,1+.10*k,760,1300);road(c,t,max(.05,.9-k),.25);ghost(c,790,lerp(1330,1620,k),lerp(.4,1.02,k),dict(look=(-.5,.1),armL=((-60,20),(-150,-20)) if t>1.4 else None),t);c.drawPath(poly([(200,2000),(600,1150),(1000,1150),(1000,2000)]),fill(0xFFF1B0,.12));rain(c,t,.5);T(c,'EMPAPADA',330,820,t-cue('girl','empapada'),WHT,0,72)
    elif t<s:q=t-f;shake(c,t,10*cl(1-q/.5));road(c,t,0);rain(c,t,.5);ghost(c,900,1640,1.0,dict(look=(-.8,.2)),t);car(c,lerp(-200,400,ez(q/.6)),1700,1.25,t);T(c,'¡FRENA!',540,760,q-.1,YEL,0,120)
    else:q=t-s;k=ez(q/.6);cabin(c,t,CURVA if k>.05 else None,dict(noblink=1,mouth='flat',look=(-.5,.2),lid=.2,hx=0),dict(look=(.7,-.4),mouth='smile'),wet=1);T(c,'SE SIENTA ATRÁS',540,1600,t-cue('girl','atrás')+.1,ORG)
def S_quiet(c,t):
    v=cue('quiet','Solo')-.1
    if t<v:cabin(c,t,CURVA,dict(noblink=1,mouth='flat',look=(0,.3),lid=.35),dict(look=(.8,-.5),mouth='talk',browup=.7),wet=1);bubble(c,'¿Tu nombre?',360,740,t-.2,60,-1) if t<cue('quiet','No',1)-.1 else bubble(c,'¿A dónde vas?',370,740,t-cue('quiet','No',1),58,-1);T(c,'. . .',790,900 if 0 else 760,t-.9,DRK,1,84)
    else:
        q=t-v;zoom(c,1+.04*q);grad(c,[0x0B1020,0x1F2E4E,0x0B1020]);ghost(c,540,2150,2.3,dict(look=(-.9,-.1),lid=.35,tilt=-5),t)
        for i in range(26):x=(i*137)%1080;y=(i*211+t*260*(1+i%3*.5))%H;c.drawLine(x,y,x-4,y+46,line(0xBFE0FF,7,.55));c.drawCircle(x,y+50,8,fill(0xBFE0FF,.6))
        T(c,'SOLO MIRA AFUERA',540,1600,t-cue('quiet','ventana')+.2,DRK,1)
def S_warn(c,t):
    u=cue('warn','Cuidado')-.1;f=cue('warn','Él')-.1;p=cue('warn','Cómo')-.15
    if t<u:zoom(c,1.2+.1*t,740,1200);cabin(c,t,CURVA,dict(noblink=1,mouth='o',look=(-.8,.1)),dict(look=(0,0)))
    elif t<f:q=t-u;zoom(c,1+.04*q);grad(c,[0x0B1020,0x32476E,0x0B1020]);ghost(c,540,2180,2.4,dict(mouth='talk',look=(0,0),lid=0),t);T(c,'CUIDADO CON LA CURVA',540,1580,q-.1,RED,1)
    elif t<p:
        q=t-f;shake(c,t,16*cl(1-q/1.2));road(c,t*.3,1-ez(q/.9),lerp(.1,1.1,ez(q/.7)));rain(c,t,.5);k=pop((q-.1)/.25);c.save();c.translate(270,900);c.scale(k,k);shape(c,[(0,-200),(215,170),(-215,170)],0xFFFFFF,12);c.drawPath(poly([(0,-200),(215,170),(-215,170)]),line(RED,34));c.drawPath(poly([(-40,120),(-46,10,10,0),(60,-14,40,-80)],False),line(INK,26));c.restore();T(c,'¡JUSTO A TIEMPO!',540,1640,t-cue('warn','justo'),YEL,0,96,-4)
    else:q=t-p;zoom(c,1+.05*q);cabin(c,t,None,None,dict(look=(.8,-.6),mouth='talk',brow=-1.1,browup=1,sweat=1,eyes=1.15));bubble(c,'¿Cómo lo sabías?',450,740,q,64,-1)
def S_reveal(c,t):
    e=cue('reveal','Porque')-.1;m=cue('reveal','maté')-.08
    if t<e:zoom(c,1.25+.2*t,740,1200);cabin(c,t,CURVA,dict(noblink=1,mouth='flat',look=(0,0)),dict(look=(.8,-.4),mouth='o'))
    else:
        q=t-e;shake(c,t,12*cl(1-(t-m)/.8) if t>m else 0);zoom(c,1+.04*q+(.2*pop((t-m)/.3) if t>m else 0),540,1050);grad(c,[0x0B1020,0x32476E,0x0B1020] if t<m else [0x24040B,0xB01A30,0x24040B]);rays(c,540,1050,t*3,0xFFD0A0,.14) if t>m else rain(c,t,.3)
        ghost(c,540,2180,2.4,dict(mouth='talk',look=(0,0),lid=0 if t>m else .2,eyes=1.2 if t>m else 1,tears=t>m,brow=.4 if t>m else -.3),t)
        if t>m:T(c,'ME MATÉ YO',540,1500,t-m,YEL,0,130,-4)
        if m-.03<t<m+.12:c.drawRect(skia.Rect.MakeXYWH(-W,-H,W*3,H*3),fill(0xFFFFFF,1-(t-m+.03)/.15))
def S_empty(c,t):
    v=cue('empty','vacío')-.25;g=cue('empty','Solo')-.1
    if t<g:zoom(c,1+.06*t,740,1250);a=1-ez((t-v+.3)/.5);cabin(c,t,None,None,dict(look=(.95,-.5),mouth='o',brow=-1.4,browup=1.2,eyes=1.25,sweat=1,noblink=1),wet=1);T(c,'¡VACÍO!',745,1180,t-v,RED,1,100)
    else:
        q=t-g;zoom(c,1+.05*q);grad(c,[0x2A1820,0x6A3A48,0x2A1820]);oval(c,540,1400,360,84,0x5FA9D8,12);oval(c,470,1380,120,20,0xD6F0FF,0,.6)
        for i in range(3):
            u=(t*.9+i/3)%1;y=lerp(640,1390,u*u);x=440+i*100;c.drawPath(poly([(x,y-50),(x+36,y+10,x,y+24),(x-36,y+10,x,y-50)]),fill(0x8CCBFF));c.drawPath(poly([(x,y-50),(x+36,y+10,x,y+24),(x-36,y+10,x,y-50)]),line(INK,7))
            if u<.35:c.drawOval(skia.Rect.MakeXYWH(x-u*340,1390-u*70,u*680,u*140),line(0xFFFFFF,6,1-u/.35))
        T(c,'SOLO AGUA',540,1610,q-.2,DRK,1,96)
def S_photo(c,t):
    e=cue('photo','Es')-.1;m=cue('photo','Murió')-.1
    if t<e:zoom(c,1.02);grad(c,[0x8A9A7A,0xC8D0B0,0x8A9A7A]);c.drawRect(skia.Rect.MakeXYWH(-200,1500,1500,700),fill(0x6E5A44));rrect(c,330,560,420,120,10,0x2F5A38,9);text(c,'CUARTEL',540,644,70,0xFFFFFF,10);char(c,840,1800,1.45,GUARD,dict(mouth='flat',look=(-.8,.2),armL=((-80,10),(-130,-90)),itemL=lambda c,x,y:(rrect(c,x-110,y-190,170,210,8,0xFFFFFF,9),rrect(c,x-94,y-174,138,150,4,0x8AA0B8,6))),t);char(c,215,1800,1.4,DRIVER,dict(mouth='wave',brow=-1,look=(.8,-.1),sweat=1),t);rrect(c,-60,1560,1200,500,20,0x7A5236,13)
    else:
        q=t-e;zoom(c,1+.03*q);void(c,t,0x100C14,0x3E3448);c.save();c.translate(540,1110);c.rotate(-4);k=pop(q/.3);c.scale(k,k);rrect(c,-330,-430,660,860,14,0xF6F2E8,13);rrect(c,-290,-390,580,640,6,0x7F94AC,9);c.save();c.clipRect(skia.Rect.MakeXYWH(-286,-386,572,632));char(c,0,830,1.75,dict(CURVA,skin=0xEFC8A6,iris=0x3A2A20),dict(mouth='smile',look=(0,0),noblink=1),0);c.restore();text(c,'¿? – ¿?' if 0 else 'E L L A',0,350,72,INK);c.restore()
        T(c,'ES ELLA',540,640,q-.1,RED,1,120) if t<m else (T(c,'MURIÓ HACE 3 AÑOS',540,640,t-m,RED,1),T(c,'EN ESA MISMA CURVA',540,1640,t-cue('photo','curva')+.4,DRK,1,76,2))
def S_friend(c,t):
    g=cue('friend','Pero')-.1
    if t<g:
        zoom(c,1.02);grad(c,[0x3A1E4A,0xC8643C,0x3A1E4A]);
        for i,(x,s) in enumerate(((180,BOY),(540,dict(KJ,skin=0xD9A878)),(900,dict(OTHER,legs=0x333A55)))):char(c,x,1780,1.35 if s.get('kid') else 1.25,s,dict(mouth='o' if i!=1 else 'talk',browup=1,look=([.8,0,-.8][i],-.1),armR=((60,-10),(110,-90)) if i==1 else None),t)
        shape(c,[(500,1790),(580,1790),(620,1700,540,1600+math.sin(t*10)*16),(460,1700,500,1790)],0xF2A03A,10);T(c,'AL PRIMO DE UN AMIGO',540,660,t-cue('friend','primo'),ORG)
    else:q=t-g;zoom(c,1+.02*q);grad(c,[0x24382A,0x5E8A5E,0x24382A]);char(c,540,2050,2.0,GUARD,dict(mouth='flat',brow=.6,look=(0,0),armL=((-90,20),(-150,-70)),armR=((90,20),(150,-70))),t);T(c,'DENUNCIAS: 0',540,1600,t-cue('friend','ni')+.1,RED,1,120,-3,'x')
def carriage(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);horse(c,330,30,.82,t,0xB08A62);c.drawLine(-20,-120,170,-170,line(INK,18));rrect(c,-330,-260,330,170,20,0x8A5A3A,11);shape(c,[(-350,-260),(-330,-420),(-60,-420),(-30,-260)],0xE8D8B0,10)
    for X in(-260,-60):
        circ(c,X,-50,76,0x6B4128,11);circ(c,X,-50,50,0xC9A477,7)
        for k in range(4):a=t*2+k*math.pi/4;c.drawLine(X-50*math.cos(a),-50-50*math.sin(a),X+50*math.cos(a),-50+50*math.sin(a),line(INK,9))
    c.restore()
def S_sweden(c,t):
    s=cue('sweden','En')-.1;d=cue('sweden','desapareció')-.1;n=cue('sweden','No')-.1;l=cue('sweden','La')-.1
    if t<s:grad(c,[0x120A06,0xB0701E,0x120A06]);rays(c,540,1050,t*4,0xFFF0B0,.2);ghost(c,540,2050,2.1,dict(look=(0,0)),t);T(c,'LO EXTRAÑO...',540,1560,t-.1,YEL,0,110,-4)
    elif t<n:
        q=t-s;zoom(c,1+.012*q);grad(c,[0x141A38,0x4A5A8A,0xC8D0E4],[0,.45,.7]);stars(c,t,.4);c.drawPath(poly([(-200,1330),(200,960),(520,1200),(820,900),(1300,1330)]),fill(0x7F90B8))
        for i in range(9):x=i*150-40;shape(c,[(x-80,1400),(x,1090),(x+80,1400)],0x2E4A4A,8);shape(c,[(x-38,1235),(x,1090),(x+38,1235),(x,1212,x-38,1235)],0xF4F8FF,0)
        c.drawRect(skia.Rect.MakeXYWH(-200,1400,1500,800),fill(0xE4ECF6));c.drawLine(-200,1400,1300,1400,line(INK,10));V=dict(DAD,coat=0x5A4630,sleeve=0x5A4630,lapel=0xB89A6A,dress=1,sombrero=0x3A2A20,tie=None)
        carriage(c,330,1700,1.0,t if q<2 else 2);char(c,200,1830,1.05,V,dict(look=(.8,-.1),mouth='o' if t>d else 'flat',browup=1),t);a=1-ez((t-d-.15)/.7);ghost(c,860,1800,1.1,dict(look=(-.7,0),armL=((-60,20),(-130,-20))),t,a) if a>.01 else None
        for i in range(36):x,y=(i*97+math.sin(t+i)*30)%1080,(i*173+t*130)%H;c.drawCircle(x,y,4+i%5,fill(0xFFFFFF,.85))
        T(c,'SUECIA, 1602',540,640,t-cue('sweden','Suecia'),0x1F6FB5,1,104);T(c,'DESAPARECIÓ',700,1080,t-d-.3,RED,1,78,4)
    elif t<l:q=t-n;void(c,t);car(c,540,1220,1.25,0);T(c,'NO HABÍA AUTOS',540,1560,q-.1,RED,1,78,-3,'x')
    else:
        q=t-l;v=cue('sweden','cambió')-.2;grad(c,[0x120A18,0x120A18])
        def A():grad(c,[0x141A38,0x6A7AAA,0xC8D0E4],None,1200);carriage(c,470,1070,1.05,t)
        def B():road(c,t,.9);rain(c,t,.4);car(c,480,1780,1.2,t)
        panel(c,0,1130,A);panel(c,1130,H,B) if t>v else text(c,'?',540,1640,380,0x3A2A44);c.drawLine(-20,1150,W+20,1110,line(INK,44));c.drawLine(-20,1150,W+20,1110,line(0xF2EA1E,16));T(c,'1602',250,640,q-.1,0x1F6FB5,1,90);T(c,'HOY',250,1280,t-v,RED,1,90,3);T(c,'LA MISMA HISTORIA',540,1130,t-cue('sweden','misma')+.1,YEL,0,80,-2)
def S_you(c,t):
    p=cue('you','fíjate')-.1
    if t<p:zoom(c,1+.03*t);road(c,t,.3,.2);rain(c,t,.5);ghost(c,650,1560,.95,dict(look=(-.4,.2),armL=((-60,20),(-140,-20))),t);T(c,'BAJO LA LLUVIA',540,700,t-cue('you','lluvia')+.2,ORG)
    else:q=t-p;zoom(c,1+.04*q,540,1500);road(c,t,0);rain(c,t,.4);fy=1500+math.sin(t*2)*18;c.save();c.translate(0,0);char(c,540,fy,3.3,CURVA,dict(noblink=1),t);c.restore();c.drawOval(skia.Rect.MakeXYWH(300,1690,480,70),fill(0,.5));T(c,'¿TOCAN EL SUELO?',540,1230,t-cue('you','pies')+.1,RED,1,92)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿EN QUÉ CURVA?','COMENTA TU PAÍS',cue('cta','Escríbelo'))
    else:road(c,t,.12);rain(c,t,.45);ghost(c,560,1660,1.2,dict(armR=((70,20),(160,-20)),look=(-.2,.2)),0);T(c,'¿ME LLEVAS?',540,1700,1,ORG,0,104,-4)
EV=[('rainfx','hook',0,0),('rainfx','road',0,0),('rainfx','girl',0,0),('engine','road',0,0),('engine','girl',0,0),('engine','quiet',0,0),('skid','girl','frena',0),('thunder','hook','no',0),('wail','quiet','ventana',0),('skid','warn','frena',0),('boom','reveal','maté',0),('sting','reveal','maté',0),('boom','empty','vacío',0),('drip','empty','agua',0),('drip','empty','agua',.55),('drip','empty','goteando',.1),('drip','empty','goteando',.7),('boom','photo','Es',0),('neigh','sweden','viajeros',0),('boom','sweden','desapareció',0),('thunder','you',0,.2),('rainfx','you',0,0),('sting','you','pies',0)]
MU=dict(S=[164.81,196,246.94,261.63,329.63,311.13,392,493.88],seq=[0,None,2,None,4,None,3,2,0,None,2,None,5,None,3,1],beat=.36,drone=(41.2,82.4,82.9,123.5,130.8),pulse=1.0,drum=0)
