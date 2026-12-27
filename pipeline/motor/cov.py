def cov(a,b,l1,l2,sub,t1,t2,i1='x',i2='v',col2=(0x06301B,0x1E8A4D)):
    s=skia.Surface(W,H);c=s.getCanvas()
    c.save();c.clipRect(skia.Rect.MakeWH(W,980));a(c);c.restore()
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,970,W,H));grad(c,[col2[0],col2[0],col2[1]]);rays(c,540,1700,0,0xF2EA1E,.12);b(c);c.restore()
    c.drawPath(poly([(-10,800),(1090,745),(1090,1185),(-10,1240)]),fill(0x1D1826))
    for p,q in((800,745),(1240,1185)):c.drawLine(-10,p,1090,q,line(0xF2EA1E,16))
    f=lambda x,m:min(m,m*1000/font(m).measureText(x))
    text(c,l1,540,935,f(l1,165),0xF2EA1E);text(c,l2,540,1085,f(l2,165),0xF2EA1E);text(c,sub,540,1168,f(sub,56))
    T(c,t1,540,230,1,RED,1,84,0,i1);T(c,t2,540,1350,1,GRN,1,84,0,i2);s.makeImageSnapshot().save('cover.png',skia.kPNG)
def at(dy,f):
    def g(c):c.save();c.translate(0,dy);f(c);c.restore()
    return g
