def scn(c,t,x=640,s=1.25,tk=1):
    alley(c,t);tanque(c,x+40,1560,1.05,t) if tk else None
def S_hook(c,t):
    n=cue('hook','No',1)-.1;f=cue('hook','final')-.35
    if t<n:zoom(c,1+.05*t,540,1100);scn(c,t);glow(c,560,1100,520,0xDDE8FF,.3);char(c,560,1840,1.6,SIG,dict(back=1,armR=((90,-20),(70,-170))),t);comb(c,690,1040+math.sin(t*4)*60);T(c,'¿QUIÉN ES?',540,1630,1,ORG,0,104) if t<cue('hook','no')-.05 else T(c,'¡NO LA LLAMES!',540,1630,t-cue('hook','no')+.05,RED,1,110,-4)
    elif t<f:q=t-n;shake(c,t,5);zoom(c,1+.10*q,540,900);grad(c,[0x120408,0x8E1526,0x120408]);rays(c,540,1000,t*2,0,.25);char(c,540,2150,2.4,SIG,dict(back=1),t);T(c,'NO LE VEAS LA CARA',540,1610,q-.1,YEL)
    else:q=t-f;void(c,t);k=pop(q/.35);c.save();c.translate(540,1120);c.scale(k,k);circ(c,0,0,300,0xF2B632,14);rrect(c,-150,-70,300,140,50,0xFFFFFF,13);[c.drawLine(-90+i*60,-66,-90+i*60,66,line(INK,8)) for i in range(4)];c.drawLine(-146,0,146,0,line(INK,10));c.restore();T(c,'¿QUÉ HAY QUE MORDER?',540,690,q-.15,YEL);T(c,'AL FINAL',540,1560,q-.5,RED,1,84,3)
def S_night(c,t):
    b=cue('night','Un')-.1;zoom(c,1.03);alley(c,t)
    if t<b:T(c,'GUATEMALA',540,640,t-.05,0x4FA3D8,1,108);T(c,'DE MADRUGADA',540,800,t-cue('night','madrugada'),ORG,0,74,2)
    else:char(c,480+math.sin(t)*20,1740,1.4,MUJ,dict(walk=t*1.2,mouth='grin',lid=.25,look=(math.sin(t*2)*.7,0)),t);[c.drawPath(poly([(760+i*70,900-((t*120+i*90)%260)),(730+i*70,860-((t*120+i*90)%260),760+i*70,850-((t*120+i*90)%260)),(790+i*70,860-((t*120+i*90)%260),760+i*70,900-((t*120+i*90)%260))]),fill(0xE8506A,.9)) for i in range(3)];T(c,'MUJERIEGO',540,1610,t-cue('night','mujeriego')+.2,0xF08FB0,0,96);T(c,'Y SOLO',760,700,t-cue('night','solo'),RED,1,76,3)
def S_woman(c,t):
    p=cue('woman','peine')-.4
    if t<p:zoom(c,1.02+.03*t,620,1200);scn(c,t,620);glow(c,640,1150,480,0xDDE8FF,.35);char(c,640,1790,1.4,SIG,dict(back=1,armR=((80,-20),(60,-160))),t);comb(c,770,1080+math.sin(t*4)*50);T(c,'DE BLANCO',540,680,t-cue('woman','blanco')+.1,WHT,0,96);T(c,'PELO LARGUÍSIMO',540,1640,t-cue('woman','larguísimo')+.3,DRK,1)
    else:q=t-p;grad(c,[0x3A2A08,0xB0701E,0x3A2A08]);rays(c,540,1080,t*3,0xFFF0B0,.25);c.save();c.translate(540,1060);c.rotate(-10+math.sin(t*3)*4);c.scale(3.4*pop(q/.3),3.4*pop(q/.3));comb(c,0,0);c.restore();T(c,'PEINE DE ORO',540,1500,q-.2,YEL,0,110)
def S_walk(c,t):
    s=cue('walk','Solo')-.1;g=cue('walk','sigue')-.35;w=cue('walk','Siempre')-.1
    if t<s:zoom(c,1.03);scn(c,t,820);char(c,820,1740,1.25,SIG,dict(back=1),t);char(c,290,1760,1.4,MUJ,dict(mouth='grin',lid=.2,look=(.9,0)),t);bubble(c,'¡Hola, preciosa!',400,740,t-.2,60,-1);T(c,'NO CONTESTA',740,1620,t-cue('walk','no')+.1,DRK,1,76)
    elif t<g:q=t-s;zoom(c,1.03+.03*q,560,1100);alley(c,t);char(c,540,1840,1.6,SIG,dict(back=1,armR=((110,-30),(170,-150+math.sin(t*7)*40))),t);T(c,'«VEN»',820,760,t-cue('walk','seña')+.2,0xF08FB0,0,96,6)
    else:q=t-g;alley(c,t);c.drawRect(skia.Rect.MakeXYWH(-300,0,1700,H),fill(0x02040E,min(.45,.1*q)));char(c,770,1640,1.0,SIG,dict(back=1,walk=t*1.3),t);char(c,300,1780,1.35,MUJ,dict(walk=t*1.4,look=(.9,0),mouth='smile',lid=.2),t);T(c,'LA SIGUE',540,690,q-.3,ORG,0,96);T(c,'SIEMPRE DE ESPALDAS',540,1860 if 0 else 1610,t-w,RED,1)
def S_edge(c,t):
    b=cue('edge','Está')-.1;zoom(c,1.03+.02*t);cliff(c,t);char(c,400,1500 if t>=0 else 0,1.15,MUJ,dict(mouth='wave' if t>b else 'flat',look=(.8,.9 if t>b else 0),brow=-1,browup=1,sweat=t>b),t);T(c,'NO HAY CASAS',540,1700,t-cue('edge','no')+.1,DRK,1,92) if t<b else T(c,'¡UN BARRANCO!',540,1700,t-b-.2,RED,1,110)
def S_turn(c,t):
    m=cue('turn','cara')-.12;k=cl((t-.3)/max(.1,m-.5))
    if t<m:zoom(c,1+.12*t,540,900);grad(c,[0x070B1E,0x2A3A66,0x070B1E]);char(c,540,2150,2.4,SIG,dict(back=1,tilt=-6*k,lean=math.sin(t*2)*2),t);T(c,'SE DA LA VUELTA...',540,1610,t-.4,DRK,1)
    else:
        q=t-m;shake(c,t,16*cl(1-q/.9));grad(c,[0x24040B,0xC81E34,0x24040B]);rays(c,540,950,t*4,0xFFD0A0,.18);zoom(c,1+.10*pop(q/.25)+.03*q,540,900);siguanaba(c,540,2150,1.9,dict(m=1,armL=((-110,-20),(-190,-150)),armR=((110,-20),(190,-150))),t);T(c,'¡CARA DE CABALLO!',540,1610,q-.1,YEL,0,96,-4)
        if q<.12:c.drawRect(skia.Rect.MakeXYWH(-W,-H,W*3,H*3),fill(0xFFFFFF,1-q/.12))
def S_fall(c,t):
    o=cue('fall','Otros')-.1
    if t<o:shake(c,t,7);grad(c,[0x120A2A,0x5B3A9A,0x120A2A]);[c.drawPath(poly([(540+math.cos(a/6+t*3)*a*9,1000+math.sin(a/6+t*3)*a*9) for a in range(6,70)],False),line(0xB79CF0,14,.6))];char(c,540,1990,2.0,MUJ,dict(mouth='o',brow=-1.4,browup=1.2,eyes=1.3,noblink=1,look=(math.sin(t*14)*.6,math.cos(t*14)*.6),sweat=1,armL=((-60,-60),(-40,-190)),armR=((60,-60),(40,-190))),t);T(c,'SE VUELVEN LOCOS',540,1610,t-cue('fall','locos')+.1,0x7C4FA3,1,110)
    else:
        q=t-o;grad(c,[0x24304E,0x101830,0x04060E]);[c.drawPath(poly([(sg*0+(0 if sg<0 else 1080),0)]+[((0 if sg<0 else 1080)-sg*(120+(i%2)*90),i*260-((t*900)%520)) for i in range(11)]+[((0 if sg<0 else 1080),2400)]),fill(0x5A4A3E)) for sg in(-1,1)]
        k=min(1,q/1.6);c.save();c.translate(540,lerp(800,1300,k));c.rotate(q*260);c.scale(lerp(1.1,.25,k),lerp(1.1,.25,k));char(c,0,400,1,MUJ,dict(mouth='o',eyes=1.2,noblink=1,armL=((-90,-20),(-150,-130)),armR=((90,-20),(150,-130))),t);c.restore();T(c,'AL VACÍO',540,680,t-cue('fall','vacío')+.3,RED,1,120)
def S_voice(c,t):
    i=cue('voice','En')-.1;v=cue('voice','Su',1)-.1;p=cue('voice','Para')-.1;ES=dict(SIG,hairc=0x5A3020,coat=0x3E9B8A,sleeve=0x3E9B8A,gown=0x3E9B8A)
    if t<i:grad(c,[0x120408,0x8E1526,0x120408]);rays(c,540,1050,t*4,0,.25);c.save();char(c,540,2150,2.4,SIG,dict(back=1),t);c.restore();T(c,'ALGO PEOR...',540,1610,t-.1,YEL,0,110)
    elif t<p:zoom(c,1.03);alley(c,t+3);char(c,300,1760,1.4,MUJ,dict(mouth='smile',look=(.8,0),browup=.7),t);a=.5+.5*math.sin(t*3);char(c,780,1760,1.35,ES,dict(mouth='smile' if t<v else 'talk',look=(-.7,0)),t);c.saveLayerAlpha(None,int(120*cl((t-i-1)/.8)*a));horsehead(c,780,1760-640*1.35,1.2,t,1);c.restore();T(c,'IMITA A TU PAREJA',540,690,t-cue('voice','imita')+.1,ORG);T(c,'SU FIGURA',300,1590,t-cue('voice','figura')+.1,DRK,1,64);T(c,'SU VOZ',790,1610,t-v,0x7C4FA3,1,72,3)
    else:q=t-p;zoom(c,1+.06*q);alley(c,t);c.drawRect(skia.Rect.MakeXYWH(-300,0,1700,H),fill(0x120408,.5));siguanaba(c,770,1900,1.35,dict(m=0,armL=((-90,20),(-190,10))),t);char(c,300,1800,1.45,MUJ,dict(mouth='smile',lid=1,noblink=1,tilt=6),t);T(c,'PARA QUE CONFÍES',540,1640,q,RED,1)
def cross(c,x,y,s,f=0xF2C22E):c.save();c.translate(x,y);c.scale(s,s);rrect(c,-34,-190,68,400,12,f,12);rrect(c,-130,-100,260,68,12,f,12);c.drawRect(skia.Rect.MakeXYWH(-28,-94,56,56),fill(f));c.restore()
def S_save(c,t):
    m=cue('save','Muerde')-.1;y=cue('save','Y')-.1;q2=cue('save','muerde',1)-.1
    if t<m:grad(c,[0x06301B,0x1E8A4D,0x06301B]);rays(c,540,1200,t*2,0xF2EA1E,.13);char(c,540,1990,2.0,MUJ,dict(mouth='wave',browup=1,look=(0,-.3),sweat=1),t);T(c,'¿CÓMO TE SALVAS?',540,1600,t-.05,GRN,1)
    elif t<y:grad(c,[0x0E2A4A,0x3E7FC0,0x0E2A4A]);rays(c,540,1100,t,0xFFFFFF,.12);k=pop((t-m)/.25);cross(c,350,1080,1.35*k);k2=pop((t-cue('save','medalla')+.1)/.25);circ(c,760,1130,150*max(k2,.01),0xF2C22E,12);(c.drawArc(skia.Rect.MakeXYWH(620,640,280,380),20,-220,False,line(INK,20)),cross(c,760,1130,.5,0xFFF2C0)) if k2>.5 else None;T(c,'MUERDE UNA CRUZ',540,1540,t-m-.05,WHT,0)
    else:grad(c,[0x3A2408,0xD98A2A,0x3A2408]);rays(c,540,1100,t,0xFFFFFF,.12);char(c,540,2040,2.1,MUJ,dict(mouth='grin',brow=1.1,noblink=1,look=(0,0)),t);c.save();c.translate(540,880);c.rotate(90);c.scale(1.15,1.15);k=ez((t-q2)/.3);c.translate(0,lerp(-900,110,k));shape(c,[(-30,-300),(40,-330),(56,60),(-26,60)],0xC8D0DA,12);rrect(c,-34,60,80,150,14,0x4A2E22,11);c.restore();T(c,'O TU MACHETE',540,1600,t-q2,RED,1,110)
def ship(c,x,y,s,t):
    c.save();c.translate(x,y+math.sin(t*2)*12);c.rotate(math.sin(t*1.6)*2);c.scale(s,s);shape(c,[(-330,-120),(330,-160),(230,40),(-240,40)],0x7A4A2C,13)
    for X,h in((-150,470),(110,540)):c.drawLine(X,-130,X,-h-60,line(INK,30));c.drawLine(X,-130,X,-h-60,line(0x5E3820,16));shape(c,[(X-130,-h),(X+130,-h),(X+170,-h/2,X+120,-180),(X-120,-180),(X-90,-h/2,X-130,-h)],0xF6F0DC,11);rrect(c,X-14,-h+40,28,190,3,RED,0);rrect(c,X-70,-h+110,140,28,3,RED,0)
    c.restore()
def S_origin(c,t):
    s=cue('origin','Cuando')-.1;l=cue('origin','Los',1)-.1;p=cue('origin','Así')-.1;n=cue('origin','la',1)-.1
    if t<s:grad(c,[0x120A06,0xB0701E,0x120A06]);rays(c,540,1050,t*4,0xFFF0B0,.2);horsehead(c,540,1050,1.35,t);T(c,'EL DETALLE',540,1590,t-.2,YEL,0,110)
    elif t<p:
        zoom(c,1.02);grad(c,[0x5AA8D8,0xBFE6F2,0xF4E6C0],[0,.5,.7]);c.drawRect(skia.Rect.MakeXYWH(-200,1330,1500,800),fill(0x2F7FB5));c.drawLine(-200,1330,1300,1330,line(INK,11));k=ez((t-s)/2);ship(c,lerp(-200,330,k),1420,.95,t)
        for i in range(6):c.drawPath(poly([(i*220-(t*60)%220,1480+(i%2)*60),(i*220+50-(t*60)%220,1455+(i%2)*60,i*220+100-(t*60)%220,1480+(i%2)*60)],False),line(0xBFE6FF,8))
        shape(c,[(560,2000),(640,1640),(860,1560,1300,1540),(1300,2000)],0xE8CF96,12)
        if t<l:T(c,'SIN CABALLOS',540,690,t-cue('origin','no')+.1,RED,1,104,-3,'x')
        else:horse(c,lerp(1300,780,ez((t-l)/.6)),1800,.95,t);T(c,'LOS TRAJERON ELLOS',540,690,t-l,GRN,1)
    elif t<n:q=t-p;void(c,t);zoom(c,1+.03*q);circ(c,520,1060,360,0xDDF2F4,0,.95);c.save();c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeXYWH(160,700,720,720)),skia.ClipOp.kIntersect,True);horsehead(c,520,1040,1.25,t);c.restore();c.drawLine(780,1320,960,1520,line(INK,100));c.drawLine(780,1320,960,1520,line(0x8A5A34,72));c.drawCircle(520,1060,360,line(INK,56));c.drawCircle(520,1060,360,line(0xC8CDD6,32));T(c,'ES UNA PISTA',540,1610,t-cue('origin','pista')+.1,ORG,0,110)
    else:q=t-n;zoom(c,1.03);void(c,t,0x120A06,0x5B3416);c.drawLine(120,1200,960,1200,line(INK,40));c.drawLine(120,1200,960,1200,line(0xE9D9B0,22));circ(c,360,1200,40,RED,10);ship(c,360,1090,.42,t);k=pop((t-cue('origin','nació')+.1)/.3);circ(c,740,1200,max(.1,40*k),GRN,10);horsehead(c,740,930,.6*max(k,.01),t);T(c,'CONQUISTA',290,1340,q,RED,1,50);T(c,'LA LEYENDA',780,1340,t-cue('origin','nació'),GRN,1,50);T(c,'NACIÓ DESPUÉS',540,1590,t-cue('origin','después')+.1,YEL,0,104)
def S_you(c,t):
    v=cue('you','no')-.1;n=cue('you','no',1)-.1;zoom(c,1+.03*t,540,1100);alley(c,t);ES=dict(SIG,hairc=0x5A3020,coat=0x3E9B8A,sleeve=0x3E9B8A,gown=0x3E9B8A);char(c,560,1760,1.5,ES,dict(back=1,walk=t*1.1 if t<n else None),t)
    T(c,'NO VOLTEA...',540,1640,t-v,DRK,1,92) if t<n else T(c,'¡NO LA SIGAS!',540,1640,t-n,RED,1,110,-4)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿CÓMO LA LLAMAN?','DIME TU PAÍS',cue('cta','Escríbelo'))
    else:zoom(c,1);scn(c,t);glow(c,560,1100,520,0xDDE8FF,.3);char(c,560,1840,1.6,SIG,dict(back=1,armR=((90,-20),(70,-170))),t);comb(c,690,1040+math.sin(t*4)*60);T(c,'¿QUIÉN ES?',540,1630,1,ORG,0,104)
EV=[('crick',0,0),('drip','hook',0,.2),('drip','hook',0,1.1),('boom','hook','no',0),('drip','woman','agua',0),('sting','edge','borde',0),('boom','turn','cara',0),('sting','turn','cara',0),('neigh','turn','cara',.05,0,.45),('wail','fall','vacío',0),('boom','voice','peor',0),('whistfar','voice','imita',9),('ting','save','Muerde',0),('ting','save','medalla',0),('slash','save','machete',0),('waves','origin',0,0),('neigh','origin','Los',.2,1),('boom','origin','nació',0),('boom','you','no',0,1),('sting','you','no',0,1)]
EV=[e for e in EV if e[0]!='whistfar']
MU=dict(S=[164.81,174.61,207.65,220,246.94,329.63,349.23,440],seq=[0,None,2,3,None,2,1,0,None,4,3,None,2,None,1,0],beat=.37,drone=(41.2,82.4,82.9,123.5,130.8),pulse=1.05,drum=1)
