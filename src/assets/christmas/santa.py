from kit import *
import os
rng=np.random.default_rng(11);A=np.array;C=hexc
HL=A([0,2.96,.07]);Sh=A([.44,2.62,-.03]);El=A([.69,2.17,-.06]);Wr=A([.80,1.80,.07]);Hp=A([.20,1.74,0]);Kn=A([.335,1.0,.05]);An=A([.40,.22,-.05]);Ba=A([.455,.07,.22])
hd=A([.02,-1,.10]);hd/=np.linalg.norm(hd);hz=A([-.25,.10,1.]);hz-=hd*(hz@hd);hz/=np.linalg.norm(hz);hx=np.cross(hd,hz);hx*=np.sign(hx[0])
K1=Wr+hd*.215;K2=K1+hd*.085-hx*.012;Th=Wr+hd*.075+hz*.055
BN=[('pelvis',-1,A([0,1.80,0])),('spine',0,A([0,2.05,-.02])),('chest',1,A([0,2.36,-.05])),('neck',2,A([0,2.74,-.02])),('head',3,A([0,2.86,.03])),('jaw',4,HL+A([0,-.06,.0]))]
for sd,q in(('L',1),('R',-1)):
    f=lambda p:p*A([q,1,1]);n=len(BN);BN+=[('arm'+sd,2,f(Sh)),('fore'+sd,n,f(El)),('hand'+sd,n+1,f(Wr)),('finA'+sd,n+2,f(K1)),('finB'+sd,n+3,f(K2)),('thumb'+sd,n+2,f(Th))]
for sd,q in(('L',1),('R',-1)):
    f=lambda p:p*A([q,1,1]);n=len(BN);BN+=[('thigh'+sd,0,f(Hp)),('shin'+sd,n,f(Kn)),('meta'+sd,n+1,f(An)),('toe'+sd,n+2,f(Ba))]
n=len(BN);HT=[HL+A(q) for q in((0,.18,-.06),(0,.25,-.13),(0,.20,-.29),(.005,.03,-.405),(.02,-.15,-.45),(.03,-.31,-.465))]
BN+=[('beard',5,HL+A([0,-.20,.13])),('hatA',4,HT[2]),('hatB',n+1,HT[4])]
IX={b[0]:i for i,b in enumerate(BN)};SW=A([IX[b[0][:-1]+'R'] if b[0][-1]=='L' else i for i,b in enumerate(BN)]);NB=len(BN)
def only(P,b): o=np.zeros((len(P),NB));o[:,IX[b]]=1;return top4(o)
RED,FUR,LEA,SKN,GOLD=C('#4a1012'),C('#a99c8e'),C('#191615'),C('#a07a6a'),C('#a87420')
# ---------------- red cloth: velvet nap, snow in the folds, dirt, tears with frayed edges
TEAR=[((.60,2.42,.10),(.035,.12,.10),20),((-.63,2.36,.08),(.03,.10,.10),-25),((.24,2.52,.30),(.018,.10,.08),30),((-.30,2.30,.36),(.020,.09,.08),-35),((-.33,1.36,.20),(.035,.13,.10),-18),((.30,1.40,.25),(.018,.11,.09),25),((.72,2.02,-.18),(.03,.09,.09),15),((-.20,2.55,-.30),(.028,.13,.09),30),((.26,2.40,-.36),(.020,.12,.09),-25),((-.70,2.10,-.17),(.03,.08,.09),-20),((.42,1.45,-.12),(.028,.13,.10),10),((-.38,1.48,-.16),(.022,.12,.10),-15),((.44,1.2,.05),(.02,.09,.10),-15)]
def tears(P):
    d=np.full(len(P),9.)
    for c,r,a in TEAR: q=(P-A(c))@rot(0,0,a)/A(r);d=np.minimum(d,np.linalg.norm(q,axis=1))
    return d+.55*(fbm(P,(30,30,30),3,4.)-.5)*2
def folds(P): return ridge(P,(5.5,3.0,5.5),2,2.)
def cloth(P,n,base=RED):
    q=fbm(P,(150,60,150),3);b=fbm(P,4.5,4,7.);c=np.tile(base,(len(P),1))*(.50+.72*b)[:,None]*(.75+.44*q)[:,None];d=sm(.55,.8,fbm(P,9,4,11.));c=mix(c,C('#2a0d0c'),d*.6);sn=sm(.93,.995,ridge(P,(15,6,15),4,21.))*sm(.40,.58,fbm(P,6,3,3.))+.35*sm(.62,.75,fbm(P,(26,9,26),4,8.))*sm(.5,.65,fbm(P,5,3,3.));sp=sm(.70,.78,fbm(P,75,2,15.))*sm(.45,.65,fbm(P,7,2,31.));c=mix(c,C('#8f8180'),np.clip(sn*.36+sp*.35,0,.7));t=tears(P);c=mix(c,C('#8a5a50'),sm(1.32,1.05,t)*sm(.86,.98,t)*.75);c=mix(c,C('#170d0c')*(.8+.6*q)[:,None],sm(1.0,.86,t))
    return c,.86+.1*q,lambda p:.0022*fbm(p,(140,140,140),3)+.0045*sm(.85,1.05,tears(p))*(1)+.003*fbm(p,26,3)
def furp(P,n,base=FUR): q=.5*fbm(P,(130,34,130),4)+.5*sm(.55,1,ridge(P,(60,16,60),3,4.));b=fbm(P,9,3,2.);c=np.tile(base,(len(P),1))*(.30+.85*q)[:,None];c=mix(c,C('#5b4538'),sm(.5,.75,b)*.45);return c,.95+0*q,lambda p:.009*fbm(p,(120,34,120),3)
def blend(a,b,t): return mix(a[0],b[0],t),a[1]*(1-t)+b[1]*t,a[2]
# ---------------- coat with sleeves
Tsh=Shape();Tsh.ell((0,2.12,.045),(.455,.40,.385),None,.1).ell((0,2.46,-.02),(.45,.36,.325),None,.12).cone((-.36,2.60,-.04),(.36,2.60,-.04),.175,.175,.12).ell((0,2.62,-.13),(.34,.20,.20),None,.1).cone((0,2.66,-.03),(0,2.80,-.0),.20,.15,.1).cone((-.12,2.73,-.08),(-.40,2.62,-.05),.13,.15,.1).cone((.12,2.73,-.08),(.40,2.62,-.05),.13,.15,.1)
Slv=Shape()
def sl(s,q): f=lambda p:tuple(A(p)*A([q,1,1]));s.cone(f(Sh),f(El),.182,.150,.06).cone(f(El),f(Wr+A([-.01,.07,-.03])),.150,.142,.05).ell(f(El+A([.03,.0,-.05])),(.12,.12,.11),None,.06)
Slv.both(sl)
Cuf=Shape().both(lambda s,q:s.cone((q*.782,1.915,.028),(q*.798,1.815,.066),.172,.172,.03))
rt=np.random.default_rng(4);TS=[(a+rt.uniform(-.12,.12),rt.uniform(.08,.24),rt.uniform(.07,.15)) for a in np.linspace(-2.9,2.9,15)]
def hem(P):
    a=np.arctan2(P[:,0],P[:,2]);h=1.575+.022*np.sin(a*7)+.014*np.sin(a*17+1)
    for a0,d,w in TS: h=np.maximum(h,1.575+d*(1-np.abs(a-a0)/w))
    return np.where(np.abs(a)<.15,1.50+np.abs(a)*.5,h)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def skirt(P):
    y=P[:,1];R=.415+.145*np.clip((2.08-y)/.5,0,1.2)**.8+.014*np.sin(np.arctan2(P[:,0],P[:,2])*13)*np.clip((2.05-y)/.3,0,1);rho=np.sqrt(P[:,0]**2+((P[:,2]-.025)/.88)**2);return np.maximum(np.maximum(np.abs(rho-R)-.022,hem(P)-y),y-2.05)*.8
strip=lambda P:sm(.095,.075,np.abs(P[:,0]))*(P[:,2]>.05)*sm(2.75,2.68,P[:,1])
def collard(P): p=P-A([0,2.735,.015]);a=np.arctan2(p[:,0],p[:,2]);r=np.sqrt((p[:,0]/1.12)**2+p[:,2]**2);y=p[:,1]+.055*np.cos(a)-.02;return np.sqrt((r-.215)**2+(y/1.05)**2)-.088
def coatf(P):
    t=Tsh(P);y=P[:,1];pin=.022*np.exp(-((y-2.09)/.075)**2);t=t+pin;s=Slv(P);k=(folds(P)-.55);el=np.exp(-((np.linalg.norm(np.abs(P)*[1,0,0]+P*[0,1,1]-El,axis=1))/.2)**2);t=t-.020*k*sm(2.2,2.35,y)-.030*k*np.exp(-((y-2.22)/.09)**2);s=s-.024*k-.016*el*np.sin(y*85)*.7
    d=smin(t,s,.05);d=np.where(y<2.02,np.minimum(d+sm(2.02,1.94,y)*.3,skirt(P)),d);d=np.where((y<2.12)&(y>=2.02),np.minimum(d,skirt(P)),d);st=strip(P);d=d-.024*st*(y>2.16)-.022*st*(y<2.0);return smin(np.minimum(d,Cuf(P)-.012*fbm(P,16,2)),collard(P)-.014*fbm(P,14,2),.015)
def furm(P): y=P[:,1];return np.clip(np.maximum.reduce([sm(.012,-.004,Cuf(P)-.012),sm(.02,.002,collard(P)-.014),strip(P)*(1-sm(2.0,2.03,y)*sm(2.18,2.15,y)),sm(.125,.095,y-hem(P))*sm(2.0,1.9,y)*(np.abs(P[:,0])<.62)*sm(.0,.02,Cuf(P)-.02)]),0,1)
def coatp(P,n): return blend(cloth(P,n),furp(P,n),furm(P))
def seg2(L_):
    o=[]
    for b,a,c,s in L_:
        if b[-1]=='*':
            for sd,q in(('L',1),('R',-1)): o.append((IX[b[:-1]+sd],A(a)*A([q,1,1]),A(c)*A([q,1,1]),s))
        else: o.append((IX[b],a,c,s))
    return o
cs=seg2([('pelvis',(0,1.55,0),(0,1.98,0),2.6),('spine',(0,2.06,.02),(0,2.28,.0),2.5),('chest',(0,2.40,-.03),(0,2.68,-.05),2.3),('arm*',Sh+A([.05,-.05,0]),El,1.),('fore*',El,Wr,.9)])
parts=[]
v,t=mesh(coatf,(-1.02,1.44,-.56),(1.02,2.90,.60),.0135,15500);ji,jw=skin(v,cs,.06)
# skirt panels follow the thighs a little
O=np.zeros((len(v),NB));np.add.at(O,(np.arange(len(v))[:,None],ji),jw);w=.55*sm(1.98,1.6,v[:,1])*(np.abs(v[:,0])<.66)*sm(0,.03,Cuf(v)-.02);sd=sm(-.12,.12,v[:,0]);O*=(1-w)[:,None];O[:,IX['thighL']]+=w*sd;O[:,IX['thighR']]+=w*(1-sd);ji,jw=top4(O);parts.append(Part('coat',v,t,ji,jw,coatp,coatf,.8));print('coat',len(t))
# ---------------- trousers
Pt=Shape();Pt.ell((0,1.80,.0),(.36,.22,.29),None,.08)
def pl(s,q): f=lambda p:tuple(A(p)*A([q,1,1]));s.cone(f(Hp),f(Kn),.245,.196,.06).cone(f(Kn),f((.37,.80,.0)),.196,.19,.06)
Pt.both(pl);Tr=Shape().both(lambda s,q:s.cone((q*.352,.865,.028),(q*.372,.735,.0),.205,.195,.03))
def pantf(P): k=folds(P*A([1,1.6,1]))-.55;return smin(Pt(P)-.030*k-.012*np.exp(-((P[:,1]-1.0)/.13)**2)*np.sin(P[:,1]*70+3*P[:,0]),Tr(P)-.02*fbm(P,14,2),.01)
def pantp(P,n): return blend(cloth(P,n,RED*.93),furp(P,n,FUR*.94),sm(.02,.004,Tr(P)-.01))
v,t=mesh(pantf,(-.68,.62,-.34),(.68,1.98,.40),.0145,6500);ji,jw=skin(v,seg2([('pelvis',(0,1.85,0),(0,1.95,0),2.2),('thigh*',Hp,Kn,1.),('shin*',Kn,An,.95)]),.07);parts.append(Part('pants',v,t,ji,jw,pantp,pantf,.7));print('pants',len(t))
# ---------------- boot
Bt=Shape();Bt.cone((.378,.80,-.005),(.398,.30,-.045),.168,.146,.04).cone((.398,.30,-.045),(.402,.17,-.055),.146,.135,.05).cone((.405,.17,-.04),(.445,.135,.19),.135,.125,.07).ell((.457,.118,.285),(.142,.112,.155),None,.05).ell((.40,.13,-.12),(.118,.12,.10),None,.05)
La=Shape()
fl=lambda y:A([.40+.02*(.7-y),y,.0]);ys=np.linspace(.30,.72,7)
def bootf(P):
    d=Bt(P)-.010*(np.sin(P[:,1]*46+5*fbm(P,7,2))*sm(.16,.24,P[:,1])*sm(.52,.36,P[:,1]))-.010*(fbm(P,13,3)-.5)*2;y=P[:,1];x=P[:,0]-.40
    fr=(P[:,2]>.0);tg=np.abs(x-.02*(0));d=d-.010*sm(.082,.07,tg)*fr*sm(.22,.27,y)       # tongue
    cap=.007*sm(.235,.245,P[:,2]-.6*np.abs(x-.055));d=d-cap
    for i,yy in enumerate(ys):                                                           # laces, crossed
        s=.55 if i%2 else -.55;u=np.abs(y-yy-s*x*.45);d=d-.013*sm(.013,.004,u)*sm(.080,.066,np.abs(x))*fr;e=np.hypot(np.abs(x)-.082,y-yy);d=d-.010*sm(.016,.010,e)*fr
    fp=segd(P*A([1,0,1]),(.405,0,-.11),(.460,0,.285))-(.128+.028*np.clip((P[:,2]+.1)/.38,0,1));so=np.maximum(fp-.002,np.abs(y-.024)-.024);so2=np.maximum(np.maximum(fp-.001,np.abs(y-.036)-.036),P[:,2]+.045)
    return np.maximum(smin(d,np.minimum(so,so2),.012),-y)
def bootp(P,n):
    q=fbm(P,(40,40,40),4);b=fbm(P,9,4,3.);c=np.tile(LEA,(len(P),1))*(.6+.9*b)[:,None];c=mix(c,C('#5a4636'),sm(.82,.97,ridge(P,(17,17,17),3,5.))*.45);sn=sm(.50,.72,fbm(P,(16,16,10),4,9.))*sm(.05,.2,P[:,2])*sm(.0,.5,n[:,1])*sm(.02,.06,P[:,1])*sm(.42,.2,P[:,1]);c=mix(c,C('#a5a3a4'),sn*.75);so=sm(.060,.052,P[:,1]);c=mix(c,C('#1a1512')*(.7+.7*q)[:,None],so);st=(np.abs(P[:,1]-.066)<.005)*sm(.35,.65,.5+.5*np.sin(np.arctan2(P[:,0]-.43,P[:,2]-.08)*60));c=mix(c,C('#6b5236'),st*.6);x=P[:,0]-.40
    for i,yy in enumerate(ys): u=np.abs(P[:,1]-yy-(.55 if i%2 else -.55)*x*.45);c=mix(c,C('#5b4632'),sm(.012,.006,u)*sm(.080,.066,np.abs(x))*(P[:,2]>0)*.8);e=np.hypot(np.abs(x)-.082,P[:,1]-yy);c=mix(c,C('#7a6038'),sm(.014,.008,e)*(P[:,2]>0)*.8)
    return c,.48+.30*q+.2*sn,lambda p:.0022*fbm(p,70,4)+.003*sm(.8,1,ridge(p,(26,26,26),2,5.))
v,t=mesh(bootf,(.18,-.01,-.30),(.66,.84,.50),.0072,5200);O=np.zeros((len(v),NB));a=sm(.36,.20,v[:,1]);tt=sm(.16,.25,v[:,2])*a;O[:,IX['shinL']]=1-a;O[:,IX['metaL']]=a-tt;O[:,IX['toeL']]=tt;ji,jw=top4(O);parts.append(Part('bootL',v,t,ji,jw,bootp,bootf,1.15,True));print('boot',len(t))
# ---------------- hand: big, veined, old
H=Shape();H.cone(Wr-hd*.07,Wr+hd*.03,.066,.066,.03).box(Wr+hd*.125,(.030,.085,.070),np.stack([hx,hd,hz],1),.035,0,.028).cone(Wr+hd*.05+hz*.045,Wr+hd*.16+hz*.045-hx*.012,.040,.032,.04)
zo=(-.066,-.023,.021,.064);ln=(.155,.195,.205,.185);nl=[]
for i in range(4):
    kn=K1+hz*zo[i]*1.02+hd*(0 if i in(1,2) else -.012);L_=ln[i];p1=kn+hd*L_*.42+hz*zo[i]*.12-hx*.004;p2=p1+hd*L_*.32-hx*.030;p3=p2+hd*L_*.21-hx*.036;H.cone(Wr+hd*.06+hz*zo[i]*.6,kn,.034,.030,.03).ell(tuple(kn+hx*.012),(.029,.028,.028),None,.018).cone(kn,p1,.028,.0245,.008).ell(tuple(p1),(.0275,.026,.0265),None,.012).cone(p1,p2,.0245,.0225,.008).ell(tuple(p2+hx*.002),(.0245,.023,.024),None,.012).cone(p2,p3,.0225,.0195,.008);d=(p3-p2)/np.linalg.norm(p3-p2);nl.append((p3+hx*.014+d*.004,d));H.cone(Wr+hx*.040+hz*zo[i]*.35,kn+hx*.028,.007,.006,.015)
t1=Th+hz*.050+hd*.070-hx*.006;t2=t1+hd*.068+hz*.016-hx*.014;H.cone(Wr+hd*.03+hz*.02,t1,.046,.031,.03).ell(tuple(t1),(.031,.029,.030),None,.012).cone(t1,t2,.0275,.0235,.012);nl.append((t2+hx*.016,(t2-t1)/np.linalg.norm(t2-t1)))
def vein(P): return sm(.88,.985,ridge(P,(15,7,15),2,9.))*sm(.0,.035,(P-Wr)@hx)
def handf(P): return H(P)-.0035*vein(P)+.0016*(fbm(P,60,3)-.5)*2-.0010*sm(.86,.98,ridge(P,(34,20,34),2,3.))*0
def handp(P,n):
    q=fbm(P,(80,50,80),4);k=(P-Wr)@hd;c=mix(np.tile(SKN*.9,(len(P),1)),C('#7c4a42'),sm(.35,.7,fbm(P,14,3)));c=mix(c,C('#5f4a55'),vein(P)*.45);c=mix(c,C('#6c332c'),sm(.24,.42,k)*.45);sp=sm(.70,.76,fbm(P,48,2,6.));c=mix(c,C('#5a2f24'),sp*.45);c*=(.62+.62*q)[:,None];d=np.minimum.reduce([np.linalg.norm((P-a)*1.0,axis=1) for a,_ in nl]);c=mix(c,C('#8c7768'),sm(.017,.013,d)*sm(.0,.3,n@hx)*.8);return c,.60+.12*q,lambda p:.0014*fbm(p,150,3)+.0005*sm(.75,1,ridge(p,(40,150,40),2))
def hskin(P):
    k=(P-Wr)@hd;o=np.zeros((len(P),NB));a=sm(-.05,.03,k);kA=sm(.19,.24,k);kB=sm(.285,.325,k);T_=np.minimum(segd(P,Th,t1),segd(P,t1,t2+hd*.03));F_=np.minimum.reduce([segd(P,Wr+hd*.06+hz*z*.6,K1+hz*z*1.02) for z in zo]+[segd(P,K1+hz*z*1.02,K1+hd*.24+hz*z*1.14-hx*.05) for z in zo]);th=sm(.012,-.012,T_-F_)*sm(.04,.09,k);o[:,IX['foreL']]=1-a;o[:,IX['handL']]=a*(1-kA)*(1-th);o[:,IX['finAL']]=a*kA*(1-kB)*(1-th);o[:,IX['finBL']]=a*kB*(1-th);o[:,IX['thumbL']]=a*th;return top4(o)
v,t=mesh(handf,Wr+A([-.19,-.46,-.16]),Wr+A([.14,.12,.24]),.0052,3800);ji,jw=hskin(v);parts.append(Part('handL',v,t,ji,jw,handp,handf,1.5,True));print('hand',len(t))
# ---------------- face
M=Shape();M.ell((0,.075,-.035),(.140,.175,.165),None,.05).cone((0,.0,.045),(0,-.10,.055),.118,.100,.06).ell((0,-.175,.085),(.085,.060,.070),None,.05).ell((0,.075,.075),(.112,.070,.080),None,.05)
def hs(s,q):
    s.cone((q*.018,.024,.152),(q*.108,.046,.095),.0215,.022,.018);s.cone((q*.070,-.050,.120),(q*.120,-.025,.055),.032,.030,.035);s.cone((q*.100,-.06,.05),(q*.050,-.17,.10),.035,.034,.04)
    s.cone((q*.026,-.078,.170),(q*.030,-.070,.158),.015,.016,.012);s.cone((q*.032,-.070,.160),(q*.078,-.120,.130),.014,.014,.022);s.ell((q*.152,-.015,-.015),(.020,.052,.034),rot(0,q*-20,q*8),.012)
M.both(hs);M.cone((0,.018,.155),(0,-.040,.192),.018,.022,.018).ell((0,-.066,.196),(.029,.025,.028),None,.016).cone((0,-.115,.158),(0,-.118,.158),.03,.03,.03)
def hc(s,q): s.ell((q*.062,.0,.150),(.034,.0095,.040),rot(0,q*14,q*17),.008,1);s.ell((q*.013,-.090,.195),(.007,.006,.012),None,.004,1);s.ell((q*.172,-.012,-.008),(.012,.032,.018),None,.01,1)
M.both(hc)
MY=-.132
def headl(p):
    d=M(p);ax=np.abs(p[:,0]);m=np.maximum(np.abs(p[:,1]-MY-.006*(ax/.05)**2)-.0045,ax-.056);cut=np.maximum(m,.06-p[:,2]);d=np.maximum(d,-cut);d=d-.006*np.exp(-(m/.010)**2)*(p[:,2]>.08)
    fw=.0045*np.maximum(0,np.sin(p[:,1]*170+3*fbm(p,16,2)))*sm(.055,.075,p[:,1])*sm(.09,.05,ax)*(p[:,2]>.05);fr=.006*np.exp(-((ax-.014)/.005)**2)*sm(.055,.03,p[:,1])*sm(.0,.02,p[:,1])*(p[:,2]>.1);e=np.hypot(ax-.066,(p[:,1]+.004)*1.35);bag=.0045*np.maximum(0,np.sin((e-.034)*260))*sm(.03,.04,e)*sm(.078,.062,e)*(p[:,1]<.01)*(p[:,2]>.05);cr=.004*np.maximum(0,np.sin(np.arctan2(p[:,1],ax-.06)*11))*sm(.095,.11,ax)*sm(.150,.12,ax)*sm(.05,.03,np.abs(p[:,1]))*(p[:,2]>.0)
    return d+fw+fr+bag+cr+.0014*(fbm(p,48,3)-.5)*2-.0012*sm(.85,.98,ridge(p,(30,22,30),3,2.))
headf=lambda P:headl(P-HL)
def headp(P,n):
    p=P-HL;ax=np.abs(p[:,0]);q=fbm(p,(90,70,90),4);c=mix(np.tile(SKN,(len(p),1)),C('#8a5a4d'),sm(.35,.7,fbm(p,17,3)));c=mix(c,C('#85463c'),np.maximum(sm(.055,.02,np.linalg.norm(p-A([0,-.066,.2]),axis=1)),sm(.06,.02,np.linalg.norm(np.stack([ax-.085,p[:,1]+.045,p[:,2]-.12],1),axis=1)))*.5);e=np.hypot(ax-.063,p[:,1]*1.5);c=mix(c,C('#2c1815'),sm(.060,.028,e)*(p[:,2]>.05)*.8);c=mix(c,C('#4b2a22'),sm(.70,.76,fbm(p,55,2,3.))*.5);g=ridge(p,(34,30,34),3,2.);c=mix(c,C('#4c2b24'),sm(.88,.985,g)*.5);c*=(.62+.62*q)[:,None]
    cut=np.exp(-((p[:,0]-.092-.25*(p[:,1]+.02))/.0045)**2)*sm(-.075,-.055,p[:,1])*sm(.05,.03,p[:,1])*(p[:,2]>0);c=mix(c,C('#5a100d'),np.clip(cut,0,1)*.9);dr=np.exp(-((p[:,0]-.083-.004*np.sin(p[:,1]*70))/.004)**2)*sm(-.06,-.075,p[:,1])*sm(-.17,-.14,p[:,1])*(p[:,2]>0);c=mix(c,C('#5a100d'),dr*.7);sc=np.exp(-((p[:,0]+.080+.5*(p[:,1]+.045))/.0035)**2)*sm(-.075,-.06,p[:,1])*sm(-.015,-.03,p[:,1])*(p[:,2]>0);c=mix(c,C('#6b2620'),sc*.7);m=np.maximum(np.abs(p[:,1]-MY)-.006,ax-.056);c=mix(c,C('#5d2a26'),sm(.014,.003,m)*(p[:,2]>.06)*.8);c=mix(c,A([.02,.006,.006]),sm(.002,-.002,m)*(p[:,2]>.02)*sm(.16,.13,p[:,2]))
    return c,.58+.14*q,lambda P_:.0012*fbm(P_-HL,(170,130,170),4)-.0012*sm(.86,.98,ridge(P_-HL,(60,46,60),3,2.))+.0005*fbm(P_-HL,480,2)
def fskin(P):
    p=P-HL;o=np.zeros((len(P),NB));ax=np.abs(p[:,0]);w=sm(.006,-.006,p[:,1]-MY);f=sm(.05,.085,ax);w=w*(1-f)+sm(-.03,-.17,p[:,1])*f;w*=sm(-.03,.04,p[:,2]);nk=sm(.0,-.1,p[:,2])*sm(-.05,-.16,p[:,1])*.7;o[:,IX['jaw']]=w;o[:,IX['head']]=(1-w)*(1-nk);o[:,IX['neck']]=(1-w)*nk;return top4(o)
v,t=mesh(headf,HL+A([-.20,-.27,-.23]),HL+A([.20,.28,.25]),.0042,8500);ji,jw=fskin(v);parts.append(Part('head',v,t,ji,jw,headp,headf,2.2));print('head',len(t))
# teeth behind the lips
Tt=Shape()
for i in range(8):
    x=(i-3.5)*.0125;z=.137-(x/.09)**2*.05;Tt.box((x,MY+.016,z),(.0056,.012,.005),None,.001,0,.003).box((x,MY-.016,z-.006),(.0056,.011,.005),None,.001,0,.003)
tf=lambda P:Tt(P-HL);v,t=mesh(tf,HL+A([-.06,-.17,.09]),HL+A([.06,-.09,.16]),.0036,700);o=np.zeros((len(v),NB));u=v[:,1]-HL[1]>MY;o[u,IX['head']]=1;o[~u,IX['jaw']]=1;ji,jw=top4(o);parts.append(Part('teeth',v,t,ji,jw,lambda P,n:(np.tile(C('#b09a72'),(len(P),1))*(.6+.6*fbm(P,120,3))[:,None],np.full(len(P),.4),None),tf,1.2))
# ---------------- hair volume: beard, moustache, long hair behind the ears
Br=Shape();Br.cone((0,-.175,.085),(0,-.33,.165),.108,.135,.06).cone((0,-.33,.165),(0,-.53,.255),.135,.050,.06).cone((-.06,-.30,.15),(-.05,-.44,.21),.09,.06,.05).cone((.06,-.30,.15),(.05,-.44,.21),.09,.06,.05)
def bs(s,q): s.cone((q*.142,-.02,.012),(q*.112,-.13,.055),.030,.045,.04).cone((q*.112,-.13,.055),(q*.07,-.26,.12),.05,.08,.05).cone((q*.012,-.098,.182),(q*.060,-.122,.158),.016,.016,.012).cone((q*.060,-.122,.158),(q*.092,-.185,.145),.016,.010,.012);s.cone((q*.120,.03,-.07),(q*.165,-.13,-.06),.055,.065,.05).cone((q*.165,-.13,-.06),(q*.20,-.27,.0),.065,.045,.05)
Br.both(bs);Br.cone((0,.02,-.12),(0,-.25,-.15),.12,.13,.06)
def hairl(p): d=Br(p)-.012*(ridge(p,(24,7,24),2,3.)-.5);ax=np.abs(p[:,0]);mo=np.maximum(np.maximum(np.abs(p[:,1]-MY+.012)-.022,ax-.050),.10-p[:,2]);return np.maximum(d,-mo)
hairf=lambda P:hairl(P-HL)
HC=C('#a39b92')
def hairp(P,n): q=fbm(P-HL,(120,18,120),4);b=fbm(P,14,3);c=np.tile(HC,(len(P),1))*(.32+.70*q)[:,None]*(.8+.35*b)[:,None];return c,.8+0*q,lambda p:.0045*fbm(p-HL,(110,16,110),3)
def bskin(P):
    p=P-HL;o=np.zeros((len(P),NB));bk=sm(.02,-.04,p[:,2]);mu=sm(-.012,.004,p[:,1]-MY+.004+.0*p[:,2]);mus=((np.abs(p[:,0])<.1)&(p[:,2]>.125)&(p[:,1]>-.2)&(p[:,1]>MY-.02-.55*np.clip(np.abs(p[:,0])-.05,0,1))).astype(float);sd=sm(-.15,-.04,p[:,1]);dn=sm(-.24,-.44,p[:,1]);ch=sm(-.12,-.27,p[:,1]);F=1-bk;hdw=np.maximum(mus,sd*(np.abs(p[:,0])>.09));o[:,IX['head']]=F*hdw+bk*(1-ch);o[:,IX['chest']]=bk*ch;o[:,IX['jaw']]=F*(1-hdw)*(1-dn);o[:,IX['beard']]=F*(1-hdw)*dn;return top4(o)
v,t=mesh(hairf,HL+A([-.28,-.62,-.31]),HL+A([.28,.12,.34]),.0085,3800);ji,jw=bskin(v);parts.append(Part('hair',v,t,ji,jw,hairp,hairf,.8));print('hair',len(t))
# ---------------- hat
def bandd(p): a=p-A([0,.118,-.030]);y=a[:,1]-.10*a[:,2];r=np.sqrt((a[:,0]/.158)**2+(a[:,2]/.178)**2);k=.168*(r-1);return np.sqrt(k*k*1.0+(y/1.15)**2)-.050
Ht=Shape();Ht.ell((0,.140,-.045),(.168,.190,.186),None,.03).line([h-HL for h in HT[1:]],[.135,.115,.080,.054,.036],.05);pp=HT[-1]-HL+A([0,-.055,0])
pom=lambda p:np.linalg.norm(p-pp,axis=1)-.075
def hatl(p): k=folds(p*2.2)-.55;return np.minimum(smin(np.maximum(Ht(p)-.014*k,.10-p[:,1]-(p[:,2]<-.2)*9),bandd(p)-.012*fbm(p,22,2),.008),pom(p)-.010*fbm(p,30,2))
hatf=lambda P:hatl(P-HL)
hatm=lambda P:np.maximum(sm(.018,.004,bandd(P-HL)-.010),sm(.02,.004,pom(P-HL)-.008))
def hatsk(P): p=P-HL;o=np.zeros((len(P),NB));s=segd(p,HT[1]-HL,HT[2]-HL);a=sm(-.19,-.32,p[:,2]);b=sm(.10,-.12,p[:,1])*a;o[:,IX['head']]=1-a;o[:,IX['hatA']]=a-b;o[:,IX['hatB']]=b;return top4(o)
v,t=mesh(hatf,HL+A([-.26,-.50,-.60]),HL+A([.26,.42,.24]),.0075,5000);ji,jw=hatsk(v);parts.append(Part('hat',v,t,ji,jw,lambda P,n:blend(cloth(P,n),furp(P,n),hatm(P)),hatf,1.1));print('hat',len(t))
# ---------------- belt and buckle
def tor0(P): return np.minimum(Tsh(P)+.022*np.exp(-((P[:,1]-2.09)/.075)**2),9)
fz=.045+.385+.012
def bxf(P,c,r,q=.008): a=np.abs(P-A(c))-A(r)+q;return np.linalg.norm(np.maximum(a,0),axis=1)+np.minimum(a.max(1),0)-q
def buck(P): o=bxf(P,(0,2.09,fz+.012),(.118,.118,.018),.012);i=bxf(P,(0,2.09,fz+.012),(.082,.082,.06),.008);pr=segd(P,(-.10,2.092,fz+.032),(.02,2.088,fz+.036))-.011;return np.minimum(np.maximum(o,-i),pr)
def beltf(P): d=np.maximum(np.abs(tor0(P)-.026)-.017,np.abs(P[:,1]-2.09)-.080);fl=bxf(P,(0,2.09,fz-.004),(.17,.080,.020),.01);x=P[:,0];lo=np.maximum(np.maximum(np.abs(tor0(P)-.038)-.017,np.abs(P[:,1]-2.09)-.098),np.minimum(np.abs(x-.235)-.024,np.minimum(np.abs(x+.30)-.024,9)));return np.minimum.reduce([smin(d,fl,.01)-.0015*fbm(P,40,2),np.where(P[:,2]>0,lo,9),buck(P)])
def beltp(P,n):
    q=fbm(P,(50,50,50),4);b=fbm(P,11,3);g=sm(.004,.0005,buck(P));c=np.tile(LEA*.95,(len(P),1))*(.6+.85*b)[:,None];ed=sm(.062,.070,np.abs(P[:,1]-2.09));c=mix(c,C('#4b3a2c'),ed*.35+sm(.85,.98,ridge(P,(19,19,19),3))*.35);st=(np.abs(np.abs(P[:,1]-2.09)-.062)<.004)*(.5+.5*np.sin(np.arctan2(P[:,0],P[:,2])*150)>.4);c=mix(c,C('#5d4933'),st*.6);gc=mix(np.tile(GOLD,(len(P),1)),C('#4a2f10'),sm(.45,.75,fbm(P,30,4,4.))*.8)*(.75+.5*q)[:,None];return mix(c,gc,g),(.55+.25*q)*(1-g)+(.34+.3*q)*g,lambda p:.0018*fbm(p,70,3),g*.85
v,t=mesh(beltf,(-.56,1.96,-.46),(.56,2.22,.52),.0085,4600);o=np.zeros((len(v),NB));a=sm(1.98,2.2,v[:,1]);o[:,IX['pelvis']]=1-a*.6-.2;o[:,IX['spine']]=a*.6+.2;ji,jw=top4(o);parts.append(Part('belt',v,t,ji,jw,beltp,beltf,1.15));print('belt',len(t))
S_=TEX;unwrap(parts,S_);print('bake');CO,RO,NO,ME=bake(parts,S_)
G=geo(parts,SW);print('mesh',len(G['v']),len(G['t']))
eye=[]
for q in(1,-1):
    a=np.linspace(0,2*math.pi,17)[:-1];c=HL+A([q*.0625,.0,.108]);r=.030;V=[c+A([0,0,r])];T_=[]
    for th in(.45,.9,1.35):
        for f in a: V.append(c+r*A([math.sin(th)*math.cos(f),math.sin(th)*math.sin(f),math.cos(th)]))
    for i in range(16): j=(i+1)%16;T_.append((0,1+i,1+j));[T_.extend([(1+16*k+i,17+16*k+i,1+16*k+j),(1+16*k+j,17+16*k+i,17+16*k+j)]) for k in(0,1)]
    eye.append((A(V,np.float32),A(T_,np.int32),*only(V,'head')))
V=np.concatenate([e[0] for e in eye]);E_=dict(v=V,n=np.concatenate([(e[0]-(HL+A([q*.0625,0,.108])))/.030 for e,q in zip(eye,(1,-1))]).astype(np.float32),uv=np.zeros((len(V),2)),t=np.concatenate([eye[0][1],eye[1][1]+len(eye[0][0])]),ji=np.concatenate([e[2] for e in eye]),jw=np.concatenate([e[3] for e in eye]))
# ---------------- fur trims, beard, eyebrows
pt={p.name:p for p in parts};full=lambda v:(lambda P,n=None:np.full(len(P),v));FU=[]
fc=lambda P,n:mix(np.tile(C('#c9bcae'),(len(P),1)),C('#8c7867'),sm(.42,.72,fbm(P,11,3))*.75)
def out(dn): return lambda P,n:n*.42+(A([0,-1.,0])-n*(-n[:,1:2]))*dn+rng.normal(0,.16,(len(P),3))
FU.append(grow(rng,pt['coat'],5600,lambda P,n:furm(P)**2*(1+.7*sm(.08,.0,P[:,1]-hem(P))*(P[:,1]<1.95)),lambda P,n:  .082+.040*sm(.06,0,P[:,1]-hem(P))*(P[:,1]<1.95),out(.75),fc,full(.036),2,.35,.2,.1,.28,.5))
FU.append(grow(rng,pt['pants'],2100,lambda P,n:sm(.02,.004,Tr(P)-.01)**2,full(.095),out(.8),fc,full(.040),2,.3,.2,.1,.28,.5))
FU.append(grow(rng,pt['hat'],1700,lambda P,n:hatm(P)**2,full(.062),out(.45),fc,full(.030),2,.2,.2,.1,.28,.5))
def bflow(P,n):
    p=P-HL;mus=((np.abs(p[:,0])<.1)&(p[:,2]>.13)&(p[:,1]>-.19))[:,None];d=np.where(mus,np.stack([np.sign(p[:,0])*.42,np.full(len(p),-.95),np.full(len(p),.05)],1),np.stack([p[:,0]*1.2*sm(-.45,-.1,p[:,1]),np.full(len(p),-1.),np.where(p[:,2]>0,.30,-.05)],1));return d-n*(d*n).sum(1,keepdims=True)*.8+n*np.where(mus,.5,.24)
bcol=lambda P,n:mix(np.tile(C('#d8d2c9'),(len(P),1)),C('#9b9188'),sm(.40,.70,fbm(P-HL,(26,5,26),3))*.75)
FU.append(grow(rng,pt['hair'],2900,lambda P,n:np.where((P-HL)[:,1]>.02,.1,1.)*np.where(((P-HL)[:,1]>-.10)&(np.abs(P[:,0])<.09)&((P-HL)[:,2]>.1)&((P-HL)[:,1]>-.092),.0,1.)*np.where((np.abs(P[:,0])<.1)&((P-HL)[:,2]>.12)&((P-HL)[:,1]>-.2),6.,1.)*sm(-.5,.1,n[:,2]+.6*(P[:,2]<HL[2])+.3),lambda P,n:np.where((P[:,2]-HL[2]>.13)&(P[:,1]-HL[1]>-.19),np.where(P[:,1]-HL[1]<-.42,.17,.115)*0+.10,np.where((P-HL)[:,1]>-.17,.12,.25)),bflow,bcol,full(.052),4,.30,.35,.08,.3,.42))
fp=pt['head']
def ebd(P,n): p=P-HL;ax=np.abs(p[:,0]);return sm(.013,.006,np.abs(p[:,1]-.030-.020*(ax-.02)/.09))*sm(.012,.022,ax)*sm(.125,.112,ax)*(p[:,2]>.05)
FU.append(grow(rng,fp,300,ebd,full(.060),lambda P,n:np.stack([np.sign(P[:,0])*.95,np.full(len(P),.30),np.full(len(P),.0)],1)+n*.38,bcol,full(.022),2,.5,.4,.12,.3,.5))
gs=coat(FU);al,br=strands(512,4,9,54,.7,.36)
X=GLB();tc=X.tex(img(CO,q=88));tr=X.tex(img(np.stack([np.ones_like(RO),RO,ME[...,0]],-1),q=84));tn=X.tex(img(NO*.5+.5,q=88));th=X.tex(img(np.stack([br,br,br,al],-1),q=90))
X.mt=[{'name':'santa_skin','pbrMetallicRoughness':{'baseColorTexture':{'index':tc},'metallicRoughnessTexture':{'index':tr}},'normalTexture':{'index':tn}},{'name':'santa_hair','doubleSided':True,'alphaMode':'MASK','alphaCutoff':.42,'pbrMetallicRoughness':{'baseColorTexture':{'index':th},'metallicFactor':0,'roughnessFactor':.85}},{'name':'santa_eyes','emissiveFactor':[1,.86,.6],'pbrMetallicRoughness':{'baseColorFactor':[1,.9,.7,1]}}]
X.save(os.environ.get('OUT','out/santa.glb'),[('santa_body',X.prim(G,0)),('santa_hair',X.prim(gs,1)),('santa_eyes',X.prim(E_,2))],BN,{'height':3.4},'DarkSanta')
cv2.imwrite('out/s_col.png',(CO[...,::-1]*255).astype(np.uint8)[::2,::2])
