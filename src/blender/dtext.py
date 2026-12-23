# any script as flat or raised letters: shaped by Pillow/raqm, traced to polygons
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from mathutils.geometry import tessellate_polygon
from mathutils import Vector
_C={}
def _shape(s,eps):
    if (s,eps) in _C: return _C[(s,eps)]
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if any('\u0600'<=c<'\u0700' for c in s) else '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',160,layout_engine=ImageFont.Layout.RAQM); b=f.getbbox(s); w,h=b[2]-b[0]+20,b[3]-b[1]+20
    im=Image.new('L',(w,h)); ImageDraw.Draw(im).text((10-b[0],10-b[1]),s,fill=255,font=f); a=(np.array(im)>127).astype(np.uint8)
    cs,hi=cv2.findContours(a,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); V=[];F=[]
    for i,c in enumerate(cs):
        if hi[0][i][3]>=0: continue
        L=[cv2.approxPolyDP(c,eps,True)[:,0]]; k=hi[0][i][2]
        while k>=0: L.append(cv2.approxPolyDP(cs[k],eps,True)[:,0]); k=hi[0][k][0]
        L=[l for l in L if len(l)>2]
        if not L: continue
        P=[[Vector((float(x),-float(y),0)) for x,y in l] for l in L]; fl=[p for l in P for p in l]; b0=len(V); V+=[(p.x,p.y) for p in fl]
        for t in tessellate_polygon(P):
            p,q,r=(fl[j] for j in t); A=(q.x-p.x)*(r.y-p.y)-(q.y-p.y)*(r.x-p.x); F.append(tuple(b0+j for j in (t if A>0 else t[::-1])))
    V=[((x-w/2)/160,(y+h/2)/160) for x,y in V]; _C[(s,eps)]=(V,F); return V,F
def dtext(m,s,x,z,size,col='#ffffff',y=0,lay=30,eps=1.3):
    """text centred at (x,z) on the plane y, read from -y"""
    V,F=_shape(s,eps); m.add([(x+u*size,y,z+v*size) for u,v in V],F,col,.2,lay)
def stand(m,col='#f4c21f',text='यातायात पुलिस',w=2.3,h=1.35,both=True):
    """yellow wheeled traffic stand with a mesh and a red and blue board, faces -y"""
    import math
    for x in (-w/2,w/2):
        m.tube((x,0,.12),(x,0,h),.035,col,5,.2,30); m.tube((x,-.42,.1),(x,.42,.1),.03,col,5,.2,30)
        for y in (-.4,.4): m.cyl(x,y,0,.07,.07,.09,'#222222',6,0,30); m.tube((x,y,.1),(x,0,.75),.022,col,4,.2,30)
    for z in (.2,h): m.tube((-w/2,0,z),(w/2,0,z),.035,col,5,.2,30)
    for i in range(1,9): m.tube((-w/2+i*w/9,0,.2),(-w/2+i*w/9,0,h),.008,'#c9a227',3,.2,30)
    for i in range(1,4): m.tube((-w/2,0,.2+i*.28),(w/2,0,.2+i*.28),.008,'#c9a227',3,.2,30)
    m.box(0,0,.42,w*.9,.05,.38,'#17255a',.15,30); m.box(0,0,.8,w*.9,.05,.38,'#b3201d',.15,30)
    for s in ((0,math.pi) if both else (0,)):
        m.push((0,0,0),s); dtext(m,text,0,.985,min(.27,w*.105),'#ffffff',-.032); m.box(0,-.03,.58,w*.5,.012,.05,'#f4d25a',.2,30); m.pop()
