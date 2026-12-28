def S_hook(c,t):
    y=cue('hook','Y')-.1;f=cue('hook','final')-.35
    if t<y:zoom(c,1+.05*t);forest(c,t);waves(c,540,1000,t*1.4,5,120,0xF2EA1E,520);pata(c,540,1760,1.5,dict(mouth='o',brow=-1.2,look=(0,0),hl=(-170,-560),hr=(170,-560)),t);T(c,'¿PIDE AUXILIO?',540,1610,1,ORG,0,100) if t<cue('hook','no')-.05 else T(c,'¡NO VAYAS!',540,1610,t-cue('hook','no')+.05,RED,1,108,-4)
    elif t<f:q=t-y;zoom(c,1+.12*q,540,1500);forest(c,t,60);[hoofprint(c,540,1880-i*130,1.7-i*.32,cl((q-i*.18)/.15)) for i in range(4)];T(c,'UNA SOLA PATA',540,1100,t-cue('hook','solo')+.1,ORG,0,96);T(c,'YA ES TARDE',540,1290,t-cue('hook','tarde')+.1,RED,1,84,3)
    else:q=t-f;void(c,t);k=pop(q/.35);c.save();c.translate(540,1120);c.scale(k,k);circ(c,0,0,300,0x1E5B45,14);text(c,'?',0,130,380,0xF2EA1E,30);c.restore();T(c,'¿A QUIÉN PROTEGE?',540,680,q-.15,YEL);T(c,'AL FINAL',540,1560,q-.5,RED,1,84,3)
def gun(c,x,y):c.save();c.translate(x,y);c.rotate(-60);rrect(c,-60,-16,120,34,8,0x6B4128,8);rrect(c,50,-12,230,20,4,0x5A6272,8);c.restore()
def S_monte(c,t):
    b=cue('monte','Un')-.1;zoom(c,1.03);forest(c,t,t*(30 if t<b else 90))
    if t<b:T(c,'COLOMBIA',540,640,t-.05,0xF2C94C,0,130);T(c,'TOLIMA',540,800,t-cue('monte','Tolima')+.1,0x1F4FA3,1,84,2)
    else:char(c,520,1740,1.4,CAZ,dict(walk=t*1.3,look=(math.sin(t*2)*.8,-.1),mouth='flat',armR=((60,30),(80,-40)),itemR=gun),t);T(c,'SOLO',800,760,t-cue('monte','solo'),RED,1,96)
def S_voz(c,t):
    e=cue('voz','Es')-.1;p=cue('voz','Le')-.1;zoom(c,1.03+.01*t);forest(c,t,200)
    if t<e:waves(c,900,1100,t*1.5,5,60,0xBFE6FF,520);char(c,400,1960,1.9,CAZ,dict(look=(.9,-.1),mouth='o',browup=1),t);T(c,'UN LAMENTO',540,1600,t-cue('voz','lamento')+.1,DRK,1,96)
    elif t<p:q=t-e;glow(c,540,1100,520,0xDDE8FF,.35);tree(c,250,1760,2.0,0x0F2F2E);pata(c,600,1760,1.45,dict(mouth='sad',brow=-1,look=(-.4,.1),tears=1),t);fog(c,t,1700,.5);fog(c,t+3,1760,.5);T(c,'PERDIDA',540,1620,t-cue('voz','perdida')+.1,ORG,0,96)
    else:pata(c,790,1740,1.2,dict(mouth='talk',brow=-.6,look=(-.8,0),hl=(-190,-420)),t);fog(c,t,1690,.5);char(c,290,1740,1.35,CAZ,dict(look=(.9,0),mouth='smile',lid=.15),t);bubble(c,'¿Me acompañas?',690,760,t-p-.2,62,1)
def S_follow(c,t):
    k=t/5;zoom(c,1.03);forest(c,t,300+t*120);c.drawRect(skia.Rect.MakeXYWH(-300,0,1700,H),fill(0x02080A,min(.5,.12*t)));pata(c,800,1660,.95,dict(mouth='smile',look=(.8,0),jump=None,lean=math.sin(t*5)*4),t);tree(c,(700-t*110)%1500-200,1790,2.4,0x0F2F2E);fog(c,t,1640,.6);char(c,320,1760,1.3,CAZ,dict(walk=t*1.5,look=(.9,0),mouth='flat',browup=.4),t);T(c,'MÁS ADENTRO',540,620,t-cue('follow','adentro')+.2,ORG,0,96);T(c,'MÁS LEJOS',540,1600,t-cue('follow','lejos')+.2,RED,1,84,3)
def S_reveal(c,t):
    m=cue('reveal','Tiene')-.1;z=cue('reveal','pezuña')-.35
    if t<m:q=t;k=ez((t-cue('reveal','él'))/1.0);c.save();c.translate(0,-k*420);forest(c,t,700);pata(c,540,1980,1.9,dict(mouth='flat',look=(0,.2),noblink=1),t);c.restore();T(c,'MIRA ABAJO...',540,1600,t-cue('reveal','abajo')+.2,DRK,1,92) if k<.95 else None
    else:
        shake(c,t,9*cl(1-(t-m)/.5));zoom(c,1+.10*pop((t-z)/.3) if t>z else 1,540,1500);grad(c,[0x2A0410,0xA01830,0x2A0410]);rays(c,540,1300,t*2,0xFFC0C0,.12);floor(c,1560,0x1B3B2C)
        shape(c,[(230,520),(850,520),(980,1010),(800,960),(660,1030),(520,960),(380,1030),(250,960),(100,1010)],0xE9E2D2,13);c.drawLine(540,1000,540,1400,line(INK,150));c.drawLine(540,1000,540,1400,line(PAT['skin'],124));shape(c,[(450,1370),(630,1370),(700,1580),(560,1580),(540,1500),(520,1580),(380,1580)],0x2A1E1C,13)
        T(c,'¡UNA SOLA PIERNA!',540,690,t-m,YEL,0,96,-4);T(c,'PEZUÑA',800,1330,t-z-.2,ORG,0,72,4)
def S_chase(c,t):
    s=cue('chase','lo')-.1
    if t<s:shake(c,t,12);grad(c,[0x120408,0xC81E34,0x120408]);rays(c,540,1000,t*4,0x120408,.3);pata(c,540,2010,2.1,dict(fang=1,mouth='grin',brow=1.4,noblink=1,hl=(-200,-500),hr=(200,-500)),t,FIE);T(c,'¡UNA FIERA!',540,1600,t-cue('chase','fiera')+.1,YEL,0,120,-4)
    else:zoom(c,1.03);forest(c,t,t*420);char(c,770+math.sin(t*3)*20,1740,1.2,CAZ,dict(walk=t*3,look=(-.9,-.1),mouth='o',brow=-1.4,browup=1,eyes=1.15,sweat=1,noblink=1,armL=((-90,-10),(-140,-140)),armR=((90,-10),(140,-140))),t);pata(c,280,1740,1.25,dict(fang=1,mouth='grin',brow=1.4,look=(.9,0),jump=t*1.6,lean=10,noblink=1,hl=(60,-520),hr=(210,-470)),t,FIE);T(c,'A SALTOS',540,1620,t-cue('chase','saltos')+.1,RED,1,110)
def axe(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rrect(c,-18,-30,36,480,10,0x8A5A34,11);shape(c,[(-26,-40),(40,-60),(190,-130),(230,0,190,140),(40,70),(-26,50)],0xB8C2CE,12);c.drawPath(poly([(196,-110),(222,0,196,120)],False),line(0xFFFFFF,10,.7));c.restore()
def machete(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);shape(c,[(-30,-300),(40,-330),(56,60),(-26,60)],0xC8D0DA,12);rrect(c,-34,60,80,150,14,0x4A2E22,11);c.restore()
def S_origin(c,t):
    a=cue('origin','Una')-.1;o=cue('origin','Por')-.1
    if t<a:
        q=t;void(c,t)
        for i,x in enumerate((230,540,850)):k=pop((q-.3-i*.35)/.3);c.save();c.translate(x,1120);c.scale(max(.01,k),max(.01,k));rrect(c,-140,-190,280,380,24,[ORG,GRN,0x7C4FA3][i],12);c.save();c.translate(0,150);c.scale(.42,.42);char(c,0,0,1,dict(CAZ,shirt=[0xB5452F,0xE8E2D0,0x4C7A9A][i],seed=i),dict(mouth='talk',noblink=1),t+i);c.restore();c.restore()
        T(c,'¿QUIÉN ERA?',540,690,t-.05,YEL,0,110);T(c,'3 VERSIONES' if 0 else 'MUCHAS VERSIONES',540,1560,t-cue('origin','distinto')+.3,DRK,1,80,3)
    elif t<o:
        q=t-a;h=cue('origin','cortó')-.1
        if t<h:zoom(c,1.03);grad(c,[0x1A0F0A,0x6B3A20,0x1A0F0A]);floor(c,1560,0x4A2E1E);pata0=dict(PAT,coat=0xE9E2D2,sleeve=0xE9E2D2,gown=0xE9E2D2,legs=PAT['skin'],shoe=PAT['skin']);char(c,790,1740,1.3,pata0,dict(mouth='sad',brow=-1.1,look=(-.8,0)),t);char(c,290,1740,1.38,dict(CAZ,shirt=0x7A2E2A),dict(mouth='flat',brow=1.3,look=(.8,0)),t);T(c,'CIEGO DE CELOS',540,680,t-cue('origin','celos')+.2,RED,1)
        else:q=t-h;shake(c,t,10*cl(1-q/.6));grad(c,[0x120408,0xC81E34,0x120408]);axe(c,470,1000,1.6,lerp(-60,28,ez(q/.25)));T(c,'CON UN HACHA',540,1600,t-cue('origin','hacha')+.2,YEL,0,104,-4)
    else:q=t-o;zoom(c,1+.03*q);grad(c,[0x0B1A18,0x2E6A50,0x0B1A18]);axe(c,320,960,1.1,-18+math.sin(t*3)*3);machete(c,770,1150,1.35,16+math.sin(t*3+1)*3);[c.drawLine(180,900+i*470,900,1370-i*470,line(INK,60)) or c.drawLine(180,900+i*470,900,1370-i*470,line(RED,38)) for i in(0,1) if q>.7];T(c,'LOS ODIA',540,1610,t-cue('origin','odia')+.1,RED,1,120)
def S_save(c,t):
    m=cue('save','meterte')-.1;e=cue('save','Ella')-.1
    if t<m:grad(c,[0x06301B,0x1E8A4D,0x06301B]);rays(c,540,1200,t*2,0xF2EA1E,.13);char(c,540,1980,1.95,CAZ,dict(mouth='talk',browup=1,look=(0,-.3),sweat=1),t);T(c,'¿CÓMO TE SALVAS?',540,1590,t-.05,GRN,1)
    elif t<e:zoom(c,1.03);forest(c,t,900,0);char(c,540,1640,1.15,CAZ,dict(mouth='wave',brow=-1,look=(-.6,0),sweat=1),t);v=cue('save','vacas')-.1;cow(c,lerp(1500,800,ez((t-v)/.4)),1830,1.15,t,-1);b=cue('save','bueyes')-.1;cow(c,lerp(-500,250,ez((t-b)/.4)),1690,.95,t+2);dog(c,lerp(-300,330,ez((t-cue('save','Perros')+.1)/.4)),1870,1.0,t,0xE8C08A,0x8A5A3A,0,1);T(c,'¡ENTRE ANIMALES!',540,690,t-cue('save','animales')+.1,GRN,1)
    else:zoom(c,1.03);forest(c,t,900,0);c.drawLine(560,1380,520,2000,line(INK,40));c.drawLine(560,1380,520,2000,line(0xF2EA1E,20));cow(c,230,1700,.95,t);dog(c,260,1860,.9,t,0xE8C08A,0x8A5A3A,0,1);pata(c,830,1740,1.2,dict(mouth='wave',fang=1,brow=1.2,look=(-.9,.1),hl=(-60,-300)),t,FIE);T(c,'NO CRUZA',540,700,t-cue('save','no')+.1,RED,1,110,-3,'x')
def stump(c,x,y,s):c.save();c.translate(x,y);c.scale(s,s);rrect(c,-70,-90,140,100,10,0x6B4A38,11);oval(c,0,-90,72,24,0xD9B080,9);c.drawOval(skia.Rect.MakeXYWH(-36,-102,72,24),line(0x9A7048,5));c.restore()
def S_protect(c,t):
    n=cue('protect','En')-.1;m=cue('protect','mata')-.4;p=cue('protect','Para')-.1;s=cue('protect','Es',1)-.1
    if t<n:grad(c,[0x120A06,0xB0701E,0x120A06]);rays(c,540,1050,t*4,0xFFF0B0,.2);pata(c,540,2010,2.0,dict(mouth='flat',look=(0,0),noblink=1),t);T(c,'NADIE LO CUENTA',540,1600,t-.2,YEL)
    elif t<m:q=t-n;zoom(c,1.03);forest(c,t,1200,0);[stump(c,x,y,1.1) for x,y in((180,1560),(860,1600),(900,1830),(140,1850))];char(c,480,1760,1.3,dict(CAZ,shirt=0xB5452F),dict(mouth='flat',brow=.8,look=(.6,.2),armR=((80,-20),(110,-130+math.sin(t*8)*50)),itemR=lambda c,x,y:axe(c,x,y-60,.6,12)),t);T(c,'AL QUE TALA',540,700,t-cue('protect','tala')+.1,RED,1,104)
    elif t<p:q=t-m;zoom(c,1.03);forest(c,t,1400);char(c,300,1740,1.35,CAZ,dict(mouth='flat',brow=1,look=(.8,0),armR=((80,-10),(130,-60)),itemR=lambda c,x,y:gun(c,x,y)),t);pata(c,820,1740,1.15,dict(fang=1,mouth='flat',brow=1.4,look=(-.9,0),noblink=1),t,FIE);T(c,'Y AL QUE MATA',540,690,t-cue('protect','mata')+.1,RED,1,104)
    elif t<s:void(c,t);pata(c,540,1960,1.9,dict(mouth='sad',brow=-.8,look=(0,.2)),t);T(c,'¿UN MONSTRUO?',540,1600,t-cue('protect','monstruo')+.1,DRK,1,100)
    else:q=t-s;zoom(c,1+.05*q);forest(c,t,200);glow(c,540,1200,640,0x8CFFB0,.4);rays(c,540,1150,t*2,0xBFFFD0,.12);pata(c,540,1760,1.55,dict(mouth='smile',look=(0,0),hl=(-200,-430),hr=(200,-430)),t);[c.drawCircle((i*173+math.sin(t+i)*50)%1080,1700-((t*90+i*130)%1000),9,fill(0xD8FF9A,.8)) for i in range(18)];T(c,'ES LA SELVA',540,1630,t-cue('protect','selva')+.1,GRN,1,120)
def S_you(c,t):
    b=cue('you','busca')-.1;r=cue('you','corre')-.1
    if t<r:zoom(c,1+.04*t,540,1500);forest(c,t,60);hoofprint(c,400,1650,2.0);T(c,'¿Y LA OTRA?',540,1100,t-b,ORG,0,110);text(c,'?',720,1740,220*pop((t-b-.2)/.3),0xF2EA1E,22) if t>b+.2 else None
    else:q=t-r;shake(c,t,10);forest(c,t,t*300);pata(c,540,2060,2.1,dict(fang=1,mouth='grin',brow=1.4,noblink=1,hl=(-200,-500),hr=(200,-500)),t,FIE);T(c,'¡CORRE!',540,1600,q+.05,RED,1,150,-4)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿Y EN TU PAÍS?','ESCRÍBELO ABAJO',cue('cta','Escríbelo'))
    else:forest(c,t);waves(c,540,1000,t*1.4,5,120,0xF2EA1E,520);pata(c,540,1760,1.5,dict(mouth='o',brow=-1.2,hl=(-170,-560),hr=(170,-560)),0);T(c,'¿PIDE AUXILIO?',540,1610,1,ORG,0,100)
EV=[('crick',0,0),('wail','hook',0,.1),('boom','hook','no',0),('wail','voz','lamento',-.2),('boom','reveal','Tiene',0),('sting','reveal','sola',0),('boom','chase','fiera',0),('knock','chase','saltos',0),('knock','chase','saltos',.35),('knock','chase','saltos',.7),('slash','origin','cortó',0),('boom','origin','cortó',.1),('bark','save','Perros',0),('moo','save','vacas',0),('chop','protect','tala',0),('chop','protect','tala',.6),('boom','protect','Es',0,1),('boom','you','corre',0),('sting','you','corre',0)]
MU=dict(S=[146.83,174.61,196,220,261.63,293.66,349.23,440],seq=[0,2,None,3,None,4,2,None,1,None,3,2,0,None,None,2],beat=.33,drone=(73.4,73.8,110,146.8,155.6),pulse=.95,drum=1)
