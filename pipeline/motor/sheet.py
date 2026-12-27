# hoja de contacto: sheet.py salida t0 t1 n  (ejecutar en la carpeta del episodio)
import sys;sys.path[:0]=['.','..']
from scenes import *
o,a,b,n=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);R=(n+9)//10
sf=skia.Surface(216*10,384*R);q=sf.getCanvas();s=skia.Surface(W,H)
for i in range(n):
    frame(s.getCanvas(),a+(b-a)*(i+.5)/n);q.drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(216*(i%10),384*(i//10),216,384),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
sf.makeImageSnapshot().save(o,skia.kPNG)
