def A(c):
    c.save();c.translate(0,-520);forest(c,1,120);c.restore();ciguapa(c,760,1010,1.22,dict(look=(-.7,.2),mouth='flat',brow=.4,noblink=1),1);char(c,280,1290,1.4,MONT,dict(look=(.8,.1),mouth='wave',brow=-1.3,browup=1,sweat=1,noblink=1),1)
def B(c):
    for sg in(-1,1):c.save();footprint(c,540+sg*190,1660+sg*30,2.9,180+sg*8,1,0x7A4A32);c.restore()
cov(A,B,'NO SIGAS','ESAS HUELLAS','el secreto de La Ciguapa','LA CIGUAPA','PIES AL REVÉS')
