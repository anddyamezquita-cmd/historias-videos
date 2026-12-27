def A(c):c.save();c.translate(0,-500);cabin(c,1.0,CURVA,dict(noblink=1,mouth='flat',look=(-.2,.1),lid=.1),dict(look=(.8,-.6),mouth='wave',brow=-1.3,browup=1,sweat=1,noblink=1));c.restore()
def B(c):c.save();c.translate(0,470);cabin(c,1.4,None,None,dict(look=(.95,-.5),mouth='o',brow=-1.4,browup=1.2,eyes=1.2,noblink=1),wet=1);c.restore()
cov(A,B,'NO MIRES','ATRÁS','la chica de la curva','SUBE AL AUTO','Y DESAPARECE','x','x',(0x120A18,0x3A2A5E))
