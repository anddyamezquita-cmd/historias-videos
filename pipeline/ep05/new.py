def sil(c,x,y,s,p,t,sk=7):
    q=dict(armR=((60,20),(-10,-70)),itemR=sack(sk),noblink=1,mouth='o');q.update(p);char(c,x,y,s,SIL,q,t)
def S_hook(c,t):
    e=cue('hook','Y')-.1;m=cue('hook','corre')-.05
    if t<e:
        shake(c,t,3 if t<m else 9*cl(1-(t-m)/.6));zoom(c,1+.06*t);llano(c,t,0,.8 if .3<t<.42 or 2.2<t<2.3 else 0);rain(c,t,.4);sil(c,560,2560,1.75,dict(look=(-.2,.3),brow=.7),t);[notes(c,140+0*i,1450,t-.1*0,int(cl(t*3.2,1,7))) for i in(0,)]
        T(c,'¿OYES ESTE SILBIDO?',540,1560,1,ORG) if t<m else T(c,'¡CORRE!',540,1560,t-m,RED,1,130,-4)
    else:
        q=t-e;void(c,t)
        for i,(x,f) in enumerate(((230,ORG),(540,RED),(850,GRN))):
            k=pop((q-.2-i*.25)/.3)
            if k>0:c.save();c.translate(x,1130);c.scale(k,k);rrect(c,-135,-170,270,340,28,f,12);text(c,'?',0,70,220,0xFFFFFF,24);c.restore()
        T(c,'3 COSAS LO ESPANTAN',540,720,q-.1,YEL);T(c,'AL FINAL',540,1520,q-.8,RED,1,84,3)
def S_llano(c,t):
    b=cue('llano','Un')-.1
    zoom(c,1.02+.01*t);llano(c,t,t*(20 if t<b else 60),.7 if .8<t<.92 or 1.1<t<1.16 else 0);rain(c,t,.5)
    if t<b:T(c,'VENEZUELA',540,640,t-cue('llano','Venezuela')+.4,0xF2C94C,0,120);T(c,'LOS LLANOS',540,800,t-cue('llano','Venezuela'),0x1F4FA3,1,74,2)
    else:char(c,540+math.sin(t*2.2)*40,1740,1.4,BOR,dict(walk=t*1.2,tilt=math.sin(t*2.2)*12,lean=math.sin(t*2.2)*7,lid=.45,mouth='smile',look=(math.sin(t),.2),armR=((50,40),(90,-40)),itemR=lambda c,x,y:rrect(c,x-18,y-90,36,90,8,0x7A4A2C,8)),t);T(c,'SOLO',540,720,t-cue('llano','solo'),RED,1,96)
def S_whistle(c,t):
    d=cue('whistle','Do')-.1;e=cue('whistle','El')-.1
    zoom(c,1.03);llano(c,t,200);rain(c,t,.4);bp=dict(look=(.8,-.4),mouth='o',browup=1,lid=.2)
    if t<d:char(c,540,1980,2.0,BOR,bp,t);T(c,'¿ESCUCHAS?',540,1600,t-cue('whistle','escucha')+.1,DRK,1,96)
    elif t<e:
        W_=['Do','re','mi','fa','sol','la','si'];n=sum(1 for w in W_ if t>=cue('whistle',w)-.08);char(c,540,1760,1.35,BOR,bp,t);notes(c,186,1400,t,n)
    else:sil(c,850,1480,.36,dict(look=(-.5,0)),t);waves(c,850,1190,t,3,14,0xF2EA1E,150);char(c,330,1740,1.4,BOR,dict(look=(.4,0),mouth='grin',lid=.35,tilt=-5),t);T(c,'SUENA LEJOS',700,800,t-cue('whistle','lejos'),ORG,0,70);T(c,'¿A SALVO?',330,1330,t-cue('whistle','salvo')+.2,GRN,1,76,-4)
def S_rule(c,t):
    g=cue('rule','Es')-.1;s=cue('rule','si')-.1;b=cue('rule','Y')-.05;d=cue('rule','encima')-.12
    if t<g:shake(c,t,8);grad(c,[0x2A0410,0xD8263C,0x2A0410]);rays(c,540,1050,t*2,0xFFFFFF,.12);char(c,540,2050,2.1,BOR,dict(mouth='o',brow=-1.3,browup=1,eyes=1.2,noblink=1),t);T(c,'¡GRAVE ERROR!',540,1560,t-.08,YEL,0,110,-4)
    elif t<s:zoom(c,1.03);river(c,t);bank(c);G_(c,330,1740,1.3,dict(mouth='wave'),t);sil(c,800,1840,.98,dict(look=(-.6,.3)),t);T(c,'IGUAL QUE LA LLORONA',540,650,t-cue('rule','Llorona')+.3,WHT,0)
    elif t<d:
        def A():grad(c,[0x06301B,0x1E8A4D,0x0B3A22],None,1200);notes(c,500,930,t,4);sil(c,900,1090,.26,{},t);char(c,250,1640,1.35,BOR,dict(mouth='flat',lid=.3,look=(.8,0)),t)
        def B():grad(c,[0x3A0812,0x3A0812,0xA01830]);char(c,300,2290,1.4,BOR,dict(mouth='wave',brow=-1.2,browup=1,look=(-.8,0),sweat=1),t);waves(c,880,1580,t,3,14,0xFFD0D0,110)
        grad(c,[0x120A18,0x120A18]);panel(c,0,1130,A);text(c,'?',540,1640,380,0x3A2A44)
        if t>b-.1:c.save();c.translate((1-pop((t-b+.1)/.3))*W*1.35,0);panel(c,1130,H,B);c.restore()
        c.drawLine(-20,1150,W+20,1110,line(INK,44));c.drawLine(-20,1150,W+20,1110,line(0xF2EA1E,16));T(c,'CERCA = LEJOS',540,620,t-s-.2,GRN,1,80,-2,'v');T(c,'LEJOS = CERCA',540,1790,t-b-.15,RED,1,80,2,'x')
    else:q=t-d;shake(c,t,14*cl(1-q/.6));grad(c,[0x0A0A12,0x6A5A1E,0x0A0A12]);rays(c,540,900,t*3,0xF2EA1E,.12);sil(c,540,2560,1.85,dict(look=(0,1),brow=1.1),t);char(c,300,2170,1.5,BOR,dict(mouth='o',brow=-1.4,browup=1,eyes=1.2,noblink=1,look=(.5,-.8),sweat=1),t);T(c,'¡LO TIENES ENCIMA!',540,1560,q,RED,1,100,-4)
def S_look(c,t):
    m=cue('look','Algunos')-.1;s=cue('look','Lleva')-.1;h=cue('look','Está')-.15
    if t<s:
        k=ez(t/2.4);c.save();c.translate(0,lerp(-60,0,k));llano(c,t,100);c.restore();rain(c,t,.35);sil(c,470,1770,1.0,dict(look=(.3,.4)),t)
        if t>m:
            u=ez((t-m-.3)/1.1);y1=lerp(1770,600,u);c.drawLine(880,1770,880,y1,line(INK,24));c.drawLine(880,1770,880,y1,line(YEL,12))
            for i in range(7):
                yy=1770-i*195
                if yy>=y1-4:c.drawLine(845,yy,915,yy,line(INK,18));c.drawLine(848,yy,912,yy,line(YEL,8));text(c,str(i),965,yy+18,54,0xFFFFFF,12)
        T(c,'6 METROS',760,1880 if 0 else 640,t-cue('look','seis'),YEL,0,84)
    elif t<h:q=t-s;zoom(c,1+.03*q);llano(c,t,100+q*40);rain(c,t,.35);sil(c,470,2330,1.75,dict(look=(.5,.2),walk=q*.8),t);T(c,'CRUJE AL CAMINAR',540,1600,t-cue('look','cruje'),ORG)
    else:
        q=t-h;shake(c,t,5*cl(1-q));zoom(c,1+.06*q);grad(c,[0x120A06,0x6B4420,0x120A06]);r=random.Random(5)
        for i in range(16):
            u=ez((q-i*.04)/.4);a=i*2.399;R=120+i*24;bone(c,540+math.cos(a)*R*u,1080+math.sin(a)*R*u*.95,1.0,i*47+q*20)
        T(c,'¡HUESOS!',540,1580,t-cue('look','huesos')+.1,RED,1,130,-4)
JOV=dict(BOR,stache=0,sombrero=0x8A5A3A,shirt=0xB5452F,hair='bowl',seed=.2);PAD=dict(BOR,shirt=0x4C7A9A,seed=2.0);ABV=dict(ABU,shirt=0xE8E2D0,stripe=0xE8E2D0,sombrero=0xE0C48A)
def S_origin(c,t):
    y=cue('origin','joven')-.3;f=cue('origin','furia')-.7;a=cue('origin','Su')-.1;h=cue('origin','cargaría')-.1;d=cue('origin','perro')-.3
    if t<y:zoom(c,1+.03*t);void(c,t);bone(c,540,1080,2.6,-20+math.sin(t*2)*6);T(c,'¿DE QUIÉN SON?',540,680,t-.05,ORG);T(c,'DE SU PADRE',540,1540,t-cue('origin','padre')+.2,RED,1,110,3)
    elif t<f:zoom(c,1.03);llano(c,t,300);char(c,320,1740,1.35,JOV,dict(mouth='talk',brow=1.2,look=(.8,0),armR=((60,10),(140,-50))),t);char(c,770,1740,1.42,PAD,dict(mouth='flat',look=(-.8,0),brow=.4),t);T(c,'CAPRICHOSO',540,720,t-cue('origin','caprichoso')+.1,ORG)
    elif t<a:q=t-f;shake(c,t,10);grad(c,[0x2A0410,0xC81E34,0x2A0410]);rays(c,540,1050,t*4,0x120408,.3);ch=dict(JOV,skin=0x120408,shirt=0x120408,legs=0x120408,shoe=0x120408,sombrero=0x120408,hairc=0x120408);char(c,540,1980,2.0,ch,dict(mouth='none',brow=1.4,look=(0,0),noblink=1),t);T(c,'FURIA',540,1560,t-cue('origin','furia')+.15,YEL,0,150,-4)
    elif t<h:q=t-a;zoom(c,1.03);llano(c,t,400,.8 if abs(t-cue('origin','maldijo'))<.12 else 0);char(c,300,1740,1.45,ABV,dict(mouth='talk',brow=1.3,look=(.8,0),armR=((70,-10),(170,-60))),t);char(c,800,1760,1.3,JOV,dict(mouth='wave',brow=-1.3,look=(-.8,-.2),sweat=1,tilt=8),t);T(c,'LA MALDICIÓN',540,700,t-cue('origin','maldijo')+.1,0x7C4FA3,1,100)
    else:
        q=t-h;zoom(c,1.02);llano(c,t,500+q*110);rain(c,t,.4);sil(c,600,1770,1.02,dict(walk=t*1.1,look=(.6,.2)),t);T(c,'PARA SIEMPRE',300,1300 if 0 else 640,t-cue('origin','siempre'),RED,1,60)
        if t>d:dog(c,lerp(-200,230,ez((t-d)/.6)),1790,1.15,t,0x3A3238,0x17131F,1,1)
def S_door(c,t):
    s=cue('door','Dicen')-.1;k=cue('door','cuenta')-.35;n=cue('door','Si')-.1
    if t<s:grad(c,[0x0A0A12,0x4A3E16,0x0A0A12]);sil(c,540,2620,2.0,dict(look=(0,.2),brow=1),t);T(c,'Y LO PEOR...',540,1560,t-.05,YEL,0,120)
    elif t<n:
        q=t-s;zoom(c,1.02);grad(c,[0x0B0F1F,0x26304A,0x3A3428]);stars(c,t,.3);rain(c,t,.3);rrect(c,300,640,860,840,4,0xC9A477,13);shape(c,[(220,660),(420,520),(1200,520),(1200,660)],0x7A4A32,12);rrect(c,620,930,270,550,6,0x5E3820,12);circ(c,660,1210,16,0xD9A441,7);rrect(c,350,880,190,190,6,0x0E1220,12);c.drawLine(445,880,445,1070,line(INK,10));c.drawRect(skia.Rect.MakeXYWH(-200,1480,1500,700),fill(0x4A3E2C));c.drawLine(-200,1480,1300,1480,line(INK,12))
        sil(c,250,2110,1.05,dict(look=(.5,.9),tilt=8,lean=5),t);r=random.Random(3);N=[cue('door','uno'),cue('door','uno',1)]
        tot=int(cl((t-k)*3,0,9))
        for i in range(9 if t>k-.5 else 0):bone(c,470+(i%5)*125,1640+(i//5)*110,.62,-20+(i*37)%50,0xF2EA1E if i<tot else 0xF3EBD6)
        if tot:text(c,str(tot),870,860,200,0xF2EA1E,26)
        T(c,'CUENTA LOS HUESOS',540,1600 if 0 else 1840,t-k,RED,1,0 or 70)
    else:
        q=t-n;zoom(c,1+.05*q,540,1400);kroom(c,t,1,0);c.drawRect(skia.Rect.MakeXYWH(-200,0,1500,H),fill(0x02040E,.35));bed(c,BOR,dict(lid=1,mouth='flat',still=1,noblink=1),t,cov=0x9A5F3B)
        if q>1.2:text(c,'?',780,1240,260*pop((q-1.2)/.3),0xF2EA1E,24)
        T(c,'ALGUIEN NO DESPIERTA',540,1740,t-cue('door','no'),RED,1)
def S_escape(c,t):
    P=[cue('escape','un')-.1,cue('escape','un',1)-.1,cue('escape','ají')-.15,cue('escape','Le')-.1]
    if t<P[0]:grad(c,[0x06301B,0x1E8A4D,0x06301B]);rays(c,540,1200,t*2,0xF2EA1E,.13);char(c,540,1960,1.9,BOR,dict(mouth='talk',browup=1,look=(0,-.4)),t);T(c,'¿CÓMO TE SALVAS?',540,650,t-.05,GRN,1);T(c,'3 COSAS',540,1580,t-cue('escape','tres'),YEL,0,130,3)
    elif t<P[3]:
        i=max(j for j in range(3) if t>=P[j]);q=t-P[i];zoom(c,1+.12*pop(q/.25)-.1);grad(c,[[0x0E2A4A,0x3E7FC0,0x0E2A4A],[0x3A2408,0xD98A2A,0x3A2408],[0x3A0810,0xD8263C,0x3A0810]][i]);rays(c,540,1100,t,0xFFFFFF,.1)
        if i==0:dog(c,480,1420,2.3,t,0xE8C08A,0x8A5A3A,0,1);T(c,'¡GUAU!',760,640,q-.15,YEL,0,96,8)
        elif i==1:
            p=[(300,1450),(420,1240,520,1120),(640,960,800,1000+math.sin(t*20)*40),(960,1060,900,760+math.sin(t*20)*90)];c.drawPath(poly(p,False),line(INK,40));c.drawPath(poly(p,False),line(0x7A4A2C,22));c.drawLine(230,1560,320,1410,line(INK,74));c.drawLine(230,1560,320,1410,line(0x3A2420,50))
        else:
            for x,y,r,s in((540,1080,0,1.5),(270,1220,-24,1.0),(830,1220,22,1.0)):c.save();c.translate(x,y);c.rotate(r+math.sin(t*4+x)*5);c.scale(s,s);shape(c,[(-70,-150),(0,-190,70,-150),(110,0,10,230),(0,260,-20,220),(-90,40,-70,-150)],0xE8432E if x!=270 else 0xF2A03A,11);c.drawPath(poly([(0,-165),(6,-220,40,-250)],False),line(INK,30));c.drawPath(poly([(0,-165),(6,-220,40,-250)],False),line(GRN,16));c.drawPath(poly([(-34,-110),(-40,0,-14,100)],False),line(0xFFFFFF,12,.5));c.restore()
        T(c,['1. UN PERRO','2. UN LÁTIGO','3. AJÍ PICANTE'][i],540,1640,q,WHT,0,100)
    else:q=t-P[3];llano(c,t,500-q*200);sil(c,540+q*120,1770,1.0,dict(walk=t*2.4,mouth='wave',brow=-1.4,look=(-.9,.8),sweat=1),t);dog(c,150+q*90,1790,1.1,t,0xE8C08A,0x8A5A3A,1,1);T(c,'¡HUYE!',540,1560,q-.3,GRN,1,120)
def S_you(c,t):
    e=cue('you','despierta')-.1;zoom(c,1.03+.012*t);kroom(c,t);c.save();c.clipRect(skia.Rect.MakeXYWH(148,618,364,394));grad(c,[0x05070F,0x1A2238,0x05070F]);sil(c,330,1880,1.15,dict(look=(.6,.5)),t);c.restore();c.drawLine(330,600,330,1030,line(INK,22));c.drawLine(330,600,330,1030,line(0xE8DCC4,10))
    if t<e:
        bed(c,BOR,dict(lid=0,eyes=1.15,mouth='wave',brow=-1.2,noblink=1,look=(.2,-.8)),t,cov=0x9A5F3B)
        for i in range(4):
            q=t-cue('you','cuenta')-i*.42
            if q>0:text(c,['uno...','dos...','tres...','cuatro...'][i],700,740+i*130,72,0xF2EA1E,14,a=cl(1.6-q*.3))
    else:shake(c,t,10);char(c,540,1800,1.6,BOR,dict(mouth='o',brow=-1.3,eyes=1.2,noblink=1,armL=((-90,-10),(-140,-140)),armR=((90,-10),(140,-140))),t);T(c,'¡DESPIERTA A TODOS!',540,1560,t-e,RED,1,100)
def S_cta(c,t):
    r=cue('cta','Y')-.1
    if t<r:globe(c,t,'¿QUÉ ESTÁ PROHIBIDO?','CUÉNTALO ABAJO',cue('cta','Escríbelo'))
    else:llano(c,t);rain(c,t,.4);sil(c,560,2560,1.75,dict(look=(-.2,.3),brow=.7),0);notes(c,140,1450,t,1);T(c,'¿OYES ESTE SILBIDO?',540,1560,1,ORG)
EV=[('whist','hook',0,.02),('thunder','llano',0,.7),('whist2','whistle','Do',0),('whistfar','whistle','El',.2),('thunder','rule','Grave',0),('whist','rule','cerca',.1),('whistfar','rule','lejos',1.6),('boom','rule','encima',0),('sting','rule','encima',0),('bones','look','cruje',0),('bones','look','huesos',-.3),('boom','origin','furia',0),('thunder','origin','maldijo',0),('bark','origin','perro',0),('bones','door','vacía',0),('bones','door','cuenta',.3),('boom','door','no',0),('bark','escape','un',0),('bark','escape','ladre',0),('slash','escape','un',.2,1),('whistfar','you',0,.8),('bones','you','cuenta',.1),('boom','you','despierta',0),('bark','escape','castigo',0)]
MU=dict(S=[146.83,174.61,220,293.66,277.18,164.81,196,233.08],seq=[0,2,3,None,2,1,5,2,4,None,2,5,0,2,1,3,2,None],beat=.30,drone=(73.4,73.9,110,146.8,155.6),pulse=1.0,drum=0)
