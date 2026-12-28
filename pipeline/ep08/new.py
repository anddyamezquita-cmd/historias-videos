def S_hook(c,t):
    q0=cue('hook','y')-.1;n=cue('hook','no')-.08;f=cue('hook','Hay')-.1
    if t<q0:zoom(c,1+.05*t);blocks(c,t,1);volgaf(c,540,lerp(1500,1780,ez(t/1.6)),lerp(.9,1.5,ez(t/1.6)),t);T(c,'¿AUTO NEGRO?',540,680,1,ORG,0,110)
    elif t<f:q=t-q0;shake(c,t,9*cl(1-(t-n)/.5) if t>n else 0);carwin(c,SOM,dict(look=(0,0)),t,ez(q/.8));bubble(c,'¿Qué hora es?',620,560,q-.3,66,-1) if t<n else T(c,'¡NO RESPONDAS!',540,1400,t-n,RED,1,110,-4)
    else:q=t-f;void(c,t);k=pop(q/.35);c.save();c.translate(540,1120);c.scale(k,k);rrect(c,-380,-170,760,340,60,0xFFFFFF,14);shape(c,[(-160,164),(-60,164),(-190,280)],0xFFFFFF,14);c.drawRect(skia.Rect.MakeXYWH(-168,140,120,24),fill(0xFFFFFF));text(c,'« ? ? ? »',0,50,150,0xD8263C);c.restore();T(c,'1 FRASE TE SALVA',540,700,q-.15,YEL);T(c,'AL FINAL',540,1570,t-cue('hook','final'),RED,1,84,3)
def S_poland(c,t):
    d=cue('poland','De')-.1;zoom(c,1.03);blocks(c,t,0,t*20)
    if t<d:
        for x,s,p in((230,NIN,0),(560,NIA,1),(870,dict(NIN,shirt=0x2BA85A,hairc=0x2A1B18,seed=1.4),2)):char(c,x,1740-abs(math.sin(t*4+p))*50,1.3,s,dict(mouth='grin',look=(math.sin(t*2+p)*.7,-.2),armL=((-70,-10),(-100,-110)),armR=((70,-10),(100,-110))),t)
        circ(c,400+math.sin(t*3)*160,1660-abs(math.sin(t*4))*130,62,RED,10);T(c,'POLONIA',540,650,t-.05,RED,1,130);T(c,'AÑOS 60',540,810,t-cue('poland','sesenta')+.2,WHT,0,84,2)
    else:
        q=t-d;shake(c,t,4)
        for x,s,p in((230,NIN,0),(560,NIA,1),(870,dict(NIN,shirt=0x2BA85A,hairc=0x2A1B18,seed=1.4),2)):char(c,x-max(0,t-cue('poland','corren'))*500,1740,1.3,s,dict(mouth='o',brow=-1.4,browup=1,eyes=1.15,noblink=1,look=(.9,0),walk=t*3 if t>cue('poland','corren') else None,sweat=1),t)
        T(c,'¡YA VIENE!',540,680,t-cue('poland','grita')+.1,YEL,0,130,-4)
def S_car(c,t):
    a=cue('car','Un')-.1;j=cue('car','Algunos')-.1
    if t<a:zoom(c,1+.06*t);blocks(c,t,1);volgaf(c,540,1780,1.55,t);T(c,'LA VOLGA NEGRA',540,680,t-cue('car','Volga')+.1,RED,1,100)
    elif t<j:q=t-a;zoom(c,1.03);blocks(c,t,1,t*160);volga(c,540,1740,1.4,t,1);T(c,'CORTINAS BLANCAS',540,690,t-cue('car','cortinas')+.1,WHT,0);[c.drawPath(poly([(x,1080),(x-30,1200),(x,1330)],False),line(YEL,16)) for x in(430,680)] if t>cue('car','cortinas') and 0 else None
    else:q=t-j;zoom(c,1+.05*q,540,1600);blocks(c,t,1);volgaf(c,540,1700,1.55,t);rrect(c,400,1640,280,110,12,0xFFFFFF,12);text(c,'?',540,1732,100,RED);T(c,'SIN PLACAS',540,690,t-cue('car','no')+.1,RED,1,110,-3,'x')
def S_kids(c,t):
    n=cue('kids','Y')-.1;zoom(c,1+.04*t);blocks(c,t,1)
    if t<n:volga(c,lerp(1600,560,ez(t/.8)),1740,1.4,t,1);char(c,140,1790,1.1,NIN,dict(mouth='o',brow=-1.4,browup=1,eyes=1.15,noblink=1,look=(.9,-.1),sweat=1),t);T(c,'SE LOS LLEVABA',540,690,t-cue('kids','llevaba')+.1,RED,1)
    else:q=t-n;volga(c,560+q*q*420,1740,1.4,t,1);circ(c,190,1740,62,RED,10);c.drawOval(skia.Rect.MakeXYWH(120,1795,140,22),fill(0,.4));T(c,'NADIE LOS VEÍA MÁS',540,690,t-cue('kids','nadie')+.1,DRK,1)
def S_who(c,t):
    P=[cue('who','que')-.15,cue('who','vampiro')-.35,cue('who','diablo')-.7]
    if t<P[0]:carwin(c,SOM,dict(look=(0,0)),t,ez(t/.9));T(c,'¿QUIÉN CONDUCÍA?',540,1410,t-.1,YEL)
    else:i=max(j for j in range(3) if t>=P[j]);q=t-P[i];zoom(c,1+.12*pop(q/.25)-.1);carwin(c,[POL,VAM,DIA][i],dict(mouth=['flat','grin','grin'][i],brow=[.5,.9,1.2][i],look=(-.2,.2),lid=.15),t);T(c,['POLICÍA SECRETA','UN VAMPIRO','EL DIABLO'][i],540,1410,q,[0x1F4FA3,0x7C4FA3,RED][i],1,110)
def S_hour(c,t):
    p=cue('hour','Qué')-.15;s=cue('hour','Si')-.1;m=cue('hour','Mañana')-.1;d=cue('hour','morir')-.1
    if t<s:carwin(c,DIA,dict(mouth='talk' if t>p else 'flat',look=(0,0),brow=.6),t,ez((t-cue('hour','baja'))/.8));bubble(c,'¿Qué hora es?',600,560,t-p,72,-1)
    elif t<m:zoom(c,1.03);blocks(c,t,1);char(c,540,1960,1.9,dict(NIN,kid=0,shirt=0x4C7A5A,stripe=0x4C7A5A,hair='short'),dict(mouth='talk',look=(0,.9),armL=((-60,40),(30,-10)),armfront=(1,)),t);T(c,'SI CONTESTAS...',540,1600,t-s-.1,ORG,0,92)
    else:
        q=t-m;shake(c,t,10*cl(1-(t-d)/.7) if t>d else 0);grad(c,[0x120408,0x8E1526,0x120408] if t<d else [0x2A0410,0xE0283E,0x2A0410]);rays(c,540,1050,t*3,0,.2);clock(c,540,1080,340,(10+q*1.2)%12,(q*72)%60);T(c,'MAÑANA A ESTA HORA',540,640,q-.1,DRK,1)
        if t>d:T(c,'VAS A MORIR',540,1590,t-d,YEL,0,130,-4)
def S_truth(c,t):
    y=cue('truth','Sí')-.1;l=cue('truth','La')-.1;j=cue('truth','Se')-.1;f=cue('truth','Si',1)-.1
    if t<y:void(c,t);volga(c,540,1240,1.3,0);T(c,'¿EXISTÍA?',540,720,t,YEL,0,130)
    elif t<l:q=t-y;shake(c,t,8*cl(1-q/.4));grad(c,[0x06301B,0x2BA85A,0x06301B]);rays(c,540,1050,t*2,0xFFFFFF,.14);text(c,'SÍ',540,1220,460*pop(q/.25),0xFFFFFF,40)
    elif t<j:zoom(c,1.03);grad(c,[0x3A2A08,0xD9861E,0x3A2A08]);rays(c,540,1100,t,0xFFF0B0,.2);volga(c,540,1360,1.42,0);T(c,'AUTO DE LUJO',540,760,t-cue('truth','lujo')+.2,YEL,0,110);T(c,'SOVIÉTICO',540,1580,t-cue('truth','soviético')+.1,RED,1,84,2)
    elif t<f:zoom(c,1.03);blocks(c,t,0);char(c,300,1740,1.4,dict(POL,coat=0x5A5F4A,sleeve=0x5A5F4A,seed=.5),dict(mouth='flat',brow=.6,look=(.6,0)),t);char(c,780,1740,1.4,POL,dict(mouth='flat',brow=.9,look=(-.6,0)),t);T(c,'JEFES',300,690,t-cue('truth','jefes')+.1,ORG,0,72);T(c,'POLICÍA',780,690,t-cue('truth','jefes')-.4,0x1F4FA3,1,72,2)
    else:zoom(c,1+.04*(t-f));kroom(c,t,1,0);c.save();c.clipRect(skia.Rect.MakeXYWH(148,618,364,394));blocks(c,t,1);volga(c,330,985,.42,0,1);c.restore();c.drawLine(330,600,330,1030,line(INK,22));c.drawLine(330,600,330,1030,line(0xE8DCC4,10));char(c,640,1960,1.75,dict(KM,hairc=0x7A5230,shirt=0x7A9A6A),dict(mouth='wave',brow=-1.4,browup=1,look=(-.9,-.1),sweat=1,eyes=1.1),t);T(c,'MIEDO DE VERDAD',540,1610,t-cue('truth','miedo')+.1,RED,1)
def S_case(c,t):
    r=cue('case','En')-.1;v=cue('case','La')-.1;p=cue('case','Pero')-.1
    if t<r:grad(c,[0x120A06,0xB0701E,0x120A06]);rays(c,540,1050,t*4,0xFFF0B0,.2);volgaf(c,540,1450,1.5,t);T(c,'LO INQUIETANTE',540,720,t-.2,YEL)
    elif t<v:q=t-r;void(c,t,0x1A120A,0x5B4324);zoom(c,1+.02*q);c.save();c.translate(540,1120);c.rotate(-4+(1-ez(q/.4))*40);rrect(c,-400,-360,800,720,10,0xEDE3CB,12);rrect(c,-360,-325,720,120,4,0x1D1826,0);text(c,'SECUESTRO',0,-240,90,0xEDE3CB);c.save();c.clipRect(skia.Rect.MakeXYWH(-350,-170,700,330));c.drawRect(skia.Rect.MakeXYWH(-350,-170,700,330),fill(0x9A968E));volga(c,0,110,.85,0,0,0x2A2A30);c.restore();[rrect(c,-350,190+i*44,700-(i%2)*160,18,4,0x9B927F,0) for i in range(3)];c.restore();T(c,'CASO REAL',540,640,t-cue('case','real')+.1,RED,1,100);T(c,'«VI UNA VOLGA NEGRA»',540,1620,t-cue('case','testigos')+.1,DRK,1)
    elif t<p:zoom(c,1.03);grad(c,[0x7EC4F0,0xDFF3FA,0xBFDDC8]);floor(c,1500,0x8AB87A);char(c,360,1740,1.4,dict(KM,hairc=0x7A5230,shirt=0x7A9A6A),dict(mouth='smile',look=(.6,.4),tears=0,armR=((70,30),(150,20))),t);char(c,730,1740,1.35,NIA,dict(mouth='grin',look=(-.6,-.3)),t);T(c,'APARECIÓ VIVA',540,690,t-cue('case','viva')+.2,GRN,1,104,-3,'v')
    else:
        q=t-p;zoom(c,1.02);blocks(c,t,1)
        for i,(x,y,s) in enumerate(((250,1420,.6),(800,1460,.65),(300,1640,.8),(800,1720,.9),(400,1880,1.0))):k=pop((q-.5-i*.22)/.25);(volga(c,x,y,s*k,t+i,1) if k>.02 else None)
        T(c,'LA VEÍAN EN TODAS PARTES',540,690,t-cue('case','todas')+.2,RED,1)
def S_phrase(c,t):
    r=cue('phrase','Es')-.15;d=cue('phrase','Y',1)-.1
    if t<r:carwin(c,DIA,dict(mouth='talk' if t>1.6 else 'grin',look=(0,0),brow=.8),t);T(c,'LA FRASE',540,1410,t-.1,YEL,0,120);bubble(c,'¿Qué hora es?',600,560,t-cue('phrase','pregunta'),68,-1)
    elif t<d:q=t-r;shake(c,t,6*cl(1-q/.5));grad(c,[0x5B3A08,0xF2B632,0x5B3A08]);rays(c,540,1050,t*3,0xFFFFFF,.25);k=pop(q/.3);c.save();c.translate(540,1080);c.scale(k,k);rrect(c,-450,-230,900,460,60,0xFFFFFF,16);text(c,'ES LA HORA',0,-20,130,INK);text(c,'DE DIOS',0,150,170,0xD8263C);c.restore()
    else:q=t-d;zoom(c,1.03);blocks(c,t,1);a=1-ez((t-cue('phrase','desaparece'))/.6);c.saveLayerAlpha(None,int(255*a));volgaf(c,540,1740,1.5,t);c.restore();[c.drawCircle(540+math.cos(i)*300*(1.2-a),1500+math.sin(i*2.1)*200,60*(1-a)*(.5+.5*math.sin(i)),fill(0xBFC6D6,.5*a)) for i in range(16)];T(c,'¡DESAPARECE!',540,690,t-cue('phrase','desaparece')+.1,GRN,1,120)
def S_you(c,t):
    n=cue('you','no')-.1;carwin(c,SOM,dict(look=(0,0)),t,ez((t-1.2)/1.2))
    if t>n:shake(c,t,5);T(c,'NO MIRES EL RELOJ',540,1410,t-n,RED,1)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿CON QUÉ TE ASUSTABAN?','CUÉNTALO ABAJO',cue('cta','Escríbelo'))
    else:blocks(c,t,1);volgaf(c,540,1500,.9,t);T(c,'¿AUTO NEGRO?',540,680,1,ORG,0,110)
EV=[('engine','hook',0,0),('boom','hook','no',0),('skid','hook','detiene',0),('engine','car',0,0),('boom','car','negra',0),('engine','kids',0,0),('skid','kids','nadie',0),('sting','who','diablo',0),('boom','who','diablo',0),('tick','hour','Mañana',0),('boom','hour','morir',0),('sting','hour','morir',0),('boom','truth','Sí',0),('boom','case','secuestro',0),('boom','phrase','Es',0),('wail','phrase','desaparece',0),('engine','you',0,0),('boom','you','no',0)]
MU=dict(S=[146.83,155.56,196,220,233.08,293.66,311.13,440],seq=[0,None,0,1,None,0,None,3,0,None,0,4,None,3,1,None],beat=.27,drone=(36.7,73.4,73.9,110,116.5),pulse=.54*2,drum=0)
