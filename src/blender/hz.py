# Hazratganj (Mahatma Gandhi Marg) from the flag mast crossing to the far end, after the street video. All names on boards are invented.
_c=open('/home/claude/bl/cb2.py').read(); exec(_c.split("# ================================================= the pieces")[0])
from dtext import _shape
def dtext(m,s,x,z,size,col='#ffffff',y=0,lay=30,eps=1.3,gl=.95):   # letters of these signs are lit after dark
    V,F=_shape(s,eps); m.add([(x+u*size,y,z+v*size) for u,v in V],F,col,gl,lay)
HZ=Line([(1590,669.5),(1560,648.2),(1511,610.2),(1468,577.5),(1364,500.5),(1256,415.9),(1246,407.5),(1181,349.7),(1156,330.2),(1077,265.2),(1011,215.5),(913,146.5)])
HH,HF=11.6,17.6; R0=HF+.5
CR,PK,BK,GD='#ffeccb','#f3b9ac','#141416','#ffd27a'
def quadw(m,P,c,gl=0,lay=0): m.add(P,[(0,1,2,3)],c,gl,lay)
def rfree(p,q=.3): return free(p,q)
def hfoot(m,t0,t1,s,skip=()):
    n=round((t1-t0)/1.6)
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n
        if any(abs((a+b)/2-g)<w for g,w in skip) or not free(HZ.W((a+b)/2,s*(HH+.4)),.1) or not free(HZ.W((a+b)/2,s*(HF-1)),.1): continue
        q=lambda t,o:P2(HZ,t,s*o); V=[(*q(a,HH),0),(*q(b,HH),0),(*q(b,HH),.17),(*q(a,HH),.17),(*q(b,HH+.35),.17),(*q(a,HH+.35),.17),(*q(b,HF+.6),.16),(*q(a,HF+.6),.16)]
        f=(lambda F:F) if s>0 else (lambda F:F[::-1])
        m.add(V,[f((3,2,1,0)),f((5,4,2,3))],'#ece8dc' if i%2 else '#1b1b1d',.05,ST); m.add(V,[f((7,6,4,5))],['#f0cdc2','#eac3b7'][i%2],.05,PV)
        for (u,v) in ((a,-1),(b,1)):
            mm=u+v*.8
            if any(abs(mm-g)<w for g,w in skip): m.add([(*q(u,HH),0),(*q(u,HF+.6),0),(*q(u,HF+.6),.16),(*q(u,HH),.17)],[(0,1,2,3),(3,2,1,0)],'#cfc6b2',0,ST)
def iron(m,t0,t1,s,o=HH+.75):   # dark green cast railing with spear heads and a lace panel
    n=round((t1-t0)/2.5); G='#16271f'
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; p,q=P2(HZ,a,s*o),P2(HZ,b,s*o); L=math.dist(p,q); m.push((*p,.16),math.atan2(q[1]-p[1],q[0]-p[0]))
        m.lathe(0,0,0,[(.085,0),(.085,.1),(.055,.16),(.055,1.06),(.09,1.1),(.05,1.2),(.075,1.27),(.001,1.38)],G,6,.35,WH)
        for z in (.12,.44,.95): m.box(L/2,0,z,L,.045,.05,G,.35,WH)
        for k in range(1,7): x=k*L/7; post(m,x,0,.46,.018,.6,G,.35,WH); m.add([(x-.045,0,1.04),(x+.045,0,1.04),(x,0,1.2)],[(0,1,2),(2,1,0)],G,.35,WH)
        for k in range(3): x=(k+.5)*L/3; m.add([(x+.2*math.cos(j*math.pi/3)*u,0,.28+.13*math.sin(j*math.pi/3)*u) for u in (1,.6) for j in range(6)],[(j,(j+1)%6,6+(j+1)%6,6+j) for j in range(6)]+[(6+j,6+(j+1)%6,(j+1)%6,j) for j in range(6)],G,.35,WH)
        solL(m,0,L,-.12,.12,1.3); m.pop()
def lant(m,x,y,z,s=1):   # four sided lantern
    m.lathe(x,y,z,[(.07*s,0),(.16*s,.06*s)],BK,4,.4,WH); m.lathe(x,y,z+.06*s,[(.15*s,0),(.27*s,.52*s)],'#ffe9b4',4,.95,WH); m.lathe(x,y,z+.58*s,[(.33*s,0),(.31*s,.05*s),(.12*s,.26*s),(.05*s,.3*s),(.07*s,.38*s),(.001,.46*s)],BK,4,.4,WH)
def mlamp(m,t):   # tall single lantern of the median with scrolls and the black and white foot
    x,y=P2(HZ,t,0); m.push((x,y,0),HZ.ang(t)); m.lathe(0,0,.3,[(.24,0),(.24,.5),(.15,.62),(.12,1.2),(.09,1.3),(.075,7.0),(.11,7.05),(.06,7.2)],'#16271f',8,.4,WH)
    for k in range(5): m.lathe(0,0,1.5+k*.3,[(.115,0),(.115,.3)],'#f0ede4' if k%2 else '#1b1b1d',8,.2,WH)
    for s in (-1,1): ptube(m,[(s*.05,0,5.9),(s*.45,0,6.15),(s*.72,0,5.98),(s*.62,0,5.76),(s*.45,0,5.85)],.03,'#16271f'); ptube(m,[(s*.05,0,5.7),(s*.3,0,5.5),(s*.36,0,5.68)],.025,'#16271f')
    lant(m,0,0,7.2,1.35); m.pop()
def dlamp(m,x,y,a):   # double lantern on the pavement
    m.push((x,y,.16),a); m.lathe(0,0,0,[(.22,0),(.22,.12),(.13,.3),(.13,.7),(.07,.85),(.055,4.0),(.09,4.05),(.03,4.7)],'#16271f',8,.4,WH)
    for s in (-1,1): ptube(m,[(0,0,3.7),(s*.35,0,3.62),(s*.55,0,3.85),(s*.55,0,4.0)],.03,'#16271f'); lant(m,s*.55,0,4.0,.95)
    m.pop()
def bench(m,x,y,a):
    m.push((x,y,.16),a)
    for k in range(4): m.box(0,-.2+k*.13,.44,1.9,.1,.04,'#17221d',.3,WD)
    for k in range(4): m.box(0,.33+k*.03,.56+k*.12,1.9,.04,.09,'#17221d',.3,WD)
    for s in (-1,1): m.box(s*.85,.05,0,.07,.6,.44,'#0f1613',.4,WH); m.box(s*.85,.36,.4,.07,.07,.6,'#0f1613',.4,WH)
    solL(m,-.95,.95,-.3,.45,.9); m.pop()
def planter(m,x,y,a,L=3.2):
    m.push((x,y,.16),a); m.box(0,0,0,L,.9,.35,'#c98f80',0,ST); hedge(m,-L/2+.2,L/2-.2,0,.3,.75,1.1); solL(m,-L/2,L/2,-.45,.45,1); m.pop()
def bin_(m,x,y): m.lathe(x,y,.16,[(.2,0),(.26,.1),(.28,.75),(.31,.78),(.2,.95),(.001,1.0)],'#1f5a3c',8,.3,WH)
# ------------------------------------------------ the colonial front
def baluster(m,x0,x1,y,z,h=.8,c=CR):
    n=max(2,round((x1-x0)/.62)); m.box((x0+x1)/2,y,z,x1-x0,.26,.1,c,0,PL); m.box((x0+x1)/2,y,z+h-.12,x1-x0,.3,.14,c,0,PL)
    for i in range(n): m.lathe(x0+(x1-x0)*(i+.5)/n,y,z+.1,[(.07,0),(.13,.2),(.07,h-.22)],c,4,0,PL)
def urn(m,x,y,z,s=1,c=CR): m.box(x,y,z,.5*s,.5*s,.5*s,c,0,PL); m.lathe(x,y,z+.5*s,[(.1*s,0),(.27*s,.38*s),(.24*s,.52*s),(.1*s,.62*s),(.001,.9*s)],c,6,0,ST)
def front(m,x,w,h,sign,gold=True,i=0,lit=True):   # shop: warm glass window, dark frame, black board with raised letters
    g=['#ffd99a','#ffe6b8','#ffcf86','#f7e3c4'][i%4]; d=.75
    m.box(x,d+.05,0,w,.1,h,g,.95 if lit else .4,WH); [m.add([(x+s*w/2,0,0),(x+s*w/2,d,0),(x+s*w/2,d,h),(x+s*w/2,0,h)],[(0,1,2,3),(3,2,1,0)],'#6e5a48',.1,WH) for s in (-1,1)]
    m.box(x,.1,0,w,.2,.35,'#2a2320',.2,ST); dw=min(1.5,w*.3)
    for s in (-1,1): m.box(x+s*dw/2,.05,0,.08,.1,h,BK,.4,WH); m.box(x+s*(w/2-.05),.05,0,.1,.12,h,BK,.4,WH)
    m.box(x,.05,2.45,w,.1,.09,BK,.4,WH)
    C=['#b3202c','#1f5fa8','#e9b92e','#2f8a5a','#f4efe2','#8d3f7a','#e8772b','#17324d']
    for s in (-1,1):       # clothes on stands behind the glass
        k=max(1,int((w/2-dw/2)/.75))
        for j in range(k):
            X=x+s*(dw/2+(j+.5)*(w/2-dw/2)/k); c=C[(i*3+j*2+(s>0))%8]; m.lathe(X,.45,1.05,[(.2,-.45),(.14,0),(.21,.45),(.05,.6)],c,5,.3,WH); m.lathe(X,.45,1.68,[(.05,0),(.1,.12),(.001,.27)],'#e8c9a6',5,.3,WH)
    if sign:
        z=h+.08; bh=1.05; m.box(x,-.14,z,w-.06,.3,bh,BK,.45,WH); m.box(x,-.3,z+.03,w-.2,.03,.04,'#c9a24a',.6,WH); m.box(x,-.3,z+bh-.07,w-.2,.03,.04,'#c9a24a',.6,WH)
        sz=min(.62,(w-.5)/(len(sign)*.6+.4)); dtext(m,sign,x,z+bh/2,sz,GD if gold else '#ffffff',-.33)
SG=['Awadh Sarees','रॉयल चिकन','Ganj Book Depot','नवाबी जूती','City Studio','शाही इत्र','Lucknow Optical','सोना ज्वैलर्स','Zari House','चिकनकारी घर','Metro Shoes Ghar','मेहफ़िल कैफ़े','Kebab & Co','नज़ाकत','The Tea Room','शेरवानी महल','Ganj Sports','कॉफ़ी हाउस','Rumi Watches','अदब टेलर्स','Heritage Toys','पान दरबार','Bombay Suitings','गंज बेकर्स','Silk Route','रेशम महल','Old Lucknow Art','अवध फ़र्निशिंग']
_g=[0]
def sg(): _g[0]+=1; return SG[(_g[0]*5)%len(SG)]
def shellb(m,w,d,H,c,roof='#cdbd9e'):
    a=w/2; V=[(-a,0,0),(-a,d,0),(-a,d,H),(-a,0,H),(a,0,0),(a,d,0),(a,d,H),(a,0,H)]; m.add(V,[(6,5,1,2)],c,0,PL)
    ny,nz=max(1,round(d/5)),max(1,round(H/4.6))
    for q in (-1,1):
        for i in range(ny):
            for k in range(nz):
                y0,y1,z0,z1=d*i/ny,d*(i+1)/ny,H*k/nz,H*(k+1)/nz; F=(lambda f:f) if q>0 else (lambda f:f[::-1])
                yc=(y0+y1)/2; wy,wz=min(.75,(y1-y0)*.25),(z1-z0); a0,a1,b0,b1=yc-wy,yc+wy,z0+wz*.3,z0+wz*.78; X=q*w/2
                W=[(X,y0,z0),(X,y1,z0),(X,y1,z1),(X,y0,z1),(X,a0,b0),(X,a1,b0),(X,a1,b1),(X,a0,b1)]; m.add(W,[F(f) for f in ((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))],c,0,PL)
                m.add([(X-q*.12,a0,b0),(X-q*.12,a1,b0),(X-q*.12,a1,b1),(X-q*.12,a0,b1)],[F((0,1,2,3))],'#4a5a60' if k else '#7a5a3c',.5,WH); m.box(X+q*.06,yc,b1+.05,.2,wy*2+.4,.16,PK,0,ST); m.box(X+q*.06,yc,b0-.14,.24,wy*2+.3,.14,PK,0,ST)
        for k in range(1,nz+1): m.box(q*w/2+q*.05,d/2,H*k/nz-.12,.2,d,.24,PK,0,ST)
    m.add(V,[(3,7,6,2)],roof,0,RF); solL(m,-a,a,0,d,H+1)
def ganj(m,w,fl=1,up='arch',c=CR,t=PK,gf=4.7,fh=4.3,d=15,ped=True,gold=True,signs=None,ns=None,bw=3.4,base=True):
    ns=ns or max(1,round(w/6)); b=w/ns; hs=gf-1.55; H=gf+fl*fh; shellb(m,w,d,H,c); 
    if base:
        for i in range(ns): front(m,-w/2+(i+.5)*b,b-.75,hs,(signs[i%len(signs)] if signs else sg()),gold if i%3 else not gold,i+_g[0])
        for i in range(ns+1):
            x=max(-w/2+.36,min(w/2-.36,-w/2+i*b)); m.box(x,-.1,0,.74,.5,gf-.35,t,0,PL); m.box(x,-.14,0,.9,.6,.5,'#deb0a4',0,ST); m.box(x,-.14,gf-.75,.9,.6,.18,c,0,ST)
        m.add([(-w/2,.0,hs+1.1),(w/2,.0,hs+1.1),(w/2,.0,gf),(-w/2,.0,gf)],[(0,1,2,3)],c,0,PL)
    m.box(0,-.18,gf-.32,w+.2,.62,.34,t,0,ST); m.box(0,-.26,gf,w+.4,.82,.16,c,0,ST); n=round(w/.95)
    for i in range(n): m.box(-w/2+(i+.5)*w/n,-.4,gf-.18,.2,.2,.17,c,0,ST)
    nb=max(2,round(w/bw)); B_=w/nb
    for f in range(fl):
        z=gf+.16+f*fh; h=fh-(.16 if f==0 else 0)
        for i in range(nb):
            x=-w/2+(i+.5)*B_; mid=ped and abs(i-(nb-1)/2)<.6
            if up=='arch':
                ow,oh,sl=B_*.66,(h-.75)*.86,.0; bay(m,x,z,B_,h,ow,oh,'round',c,'#53372c',1.5,0,sl,.15,PL,WD,None,5); baluster(m,x-ow/2,x+ow/2,.12,z,.85,c)
                A=[(x+p[0]*1.13,z+p[1]*1.03) for p in arch(ow,oh,'round',5)][1:-1]; [m.tube((u[0],-.07,u[1]),(v[0],-.07,v[1]),.11,t,3,0,ST) for u,v in zip(A,A[1:])]; m.box(x,-.12,z+oh-.12,.34,.28,.5,c,0,ST)
            elif up=='bal':
                k='seg' if (i+f)%2 else 'round'; ow,oh=B_*.46,(h-.7)*.74; bay(m,x,z,B_,h,ow,oh,k,c,'#3e5058',.35,0,.45,.6,PL,WH,t,4); m.box(x,-.03,z+.45+oh+.12,ow+.5,.34,.16,t,0,ST)
                m.box(x,-.5,z+.0,B_*.8,1.0,.14,c,0,ST); [m.box(x+s*B_*.3,-.35,z-.35,.16,.6,.35,c,0,ST) for s in (-1,1)] if f else None; rail(m,x-B_*.4,x+B_*.4,-.95,z+.14,.8,'#22302a',.3)
            else:
                ow,oh=B_*.5,(h-.9)*.72; bay(m,x,z,B_,h,ow,oh,'rect',c,'#3e5058',.3,0,.7,.6,PL,WH,t,3); m.box(x,-.18,z+.7+oh+.1,ow+.5,.5,.14,t,0,ST); m.add([(x-ow/2-.25,-.3,z+.7+oh+.24),(x+ow/2+.25,-.3,z+.7+oh+.24),(x,-.3,z+.7+oh+.62)],[(0,1,2)],t,0,ST); 
                if (i*7+f)%4==1: ac(m,x,-.05,z+.02)
        for i in range(nb+1): x=max(-w/2+.17,min(w/2-.17,-w/2+i*B_)); m.box(x,-.08,z,.36,.24,h-.35,c if up!='arch' else t,0,PL); m.box(x,-.14,z+h-.6,.52,.36,.25,c,0,ST)
        m.box(0,-.2,z+h-.3,w+.25,.6,.3,c,0,ST); m.box(0,-.12,z+h-.42,w+.1,.4,.12,t,0,ST)
    baluster(m,-w/2,w/2,.0,H,.95,c)
    for i in range(0,nb+1,max(1,nb//4)): urn(m,-w/2+i*B_ if 0<i<nb else (-w/2+.25 if i==0 else w/2-.25),0,H+.3,.95,c)
    if ped:
        q=min(w*.17,3.4); m.box(0,.05,H,q*2,.5,1.3,c,0,PL); m.add([(-q-.3,-.25,H+1.3),(q+.3,-.25,H+1.3),(0,-.25,H+2.5),(-q-.3,.5,H+1.3),(q+.3,.5,H+1.3),(0,.5,H+2.5)],[(0,1,2),(5,4,3),(1,4,5,2),(0,2,5,3),(0,3,4,1)],t,0,ST); m.lathe(0,-.24,H+.35,[(.001,0)],c,3) if 0 else disc(m,0,-.23,H+.7,.38,c,12,0)
    return H
def boards(m,x,z,w,L,h=1.1):   # stack of black boards with white lines
    for i,(s,c) in enumerate(L): m.box(x,-.3,z+i*h,w,.25,h-.08,BK,.4,WH); dtext(m,s,x,z+i*h+h*.46,min(h*.55,(w-.3)/(len(s)*.58+.3)),c,-.44)
def letters(m,s,z,sz,c='#ffffff',y=0,n=4):
    for k in range(n): dtext(m,s,0,z,sz,c if k==0 else '#b9b9b4',y+k*.09,gl=.95 if k==0 else .2)
    m.push((0,y+.3,0),0); m.push((0,0,0),math.pi); dtext(m,s,0,z,sz,'#8d8d88',0); m.pop(); m.pop()
def lettersb(m,w=46):
    H=ganj(m,w,1,'arch',CR,PK,5.0,5.2,17,False,signs=['Universal Kitab Ghar','शाही कैफ़े','Ganj Leather','City Studio','रॉयल चिकन','Silk Route','The Tea Room']); letters(m,'Hazratganj',H+3.0,3.6,y=.8)
    for x in np.linspace(-w*.22,w*.22,7): m.tube((x,1.2,H),(x,1.2,H+2.4),.06,'#777777',4,.2,WH); m.tube((x,3.0,H),(x,1.2,H+1.8),.05,'#777777',4,.2,WH)
    m.push((w/2+1.65,8.5,0),math.pi/2); ganj(m,17,1,'arch',CR,PK,5.0,5.2,1.6,False,signs=['शाही कैफ़े','Ganj Book Depot','Zari House']); letters(m,'हज़रतगंज',H+2.2,2.9,y=.8); m.pop()
def showroom(m,w=26,d=20,x0=None):   # glass corner store with lit floors, hoarding tower on the roof
    H=13.5; shellb(m,w,d,H,CR); n=5; b=w/n
    for f in range(3):
        z=f*4.3
        for i in range(n):
            x=-w/2+(i+.5)*b; m.box(x,.3,z+.2,b-.5,.1,3.6,['#ffe0a6','#ffd28a','#ffecc8'][(i+f)%3],.95,WH); [m.box(x+q*b*.24,-.02,z+.2,.07,.1,3.6,BK,.4,WH) for q in (-1,0,1)]
            for k in range(3): X=x+(k-1)*b*.25; m.lathe(X,.12,z+.95,[(.24,-.7),(.14,0),(.2,.45),(.07,.56),(.09,.7),(.08,.82),(.001,.9)],['#b3202c','#1f8a6a','#e9b92e','#8d3f7a','#1f5fa8','#e8772b'][(i*2+k+f)%6],7,.35,WH)
        m.box(0,-.15,z+3.8,w+.2,.6,.5,CR,0,ST)
    for i in range(n+1): m.box(max(-w/2+.3,min(w/2-.3,-w/2+i*b)),-.15,0,.6,.6,H,CR,0,PL)
    m.box(0,-.45,H-1.0,w*.7,.3,1.7,BK,.4,WH); dtext(m,'गंज सिल्क हाउस',0,H-.15,1.05,'#ffffff',-.63); m.box(0,-.5,3.7,w*.5,.3,.9,BK,.4,WH); dtext(m,'Sarees • Lehenga • Chikan',0,4.15,.5,GD,-.67)
    baluster(m,-w/2,w/2,.1,H,.9)
    if x0: return
    m.push((-w/2-.5,d/2,0),-math.pi/2); showroom(m,d,.4,1); m.pop()
    m.push((w*.12,3,0),0); 
    for x in (-2.6,2.6): m.tube((x,.3,H),(x,.3,H+11),.1,'#555555',5,.2,WH); m.tube((x,2.6,H),(x,.3,H+7),.07,'#555555',4,.2,WH)
    m.box(0,0,H+4,6.4,.3,7.2,BK,.4,WH); dtext(m,'अवध',0,H+9.6,1.4,'#ffffff',-.2); dtext(m,'ज्वैलर्स',0,H+8,1.1,GD,-.2); dtext(m,'since 1910',0,H+6.4,.6,'#ffffff',-.2); m.pop()
    m.push((-w*.28,2,0),0); m.box(0,0,H+1.4,6,.3,3,'#e0752a',.6,WH); dtext(m,'दिवाली मेला',0,H+3.1,.95,'#ffffff',-.2); m.pop()
def sahu(m,w=24):
    H=ganj(m,w,1,'bal',CR,PK,signs=['HD Studio','गंज प्रॉपर्टी','Sital Sports','कश्मीर कार्ट'],ped=False); boards(m,-w*.18,gfz(H),5.2,[('City Clinic','#ffffff'),('Dr. S. Verma','#ffffff'),('आँख • दाँत','#ff6a5a'),('X-Ray & Lab','#ffffff'),('Second Floor','#ffffff'),('CITY CLINIC','#ffffff')],1.15)
def gfz(H): return 5.0
def blackst(m,w=18,s='श्री वस्त्र',s2='Shree Vastra'):   # black clad shop front three floors high
    H=11; shellb(m,w,14,H,'#2a2a2c'); front(m,-w*.25,w*.46,3.4,None,True,1); front(m,w*.25,w*.46,3.4,None,True,2); m.box(0,-.1,3.5,w,.5,H-3.5,BK,.4,WH); m.box(0,-.4,3.6,w,.1,.08,'#c9a24a',.7,WH); m.box(0,-.4,H-.2,w,.1,.08,'#c9a24a',.7,WH)
    dtext(m,s,0,8.2,min(2.3,w/(len(s)*.55)),'#ffffff',-.4); dtext(m,s2,0,5.4,min(1.1,w/(len(s2)*.7)),GD,-.4)
def adlaxo(m,w=20): 
    H=ganj(m,w,1,'win',CR,PK,signs=['Rumi Shoes','Ganj Fitness','गंज स्पोर्ट्स']); 
    for x,s,c in ((-w*.33,'SPORT','#ffffff'),(0,'NEW','#7fe0ff'),(w*.33,'SALE','#ffffff')): m.box(x,-.35,5.2,w*.27,.2,3.4,BK,.4,WH); m.box(x,-.47,5.35,w*.25,.03,3.1,'#23262b' if s!='NEW' else '#1b3a4a',.6,WH); dtext(m,s,x,6.9,w*.055,c,-.5)
def clockbank(m,w=36):
    H=ganj(m,w,1,'arch',CR,PK,5.0,4.8,17,True,signs=['अवध सेंट्रल बैंक','Awadh Central Bank','अवध सेंट्रल बैंक','ATM 24 Hours','Ganj Book Depot','चिकनकारी घर'])
    X=w*.24
    for s in (-1,1): m.lathe(X+s*2.5,-.9,0,[(.72,0),(.72,.5),(.55,.7),(.5,8.6),(.7,8.9),(.75,9.3)],CR,14,0,PL); m.box(X+s*2.5,-.9,9.3,1.7,1.5,.4,CR,0,ST)
    m.box(X,-.7,9.7,7.2,1.9,.7,PK,0,ST); m.box(X,-.7,10.4,7.6,2.2,.25,CR,0,ST)
    T0=H; m.box(X,2.4,T0,4.6,4.6,8.2,CR,0,PL)
    for z in (T0+1.0,T0+5.4,T0+8.0): m.box(X,2.4,z,5.0,5.0,.3,PK,0,ST)
    for sx in (-1,1): 
        for sy in (-1,1): m.box(X+sx*2.2,2.4+sy*2.2,T0,.5,.5,8.2,PK,0,PL)
    for k in range(4):     # four dials
        m.push((X,2.4,T0+3.4),k*math.pi/2); m.lathe(0,0,0,[(.001,0)],CR,3) if 0 else disc(m,0,-2.38,0,1.25,PK,24,0); disc(m,0,-2.42,0,1.08,'#fbf6ea',24,.6)
        for j in range(12): a=j*math.pi/6; m.box(.9*math.sin(a),-2.45,.9*math.cos(a)-.07,.07,.02,.14,BK,.2,WH)
        for a,L,wd in ((-1.05,.6,.09),(.9,.88,.06)): m.add([(-wd*math.cos(a),-2.47,wd*math.sin(a)),(wd*math.cos(a),-2.47,-wd*math.sin(a)),(L*math.sin(a),-2.47,L*math.cos(a))],[(0,1,2),(2,1,0)],BK,.2,WH)
        bay(m,0,2.3,4,1.5,1.5,1.2,'round',CR,'#4a3a30',.2,-2.36,0,.1,PL,WD,PK,4); m.pop()
    m.push((X,2.4,T0+8.3),0); [(m.push((0,0,0),k*math.pi/2),rail(m,-2.5,2.5,-2.5,0,1.3,'#26302c',.4),m.box(0,-2.6,.35,4.6,.06,.75,BK,.4,WH),dtext(m,'अवध बैंक',0,.72,.5,'#ffffff',-2.66),m.pop()) for k in range(4)]; m.pop()
    solL(m,X-2.4,X+2.4,0,4.8,T0+9)
def nazakat(m,w=13):   # black scalloped front around a golden window
    H=ganj(m,w,1,'arch',CR,PK,5.4,4.4,signs=[None],ns=1); m.box(0,-.45,3.3,w-.6,.3,3.7,BK,.45,WH); N=9
    for i in range(N): a=(i+.5)/N; m.lathe(-w/2+.6+(w-1.2)*a,-.45,6.95+1.0*math.sin(a*math.pi),[(.001,0),(.75,.02)],BK,8,.4,WH) if 0 else disc(m,-w/2+.8+(w-1.6)*a,-.6,6.9+1.1*math.sin(a*math.pi),.85,BK,14,.4)
    dtext(m,'नज़ाकत',0,6.6,1.7,'#ffffff',-.68); m.box(0,-.62,3.5,w*.62,.06,1.6,'#f0b85a',.95,WH); dtext(m,'Home Furnishing',0,4.3,.62,'#3a2412',-.68)
def orient(m,w=30,d=16):   # tall office with a deep concrete grid
    c='#ece0cc'; fl=6; gf,fh=6.2,3.35; H=gf+fl*fh; shellb(m,w,d,H,c,'#c9bda6'); n=7; b=w/n
    for f in range(fl):
        z=gf+f*fh
        for i in range(n):
            x=-w/2+(i+.5)*b; bay(m,x,z,b,fh,b*.62,fh*.74,'rect',c,'#38464c',1.3,-.9,.5,.5,PL,WH,None,2); m.add([(x-b*.31,-.9,z+.5),(x+b*.31,-.9,z+.5),(x+b*.31,-1.25,z+.15),(x-b*.31,-1.25,z+.15)],[(3,2,1,0)],c,0,PL)
    for s in (-1,1): m.add([(s*w/2,-.9,gf),(s*w/2,0,gf),(s*w/2,0,H),(s*w/2,-.9,H)],[(0,1,2,3),(3,2,1,0)],c,0,PL)
    m.box(0,-.45,H,w+.4,1.4,1.1,c,0,PL); m.box(0,-1.2,gf-1.3,w*.92,.3,1.3,'#3b2a1e',.4,WH); dtext(m,'लखनऊ बीमा भवन',-w*.22,gf-.63,.9,GD,-1.38); dtext(m,'Lucknow Beema Bhawan',w*.22,gf-.63,.68,GD,-1.38)
    for i in range(4): front(m,-w/2+(i+.5)*w/4,w/4-1,3.6,None,True,i)
    for i in range(5): m.box(-w/2+i*w/4*.98+.3,-.5,0,.9,1.2,gf,c,0,PL)
    m.push((-w/2-5,3,0),0); shellb(m,10,12,14.5,c); [bay(m,-5+(i+.5)*2.5,2+f*3.1,2.5,3.1,1.2,1.7,'rect',c,'#38464c',.5,0,.8,.5,PL,WH,None,2) for i in range(4) for f in range(4)]; m.add([(-5,0,0),(5,0,0),(5,0,2),(-5,0,2)],[(0,1,2,3)],c,0,PL); m.pop()
def bakery(m,w=22):   # cream cafe with bottle green awnings and golden board
    c='#efe2c6'; H=ganj(m,w,1,'win',c,'#d8c39a',4.6,4.2,signs=[None],ns=5,ped=False); G='#0f5a48'
    for i in range(5):
        x=-w/2+(i+.5)*w/5
        for z in (4.05,8.25):
            k=7; V=[(x-1.35+2.7*j/k,-.05-1.0*math.sin(r*math.pi/8),z+.75*math.cos(r*math.pi/8)-.4) for r in range(5) for j in range(k+1)]; m.add(V,[(r*8+j,r*8+j+1,r*8+j+9,r*8+j+8)[::-1] for r in range(4) for j in range(k)],G,.2,WH)
    m.box(0,-.35,H-.3,w*.94,.3,1.25,'#15120e',.4,WH); dtext(m,'गंज बेकर्स',-w*.24,H+.33,.95,GD,-.53); dtext(m,'BAKERY • SWEETS',w*.2,H+.33,.62,GD,-.53)
    for x in (-4,1,6): m.box(x,8,H,3.4,3.4,2.6,'#8f9a98',.2,WH); m.box(x,8,H+2.6,3.6,3.6,.15,'#6d7876',.2,WH)
def goldrow(m,w=46):   # yellow row with golden lit shops
    c='#f0cf8c'; H=ganj(m,w,1,'win',c,'#e8b98a',5.2,4.6,16,True,signs=['Sherwani Mahal','सिंदूर ज्वैलर्स','SINDOOR','रेशम महल','Bombay Suitings','नवाबी जूती','Rumi Watches'],bw=4.2)
    for x,wd in ((-w*.3,7),(w*.2,8)): m.box(x,-.5,H-1.9,wd,.3,1.2,'#c4202c',.55,WH); dtext(m,'गंज सूटिंग्स',x,H-1.3,.8,'#ffffff',-.68)
    for i in range(12): m.box(-w/2+1.5+i*(w-3)/11,-.62,5.3,.14,.1,.9,GD,.95,WH)
def nhotel(m,w=48,d=18):   # art deco hotel, red letters on the roof, neon cafe below
    c='#eecf95'; t='#e3a99a'; gf,H=5.4,14; shellb(m,w,d,H,c); q=6.4
    n=8
    for i in range(n): 
        x=-w/2+(i+.5)*w/n
        if i in(4,5): continue
        front(m,x,w/n-.7,3.5,sg(),False,i)
    m.box(w*.125,-.2,3.55,w*.24,.5,2.2,'#151012',.4,WH); dtext(m,'शाही कैफ़े',w*.125,4.65,1.5,'#ffe48a',-.5); front(m,w*.06,w*.11,3.5,None,True,2); front(m,w*.19,w*.11,3.5,None,True,3)
    for i in range(16): m.box(w*.01+i*w*.235/15,-.52,5.8-.25*(i%2),.08,.1,.7,'#ffe48a',.95,WH)
    m.box(0,-.6,gf+.35,w+.4,1.6,.4,'#d9b98a',0,ST); m.add([(-w/2,0,gf-.4),(w/2,0,gf-.4),(w/2,0,H),(-w/2,0,H)],[(0,1,2,3)],c,0,PL)
    m.box(-w*.02,-.12,6.3,w*.36,.24,1.1,t,0,ST); 
    for i in range(14): X=-w*.19+i*w*.026; m.lathe(X,-.26,6.85,[(.001,0)],c,3) if 0 else m.add([(X+.34*math.cos(k*math.pi/4)*u,-.27,6.85+.3*math.sin(k*math.pi/4)*u) for u in (1,.6) for k in range(8)],[(k,(k+1)%8,8+(k+1)%8,8+k) for k in range(8)],c,0,ST)
    m.box(0,-.7,8.0,w,.9,.14,c,0,ST); rail(m,-w/2,w/2,-1.05,8.1,.6,'#8a6a52',.6)
    for x in (-w*.42,-w*.3,-w*.19,w*.19,w*.3,w*.42):
        big=abs(x)>w*.4; m.box(x,-.03,9.6,3.0 if big else 1.9,.1,1.9 if big else 1.35,'#43545c',.7,WH); m.box(x,-.12,9.4,3.3 if big else 2.2,.3,.16,t,0,ST); m.box(x,-.12,11.5 if big else 10.97,3.3 if big else 2.2,.3,.14,t,0,ST); ac(m,x,-.05,9.0) if not big else rail(m,x-1.7,x+1.7,-.9,9.4,.8,'#8a8f90',.4)
    for x in (-w*.25,w*.25):      # wavy panels
        for r in range(3): ptube(m,[(x-1.1+k*.28,-.05,10+r*.4+(.12 if k%2 else -.12)) for k in range(9)],.05,t)
    for k,(a,z) in enumerate(((q,H+.0),(q-.7,H+.9),(q-1.4,H+1.5))): m.box(0,.3-.12*k,8.6,a*2-.6*k,.8,z-8.6+.6,c,0,PL)
    for s in (-1,1): m.box(s*(q-1.6),-.3,8.7,.4,.2,H-8.0,t,0,ST); m.box(s*1.6,-.33,9.7,1.6,.1,1.4,'#43545c',.7,WH)
    m.box(0,-.35,H-1.0,q*2-1,.2,1.5,'#17402f',.45,WH); dtext(m,"NAWAB'S HOTEL",0,H-.25,.95,'#ffffff',-.47); letters(m,'NAWABS',H+3.2,2.0,'#d5311f',-.1); [m.tube((x,.4,H+1.8),(x,.4,H+3.6),.06,'#555555',4,.2,WH) for x in (-3.6,0,3.6)]
    m.box(0,.1,H,w+.3,.7,.5,t,0,ST)
def wbank(m,w=44):   # white arcaded bank set behind a hedge, porch and pediment, metro lift beside it
    m.push((0,5,0),0); c='#f4ecd6'; gf,fh=5.4,5.4; H=gf+fh; shellb(m,w,16,H,c); n=11; b=w/n
    for f in range(2):
        for i in range(n):
            x=-w/2+(i+.5)*b; z=f*gf; bay(m,x,z,b,gf,b*.64,4.3,'round',c,'#4a4036',2.2,0,0,.1,PL,WD,None,6); A=[(x+p[0]*1.14,z+p[1]*1.03) for p in arch(b*.64,4.3,'round',6)][1:-1]; [m.tube((u[0],-.06,u[1]),(v[0],-.06,v[1]),.12,'#ffffff',3,0,ST) for u,v in zip(A,A[1:])]
            if f: baluster(m,x-b*.32,x+b*.32,.1,z,.9,'#ffffff')
        for i in range(n+1): m.box(max(-w/2+.2,min(w/2-.2,-w/2+i*b)),-.1,f*gf,.42,.26,gf-.4,c,0,PL)
        m.box(0,-.25,f*gf+gf-.4,w+.3,.7,.4,'#ffffff',0,ST)
    baluster(m,-w/2,w/2,0,H,.9,c); m.box(0,-1.9,0,b*2.9,3.6,gf-.2,c,0,PL); [m.add([(X+p[0],-3.72,p[1]) for p in arch(b*.7,4.2,'round',6)],[tuple(range(15))[::-1][:len(arch(b*.7,4.2,'round',6))]],'#4a4036',.1,WD) for X in (-b*.75,b*.75)]; m.push((0,-3.5,0),0); baluster(m,-b*1.45,b*1.45,0,gf-.2,1.0,'#ffffff'); m.pop()
    m.add([(-b*1.8,-.3,H+.9),(b*1.8,-.3,H+.9),(0,-.3,H+3.4),(-b*1.8,1,H+.9),(b*1.8,1,H+.9),(0,1,H+3.4)],[(0,1,2),(5,4,3),(1,4,5,2),(0,2,5,3)],c,0,ST); m.box(0,-.5,H+.55,b*3.4,.25,1.2,'#1c4a3a',.4,WH); dtext(m,'लखनऊ जनता बैंक',0,H+1.15,.85,'#ffffff',-.66); solL(m,-b*1.45,b*1.45,-3.7,0,6); m.pop()
    for s in (-1,1): hedge(m,s*w/2 if s<0 else 5.5,-5.5 if s<0 else w/2,.7,.0,1.7,1.0); solL(m,-w/2 if s<0 else 5.5,-5.5 if s<0 else w/2,.2,1.2,1.7)
    for x in (-w*.3,-w*.16,w*.3): palm(m,x,2.4,5.2,.8)
def metro(m,w=26):   # glass pavilion over the stairs, brick lift block, hedge pots
    m.push((0,9.5,0),0); ganj(m,w+6,1,'win',d=8,ped=False); m.pop()
    d=6; m.box(0,d/2,0,w,d,.35,'#cfc8ba',0,ST)
    for i in range(9):
        x=-w/2+.2+i*(w-.4)/8
        for y in (.3,d-.3): m.box(x,y,.3,.14,.14,3.5,'#5d6a66',.4,WH)
        m.tube((x,-.9,3.6),(x,d+.6,4.6),.08,'#5d6a66',5,.4,WH)
    for i in range(8): x=-w/2+.2+(i+.5)*(w-.4)/8; [m.box(x,y,.9,(w-.4)/8-.2,.05,2.5,'#9fc0bd',.95,WH) for y in (.3,d-.3)]; m.box(x,.3,.35,(w-.4)/8-.1,.12,.5,'#8a9490',.3,WH)
    m.add([(-w/2-.5,-1.1,3.72),(w/2+.5,-1.1,3.72),(w/2+.5,d+.8,4.75),(-w/2-.5,d+.8,4.75)],[(0,1,2,3),(3,2,1,0)],'#7d8a86',.5,WH); 
    for i in range(30): y=-1.1+i*(d+1.9)/29; m.box(0,y,3.78+(y+1.1)*.13,w+1.0,.09,.05,'#5d6a66',.4,WH)
    m.box(-w*.25,-1.2,3.0,8.4,.16,.85,'#15171a',.5,WH); dtext(m,'हज़रतगंज मेट्रो',-w*.25-.4,3.43,.6,'#ffffff',-1.3); disc(m,-w*.25-3.6,-1.32,3.43,.3,'#d8342c'); disc(m,-w*.25-3.6,-1.34,3.43,.16,'#ffffff'); m.box(w*.25,-1.2,3.0,6,.16,.85,'#15171a',.5,WH); dtext(m,'Gate 1  Hazratganj',w*.25,3.43,.5,'#ffffff',-1.3)
    m.box(w/2+2.4,2.4,0,3.4,3.6,5.0,'#a4492f',0,BR); m.box(w/2+2.4,.55,.2,1.5,.1,2.3,'#b9c0c0',.8,WH); m.box(w/2+2.4,2.4,5.0,3.7,3.9,.25,'#d9d2c4',0,ST); m.box(w/2+2.4,.5,3.2,2.6,.12,.8,'#15171a',.5,WH); dtext(m,'लिफ़्ट  Lift',w/2+2.4,3.6,.45,GD,.42)
    hedge(m,-w/2,w/2,-.7,.2,.8,.9); 
    for x in (-w/2+1,-w*.1,w*.2,w/2-1): m.lathe(x,-1.35,.16,[(.22,0),(.34,.5),(.38,.55)],'#f0ede4',9,.1,ST); [m.add([(x,-1.35,.6),(x+.8*math.cos(a),-1.35+.8*math.sin(a),1.4+.3*(j%2)),(x+.8*math.cos(a+.4),-1.35+.8*math.sin(a+.4),1.3)],[(0,1,2),(2,1,0)],['#4f8a3c','#7a9a3a'][j%2],.05,GR) for j,a in enumerate(np.arange(0,6.2,.7))]
    solL(m,-w/2,w/2,-1,d,4); solL(m,w/2+.7,w/2+4.1,.6,4.2,5)
def goldgate(m,w=11):   # golden cusped arch with a lace face, over the lane into the bazaar
    G='#e0a63c'; ow,oh=w-3.6,7.2; H=10.6
    N=9; P=[(-ow/2,0)]+[(-ow/2,2.4)]; 
    for i in range(N):
        a0=math.pi-math.pi*i/N; a1=math.pi-math.pi*(i+1)/N; f=lambda a:(ow/2*math.cos(a),3.6+(oh-3.6)*math.sin(a)); p,q=f(a0),f(a1); mx,mz=(p[0]+q[0])/2,(p[1]+q[1])/2; r=math.dist(p,q)/2; an=math.atan2(q[1]-p[1],q[0]-p[0])
        for k in range(5): th=math.pi-math.pi*k/4; P.append((mx+r*math.cos(an+th),mz+r*math.sin(an+th)))
    P+=[(ow/2,2.4),(ow/2,0)]; K=len(P); top=[(max(-w/2,min(w/2,x*w/ow*1.02)),H if abs(x)<ow/2-.01 else 0) for x,z in P]; top[0]=(-w/2,0); top[-1]=(w/2,0); top[1]=(-w/2,H*.5); top[-2]=(w/2,H*.5)
    for y,f in ((-.6,1),(.6,-1)): V=[(x,y,z) for x,z in P]+[(x,y,z) for x,z in top]; m.add(V,[(k,k+1,K+k+1,K+k)[::-f] for k in range(K-1)],G,.45,PL); 
    m.add([(x,y,z) for y in (-.6,.6) for x,z in P],[(k,K+k,K+k+1,k+1) for k in range(K-1)]+[(k+1,K+k+1,K+k,k) for k in range(K-1)],'#2a2116',.2,WH)
    [m.tube((a[0],-.66,a[1]),(b[0],-.66,b[1]),.09,'#2a2116',4,.3,WH) for a,b in zip(P[1:-1],P[2:-1])]
    for s in (-1,1):
        m.box(s*w/2,0,0,.5,1.5,H,G,.4,PL); solL(m,s*(w/2-.9)-.95,s*(w/2-.9)+.95,-.7,.7,H)
        for r in range(11):
            for k in range(2): disc(m,s*(w/2-.55-k*.7),-.63,.8+r*.75,.24,'#8a5a1c',4,.2); 
        lant(m,s*(w/2-.3),-1.0,5.2,1.1)
    for i in range(12):
        x=-w/2+.9+i*(w-1.8)/11; disc(m,x,-.63,H-1.0,.27,'#8a5a1c',4,.2); disc(m,x+.35,-.63,H-1.5,.22,'#8a5a1c',4,.2) if abs(x)>2.4 else None
    m.box(0,0,H,w+.8,1.6,.35,'#c98a2a',.4,ST); m.box(0,-.1,H+.35,w*.72,.4,1.3,BK,.4,WH); dtext(m,'जनपथ बाज़ार',0,H+1.0,.95,GD,-.34); [m.lathe(s*w/2,0,H+.35,[(.5,0),(.6,.3),(.3,.9),(.1,1.2),(.001,1.7)],G,10,.4,WH) for s in (-1,1)]
def parkbld(m,w=44):   # yellow multi level parking behind a lawn with a statue
    c,t='#f3cf74','#e39a86'; m.push((0,30,0),0); H=15; shellb(m,w,16,H,c)
    for f in range(4):
        z=f*3.6
        for i in range(9): x=-w/2+(i+.5)*w/9; bay(m,x,z,w/9,3.6,w/9*.84,1.9,'rect',c,'#2a2520',2.0,0,1.15,.05,PL,WD,None,2)
    for s in (-1,1): 
        for q in (0,1): m.lathe(s*(3.2+q*3.4),-1.2,0,[(.7,0),(.7,.4),(.52,.6),(.48,10.6),(.7,11)],'#f7eee0',12,0,PL)
    m.box(0,-1.0,11,17,2.4,1.0,c,0,ST); m.box(0,-2.3,11.2,15,.2,1.1,'#1f7a5a',.4,WH); dtext(m,'मल्टी लेवल पार्किंग हज़रतगंज',0,11.75,.75,'#ffffff',-2.42); baluster(m,-w/2,w/2,-.1,H,1.0,c); m.box(0,0,H,9,1,2.2,c,0,PL); m.box(0,0,H+2.2,9.8,1.4,.4,t,0,ST); m.pop()
    slab(m,[(-9,.6),(9,.6),(9,27),(-9,27)],.1,'#5f8a3c',GR)
    for s in (-1,1):       # ornamental yellow parapets along the drive
        for i in range(9): y=1+i*2.9; m.box(s*9.4,y+1.4,0,.3,2.6,.45,c,0,PL); m.box(s*9.4,y+1.4,1.1,.3,2.6,.14,c,0,PL); m.box(s*9.4,y,0,.5,.5,1.5,c,0,PL); [m.box(s*9.4,y+.7+k*.7,.45,.08,.1,.65,BK,.3,WH) for k in range(3)]
        solL(m,s*9.4-.25,s*9.4+.25,.8,27,1.4)
    m.push((0,15,0),0); R='#a83a2a'
    for k in range(4): m.box(0,0,k*.25,7-k*1.1,5.6-k*1.0,.26,R,0,ST)
    m.box(0,0,1.0,2.2,2.0,2.5,R,.1,ST); m.box(0,-1.02,1.6,1.5,.06,1.2,'#26201c',.5,WH); m.box(0,0,3.5,2.5,2.3,.2,'#8c2c20',.1,ST); B='#3b3a38'
    m.lathe(0,0,3.7,[(.55,0),(.5,.6),(.42,1.5),(.5,2.1),(.62,2.6),(.5,2.95),(.18,3.1),(.16,3.2)],B,12,.4,WH); m.lathe(0,0,6.85,[(.14,0),(.24,.15),(.25,.35),(.15,.55),(.001,.62)],B,10,.4,WH); [m.tube((s*.55,0,6.4),(s*.72,-.05,5.2),.15,B,6,.4,WH) for s in (-1,1)]; solL(m,-3.4,3.4,-2.8,2.8,6); m.pop()
    for s in (-1,1): palm(m,s*7,4,11); palm(m,s*7,22,10)
    m.box(-11.5,1.0,0,.1,.1,2.6,'#555555',.2,WH); m.box(-11.5,.9,1.6,1.6,.1,1.1,'#1f7a4a',.4,WH); dtext(m,'प्रवेश ENTRY',-11.5,2.15,.26,'#ffffff',.82)
def psign(m,x,y,a):   # green parking sign across the pavement
    m.push((x,y,0),a); m.lathe(0,0,0,[(.16,0),(.1,.4),(.09,7.2)],'#16271f',8,.3,WH); m.tube((0,0,6.6),(4.6,0,6.6),.08,'#16271f',5,.3,WH)
    for s in (0,math.pi):
        m.push((2.7 ,0,0),s); m.box(0,-.08,5.5,6.6,.12,1.9,'#1b6b45',.45,WH); m.box(0,-.15,5.58,6.4,.02,.05,'#ffffff',.4,WH); m.box(0,-.15,7.27,6.4,.02,.05,'#ffffff',.4,WH); dtext(m,'MULTI LEVEL PARKING',-.6,6.85,.42,'#ffffff',-.17); dtext(m,'मल्टी लेवल पार्किंग',-.6,6.1,.5,'#ffffff',-.17); m.add([(2.1,-.17,6.35),(2.6,-.17,6.35),(2.6,-.17,6.15),(3.05,-.17,6.45),(2.6,-.17,6.75),(2.6,-.17,6.55),(2.1,-.17,6.55)],[(0,1,5,6),(2,3,4)],'#ffffff',.4,WH); m.pop()
    m.pop()
def icecream(m,w=12):
    H=ganj(m,w,1,'win',CR,PK,signs=['Trophy House','गंज आइसक्रीम'],ns=2); m.box(w*.24,-1.0,3.0,w*.5,.25,1.4,'#241a16',.4,WH); dtext(m,'ICE CREAM',w*.24,3.95,.62,'#ffffff',-1.15); dtext(m,'कुल्फ़ी • शेक • फ़ालूदा',w*.24,3.35,.34,GD,-1.15)
    for i in range(12): m.box(w*.01+i*w*.042,-1.12,2.6-.12*(i%2),.05,.05,.35,'#fff0c0',.95,WH)
def high(m,w=26):   # eight storey block with hooded round windows
    c='#ecdcb8'; fl=7; gf,fh=5,3.3; H=gf+fl*fh; shellb(m,w,15,H,c); n=8; b=w/n
    for i in range(4): front(m,-w/2+(i+.5)*w/4,w/4-.7,3.5,sg(),False,i)
    m.add([(-w/2,0,4.5),(w/2,0,4.5),(w/2,0,gf),(-w/2,0,gf)],[(0,1,2,3)],c,0,PL)
    for f in range(fl):
        for i in range(n): x=-w/2+(i+.5)*b; z=gf+f*fh; bay(m,x,z,b,fh,b*.42,1.7,'round' if i%2 else 'rect',c,'#3e4a50',.3,0,.8,.5,PL,WH,None,4); m.box(x,-.45,z+.35,b*.72,.9,.45,'#f7ecd0',0,PL) if i%2 else ac(m,x,-.05,z+.1) if (i+f)%3==0 else None
    for i in range(0,n+1,2): m.box(max(-w/2+.2,min(w/2-.2,-w/2+i*b)),-.4,gf,.4,.9,H-gf+1,'#f7ecd0',0,PL)
    m.box(0,-.2,H,w+.4,1.2,1.2,'#f7ecd0',0,PL)
def ashram(m,w=30):   # pink arches with a stone tablet over the door
    H=ganj(m,w,1,'arch','#f0d6c4','#d98f98',5.4,4.6,16,True,signs=['श्री गांधी खादी भवन','खादी • सिल्क','हस्तशिल्प','चिकन कुर्ती','Khadi Bhawan'])
def parkwall(m,w=60):   # leafy railing of a public garden
    n=round(w/3); b=w/n
    for i in range(n):
        x=-w/2+(i+.5)*b; m.box(x,.3,0,b,.4,.6,'#c98f80',0,ST); m.box(x-b/2,.3,0,.4,.5,2.2,'#d9a08f',0,PL); m.lathe(x-b/2,.3,2.2,[(.24,0),(.28,.1),(.001,.4)],'#d9a08f',6,0,ST)
        for k in range(1,8): post(m,x-b/2+k*b/8,.3,.6,.022,1.3,'#16271f',.3,WH)
        m.box(x,.3,1.7,b,.05,.05,'#16271f',.3,WH); hedge(m,x-b/2+.2,x+b/2-.2,1.2,0,1.9,1.3) 
    solL(m,-w/2,w/2,0,.6,2.2)
def waterb(m):
    m.box(0,.6,0,2.0,1.1,2.7,'#f0dc2a',.3,WH); m.box(0,.02,2.0,1.9,.06,.65,'#1f7a3d',.4,WH); dtext(m,'ठंडा पानी',0,2.32,.42,'#ffffff',-.03); m.box(0,-.05,.9,1.6,.3,.08,'#b9c0c0',.7,WH); [m.box(q,-.1,1.15,.06,.16,.08,'#d8d8d8',.8,WH) for q in (-.4,0,.4)]; dtext(m,'पियो और पिलाओ',0,1.7,.24,'#a8261e',.02); solL(m,-1,1,0,1.2,2.7)
def kiosk6(m):   # picture kiosk, dark frame and a small roof
    for k in range(6): a=k*math.pi/3; m.box(1.3*math.cos(a),1.3*math.sin(a),0,.14,.14,3,'#16271f',.3,WH); m.push((0,0,0),a+math.pi/6+math.pi/2); m.box(0,-1.12,.9,1.2,.06,1.8,['#e08a3a','#2f7fa8','#c4405a'][k%3],.5,WH); m.box(0,-1.17,1.2,.8,.03,.7,'#f6e3b0',.5,WH); A=[(p[0],-1.2,1.2+p[1]) for p in arch(.5,.62,'mughal',4)]; m.add(A,[tuple(range(len(A)))[::-1]],'#7a2f1f',.4,WH); m.pop()
    m.lathe(0,0,3.0,[(1.9,0),(1.8,.12),(.6,.75),(.2,.95),(.001,1.4)],'#26352e',6,.3,WH); solL(m,-1.2,1.2,-1.2,1.2,3)
def balloons(m,x,y):   # balloon seller's bunch: hearts, faces and small aeroplanes
    m.tube((x,y,0),(x,y,2.4),.03,'#7a5a36',4,0,WD); C=['#e8405a','#f4a0b8','#f0d23a','#2fa88a','#4f8fe0','#f4f0e6']
    for i in range(13):
        a=i*2.4; r=.35+.75*(i%4)/3; px,py,pz=x+r*math.cos(a),y+r*math.sin(a),3.1+.28*i%2.3; m.tube((x,y,2.0),(px,py,pz-.3),.008,'#dddddd',3,.2,WH); c=C[i%6]
        if i%4==3:
            m.push((px,py,pz+.5),a); m.push((0,0,0),0); V=[]; 
            for j,(u,q) in enumerate(((-.9,.03),(-.6,.17),(.3,.2),(.75,.12),(.95,.02))): V+=[(u,q*math.cos(k*math.pi/3),q*math.sin(k*math.pi/3)) for k in range(6)]
            m.add(V,[(j*6+k,j*6+(k+1)%6,j*6+6+(k+1)%6,j*6+6+k)[::-1] for j in range(4) for k in range(6)],'#f4f2ee',.4,WH); m.add([(.15,-.8,0),(.3,-.8,0),(.35,0,.02),(.3,.8,0),(.15,.8,0),(-.1,0,.02)],[(0,1,2,5),(5,2,3,4),(5,2,1,0),(4,3,2,5)],'#d8342c',.4,WH); m.add([(-.9,0,.05),(-.6,0,.1),(-.95,0,.5)],[(0,1,2),(2,1,0)],'#1f7a4a',.4,WH); m.pop(); m.pop()
        else: m.lathe(px,py,pz-.3,[(.001,0),(.16,.12),(.27,.35),(.22,.56),(.001,.68)],c,9,.6,WH)
def cart_ice(m):
    m.box(0,0,.45,1.6,.9,.9,'#d8262c',.4,WH); m.box(0,-.47,.6,1.3,.03,.5,'#f6f2ea',.4,WH); dtext(m,'कुल्फ़ी',0,.85,.32,'#d8262c',-.5); [disc(m,s*.55,-.5,.32,.3,'#222222',12,.2) for s in (-1,1)]; m.tube((0,0,1.3),(0,0,2.5),.03,'#dddddd',4,.4,WH)
    for k in range(8): a=k*math.pi/4; m.add([(0,0,2.75),(1.25*math.cos(a),1.25*math.sin(a),2.35),(1.25*math.cos(a+math.pi/4),1.25*math.sin(a+math.pi/4),2.35)],[(0,1,2),(2,1,0)],'#d8262c' if k%2 else '#f6f2ea',.2,WH)
    solL(m,-.8,.8,-.5,.5,1.5)
# ================================================= along the road
MG=((430,13),(287,6),(96,6),(526,8),(558,6),(738,10))
X_={'mat':1}
def base(m,t0,t1):
    road(m,HZ,t0,t1,HH,.02,(-6.4,6.4))
    for s in (-1,1): hfoot(m,t0,t1,s,())
    for a,b in runs(t0,t1,MG):
        median(m,HZ,a,b,hoop=False)
        for t in np.arange(a+3,b-2,4.2):
            x,y=P2(HZ,t,0); m.lathe(x,y,.5,[(.13,0),(.06,.06),(.05,.8)],'#ee6a2a',7,.4,WH); m.lathe(x,y,.9,[(.056,0),(.056,.1)],'#f6f2ea',7,.6,WH); m.lathe(x,y,1.1,[(.056,0),(.056,.1)],'#f6f2ea',7,.6,WH)
    for t in range(int(t0//24)*24+12,int(t1),24):
        if t>=t0 and not any(abs(t-g)<w for g,w in MG): mlamp(m,t)
    for s in (-1,1):
        ok=lambda t:free(HZ.W(t,s*(HH+.4)),.6) and free(HZ.W(t,s*(HF-1)),.6)
        i=0; t=t0+2
        while t<t1-13:       # railing with openings
            if all(ok(t+k*3) for k in range(5)) and not any(q*s>0 and t<h and t+11.5>g for q,g,h in ((1,236,248),(-1,559,573),(1,291,295))): iron(m,t,t+11.5,s)
            t+=15.2
        for i,t in enumerate(np.arange(t0+7,t1-3,15.2)):
            if not ok(t): continue
            x,y=P2(HZ,t+7.4,s*(HH+1.1)); a=HZ.ang(t)
            if i%2==0 and ok(t+7.4): dlamp(m,x,y,a)
            elif ok(t+7.4): bin_(m,x,y)
            x,y=P2(HZ,t,s*(HH+1.9))
            if i%3==0: bench(m,x,y,a+(0 if s<0 else math.pi)) 
            elif i%3==1: planter(m,x,y,a)
def row(m,LST,s,t):   # buildings one after another along a side; numbers are gaps
    for e in LST:
        if isinstance(e,(int,float)): t+=e; continue
        if isinstance(e,str): t=float(e[1:]); continue
        w,fn=e; place(m,HZ,t+w/2,s*R0,fn); t+=w+.3
    return round(t,1)
E_=lambda w,*a,**k:(w,lambda m:ganj(m,w,*a,**k))
def hza():
    setO(1530,630); m=M(); base(m,14,212)
    # the crossing: round island with the very tall mast, corner board
    x,y=L2(1612.5,697.8); m.lathe(x,y,0,[(2.7,0),(2.7,.4),(2.4,.45),(2.3,.3)],'#ece8dc',28,0,ST); m.lathe(x,y,.3,[(2.3,0),(.001,.02)],'#c98f80',28,0,PV); bougain(m,x,y,.3,1.6,46); m.lathe(x,y,.3,[(.7,0),(.7,1.2),(.42,1.4),(.36,14),(.2,42)],'#cfd3d3',14,.4,WH)
    for r,c in enumerate(('#ef8a2c','#f6f4ee','#2f8a45')):
        V=[(x+.2+u*1.5,y+.7*math.sin(u*.8),42-(r+q)*2.4-.25*math.sin(u*.7)) for u in range(8) for q in (0,1)]; F=[(2*u,2*u+1,2*u+3,2*u+2) for u in range(7)]; m.add(V,F+[f[::-1] for f in F],c,.2,WH)
    solW([(1611,696.3),(1614,696.3),(1614,699.3),(1611,699.3)],40)
    for s in (-1,1):
        for t in range(-8,14,3):
            for o in range(12,42,3):
                Q=[HZ.W(t+i*3,s*(o+j*3)) for i,j in ((0,0),(1,0),(1,1),(0,1))]
                if all(free(q,.6) for q in Q): slab(m,[L2(*q) for q in Q],.15,['#f0cdc2','#eac3b7'][(t+o)%2],PV)
    for t,o in ((9,24),(9,31),(8,-25),(8,-33)):
        if free(HZ.W(t,o),2.5): x,y=P2(HZ,t,o); planter(m,x,y,HZ.ang(t)+math.pi/2)
    a=row(m,[(46,lettersb),2,E_(24,1,'bal'),(20,ashram2),(18,lambda m:ganj(m,18,2,'win')),12,(26,high),E_(22,1,'arch'),(20,adlaxo),(12,icecream)],1,14)
    b=row(m,[(26,showroom),1,(24,sahu),(18,blackst),'@99.5',(20,adlaxo),E_(20,2,'bal'),E_(24,1,'arch'),(16,lambda m:blackst(m,16,'मेहफ़िल','Mehfil Collection')),E_(19,1,'win')],-1,14); print('ends',a,b)
    x,y=P2(HZ,60,HH+1.2); psign(m,x,y,HZ.ang(60)-math.pi/2)
    for t,o in ((16,-HH-1.5),(20,HH+1.5)): X,Z=HZ.W(t,o); signal(m,*L2(X,Z),HZ.ang(t)+(math.pi/2 if o>0 else -math.pi/2),4.8,red=o<0)
    for t,s in ((40,1),(120,-1),(180,1)): x,y=P2(HZ,t,s*(HF-1.6)); balloons(m,x,y)
    finish('hza',m,extra=X_)
def ashram2(m): ganj(m,20,1,'arch','#f0d6c4','#d98f98')
def hzb():
    setO(1365,500); m=M(); base(m,212,418)
    a=row(m,[(44,parkbld),(12,lambda m:ganj(m,12,1,'bal')),'@292',(44,wbank),E_(18,1,'bal'),(48,nhotel),E_(16,1,'arch')],1,220)
    b=row(m,[E_(24,1,'bal'),(36,clockbank),(13,nazakat),E_(20,1,'arch'),4,(22,bakery),10.5,(30,orient),(18,lambda m:blackst(m,18,'रंगरेज़','Rangrez Studio')),E_(20,1,'arch'),E_(24,2,'win')],-1,202); print('ends',a,b)
    x,y=P2(HZ,268,HH+1.2); psign(m,x,y,HZ.ang(268)-math.pi/2)
    x,y=P2(HZ,262,HF-2.4); m.push((x,y,.16),HZ.ang(262)); kiosk6(m); m.pop(); at(m,HZ,300,-(HF-2.2),cart_ice,math.pi/2)
    for t,s in ((240,-1),(350,1),(395,-1)): x,y=P2(HZ,t,s*(HF-1.6)); balloons(m,x,y)
    finish('hzb',m,extra=X_)
def hzc():
    setO(1190,360); m=M(); base(m,418,622)
    a=row(m,['@440',(56,lambda m:parkwall(m,56)),(55,lambda m:parkwall(m,55)),'@563',(20,ashram2),E_(24,1,'bal'),E_(22,2,'win'),E_(24,1,'arch')],1,418)
    b=row(m,[(30,metro),5,(46,goldrow),E_(11,1,'arch'),'@530',(30,ashram),(11,goldgate),E_(24,1,'arch'),E_(18,2,'win'),E_(22,1,'bal')],-1,428); print('ends',a,b)
    at(m,HZ,470,HF-.8,waterb,math.pi*1.5); x,y=P2(HZ,500,HF-2.4); m.push((x,y,.16),HZ.ang(500)); kiosk6(m); m.pop()
    for i in range(9): x,y=P2(HZ,458+i*7,R0+5+3*(i%2)); palm(m,x,y,10+i%3)
    for t,o in ((419,-HH-1.5),(449,HH+1.5)): X,Z=HZ.W(t,o); signal(m,*L2(X,Z),HZ.ang(t)+(math.pi/2 if o>0 else -math.pi/2),4.8,red=o<0)
    for t,s in ((530,-1),(600,1)): x,y=P2(HZ,t,s*(HF-1.6)); balloons(m,x,y)
    finish('hzc',m,extra=X_)
def hzd():
    setO(1020,220); m=M(); base(m,622,846)
    a=row(m,[E_(26,1,'arch'),(24,high),E_(20,1,'bal'),E_(24,1,'arch','#f0d6c4','#d98f98'),(40,lambda m:parkwall(m,40)),E_(22,2,'win'),E_(24,1,'arch')],1,662)
    b=row(m,[E_(24,1,'arch'),(18,lambda m:blackst(m,18,'शान ए अवध','Shaan e Awadh')),E_(24,1,'bal'),E_(24,1,'arch','#f0cf8c','#e8b98a'),'@749',E_(24,1,'arch'),E_(20,2,'win'),(24,lambda m:parkwall(m,24)),E_(24,1,'bal')],-1,638); print('ends',a,b)
    finish('hzd',m,extra=X_)
def runs(t0,t1,gaps):
    c=t0; R=[]
    for g,w in sorted(gaps):
        if g+w<t0 or g-w>t1: continue
        if g-w>c+3: R.append((c,g-w))
        c=max(c,g+w)
    if t1>c+3: R.append((c,t1))
    return R
w=_o.environ.get('ONLY','')
for k,f in (('hza',hza),('hzb',hzb),('hzc',hzc),('hzd',hzd)):
    if w in('',k): f()
print(round(HZ.L,1),[round(t) for t in HZ.S])
