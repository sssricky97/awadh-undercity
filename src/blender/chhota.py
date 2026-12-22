import sys; sys.argv=[sys.argv[0]]; sys.path.insert(0,'/home/claude/bl')
exec(open('/home/claude/bl/imam.py').read().split("def complex_(m):")[0])
# Chhota Imambara (Husainabad Mubarak): white and black stucco hall with a ribbed golden dome, long tank with a green iron bridge,
# the two small white tombs, the little golden domed mosque, gateway on the road and the Naubat Khana across it.
# frame: x along the road, y from the hall (0,0) toward the road (y=158)
OX,OZ=-2574,-2238; H_=-math.atan2(.423,.906)
W=lambda x,y:(OX+x*.906+y*.423,OZ+x*.423-y*.906)
WT,WT2,GY,DK,BKK,GLD,BLU='#f4f2ea','#ffffff','#b9beba','#2a2f31','#3b3029','#c8903a','#3f6fb8'
C1,C2,TR,DKB,BK=WT,WT2,WT2,'#4b4a46',BKK
HU=[]
def sol(P,h): HU.append([[round(c,2) for p in P for c in W(*p)],h])
def rc(x0,x1,y0,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def quad(m,x0,x1,z0,z1,y,col): m.add([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],col,0,PL)
def leaf(m,x,z,r,y,col=WT2,n=4,a0=0):   # flat little rosette
    for k in range(n):
        a=a0+k*2*math.pi/n; c,s=math.cos(a),math.sin(a); m.add([(x+c*r*.18,y,z+s*r*.18),(x+c*r*.6-s*r*.26,y,z+s*r*.6+c*r*.26),(x+c*r,y,z+s*r),(x+c*r*.6+s*r*.26,y,z+s*r*.6-c*r*.26)],[(3,2,1,0)] ,col,0,PL)
def panel(m,x,z,w,h,y):   # black panel with white scrollwork
    quad(m,x-w/2,x+w/2,z,z+h,y-.02,DK); n=max(1,round(w/(h*.95)))
    for i in range(n):
        u=x-w/2+(i+.5)*w/n; leaf(m,u,z+h/2,h*.4,y-.04,n=4); leaf(m,u,z+h/2,h*.27,y-.045,n=4,a0=math.pi/4)
    for (a,b,c,d) in ((x-w/2,x+w/2,z,z+.07),(x-w/2,x+w/2,z+h-.07,z+h)): quad(m,a,b,c,d,y-.05,WT2)
def spandrel(m,x,z0,w,ow,oh,h,y):   # leaves in the corners over an arch
    for s in (-1,1):
        for (u,v,r) in ((.40,.90,.34),(.44,.70,.26),(.30,.955,.22),(.46,.52,.18)): quad(m,x+s*u*w-r*.8,x+s*u*w+r*.8,z0+v*h-r*.8,z0+v*h+r*.8,y-.015,GY) if 0 else leaf(m,x+s*u*w,z0+v*h,r*w/4,y-.03,'#7d8584',5)
def spire(m,x,y,z,h,r=.42):   # slim pinnacle with an open kiosk and black cap
    m.lathe(x,y,z,[(r*1.5,0),(r*1.5,.35),(r,.5),(r*.92,h*.42),(r*1.35,h*.45),(r*1.35,h*.48),(r*.85,h*.5),(r*.8,h*.68),(r*1.6,h*.71),(r*1.6,h*.74),(.001,h*.74)],WT,8,0,PL)
    for k in range(4): a=k*math.pi/2+.78; m.cyl(x+r*1.05*math.cos(a),y+r*1.05*math.sin(a),z+h*.74,.09,.08,h*.13,WT2,4,0,PL)
    m.lathe(x,y,z+h*.87,[(r*1.55,0),(r*1.5,.08),(r*1.1,.14),(r*1.2,r*.55),(r*.8,r*1.1),(r*.25,r*1.45),(.05,r*1.6),(.08,r*1.9),(.001,r*2.5)],DK,10,.1,PL,.03)
def ppt(m,x0,x1,y,z,h=1.5,sp=1.5):
    n=max(1,round((x1-x0)/sp)); w=(x1-x0)/n
    for i in range(n):
        c=x0+(i+.5)*w; a,b=w*.31,w/2; q=[(-b,0),(-a,0),(-a,h*.5),(0,h*.8),(a,h*.5),(a,0),(b,0),(b,h),(-b,h)]
        for yy,fl in ((y-.14,0),(y+.14,1)):
            F=[(0,1,2,8),(2,3,8),(3,7,8),(3,4,7),(4,5,6,7)]; m.add([(c+u,yy,z+v) for u,v in q],[f[::-1] for f in F] if fl else F,WT,0,PL)
        V=[(c+u,yy,z+v) for yy in (y-.14,y+.14) for u,v in q[1:6]]; m.add(V,[(k,k+5,k+6,k+1) for k in range(4)],GY,0,PL)
        m.lathe(c,y,z+h+.1,[(.24,0),(.26,.2),(.001,.6)],WT2,4,0,PL)
    m.box((x0+x1)/2,y,z+h,x1-x0,.42,.1,GY,0,PL)
def rdome(m,x,y,z,r,prof,col,groove,lobes=26,gl=.3,depth=.085,lay=WH):
    """onion dome with real raised ribs: three points a rib, the valley in a darker colour"""
    N=lobes*4; V=[]; O4=(0,.17,.5,.83)
    for (a,h) in prof:
        for k in range(N):
            t=2*math.pi*(k//4+O4[k%4])/lobes; d=(1-depth*min(1,a*1.6)) if k%4==0 else 1.0+(.012 if k%4==2 else 0); V.append((x+a*r*d*math.cos(t),y+a*r*d*math.sin(t),z+h*r))
    A=[];B=[]
    for i in range(len(prof)-1):
        for k in range(N):
            f=(i*N+k,i*N+(k+1)%N,(i+1)*N+(k+1)%N,(i+1)*N+k); (B if k%4 in (0,3) else A).append(f)
    m.add(V,A,col,gl,lay); m.add(V,B,groove,gl*.6,lay)
ON=[(.97,0),(1.07,.16),(1.12,.42),(1.05,.74),(.84,1.05),(.54,1.28),(.26,1.42),(.12,1.52)]
def finial(m,x,y,z,r,col='#5a4a2c',fin=1.,gl=.5,moon=True):
    m.lathe(x,y,z,[(r*.3,0),(r*.26,r*.08),(r*.1,r*.2),(r*.17,r*.32),(r*.06,r*.42),(r*.13,r*.54),(r*.04,r*.64),(r*.08,r*.76),(r*.025,r*.86),(.001,r*1.28*fin)],col,8,gl,WH)
    if moon:
        a=[(r*.13*math.cos(t),r*.13*math.sin(t)) for t in np.linspace(-2.6,-.55,6)]
        for (u0,v0),(u1,v1) in zip(a,a[1:]): m.tube((x+u0,y,z+r*1.28*fin+v0+r*.1),(x+u1,y,z+r*1.28*fin+v1+r*.1),r*.02,'#d9a441',3,.6,WH)
def gdome(m,x,y,z,r,ribs=.055,col=GLD,fin=1.):
    big=r>3; rdome(m,x,y,z,r,ON if big else ON[::2]+[ON[-1]],col,'#80571f' if big else '#8a6226',26 if big else 9,.42); finial(m,x,y,z+r*1.46,r,fin=fin,moon=r>2)
def hall(m):
    PZ=1.8; m.box(0,2,0,74,46,PZ,'#e9e6dc',0,PL); m.box(0,2,PZ,74,46,.04,'#d8b79e',0,PV)
    # front of the terrace: blind arches, blue rails, wide steps in the middle and on both sides
    for s in (-1,1):
        for i in range(5): m.push((s*(22.6+i*2.9),25.02,0),math.pi); bay(m,0,0,2.9,1.7,1.7,1.35,'cusp',WT,'#cdd3d6',.15,0,0,0,PL,PL,None,3); m.pop()
        m.push((s*28.4,25,0)); 
        for z in (.35,.95): m.box(0,0,PZ+z,14.6,.06,.07,BLU,.2,WH)
        for i in range(30): m.box(-7.2+i*.5,0,PZ+.02,.045,.045,1.0,BLU,.2,WH)
        m.pop()
    for k in range(7): m.box(0,25+.45*k+.22,0,42,.45,PZ-.25*(k+1),'#dfe3e6' if k%2 else '#c9d4e2',0,ST)
    m.push((0,0,PZ),math.pi)      # -y is the front now
    # middle block: five big arches
    WX,DY,H1=31,22,10.4; y=-DY/2-3
    bw=WX/5
    for i in range(5):
        x=-WX/2+(i+.5)*bw; bay(m,x,0,bw,7.4,4.3,6.1,'cusp',WT,BKK,2.2,y,0,0,PL,WD,'#dfe2de',11); spandrel(m,x,0,bw,4.3,6.1,7.4,y)
        for t in (-1.4,0,1.4): m.box(x+t,y+2.12,0,.09,.05,5.2,'#5d4a3d',0,WD)
        panel(m,x,8.0,bw-.7,1.25,y)
    for x in [-WX/2+i*bw for i in range(6)]:
        m.box(x,y-.1,0,.55,.35,10.0,WT2,0,PL); 
        for z in np.arange(1.2,7.2,.95): leaf(m,x,z,.24,y-.29,DK,4)
    quad(m,-WX/2,WX/2,7.4,H1,y+.01,WT); m.box(0,y-.08,7.45,WX,.3,.2,GY,0,PL); m.box(0,y-.08,9.55,WX,.3,.2,GY,0,PL)
    m.box(0,y+DY/2+1.5,0,WX,DY+3-.02,.02,WT,0,PL)
    for s in (-1,1): m.push((s*WX/2,y+1.6,0),s*math.pi/2); wall(m,(-1.6,0),(1.6,0),0,[(5.2,.45,.72,'cusp',0),(5.2,.4,.6,'cusp',.8)],WT,PL,bw=3.2,trim=GY,back=BKK); m.pop()
    # wings: three small arches on two floors, panels between them
    WW=13.6
    for s in (-1,1):
        cx=s*(WX/2+WW/2); y2=-DY/2+.2
        for i in range(3):
            x=cx-WW/2+1.2+(i+.5)*(WW-2.4)/3; b=(WW-2.4)/3
            bay(m,x,0,b,4.6,2.3,3.7,'cusp',WT,BKK,.9,y2,0,0,PL,WD,'#dfe2de',7); spandrel(m,x,0,b,2.3,3.7,4.6,y2); bay(m,x,5.5,b,4.0,2.1,2.9,'cusp',WT,BKK,.7,y2,.5,0,PL,WD,'#dfe2de',7); spandrel(m,x,5.5,b,2.1,2.9,4.0,y2); panel(m,x,4.72,b-.3,.66,y2)
        quad(m,cx-WW/2,cx+WW/2,4.6,5.5,y2+.01,WT); quad(m,cx-WW/2,cx+WW/2,9.5,H1,y2+.01,WT)
        for x in (cx-WW/2+.6,cx+WW/2-.6):
            quad(m,x-.6,x+.6,0,9.5,y2,WT)
            for z in (1.2,2.7,6.3,7.8): quad(m,x-.36,x+.36,z-.6,z+.6,y2-.02,DK); leaf(m,x,z,.42,y2-.04); 
        panel(m,cx,9.6,WW-2.6,.62,y2)
        F=[(cx+s*WW/2,-DY/2+.2),(cx+s*WW/2,DY/2)]; F=F if s>0 else F[::-1]; wall(m,F[0],F[1],0,[(4.8,.5,.75,'cusp',.1),(5.6,.45,.62,'cusp',.8)],WT,PL,bw=4.4,trim=GY,back=BKK)
        m.box(cx,0,H1-.05,WW,DY,.1,'#cfccc2',0,PL)
    wall(m,(29.1,DY/2),(-29.1,DY/2),0,[(4.8,.45,.7,'cusp',.2),(5.6,.4,.6,'cusp',.8)],WT,PL,bw=5,trim=GY,back=BKK)
    m.box(0,-1.5,H1-.05,WX,DY+3,.1,'#cfccc2',0,PL)
    # deep dark eaves on brackets
    def eave(x0,x1,yy):
        m.add([(x0,yy,H1+.05),(x1,yy,H1+.05),(x1,yy-1.7,H1-.45),(x0,yy-1.7,H1-.45),(x0,yy,H1+.25),(x1,yy,H1+.25),(x1,yy-1.7,H1-.3),(x0,yy-1.7,H1-.3)],[(3,2,1,0),(4,5,6,7)[::-1] if 0 else (7,6,5,4),(0+3,2,6,7)[::-1] if 0 else (3,2,6,7)],'#8d8f8b',0,PL)
        for i in range(round((x1-x0)/1.3)): m.box(x0+.65+i*1.3,yy-.45,H1-.75,.16,.9,.62,WT2,0,PL)
    eave(-WX/2-.8,WX/2+.8,y); [eave(cx-WW/2-.2,cx+WW/2+1.5,-DY/2+.2) if cx>0 else eave(cx-WW/2-1.5,cx+WW/2+.2,-DY/2+.2) for cx in (-(WX+WW)/2,(WX+WW)/2)]
    # roof line: open parapets, pinnacles
    ppt(m,-WX/2+.4,WX/2-.4,y+.4,H1+.1,1.5,1.45)
    for s in (-1,1):
        a,b=sorted((s*(WX/2+.6),s*(WX/2+WW-.4))); ppt(m,a,b,-DY/2+.6,H1+.1,1.5,1.45); m.push((s*(WX/2+WW-.3),0,0),math.pi/2); ppt(m,-DY/2+.8,DY/2-.4,0,H1+.1,1.5,1.7); m.pop()
        for (x,yy,h) in ((s*(WX/2+WW-.3),-DY/2+.6,6.6),(s*(WX/2+.2),y+.5,7.6),(s*(WX/2+WW/2),-DY/2+.6,5.4),(s*(WX/2+WW-.3),DY/2-.5,6.0),(s*5.2,y+.5,5.6),(s*10.4,y+.5,5.6)): spire(m,x,yy,H1,h)
    m.box(0,DY/2-.3,H1,58,.4,1.2,WT,0,PL)
    # second tier and drum
    m.push((0,-.5,H1)); T=rect(25,15)
    for i in range(4): wall(m,T[i],T[(i+1)%4],0,[(3.6,.5,.72,'cusp',.5)],WT,PL,bw=2.5,trim=GY,back='#6d7473')
    m.box(0,0,3.55,25,15,.1,'#cfccc2',0,PL); m.box(0,-7.6,3.5,25.8,.6,.2,GY,0,PL); ppt(m,-12.2,12.2,-7.2,3.65,1.3,1.35)
    for s in (-1,1): m.push((s*12.2,0,0),math.pi/2); ppt(m,-7,7,0,3.65,1.3,1.75); m.pop(); spire(m,s*12.3,-7.2,3.6,5.6,.38); spire(m,s*12.3,7,3.6,5,.36); spire(m,s*7.0,-7.2,3.6,4.8,.34)
    for k in range(16):
        a=k*math.pi/8; m.push((0,0,3.6),a); bay(m,0,0,2*6.1*math.tan(math.pi/16)*1.02,3.4,1.2,2.4,'cusp',WT,'#565c5b',.35,-6.1,.4,0,PL,WD,GY,4); m.pop(); m.lathe(6.35*math.cos(a+.196),6.35*math.sin(a+.196),7.0,[(.2,0),(.3,.2),(.2,.5),(.001,1.0)],WT2,6,0,PL)
    m.cyl(0,0,7.0,6.5,6.3,.5,GY,32,0,PL); m.cyl(0,0,7.5,5.9,5.8,.7,WT,32,0,PL); gdome(m,0,0,8.1,5.6,.05,'#b98a3e'); m.pop()
    for s in (-1,1): m.cyl(s*(WX/2+WW/2),1.5,H1,3.1,3.0,2.0,WT,12,0,PL); gdome(m,s*(WX/2+WW/2),1.5,H1+2,2.6,.05,'#6b604a',.8)
    m.pop()
def tomb(m,s):   # small white copy of the Taj, front toward the tank
    m.push((s*39,72,0),-s*math.pi/2); m.box(0,0,0,24,24,1.0,'#efece2',0,PL)
    for k in range(4): m.box(0,-12-.2-k*.4,0,5,.4,.8-k*.2,'#e2ddcf',0,ST)
    m.push((0,0,1.0)); P=[(6.6,-4.6),(6.6,4.6),(4.6,6.6),(-4.6,6.6),(-6.6,4.6),(-6.6,-4.6),(-4.6,-6.6),(4.6,-6.6)]
    for i in range(8):
        a,b=P[i],P[(i+1)%8]; L=math.dist(a,b); m.push(((a[0]+b[0])/2,(a[1]+b[1])/2,0),math.atan2(b[1]-a[1],b[0]-a[0])) 
        if L>5:
            bay(m,0,0,4.4,7.6,3.0,6.0,'mughal',WT2,'#5a5f60',1.1,-.25,0,0,PL,PL,GY,8); m.box(0,-.1,7.6,4.8,.5,.7,WT2,0,PL)
            for t in (-3.4,3.4):
                for z in (.2,3.5): bay(m,t,z,2.4,3.3,1.3,2.3,'mughal',WT,'#7d8484',.5,0,.3,0,PL,PL,GY,4)
                m.lathe(t/3.4*2.4,-.25,0,[(.2,0),(.16,8.6),(.28,8.7),(.001,9.4)],WT2,6,0,PL)
        else:
            for z in (.2,3.5): bay(m,0,z,L,3.3,1.5,2.4,'mughal',WT,'#7d8484',.6,0,.3,0,PL,PL,GY,4)
        quad(m,-L/2,L/2,0,.2,0,WT); quad(m,-L/2,L/2,6.8,7.4,0,WT); m.pop()
    m.add([(x,y,7.3) for x,y in P],[tuple(range(8))],'#d8d5ca',0,PL); m.cyl(0,0,7.3,3.3,3.2,1.8,WT2,24,0,PL); dome(m,0,0,9.1,3.1,WT2,PL,0,28,True,1.25,.8)
    for a in (-1,1):
        for b in (-1,1): chhatri(m,a*3.9,b*3.9,7.4,.85,WT2,PL,1.5,8); minaret(m,a*10.8,b*10.8,0,.62,12,WT2,PL,2)
    m.pop(); m.pop()
def mosque(m):
    m.push((-46,34,0),math.pi/2); m.box(0,0,0,20,12,1.2,'#e9e6dc',0,PL)      # opens toward +x, the court
    for k in range(4): m.box(0,-6-.2-k*.4,0,6,.4,1.0-k*.25,'#dcd8cc',0,ST)
    m.push((0,1,1.2))
    for x,w,h in ((-6,5,6.2),(0,7,7.6),(6,5,6.2)): bay(m,x,0,w,h,w*.6,h*.74,'cusp',WT,BKK,1.3,-4,0,0,PL,WD,GY,9); panel(m,x,h-.95,w-.6,.7,-4)
    F=[(8.5,-4),(8.5,4),(-8.5,4),(-8.5,-4)]
    for i in range(3): wall(m,F[i],F[i+1],0,[(6.2,.4,.7,'cusp',.3)],WT,PL,bw=4,trim=GY,back=BKK)
    m.box(0,0,6.1,17,8,.12,'#cfccc2',0,PL); m.box(0,-3.8,6.2,7,.4,1.4,WT,0,PL); ppt(m,-8.3,-3.5,-3.8,6.2,1.1,1.2); ppt(m,3.5,8.3,-3.8,6.2,1.1,1.2)
    for x,r in ((-5.4,1.6),(0,2.4),(5.4,1.6)): m.cyl(x,0,6.2,r*1.04,r,1.2,WT,18,0,PL); gdome(m,x,0,7.4,r,.05,'#d9a030',.8)
    for x in (-8.4,8.4): minaret(m,x,-3.8,-1.2,.7,14,WT2,PL,2,GLD)
    m.pop(); m.pop()
def wgate(m,Y,face):   # white gateway, open arch through the middle; face=-1 front toward the road(+y) either way both sides are dressed
    m.push((0,Y,0)); D=7
    def f():
        y=-D/2; thru(m,0,0,8.4,9.6,5.4,7.6,'cusp',WT,BK,D/2,y,0,0,PL,WD,GY,11); spandrel(m,0,0,8.4,5.4,7.6,9.6,y); panel(m,0,9.7,7.4,1.1,y)
        quad(m,-4.2,4.2,9.6,11.2,y+.005,WT)
        for s in (-1,1):
            for z,h in ((0,4.6),(4.6,3.8)): bay(m,s*6.7,z,5,h,2.5,h*.72,'cusp',WT,'#8d9492' if z==0 else BKK,.6,y,.3 if z else 0,0,PL,PL,GY,6); spandrel(m,s*6.7,z,5,2.5,h*.72,h,y)
            m.box(s*4.2,y-.12,0,.5,.4,11.4,WT2,0,PL); quad(m,s*6.7-2.5,s*6.7+2.5,8.4,8.8,y,GY)
            ppt(m,*sorted((s*4.7,s*9.1)),y+.35,8.8,1.2,1.25)
        m.box(0,y-.3,11.2,9.6,.9,.22,'#8d8f8b',0,PL); m.box(s*0,y-.2,8.55,18.8,.6,.2,GY,0,PL)
        V=[(-3.6,y,11.4),(3.6,y,11.4),(3.0,y,12.6),(1.6,y,13.3),(0,y,14.4),(-1.6,y,13.3),(-3.0,y,12.6)]; m.add(V,[tuple(range(7))],WT2,0,PL); leaf(m,0,12.7,.8,y-.03,DK,8)
    f(); m.push((0,0,0),math.pi); f(); m.pop(); m.box(0,0,11.3,8.6,D-.1,.3,WT,0,PL); m.box(0,0,12,6,D-.2,.5,WT,0,PL)
    for s in (-1,1): m.box(s*6.7,0,8.7,5,D,.12,'#cfccc2',0,PL); m.push((s*9.2,0,0),s*math.pi/2); wall(m,(-D/2,0),(D/2,0),0,[(8.8,.5,.6,'cusp',.4)],WT,PL,bw=3.5,trim=GY,back='#8d9492'); m.pop()
    for sx in (-1,1):
        for sy in (-1,1): spire(m,sx*4.3,sy*(D/2-.3),11.2,5.2,.42); spire(m,sx*9.1,sy*(D/2-.3),8.7,4.8,.4)
    gdome(m,0,0,12.4,1.7,.05,'#c8903a',.8) ; m.pop()
def lowwall(m,p,q,h=4.2,both=False):   # left side of p->q is plain unless both
    L=math.dist(p,q); n=max(1,round(L/4)); w=L/n; m.push(((p[0]+q[0])/2,(p[1]+q[1])/2,0),math.atan2(q[1]-p[1],q[0]-p[0]))
    for a in (0,math.pi):
        m.push((0,0,0),a)
        if both or a==0:
            for i in range(n): bay(m,-L/2+(i+.5)*w,0,w,h-.7,2.5,2.7,'round',WT,'#dfe1dd',.2,-.3,.2,0,PL,PL,None,2)
            quad(m,-L/2,L/2,h-.7,h,-.3,WT)
        else: quad(m,-L/2,L/2,0,h,-.3,WT)
        m.pop()
    m.box(0,0,h,L,.75,.14,GY,0,PL); k=round(L/1.4)
    for i in range(k): m.lathe(-L/2+(i+.5)*L/k,0,h+.14,[(.4,0),(.44,.25),(.001,.95)],WT2,4,0,PL)
    m.pop()
def building(m):
    hall(m); tomb(m,1); tomb(m,-1); mosque(m); wgate(m,146,1); wgate(m,171,-1)
    lowwall(m,(9.3,146),(62,146),both=True); lowwall(m,(-62,146),(-9.3,146),both=True)
    lowwall(m,(62,146),(62,-24)); lowwall(m,(-62,-24),(-62,146)); lowwall(m,(62,-24),(-62,-24)); lowwall(m,(62,-6),(37,-6)); lowwall(m,(-37,-6),(-62,-6))
    lowwall(m,(9.3,171),(30,171)); lowwall(m,(-30,171),(-9.3,171))
def garden(m):
    W_='#ffffff'; rn=random.Random(11)
    # tank: raised white kerb, green water, the iron bridge
    x1,y0,y1=6,44,122; L=y1-y0; cy=(y0+y1)/2
    for (x,y,w,d) in ((-x1-.45,cy,.9,L+1.8),(x1+.45,cy,.9,L+1.8),(0,y0-.45,2*x1,.9),(0,y1+.45,2*x1,.9)): m.box(x,y,0,w,d,.62,'#f1efe6',0,ST); m.box(x,y,.62,w+.2 if w<2 else w,d+.2 if d<2 else d,.08,'#cfd3cf',0,ST)
    m.add([(-x1,y0,.38),(x1,y0,.38),(x1,y1,.38),(-x1,y1,.38)],[(0,1,2,3)],'#a9d8b4',0,31)
    for i in range(6): m.lathe(0,y0+7+i*12.8,.3,[(.3,0),(.2,.5),(.32,.55),(.05,.6),(.04,1.0),(.001,1.05)],'#e9e6dc',8,.2,ST)
    G='#1f7a55'; by=72; n=14; R=[(-8.2+16.4*i/n,.15+1.9*math.sin(math.pi*i/n)) for i in range(n+1)]
    for (a,z0),(b,z1) in zip(R,R[1:]):
        m.add([(a,by-1.3,z0),(b,by-1.3,z1),(b,by+1.3,z1),(a,by+1.3,z0),(a,by-1.3,z0-.18),(b,by-1.3,z1-.18),(b,by+1.3,z1-.18),(a,by+1.3,z0-.18)],[(0,1,2,3),(7,6,5,4),(4,5,1,0),(3,2,6,7)],'#3a8f69',0,WD)
        for s in (-1.3,1.3):
            for h in (.55,1.0): m.tube((a,by+s,z0+h),(b,by+s,z1+h),.035,G,4,.3,WH)
            m.tube((a,by+s,z0),(a,by+s,z0+1.02),.035,G,4,.3,WH); m.tube((a,by+s,z0+.05),(b,by+s,z1+.95),.02,G,3,.3,WH); m.tube((a,by+s,z0+.95),(b,by+s,z1+.05),.02,G,3,.3,WH)
    for s in (-1,1):
        for y in (by-1.3,by+1.3): m.lathe(s*8.2,y,0,[(.16,0),(.16,1.3),(.24,1.4),(.001,1.75)],G,8,.3,WH)
    sol(rc(-6.95,6.95,y0-.95,y1+.95),2.2)
    # paved walks with kerbs, hedges, cones, pots, roses, lamp posts
    for s in (-1,1):
        m.box(s*10.6,84,-.03,7.0,92,.08,'#e2b79c',0,PV); m.box(s*14.3,84,-.02,.3,92,.18,'#f1efe6',0,ST)
        for (a,b) in ((41,58),(86,104),(107,124)):
            m.box(s*15.4,(a+b)/2,0,1.0,b-a,.85,W_,0,GR); sol(rc(min(s*14.9,s*15.9),max(s*14.9,s*15.9),a,b),.9)
        for y in np.arange(43,124,5.4):
            if abs(y-by)<3.5: continue
            q=.55; m.lathe(s*8.1,y,0,[(q*.7,0),(q*1.15,.35),(q*.95,1.0),(q*.5,1.7),(.001,2.15)],W_,9,0,GR)
        for y in np.arange(45.7,124,5.4):
            m.lathe(s*13.4,y,0,[(.24,0),(.36,.5),(.4,.58),(.001,.58)],'#c0532f',9,0,ST); posy(m,s*13.4,y,.56,rn,1.5)
        for y in np.arange(44,122,9):
            for x in (22,29,36,46):
                if abs(x-39)<14 and abs(y-72)<16 or y<46 and s<0: continue
                r=.6+.35*rn.random(); m.lathe(s*(x+rn.random()*3),y+rn.random()*3,0,[(r*.7,0),(r*1.2,r*.6),(r*1.05,r*1.4),(.001,r*2)],W_,8,0,GR)
            for k in range(4): posy(m,s*(17.2+.3*rn.random()),y+k*1.3,.02,rn,1.7)
        for y in (48,84,120):
            m.lathe(s*14.2,y,0,[(.3,0),(.3,.3),(.12,.45),(.09,4.4),(.2,4.5)],'#26282a',8,.3,WH)
            for t in (-.6,.6): m.tube((s*14.2,y,4.3),(s*14.2+t,y,4.7),.04,'#26282a',4,.3,WH); m.lathe(s*14.2+t,y,4.7,[(.1,0),(.24,.12),(.26,.35),(.12,.6),(.001,.75)],'#fff3d0',8,.7,WH)
            sol(rc(s*14.2-.3,s*14.2+.3,y-.3,y+.3),5)
    m.box(0,133,-.03,26,20,.07,'#e2b79c',0,PV); m.box(0,36,-.03,40,14,.07,'#e2b79c',0,PV)
    # the brass fish that turns with the wind, on its mast behind the gate
    m.lathe(0,134,0,[(1.1,0),(1.1,.4),(.7,.5),(.7,1.0),(.16,1.2),(.1,8.6),(.2,8.7),(.001,9)],'#efece2',12,.1,ST); sol(rc(-1,1,133,135),3)
    V=[];F=[]; prof=[(-1.3,.02,.02),(-1.0,.22,.12),(-.5,.42,.22),(0,.44,.24),(.5,.3,.16),(.85,.12,.07)]
    for (x,h,w) in prof: V+=[(x+h_*0 if 0 else x+w*0+c*0, 134+w*math.sin(t),9.3+h*math.cos(t)) for t in np.arange(8)*math.pi/4 for c in (0,) for h_ in (0,)]
    for i in range(5):
        for k in range(8): F.append((i*8+k,i*8+(k+1)%8,(i+1)*8+(k+1)%8,(i+1)*8+k))
    m.add(V,F,'#d9a030',.6,WH); m.add([(.8,134,9.3),(1.5,134,9.85),(1.3,134,9.3),(1.5,134,8.75)],[(0,1,2,3),(3,2,1,0)],'#d9a030',.6,WH)
def out(key,fn,extra,floor=.45):
    reset(); m=M(); fn(m); o=m.obj(key); e=export(o,True,floor); e['x'],e['z'],e['h']=OX,OZ,H_; e.update(extra())
    p='/home/claude/game/data/lm_%s.json'%key; json.dump(e,open(p,'w')); print(key,e['n'],e['t'],os.path.getsize(p)//1024,'KB')
exec("def posy"+open('/home/claude/bl/imam.py').read().split("def posy")[1].split("\ndef ")[0])
out('chhota',building,lambda:dict(mat=1)); out('chbag',garden,lambda:dict(mat=1,sol=HU))
