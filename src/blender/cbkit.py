# shared pieces for the road Burlington -> Husainganj -> Charbagh. World aligned: model x = world x - OX, model y = OZ - world z.
import sys; sys.argv=[sys.argv[0]]
sys.path.insert(0,'/home/claude/bl')
_L=open('/home/claude/bl/landmarks.py').read().split("if __name__=='__main__':")[0]; _a="g=lambda V:np.c_[V[:,0],V[:,2],-V[:,1]]; P,N,FN"; assert _a in _L
exec(_L.replace(_a,"A=np.where(lay==21,.93,A); "+_a))   # the carriageway keeps an even tone
from dtext import dtext,stand
import random
rn=random.Random(11)
CITY=json.load(open('/home/claude/game/data/city.json'))
OX,OZ=600,1430
def setO(x,z):
    global OX,OZ; OX,OZ=x,z
L2=lambda x,z:(x-OX,OZ-z)
class Line:   # centre line of the road, t metres along, o metres to the right of travel
    def __init__(s,P):
        s.P=P; s.S=[0]
        for a,b in zip(P,P[1:]): s.S.append(s.S[-1]+math.dist(a,b))
        s.L=s.S[-1]
    def at(s,t):
        for k in range(len(s.P)-1):
            if t<=s.S[k+1] or k==len(s.P)-2: break
        a,b=s.P[k],s.P[k+1]; l=math.dist(a,b); d=((b[0]-a[0])/l,(b[1]-a[1])/l); e=t-s.S[k]
        # soften the corner
        def dirk(j): j=max(0,min(len(s.P)-2,j)); p,q=s.P[j],s.P[j+1]; w=math.dist(p,q); return ((q[0]-p[0])/w,(q[1]-p[1])/w)
        w=0; n=d
        if l-e<6 and k<len(s.P)-2: w=(1-(l-e)/6)/2; n=dirk(k+1)
        elif e<6 and k>0: w=(1-e/6)/2; n=dirk(k-1)
        D=(d[0]*(1-w)+n[0]*w,d[1]*(1-w)+n[1]*w); q=math.hypot(*D); D=(D[0]/q,D[1]/q)
        return (a[0]+d[0]*e,a[1]+d[1]*e),D
    def W(s,t,o): (x,z),(dx,dz)=s.at(t); return (x-dz*o,z+dx*o)      # right of travel
    def ang(s,t): (_,(dx,dz))=s.at(t); return math.atan2(-dz,dx)      # model angle of travel
E_=[(i,e[2],[(e[6][k],e[6][k+1]) for k in range(0,len(e[6]),2)]) for i,e in enumerate(CITY['edges'])]
def dseg(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/((dx*dx+dy*dy) or 1))); return math.hypot(a[0]+dx*t-p[0],a[1]+dy*t-p[1])
def near(x0,x1,z0,z1): return [e for e in E_ if any(x0<x<x1 and z0<z<z1 for x,z in e[2])]
NE=E_
def free(p,m=0,skip=()): return all(dseg(p,a,b)>w/2+m for i,w,P in NE if i not in skip for a,b in zip(P,P[1:]))
SOL=[]
def solW(P,h): SOL.append([[round(c,2) for p in P for c in p],h])
def solL(ctx,x0,x1,y0,y1,h):   # local rectangle of the piece being built -> world
    P=[]
    for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1)):
        c=ctx.X@np.array([x,y,0,1]); P.append((c[0]+OX,OZ-c[1]))
    solW(P,h)
def fb(m,x,y,z,w,d,h,col,gl=0,lay=0):   # only the front, the top and nothing else
    a,b=w/2,d/2; m.add([(x-a,y-b,z),(x+a,y-b,z),(x+a,y-b,z+h),(x-a,y-b,z+h),(x+a,y+b,z+h),(x-a,y+b,z+h)],[(0,1,2,3),(3,2,4,5)],col,gl,lay)
def post(m,x,y,z,w,h,col,gl=0,lay=0):    # thin upright without ends, three sides
    m.add([(x+w*math.cos(a),y+w*math.sin(a),q) for q in (z,z+h) for a in (-2.6,-.52,1.57)],[(k,(k+1)%3,3+(k+1)%3,3+k) for k in range(3)],col,gl,lay)
def ptube(m,P,r,col,n=3,gl=.4,lay=WH):   # one bent tube through all the points, in the xz plane
    V=[]
    for i,p in enumerate(P):
        q,o=P[min(i+1,len(P)-1)],P[max(i-1,0)]; t=math.atan2(q[2]-o[2],q[0]-o[0]); u=(-math.sin(t),math.cos(t))
        for k in range(n): a=2*math.pi*k/n+.5; V.append((p[0]+u[0]*r*math.cos(a),p[1]+r*math.sin(a),p[2]+u[1]*r*math.cos(a)))
    m.add(V,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(P)-1) for k in range(n)],col,gl,lay,True)
IRN,DK='#1d1f22','#26231f'
# ------------------------------------------------ street furniture
def board(m,s,x,z,w,h,bg,fg='#ffffff',y=0,sub=None,gl=.5,edge=None):   # raised sign board on a face looking to -y
    m.box(x,y-.09,z,w,.18,h,bg,gl,WH)
    if edge:
        for q in (z,z+h-.07): m.box(x,y-.2,q,w,.05,.07,edge,.4,WH)
        for q in (x-w/2+.035,x+w/2-.035): m.box(q,y-.2,z,.07,.05,h,edge,.4,WH)
    if s:
        k=.62 if sub else .8; sz=min(h*k*.72,w/(len(s)*.52+.6)); dtext(m,s,x,z+h*(.62 if sub else .5),sz,fg,y-.2)
        if sub: dtext(m,sub,x,z+h*.2,min(sz*.5,w/(len(sub)*.52+1)),fg,y-.2,eps=2)
def ac(m,x,y,z): m.box(x,y-.25,z,.85,.5,.6,'#d9d8d2',.1,WH); m.lathe(x-.12,y-.5,z+.3,[(.24,0),(.24,.02)],'#8b8d8c',8,0,WH) if 0 else m.box(x-.12,y-.51,z+.07,.5,.03,.46,'#83868a',.1,WH)
def tank(m,x,y,z,c='#e9e9e4'): m.lathe(x,y,z,[(.62,0),(.66,.4),(.62,.8),(.62,.95),(.2,1.25),(.001,1.32)],c,9,.2,WH)
def rail(m,x0,x1,y,z,h=.9,col='#d8d4c8',sp=.45):
    m.box((x0+x1)/2,y,z+h-.06,x1-x0,.07,.07,col,.2,WH); m.box((x0+x1)/2,y,z+.08,x1-x0,.05,.05,col,.2,WH)
    n=max(1,round((x1-x0)/sp))
    for i in range(n+1): post(m,x0+(x1-x0)*i/n,y,z,.028,h,col,.2,WH)
def awning(m,x,z,w,col,y=0,d=1.7,st=None):
    n=max(2,round(w/.45)); 
    for i in range(n):
        a,b=x-w/2+w*i/n,x-w/2+w*(i+1)/n; c=col if not st or i%2 else st
        m.add([(a,y,z),(b,y,z),(b,y-d,z-.55),(a,y-d,z-.55),(a,y-d,z-.8),(b,y-d,z-.8)],[(3,2,1,0),(4,5,2,3),(0,1,2,3)],c,.05,WH)
def shop(m,x,w,h,y=0,kind=0,goods=True):   # open shop front with depth, shutters or goods
    d=1.6; m.add([(x-w/2,y,0),(x-w/2,y+d,0),(x-w/2,y+d,h),(x-w/2,y,h)],[(0,1,2,3),(3,2,1,0)],'#8d8375',0,WH); m.add([(x+w/2,y,0),(x+w/2,y+d,0),(x+w/2,y+d,h),(x+w/2,y,h)],[(0,1,2,3),(3,2,1,0)],'#8d8375',0,WH)
    m.add([(x-w/2,y,h),(x+w/2,y,h),(x+w/2,y+d,h),(x-w/2,y+d,h)],[(0,1,2,3),(3,2,1,0)],'#cfc6b2',.2,WH)
    if kind==1:      # rolled shutter
        n=9
        for i in range(n): z=h*i/n; m.add([(x-w/2,y+.18,z),(x+w/2,y+.18,z),(x+w/2,y+.1,z+h/n*.5),(x-w/2,y+.1,z+h/n*.5),(x+w/2,y+.18,z+h/n),(x-w/2,y+.18,z+h/n)],[(0,1,2,3),(3,2,4,5)],'#7c868c',.3,WH)
        m.box(x,y+.08,.1,.3,.06,.12,'#333333',.3,WH); return
    m.add([(x-w/2,y+d,0),(x+w/2,y+d,0),(x+w/2,y+d,h),(x-w/2,y+d,h)],[(0,1,2,3)],'#f0d79e',.6,WH)
    if goods:
        P=['#d8432f','#f0b52c','#2f7fbf','#3b9a56','#f4efe2','#8d4fa0','#e8772b']
        for r in range(3):
            z=.75+r*.62; fb(m,x,y+d-.3,z,w*.92,.5,.05,'#7a4f2d',0,WD)
            n=max(2,round(w/.6))
            for i in range(n): fb(m,x-w*.43+w*.86*(i+.5)/n,y+d-.36,z+.05,w*.62/n,.3,.2+.28*rn.random(),P[rn.randrange(7)],.4,WH)
        m.box(x,y+.35,0,w*.86,.55,.85,['#a4623a','#c9c4b8','#41637d','#9c2f28'][rn.randrange(4)],.1,WD); m.box(x,y+.35,.85,w*.9,.62,.05,'#e6dfcf',.3,WH)
    m.box(x,y+.6,h-.14,w*.6,.09,.06,'#fff3cf',.9,WH)
def median(m,LN,t0,t1,hoop=True,W_=1.1):
    n=round((t1-t0)/1.0); q=lambda t,o:L2(*LN.W(t,o))
    PR=[(-W_/2,0),(-W_/2+.07,.42),(-W_/2+.2,.5),(W_/2-.2,.5),(W_/2-.07,.42),(W_/2,0)]
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; V=[(*q(t,o),z) for t in (a,b) for o,z in PR]
        m.add(V,[(k,k+6,k+7,k+1) for k in (0,4)],'#ece8dc' if i%2 else '#1b1b1d',.05,ST)
        m.add(V,[(k,k+6,k+7,k+1) for k in (1,2,3)],'#c08f7c',0,ST)
        if i==0: m.add(V[:6],[tuple(range(6))],'#ece8dc',0,ST)
        if i==n-1: m.add(V[6:],[tuple(range(5,-1,-1))],'#ece8dc',0,ST)
    k=max(1,round((t1-t0)/9))
    for i in range(k):
        a,b=t0+(t1-t0)*i/k,t0+(t1-t0)*(i+1)/k; solW([LN.W(a,-W_/2),LN.W(b,-W_/2),LN.W(b,W_/2),LN.W(a,W_/2)],1.2)
    if not hoop: return
    n=int((t1-t0-1.4)/.8)
    for i in range(n):
        t=t0+.7+i*.8+.4; (x,y)=q(t,0); a=LN.ang(t); m.push((x,y,.5),a); h=.78
        P=[(-.26,0,0),(-.26,0,h)]+[(-.26*math.cos(k*math.pi/4),0,h+.26*math.sin(k*math.pi/4)) for k in range(1,4)]+[(.26,0,h),(.26,0,0)]
        ptube(m,P,.05,IRN); fb(m,.4,0,.6,.36,.05,.06,IRN,.4,WH)
        if i%3==1:
            if i%2: m.add([(.19*math.cos(k*math.pi/5),s*.03,.72+.24*math.sin(k*math.pi/5)) for s in (-1,1) for k in range(10)],[tuple(range(10)),tuple(range(19,9,-1))],'#c8c4b8',.1,ST)
            else: m.box(0,0,.12,.3,.05,.3,'#c8c4b8',.1,ST)
        m.pop()
    for t in np.arange(t0+3,t1-1,9): 
        for s in (-1,1): (x,y)=q(t,s*.42); m.box(x,y,.5,.1,.1,.12,'#f39a1f',.6,WH)
def twin(m,x,y,a,h=10.5,poster=None):   # double arm lamp
    m.push((x,y,0),a); m.lathe(0,0,0,[(.3,0),(.3,.55),(.17,.6),(.13,1.8),(.085,h*.8)],'#6e6a62',8,.3,WH); m.cyl(0,0,.6,.16,.15,1.5,'#7a5a36',8,.1,WH)
    for s in (-1,1):
        p=(0,0,h*.8)
        for i in range(1,8): 
            u=i/7; q=(0,s*2.5*(u**1.35),h*.8+h*.17*math.sin(u*math.pi*.56)); m.tube(p,q,.06-.02*u,'#6e6a62',5,.3,WH); p=q
        m.box(0,p[1]+s*.3,p[2]-.07,.26,.75,.12,'#4a4c4e',.3,WH); m.box(0,p[1]+s*.32,p[2]-.1,.2,.6,.03,'#fff4d8',.8,WH)
    if poster:
        m.box(.17,0,4.2,.08,1.05,1.7,'#2c2a2c',.2,WH); m.box(.26,0,4.28,.04,.92,1.54,poster,.4,WH); m.box(.25,0,4.28,.02,.92,.35,'#c22f3a',.4,WH); m.box(.25,0,5.3,.02,.6,.2,'#f1e8d2',.4,WH)
    m.pop()
def signal(m,x,y,a,arm=5.5,red=True):   # a: direction the heads look toward (-y of the local frame)
    m.push((x,y,0),a); m.lathe(0,0,0,[(.26,0),(.26,.4),(.13,.5),(.1,6.6)],'#5a6266',8,.3,WH); m.tube((0,0,6.1),(arm,0,6.35),.07,'#5a6266',6,.3,WH)
    def head(x,z,hz=False):
        m.box(x,0,z,1.25 if hz else .42,.26,.42 if hz else 1.25,'#17191a',.2,WH)
        for i,c in enumerate(('#ff2a1c','#5a4312','#123d22') if red else ('#4a1410','#5a4312','#26e06a')):
            p=(x-.4+i*.4,z+.21) if hz else (x,z+1.04-i*.4); on=(i==0) if red else (i==2)
            m.lathe(p[0],-.13,p[1],[(.001,0)],c,3,0,WH) if 0 else m.add([(p[0]+.15*math.cos(k*math.pi/4),-.15,p[1]+.15*math.sin(k*math.pi/4)) for k in range(8)],[tuple(range(8))],c,.95 if on else .2,WH)
            m.add([(p[0]+.18*math.cos(k*math.pi/5),yy,p[1]+.18*math.sin(k*math.pi/5)) for yy in (-.13,-.38) for k in range(6)],[(k,k+1,k+7,k+6) for k in range(5)]+[(k+6,k+7,k+1,k) for k in range(5)],'#101112',.2,WH)
    head(.32,3.0); head(-.32,2.7); head(arm-.7,6.0,True); m.pop(); solL(m,-.2,.2,-.2,.2,6) if 0 else None
def hoarding(m,x,y,a,w,h,z,bg,lines,post=1,fg='#ffffff',art=None,col='#6b7075'):
    m.push((x,y,0),a)
    if post==1: m.cyl(0,.35,0,.34,.3,z+h*.5,col,12,.3,WH)
    else:
        for s in (-1,1): m.tube((s*w*.36,.3,0),(s*w*.36,.3,z+h*.8),.14,col,6,.3,WH); m.tube((s*w*.36,1.6,0),(s*w*.36,.3,z+h*.4),.07,col,5,.2,WH)
    m.box(0,0,z,w,.34,h,'#7c7f80',.2,WH); m.box(0,-.2,z+.12,w-.24,.08,h-.24,bg,.45,WH); n=max(3,round(w/1.6))
    for i in range(n+1): m.box(-w/2+w*i/n,.28,z,.06,.14,h,'#55595c',.2,WH)
    m.box(0,-.7,z-.1,w,1.0,.06,'#55595c',.2,WH)
    for i in (-.3,.3): m.tube((w*i,0,z+h),(w*i,-1.1,z+h+.6),.03,'#444444',4,.2,WH); m.box(w*i,-1.2,z+h+.5,.4,.25,.2,'#333333',.2,WH)
    if art: art(m,w,h,z)
    for (s,u,v,sz,c) in lines: dtext(m,s,u*w,z+v*h,sz,c,-.26)
    m.pop()
def epanel(m,x,y,a,c='#b9beb6'):
    m.push((x,y,0),a); m.box(0,0,0,2.4,1.1,.25,'#a9a69c',0,ST); m.box(0,0,.25,2.2,.9,1.7,c,.15,WH); m.box(0,0,1.95,2.35,1.05,.08,c,.1,WH)
    for i in range(3): m.box(-.72+i*.72,-.47,.33,.66,.04,1.5,'#c9cec6',.2,WH); m.box(-.5+i*.72,-.5,1.0,.05,.04,.2,'#444444',.3,WH)
    for i in range(7): m.box(-.95+rn.random()*1.9,-.5-.004*i,.4+rn.random()*1.0,.34,.02,.42,['#f3eee0','#e9d3dd','#f0e9a8','#d9e4ee'][i%4],.1,WH); 
    solL(m,-1.2,1.2,-.6,.6,2); m.pop()
def poleT(m,x,y,a):   # electricity transformer on two poles
    m.push((x,y,0),a)
    for s in (-1,1): m.cyl(s*1.1,0,0,.13,.1,8.5,'#7c3b2e',6,.1,WH)
    for z in (3.4,6.6,8.2): m.box(0,0,z,3.0,.16,.14,'#7c3b2e',.1,WH)
    m.box(0,-.1,3.55,1.5,.9,1.3,'#5f6a6e',.2,WH)
    for i in range(7): m.box(-.6+i*.2,-.62,3.65,.05,.25,1.05,'#5f6a6e',.2,WH)
    for i in (-.45,0,.45): m.lathe(i,-.1,4.85,[(.05,0),(.12,.08),(.05,.16),(.12,.24),(.04,.42)],'#8a4b2c',6,.4,WH); m.tube((i,-.1,5.25),(i*2,0,6.7),.02,'#222222',3,0,WH)
    solL(m,-1.3,1.3,-.4,.4,8); m.pop()
def gantry(m,x,y,a,w,cells,foot,z=6.0,h=1.75):   # green direction board, posts at both ends
    m.push((x,y,0),a)
    for s in (-1,1): m.lathe(s*(w/2-.3),.3,0,[(.34,0),(.34,.5),(.2,.55),(.18,z+h)],'#4c5f6c',10,.3,WH); solL(m,s*(w/2-.3)-.35,s*(w/2-.3)+.35,-.05,.65,8)
    m.box(0,.12,z,w,.2,h,'#5e6d74',.2,WH); m.box(0,0,z+.05,w-.08,.1,h-.1,'#0c7a48',.35,WH)
    n=len(cells); cw=w/n
    for i,(hi,en,km,arw) in enumerate(cells):
        x0=-w/2+cw*(i+.5)
        if i: m.box(x0-cw/2,-.06,z+.4,.05,.03,h-.45,'#f4f7f2',.4,WH)
        dtext(m,hi,x0+.05,z+h*.72,min(.42,cw/(len(hi)*.42+2.2)),'#ffffff',-.07); dtext(m,en,x0+.05,z+h*.42,min(.32,cw/(len(en)*.5+2.4)),'#ffffff',-.07); dtext(m,km,x0+cw*.42,z+h*.58,.34,'#ffffff',-.07)
        c,s=math.cos(arw),math.sin(arw); A=[(-.05,-.28),(.05,-.28),(.05,.08),(.18,.08),(0,.32),(-.18,.08),(-.05,.08)]
        m.add([(x0-cw*.43+u*c-v*s,-.07,z+h*.58+u*s+v*c) for u,v in A],[(0,1,2,6),(5,6,2,3,4)],'#ffffff',.4,WH)
    dtext(m,foot,0,z+.2,.2,'#ffffff',-.07,eps=2); m.box(0,-.06,z+.37,w-.2,.03,.03,'#f4f7f2',.4,WH); m.pop()
# ------------------------------------------------ buildings: front along x at y=0, looking to -y
def old(m,w,d,fl,c,trim,signs=(),arch_=False,balc=True,fh=3.4,bw=3.4,roofbits=True,gf=3.9,sh='gggs'):
    H=gf+fl*fh; k='round' if arch_ else 'rect'; s=.5 if arch_ else .8
    P=rect(w,d,0); P=ccw(P)
    m.push((0,0,gf)); wall(m,P[0],P[1],0,[(fh,.42,.72,k,s)]*fl,c,PL,bw=bw,trim=trim,back='#2e3436',par=.95)
    for i in (1,2,3): wall(m,P[i],P[(i+1)%4],0,[(fh,.3,.45,'rect',1.0)]*fl,c,PL,bw=5.5,trim=trim,back='#2e3436',par=.95,cornice=False)
    m.add([(x,y,fl*fh) for x,y in P],[(0,1,2,3)],'#c9bfae',0,RF); m.pop()
    for (p,q) in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0])): wall(m,p,q,0,[(gf,0,0,'rect',0)],c,PL,trim=trim,cornice=False)
    n=max(1,round(w/3.6)); sw=w/n
    for i in range(n): x=-w/2+(i+.5)*sw; shop(m,x,sw-.35,gf-.95,0,1 if sh[i%len(sh)]=='s' else 0); m.box(-w/2+i*sw,-.06,0,.36,.3,gf,trim,0,PL)
    m.box(w/2,-.06,0,.36,.3,gf,trim,0,PL); m.box(0,0,gf-.95,w,.3,.95,c,0,PL); m.box(0,-.55,gf-.02,w+.2,1.1,.14,trim,0,ST)
    if balc:
        for f in range(fl):
            if balc is True or f in balc: z=gf+f*fh; m.box(0,-.6,z,w*.96,1.25,.14,trim,0,ST); rail(m,-w*.48,w*.48,-1.18,z+.14,.85,'#6d716d' if f%2 else trim)
            for i in range(max(1,int(w//5))): ac(m,-w/2+2+i*4.6+rn.random(),-.05 if not balc is True else 0,gf+f*fh+2.45)
    for i,(t,bg,fg) in enumerate(signs[:n]): x=-w/2+(i+.5)*w/len(signs[:n]); board(m,t,x,gf-.92,w/len(signs[:n])-.15,.86,bg,fg,-.16,edge='#e9e2d0')
    if roofbits:
        for i in range(2): tank(m,-w/2+1.6+i*1.7,d*.6,H,'#22252a' if i else '#e9e9e4')
        m.box(w*.22,d*.55,H,3.0,3.2,2.5,c,0,PL); m.box(w*.22,d*.55,H+2.5,3.5,3.7,.15,trim,0,ST); m.box(w*.22-.4,d*.55-1.62,H,.9,.06,2,'#5b4030',0,WD)
    solL(m,-w/2,w/2,-.2,d,H)
    return H
def patt(m,w=14,d=12):   # corner house with a net of raised rings on cream plaster
    c,t='#ead9ae','#a5714d'; gf,fh,fl=4.3,3.6,3; H=gf+fl*fh; P=ccw(rect(w,d,0))
    def face(p,q,sho):
        L=math.dist(p,q); m.push((p[0],p[1],0),math.atan2(q[1]-p[1],q[0]-p[0])); n=round(L/4.4); b=L/n
        for f in range(fl):
            for i in range(n): bay(m,(i+.5)*b,gf+f*fh,b,fh,1.45,1.6,'rect',c,'#39443f',.45,0,.95,.35,PL,WD,None,4); X=(i+.5)*b; m.lathe(X,-.02,0,[(.001,0)],c,3) if 0 else None; m.box(X,-.12,gf+f*fh+2.62,1.9,.55,.14,t,0,ST); m.box(X,-.1,gf+f*fh+.86,1.8,.3,.1,t,0,ST); m.box(X,.3,gf+f*fh+.95,.06,.05,1.6,'#6b5a45',0,WD); m.box(X,.3,gf+f*fh+1.8,1.4,.05,.06,'#6b5a45',0,WD)
        r=1.06; nx=int(L/(2*r))+1
        for a in range(nx*2+1):
            for e in range(int(fl*fh/r)+1):
                if (a+e)%2: continue
                cx,cz=a*r,gf+e*r
                for k in range(12):
                    u,v=k*math.pi/6,(k+1)*math.pi/6; A=(cx+r*math.cos(u),cz+r*math.sin(u)); B=(cx+r*math.cos(v),cz+r*math.sin(v)); M_=((A[0]+B[0])/2,(A[1]+B[1])/2)
                    if not(.05<A[0]<L-.05 and .05<B[0]<L-.05 and gf+.05<A[1]<H-.1 and gf+.05<B[1]<H-.1): continue
                    lx=(M_[0]%b)-b/2; lz=(M_[1]-gf)%fh
                    if abs(lx)<.95 and .8<lz<2.75: continue
                    m.add([(A[0],-.05,A[1]),(B[0],-.05,B[1]),(cx+(B[0]-cx)*.93,-.05,cz+(B[1]-cz)*.93),(cx+(A[0]-cx)*.93,-.05,cz+(A[1]-cz)*.93)],[(3,2,1,0)],t,0,ST)
        m.box(L/2,.1,H,L,.3,1.0,c,0,PL); m.box(L/2,0,H+.95,L+.2,.5,.14,t,0,ST); m.box(L/2,-.3,gf-.05,L+.3,.7,.16,t,0,ST)
        if sho:
            n2=round(L/4.6)
            for i in range(n2): shop(m,(i+.5)*L/n2,L/n2-.4,gf-1.35); m.box(i*L/n2,-.05,0,.4,.35,gf,t,0,ST)
            m.box(L/2,0,gf-1.35,L,.3,1.35,'#2a2320',0,WH)
        else: m.add([(0,0,0),(L,0,0),(L,0,gf),(0,0,gf)],[(0,1,2,3)],c,0,PL)
        m.pop()
    for i in range(4): face(P[i],P[(i+1)%4],i in(0,1,3))
    m.add([(x,y,H) for x,y in P],[(0,1,2,3)],'#c9bfae',0,RF)
    for i in range(4): ac(m,-w/2+1.4+i*2.1,.1,H+1.1)
    tank(m,3,7,H); tank(m,4.6,7,H,'#22252a')
    board(m,'जय माता वैष्णो',0,gf-.6,w*.98,.75,'#b8332a','#ffe26a',-.2,edge='#f0c96a'); board(m,'भोजनालय',0,gf-1.45,w*.98,.85,'#17130f','#ffc21f',-.22)
    m.push((P[0][0],0,0),-math.pi/2); board(m,'शुद्ध शाकाहारी भोजन',-d/2,gf-.7,d*.9,.8,'#1f7a3d','#fff6d0',-.2); m.pop()
    m.push((P[1][0],0,0),math.pi/2); board(m,'शुद्ध शाकाहारी भोजन',d/2,gf-.7,d*.9,.8,'#1f7a3d','#fff6d0',-.2); m.pop()
    solL(m,-w/2,w/2,-.2,d,H)
def arcs(m,w=9.5,d=12,signs=('होटल आराम','#b3271f','#ffd76a'),low=('दुर्गा भोजनालय','#1b1b1d','#f3c12b'),c='#dcd8d2',t='#f1ede4'):   # deep arched verandahs on every floor
    gf,fh=4.2,3.7; H=gf+3*fh; P=ccw(rect(w,d,2.0)); m.push((0,0,gf)); block(m,P,0,[(fh,.4,.74,'rect',.2)]*3,c,PL,bw=3.2,trim=t,back='#33302c',par=.9); m.pop()
    for (x) in (-w/2,w/2): m.add([(x,2,0),(x,2+d,0),(x,2+d,gf),(x,2,gf)],[(0,1,2,3),(3,2,1,0)],c,0,PL); m.box(x*.985,1,gf,.25,2.1,3*fh+.9,c,0,PL)
    m.add([(-w/2,2+d,0),(w/2,2+d,0),(w/2,2+d,gf),(-w/2,2+d,gf)],[(3,2,1,0)],c,0,PL)
    n=round(w/3.1); b=w/n
    for f in range(3):
        z=gf+f*fh; m.box(0,.9,z-.12,w,2.3,.16,'#b9b2a4',0,ST)
        for i in range(n):
            x=-w/2+(i+.5)*b; O=arch(b*.76,fh*.8,'round',8)
            bay(m,x,z,b,fh,b*.76,2.9,'round',c,c,.28,0,0,0,PL,PL,t,8) if 0 else None
            R=b*.38; zc=z+1.75; PT=[(x-b/2,z),(x-R,z),(x-R,zc)]+[(x-R*math.cos(k*math.pi/10),zc+R*math.sin(k*math.pi/10)) for k in range(1,10)]+[(x+R,zc),(x+R,z),(x+b/2,z)]
            T=[(p[0],z+fh-.1) for p in PT]; V=[(p[0],yy,p[1]) for yy in (0,.28) for p in PT]; K=len(PT); V+=[(p[0],0,p[1]) for p in T]
            m.add(V,[(k,k+1,2*K+k+1,2*K+k) for k in range(2,K-3)]+[(0,1,2,2*K+2,2*K),(K-3,K-2,K-1,3*K-1,3*K-3)]+[(k,K+k,K+k+1,k+1) for k in range(1,K-2)]+[(k+1,K+k+1,K+k,k) for k in range(1,K-2)],c,0,PL)
            for k in range(2,K-3): m.tube((PT[k][0],-.03,PT[k][1]),(PT[k+1][0],-.03,PT[k+1][1]),.07,t,4,0,ST)
            m.box(x-b/2,-.08,z,.3,.24,fh,t,0,ST); rail(m,x-R,x+R,.1,z,.95,'#8f908a')
        m.box(w/2,-.08,z,.3,.24,fh,t,0,ST); m.box(0,-.1,z+fh-.22,w+.1,.4,.18,t,0,ST)
        if f<2: ac(m,-w/2+b*(1+f)-.1,-.1,z+1.2)
    m.box(0,1,H-.05,w,2.1,.12,'#c9bfae',0,RF); m.box(0,.05,H,w,.22,.9,c,0,PL)
    for i in range(n): x=-w/2+(i+.5)*b; shop(m,x,b-.3,gf-1.0,0,0); m.box(x-b/2,0,0,.3,.4,gf,t,0,ST)
    m.box(0,.1,gf-1,w,.3,1,'#2a2422',0,WH); board(m,signs[0],0,gf+fh-.2,w*.96,1.15,signs[1],signs[2],-.24,edge='#f3e6c0'); board(m,low[0],0,gf-.95,w*.98,1.0,low[1],low[2],-.1)
    tank(m,-2,7,H); solL(m,-w/2,w/2,-.2,d+2,H)
def colonial(m,w,d,c='#e2c88c',t='#f2e2b8',fl=1,signs=(),aw=()):   # long yellow two storey range with pilasters and a balustrade
    gf,fh=4.6,4.8; H=gf+fl*fh; P=ccw(rect(w,d,0)); n=round(w/3.5); b=w/n
    for f in range(fl):
        z=gf+f*fh
        for i in range(n):
            x=-w/2+(i+.5)*b; bay(m,x,z,b,fh,1.5,3.1,'round',c,'#4d5a50',.5,0,.7,.1,PL,WD,t,8)
            for s in (-1,1): m.box(x+s*.36,.42,z+.75,.62,.05,2.5,'#5f7466',0,WD); 
            m.box(x,-.14,z+.55,1.9,.35,.13,t,0,ST); m.box(x,-.12,z+3.95,1.9,.3,.16,t,0,ST); m.lathe(x,-.05,z+3.75,[(.001,0),(.16,.12),(.12,.34),(.001,.42)],t,6,0,ST)
        for i in range(n+1): x=-w/2+i*b; m.box(x,-.12,z,.5,.34,fh-.5,t,0,PL); m.box(x,-.16,z+fh-.62,.68,.46,.2,t,0,ST); m.box(x,-.16,z,.66,.44,.3,t,0,ST)
        m.box(0,-.2,z+fh-.4,w+.5,.65,.2,t,0,ST); m.box(0,-.32,z+fh-.2,w+.8,.95,.2,t,0,ST)
        for i in range(int(w/1.1)): m.box(-w/2+.3+i*1.1,-.4,z+fh-.4,.2,.35,.18,t,0,ST)
    for (p,q) in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0])): wall(m,p,q,0,[(gf,0,0,'rect',0)]+[(fh,.32,.6,'rect',.8)]*fl,c,PL,trim=t,back='#4d5a50')
    m.box(0,.15,H,w,.35,.22,t,0,ST); m.box(0,.15,H+.95,w,.42,.16,t,0,ST)
    for i in range(int(w/.6)): m.lathe(-w/2+.3+i*.6,.15,H+.2,[(.09,0),(.14,.22),(.08,.76)],t,4,0,ST)
    for i in range(0,n+1,2): m.box(-w/2+i*b,.15,H,.62,.55,1.35,t,0,PL); m.lathe(-w/2+i*b,.15,H+1.35,[(.28,0),(.36,.25),(.2,.5),(.001,.75)],t,8,0,ST)
    m.add([(x,y,H) for x,y in P],[(0,1,2,3)],'#c9bfae',0,RF)
    for i in range(n): x=-w/2+(i+.5)*b; shop(m,x,b-.5,gf-1.4,0,1 if i%4==3 else 0); m.box(x-b/2,-.08,0,.5,.34,gf,t,0,PL)
    m.box(w/2,-.08,0,.5,.34,gf,t,0,PL); m.box(0,0,gf-1.4,w,.3,1.4,c,0,PL); m.box(0,-.25,gf-.2,w+.3,.7,.2,t,0,ST)
    k=len(signs)
    for i,(s,bg,fg) in enumerate(signs): board(m,s,-w/2+(i+.5)*w/k,gf-1.36,w/k-.5,1.05,bg,fg,-.2,edge='#e6dcc0')
    for (i,cc) in aw: awning(m,-w/2+(i+.5)*b,gf-1.4,b,cc,-.25,1.9,None)
    solL(m,-w/2,w/2,-.2,d,H)
def flat(m,w,d,fl,c,frame,glass,signs=(),gf=4.4,fh=3.5,cols=None,vs=None,par=1.0,clad=None):   # modern block with framed glass and cladding joints
    H=gf+fl*fh; P=ccw(rect(w,d,0)); n=cols or round(w/3.6); b=w/n
    for f in range(fl):
        for i in range(n): x=-w/2+(i+.5)*b; z=gf+f*fh; bay(m,x,z,b,fh,b*.64,fh*.56,'rect',c,glass,.3,0,fh*.24,.75,WH,WH,frame,4); m.box(x,.24,z+fh*.24,.07,.07,fh*.56,frame,.2,WH); m.box(x,.24,z+fh*.55,b*.64,.07,.07,frame,.2,WH); m.box(x,-.1,z+fh*.2,b*.72,.3,.1,frame,.1,WH)
        m.box(0,-.03,gf+f*fh-.05,w,.1,.1,clad or frame,.1,WH)
    for (p,q) in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0])): wall(m,p,q,0,[(gf,0,0,'rect',0)]+[(fh,.35,.5,'rect',.9)]*fl,c,PL,trim=frame,back='#33404a',cornice=False,bw=4.5)
    m.add([(x,y,H) for x,y in P],[(0,1,2,3)],'#c9bfae',0,RF); m.box(0,.12,H,w,.3,par,c,.1,WH); m.box(0,.05,H+par,w+.15,.5,.12,frame,.1,WH)
    m.box(0,.55,0,w,.1,gf-1.1,'#26343a',.85,WH); k=round(w/2.4)
    for i in range(k+1): m.box(-w/2+i*w/k,.45,0,.1,.14,gf-1.1,frame,.3,WH)
    m.add([(-w/2,0,0),(w/2,0,0),(w/2,.6,0.1),(-w/2,.6,0.1)],[(0,1,2,3)],'#bdb6a8',0,ST)
    for x in (-w/2+.2,w/2-.2): m.box(x,.2,0,.4,.6,gf,c,.1,WH)
    m.box(0,.12,gf-1.1,w,.35,1.1,c,.1,WH)
    for i,(s,bg,fg) in enumerate(signs): k=len(signs); board(m,s,-w/2+(i+.5)*w/k,gf-1.05,w/k-.2,1.0,bg,fg,-.05)
    if vs: s,bg,fg=vs; m.box(w/2-.6,-.55,gf+.4,.3,1.0,fl*fh-1,bg,.4,WH); q=(fl*fh-1.6)/len(s); [dtext(m,ch,w/2-.6,gf+fl*fh-1.1-(i+.5)*q,min(.75,q*.8),fg,-1.07) for i,ch in enumerate(s)]
    solL(m,-w/2,w/2,-.2,d,H); return H
def place(m,LN,t,o,fn,turn=0,**k):   # building front on the line at offset o, looking at the road
    x,z=LN.W(t,o); a=LN.ang(t)+(math.pi if o>0 else 0)+turn   # -y of the piece must face the road
    m.push((*L2(x,z),0),a+turn); 
    fn(m,**k); m.pop()
def finish(key,m,floor=.42,extra=None):
    reset(); o=m.obj(key); e=export(o,True,floor); e['x'],e['z'],e['h']=OX,OZ,0; e['sol']=[s for s in SOL]; e.update(extra or {})
    for P,h in SOL:
        Q=[(P[i],P[i+1]) for i in range(0,len(P),2)]
        C=[(Q[i-1][0]*(1-t)+Q[i][0]*t,Q[i-1][1]*(1-t)+Q[i][1]*t) for i in range(len(Q)) for t in np.arange(0,1,.1)]
        if not all(free(c,.1) for c in C): print('ON ROAD h',h,[(round(a),round(b)) for a,b in Q])
    p='/home/claude/game/data/lm_%s.json'%key; json.dump(e,open(p,'w')); print(key,e['n'],e['t'],len(SOL),os.path.getsize(p)//1024,'KB'); SOL.clear()
import os
