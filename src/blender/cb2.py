# Husainganj -> Charbagh: rest of Motilal Nehru Marg, AP Sen Road, Barron Road, the metro and Charbagh station, after the 60 street photos
_c=open('/home/claude/bl/cb1.py').read(); exec(_c.split('import sys as _s,os as _o')[0])
import sys as _s,os as _o
CA=Line([(405.4,1712),(363.6,1876),(359.5,1888.5),(345.5,1918.5),(291,2009),(255.5,2067),(234,2103),(206,2151),(184.5,2180),(160,2201),(129.5,2221.5),(89,2234.5),(57,2238.5)])
CB=Line([(57,2238.5),(-8,2240),(-25,2236.5),(-221,2247),(-318,2253),(-378,2257.7),(-520,2270.5),(-562,2275),(-602,2277.5),(-711,2283.5),(-840,2292.5)])
HA,FA,HB,FB=10.8,15.4,13.4,17.8
def B(m,Lx,t,o,fn): place(m,Lx,t,o,fn)
def P2(Lx,t,o): return L2(*Lx.W(t,o))
def at(m,Lx,t,o,fn,da=0):   # free standing piece, -y looks back at the traveller
    m.push((*P2(Lx,t,o),0),Lx.ang(t)-math.pi/2+da); fn(m); m.pop()
def disc(m,x,y,z,r,c,n=14,gl=.4): m.add([(x+r*math.cos(k*2*math.pi/n),y,z+r*math.sin(k*2*math.pi/n)) for k in range(n)],[tuple(range(n))],c,gl,WH)
def slab(m,Q,z,c,lay=0,gl=0): Q=ccw(Q); m.add([(x,y,z) for x,y in Q],[tuple(range(len(Q)))],c,gl,lay)
def palm(m,x,y,h=9,s=1):
    p=(x,y,0); m.lathe(x,y,0,[(.42*s,0),(.26*s,.6),(.24*s,h*.55),(.17*s,h)],'#a59a86',8,0,ST)
    for k in range(int(h/.9)): m.lathe(x,y,.8+k*.9,[(.27*s,0),(.29*s,.06),(.26*s,.14)],'#8a7e6a',8,0,ST) if k*.9<h-1.4 else None
    for i in range(13):
        a=i*2.399; e=.75-.1*(i%5); q=[]; L=3.1*s
        for j in range(5): u=j/4; r=L*u*(1-.15*u); q.append((x+r*math.cos(a),y+r*math.sin(a),h+L*(e*u-1.15*u*u)))
        n=(-math.sin(a),math.cos(a)); w=(.1,.42,.5,.36,.04); V=[]
        for j,(X,Y,Z) in enumerate(q): V+=[(X+n[0]*w[j],Y+n[1]*w[j],Z-.22*w[j]/.5),(X,Y,Z),(X-n[0]*w[j],Y-n[1]*w[j],Z-.22*w[j]/.5)]
        F=[(j*3+k,j*3+k+1,j*3+k+4,j*3+k+3) for j in range(4) for k in (0,1)]; m.add(V,F+[f[::-1] for f in F],['#4f7a34','#5f8a3c','#44702f'][i%3],.05,GR)
def bougain(m,x,y,z,r,n=26,C=('#c22f7a','#d94a94','#4f7f35','#a8245f')):
    for i in range(n): a,q,u=rn.random()*6.28,rn.random()**.5,rn.random(); m.lathe(x+q*r*math.cos(a),y+q*r*.6*math.sin(a),z+u*r,[(.001,0),(.25,.16),(.001,.4)],C[i%len(C)],5,.1,WH)
def hedge(m,x0,x1,y,z,h=.8,d=.8,c=('#3f6b2e','#4d7a35','#355e28')):
    n=max(1,round((x1-x0)/.7))
    for i in range(n): x=x0+(x1-x0)*(i+.5)/n; m.lathe(x,y+rn.random()*.1,z,[(d*.55,0),(d*.68,h*.4),(d*.56,h*.8),(d*.25,h*.98),(.001,h*(1.02+.08*rn.random()))],c[i%3],7,0,GR)
def lamp(m,x,y,h=4.2):
    m.lathe(x,y,0,[(.22,0),(.22,.3),(.1,.45),(.07,h-.8),(.13,h-.75),(.05,h-.65)],'#17191b',8,.4,WH); m.lathe(x,y,h-.65,[(.13,0),(.22,.42),(.24,.46)],'#fff0c4',6,.95,WH); m.lathe(x,y,h-.19,[(.27,0),(.16,.16),(.04,.3),(.001,.45)],'#17191b',6,.4,WH)
def cbar(m,Lx,t0,t1,o,h=.75,c0='#c9302c',c1='#e9b92e'):   # red and yellow concrete divider with a round back
    n=round((t1-t0)/.9)
    for i in range(n): cbseg(m,P2(Lx,t0+(t1-t0)*i/n,o),P2(Lx,t0+(t1-t0)*(i+1)/n,o),h,c0 if i%2 else c1)
def cbseg(m,a,b,h,c):
    L=math.dist(a,b); m.push((*a,0),math.atan2(b[1]-a[1],b[0]-a[0])); PR=[(-.3,0),(-.26,h*.6),(-.14,h*.95),(.14,h*.95),(.26,h*.6),(.3,0)]
    V=[(x,y,z) for x in (.015,L-.015) for y,z in PR]; m.add(V,[(k+1,k,k+6,k+7) for k in range(5)]+[tuple(range(6)),tuple(range(11,5,-1))],c,.1,ST); solL(m,0,L,-.3,.3,h); m.pop()
def cbar2(m,p,q,h=.75,seg=.9,c0='#c9302c',c1='#e9b92e'):
    n=max(1,round(math.dist(p,q)/seg)); f=lambda k:(p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n); s0=len(SOL)
    for i in range(n): cbseg(m,f(i),f(i+1),h,c0 if i%2 else c1)
    del SOL[s0:]; L=math.dist(p,q); m.push((*p,0),math.atan2(q[1]-p[1],q[0]-p[0])); solL(m,0,L,-.3,.3,h); m.pop()
def hoard2(m,x,y,a,w,h,z,bg,lines,col):
    m.push((x,y,0),a); m.cyl(0,0,0,.34,.3,z+.3,col,12,.3,WH); m.box(0,0,z,w,.8,h,'#6f7476',.2,WH); m.box(0,0,z-.12,w+.2,2.2,.07,'#55595c',.2,WH)
    for s in (0,math.pi):
        m.push((0,0,0),s); m.box(0,-.42,z+.12,w-.24,.08,h-.24,bg,.5,WH)
        for (t,u,v,sz,c) in lines: dtext(m,t,u*w,z+v*h,sz,c,-.48)
        for i in (-.3,.3): m.tube((w*i,0,z+h),(w*i,-1.2,z+h+.6),.03,'#444444',4,.2,WH); m.box(w*i,-1.3,z+h+.5,.4,.25,.2,'#333333',.2,WH)
        m.pop()
    m.pop()
# ------------------------------------------------ buildings of this stretch
def wallrow(m,w,c='#d8d0bf',h=2.2,brick=False,sign=None,trees=0):
    n=max(1,round(w/3)); b=w/n
    for i in range(n):
        x=-w/2+(i+.5)*b; k=brick and i%3!=1; m.box(x,.2,0,b,.3,h,'#b98d72' if k else c,0,BR if k else PL); m.box(x,.2,h,b,.44,.13,'#8f8576',0,ST); m.box(x-b/2,.16,0,.46,.5,h+.32,c,0,PL); m.lathe(x-b/2,.16,h+.32,[(.3,0),(.33,.1),(.001,.34)],c,6,0,ST)
    m.box(w/2,.16,0,.46,.5,h+.32,c,0,PL); solL(m,-w/2,w/2,-.05,.45,h)
    if sign: s,bg,fg=sign; board(m,s,0,.45,min(w*.6,8),1.2,bg,fg,-.02)
def hospital(m,w=32):   # white building behind mango trees, blue gate
    m.push((0,9,0),0); H=flat(m,w-4,13,3,'#eef0ee','#4a6a8c','#33404a',gf=4.4,fh=3.5,cols=8)
    m.box(0,-1.6,4.3,14,3.4,.4,'#eef0ee',.1,WH); [m.box(x,-3.0,0,.5,.5,4.3,'#5f86ad',.1,WH) for x in (-6.5,-2.2,2.2,6.5)]; board(m,'बाल एवं महिला चिकित्सालय',0,4.75,13,1.1,'#ffffff','#1c5fa8',-3.2,sub='दिन रात सेवा',edge='#4a6a8c')
    for (a,b) in ((.9,.3),(.3,.9)): m.box(-5.6,-3.44,5.3-b/2,a,.05,b,'#d42a2a',.5,WH)
    m.pop()
    for s in (-1,1):
        x0,x1=s*3.4,s*w/2; m.box((x0+x1)/2,.2,0,abs(x1-x0),.32,2.3,'#e9ebe8',0,PL); m.box((x0+x1)/2,.2,0,abs(x1-x0)+.02,.34,.5,'#5f86ad',0,PL); m.box((x0+x1)/2,.2,2.3,abs(x1-x0),.46,.12,'#5f86ad',0,ST); m.box(x0,.2,0,.6,.6,2.9,'#5f86ad',0,PL); solL(m,min(x0,x1),max(x0,x1),0,.4,2.4)
        m.push((x0,.3,0),(math.pi/2-.35)*1 if s<0 else math.pi/2+.35); 
        for z in (.15,1.2,2.2): m.box(1.5,0,z,3,.07,.1,'#7fa3c4',.3,WH)
        m.box(1.5,.02,.2,2.9,.03,2.05,'#8fb0cc',.3,WH); m.pop()
    board(m,'पर्चा काउंटर',9.5,.7,4.6,1.35,'#f4e58a','#c22f2f',-.02)
def office(m,w=46):   # raw concrete office: blind blocks, a stepped tower behind, a wall with raised leaves
    C_,D='#b9ac9a','#9c907f'
    m.push((-w*.22,7,0),0); W=w*.42; m.box(0,7,0,W,14,15,C_,0,PL); m.box(0,7,15,W+.3,14.3,.5,D,0,ST)
    for k in range(1,5): m.box(0,-.04,k*3,W,.1,.1,D,0,ST)
    for k in range(1,5): m.box(-W/2+k*W/5,-.03,0,.08,.08,15,D,0,ST)
    for k in range(3): m.box(-W*.08+k*.9,-.1,9.2,.35,.3,3.2,'#5b5247',0,ST)
    for x in (-W/2+1,W/2-1.6,W/2-1): m.cyl(x,-.18,0,.1,.1,14.2,'#a8322a',6,.3,WH); m.box(x,-.12,4,.3,.2,.12,'#7c2620',.1,WH); m.box(x,-.12,10,.3,.2,.12,'#7c2620',.1,WH)
    solL(m,-W/2,W/2,0,14,15); m.pop()
    m.push((w*.02,26,0),0)      # tower, every floor smaller on the right
    for f in range(11):
        q=0 if f<6 else (f-5)*.9; a=11; z=f*3.3
        m.box(-q/2,4,z,2*a-q,11,2.0,C_,0,PL); m.box(-q/2,4.4,z+2.0,2*a-q-1.2,10,1.3,'#4b5357',.3,WH)
        for i in range(8): m.box(-a+.4+i*(2*a-q-.8)/7,-1.4,z,.35,.9,3.3,D,0,ST)
    m.box(-5,4,36.3,9,9,4,C_,0,PL)
    m.add([(11,-1.5,20),(17,-1.5,0),(11,-1.5,0),(11,9,20),(17,9,0),(11,9,0)],[(0,2,1),(3,4,5),(0,1,4,3)],C_,0,PL); solL(m,-11,11,-1.5,9.5,36); m.pop()
    m.push((w*.24,6,0),0); W=w*.46; old(m,W,12,1,C_,D,(('मुख्य अभियंता कार्यालय','#1c3f7a','#ffffff'),),balc=False,sh='sss',roofbits=False); leaf(m,W,8.6); m.pop()
    m.box(0,.2,0,w,.3,1.9,'#d9cfba',0,PL); m.box(0,.2,1.9,w,.44,.12,D,0,ST); m.push((0,.15,0),0); leaf(m,w,2.0); m.pop(); solL(m,-w/2,w/2,0,.4,3.2); hedge(m,-w*.4,-w*.05,1.0,2.3,1.5,1.1)
    for i in range(int(w/.5)): m.box(-w/2+.25+i*.5,.5,3.0,.04,.04,1.2,'#b9b4a8',.2,WH)
def leaf(m,w,z):   # a band of raised white leaves
    m.box(0,0,z,w,.12,.1,'#f0ece0',0,ST); m.box(0,0,z+1.0,w,.12,.1,'#f0ece0',0,ST); n=int(w/1.1)
    for i in range(n):
        x=-w/2+.55+i*1.1; s=1 if i%2 else -1
        for a,L in ((.25,.95),(.95,.8)):
            c,q=math.cos(a)*s,math.sin(a); V=[(x-s*.5,0,z+.12),(x-s*.5+c*L*.5-q*s*.16,-.06,z+.12+q*L*.5+.16*abs(c)),(x-s*.5+c*L,0,z+.12+q*L),(x-s*.5+c*L*.5+q*s*.16,-.06,z+.12+q*L*.5-.16*abs(c))]; m.add(V,[(0,1,2,3),(3,2,1,0)],'#f4f0e6',.05,ST)
def hotelp(m,w=24,d=14):   # white hotel: long balconies with fans in the rail, red sign tower, palms
    c,t='#f0eee8','#d9d6cc'; gf,fh,fl=8.4,3.2,5; H=gf+fl*fh; P=ccw(rect(w,d,1.6))
    for (p,q) in ((P[0],P[1]),(P[1],P[2]),(P[2],P[3]),(P[3],P[0])): wall(m,p,q,0,[(gf,0,0,'rect',0)]+[(fh,.5,.72,'rect',.1)]*fl,c,WH,bw=4,trim=t,back='#3b4a52',cornice=False)
    slab(m,P,H,'#c9bfae',RF)
    for f in range(fl+1):
        z=gf+f*fh; m.box(0,.4,z-.35,w,2.6,.7,c,.1,WH); rail(m,-w/2,w/2,-.8,z+.35,.8,'#cfd2d2',.6)
        if f<fl:
            for i in range(int(w/4)):
                x=-w/2+2+i*4
                for k in range(4): m.add([(x-.8+k*.12,-.86,z+.4),(x-.74+k*.12,-.86,z+.4),(x+.6-k*.25,-.86,z+1.08),(x+.54-k*.25,-.86,z+1.08)],[(0,1,2,3)],'#aeb3b4',.3,WH)
                if i%2: ac(m,x+1.6,1.5,z+.5)
    m.box(0,1.45,4.4,w-1,.12,3.4,'#5d7684',.9,WH); m.box(0,1.45,.2,w-1,.12,3.5,'#2f4238',.8,WH); m.box(0,.9,3.9,w,1.8,.5,c,.1,WH)
    for i in range(9): m.box(-w/2+.5+i*(w-1)/8,1.3,.2,.16,.2,7.8,c,.2,WH)
    for s,x,z in (('बैंक्वेट',-w*.36,8.0),('रेस्टोरेंट',-w*.1,8.0),('होटल सौभाग्य',w*.2,8.35)): dtext(m,s,x,z+.05,.95,'#c22330',-1.0)
    m.box(w/2-1.3,-1.6,0,1.5,.9,19,'#a02318',.3,WH); m.box(w/2-1.3,-1.6,19,1.8,1.2,.3,'#2a1512',.3,WH); disc(m,w/2-1.3,-2.1,18,.55,'#e9c46a')
    for i,ch in enumerate(('सौ','भा','ग्य','इन')): dtext(m,ch,w/2-1.3,15.6-i*3.2,1.1,'#ffffff',-2.1)
    for k in range(4): m.box(-1,.6-k*.45,0,7,.5,.6-k*.15,'#c9b49a',0,ST)
    for i in range(6): x=-w/2+1.5+i*3.4; m.lathe(x,-1.2,0,[(.2,0),(.3,.45),(.33,.5)],'#a8553a',8,0,ST); [m.add([(x,-1.2,.45),(x+.7*math.cos(a),-1.2+.7*math.sin(a),1.0+.3*(j%2)),(x+.7*math.cos(a+.35),-1.2+.7*math.sin(a+.35),.95)],[(0,1,2),(2,1,0)],'#4f8a3c',.05,GR) for j,a in enumerate(np.arange(0,6.2,.7))]
    solL(m,-w/2,w/2,-.6,d+1.6,H); palm(m,-w/2+2.4,-2.6,10.5); palm(m,1.8,-2.8,9.4)
def meshsite(m,w=24):   # plot under a tall black net, a small shop in front
    for i in range(7): m.tube((-w/2+i*w/6,5,0),(-w/2+i*w/6,5,11),.1,'#6b5a45',5,.1,WH); m.tube((-w/2+i*w/6,5,11),(-w/2+i*w/6,8,0),.06,'#6b5a45',4,.1,WH)
    n=12
    for i in range(n): a,b=-w/2+w*i/n,-w/2+w*(i+1)/n; y=5-.12*(i%2); y2=5-.12*((i+1)%2); z1,z2=10.6+.3*math.sin(i*1.7),10.6+.3*math.sin(i*1.7+1.7); m.add([(a,y,1.6),(b,y2,1.6),(b,y2,z2),(a,y,z1)],[(0,1,2,3),(3,2,1,0)],'#1b1d1e',0,WH)
    wallrow(m,w,'#a9c0a4',2.1); m.push((2,-.2,0),0); m.box(0,1.5,0,5,2.6,2.9,'#6f8a63',0,PL); m.box(0,.15,.9,4.2,.12,1.6,'#e6c98a',.7,WH); board(m,'गुप्ता जनरल स्टोर',0,2.75,5.2,.9,'#1f5a8c','#ffffff',.1); awning(m,0,2.7,5,'#c9403a',.1,1.4,'#efe7d6'); solL(m,-2.5,2.5,0,2.8,3); m.pop()
def cream(m,w=15,i=0): 
    C=[('#efe3cd','#a8443a'),('#dfe6e2','#3d6b63'),('#f0dfe0','#8c3f52'),('#e9e6da','#5a6e8c')][i%4]; S=[('हार्डवेयर स्टोर','#20409a','#ffffff'),('बैटरी इनवर्टर','#c22f2f','#ffe26a'),('टाइल्स मार्बल','#1f7a3d','#ffffff'),('कार एसेसरीज़','#1d1d1f','#ffb03a'),('प्लाईवुड','#7a4f2d','#fff1c9'),('ट्रैवल एजेंसी','#0f6a8c','#ffffff'),('गेस्ट हाउस','#7a1f5a','#ffffff'),('ढाबा','#c9302c','#ffe26a')]
    return flat(m,w,13,2+i%3,C[0],C[1],'#41525a',signs=[S[(i*3+k)%8] for k in range(3)],gf=4.3,fh=3.4,cols=max(3,round(w/4)))
def tin(m,w=22):   # little shops under corrugated roofs, a small shrine between them
    n=5; b=w/n; R=['#3f7f92','#b3372c','#2f6f80','#8c8f90','#c04a3a']; S=[('मेडिकल स्टोर','#8c1f2f','#ffffff'),('बुक स्टॉल','#f0e2b0','#7a2a1a'),None,('पान कॉर्नर','#1f7a3d','#ffe26a'),('साइकिल रिपेयर','#1f4fa8','#ffffff')]
    for i in range(n):
        x=-w/2+(i+.5)*b; h=2.7+.2*(i%2)
        if i==2:       # white tiled shrine with a red flag
            m.box(x,1.0,0,2.6,2,1.1,'#f2efe8',.4,WH); m.box(x,1.0,1.1,2.2,1.7,1.7,'#e9803a',.1,PL); A=[(x+p[0],1.12+p[1]) for p in arch(1.2,1.45,'mughal',4)]; m.add([(a,.13,z) for a,z in A],[tuple(range(len(A)))[::-1]],'#7a1f1f',.5,WH); m.lathe(x,1.0,2.8,[(1.0,0),(.8,.5),(.45,1.2),(.2,1.8),(.25,1.9),(.001,2.3)],'#f2c14a',10,.3,WH,.03); bougain(m,x,.05,1.1,.45,14,('#f59a1f','#f0c52a','#e8652a')); solL(m,x-1.3,x+1.3,0,2,2.6)
        else:
            m.push((x,.4,0),0); shop(m,0,b-.3,h-.2); m.box(b/2-.1,.8,0,.16,1.7,h,'#7d6a52',0,WD); m.box(-b/2+.1,.8,0,.16,1.7,h,'#7d6a52',0,WD); s=S[i]; board(m,s[0],0,h-.15,b-.4,.75,s[1],s[2],-.1); m.pop(); solL(m,x-b/2,x+b/2,.3,2.2,h)
        k=9; V=[(x-b/2+b*j/(k*2),y,z+(.05 if j%2 else 0)) for y,z in ((-1.1,h+.25),(2.3,h+.95)) for j in range(2*k+1)]; q=2*k+1
        if i!=2: F=[(j,j+1,q+j+1,q+j) for j in range(2*k)]; m.add(V,F+[f[::-1] for f in F],R[i],.25,WH)
        if i!=2: [m.tube((x+s*(b/2-.2),-1.0,0),(x+s*(b/2-.2),-1.0,h+.25),.04,'#6b5a45',4,0,WD) for s in (-1,1)]
def tea(m):   # orange tea stall
    O='#e8742c'; m.box(0,2,0,5,3.4,2.9,O,0,PL); m.box(0,2,2.9,5.6,4.2,.16,'#b9b2a4',0,ST); m.box(-.9,.22,.9,2.4,.12,1.7,'#f3cf86',.8,WH); m.box(1.6,.25,.05,1.0,.1,2.2,'#3f8f5a',.1,WD); m.box(-.9,-.15,0,2.7,.7,1.0,'#e9e2d2',.3,WH)
    for i in range(6): m.lathe(-1.9+i*.4,-.15,1.0,[(.09,0),(.13,.05),(.13,.25),(.05,.32)],['#c9302c','#e9b92e','#d9d9d4'][i%3],8,.4,WH)
    m.lathe(.3,-.2,1.0,[(.16,0),(.2,.1),(.17,.24),(.06,.3)],'#b9bcc0',10,.8,WH); board(m,'शर्मा चाय कॉर्नर',0,3.0,5.6,1.2,'#f6efe0','#b3271f',.1,sub='बन मक्खन • समोसा',edge='#c9302c'); awning(m,0,2.9,5.4,'#8f9a9c',.1,1.6); solL(m,-2.5,2.5,.3,3.7,3)
    for s in (-1,1): m.box(3.9,.2+s*.6,.42,1.8,.34,.06,'#7a4f2d',0,WD); [m.box(3.9+q,.2+s*.6,0,.08,.3,.42,'#5d3b20',0,WD) for q in (-.7,.7)]
def redgate(m,w=6.2,big=True):   # park gate house in red with cream courses
    R,T='#c4342a','#f3e9da'; h=5.6 if big else 3.9
    for s in (-1,1): m.box(s*(w/2-.9),1.5,0,1.8,3.6,h-1.2,R,0,PL); solL(m,s*(w/2-.9)-.9,s*(w/2-.9)+.9,-.3,3.3,5)
    A=arch(w-3.6,h-1.9,'round',8); T_=[(p[0],h-1.2) for p in A]; K=len(A)
    for y,f in ((-.3,1),(3.3,-1)): V=[(p[0],y,p[1]) for p in A]+[(p[0],y,p[1]) for p in T_]; F=[(k,k+1,K+k+1,K+k) for k in range(1,K-2)]; m.add(V,[q[::f] for q in F],R,0,PL)
    m.add([(p[0],y,p[1]) for y in (-.3,3.3) for p in A],[(k,K+k,K+k+1,k+1) for k in range(K-1)],T,0,PL)
    for a,b in zip(A,A[1:]): m.tube((a[0],-.34,a[1]),(b[0],-.34,b[1]),.09,T,4,0,ST)
    for k in range(4): m.box(0,1.5,h-1.2+k*.42,w+.5-k*.7,4.2-k*.6,.24,R,0,PL); m.box(0,1.5,h-.96+k*.42,w+.65-k*.7,4.35-k*.6,.18,T,0,ST)
    for s in (-1,1): [m.box(s*(w/2-.9),-.33,.4+j*.9,1.2,.08,.6,'#a8261e',0,PL) for j in range(4)]
    if big: board(m,'बाल उद्यान',0,h-1.25,w-2.6,.62,'#f3e9da','#a8261e',-.42)
def parkedge(m,LNx,t0,t1,o,gates=()):   # low red and white wall, white posts with round heads, green rail
    n=round((t1-t0)/2.6); s=1 if o>0 else -1
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n
        if any(abs((a+b)/2-g)<w for g,w in gates): continue
        p,q=P2(LNx,a,o),P2(LNx,b,o); wa=LNx.W(a,o); 
        if not free(LNx.W((a+b)/2,o),.8): continue
        L=math.dist(p,q); m.push((*p,0),math.atan2(q[1]-p[1],q[0]-p[0])); m.box(L/2,0,0,L,.32,.62,'#c4342a',0,PL); m.box(L/2,0,.62,L,.42,.12,'#f0ece2',0,ST); m.box(0,0,0,.42,.42,2.3,'#f0ece2',0,PL); m.lathe(0,0,2.3,[(.28,0),(.28,.12),(.12,.2),(.24,.42),(.2,.62),(.001,.74)],'#f0ece2',8,0,ST)
        for z in (1.0,1.9): m.box(L/2,0,z,L,.05,.06,'#2f7a4a',.3,WH)
        for k in range(1,9): m.box(k*L/9,0,.74,.035,.035,1.4,'#2f7a4a',.3,WH); m.lathe(k*L/9,0,2.12,[(.04,0),(.001,.16)],'#2f7a4a',4,.3,WH)
        solL(m,0,L,-.2,.2,2.3); m.pop()
def barron(m,w=17,d=14):   # white corner house, worn, under two blue hoardings
    old(m,w,d,1,'#e4e2da','#c6c2b6',(('पुस्तक भंडार','#1f4fa8','#ffffff'),('चश्मा घर','#f0c52a','#1b1b1d'),('फल जूस','#1f7a3d','#ffffff'),('बिरयानी','#a8261e','#ffe26a')),balc=False,sh='gggg',gf=4.2); 
    m.push((-w/2+3,4,8.6),0); m.box(0,1,0,5,6,3,'#dcdad0',0,PL); m.pop()
    for (x,bw,bh,z,bg,l1,l2,c2) in ((-w*.24,8.4,4.6,9.2,'#1f5fb8','ज्ञान घी','शुद्ध और दानेदार','#ffe26a'),(w*.22,9.6,5.6,10.2,'#2f7fc4','तूफ़ान बाइक','हर रास्ता अपना','#ffffff')):
        for k in range(4): m.tube((x-bw*.42+k*bw*.28,.5,8),(x-bw*.42+k*bw*.28,.5,z+bh),.08,'#55595c',5,.2,WH)
        m.box(x,.2,z,bw,.22,bh,'#6f7476',.2,WH); m.box(x,.04,z+.12,bw-.24,.1,bh-.24,bg,.5,WH); dtext(m,l1,x,z+bh*.66,bh*.27,'#ffffff',-.04); dtext(m,l2,x,z+bh*.27,bh*.15,c2,-.04)
def whiteblock(m): flat(m,34,12,3,'#e9ebea','#c4c9ca','#4b5a62',gf=4,fh=3.5,cols=9,par=.6)
def trihoard(m,w=15,h=3.8):   # wide blue hoarding on a green hedge, seen from both sides
    m.box(0,0,0,w+1.6,2.2,.35,'#d8d0c0',0,ST)
    for i in range(int((w+1.6)/.8)): m.box(-(w+1.6)/2+.4+i*.8,-1.12,0,.8,.06,.36,'#f0b52c' if i%2 else '#1b1b1d',.2,WH); m.box(-(w+1.6)/2+.4+i*.8,1.12,0,.8,.06,.36,'#f0b52c' if i%2 else '#1b1b1d',.2,WH)
    for y in (-.7,0,.7): hedge(m,-w/2,w/2,y,.3,2.3,1.0)
    for i in range(int(w/.35)): m.box(-w/2+i*.35,-1.05,.3,.04,.04,2.2,'#2f8a4a',.3,WH)
    m.box(0,0,2.7,w,.4,h,'#5b6063',.2,WH)
    for s in (0,math.pi):
        m.push((0,0,0),s); m.box(0,-.24,2.85,w-.3,.08,h-.3,'#1c3f9c',.55,WH); m.box(w*.12,-.3,3.0,w*.32,.05,h-.6,'#f0c04a',.5,WH); dtext(m,'लखनऊ',w*.12,5.0,1.0,'#a8261e',-.35); dtext(m,'मेला',w*.12,3.8,.95,'#1c3f9c',-.35); dtext(m,'चारबाग',-w*.24,5.2,1.1,'#ffffff',-.3); dtext(m,'सर्विस सेंटर 500 मी',-w*.24,3.7,.62,'#ffe26a',-.3); dtext(m,'सेवा',w*.4,4.6,1.0,'#ffffff',-.3)
        m.add([(-w*.45+u,-.3,4.3+v) for u,v in ((-.12,-1),(.12,-1),(.12,.3),(.5,.3),(.5,.0),(1.0,.5),(.5,1.0),(.5,.65),(-.12,.65))],[(0,1,2,8),(2,3,7,8),(4,5,6)],'#ffffff',.5,WH); m.pop()
    solL(m,-w/2-.8,w/2+.8,-1.1,1.1,6)
# ------------------------------------------------ metro
CO='#bdb6aa'
def dk(t):   # height of the underside of the deck along line B
    return max(0,min(8.7,(t-138)*8.7/132))
def gfence(m,LNx,t0,t1,o,plants=True):   # green rail with round arches on a kerb
    n=round((t1-t0)/2.4)
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; p,q=P2(LNx,a,o),P2(LNx,b,o); L=math.dist(p,q); m.push((*p,.45),math.atan2(q[1]-p[1],q[0]-p[0])); G='#2f8a55'
        m.box(0,0,0,.09,.09,1.45,G,.3,WH); m.lathe(0,0,1.45,[(.08,0),(.001,.2)],G,4,.3,WH); m.box(L/2,0,.12,L,.04,.05,G,.3,WH); ptube(m,[(L/2-L/2*math.cos(k*math.pi/6),0,.95+.42*math.sin(k*math.pi/6)) for k in range(7)],.03,G)
        for k in range(1,8): x=k*L/8; m.box(x,0,0,.03,.03,.95+.42*math.sin(math.acos(1-2*k/8)),G,.3,WH)
        m.pop()
def kerbbox(m,LNx,t0,t1,hw,top='#8a7a5c',h=.45):   # wide median between striped kerbs
    n=round((t1-t0)/1.5)
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; V=[(*P2(LNx,t,o),z) for t in (a,b) for o,z in ((-hw,0),(-hw,h),(hw,h),(hw,0))]; c='#ece8dc' if i%2 else '#1b1b1d'; m.add(V,[(0,4,5,1),(2,6,7,3)],c,.05,ST); m.add(V,[(1,5,6,2)],top,0,GR if top[1:3] in('4d','5a') else ST)
        if i==0: m.add(V[:4],[(0,1,2,3)],'#ece8dc',0,ST)
        if i==n-1: m.add(V[4:],[(3,2,1,0)],'#ece8dc',0,ST)
    k=max(1,round((t1-t0)/12))
    for i in range(k): a,b=t0+(t1-t0)*i/k,t0+(t1-t0)*(i+1)/k; solW([LNx.W(a,-hw),LNx.W(b,-hw),LNx.W(b,hw),LNx.W(a,hw)],1.6)
def ramp(m,t0,t1):   # the metro comes up from under the road: grey walls, bent spikes, creepers
    kerbbox(m,CB,t0,t1,2.9); n=round((t1-t0)/2.5); W=1.95
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; za,zb=dk(a)+2.6,dk(b)+2.6
        for s in (-1,1):
            V=[(*P2(CB,t,s*o),z) for t,z1 in ((a,za),(b,zb)) for o,z in ((W,.45),(W,z1),(W-.28,z1),(W-.28,.45))]; F=[(0,4,5,1),(1,5,6,2),(2,6,7,3)]; m.add(V,F if s<0 else [f[::-1] for f in F],CO,0,PL)
            m.tube((*P2(CB,a,s*(W+.02)),za),(*P2(CB,b,s*(W+.02)),zb),.1,'#d9d3c6',4,0,ST)
            for k in range(7):
                t=a+(b-a)*(k+.5)/7; z=za+(zb-za)*(k+.5)/7; p=P2(CB,t,s*(W-.1)); q=P2(CB,t,s*(W+.55)); m.tube((*p,z),(*p,z+1.15),.022 if k else .06,'#d9d8d2',3,.3,WH); m.tube((*p,z+1.15),(*q,z+1.75),.02 if k else .05,'#d9d8d2',3,.3,WH)
            for h in (.35,1.0): m.tube((*P2(CB,a,s*(W-.1)),za+h),(*P2(CB,b,s*(W-.1)),zb+h),.025,'#d9d8d2',3,.3,WH)
            for k in range(3): t=a+(b-a)*(k+.5)/3; x,y=P2(CB,t,s*2.4); q_=.75+.6*rn.random(); m.lathe(x+rn.random()*.3,y,.4,[(.55*q_,0),(.72*q_,.28),(.6*q_,.62*q_),(.28*q_,.86*q_),(.001,.92*q_)],['#47752f','#5a8a3a','#3d6828'][(i+k)%3],6,0,GR)
        slab(m,[P2(CB,a,-W),P2(CB,b,-W),P2(CB,b,W),P2(CB,a,W)],max(.5,dk(a)+1.0),'#6d675d',ST)
def viaduct(m,t0,t1,step=26,skip=(),end=False):
    PR=[(-1.9,0),(-2.5,.5),(-4.4,1.7),(-4.55,1.75),(-4.55,2.95),(-4.3,2.95),(-4.3,2.05),(4.3,2.05),(4.3,2.95),(4.55,2.95),(4.55,1.75),(4.4,1.7),(2.5,.5),(1.9,0)]; K=len(PR); n=round((t1-t0)/6.5)
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; V=[(*P2(CB,t,o),dk(t)+z) for t in (a,b) for o,z in PR]
        m.add(V,[(k,K+k,K+(k+1)%K,(k+1)%K) for k in range(K)],CO,0,PL)
        if (i==0 and end) : m.add(V[:K],[tuple(range(K))],CO,0,PL)
        if i==n-1: m.add(V[K:],[tuple(range(K-1,-1,-1))],CO,0,PL)
        for s in (-1,1): m.tube((*P2(CB,a,s*4.42),dk(a)+3.3),(*P2(CB,b,s*4.42),dk(b)+3.3),.04,'#8f9496',4,.3,WH); [m.tube((*P2(CB,a,s*g),dk(a)+2.2),(*P2(CB,b,s*g),dk(b)+2.2),.06,'#6b5a4c',4,.5,WH) for g in (1.3,2.75)]
        if i%4==1:      # overhead line mast
            x,y=P2(CB,a,0); z=dk(a)+2; m.box(x,y,z,.24,.24,6,'#9aa0a2',.3,WH); [m.tube((x,y,z+5.6),(*P2(CB,a,s*2.2),z+5.0),.04,'#9aa0a2',4,.3,WH) for s in (-1,1)]
    t=t0+step*.4
    while t<t1:
        if not any(abs(t-c)<w for c,w in skip):
            h=dk(t); (x,y)=P2(CB,t,0); m.push((x,y,0),CB.ang(t)-math.pi/2)
            m.lathe(0,0,0,[(1.25,0),(1.25,.9),(1.02,1.0),(1.0,h-2.2)] if h>4 else [(1.1,0),(1.1,h)],'#b3a996',18,0,PL)
            if h>4:
                Q=[(1.0,h-2.3),(1.3,h-1.6),(2.1,h-.9),(2.3,h-.02)]; V=[]
                for r,z in Q: V+=[(r*math.cos(k*math.pi/9)*1.0,min(1.05,r)*math.sin(k*math.pi/9),z) for k in range(18)]
                m.add(V,[(j*18+k,j*18+(k+1)%18,(j+1)*18+(k+1)%18,(j+1)*18+k) for j in range(3) for k in range(18)],'#b3a996',0,PL,True)
                for k in range(12):    # red and white slanting bands
                    a,b=k*math.pi/6,(k+1)*math.pi/6
                    for j in range(3): z=1.55+j*.62; m.add([(1.045*math.cos(a),1.045*math.sin(a),z),(1.045*math.cos(b),1.045*math.sin(b),z+.31),(1.045*math.cos(b),1.045*math.sin(b),z+.62),(1.045*math.cos(a),1.045*math.sin(a),z+.31)],[(0,1,2,3)],'#d8342c',.3,WH); m.add([(1.045*math.cos(a),1.045*math.sin(a),z+.31),(1.045*math.cos(b),1.045*math.sin(b),z+.62),(1.045*math.cos(b),1.045*math.sin(b),z+.93),(1.045*math.cos(a),1.045*math.sin(a),z+.62)],[(0,1,2,3)],'#f2f0ea',.3,WH)
                m.lathe(0,0,.35,[(1.27,0),(1.27,.3)],'#f0922a',18,.3,WH)
                if int(t)%3==0: m.box(0,-1.15,4.0,1.5,.12,2.2,'#22348c',.4,WH); dtext(m,'लक्ष्य',0,5.5,.55,'#ffe26a',-1.23); dtext(m,'कोचिंग',0,4.7,.42,'#ffffff',-1.23)
            solL(m,-1.2,1.2,-1.2,1.2,max(1,h)); m.pop()
        t+=step
def metrostn(m,t0,t1):   # station hall across the whole road
    L=t1-t0; n=round(L/9); W=16.2; z0=6.4
    for i in range(n+1):
        t=t0+L*i/n
        for s in (-1,1):
            x,y=P2(CB,t,s*15.6); m.cyl(x,y,0,.62,.58,z0+.2,'#c9c4b8',14,.1,PL); p=CB.W(t,s*15.6); solW([(p[0]-.6,p[1]-.6),(p[0]+.6,p[1]-.6),(p[0]+.6,p[1]+.6),(p[0]-.6,p[1]+.6)],7)
    for i in range(n):
        a,b=t0+L*i/n,t0+L*(i+1)/n; PR=[(-W,z0),(-W,z0+1.7),(-W-.7,z0+1.7),(-W-.7,z0+2.6),(-W+.2,z0+2.6),(-W+.2,z0+9.4),(0,z0+11.2),(W-.2,z0+9.4),(W-.2,z0+2.6),(W+.7,z0+2.6),(W+.7,z0+1.7),(W,z0+1.7),(W,z0)]; K=len(PR)
        V=[(*P2(CB,t,o),z) for t in (a,b) for o,z in PR]
        for k in range(K): c='#6f6a60' if k==K-1 else '#e6ddc6' if k in(4,7) else '#9fa7aa' if k in (5,6) else '#cfcac0'; m.add(V,[(k,K+k,K+(k+1)%K,(k+1)%K)],c,.15,PL if c=='#cfcac0' else WH)
        if i==0: m.add(V[:K],[tuple(range(K))],'#e6ddc6',.15,WH)
        if i==n-1: m.add(V[K:],[tuple(range(K-1,-1,-1))],'#e6ddc6',.15,WH)
        for s in (-1,1):      # panel joints, glass band, lights below
            for q in range(1,4): t=a+(b-a)*q/3; x,y=P2(CB,t,s*(W-.14)); m.push((x,y,0),CB.ang(t)); m.box(0,0,z0+2.6,.07,.12,6.8,'#b5ab92',.1,WH); m.pop()
            t=(a+b)/2; m.push((*P2(CB,t,s*(W-.15)),0),CB.ang(t)); m.box(0,0,z0+5.2,(b-a)*.8,.14,2.0,'#4a6a78',.9,WH); m.pop(); m.push((*P2(CB,t,s*8),0),CB.ang(t)); m.box(0,0,z0-.08,1.6,.3,.08,'#fff6d8',.95,WH); m.pop()
    for (t,da) in ((t0,0),(t1,math.pi)):
        x,y=P2(CB,t,0); m.push((x,y,0),CB.ang(t)-math.pi/2+da); 
        for s in (-1,1): dtext(m,'चारबाग',s*8.3-2.9,z0+.85,1.05,'#c9302c',-.08); dtext(m,'Charbagh',s*8.3+3.0,z0+.85,.95,'#c9302c',-.08); disc(m,s*8.3+.05,-.09,z0+.85,.5,'#c9302c'); disc(m,s*8.3+.05,-.12,z0+.85,.3,'#f4f0e6')
        m.box(0,-1.2,z0+4.6,12,.5,3.4,'#a3282a',.3,WH); dtext(m,'लखनऊ मेट्रो',0,z0+6.6,1.4,'#ffffff',-1.5); dtext(m,'चारबाग स्टेशन',0,z0+5.3,.8,'#ffe9b0',-1.5); m.pop()
def fbridge(m,t,o0,o1,z=6.2):   # covered foot bridge with a green round roof and a stair down
    a,b=P2(CB,t,o0),P2(CB,t,o1); L=math.dist(a,b); m.push((*a,0),math.atan2(b[1]-a[1],b[0]-a[0]))
    def deck(x0,x1,z0,z1,n):
        for i in range(n):
            xa,xb=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n; za,zb=z0+(z1-z0)*i/n,z0+(z1-z0)*(i+1)/n
            m.add([(x,y,q) for x,q0 in ((xa,za),(xb,zb)) for y,q in ((-1.5,q0-.3),(-1.5,q0),(1.5,q0),(1.5,q0-.3))],[(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'#b9b4a8',0,PL)
            for s in (-1,1):
                for h in (.1,.6,1.1): m.tube((xa,s*1.45,za+h),(xb,s*1.45,zb+h),.035,'#8f9698',4,.3,WH)
                m.box(xa,s*1.45,za,.09,.09,2.7,'#7d8587',.3,WH)
            V=[(x,1.75*math.cos(k*math.pi/6),q0+2.6+.75*math.sin(k*math.pi/6)) for x,q0 in ((xa,za),(xb,zb)) for k in range(7)]; F=[(k,k+1,k+8,k+7) for k in range(6)]; m.add(V,F+[f[::-1] for f in F],'#3f8f86',.35,WH)
    deck(0,L,z,z,max(2,round(L/2.6)))
    m.push((L,0,0),math.pi/2); deck(0,11,z,.3,6); [m.cyl(x,0,0,.22,.22,z*(1-x/11.2),'#a39d90',8,0,PL) for x in (3.5,7)]; solL(m,0,11.4,-1.6,1.6,5); m.pop(); m.cyl(L-.6,0,0,.4,.4,z,'#a39d90',10,0,PL); solL(m,L-1.1,L-.1,-.5,.5,6); m.pop()
def tempo(m,x,y,a,c='#1f8a4c'):   # green shared tempo
    m.push((x,y,0),a); m.box(0,0,.45,1.5,3.6,.75,c,.35,WH); m.box(0,.3,1.2,1.5,3.0,.12,c,.35,WH); m.box(0,.35,2.0,1.62,3.3,.12,c,.3,WH); m.lathe(0,0,0,[(.001,0)],c,3) if 0 else None
    for s in (-1,1):
        for q in (-1.05,0,.95,1.75): m.box(s*.72,q,1.25,.08,.1,.78,c,.3,WH)
        m.box(s*.77,.3,.85,.03,3.0,.14,'#f0d23a',.4,WH)
        for q in (-1.15,1.2): m.push((s*.72,q,.32),math.pi/2); disc(m,0,-.1,0,.32,'#17181a',12,.1); disc(m,0,.0,0,.32,'#17181a',12,.1); m.pop(); m.box(s*.74,q,.06,.16,.5,.52,'#17181a',.1,WH)
    m.add([(-.72,-1.8,.6),(.72,-1.8,.6),(.72,-1.75,1.2),(-.72,-1.75,1.2),(.66,-1.25,2.05),(-.66,-1.25,2.05)],[(0,1,2,3)],c,.35,WH); m.add([(-.7,-1.76,1.2),(.7,-1.76,1.2),(.66,-1.3,2.0),(-.66,-1.3,2.0)],[(0,1,2,3)],'#3b4c55',.9,WH); m.box(0,1.95,.85,1.3,.05,1.1,'#26343a',.8,WH)
    for s in (-.5,.5): disc(m,s,-1.84,.85,.13,'#fff6d8',8,.9); m.box(s,2.0,.7,.2,.04,.14,'#d42a2a',.8,WH)
    m.box(0,.6,.95,1.2,1.6,.3,'#7a2f2a',.1,WH); solL(m,-.85,.85,-1.85,2.0,2); m.pop()
def tarps(m,w=30):   # hawkers under blue, orange and green sheets
    n=round(w/3.4)
    for i in range(n):
        x=-w/2+(i+.5)*w/n; c=['#1f63b8','#e8742c','#2a7fd0','#3f9a5a','#d9432f','#1f63b8'][i%6]; h=2.3+.25*(i%3); b=w/n*.98; V=[]
        for r,(y,z) in enumerate(((0,h),(1.3,h+.45),(2.8,h+.1))): V+=[(x-b/2+b*k/4,y,z-.16*math.sin(k*math.pi/4)+.04*((k+r)%2)) for k in range(5)]
        F=[(r*5+k,r*5+k+1,r*5+k+6,r*5+k+5) for r in range(2) for k in range(4)]; m.add(V,F+[f[::-1] for f in F],c,.15,WH)
        for s in (-1,1): [m.tube((x+s*b*.47,y,0),(x+s*b*.47,y,z),.035,'#7d6a4f',4,0,WD) for y,z in ((.05,h),(2.75,h+.1))]
        m.box(x,1.3,0,b*.8,1.2,.75,['#8a5a33','#5a6e7a','#a84a32'][i%3],0,WD); 
        for k in range(7): m.lathe(x-b*.33+k*b*.11,1.0+.5*(k%2),.75,[(.13,0),(.17,.1),(.1,.24),(.001,.3)],['#e8862c','#d9302c','#f0c52a','#5fa03a','#e9e2d2'][(i+k)%5],7,.3,WH)
        solL(m,x-b*.4,x+b*.4,.7,1.9,1.2)
def auto(m,x,y,a,old_=False):   # yellow and green three wheeler
    G,Y='#1f7a3f','#f0c22a'; m.push((x,y,0),a); m.box(0,.35,.35,1.3,1.7,.75,G,.4,WH); m.box(0,-.85,.35,.8,.8,.6,G,.4,WH); m.box(0,.35,.72,1.33,1.6,.09,Y,.4,WH)
    V=[(x_,y_,z) for y_,z,w in ((-.95,1.0,.42),(-.62,1.72,.55),(.3,1.86,.62),(1.2,1.72,.62),(1.28,1.1,.64)) for x_ in (-w,w)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(1,4)]; m.add(V,F+[f[::-1] for f in F],Y,.25,WH); m.add(V[:4],[(0,1,3,2),(2,3,1,0)],'#8fb4bf',.9,WH)
    for s in (-1,1): m.tube((s*.6,-.5,1.0),(s*.55,-.62,1.72),.03,'#22262a',4,.3,WH); m.tube((s*.63,.35,1.05),(s*.62,.35,1.84),.03,'#22262a',4,.3,WH); m.push((s*.62,.75,.27),math.pi/2); disc(m,0,-.07,0,.27,'#17181a',10,.1); disc(m,0,.07,0,.27,'#17181a',10,.1); m.pop()
    m.push((0,-1.05,.25),math.pi/2); disc(m,0,-.06,0,.25,'#17181a',10,.1); disc(m,0,.06,0,.25,'#17181a',10,.1); m.pop(); m.box(0,.55,.95,1.1,.5,.4,'#26262a',.2,WH); disc(m,0,-1.26,.75,.11,'#fff6d8',8,.9); solL(m,-.65,.65,-1.2,1.25,1.8); m.pop()
# ------------------------------------------------ forecourt
def wide(m,w,z,h,bg,lines,post='#4c5f6c',frame=None,both=True,lamps=0,posts=2,fg='#ffffff'):   # long board on posts over the way
    for i in range(posts): x=-w/2+.5+(w-1)*i/(posts-1); m.lathe(x,.25,0,[(.38,0),(.38,.4),(.2,.5),(.18,z+h)],post,10,.3,WH); solL(m,x-.4,x+.4,-.1,.6,7)
    m.box(0,0,z,w,.36,h,frame or post,.3,WH)
    for s in ((0,math.pi) if both else (0,)):
        m.push((0,0,0),s); m.box(0,-.2,z+.16,w-.3,.06,h-.32,bg,.45,WH); [dtext(m,t,u*w,z+v*h,sz,c or fg,-.26) for t,u,v,sz,c in lines]; m.pop()
    for i in range(lamps): x=-w/2+1+(w-2)*i/max(1,lamps-1); m.tube((x,0,z+h),(x,-.9,z+h+.8),.035,'#333333',4,.2,WH); m.box(x,-1.0,z+h+.7,.5,.3,.25,'#2c2c2c',.3,WH); m.box(x,-1.08,z+h+.66,.4,.2,.05,'#fff4d0',.95,WH)
def pinkb(m):   # pink two storey help booth with a striped shade
    P_='#e88aa8'; m.box(0,2.2,0,4.6,4.2,6.4,P_,.05,PL); m.box(0,2.2,6.4,5.1,4.7,.18,'#f6d3dd',0,ST); m.box(0,2.2,3.1,4.8,4.4,.16,'#f6d3dd',0,ST)
    for x in (-1.2,1.2): m.box(x,.06,4.2,1.1,.1,1.3,'#2b3a42',.8,WH); m.box(x,0,4.1,1.35,.16,.1,'#f6d3dd',0,ST)
    m.box(-1.1,.06,0,1.1,.1,2.2,'#4a5a63',.2,WD); m.box(1.1,.06,1.0,1.4,.1,1.1,'#2b3a42',.8,WH); awning(m,0,6.35,5.4,'#c9304a',.1,1.7,'#f6eef0'); board(m,'यात्री सहायता केंद्र',0,2.95,4.6,.85,'#1b2430','#ffffff',.0,edge='#e9e2d0')
    m.add([(-2.2,1.2,6.7),(2.2,1.2,6.7),(2.2,4,8.0),(-2.2,4,8.0)],[(0,1,2,3),(3,2,1,0)],'#8c2f3a',.4,WH); [m.tube((x,4,6.5),(x,4,8.0),.05,'#666666',4,.2,WH) for x in (-2,2)]; solL(m,-2.3,2.3,.1,4.3,6.5)
def redk(m,s1='यात्री सुविधा कक्ष',s2='पूछताछ • खोया पाया',w=7):
    m.box(0,1.6,0,w,3,3.0,'#8c1f26',.2,WH); m.box(0,1.6,3.0,w+.8,3.8,.2,'#6d171d',.2,WH); m.box(0,.07,1.0,w*.8,.1,1.4,'#26343a',.8,WH); [m.box(-w*.4+k*w*.16,.0,1.0,.07,.1,1.4,'#e9d9b0',.3,WH) for k in range(6)]; board(m,s1,0,3.1,w+.5,1.3,'#a8232c','#ffffff',-.2,sub=s2,edge='#f0c96a'); m.box(0,-.2,.9,w*.8,.5,.08,'#d9d2c2',.2,WH); solL(m,-w/2,w/2,0,3.1,3.2)
def prepaid(m):   # deep blue booth under a red and white board
    N='#2a2f78'; m.box(0,2,0,8,3.6,3.3,N,.1,PL); m.box(0,1.4,3.3,10,5.6,.14,'#26282c',.1,WH); m.box(1.6,.14,1.2,1.5,.1,1.0,'#15181a',.6,WH); m.box(1.6,-.1,1.1,1.9,.5,.08,'#c9c4b6',.2,ST); m.box(-1.4,.14,1.2,1.7,.06,1.7,'#e9e6dc',.3,WH)
    for k in range(9): m.box(-3.6+rn.random()*7,.13,.5+rn.random()*2.2,.4,.05,.5,['#f3eee0','#e9d3dd','#f0e9a8'][k%3],.2,WH)
    m.box(0,.2,3.7,9.4,.3,4.4,'#c9302c',.3,WH); m.box(0,.02,4.75,9.0,.08,2.2,'#e4ddd0',.4,WH); dtext(m,'प्रीपेड ऑटो स्टैण्ड',0,7.45,.85,'#ffffff',.0); dtext(m,'सुरक्षित सवारी, तय किराया',0,4.2,.6,'#ffffff',.0)
    for x,h,r in ((-3,1.1,.45),(-1.6,1.5,.55),(0,1.0,.4),(1.6,1.5,.55),(3,1.1,.45)): m.box(x,-.06,4.85,1.2,.08,h,'#b03a35',.3,WH); m.add([(x+r*math.cos(k*math.pi/8),-.07,4.85+h+r*math.sin(k*math.pi/8)) for k in range(9)],[tuple(range(9))],'#f6efdc',.4,WH)
    solL(m,-4,4,.1,3.8,8)
def mast(m,x,y,h=26):
    m.lathe(x,y,0,[(.45,0),(.45,.6),(.3,.7),(.14,h)],'#8d9294',10,.3,WH); m.lathe(x,y,h,[(1.3,0),(1.3,.12)],'#6b7072',14,.3,WH)
    for k in range(10): a=k*math.pi/5; m.box(x+1.4*math.cos(a),y+1.4*math.sin(a),h-.2,.5,.5,.34,'#3c4042',.3,WH); m.box(x+1.45*math.cos(a),y+1.45*math.sin(a),h-.26,.4,.4,.06,'#fff6dc',.95,WH)
def flag(m,x,y,h=20):
    m.lathe(x,y,0,[(1.4,0),(1.4,.3),(1.0,.3),(1.0,.6),(.2,.65),(.09,h)],'#d9d9d4',10,.4,WH); 
    for r,c in enumerate(('#ef8a2c','#f6f4ee','#2f8a45')):
        V=[(x+.1+u*4.6/7,y+.35*math.sin(u*.95),h-.2-(r+q)*1.0-.1*math.sin(u*.8)) for u in range(8) for q in (0,1)]; F=[(2*u,2*u+1,2*u+3,2*u+2) for u in range(7)]; m.add(V,F+[f[::-1] for f in F],c,.15,WH)
    disc(m,x+2.4,y+.05,h-1.75,.001,'#23348c')
def tyre(m,x,y): m.lathe(x,y,0,[(.3,0),(.42,.1),(.42,.2),(.3,.3)],'#1a1a1c',12,.1,WH)
# ================================================= the pieces
def furn(m,Lx,t0,t1,hw,fo,gaps,step=25,poster=True):
    for t in range(int(t0)+10,int(t1)-4,step):
        if any(abs(t-g)<w for g,w in gaps): continue
        x,z=Lx.W(t,0); twin(m,*L2(x,z),Lx.ang(t),poster=['#8f3f63','#b3561a','#2f5a8c'][t%3])
def runs(t0,t1,gaps):
    c=t0; R=[]
    for g,w in sorted(gaps):
        if g+w<t0 or g-w>t1: continue
        if g-w>c+3: R.append((c,g-w))
        c=max(c,g+w)
    if t1>c+3: R.append((c,t1))
    return R
GA=((181,13),(389,11),(488,11),(555,9)); 
def baseA(m,t0,t1,med=True):
    road(m,CA,t0,t1,HA,.02,(-6,6)); 
    for s in (-1,1): paths(m,CA,t0,t1,HA,FA,s)
    for a,b in runs(t0,t1,GA): median(m,CA,a,b)
    furn(m,CA,t0,t1,HA,FA,GA)
def cba():
    setO(385,1810); m=M(); baseA(m,0,208); b=lambda t,o,fn:B(m,CA,t,o,fn); r=FA+.2
    b(9,r,lambda m:cream(m,15,1)); b(28,r,lambda m:oldrow(m,17,4,3)); b(47,r,lambda m:wallrow(m,20,brick=True)); b(68,r,lambda m:flat(m,18,13,3,'#eceae4','#8b9094','#40515a',(('अवध बैंक','#0f4a8c','#ffffff'),('एटीएम 24 घंटे','#c22f2f','#ffffff')),gf=4.6,cols=4))
    b(86,r,lambda m:oldrow(m,15,0,2)); b(113,r,lambda m:hospital(m,34)); b(139,r,lambda m:cream(m,14,2)); b(155,r,lambda m:old(m,14,12,1,'#d9c9a9','#efe2c4',(('समोसा कचौड़ी','#c22f2f','#ffe26a'),('स्टेशनरी','#1f4fa8','#ffffff'),('सैलून','#20232a','#ffd23f'))))
    b(10,-r,lambda m:oldrow(m,16,3,3)); b(29,-r,lambda m:cream(m,17,0)); b(48,-r,lambda m:oldrow(m,16,6,2)); b(67,-r,lambda m:flat(m,18,13,4,'#c9b59a','#7a4a35','#3f5058',(('गेस्ट हाउस','#7a1f5a','#ffffff'),('रेस्टोरेंट','#c9302c','#ffe26a')))); b(90,-r,lambda m:wallrow(m,24,sign=('सरकारी आवास परिसर','#1c3f7a','#ffffff'))); b(112,-r,lambda m:oldrow(m,16,2,3)); b(130,-r,lambda m:cream(m,16,3)); b(150,-r,lambda m:lowoff(m,18))
    # Chitwapur and Lalkuan crossing, the red hoarding on its post in the divider
    x,z=CA.W(163.5,0); 
    hoard2(m,*L2(x,z),CA.ang(163)-math.pi/2,8.6,3.9,8.2,'#d8432f',(('अवध सीमेंट',-.2,.62,.92,'#ffffff'),('भारत की',.3,.72,.6,'#ffffff'),('नंबर 1',.3,.48,.7,'#ffffff'),('मज़बूती',.3,.22,.6,'#ffe9b0'),('पक्का भरोसा',-.2,.28,.6,'#ffe9b0')),'#a8322a')
    b(200,r,lambda m:flat(m,17,13,2,'#d9cdb4','#8f7f66','#41525a',(('चितवापुर मार्केट','#1f7a3d','#ffffff'),('दवाखाना','#ffffff','#c22f2f'))))
    for t,o in ((168,-12.6),(195,12.6)): x,z=CA.W(t,o); signal(m,*L2(x,z),CA.ang(t)+(math.pi/2 if o<0 else -math.pi/2),4.5,red=o<0); solW([(x-.25,z-.25),(x+.25,z-.25),(x+.25,z+.25),(x-.25,z+.25)],6)
    for t,o in ((60,13.6),(140,-13.6)): x,z=CA.W(t,o); epanel(m,*L2(x,z),CA.ang(t)+(math.pi if o>0 else 0))
    x,z=CA.W(83,-13.9); poleT(m,*L2(x,z),CA.ang(83))
    for t,o,s in ((40,13.4,1.6),(47,20,2.3),(54,20,2.1),(100,20,2.4),(108,13.6,2.3),(119,13.6,2.4),(127,20,2.2),(80,-13.4,1.7),(88,-20,2.2),(97,-20,2.4),(103,-13.4,1.8),(148,13.4,1.5),(141,-17,1.6)): tr(t,CA,o,s)
    finish('cba',m,extra=X_)
def cbb():
    setO(300,2000); m=M(); baseA(m,208,400); b=lambda t,o,fn:B(m,CA,t,o,fn); r=FA+.2
    b(235,-r,lambda m:office(m,46)); b(273,-r,lambda m:wallrow(m,8,'#cfc6b2')); b(292,-r,lambda m:cream(m,18,1)); b(312,-r,lambda m:oldrow(m,17,0,3)); b(331,-r,lambda m:cream(m,16,2)); b(353,-r,lambda m:meshsite(m,24)); 
    b(222,r,lambda m:cream(m,18,3)); b(245,r,lambda m:hotelp(m,24)); b(267,r,lambda m:oldrow(m,15,1,3)); b(285,r,lambda m:flat(m,17,13,3,'#e7e5df','#6f8a9c','#3a4c56',(('बाइक शोरूम','#c22f2f','#ffffff'),('एसी • फ्रिज','#1f4fa8','#ffffff')))); b(304,r,lambda m:oldrow(m,16,6,2)); b(333,r,lambda m:wallrow(m,13,brick=True)); b(349,r,lambda m:old(m,18,12,2,'#e2cfc0','#b5836a',(('नाश्ता घर','#b3271f','#ffe26a'),('मोबाइल','#1f4fa8','#ffffff'),('फल भंडार','#1f7a3d','#ffffff'),('चिकन कुर्ती','#7a1f5a','#ffd6ea')))); b(368,r,lambda m:cream(m,14,0))
    x,z=CA.W(336,-6.4); gantry(m,*L2(x,z),CA.ang(336)-math.pi/2,12.6,(('रायबरेली','Raebareli','82',.6),('एस.जी.पी.जी.आई.','S.G.P.G.I.','16',.6),('कानपुर','Kanpur','88',-.6)),'प्रान्तीय खण्ड, लोक निर्माण विभाग, लखनऊ')
    for t,o in ((317,-13.6),(260,13.7)): x,z=CA.W(t,o); epanel(m,*L2(x,z),CA.ang(t)+(math.pi if o>0 else 0))
    x,z=CA.W(286,-13.9); poleT(m,*L2(x,z),CA.ang(286))
    for t,o,s in ((268,-19,2.2),(276,-20,2.4),(279,-13.5,1.7),(342,-19,2.0),(347,-21,2.3),(360,-21,2.2),(366,-13.5,1.8),(371,-19,2.4),(318,19,2.2),(327,20,2.4),(335,19,2.3),(330,13.4,1.7),(296,13.4,1.4),(376,-13.5,1.6)): tr(t,CA,o,s)
    finish('cbb',m,extra=X_)
def cbc():
    setO(150,2190); m=M(); baseA(m,400,CA.L); b=lambda t,o,fn:B(m,CA,t,o,fn); r=FA+.2
    # red gate park, right of travel
    parkedge(m,CA,402,540,r+.3,((470,4.4),(424,3.2)))
    for t,big in ((470,1),(424,0)): B(m,CA,t,r,lambda m:redgate(m,7.4 if big else 5.0,big))
    for i in range(16):
        t=404+i*8.4
        for o,s in ((22+3*(i%2),2.0+.3*(i%3)),(32+2*(i%3),2.4)): 
            if abs(t-470)>5: tr(t,CA,o,s)
    # peepal and tin roofs, left of travel
    b(415,-r,lambda m:oldrow(m,16,4,2)); b(441,-r,lambda m:tin(m,26)); b(464,-r,lambda m:old(m,13,10,1,'#c9a189','#e6cbb8',(('मेडिकल स्टोर','#8c1f2f','#ffffff'),('चाट भंडार','#e08a1a','#ffffff'))))
    for t,o,s in ((436,-19.5,3.4),(446,-20,3.0),(455,-13.5,2.0)): tr(t,CA,o,s)
    x,z=226,2196; m.push((*L2(x,z),0),math.pi*.5*-1-.08); tea(m); m.pop(); T_.append([232,2191,2.8]); T_.append([229,2206,2.3])
    x,z=CA.W(507,0); 
    hoard2(m,*L2(x,z),CA.ang(507)-math.pi/2,8.6,4.0,8.4,'#8c1f3a',(('राज लक्ष्मी मिठाई',0,.66,1.0,'#f3d9a0'),('दिल जीतने वाली मिठास',0,.32,.62,'#ffffff')),'#5a2a22')
    for t,o in ((477,-12.6),(499,12.7),(546,-12.6)): 
        x,z=CA.W(t,o)
        if free((x,z),.5): signal(m,*L2(x,z),CA.ang(t)+(math.pi/2 if o<0 else -math.pi/2),4.8,red=o<0); solW([(x-.25,z-.25),(x+.25,z-.25),(x+.25,z+.25),(x-.25,z+.25)],6)
    # Barron Road corner and the pump
    b(579,r,lambda m:barron(m,18)); b(612,r,lambda m:pump(m,24,'#1f4fa8','#f2b81c','#f0efe8',True)); x,z=CA.W(612,r+25); m.push((*L2(x,z),0),CA.ang(612)+math.pi); whiteblock(m); m.pop(); b(638,r,lambda m:wallrow(m,18,'#4aa39a',2.0,sign=('स्वच्छ लखनऊ','#1f7a8c','#ffffff'))); b(655,r,lambda m:cream(m,14,1))
    for t,o,s in ((594,28,2.6),(629,24,2.3),(640,22,2.4),(646,21,2.2)): tr(t,CA,o,s)
    # triangular island: hedge, rail, trees, the wide board at its tip
    tri=[(196,2201),(191,2234),(188,2322),(172,2304),(152,2284),(131,2268),(133,2250),(160,2230),(182,2213)]
    slab(m,[L2(*p) for p in tri],.06,'#5f8a3c',GR)
    n=len(tri)
    for i in range(n):
        p,q=tri[i],tri[(i+1)%n]; L=math.dist(p,q); k=round(L/2.4); a,b_=L2(*p),L2(*q); m.push((*a,0),math.atan2(b_[1]-a[1],b_[0]-a[0])); 
        for j in range(k): m.box((j+.5)*L/k,0,0,L/k,.4,.4,'#ece8dc' if j%2 else '#1b1b1d',0,ST); m.box(j*L/k,0,.4,.08,.08,1.2,'#2f7a4a',.3,WH); m.box((j+.5)*L/k,0,1.45,L/k,.05,.06,'#2f7a4a',.3,WH); m.box((j+.5)*L/k,0,.8,L/k,.05,.06,'#2f7a4a',.3,WH)
        solL(m,0,L,-.2,.2,1.5); m.pop()
    for x,z,s in ((186,2222,2.3),(178,2234,2.5),(184,2250,2.4),(170,2246,2.2),(176,2266,2.6),(183,2284,2.3),(162,2262,2.4),(170,2286,2.2),(154,2248,2.0),(182,2305,2.0)): T_.append([x,z,s])
    x,z=138,2260; m.push((*L2(x,z),0),math.radians(-115)+math.pi/2+math.pi*.12); trihoard(m); m.pop()
    # left of travel after the triangle, south side
    for t,o in ((520,13.7),): x,z=CA.W(t,o); epanel(m,*L2(x,z),CA.ang(t)+math.pi)
    finish('cbc',m,extra=X_)
GB=((70,9),(579,9))
def baseB(m,t0,t1):
    road(m,CB,t0,t1,HB,.02,(-9.2,-5.6,5.6,9.2)); 
    for s in (-1,1): paths(m,CB,t0,min(t1,768),HB,FB,s)
def cbd():
    setO(-90,2242); m=M(); baseB(m,0,300); b=lambda t,o,fn:B(m,CB,t,o,fn); r=FB+.2
    median(m,CB,2,61); ramp(m,80,205); kerbbox(m,CB,205,300,2.4,'#5a7d3c'); viaduct(m,205,300,26,end=True)
    for s in (-1,1): gfence(m,CB,206,300,s*2.2)
    b(14,r,lambda m:oldrow(m,17,2,3)); b(33,r,lambda m:cream(m,17,3)); b(53,r,lambda m:oldrow(m,17,0,2)); b(74,r,lambda m:flat(m,19,13,4,'#d9c7ae','#8c4a32','#3f5058',(('होटल यात्री','#20232a','#ffd76a'),('भोजनालय','#c9302c','#ffffff')))); b(95,r,lambda m:oldrow(m,17,5,3)); b(114,r,lambda m:cream(m,16,0)); b(133,r,lambda m:oldrow(m,17,1,3)); b(153,r,lambda m:cream(m,18,2)); b(174,r,lambda m:oldrow(m,18,3,2)); b(195,r,lambda m:flat(m,18,13,3,'#cfd6d9','#4a5a6e','#3a4c56',(('ट्रांसपोर्ट नगर ऑफिस','#1c3f7a','#ffffff'),('टायर','#1d1d1f','#ffb03a')))); b(215,r,lambda m:oldrow(m,17,6,3)); b(235,r,lambda m:cream(m,18,1)); b(256,r,lambda m:oldrow(m,18,4,3)); b(278,r,lambda m:cream(m,18,3))
    b(24,-r,lambda m:wallrow(m,16,brick=True)); b(44,-r,lambda m:cream(m,16,2)); 
    for i in range(6): b(76+i*29+14.5-14,-r,lambda m:wallrow(m,28,['#d8d0bf','#cfc6b2'][i%2],2.4,sign=(('खेल मैदान','#1f7a3d','#ffffff') if i==1 else ('स्वच्छ भारत, स्वच्छ लखनऊ','#f4f0e6','#1c5fa8') if i==4 else None)))
    b(262,-r,lambda m:cream(m,15,0)); b(291,-r,lambda m:oldrow(m,14,2,2))
    for t in (112,190): x,z=CB.W(t,-15.4); m.push((*L2(x,z),0),CB.ang(t)); m.box(0,.9,2.5,6,2.2,.12,'#3f7f92',.3,WH); [m.box(s*2.7,1.7,0,.12,.12,2.5,'#6b7072',.3,WH) for s in (-1,1)]; m.box(0,1.7,.5,5,.4,.08,'#8f9496',.3,WH); board(m,'बस स्टॉप',0,2.55,5,.6,'#1f4fa8','#ffffff',-.1); m.pop()
    for i in range(20): t=66+i*9.4; tr(t,CB,-(22+3*(i%3)),2.1+.25*(i%3)); (tr(t+4,CB,-15.7,1.6) if i%3==1 else None)
    for t in (30,88,146,204,268): tr(t,CB,15.7,1.5)
    for t,o in ((125,16),(240,16)): x,z=CB.W(t,o); epanel(m,*L2(x,z),CB.ang(t)+math.pi)
    finish('cbd',m,extra=X_)
def cbe():
    setO(-390,2262); m=M(); baseB(m,300,560); b=lambda t,o,fn:B(m,CB,t,o,fn); r=FB+.2
    kerbbox(m,CB,300,560,2.4,'#5a7d3c'); viaduct(m,300,560,26)
    for s in (-1,1): gfence(m,CB,300,560,s*2.2)
    for t in range(302,558,6): x,y=P2(CB,t,0); hedge(m,x-1.4,x+1.4,y,.4,.8,1.2)
    metrostn(m,452,548)
    b(302,r,lambda m:oldrow(m,18,0,3)); b(323,r,lambda m:cream(m,18,1)); b(344,r,lambda m:oldrow(m,18,5,3)); b(364,r,lambda m:flat(m,18,13,5,'#e9dfd0','#7a2f35','#3f5058',(('होटल मिलन','#7a1f2f','#ffe26a'),('एसी कमरे','#20232a','#ffffff')))); b(385,r,lambda m:oldrow(m,18,1,3)); b(405,r,lambda m:cream(m,18,2)); b(427,r,lambda m:oldrow(m,18,3,3))
    for i,t in enumerate((455,476,497,518,539)): b(t,r+4,lambda m:(oldrow(m,18,2+i,3) if i%2 else cream(m,18,i)))
    b(318,-r-6,lambda m:wallrow(m,30,'#d8d0bf')); b(350,-r-6,lambda m:wallrow(m,30,'#cfc6b2')); b(382,-r-6,lambda m:wallrow(m,30,'#d8d0bf')); b(414,-r-6,lambda m:wallrow(m,30,'#cfc6b2'))
    for t in (322,362,402): b(t,-r-.4,lambda m:tarps(m,34))
    for i in range(13):
        t=306+i*9.6; x,y=P2(CB,t,-15.6); tempo(m,x,y,CB.ang(t)+math.pi/2+math.pi+.12*math.sin(i*2.1),['#1f8a4c','#1f8a4c','#2a9a5a'][i%3])
    for (t,o) in ((444,-15.8),(444,15.8)): s=1 if o>0 else -1; fbridge(m,441,s*3,s*24)
    for i in range(9): x,y=P2(CB,458+i*9.5,-15.4); auto(m,x,y,CB.ang(458+i*9.5)+math.pi/2+.1*(i%3))
    b(505,-r-6,lambda m:wallrow(m,44,'#d9cdb8',2.2,sign=('स्टेशन पार्किंग','#1f4fa8','#ffffff')))
    for i in range(14): tr(306+i*18,CB,-(29+2*(i%2)),2.4)
    x,z=CB.W(421,-16); hoarding(m,*L2(x,z),CB.ang(433)-math.pi/2,8,4,7,'#b03a52',(('रंगोली साड़ी',0,.64,1.1,'#ffffff'),('हर रंग में लखनऊ',0,.3,.7,'#ffe26a')),post=1)
    finish('cbe',m,extra=X_)
def cbf():
    setO(-620,2320); m=M(); baseB(m,560,CB.L); b=lambda t,o,fn:B(m,CB,t,o,fn); r=FB+.2
    for t0,t1 in ((560,569),(589,CB.L-14)): kerbbox(m,CB,t0,t1,2.4,'#5a7d3c'); [gfence(m,CB,t0,t1,s*2.2) for s in (-1,1)]
    viaduct(m,560,CB.L-14,26,skip=((579,10),))
    b(562,r+4,lambda m:cream(m,18,3)); b(589,r,lambda m:flat(m,18,13,5,'#f0e6d2','#a8443a','#3f5058',(('होटल दीप अवध','#1d2430','#ffd76a'),('शुद्ध भोजन','#1f7a3d','#ffffff')),vs=('होटल','#a02318','#ffffff'))); b(667,r,lambda m:oldrow(m,18,6,3)); b(686,r,lambda m:cream(m,18,0)); b(705,r,lambda m:oldrow(m,18,2,3)); b(723,r,lambda m:cream(m,15,1)); b(759,r,lambda m:cream(m,17,2))
    # ---- forecourt: carriageway, garden, booths
    Q=lambda x,z:L2(x,z)
    for i in range(26):
        for k in range(9): x0,z0=-704+i*8,2293.5+k*11; slab(m,[Q(x0,z0),Q(x0+8,z0),Q(x0+8,z0+11),Q(x0,z0+11)],.025,'#ffffff',21)
    def face(x,z,fn,a=0): m.push((*Q(x,z),0),a); fn(m); m.pop()      # a=0 looks south (to the station), pi looks north (to the road)
    N=math.pi
    face(-611,2302,lambda m:wide(m,26,6.4,1.5,'#141618',(('लखनऊ रेलवे स्टेशन आपका स्वागत करता है',0,.45,.95,None),),post='#55727c',frame='#141618'))
    face(-528,2303,lambda m:wide(m,18,6.0,1.5,'#141618',(('चारबाग रेलवे स्टेशन',0,.45,.95,None),),post='#55727c',frame='#141618'))
    face(-611,2346,lambda m:wide(m,24,6.2,2.6,'#e9edf0',(('मुस्कुराइए, आप लखनऊ में हैं',0,.6,1.15,'#1c3f8c'),('टिकट • ट्रेन • ठहरने की जानकारी',0,.24,.6,'#c22f2f')),post='#c4203a',frame='#c4203a',lamps=4))
    face(-640,2364,lambda m:wide(m,15,5.6,1.3,'#1f2f8c',(('लखनऊ आगमन पर आपका हार्दिक स्वागत',0,.45,.62,None),),post='#5f6d78',frame='#c4203a'))
    face(-588,2309,pinkb,N); face(-634,2309,lambda m:redk(m),N); face(-575,2372,prepaid,N); face(-655,2334,lambda m:redk(m,'ठंडा पानी • बुक स्टॉल','सफ़र का साथी',8),N*.5)
    # dividers
    for p,q in (((-598,2314),(-598,2376)),((-624,2314),(-624,2340)),((-624,2352),(-624,2376)),((-660,2372),(-630,2376)),((-566,2380),(-520,2380))): cbar2(m,Q(*p),Q(*q))
    for z in range(2320,2376,14): lamp(m,*Q(-597.2,z)); lamp(m,*Q(-624.8,z)) if not 2338<z<2354 else None
    # garden with palms, low wall and flowers
    G=[(-592,2318),(-520,2314),(-518,2360),(-590,2364)]; slab(m,[Q(*p) for p in G],.07,'#5f8a3c',GR)
    for i in range(4):
        p,q=G[i],G[(i+1)%4]; cbar2(m,Q(*p),Q(*q),.55,1.2,'#e9e4d8','#b0402f'); L=math.dist(p,q)
        for k in range(int(L/4)): u=(k+.5)*4/L; x,y=Q(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u); cx,cy=Q(-555,2339); d=math.hypot(cx-x,cy-y); bougain(m,x+(cx-x)/d*1.3,y+(cy-y)/d*1.3,.1,.7,9,('#e84a6a','#f0b52c','#4f8a3c','#f4f0e6'))
    for x,z,h in ((-584,2324,11),(-570,2322,12.5),(-556,2321,11.5),(-542,2320,12.5),(-528,2320,11),(-583,2356,12),(-566,2355,11),(-549,2355,12.5),(-530,2353,11.5)): palm(m,*Q(x,z),h)
    face(-555,2339,lambda m:(m.lathe(0,0,.05,[(6,0),(6,.6),(5.6,.7),(5.5,.4),(.001,.4)],'#d8cbb4',28,.1,ST),m.lathe(0,0,.4,[(5.4,0),(.001,.02)],'#6fa9b8',24,.8,WH),m.lathe(0,0,.4,[(1.2,0),(.6,.8),(.4,1.8),(2.0,2.3),(2.1,2.5),(.3,2.45),(.25,3.4),(1.1,3.8),(1.15,3.95),(.001,4.6)],'#e9ddc6',18,.1,ST),solL(m,-5.6,5.6,-5.6,5.6,1)))
    mast(m,*Q(-600,2330)); mast(m,*Q(-645,2350)); flag(m,*Q(-566,2339),21)
    for x,z,s in ((-668,2312,2.4),(-676,2322,2.6),(-684,2310,2.5),(-690,2330,2.4),(-672,2340,2.3),(-512,2322,2.4),(-508,2338,2.6),(-512,2354,2.3),(-650,2312,2.2)): T_.append([x,z,s])
    for t in (697,718,738,757): B(m,CB,t,-r-1,lambda m:wallrow(m,20,'#d9cdb8'))
    for i in range(14): x,z=-690+i*1.0,2318; tyre(m,*Q(-632+.9*(i%7)*0-0,2320+i*1.1)) if 0 else None
    for i in range(8): auto(m,*Q(-620.8,(2316+i*4.4) if i<5 else 2356+(i-5)*4.4),math.pi/2+.2)
    for i in range(9): auto(m,*Q(-640+(i%2)*.4,2314+i*2.4+(12 if i>4 else 0)),-math.pi/2)
    for i in range(11): auto(m,*Q(-572+i*4.4,2386.5),math.pi*.0+.2+.1*(i%3)); 
    for i in range(7): auto(m,*Q(-575+i*7.5,2309.5),math.pi/2+.1*(i%2))
    solW([(-601,2329),(-599,2329),(-599,2331),(-601,2331)],20)
    finish('cbf',m,extra=X_)
def stationm():   # Charbagh: dark red walls, cream courses, tall octagonal towers with ribbed domes
    global rn; rn=random.Random(5)
    setO(-616,2419); m=M(); R,C_,W_='#9c2a2a','#f3e6cf','#f7efdf'; m.push((0,0,0),math.pi)      # front looks north
    Y=-24     # front plane, z 2395
    def band(x0,x1,y,z,h=.4,d=.35,c=C_): m.box((x0+x1)/2,y-.05,z,x1-x0,d,h,c,0,PL)
    def kiosk(x,y,z,r): 
        m.cyl(x,y,z,r*1.15,r*1.15,.25,C_,8,0,PL,False)
        for k in range(8): a=(k+.5)*math.pi/4; m.cyl(x+r*.9*math.cos(a),y+r*.9*math.sin(a),z+.2,r*.13,r*.11,r*1.7,W_,5,0,PL)
        m.lathe(x,y,z+r*1.85,[(r*.95,-.1*r),(r*1.45,-.05*r),(r*1.42,.06*r),(r*1.0,.2*r)],C_,8,0,PL,0,False); dome(m,x,y,z+r*2.0,r*.85,W_,PL,.03,14,True,1.0)
    def low(x0,x1,h1=6.4,two=False,y=Y,d=22):     # arcade range: pointed cream arches in red wall, balustrade, small domes
        L=x1-x0; n=max(1,round(L/5.4)); b=L/n; H=h1+(4.6 if two else 0)
        for i in range(n):
            x=x0+(i+.5)*b; bay(m,x,0,b,h1,b*.62,h1*.76,'mughal',R,'#241a17',2.6,y,0,.35,PL,WD,None,6)
            A=[(x+p[0]*1.1,p[1]*1.03) for p in arch(b*.62,h1*.76,'mughal',6)]; [m.tube((u[0],y-.06,u[1]),(v[0],y-.06,v[1]),.17,W_,5,0,ST) for u,v in zip(A,A[1:])]
            for s in (-1,1): m.add([(x+s*(b*.36)+.3*math.cos(k*math.pi/4),y-.03,h1*.83+.3*math.sin(k*math.pi/4)) for k in range(8)],[tuple(range(8))],C_,0,ST)
            m.box(x-b/2,y-.12,0,.62,.4,H,C_ if i%2 else R,0,PL); [m.box(x-b/2,y-.16,q,.68,.44,.3,W_,0,ST) for q in (.6,2.4,4.2)]
            if two:
                bay(m,x,h1,b,4.6,b*.42,3.0,'mughal',R,'#39454a',.5,y,.7,.3,PL,WD,W_,4); m.box(x,y-.2,h1+.55,b*.6,.4,.16,W_,0,ST)
            for k in range(4): m.lathe(x-b/2+(k+.5)*b/4,y+.1,H+.55,[(.1,0),(.17,.25),(.08,.8)],W_,5,0,ST)
        m.box(x1,y-.12,0,.62,.4,H,C_,0,PL)
        for q in ([h1-.45]+([h1+4.1] if two else [])): band(x0,x1,y-.15,q,.5,.7,W_)
        band(x0,x1,y,0,.7,.5); band(x0,x1,y,H,.55,.5,R); band(x0,x1,y,H+1.35,.22,.45,W_)
        for i in range(0,n+1,3): kiosk(x0+i*b,y+.8,H+.5,1.0)
        slab(m,[(x0,y),(x1,y),(x1,y+d),(x0,y+d)],H+.4,'#cbbfa9',RF)
        for (xa,s) in ((x0,-1),(x1,1)): m.add([(xa,y,0),(xa,y+d,0),(xa,y+d,H+.5),(xa,y,H+.5)],[(0,1,2,3),(3,2,1,0)],R,0,PL)
        m.add([(x0,y+d,0),(x1,y+d,0),(x1,y+d,H+.5),(x0,y+d,H+.5)],[(3,2,1,0)],R,0,PL); solL(m,x0,x1,y-.2,y+d,H+1)
    def otower(x,y,r,H,big=True):    # octagonal shaft, open lantern, wide eave and ribbed dome
        O=[(x+r*math.cos((k+.5)*math.pi/4),y+r*math.sin((k+.5)*math.pi/4)) for k in range(8)]
        wall_=lambda z,rows:[wall(m,O[k],O[(k+1)%8],z,rows,R,PL,bw=9,trim=W_,back='#241a17') for k in range(8)]
        wall_(0,[(H*.36,.42,.72,'mughal',.4),(H*.3,.36,.7,'mughal',.8),(H*.34,.4,.7,'mughal',.8)])
        for k in range(8): m.cyl(*O[k],0,r*.09,r*.08,H,W_,6,0,PL)
        z=H; m.lathe(x,y,z,[(r*1.02,-.5),(r*1.35,.1),(r*1.38,.35),(r*1.05,.45),(r*1.05,.9)],W_,8,0,PL,0,False,math.pi/8)
        for k in range(8): a=(k+.5)*math.pi/4; m.cyl(x+r*.86*math.cos(a),y+r*.86*math.sin(a),z+.8,r*.12,r*.1,r*1.5,W_,8,0,PL); m.lathe(x+r*.86*math.cos(a),y+r*.86*math.sin(a),z+.8+r*1.4,[(r*.1,0),(r*.17,r*.1)],W_,6,0,ST)
        m.cyl(x,y,z+.8,r*.5,r*.5,r*1.5,'#5a2320',8,0,PL); q=z+.8+r*1.5
        for k in range(16): a=k*math.pi/8; m.box(x+r*1.15*math.cos(a),y+r*1.15*math.sin(a),q-.35*r,.2*r*.6,.2*r*.6,.3*r,R,0,PL)
        m.lathe(x,y,q,[(r*.95,-.12*r),(r*1.62,-.1*r),(r*1.6,.04*r),(r*1.05,.24*r),(r*1.0,.42*r)],W_,16,0,PL); dome(m,x,y,q+.4*r,r*.86,W_,PL,.05,32,True,1.02); solL(m,x-r,x+r,y-r,y+r,H*1.3)
    def block3(x,w=30):    # centre block between two towers with a deep porch
        x0,x1=x-w/2,x+w/2; low(x0,x1,8.4,True,Y-4,26); y=Y-4
        for s in (-1,1): otower(x+s*(w/2+1.2),y+2.6,3.3,17.5)
        otower(x,y+9,5.2,25); 
        m.push((x,y-5.2,0),0); PW=w*.62; n=3; b=PW/n      # porch
        for i in range(n): X=-PW/2+(i+.5)*b; bay(m,X,0,b,6.6,b*.72,5.4,'mughal',R,'#241a17',5.0,0,0,.4,PL,WD,None,7); A=[(X+p[0]*1.07,p[1]*1.02) for p in arch(b*.72,5.4,'mughal',7)]; [m.tube((u[0],-.06,u[1]),(v[0],-.06,v[1]),.2,W_,5,0,ST) for u,v in zip(A,A[1:])]
        for i in range(n+1): m.cyl(-PW/2+i*b,-.25,0,.55,.5,7.0,W_,10,0,PL); kiosk(-PW/2+i*b,.6,7.4,.95)
        for s in (-1,1): m.add([(s*PW/2,0,0),(s*PW/2,5.2,0),(s*PW/2,5.2,7),(s*PW/2,0,7)],[(0,1,2,3),(3,2,1,0)],R,0,PL)
        band(-PW/2,PW/2,-.2,6.5,.6,.8,W_); slab(m,[(-PW/2,0),(PW/2,0),(PW/2,5.4),(-PW/2,5.4)],7.3,'#cbbfa9',RF); solL(m,-PW/2,PW/2,-.3,5.4,7); m.pop()
    X1,X2=-46,52        # local x is mirrored: -x is west to the viewer's right
    block3(X1); block3(X2)
    low(X1+17.4,X2-17.4,7.0,True); low(X2+17.4,X2+92,6.6); low(-150,X1-17.4,6.6)
    otower(X2+92,Y+4,3.0,12); otower(-150,Y+4,3.0,12); 
    def name(x,s,z,w=9): m.box(x,Y+.6,z,w,.3,1.7,'#20307c',.45,WH); m.box(x,Y+.4,z+.1,w-.3,.12,1.5,'#26388f',.45,WH); dtext(m,s,x,z+.85,1.15,'#ffffff',Y+.3); [m.tube((x+q*w*.4,Y+.7,z-1.5),(x+q*w*.4,Y+.7,z+1.6),.07,'#555555',5,.2,WH) for q in (-1,1)]
    name(3,'लखनऊ',15.0,8); name(-9,'LUCKNOW',15.0,8.5); name(15,'لکھنؤ',15.0,7); name(95,'लखनऊ',9.4,8); name(-95,'LUCKNOW',9.4,8.5)
    for i in range(9): x=-140+i*34; ac(m,x,Y-.1,3.6) if abs(x-X1)>20 and abs(x-X2)>20 else None
    m.box(0,Y-9.5,0,300,6,.16,'#c9b8a2',0,PV) if 0 else None
    m.pop(); finish('station',m,extra=X_)
X_={'mat':1}
w=_o.environ.get('ONLY','')
for k,f in (('cba',cba),('cbb',cbb),('cbc',cbc),('cbd',cbd),('cbe',cbe),('cbf',cbf),('station',stationm)):
    if w in('',k): f()
print(round(CA.L,1),round(CB.L,1))
if not w: json.dump([[round(c,2) for c in t] for t in T_ if free(t[:2],1.0)],open('/home/claude/bl/cb2_trees.json','w')); print(len(T_))
