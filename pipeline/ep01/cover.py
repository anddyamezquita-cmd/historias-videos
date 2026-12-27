from scenes import *
s=skia.Surface(W,H);c=s.getCanvas()
c.save();c.clipRect(skia.Rect.MakeWH(W,960));street(c,'night',430,1);char(c,790,1330,1.55,WOMAN,dict(mouth='slit',open=.5,brow=.8,look=(-.7,.3),noblink=1,tilt=-6),1);char(c,300,1180,1.45,KID,dict(mouth='o',brow=-1.2,browup=1,look=(.8,-.2),sweat=1),1);c.restore()
c.save();c.clipRect(skia.Rect.MakeLTRB(0,960,W,H));grad(c,[0x06301B,0x06301B,0x1E8A4D]);rays(c,540,1700,0,0xF2EA1E,.12);char(c,540,2290,1.9,KID,dict(mouth='grin',brow=.5,look=(.2,-.3),armL=((-80,30),(-120,-70)),armR=((80,30),(120,-70))),1);c.restore()
c.drawPath(poly([(-10,800),(1090,745),(1090,1185),(-10,1240)]),fill(0x1D1826))
for a,b in((800,745),(1240,1185)):c.drawLine(-10,a,1090,b,line(0xF2EA1E,16))
text(c,'¿SOY',540,935,170,0xF2EA1E);text(c,'BONITA?',540,1090,170,0xF2EA1E);text(c,'no respondas todavía',540,1172,58)
tag(c,'DECIR QUE SÍ',540,250,1,0xD8263C,0xFFFFFF,84,0,'x');tag(c,'MÁS O MENOS',540,1350,1,0x2BA85A,0xFFFFFF,84,0,'v')
s.makeImageSnapshot().save('cover.png',skia.kPNG)
