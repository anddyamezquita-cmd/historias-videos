import sys;sys.path[:0]=['.','..']
import sys,subprocess,skia
from scenes import *
FPS=30;N=int(END*FPS)
if sys.argv[1]=='sheet':
    ts=[float(x) for x in sys.argv[3:]];sf=skia.Surface(270*8,480*((len(ts)+7)//8));o=sf.getCanvas();s=skia.Surface(W,H)
    for i,T in enumerate(ts):
        frame(s.getCanvas(),T);o.drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(270*(i%8),480*(i//8),270,480),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
    sf.makeImageSnapshot().save(sys.argv[2],skia.kPNG)
else:
    k,n=int(sys.argv[1]),int(sys.argv[2]);a,b=N*k//n,N*(k+1)//n;s=skia.Surface(W,H)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',f'part{k}_{n}.mp4'],stdin=subprocess.PIPE)
    for f in range(a,b):frame(s.getCanvas(),f/FPS);p.stdin.write(s.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    p.stdin.close();p.wait()
