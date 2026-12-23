# Vidhan Sabha and its road, Burlington side -> Hazratganj crossing, after two street videos. No state emblem, no real persons, no party names.
exec(open('/home/claude/bl/hz.py').read().split("w=_o.environ.get('ONLY'")[0])
HZ=VM=Line([(827.5,1332.8),(905,1298),(971,1265.5),(1106,1182),(1194,1113.5),(1344.5,972.5),(1436.5,882),(1478,845),(1559.5,763.5),(1588,730)])
SA,SB,SC='#fbe9d0','#fff6e8','#ecd8b9'      # light brown Mirzapur sandstone
GN,RD='#2c8a5e','#a9503c'
def atx(m,x,fn,y=0): m.push((x,y,0),0); fn(); m.pop()
def tubes(m,P,r,c,n=3,y=0): [m.tube((a[0],y,a[1]),(b[0],y,b[1]),r,c,n,0,ST) for a,b in zip(P,P[1:])]
def brk(m,x0,x1,z,sp=.85,d=.8,c=SB):
    n=max(1,round((x1-x0)/sp)); 
    for i in range(n): x=x0+(i+.5)*(x1-x0)/n; m.add([(x-.13,-d,z),(x+.13,-d,z),(x+.13,0,z-.75),(x-.13,0,z-.75),(x-.13,0,z),(x+.13,0,z)],[(3,2,1,0),(0,4,3),(1,2,5)],c,0,ST)
def rosette(m,x,z,r,y,n=8,c=SB):    # carved wheel of petals, an ornament
    disc(m,x,y+.1,z,r,SC,20,0)
    ring=[(x+q*r*math.cos(k*math.pi/10),y+dy,z+q*r*math.sin(k*math.pi/10)) for q,dy in ((1,-.12),(.8,-.12)) for k in range(20)]; m.add(ring,[(k,(k+1)%20,20+(k+1)%20,20+k) for k in range(20)],c,0,ST)
    for k in range(n): a=k*2*math.pi/n; m.add([(x,y-.04,z),(x+.42*r*math.cos(a-.22),y-.14,z+.42*r*math.sin(a-.22)),(x+.78*r*math.cos(a),y-.06,z+.78*r*math.sin(a)),(x+.42*r*math.cos(a+.22),y-.14,z+.42*r*math.sin(a+.22))],[(0,1,2,3)],c,0,ST)
    disc(m,x,y-.18,z,r*.16,c,10,0)
def carve(m,x,z,s,y,f=1):   # leaf scroll in low relief
    P=[(x+f*s*(.1+.42*u)*math.cos(u*4.2-.6),z+s*(.1+.42*u)*math.sin(u*4.2-.6)) for u in np.linspace(0,1,8)]; tubes(m,P,.07*s+.02,SB,3,y); disc(m,P[0][0],y-.05,P[0][1],.13*s,SB,7,0)
VH=(1.1,5.4,5.0)
def vbay(m,x,w,sub=True):    # one bay of the wings: arched green window below, a pair above
    z=0; m.box(x,-.12,0,w,.24,VH[0],SC,0,ST); m.box(x,-.2,VH[0]-.18,w,.42,.18,SB,0,ST); z=VH[0]
    ow=min(1.7,w*.46); bay(m,x,z,w,VH[1],ow,3.2,'round',SA,GN,.42,0,.75,.35,ST,WH,None,5)
    A=[(x+p[0]*1.17,z+.75+p[1]*1.05) for p in arch(ow,3.2,'round',5)][1:-1]; tubes(m,A,.12,SB,3,-.05); m.box(x,-.14,z+3.95,.32,.3,.55,SB,0,ST); m.box(x,-.12,z+.55,ow+.5,.3,.18,SB,0,ST)
    m.box(x,.24,z+.75,.07,.08,3.0,'#17503a',.3,WH); m.box(x,.24,z+2.4,ow,.08,.07,'#17503a',.3,WH)
    for k in (.9,1.8,2.7): 
        for s in (-1,1): m.box(x+s*(w/2-(w-ow)/4+.0),-.03,z+k,(w-ow)/2-.5,.06,.05,SC,0,ST)
    z+=VH[1]; m.box(x,-.22,z-.3,w,.5,.32,SB,0,ST); m.box(x,-.1,z-.48,w,.2,.12,SC,0,ST)
    for s in (-1,1): bay(m,x+s*w/4,z,w/2,VH[2],w*.24,2.3,'rect',SA,GN,.34,0,.8,.35,ST,WH,None,2); m.box(x+s*w/4,-.1,z+3.2,w*.32,.26,.16,SB,0,ST); m.box(x+s*w/4,.2,z+.8,.06,.06,2.2,'#17503a',.3,WH)
    m.box(x,-.1,z+.62,w*.8,.26,.14,SB,0,ST)
    m.lathe(x,-.1,z+.8,[(.17,0),(.13,.12),(.11,2.1),(.2,2.35)],SB,6,0,ST)
def vtop(m,L,z,par=2.1):     # frieze, bracket cornice and the plain attic of the wings
    m.box(L/2,-.1,z-.95,L,.2,.14,SB,0,ST); brk(m,0,L,z); m.box(L/2,-.5,z,L+.3,1.15,.22,SB,0,ST); m.box(L/2,-.55,z+.22,L+.3,1.3,.16,SC,0,ST)
    m.box(L/2,.25,z+.38,L,.5,par-.2,SA,0,ST); m.box(L/2,.2,z+par+.18,L+.1,.8,.2,SB,0,ST); m.box(L/2,-.02,z+.75,L,.1,.1,SB,0,ST)
def vwall(m,p,q,bw=4.1,mid=False):
    L=math.dist(p,q); 
    if L<.5: return
    m.push((p[0],p[1],0),math.atan2(q[1]-p[1],q[0]-p[0])); n=max(1,round(L/bw)); w=L/n
    for i in range(n): vbay(m,(i+.5)*w,w)
    for i in range(n+1): x=max(.25,min(L-.25,i*w)); m.box(x,-.14,VH[0],.5,.34,VH[1]-.5,SB,0,ST); m.box(x,-.12,VH[0]+VH[1],.42,.3,VH[2]-1.0,SB,0,ST); m.box(x,-.18,VH[0]+VH[1]+VH[2]-1.3,.62,.42,.35,SB,0,ST)
    vtop(m,L,sum(VH)); m.pop()
def porch2(m,w=7.6,d=2.4):      # tall arch in the middle of each wing
    H=sum(VH); bay(m,0,0,w,H,4.0,8.4,'round',SA,'#4b3a2c',1.8,-d,0,.05,ST,WD,None,8); A=[(p[0]*1.13,p[1]*1.03) for p in arch(4.0,8.4,'round',8)][1:-1]; tubes(m,A,.2,SB,4,-d-.08)
    for s in (-1,1): m.add([(s*w/2,-d,0),(s*w/2,.6,0),(s*w/2,.6,H+2.5),(s*w/2,-d,H+2.5)],[(0,1,2,3),(3,2,1,0)],SA,0,ST); m.box(s*(w/2-.45),-d-.15,0,.8,.4,H-.9,SB,0,ST); m.box(s*(w/2-.45),-d-.2,H-1.4,1.0,.55,.5,SB,0,ST); carve(m,s*2.5,8.6,1.5,-d-.08,s)
    m.box(0,-d-.1,8.75,.7,.5,1.0,SB,0,ST); m.push((-w/2,-d,0),0); vtop(m,w,H); m.pop(); m.box(0,-d+1.4,H+2.4,w,3.2,.12,'#d8c9a8',0,RF); bay(m,0,.0,3.4,8,2.6,6.6,'round',SC,GN,.2,-d+1.75,0,.3,ST,WH,SB,5); m.box(0,-d-.5,0,w-.6,1.2,.3,'#c9a98a',0,ST)
    rail(m,-2,2,-d+.4,4.6,1.0,'#3a4a42',.35)
def figure(m,x,y,z,s=1,c='#d9bd8c',lay=ST):    # draped stone figure
    m.lathe(x,y,z,[(.42*s,0),(.38*s,.5*s),(.27*s,1.1*s),(.36*s,1.55*s),(.34*s,1.75*s),(.12*s,1.95*s),(.1*s,2.02*s)],c,8,0,lay); m.lathe(x,y,z+2.0*s,[(.08*s,0),(.17*s,.12*s),(.17*s,.26*s),(.001,.4*s)],c,7,0,lay)
def leader(m,x,y,z,s=1,c='#33312e',a=0):   # an unnamed statesman, cast metal
    m.push((x,y,z),a)
    for q in (-1,1): m.lathe(q*.17*s,0,0,[(.2*s,0),(.16*s,.1*s),(.15*s,.8*s)],c,7,.5,WH); m.tube((q*.44*s,0,2.2*s),(q*.55*s,-.08*s,1.45*s),.12*s,c,6,.5,WH); m.tube((q*.55*s,-.08*s,1.45*s),(q*.46*s,-.28*s,1.05*s),.1*s,c,6,.5,WH)
    m.lathe(0,0,.62*s,[(.4*s,0),(.38*s,.6*s),(.42*s,1.25*s),(.46*s,1.6*s),(.36*s,1.78*s),(.13*s,1.86*s),(.12*s,1.96*s)],c,10,.5,WH); m.lathe(0,-.02*s,2.54*s,[(.1*s,0),(.19*s,.12*s),(.2*s,.28*s),(.13*s,.44*s),(.001,.5*s)],c,9,.5,WH); m.pop()
def flagp(m,x,y,z,h=9,s=1):
    m.lathe(x,y,z,[(.09,0),(.05,h),(.09,h+.05),(.001,h+.2)],'#d9d9d4',6,.5,WH)
    for r,c in enumerate(('#ef8a2c','#f6f4ee','#2f8a45')):
        V=[(x+.08+u*.42*s,y+.22*s*math.sin(u*.9),z+h-(r+q)*.62*s-.1*math.sin(u*.8)) for u in range(7) for q in (0,1)]; F=[(2*u,2*u+1,2*u+3,2*u+2) for u in range(6)]; m.add(V,F+[f[::-1] for f in F],c,.2,WH)
def portico(m):     # 24 m wide, three arches, looks to -y
    W,H=25.0,14.6; ow,oh=5.7,10.6; b=6.9
    for i in (-1,0,1):
        x=i*b; bay(m,x,.0,b,H-1.2,ow,oh,'round',SA,'#d9a758',7.5,0,0,.0,ST,PL,None,10); A=[(x+p[0]*1.10,p[1]*1.025) for p in arch(ow,oh,'round',10)][1:-1]; tubes(m,A,.2,SB,4,-.06); A=[(x+p[0]*1.2,p[1]*1.05) for p in arch(ow,oh,'round',10)][5:-5]; tubes(m,A,.09,SC,3,-.04)
        m.box(x,-.25,oh-.15,.75,.6,1.15,SB,0,ST); carve(m,x,oh+.55,.5,-.6)
        bay(m,x,0,3.4,7.6,2.2,5.4,'round',SC,GN,.25,7.1,0,.3,ST,WH,SB,6); m.box(x,6.9,7.7,3.8,.5,.3,SB,0,ST); lant(m,x,3.5,8.2,1.4); m.tube((x,3.5,8.8),(x,3.5,10.8),.03,BK,4,.3,WH)
        for s in (-1,1): carve(m,x+s*(b/2-.55),oh+.9,1.5,-.1,-s)
    for i in (-1.5,-.5,.5,1.5):
        for s in (-.42,.42):      # paired columns
            x=i*b+s; m.box(x,-.35,0,.78,.78,1.2,SB,0,ST); m.lathe(x,-.35,1.2,[(.4,0),(.42,.15),(.33,.3),(.31,3.2),(.27,5.6),(.36,5.75),(.3,5.9),(.46,6.4)],SB,10,0,ST); m.box(x,-.35,7.6,.9,.9,.22,SB,0,ST)
        figure(m,i*b,-.25,9.6,1.0,SB)
        m.box(i*b,-.4,9.35,1.3,.9,.25,SB,0,ST)
    for s in (-1,1):       # corner piers with stone caps
        x=s*(W/2-.95); m.box(x,1.6,0,2.0,4.4,H-1.0,SA,0,ST); m.box(x,1.5,0,2.3,4.7,1.2,SC,0,ST); [m.box(x+q*.7,-.65,1.3,.3,.14,H-3.6,SB,0,ST) for q in (-1,1)]; m.box(x,1.5,H-2.2,2.3,4.7,.4,SB,0,ST)
        m.box(x,.6,H+.3,2.1,2.1,2.4,SA,0,ST); m.box(x,.6,H+2.7,2.5,2.5,.25,SB,0,ST); m.box(x,.6,H+2.95,1.7,1.7,.5,SB,0,ST); m.box(x,.6,H+3.45,1.1,1.1,.3,SC,0,ST)
        m.add([(s*W/2,0,0),(s*W/2,10,0),(s*W/2,10,H),(s*W/2,0,H)],[(0,1,2,3),(3,2,1,0)],SA,0,ST)
        for f in (2.0,8.2): m.push((s*W/2,6.4,0),s*math.pi/2); bay(m,0,f,5,4.5,1.7,3,'round',SA,GN,.3,-.05,.4,.3,ST,WH,SB,5); m.pop()
    brk(m,-W/2,W/2,H,.8,1.1); m.box(0,3,H-1.35,W,6.6,.22,SB,0,ST); m.box(0,3,H,W+1.6,8.6,.28,SB,0,ST); m.box(0,3,H+.28,W+1.9,8.9,.2,SC,0,ST)
    for s in (-1,1): m.push((s*W/2,0,0),s*math.pi/2); brk(m,0,8,H,.8,.7) if s>0 else brk(m,-8,0,H,.8,.7); m.pop()
    m.box(0,.7,H+.48,W-4.4,.7,1.15,SA,0,ST); m.box(0,.7,H+1.6,W-4,.95,.2,SB,0,ST)
    m.box(0,.5,H+.48,4.6,1.0,1.9,SA,0,ST); m.box(0,.5,H+2.3,3.4,1.0,1.2,SA,0,ST); rosette(m,0,H+2.15,1.62,-.12)
    for s in (-1,1): carve(m,s*2.6,H+1.2,1.5,-.1,s); P=[(s*(1.7+1.9*u),H+3.3-1.55*u**.6) for u in np.linspace(0,1,6)]; tubes(m,P,.22,SB,4,.3)
    flagp(m,0,1.6,H+3.4,6.5,1.15)
    for k in range(7): m.box(0,-1.2-k*.42,0,W-5.2,.46,1.05-k*.15,'#b8674e' if k%2 else '#c47a60',0,ST)
    m.box(0,3.3,.9,W-3,8.4,.14,'#d9c7a6',.45,ST)
def vdome(m,x,y,z):    # octagon with eight figure piers, ribbed dome, open lantern
    m.push((x,y,z),math.pi/8*0); R=11.2
    m.cyl(0,0,0,R+1.0,R+1.0,2.6,SA,8,0,ST,False,math.pi/8); m.cyl(0,0,2.6,R+1.5,R+1.5,.35,SB,8,0,ST,False,math.pi/8)
    for k in range(8):
        m.push((0,0,2.95),k*math.pi/4); ap=(R)*math.cos(math.pi/8); w=2*R*math.sin(math.pi/8)
        for s in (-1,0,1): bay(m,s*w/3,0,w/3,4.4,1.25,1.7,'rect',SA,'#3f7a6a',.35,-ap,1.2,.35,ST,WH,SB if s==0 else None,3)
        brk(m,-w/2,w/2,.0,.7,.5) if 0 else None
        m.box(0,-ap-.15,3.3,w,.5,.2,SB,0,ST); m.box(0,-ap-.3,4.2,w+.5,.9,.3,SB,0,ST); [m.box(-w/2+(i+.5)*w/11,-ap-.5,3.95,.36,.5,.25,SB,0,ST) for i in range(11)]
        for i in range(9): a=(i+.5)/9; disc(m,-w/2+a*w,-ap-.32,3.78,.17,SB,6,0)
        m.pop(); m.push((0,0,2.95),k*math.pi/4+math.pi/8)
        m.box(0,-R-.3,0,2.5,2.4,3.3,SA,0,ST); m.box(0,-R-.3,3.3,2.9,2.8,.3,SB,0,ST); figure(m,0,-R-1.0,3.6,1.35,SB); m.box(0,-R+.35,3.6,1.7,1.2,3.0,SA,0,ST); m.box(0,-R+.2,6.6,2.0,1.6,.3,SB,0,ST)
        for s in (-1,1): m.lathe(s*.62,-R-.55,3.6,[(.2,0),(.17,.2),(.15,2.4),(.27,2.7)],SB,6,0,ST)
        m.lathe(0,-R+.2,6.9,[(.5,0),(.55,.25),(.2,.7),(.001,1.0)],SB,6,0,ST); m.pop()
    z0=7.4; D=[(10.6,0),(10.7,.9),(10.45,2.4),(9.8,4.2),(8.7,6.1),(7.2,7.9),(5.4,9.4),(3.6,10.4),(2.5,10.8)]; m.lathe(0,0,z0,D,'#f3e2c4',32,.05,PL)
    m.lathe(0,0,z0-.3,[(11.1,0),(11.1,.35),(10.6,.5)],SB,32,0,ST)
    for k in range(16): a=k*math.pi/8+math.pi/16; [m.tube((p[0]*1.012*math.cos(a),p[0]*1.012*math.sin(a),z0+p[1]),(q[0]*1.012*math.cos(a),q[0]*1.012*math.sin(a),z0+q[1]),.16,SB,4,0,ST) for p,q in zip(D[1:],D[2:])]
    for zz,r in ((1.6,10.68),(2.3,10.55)):
        for k in range(48): a=k*math.pi/24; m.lathe(r*math.cos(a),r*math.sin(a),z0+zz,[(.001,-.2),(.2,0),(.001,.2)],SB,4,0,ST)
    zl=z0+10.8; m.lathe(0,0,zl-.2,[(3.0,0),(3.1,.35),(2.5,.45)],SB,16,0,ST)
    for k in range(16): a=k*math.pi/8; m.lathe(2.7*math.cos(a),2.7*math.sin(a),zl+.2,[(.09,0),(.13,.3),(.08,.75)],SB,4,0,ST)
    m.lathe(0,0,zl+.92,[(2.82,0),(2.82,.16),(2.5,.16)],SB,16,0,ST); m.cyl(0,0,zl+.2,1.5,1.5,.6,SA,8,0,ST)
    for k in range(8): a=k*math.pi/4+.39; m.lathe(1.55*math.cos(a),1.55*math.sin(a),zl+.6,[(.27,0),(.2,.2),(.18,2.7),(.3,3.0)],SB,6,0,ST)
    m.cyl(0,0,zl+.6,.75,.75,3,'#6e5a42',8,0,ST); m.lathe(0,0,zl+3.6,[(2.1,0),(2.15,.3),(1.6,.45),(1.55,.9),(1.7,1.1),(1.1,2.1),(.55,2.7),(.5,3.0),(.62,3.15),(.2,3.7),(.26,3.95),(.1,4.2),(.05,5.6),(.001,5.9)],SB,12,0,ST); m.pop()
def spline(P,step):
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; O=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for u in np.linspace(0,1,12,endpoint=False): O.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    O.append(P[-1]); S=[0]
    for a,b in zip(O,O[1:]): S.append(S[-1]+np.linalg.norm(b-a))
    n=max(2,round(S[-1]/step)); return [tuple(np.interp(S[-1]*k/n,S,[o[j] for o in O]) for j in (0,1)) for k in range(n+1)]
def vidhan():
    setO(1423,1050); m=M(); P=[L2(x,-y) for x,y in poly('Vidhan Sabha')]
    A=spline([P[10],P[11],P[12],((P[13][0]+P[14][0])/2,(P[13][1]+P[14][1])/2),P[15],P[16]],4.1); B_=spline([P[19],P[20],P[21],P[23],P[24],P[25]],4.1)
    F=[P[8],P[9]]+A+[P[17],P[18]]+B_+[P[26],P[27]]; back=P[28:]+P[:8]; O=F+back; cc=sum(O[i-1][0]*O[i][1]-O[i][0]*O[i-1][1] for i in range(len(O)))>0
    E=lambda a,b:(a,b) if cc else (b,a); H=sum(VH)
    vwall(m,*E(P[8],P[9])); vwall(m,*E(P[9],P[10])); vwall(m,*E(P[25],P[26])); vwall(m,*E(P[26],P[27]))
    for W in (A,B_):
        k=len(W)//2
        for i,(a,b) in enumerate(zip(W,W[1:])):
            a,b=E(a,b); L=math.dist(a,b)
            if i in (k-1,k): m.push((a[0],a[1],0),math.atan2(b[1]-a[1],b[0]-a[0])); m.add([(0,0,0),(L,0,0),(L,0,H+2.4),(0,0,H+2.4)],[(0,1,2,3)],SA,0,ST); m.pop()
            else: vwall(m,a,b,4.1)
        c=W[k]; a,b=E(W[k-1],W[k+1]); m.push((c[0],c[1],0),math.atan2(b[1]-a[1],b[0]-a[0])); porch2(m); m.pop()
    Q=[P[27]]+P[28:]+P[:9]
    for a,b in zip(Q,Q[1:]): a,b=E(a,b); wall(m,a,b,0,[(6.5,.36,.6,'round',.8),(6.9,.34,.42,'rect',.8)],SA,ST,bw=6.5,trim=SB,back='#2f5a48',par=.8)
    t=tessellate_polygon([[Vector((x,y,0)) for x,y in O]]); up=lambda f:f if (O[f[1]][0]-O[f[0]][0])*(O[f[2]][1]-O[f[0]][1])-(O[f[1]][1]-O[f[0]][1])*(O[f[2]][0]-O[f[0]][0])>0 else f[::-1]
    m.add([(x,y,H+1.2) for x,y in O],[up(tuple(f)) for f in t],'#cdb98f',0,RF)
    p,q=P[17],P[18]; a,b=E(p,q); an=math.atan2(b[1]-a[1],b[0]-a[0]); c=((p[0]+q[0])/2,(p[1]+q[1])/2); m.push((c[0],c[1],0),an); portico(m)
    w=26; m.box(0,24,H,30,28,5.6,SA,0,ST); m.box(0,24,H+5.6,31,29,.3,SB,0,ST); vdome(m,0,24,H+4.4)
    leader(m,0,-9.5,2.5,1.15); m.box(0,-9.5,0,2.6,2.6,.5,RD,0,ST); m.box(0,-9.5,.5,1.7,1.7,2.0,'#8c3a2b',.2,ST); solL(m,-1.3,1.3,-10.8,-8.2,5)
    for s in (-1,1): 
        for y in (-3,-8): palm(m,s*(12.5-(y<-5)*2.5),y,5.2,.9)
    solL(m,-12.5,12.5,-3,9,15); m.pop(); m.l=[PL if q==ST and c[0]<2.2*c[1] else q for q,c in zip(m.l,m.c)]; finish('vidhan',m)
# ------------------------------------------------ in front of it
def green(m,t0,t1,o,s=1):   # green steel fence, white tipped lower pales
    n=round((t1-t0)/3); 
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; p,q=P2(HZ,a,s*o),P2(HZ,b,s*o); L=math.dist(p,q); m.push((*p,.16),math.atan2(q[1]-p[1],q[0]-p[0])); m.box(L/2,0,0,L,.5,.45,'#e9e4d6',0,ST)
        m.box(0,0,.45,.12,.12,2.45,GN,.35,WH)
        for z in (.7,1.35,1.75,2.3): m.box(L/2,0,z,L,.05,.07,GN,.35,WH)
        for k in range(3): x=(k+.5)*L/3; m.tube((x-.42,0,1.38),(x+.42,0,1.76),.022,GN,3,.3,WH); m.tube((x-.42,0,1.76),(x+.42,0,1.38),.022,GN,3,.3,WH)
        N=11
        for k in range(N): 
            x=(k+.5)*L/N; m.add([(x-.045,-.03,1.75),(x+.045,-.03,1.75),(x+.045,-.03,2.72),(x,-.03,2.95),(x-.045,-.03,2.72)],[(0,1,2,3,4),(4,3,2,1,0)],GN,.35,WH)
            m.add([(x-.05,-.05,.5),(x+.05,-.05,.5),(x+.05,-.05,1.2),(x,-.05,1.36),(x-.05,-.05,1.2)],[(0,1,2,3,4),(4,3,2,1,0)],'#f1efe6',.3,WH)
        solL(m,0,L,-.25,.25,3); m.pop()
def grill(m,w,h=2.9,c='#f1efe6'):   # white grille gate, two leaves
    for s in (-1,1):
        for z in (.1,1.2,h-.1): m.box(s*w/4,0,z,w/2-.1,.06,.09,c,.3,WH)
        n=round(w/2/.24); [post(m,s*(.06+(k+.5)*(w/2-.1)/n),0,.1,.025,h+.12*math.sin(math.pi*(k+.5)/n),c,.3,WH) for k in range(n)]; m.tube((s*.1,-.03,.15),(s*(w/2-.1),-.03,h-.15),.035,c,4,.3,WH); m.tube((s*.1,-.03,h-.15),(s*(w/2-.1),-.03,.15),.035,c,4,.3,WH)
    solL(m,-w/2,w/2,-.15,.15,h)
def pillar(m,x,c=RD,h=3.3,w=.95,no=None):
    m.box(x,0,0,w,w,h,c,0,ST); m.box(x,0,h,w+.14,w+.14,.14,c,0,ST); m.add([(x+a*w/2,b*w/2,h+.14) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]+[(x,0,h+.5)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],c,0,ST); solL(m,x-w/2,x+w/2,-w/2,w/2,h)
    if no: dtext(m,no,x,h-.7,.6,'#ffffff',-w/2-.02)
def bsign(m,x,y,w=5.2,h=2.0,z=4.0,L=('विधान','भवन','द्वार','3')):   # orange and blue board on two posts
    for s in (-1,1): m.lathe(x+s*w*.4,y+.15,0,[(.08,0),(.07,z+h)],'#c9cdcd',6,.3,WH)
    for q in (0,1):
        m.push((x,y,0),q*math.pi); m.box(-w*.18 if q==0 else w*.18,0,z,w*.64,.12,h,'#f09a1c',.4,WH); m.box(w*.32 if q==0 else -w*.32,0,z,w*.36,.12,h,'#1660b8',.4,WH)
        u=-w*.18 if q==0 else w*.18; v=w*.32 if q==0 else -w*.32; dtext(m,L[0],u,z+h*.7,.62,'#5a3208',-.075); dtext(m,L[1],u,z+h*.28,.62,'#5a3208',-.075); dtext(m,L[2],v,z+h*.8,.36,'#ffffff',-.075); dtext(m,L[3],v,z+h*.36,.95,'#ffffff',-.075); m.pop()
def topiary(m,x,y,r=1.5,h=2.3): m.lathe(x,y,0,[(.12,0),(.09,h-.5)],'#6a5238',5,0,WD); m.lathe(x,y,h-.55,[(.2,0),(r*.92,.12),(r,.45),(r*.86,.85),(r*.4,1.12),(.001,1.18)],'#3f7a34',11,0,GR)
def wpost(m,x,y): # roofed watch post on the wall
    m.push((x,y,0),0); [m.box(a*1.25,b*1.25,0,.3,.3,5.4,SA,0,PL) for a in (-1,1) for b in (-1,1)]; m.box(0,0,2.6,3.1,3.1,1.3,SA,0,PL); m.box(0,0,5.4,4.6,4.6,.28,'#d9bd8c',0,ST); m.add([(a*2.3,b*2.3,5.68) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]+[(0,0,6.5)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'#c9a56e',0,ST); solL(m,-1.5,1.5,-1.5,1.5,6); m.pop()
def cone(m,x,y): m.box(x,y,0,.5,.5,.06,'#26231f',.1,WH); m.lathe(x,y,.06,[(.2,0),(.13,.36)],'#f0552a',8,.4,WH); m.lathe(x,y,.42,[(.13,0),(.1,.14)],'#f6f2ea',8,.6,WH); m.lathe(x,y,.56,[(.1,0),(.04,.36),(.001,.38)],'#f0552a',8,.4,WH)
def hut(m):   # green police cabin
    m.box(0,0,0,2.4,2.2,.2,'#cfc8ba',0,ST); m.box(0,0,.2,2.1,1.9,1.1,GN,.2,WH); [m.box(a*.98,b*.88,1.3,.12,.12,1.2,GN,.2,WH) for a in (-1,1) for b in (-1,1)]; m.lathe(0,0,2.5,[(1.9,0),(1.75,.12),(.3,1.0),(.001,1.25)],'#7a6a48',4,0,WD); solL(m,-1.1,1.1,-1,1,3)
def slp(m,x,y,a,two=True,h=8.6):   # tall white street light
    m.push((x,y,.16),a); m.lathe(0,0,0,[(.2,0),(.2,.5),(.09,.6),(.06,h)],'#d3d6d4',7,.4,WH)
    for s in ((-1,1) if two else (1,)): m.tube((0,0,h-.1),(0,s*1.5,h+.35),.045,'#d3d6d4',4,.4,WH); m.box(0,s*1.75,h+.32,.3,.8,.1,'#5a5f60',.3,WH); m.box(0,s*1.75,h+.28,.22,.6,.04,'#fff4d8',.95,WH)
    solL(m,-.2,.2,-.2,.2,6); m.pop()
def lawn(m,t0,t1,o0,o1,c='#5f8f3e'):
    n=max(1,round((t1-t0)/8))
    for i in range(n): a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; slab(m,[P2(HZ,a,o0),P2(HZ,b,o0),P2(HZ,b,o1),P2(HZ,a,o1)],.1,c,GR)
def path(m,t0,t1,o0,o1,c='#c98570',lay=PV,z=.13):
    n=max(1,round((t1-t0)/6))
    for i in range(n): a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; slab(m,[P2(HZ,a,o0),P2(HZ,b,o0),P2(HZ,b,o1),P2(HZ,a,o1)],z,c,lay)
def art(m,t,o,r,c,n=5):     # flowers painted on the road
    x,y=P2(HZ,t,o)
    for k in range(n): a=k*2*math.pi/n+t; slab(m,[(x+r*(.15*math.cos(a)+u*math.cos(a)-v*math.sin(a)),y+r*(.15*math.sin(a)+u*math.sin(a)+v*math.cos(a))) for u,v in ((0,0),(.4,-.24),(.85,-.16),(1,0),(.85,.16),(.4,.24))],.035,c,PL)
    slab(m,[(x+r*.24*math.cos(k*math.pi/5),y+r*.24*math.sin(k*math.pi/5)) for k in range(10)],.045,'#e6c34a',PL)
def base2(m,t0,t1,gaps=(),med=(),lampo=1):
    road(m,HZ,t0,t1,HH,.02,(-6.4,6.4) if med else (-7.6,-3.8,0,3.8,7.6))
    for s in (-1,1): hfoot(m,t0,t1,s,())
    for a,b in med: median(m,HZ,a,b,hoop=False)
    for t in np.arange(t0+9,t1-2,26):
        for s in (-1,1):
            if free(HZ.W(t,s*(HH+1)),.6) and not any(abs(t-g)<w for g,w in gaps): x,y=P2(HZ,t,s*(HH+1.0)); slp(m,x,y,HZ.ang(t)+(math.pi if s<0 else 0),False)
def govt(m,w,fl=3,c='#efe0c0',name='सूचना भवन',d=16,back=9,t='#d9b38c',wc='#e9dcc0',fh=3.6,k='rect'):   # office behind a boundary wall
    g=5.2; [atx(m,s*(w+g)/4,lambda:wallrow(m,(w-g)/2,wc,2.0)) for s in (-1,1)]
    m.push((0,back,0),0); H=fl*fh+.8; shellb(m,w,d,H,c); n=max(3,round(w/3.4)); b=w/n; m.box(0,-.08,0,w,.3,.8,t,0,ST)
    for f in range(fl):
        for i in range(n): x=-w/2+(i+.5)*b; z=.8+f*fh; bay(m,x,z,b,fh,b*.56,fh*.5,k if f<1 else 'rect',c,'#3a4b50',.35,0,fh*.26,.5,PL,WH,None,3); m.box(x,-.3,z+fh*.8,b*.72,.62,.1,t,0,ST)
        m.box(0,-.12,.8+(f+1)*fh-.16,w+.1,.34,.2,t,0,ST)
    for i in range(0,n+1,2): m.box(max(-w/2+.2,min(w/2-.2,-w/2+i*b)),-.2,.8,.4,.5,H-.8,'#f8eed8',0,PL)
    m.box(0,-.1,H,w+.3,.6,.9,t,0,ST); m.box(0,-2.2,3.7,7.4,4.6,.35,'#f8eed8',0,ST); [m.box(q*3.3,-4.1,0,.45,.45,3.7,'#f8eed8',0,ST) for q in (-1,1)]
    m.box(0,-4.55,3.75,6.6,.1,.95,'#1b4f8a',.4,WH); dtext(m,name,0,4.23,min(.62,5.8/(len(name)*.5)),'#ffffff',-4.62); tank(m,-w*.3,d*.6,H); tank(m,w*.3,d*.5,H,'#2a2a2c'); m.pop()
    [atx(m,s*g/2,lambda:pillar(m,0,wc,2.7,.7)) for s in (-1,1)]
def E2(fn,w,*a,**k): return (w,lambda m:fn(m,w,*a,**k))
def whitew(m,w,ads=()):    # white boundary wall with boards above it
    wallrow(m,w,'#eceae3',2.9)
    for i,(s,bg,fg) in enumerate(ads):
        x=-w/2+(i+.5)*w/len(ads); [m.tube((x+q*2.1,.9,0),(x+q*2.1,.9,6.2),.07,'#777777',4,.2,WH) for q in (-1,1)]; m.box(x,.8,3.4,5.6,.16,2.8,bg,.45,WH); dtext(m,s,x,4.8,min(.8,5/(len(s)*.52)),fg,.7)
def oldr(k,fl=3): return (14,lambda m:oldrow(m,14,k,fl))
def vma():
    setO(930,1286); m=M(); base2(m,0,215,med=((4,60),(68,140),(150,210)))
    a=row(m,['@46',oldr(1),oldr(4),E2(govt,34,3,'#efe0c0','पंचायत भवन'),(26,lambda m:whitew(m,26,(('पढ़ेगा लखनऊ','#1f5fa8','#ffffff'),('स्वच्छ शहर','#2f8a45','#ffffff'),('मेट्रो चलो','#b3202c','#ffffff')))),E2(govt,38,3,'#f3e7d2','रेडियो भवन',14,16),oldr(6),(22,lambda m:parkwall(m,22))],1,46)
    b=row(m,['@2',oldr(2),oldr(5,2),oldr(0),E2(govt,40,4,'#ead3ae','सिंचाई भवन'),(30,lambda m:parkwall(m,30)),E2(govt,34,3,'#f0dccb','कृषि भवन'),oldr(3),oldr(6),(34,lambda m:parkwall(m,34))],-1,2); print('ends',a,b); finish('vma',m,extra=X_)
def footover(m,t):    # foot bridge over the road
    c='#e9cfae'; x,y=P2(HZ,t,0); m.push((x,y,0),HZ.ang(t)-math.pi/2); W=19
    m.box(0,0,6.0,2*W+3,2.8,.6,c,0,PL); m.box(0,0,9.0,2*W+3,3.3,.18,'#7a6a5c',.2,WH)
    for s in (-1,1): m.box(0,s*1.35,6.6,2*W+3,.12,.95,c,0,PL); [m.box(-W-1.4+k*2.4,s*1.35,7.55,.14,.14,1.45,'#6b5a4c',.2,WH) for k in range(17)]
    for s in (-1,1):
        m.box(s*(W-1.2),0,0,1.0,1.8,6,c,0,PL); solL(m,s*(W-1.2)-.6,s*(W-1.2)+.6,-1,1,6)
        for k in range(22): m.box(s*W,2.0+k*.42,5.8-k*.27,2.2,.44,.16,'#cbb79c',0,ST)
        for q in (-1,1): m.tube((s*W+q*1.1,1.8,7.0),(s*W+q*1.1,11.2,1.0),.05,'#6b5a4c',4,.2,WH)
        solL(m,s*W-1.2,s*W+1.2,1.6,11.4,6)
    for q in (0,1): m.push((0,0,0),q*math.pi); m.box(0,-1.5,6.1,9,.1,1.2,'#1b6b45',.45,WH); dtext(m,'विधान सभा मार्ग  →',0,6.7,.7,'#ffffff',-1.57); m.pop()
    m.pop()
def bapu(m):   # tall brown office with round stair towers
    c,d='#cbb290','#b89c78'
    def slabb(x,y,w,dp,fl):
        m.push((x,y,0),0); H=5+fl*3.4; shellb(m,w,dp,H,c); n=round(w/3); b=w/n; m.box(0,-.1,0,w,.4,5,d,0,ST)
        for i in range(n):
            front(m,-w/2+(i+.5)*b,b-.5,3.5,None,True,i) if i%2 else None
            for f in range(fl): X=-w/2+(i+.5)*b; z=5+f*3.4; bay(m,X,z,b,3.4,b*.6,1.7,'rect',c,'#34454c',.5,0,.95,.5,PL,WH,None,2); m.box(X,-.35,z+.55,b*.72,.7,.34,d,0,PL)
            m.box(-w/2+i*b,-.45,5,.35,.9,H-5,d,0,PL)
        m.box(0,-.2,H,w+.5,1,1.3,d,0,PL); m.pop(); return H
    slabb(-13,6,22,22,9); slabb(11,2,22,26,12); slabb(-33,12,16,16,7)
    for x,y,r,H in ((-1.2,3.5,3.0,50),(-24.8,8,2.8,40),(23.8,8,2.6,47)):
        m.lathe(x,y,0,[(r,0),(r,H-1.5),(r*.9,H-.4),(r*.55,H)],'#d8c2a2',16,0,PL); [m.box(x,y-r-.02,6+k*3.4,.5,.14,1.0,'#34454c',.5,WH) for k in range(int((H-10)/3.4))]
    m.box(0,-1.2,5.0,14,1.2,1.3,'#1f3a5a',.45,WH); dtext(m,'सचिवालय भवन',0,5.65,1.0,'#ffffff',-1.85)
def vmb():
    setO(1105,1183); m=M(); base2(m,215,424,med=((222,290),(300,412)))
    a=row(m,['@216',(30,lambda m:parkwall(m,30)),E2(govt,36,4,'#e9d8c0','शिक्षा भवन'),oldr(1),oldr(3,2),E2(govt,40,3,'#f3e2c4','नगर विकास भवन')],1,216)
    b=row(m,['@216',E2(govt,36,3,'#efdcc2','श्रम भवन'),oldr(4),oldr(2),(28,lambda m:whitew(m,28,(('नदी बचाओ','#2f7fbf','#ffffff'),('लखनऊ महोत्सव','#e0752a','#ffffff'),('रक्तदान करें','#b3202c','#ffffff')))),E2(govt,44,5,'#e6cfa6','विकास भवन'),oldr(6)],-1,216); print('ends',a,b)
    place(m,HZ,400,30,lambda m:govt(m,40,4,'#efe2cc','परिवहन भवन',16,5)); place(m,HZ,394,-30,lambda m:govt(m,36,3,'#f0d9c0','जल भवन',16,5)); footover(m,398); finish('vmb',m,extra=X_)
def vmc():     # the crossing, the secretariat tower, gate 3, lawn, main gate
    setO(1330,1000); m=M(); base2(m,424,770,gaps=((436,16),(638,14)))
    for t,o in ((420,-HH-1.5),(454,HH+1.5)): X,Z=HZ.W(t,o); signal(m,*L2(X,Z),HZ.ang(t)+(math.pi/2 if o>0 else -math.pi/2),4.8,red=o<0)
    place(m,HZ,490,27,bapu); place(m,HZ,487,18.6,lambda m:whitew(m,58,(('लखनऊ आपका स्वागत करता है','#7a2f5a','#ffd76a'),('मुस्कुराइए','#1f5fa8','#ffffff'),('हरा भरा शहर','#2f8a45','#ffffff'))))
    # cream wall, watch post, gate 3
    place(m,HZ,544,18.6,lambda m:wallrow(m,42,SA,3.0)); x,y=P2(HZ,552,23); wpost(m,x,y)
    def g3(m): pillar(m,-3.4,SA,3.3,1.1); pillar(m,3.4,SA,3.3,1.1); grill(m,5.6)
    place(m,HZ,570,18.6,g3); x,y=P2(HZ,578,17.2); m.push((x,y,0),HZ.ang(578)+math.pi); bsign(m,0,0); m.pop()
    green(m,574.5,630.5,18.6); green(m,645.5,748,18.6)
    def g2(m): pillar(m,-3.6,RD,3.4,1.1,'1'); pillar(m,3.6,RD,3.4,1.1,'2'); grill(m,6.0); [pillar(m,s*7.2,RD,3.0,.9) for s in (-1,1)]
    place(m,HZ,638,18.6,g2)
    lawn(m,576,632.5,19.2,26); lawn(m,643.5,747,19.2,26); lawn(m,592,632.5,29.5,46); lawn(m,643.5,694,29.5,46); path(m,575,748,26,29.5); path(m,633,643,19.2,43,'#b86a55'); path(m,590,692,46,49.2)
    for t in np.arange(580,746,7.5):
        if abs(t-638)>9: x,y=P2(HZ,t,22.5); topiary(m,x,y); 
        if abs(t-638)>9 and 594<t<692: x,y=P2(HZ,t,34+(t%2)); topiary(m,x,y,1.3,2.0); x,y=P2(HZ,t,42); topiary(m,x,y,1.6,2.4)
    for a,b in ((577,631),(645,746)): 
        k=round((b-a)/6)
        for i in range(k): p,q=P2(HZ,a+(b-a)*i/k,20.2),P2(HZ,a+(b-a)*(i+1)/k,20.2); L=math.dist(p,q); m.push((*p,.1),math.atan2(q[1]-p[1],q[0]-p[0])); hedge(m,.1,L-.1,0,0,.9,.8); m.pop()
    for t,o in ((606,38),(670,38),(633,30),(643,30)): x,y=P2(HZ,t,o); palm(m,x,y,5.5,.8)
    for t in (600,676): x,y=P2(HZ,t,31); m.push((x,y,0),0); bougain(m,0,0,.1,1.4,24); m.pop()
    x,y=P2(HZ,752,16.6); m.push((x,y,.16),HZ.ang(752)); hut(m); m.pop(); place(m,HZ,761,18.6,lambda m:wallrow(m,17,SA,2.4))
    for t in np.arange(580,700,6.5): x,y=P2(HZ,t,8.6); cone(m,x,y)
    for i,(t,o,r,c) in enumerate(((622,10.1,1.2,'#e58fa8'),(629,10.2,1.3,'#7fb8e0'),(636,10.0,1.3,'#f0d06a'),(643,10.2,1.3,'#a9d08a'),(650,10.1,1.2,'#e8a06a'),(657,10.1,1.1,'#c3a0d8'))): art(m,t,o,r,c)
    for t in (588,592.4,596.8):    # black and white barriers
        x,y=P2(HZ,t,.2); m.push((x,y,0),HZ.ang(t))
        for k in range(6): u=-2.1+k*.7; PR=[(-.4,0),(-.36,.2),(-.16,.45),(-.12,1.0),(.12,1.0),(.16,.45),(.36,.2),(.4,0)]; V=[(u+e+.0*z,y_,z) for e in (0,.7) for y_,z in PR]; m.add(V,[(j,j+1,8+j+1,8+j)[::-1] for j in range(7)]+([tuple(range(8))] if k==0 else [])+([tuple(range(15,7,-1))] if k==5 else []),'#f1efe6' if k%2 else '#1b1b1d',.1,ST)
        solL(m,-2.1,2.1,-.4,.4,1.2); m.pop()
    # the other side: stone frame along the secretariat garden
    def pergola(m,w):
        c='#ecd9ba'; n=round(w/4.2); b=w/n
        for z in (4.0,6.2): m.box(0,0,z,w+.6,.9,.75,c,0,ST); m.box(0,0,z+.75,w+.8,1.1,.1,SB,0,ST)
        for i in range(n+1): x=-w/2+i*b; m.box(x,0,0,.95,.95,6.2,c,0,ST); m.box(x,0,0,1.2,1.2,.7,SC,0,ST); solL(m,x-.5,x+.5,-.5,.5,7)
        for i in range(n):
            x=-w/2+(i+.5)*b; m.box(x,0,0,b-1,.4,.6,'#e9e4d6',0,ST); [post(m,x-b/2+.7+k*(b-1.4)/9,0,.6,.03,1.9,'#1d4a38',.3,WH) for k in range(10)]; [m.box(x,0,z,b-1,.05,.07,'#1d4a38',.3,WH) for z in (.9,2.3)]
        solL(m,-w/2,w/2,-.2,.2,2.6)
    for t,w in ((464,34),(497,30),(530,34),(566,34),(604,38),(664,38),(704,38),(744,36)): place(m,HZ,t,-18.8,lambda m,w=w:pergola(m,w))
    def g5(m): [pillar(m,s*4.4,'#d9bd8c',5.2,1.4) for s in (-1,1)]; m.box(0,0,5.2,11,1.6,.7,SB,0,ST); [m.tube((s*3.7,.3+k*.4,.4),(s*3.7,.7+k*.4,3.4),.04,BK,4,.3,WH) for s in (-1,1) for k in range(8)]; m.box(6.2,1.2,0,2.4,2.4,3.0,SA,0,PL); m.box(6.2,1.2,3,3,3,.2,SC,0,ST); solL(m,5,7.4,0,2.4,3); m.box(-5.9,-.2,3.0,1.3,.12,1.3,'#f0b52c',.4,WH); dtext(m,'5',-5.9,3.65,.9,BK,-.29)
    place(m,HZ,635,-18.8,g5)
    for t,s in ((612,-1),(668,-1),(700,1)): x,y=P2(HZ,t,s*16); balloons(m,x,y) if s>0 else None
    place(m,HZ,680,-16.4,hut); finish('vmc',m,extra=X_)
def lokb():     # the big secretariat block: seven storeys, a domed middle, three arches
    setO(1175,965); m=M(); P=[L2(x,-y) for x,y in poly('Lok Bhawan')]; P=ccw(P); c='#ecd6b2'; fh=3.5; H=1.2+6*fh
    for a,b in zip(P,P[1:]+P[:1]):
        L=math.dist(a,b); 
        if L<1: continue
        wall(m,a,b,0,[(1.2,0,0,'rect',0),(fh*1.15,.4,.7,'round',.5)]+[(fh*.97,.44,.56,'rect',.9)]*5,c,ST,bw=5.2,trim=SB,back='#4a4038',par=1.5)
        m.push((a[0],a[1],0),math.atan2(b[1]-a[1],b[0]-a[0])); [m.box(L/2,-.2,z,L+.2,.5,.25,SB,0,ST) for z in (1.2+fh*1.15,1.2+fh*4.1,H-.4)]; brk(m,0,L,H-.4,1.4,.8) if L>8 else None; m.pop(); 
    t=tessellate_polygon([[Vector((x,y,0)) for x,y in P]]); up=lambda f:f if (P[f[1]][0]-P[f[0]][0])*(P[f[2]][1]-P[f[0]][1])-(P[f[1]][1]-P[f[0]][1])*(P[f[2]][0]-P[f[0]][0])>0 else f[::-1]; m.add([(x,y,H) for x,y in P],[up(tuple(f)) for f in t],'#cbb48a',0,RF)
    solW([(1121,915),(1214,928),(1214,999),(1119,994)],H); solW([(1213,932),(1227,948),(1226,976),(1214,983)],H); solW([(1119,994),(1160,999),(1156,1010),(1133,1025)],H)
    x,y=L2(1230,962); m.push((x,y,0),math.pi/2)      # looks east to the gate
    for i in (-1,0,1): bay(m,i*6,0,6,11.5,4.4,8.6,'round',c,'#4a4038',3.0,-3,0,.05,ST,WD,None,8); A=[(i*6+p[0]*1.12,p[1]*1.03) for p in arch(4.4,8.6,'round',8)][1:-1]; tubes(m,A,.18,SB,4,-3.06)
    for i in range(4): m.box((i-1.5)*6,-3.3,0,1.2,.9,10.2,SB,0,ST)
    m.box(0,-1.4,11.5,20,5,.6,SB,0,ST); brk(m,-9.5,9.5,11.5,1,1.0); 
    m.box(0,2,11.5,24,5,H-6,c,0,ST); [bay(m,(i-2)*4.6,12.6+f*4,4.6,4,2.2,2.6,'round' if f==2 else 'rect',c,'#4a4038',.4,-.55,.7,.2,ST,WD,SB,5) for i in range(5) for f in range(3)]; m.box(0,1.5,H+5.5,25.5,7,.6,SB,0,ST); m.box(0,1.5,H+6.1,20,5,1.2,c,0,ST)
    m.pop(); x,y=L2(1207,962); m.push((x,y,H),0); m.cyl(0,0,0,11.5,11.2,7.5,c,8,0,ST,False,math.pi/8); m.cyl(0,0,7.5,12,12,.5,SB,8,0,ST,False,math.pi/8)
    for k in range(8): m.push((0,0,0),k*math.pi/4); bay(m,0,1.2,7.6,5.6,3,4,'round',c,'#4a4038',.4,-10.7,0,.2,ST,WD,SB,6); m.pop()
    m.lathe(0,0,8,[(q*1.0,z*1.05) for q,z in ((10.6,0),(10.7,.9),(10.45,2.4),(9.8,4.2),(8.7,6.1),(7.2,7.9),(5.4,9.4),(3.6,10.4),(1.8,10.9))],'#efdcba',28,0,PL); m.lathe(0,0,19.2,[(1.9,0),(2,.3),(1.4,.5),(1.3,2.2),(1.7,2.5),(.9,3.6),(.3,4.2),(.1,5.8),(.001,6)],SB,10,0,ST); m.pop()
    x,y=L2(1237.5,962); m.push((x,y,0),math.pi/2); m.box(0,0,0,3.4,3,.5,SB,0,ST); m.box(0,0,.5,2.4,2.1,2.4,SC,.2,ST); leader(m,0,0,2.9,1.7); solL(m,-1.7,1.7,-1.5,1.5,6); m.pop()
    for dx,dz in ((1236,945),(1236,980),(1252,944),(1254,981)): x,y=L2(dx,dz); palm(m,x,y,7,1)
    for Q in (((1252,969),(1284,969),(1284,985),(1230,985),(1230,976),(1248,976)),((1230,905),(1290,905),(1300,945),(1250,945),(1247,935),(1230,935))): slab(m,[L2(*q) for q in Q],.1,'#5f8f3e',GR)
    for x_,z_ in ((1256,983),(1264,983),(1272,983),(1280,983),(1256,942),(1266,942),(1276,942),(1286,942),(1260,972),(1272,972)): x,y=L2(x_,z_); topiary(m,x,y,1.4,2.1)
    finish('lokb',m)
def vmd():     # past the garden wall to the crossing of Hazratganj
    setO(1505,815); m=M(); base2(m,770,962,med=((776,812),(832,945)))
    a=row(m,['@770',(40,lambda m:parkwall(m,40)),(24,lambda m:whitew(m,24,(('डाक टिकट मेला','#b3202c','#ffffff'),('चिकनकारी मेला','#2f8a5a','#ffffff')))),(36,lambda m:parkwall(m,36)),E2(govt,34,3,'#f2dfb8','डाक भवन'),(26,lambda m:parkwall(m,26))],1,770)
    b=row(m,['@824',E2(govt,34,4,'#ecd3a8','पर्यटन भवन'),(22,lambda m:ganj(m,22,1,'arch')),(20,lambda m:ganj(m,20,2,'win')),(26,lambda m:ganj(m,26,1,'bal'))],-1,824); print('ends',a,b)
    for t,s in ((905,-1),): x,y=P2(HZ,t,s*16); balloons(m,x,y)
    finish('vmd',m,extra=X_)
if __name__=='__main__':
    w=_o.environ.get('ONLY','')
    for k,f in (('vidhan',vidhan),('vma',vma),('vmb',vmb),('vmc',vmc),('lokb',lokb),('vmd',vmd)):
        if w in('',k): f()
