"""The Winter Colossus: last boss of Attack on Christmas. A giant beast man with ram horns, a burning ring behind the head, fur mantle,
torn red cloak, bells on a chain, hooves. Same bone names as Krampus and Santa, so their rig moves him.
    python3 src/assets/christmas/colossus.py                                         full model (needs kit.py beside it)
    LOD=.42 HAIR=.5 TEX=1024 OUT=colossus_lod.glb python3 src/assets/christmas/colossus.py        for phones"""
import os
from kit import *
rng=np.random.default_rng(21);A=np.array;C=hexc
HL=A([0,2.80,.30])
Sh=A([.67,2.46,-.02]);El=A([.99,1.90,-.06]);Wr=A([1.07,1.36,.13]);Hp=A([.26,1.50,-.02]);Kn=A([.37,.94,.13]);An=A([.39,.40,-.13]);Ba=A([.43,.09,.07])
hd=A([.03,-1,.12]);hd/=np.linalg.norm(hd);hz=A([-.22,.10,1.]);hz-=hd*(hz@hd);hz/=np.linalg.norm(hz);hx=np.cross(hd,hz);hx*=np.sign(hx[0])
K1=Wr+hd*.235;K2=K1+hd*.115-hx*.014;Th=Wr+hd*.085+hz*.075
BN=[('pelvis',-1,A([0,1.54,-.02])),('spine',0,A([0,1.82,-.03])),('chest',1,A([0,2.16,-.05])),('neck',2,A([0,2.58,.08])),('head',3,A([0,2.70,.18])),('jaw',4,HL+A([0,-.055,-.02]))]
for sd,q in(('L',1),('R',-1)):
    f=lambda p:p*A([q,1,1]);n=len(BN);BN+=[('arm'+sd,2,f(Sh)),('fore'+sd,n,f(El)),('hand'+sd,n+1,f(Wr)),('finA'+sd,n+2,f(K1)),('finB'+sd,n+3,f(K2)),('thumb'+sd,n+2,f(Th))]
for sd,q in(('L',1),('R',-1)):
    f=lambda p:p*A([q,1,1]);n=len(BN);BN+=[('thigh'+sd,0,f(Hp)),('shin'+sd,n,f(Kn)),('meta'+sd,n+1,f(An)),('toe'+sd,n+2,f(Ba))]
# ---- things that hang: cloak from the shoulders, rags from the belt, beard, bells
CAPE=[(-.50,-.20),(-.30,-.33),(-.08,-.37),(.14,-.37),(.36,-.32),(.56,-.18),(.70,.02)]      # x, z where each strip begins (more of it on his left)
def capp(i,u): x,z=CAPE[i];l=math.hypot(x,z+.05);ox,oz=x/l,(z+.05)/l;y0=2.56-.06*abs(x);r=.06+.16*u+.12*math.sin(math.pi*min(1,u*1.2));return A([x+ox*r,y0-2.02*u,z+oz*r])
RAG=[(-52,.80),(-18,.98),(18,.98),(52,.80),(100,.86),(-100,.86),(150,.94),(-150,.94)]
def ragp(i,u): a=math.radians(RAG[i][0]);r=.055*u;return A([math.sin(a)*(.375+r),1.60-RAG[i][1]*u,math.cos(a)*(.315+r)-.015])
for i in range(7): n=len(BN);BN+=[('cape%da'%i,2,capp(i,.06)),('cape%db'%i,n,capp(i,.36)),('cape%dc'%i,n+1,capp(i,.68))]
for i in range(8): n=len(BN);BN+=[('rag%da'%i,0,ragp(i,.0)),('rag%db'%i,n,ragp(i,.48))]
n=len(BN);BN+=[('beardA',5,HL+A([0,-.20,.09])),('beardB',n,HL+A([0,-.46,.17])),('halo',3,A([0,2.92,-.12]))]
BELLS=[(-.18,2.10,.345,1.25),(.05,1.98,.375,1.6),(.25,2.08,.355,1.15),(.43,2.28,.27,1.35)]
for i,(x,y,z,s) in enumerate(BELLS): BN+=[('bell%d'%i,2,A([x,y,z]))]
IX={b[0]:i for i,b in enumerate(BN)};NB=len(BN);SW=A([IX[b[0][:-1]+'R'] if b[0][-1]=='L' else i for i,b in enumerate(BN)]);print(NB,'bones')
SKN,PALE,DARK,BLOOD,RED,LEA,BRASS=C('#a08f84'),C('#b9a99c'),C('#191514'),C('#5a100e'),C('#741319'),C('#2b211b'),C('#a9803a')
one=lambda v,b:top4(np.eye(NB)[np.full(len(v),IX[b])])
def join(L_):
    n=0;V=[];T=[];a=[];b=[]
    for v,t,i,w in L_: V.append(v);T.append(t+n);n+=len(v);a.append(i);b.append(w)
    return np.concatenate(V),np.concatenate(T),np.concatenate(a),np.concatenate(b)
parts=[]
# ---------------- body: a mountain of muscle under old skin
B=Shape();B.ell((0,1.62,-.01),(.335,.24,.265),None,.1).ell((0,1.86,.0),(.345,.26,.275),None,.12).cone((0,1.98,-.03),(0,2.30,-.06),.38,.36,.14).ell((0,2.27,-.10),(.58,.32,.30),None,.12).cone((0,2.42,-.04),(0,2.64,.12),.24,.17,.12).ell((0,2.50,-.16),(.40,.18,.18),None,.12)
def side(s,q):
    f=lambda p:tuple(A(p)*A([q,1,1]))
    s.ell(f((.245,2.30,.195)),(.250,.170,.130),rot(0,q*18,q*-12),.045)                                 # breast
    for i,(y,w) in enumerate(((2.075,.098),(1.955,.094),(1.835,.090),(1.725,.082))): s.ell(f((.085,y,.255-.012*i)),(w,.056,.052),None,.022)   # belly
    s.ell(f((.30,2.02,.12)),(.10,.17,.14),rot(0,0,q*-14),.05)
    s.cone(f((.08,2.60,-.02)),f((.56,2.54,-.06)),.17,.20,.09)
    s.ell(f(Sh+A([.045,.0,.01])),(.275,.262,.262),None,.05).cone(f(Sh+A([.03,-.06,.0])),f(El),.200,.145,.05)       # shoulder, upper arm
    s.ell(f(Sh*.55+El*.45+A([.0,.0,.085])),(.142,.205,.132),rot(0,0,q*28),.03).ell(f(Sh*.5+El*.5+A([.03,.02,-.10])),(.150,.22,.128),rot(0,0,q*28),.035)
    s.cone(f(El),f(Wr),.142,.108,.04).ell(f(El*.68+Wr*.32+A([.03,0,.03])),(.165,.23,.155),rot(6,0,q*8),.04)
    s.cone(f(Hp),f(Kn),.250,.170,.08).ell(f(Hp*.6+Kn*.4+A([.05,.03,.05])),(.215,.28,.22),None,.06).cone(f(Kn),f(An),.170,.108,.06).ell(f(Kn*.6+An*.4+A([.0,.02,-.07])),(.125,.19,.115),None,.05).cone(f(An),f(Ba+A([-.01,.14,-.05])),.092,.105,.05)
B.both(side)
def bodyf(P): return B(P)+.007*(fbm(P,9,3)-.5)*2-.0045*sm(.80,.97,ridge(P,(9,7,9),3,3.))+.0015*(fbm(P,50,2)-.5)
RC=A([-.90,2.27,.12]);RN=A([-.66,.02,.75]);RN/=np.linalg.norm(RN);RU=np.cross(A([0,1.,0]),RN);RU/=np.linalg.norm(RU);RV=np.cross(RN,RU)
def rune(P,cen,k=1.):
    d=(P-cen)/k;u=d@RU+.006*(fbm(P,30,2)-.5);v=d@RV+.006*(fbm(P,30,2,5.)-.5);r=np.hypot(u,v);an=np.arctan2(u,v);L=lambda x,w:np.exp(-(x/w)**4)
    m=np.maximum.reduce([L(r-.135,.011),L(r-.080,.008),L(u,.0085)*(r<.175),L(v,.0085)*(r<.175),L(((an+.785)%1.5708-.785)*r,.006)*(r>.08)*(r<.135)]);m=np.maximum(m,sum(L(u-x0,.006)*sm(-.10-l,-.08-l,v)*sm(-.06,-.10,v) for x0,l in((-.05,.09),(.02,.15),(.07,.06))));return m*sm(.24,.55,fbm(P,(46,46,46),3,7.))*(d@RN>-.16)
def bodypaint(P,n):
    q=fbm(P,(26,26,26),4);w=fbm(P,(5,3,5),4,4.);c=mix(np.tile(PALE,(len(P),1)),SKN,q);c=mix(c,C('#7b5a50'),sm(.42,.68,w)*.6);ve=sm(.90,.985,ridge(P,(7,5,7),3,9.));c=mix(c,C('#5f3f46'),ve*.55);cr=sm(.86,.98,ridge(P,(20,14,20),3,2.));c=mix(c,C('#4d332c'),cr*.45);y=P[:,1]
    ab=np.exp(-(P[:,0]/.014)**2)*sm(.1,.2,P[:,2])*sm(1.66,1.75,y)*sm(2.42,2.3,y);c=mix(c,C('#4a302a'),ab*.55);c*=(.66+.55*q)[:,None]
    c=mix(c,C('#8e1016'),np.clip(rune(P,RC)*1.1,0,1)*.92);c=mix(c,C('#8e1016'),np.clip(rune(P,A([.0,2.02,.30]),.62)*0,0,1));sp=sm(.70,.80,fbm(P,20,4,13.));c=mix(c,BLOOD*1.1,sp*.6)
    fur=np.maximum(sm(1.42,1.30,y)*sm(.62,.56,np.abs(P[:,0])),sm(1.72,1.60,y)*sm(.7,.6,np.abs(P[:,0])));c=mix(c,C('#4d4038')*(.6+.6*q)[:,None],fur*.9);c=mix(c,DARK*1.6,sm(2.42,2.62,y)*sm(.05,-.1,P[:,2])*.6)
    return c,.66+.14*q,lambda p:.0032*fbm(p,(60,60,60),3)+.0035*sm(.88,.99,ridge(p,(7,5,7),3,9.))-.0026*sm(.84,.98,ridge(p,(26,20,26),3,2.))
bs=[(IX['pelvis'],(0,1.50,0),(0,1.68,0),2.6),(IX['spine'],(0,1.80,.02),(0,2.04,.0),2.5),(IX['chest'],(0,2.20,-.06),(0,2.46,-.08),3.0),(IX['neck'],(0,2.58,.08),(0,2.66,.16),1.5)]
for sd,q in(('L',1),('R',-1)):
    f=lambda p:A(p)*A([q,1,1]);bs+=[(IX['arm'+sd],f(Sh+A([.06,-.06,0])),f(El),1.55),(IX['fore'+sd],f(El),f(Wr),1.1),(IX['hand'+sd],f(Wr),f(K1),.7),(IX['thigh'+sd],f(Hp+A([.03,-.08,.02])),f(Kn),1.7),(IX['shin'+sd],f(Kn),f(An),1.2),(IX['meta'+sd],f(An),f(Ba),.9)]
v,t=mesh(bodyf,(-1.32,.10,-.60),(1.32,2.90,.60),.0175,17500);ji,jw=skin(v,bs,.075);parts.append(Part('body',v,t,ji,jw,bodypaint,bodyf,.95));print('body',len(t))
# ---------------- hand: broad, veined, black nails
H=Shape();H.cone(Wr-hd*.10,Wr+hd*.04,.086,.088,.03).box(Wr+hd*.135,(.042,.105,.098),np.stack([hx,hd,hz],1),.04,0,.036).cone(Wr+hd*.05+hz*.06,Wr+hd*.17+hz*.065-hx*.012,.052,.042,.04)
zo=(-.090,-.031,.029,.086);ln=(.215,.265,.275,.24);nl=[]
for i in range(4):
    kn=K1+hz*zo[i]*1.02+hd*(0 if i in(1,2) else -.014);L_=ln[i];p1=kn+hd*L_*.42+hz*zo[i]*.12-hx*.004;p2=p1+hd*L_*.32-hx*.036;p3=p2+hd*L_*.20-hx*.046;H.cone(Wr+hd*.07+hz*zo[i]*.6,kn,.046,.041,.03).ell(tuple(kn+hx*.016),(.042,.040,.040),None,.018).cone(kn,p1,.038,.033,.008).ell(tuple(p1+hx*.003),(.0385,.036,.037),None,.012).cone(p1,p2,.033,.030,.008).ell(tuple(p2+hx*.003),(.034,.032,.033),None,.012).cone(p2,p3,.030,.025,.008);nl.append((p3,(p3-p2)/np.linalg.norm(p3-p2)))
t1=Th+hz*.066+hd*.090-hx*.008;t2=t1+hd*.090+hz*.020-hx*.018;H.cone(Wr+hd*.035+hz*.03,t1,.062,.043,.03).ell(tuple(t1),(.043,.040,.042),None,.012).cone(t1,t2,.038,.031,.012);nl.append((t2,(t2-t1)/np.linalg.norm(t2-t1)))
def vein(P): return sm(.88,.985,ridge(P,(11,5,11),2,9.))*sm(.0,.05,(P-Wr)@hx)
def handf(P): return H(P)-.0050*vein(P)+.0024*(fbm(P,44,3)-.5)*2-.0018*sm(.84,.97,ridge(P,(26,15,26),2,3.))
def handpaint(P,n):
    q=fbm(P,(60,40,60),4);k=(P-Wr)@hd;c=mix(np.tile(PALE*.92,(len(P),1)),SKN*.85,q);c=mix(c,C('#6f4a42'),sm(.35,.7,fbm(P,11,3))*.7);c=mix(c,C('#5a4149'),vein(P)*.45);c=mix(c,C('#50291f'),sm(.26,.50,k)*.65);c*=(.60+.62*q)[:,None];d=np.minimum.reduce([np.linalg.norm(P-a,axis=1) for a,_ in nl]);c=mix(c,C('#160d0b'),sm(.045,.014,d)*.8);b=sm(.60,.76,fbm(P,14,4,5.));c=mix(c,BLOOD,b*.5);return c,.60+.14*q,lambda p:.0022*fbm(p,80,3)+.0012*sm(.8,1,ridge(p,(40,120,40),2))
def hskin(P):
    k=(P-Wr)@hd;o=np.zeros((len(P),NB));a=sm(-.06,.04,k);kA=sm(.205,.265,k);kB=sm(.325,.375,k);T_=np.minimum(segd(P,Th,t1),segd(P,t1,t2+hd*.06));F_=np.minimum.reduce([segd(P,Wr+hd*.07+hz*z*.6,K1+hz*z*1.02) for z in zo]+[segd(P,K1+hz*z*1.02,K1+hd*.32+hz*z*1.14-hx*.06) for z in zo]);th=sm(.016,-.016,T_-F_)*sm(.05,.11,k);o[:,IX['foreL']]=1-a;o[:,IX['handL']]=a*(1-kA)*(1-th);o[:,IX['finAL']]=a*kA*(1-kB)*(1-th);o[:,IX['finBL']]=a*kB*(1-th);o[:,IX['thumbL']]=a*th;return top4(o)
v,t=mesh(handf,Wr+A([-.24,-.62,-.24]),Wr+A([.18,.16,.34]),.0066,4200);ji,jw=hskin(v);parts.append(Part('handL',v,t,ji,jw,handpaint,handf,1.35,True));print('hand',len(t))
cl=[]
for i,(p,d) in enumerate(nl): r=.021;L_=.095;v,t=tube([p-d*r]+[p+d*L_*u-hx*L_*.42*u*u for u in(.2,.45,.7,.88,1)],[r*1.05,r*1.1,r*.95,r*.68,r*.36,r*.06],8);cl.append((v,t,*one(v,'finBL' if i<4 else 'thumbL')))
def clawpaint(P,n): q=fbm(P,(120,40,120),3);c=mix(np.tile(C('#15100e'),(len(P),1)),C('#54463c'),sm(.35,.8,q)*.5);return c*(.65+.6*q)[:,None],.3+.2*q,lambda p:.0016*fbm(p,(200,50,200),2)
v,t,ji,jw=join(cl);parts.append(Part('clawL',v,t,ji,jw,clawpaint,None,1.3,True))
# ---------------- cloven hoof
F=Shape().both(lambda s,q:s.cone((Ba[0]+q*.062,.155,.02),(Ba[0]+q*.078,.066,.175),.102,.076,.02).ell((Ba[0]+q*.066,.060,.075),(.088,.098,.185),rot(-6,q*5,0),.02))
F.cone(tuple(An*.35+Ba*.65+A([0,.06,0])),(Ba[0],.17,-.01),.085,.105,.03).ell((Ba[0]-.05,.13,-.115),(.030,.045,.032),None,.012).ell((Ba[0]+.05,.13,-.115),(.030,.045,.032),None,.012).box((Ba[0],.04,.17),(.008,.10,.12),None,.006,1,.004).box((Ba[0],-.05,.05),(.4,.052,.5),None,.008,1,.003)
def hooff(P): return F(P)-.003*np.sin(P[:,1]*190+5*fbm(P,6,2))*sm(.16,.10,P[:,1])+.0025*(fbm(P,40,3)-.5)*2
def hoofp(P,n): q=fbm(P,(50,70,50),4);c=mix(np.tile(C('#2a2521'),(len(P),1)),C('#5e5348'),sm(.45,.8,q)*.6);c=mix(c,C('#17120f'),sm(.80,.97,ridge(P,(14,50,14),2))*.6);sn=sm(.45,.7,fbm(P,18,4))*sm(.2,.7,n[:,1]);c=mix(c,C('#b9bdc4'),sn*.6);c=mix(c,C('#4d4038'),sm(.15,.19,P[:,1]));return c*(.7+.55*q)[:,None],.42+.3*q,lambda p:.003*fbm(p,(30,110,30),3)
v,t=mesh(hooff,(.20,-.01,-.20),(.64,.32,.32),.0085,2600);o=np.zeros((len(v),NB));tt=sm(-.01,.06,v[:,2])*sm(.24,.17,v[:,1]);o[:,IX['metaL']]=1-tt;o[:,IX['toeL']]=tt;ji,jw=top4(o);parts.append(Part('hoofL',v,t,ji,jw,hoofp,hooff,1.,True));print('hoof',len(t))
# ---------------- head: heavy brow, broad flat nose, bared fangs
yu=lambda x:-.094-.012*(1-(np.abs(x)/.100)**2)+.010*np.exp(-((np.abs(x)-.055)/.018)**2)
yl=lambda x:-.150-.020*(1-(np.abs(x)/.100)**2)+(np.abs(x)/.100)**4*.050-.016
MW=.098
M=Shape();M.ell((0,.095,-.05),(.158,.165,.170),None,.05).cone((0,.02,.02),(0,-.10,.050),.135,.118,.06).ell((0,-.175,.070),(.105,.062,.085),None,.05).ell((0,.110,.055),(.135,.075,.100),None,.05)
def hs(s,q):
    s.cone((q*.016,.028,.178),(q*.128,.070,.112),.034,.026,.020).cone((q*.050,.095,.13),(q*.13,.115,.07),.030,.026,.03)
    s.cone((q*.075,-.040,.130),(q*.142,-.010,.060),.040,.032,.030).cone((q*.120,-.05,.05),(q*.070,-.185,.10),.044,.040,.04)
    s.ell((q*.034,-.052,.196),(.026,.021,.028),None,.014).cone((q*.030,-.060,.190),(q*.088,-.096,.146),.018,.018,.020)
    s.cone((q*.150,.030,-.03),(q*.265,.045,-.085),.036,.006,.02).cone((q*.085,.165,.02),(q*.13,.195,.005),.062,.070,.03)
M.both(hs);M.cone((0,.040,.170),(0,-.030,.206),.024,.028,.018).ell((0,-.045,.208),(.032,.024,.026),None,.014)
def cuts(s,q): s.ell((q*.066,.006,.160),(.037,.0140,.055),rot(0,q*16,q*22),.007,1);s.ell((q*.021,-.066,.218),(.0105,.008,.018),None,.004,1);s.cone((q*.175,.032,-.030),(q*.235,.042,-.060),.016,.004,.01,1)
M.both(cuts)
def lipd(p): x=p[:,0];a=np.maximum(yl(x)-p[:,1],p[:,1]-yu(x));return np.maximum(a*.8,np.abs(x)-MW)
def headl(p):
    d=M(p);ax=np.abs(p[:,0]);m=lipd(p);z=.050-p[:,2];cut=np.maximum(m,z);k=.012;h=np.maximum(k-np.abs(d+cut),0)/k;d=np.maximum(d,-cut)+h*h*k*.25
    lip=.0075*np.exp(-(m/.013)**2)*(p[:,2]>.04);fw=.0055*np.maximum(0,np.sin(p[:,1]*150+4*fbm(p,14,2)))*sm(.085,.11,p[:,1])*sm(.12,.06,ax)*(p[:,2]>.05);fr=.009*np.exp(-((ax-.017)/.0065)**2)*sm(.095,.05,p[:,1])*sm(-.01,.02,p[:,1])*(p[:,2]>.1);nw=.0045*np.maximum(0,np.sin(p[:,1]*230+ax*60))*sm(.055,.03,ax)*sm(-.02,-.0,p[:,1])*sm(.05,.03,p[:,1])*(p[:,2]>.12)
    e=np.hypot(ax-.068,(p[:,1]+.004)*1.3);bag=.005*np.maximum(0,np.sin((e-.036)*220))*sm(.034,.044,e)*sm(.085,.066,e)*(p[:,1]<.0)*(p[:,2]>.06);return d-lip+fw+fr+nw+bag+.0022*(fbm(p,36,3)-.5)*2-.0026*sm(.82,.97,ridge(p,(24,16,24),3,2.))
headf=lambda P:headl(P-HL)
def headpaint(P,n):
    p=P-HL;ax=np.abs(p[:,0]);q=fbm(p,(70,54,70),4);c=mix(np.tile(PALE*.95,(len(p),1)),SKN*.85,sm(.35,.7,fbm(p,14,3)));c=mix(c,C('#7a4a40'),sm(.075,.02,np.linalg.norm(p-A([0,-.045,.21]),axis=1))*.55);c=mix(c,C('#4a2d26'),sm(.86,.99,ridge(p,(24,16,24),3,2.))*.6);c*=(.66+.55*q)[:,None];fr=p[:,2]>0
    e=(np.stack([ax,p[:,1],p[:,2]],1)-A([.066,.006,.160]))@rot(0,16,22)/A([.037,.014,.055]);er=np.linalg.norm(e[:,:2]*[1,.8],axis=1)+(p[:,2]<.03)*9;c=mix(c,C('#22100d'),sm(2.8,1.1,er)*.85);c=mix(c,A([.06,.004,.003]),sm(1.12,.95,er))
    m=lipd(p);rag=fbm(p,(60,60,60),3,6.);gum=sm(.010+.012*rag,.0,m)*fr*sm(.112,.100,ax);c=mix(c,mix(np.tile(C('#38120f'),(len(p),1)),C('#6f2e27'),rag),gum*.9);ins=sm(.001,-.004,m)*sm(.04,.05,p[:,2])*fr;c=mix(c,C('#2a0807'),ins*.95);c=mix(c,A([.012,.003,.003]),ins*sm(.13,.07,p[:,2]))
    for x0,w,a,b,o in((-.074,.008,.02,-.10,1.),(.080,.007,.01,-.07,3.),(.02,.007,-.165,-.25,2.),(-.03,.006,-.17,-.24,6.)): x=x0+.006*np.sin(p[:,1]*38+o);c=mix(c,C('#5d100d'),np.exp(-((p[:,0]-x)/w)**2)*sm(b-.02,b+.02,p[:,1])*sm(a+.02,a,p[:,1])*fr*.85)
    c=mix(c,DARK*1.5,sm(.0,-.08,p[:,2])*sm(.17,.14,ax)*.85);return c,.60-.22*gum+.12*q,lambda P_:.0022*fbm(P_-HL,(110,80,110),4)-.0022*sm(.84,.98,ridge(P_-HL,(46,32,46),3,2.))+.0006*fbm(P_-HL,340,2)
def headskin(P):
    p=P-HL;ax=np.abs(p[:,0]);o=np.zeros((len(P),NB));mid=(yu(p[:,0])+yl(p[:,0]))/2;w=sm(.012,-.014,p[:,1]-mid);sd=sm(-.02,-.17,p[:,1]);f=sm(.082,.108,ax);w=(w*(1-f)+sd*f)*sm(-.05,.02,p[:,2]);nk=sm(.0,-.11,p[:,2])*sm(.05,-.09,p[:,1])*.7;o[:,IX['jaw']]=w;o[:,IX['head']]=(1-w)*(1-nk);o[:,IX['neck']]=(1-w)*nk;return top4(o)
v,t=mesh(headf,HL+A([-.30,-.28,-.25]),HL+A([.30,.30,.27]),.0048,10500);ji,jw=headskin(v);parts.append(Part('head',v,t,ji,jw,headpaint,headf,1.9));print('head',len(t))
rn=np.random.default_rng(5);tl=[]
def tooth(x,up,L_,r):
    y=(yu(x)+.008) if up else (yl(x)-.008);z=.052+math.sqrt(max(.0,1-(x/.122)**2))*.112-(.008 if up else .016);d=A([-x*.35+rn.normal(0,.05),-1. if up else 1.,rn.normal(.02,.05)]);d/=np.linalg.norm(d);p=HL+A([x,y,z]);b=A([0,0,-.016])*L_/.05;v,t=tube([p-d*.010,p+d*L_*.25+b*.2,p+d*L_*.62+b*.5,p+d*L_],[r,r*.96,r*.6,r*.06],8);return v,t,*one(v,'head' if up else 'jaw')
for x in np.linspace(-.086,.086,12):
    a=abs(x);fang=abs(a-.055)<.009;tl.append(tooth(x,True,.078 if fang else .034*rn.uniform(.8,1.1),.0145 if fang else .0092))
for x in np.linspace(-.080,.080,12):
    a=abs(x);fang=abs(a-.066)<.008;tl.append(tooth(x,False,.080 if fang else .030*rn.uniform(.8,1.1),.0140 if fang else .0088))
def toothpaint(P,n): p=P-HL;x=p[:,0];k=np.minimum(np.abs(p[:,1]-(yu(x)+.004)),np.abs(p[:,1]-(yl(x)-.004)));q=fbm(p,(150,46,150),3);c=mix(np.tile(C('#c9b48e'),(len(p),1)),C('#7a5a3a'),q*.8);c=mix(c,C('#451410'),sm(.022,.004,k)*.85);return c*(.75+.4*q)[:,None],np.full(len(p),.32),lambda p_:.0008*fbm(p_,(300,70,300),2)
v,t,ji,jw=join(tl);parts.append(Part('teeth',v,t,ji,jw,toothpaint,None,1.6))
ev=[]
for q in(1,-1): v,t=tube([HL+A([q*.067,.004,.10]),HL+A([q*.067,.004,.146])],[.0165,.0140],12);ev.append((v,t,*one(v,'head')))
EYE=join(ev)
# ---------------- ram horns: thick, one full curl, tips forward
hp=spline([HL+A(q) for q in((.085,.175,.020),(.200,.285,-.030),(.385,.330,-.120),(.560,.245,-.170),(.650,.060,-.130),(.620,-.120,-.010),(.510,-.180,.110),(.455,-.110,.215),(.490,-.010,.265))],64);hu=np.linspace(0,1,64);hr=.118*(1-hu)**.62*(1-.05*hu)+.003
v,t=tube(hp,hr*(1+.075*np.maximum(0,np.sin(hu*64*2*math.pi/3.6))*(1-hu*.6)),16);ji,jw=one(v,'head')
def hornu(P): return np.argmin(np.linalg.norm(P[:,None]-hp[None],axis=2),1)/63. if len(P)<=4000 else np.concatenate([hornu(P[i:i+4000]) for i in range(0,len(P),4000)])
def hornpaint(P,n):
    u=hornu(P);q=fbm(P,(40,40,40),4);rr=.5+.5*np.sin(u*63*2*math.pi/3.6+2*fbm(P,9,2));c=mix(np.tile(C('#2e251f'),(len(P),1)),C('#857259'),sm(.42,.8,q)*.8);c*=(.42+.75*rr*(1-u*.45)+.28*q)[:,None];c=mix(c,C('#0e0b09'),sm(.74,1,u)*.7);sn=sm(.5,.72,fbm(P,14,4,3.))*sm(.25,.8,n[:,1]);c=mix(c,C('#c3c8d0'),sn*.7);return c,.5+.3*q,lambda p:.006*(fbm(p,(36,54,36),3))+.004*sm(.8,1,ridge(p,(24,40,24),2))
parts.append(Part('hornL',v,t,ji,jw,hornpaint,None,1.05,True))
# spikes of horn on the brow and on the shoulders
sk=[]
def spike(p,d,L_,r,b): p=A(p);d=A(d)/np.linalg.norm(d);v,t=tube([p-d*.03,p+d*L_*.3,p+d*L_*.65+A([0,L_*.05,0]),p+d*L_+A([0,L_*.16,0])],[r,r*.9,r*.55,r*.05],8);sk.append((v,t,*one(v,b)))
for x in(-.07,0,.07): spike(HL+A([x,.225,.055-.3*abs(x)]),(x*1.2,1,.25),.075-.2*abs(x),.020,'head')
for q in(1,-1):
    for p,d,L_,r in(((.54,2.72,.02),(.3,1,.1),.20,.040),((.76,2.66,-.02),(.6,1,.0),.28,.055),((.90,2.52,-.08),(1,.6,-.1),.19,.040),((.36,2.74,-.12),(.1,1,-.2),.16,.034)): spike(A(p)*A([q,1,1]),A(d)*A([q,1,1]),L_,r,'arm'+('L' if q>0 else 'R') if p[0]>.62 else 'chest')
v,t,ji,jw=join(sk);parts.append(Part('spikes',v,t,ji,jw,lambda P,n:(lambda q:(mix(np.tile(C('#3a3029'),(len(P),1)),C('#9a8a74'),sm(.4,.8,q)*.8)*(.6+.6*q)[:,None],.5+.2*q,lambda p:.003*fbm(p,(60,30,60),3)))(fbm(P,(50,20,50),4)),None,.9))
# ---------------- leather on the forearms, belt with ropes, skull, medal
Lw=[]
def band(cen,ax,r0,r1,w,b,sq=1.,m=18,wob=.006):    # raised band round an axis
    ax=A(ax)/np.linalg.norm(ax);e1=np.cross(ax,A([0,0,1.]));e1/=np.linalg.norm(e1);e2=np.cross(ax,e1);pr=[(-w/2,r0),(-w/2,r1*.96),(-w*.25,r1),(w*.25,r1),(w/2,r1*.96),(w/2,r0)];V=[];T=[]
    for h,r in pr:
        for k in range(m): g=2*math.pi*k/m;V.append(A(cen)+ax*(h+wob*math.sin(2*g+cen[1]*40))+e1*math.cos(g)*r+e2*math.sin(g)*r*sq)
    for i in range(len(pr)-1):
        for k in range(m): p=i*m+k;q=i*m+(k+1)%m;T+=[(p,q,p+m),(q,q+m,p+m)]
    V=A(V,np.float32);T=A(T,np.int32);fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);cc=V[T].mean(1)-A(cen);cc-=np.outer(cc@ax,ax);T=T if (fn*cc).sum()>0 else T[:,::-1];Lw.append((V,T,*one(V,b)))
for i,u in enumerate((.42,.54,.66,.78,.90)): band(El*(1-u)+Wr*u,Wr-El,.12,.196-.062*u+.012*(i%2),.052,'foreL')
v,t,ji,jw=join(Lw)
def leap(P,n): q=fbm(P,(40,40,40),4);b=fbm(P,9,3);c=np.tile(LEA,(len(P),1))*(.55+.9*b)[:,None];c=mix(c,C('#6a523c'),sm(.82,.97,ridge(P,(17,17,17),3))*.5);sn=sm(.55,.75,fbm(P,20,4,8.))*sm(.3,.8,n[:,1]);c=mix(c,C('#aab0b8'),sn*.55);return c*(.7+.6*q)[:,None],.55+.25*q,lambda p:.004*fbm(p,50,4)+.004*sm(.8,1,ridge(p,(22,22,22),2))
parts.append(Part('wrapL',v,t,ji,jw,leap,None,.9,True))
Lw=[];band((0,1.66,-.005),(0,1,0),.30,.392,.105,'pelvis',.86,34,.004);band((0,1.775,-.005),(0,1,.05),.30,.385,.045,'pelvis',.86,34,.006);band((0,1.56,-.005),(.05,1,0),.30,.390,.045,'pelvis',.86,34,.006);v,t,ji,jw=join(Lw);parts.append(Part('belt',v,t,ji,jw,leap,None,.9))
# rope: twisted, over the breast and round the waist
Rp=[]
def rope(pts,r,b,n=60,k=3):
    P_=spline(pts,n);T_=np.gradient(P_,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);N=np.cross(T_,A([.1,.2,1.]));N/=np.linalg.norm(N,axis=1,keepdims=True);Bn=np.cross(T_,N);L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]
    for j in range(k): g=L_/r*.62+2*math.pi*j/k;v,t=tube(P_+(N*np.cos(g)[:,None]+Bn*np.sin(g)[:,None])*r*.52,np.full(n,r*.60),6 if LOD>=1 else 4);Rp.append((v,t,*one(v,b)))
rope([(-.46,2.58,.14),(-.38,2.36,.315),(-.18,2.15,.335),(.05,2.04,.35),(.27,2.13,.34),(.44,2.33,.27),(.56,2.56,.12)],.034,'chest',64)
rope([(-.50,2.55,-.02),(-.36,2.20,.27),(-.12,1.98,.335),(.14,1.90,.33),(.34,1.86,.22)],.024,'chest',50)
rope([(-.36,1.70,.12),(-.17,1.60,.315),(.02,1.56,.345),(.22,1.62,.30),(.37,1.70,.10)],.024,'pelvis',40)
v,t,ji,jw=join(Rp);parts.append(Part('rope',v,t,ji,jw,lambda P,n:(lambda q:(mix(np.tile(C('#6b563f'),(len(P),1)),C('#2c2119'),sm(.35,.7,q))*(.7+.6*q)[:,None],np.full(len(P),.9),lambda p:.003*fbm(p,(150,150,150),3)))(fbm(P,(70,70,70),4)),None,.7));print('rope',len(t))
Bz=[]
def ballm(p,r,b,n=8,m=6):
    if LOD<1: n,m=max(5,n-2),max(3,m-2)
    v,t=tube([A(p)+A([0,-math.cos(math.pi*i/m)*r,0]) for i in range(m+1)],[max(.0008,math.sin(math.pi*i/m)*r) for i in range(m+1)],n,cap=False);Bz.append((v,t,*one(v,b)))
def bell(p,s,b):
    p=A(p);pr=[(0,.012),(-.012,.030),(-.040,.040),(-.085,.047),(-.115,.062),(-.128,.068),(-.128,.058),(-.09,.030)];v,t=tube([p+A([0,y*s,0]) for y,_ in pr],[r*s for _,r in pr],16 if LOD>=1 else 10);Bz.append((v,t,*one(v,b)));ballm(p+A([0,-.135*s,0]),.022*s,b,8,5)
    for y in(-.045,-.108): v,t=tube([p+A([0,(y-.004)*s,0]),p+A([0,(y+.004)*s,0])],[(.047 if y>-.06 else .063)*s]*2,16 if LOD>=1 else 10);Bz.append((v,t,*one(v,b)))
def link(p,r,w,b,turn=0): g=np.linspace(0,2*math.pi,9);Q=[A(p)+A([math.cos(a)*r*.62*math.cos(turn),math.sin(a)*r,math.cos(a)*r*.62*math.sin(turn)]) for a in g];v,t=tube(Q,[w]*9,5);Bz.append((v,t,*one(v,b)))
for i,(x,y,z,s) in enumerate(BELLS):
    for k in range(3): link((x,y-.028-.044*k,z),.030,.0085,'bell%d'%i,1.57*(k%2))
    bell((x,y-.145,z),s,'bell%d'%i)
for a,s in((62,1.1),(-62,1.1),(120,1.0),(-120,1.2),(180,1.3)): a=math.radians(a);x,z=math.sin(a)*.415,math.cos(a)*.36;link((x,1.60,z),.03,.008,'pelvis',a);bell((x,1.56,z),s,'pelvis')
# medal on the belt: sun with rays
for r0,r1,h in((.0,.098,.03),(.0,.070,.045),(.0,.030,.06)): v,t=tube([(0,1.665,.325),(0,1.665,.325+h),(0,1.665,.326+h)],[r1,r1*.94,.001],22);Bz.append((v,t,*one(v,'pelvis')))
for k in range(12): a=2*math.pi*k/12;d=A([math.sin(a),math.cos(a),0]);v,t=tube([A([0,1.665,.35])+d*.070,A([0,1.665,.352])+d*.090,A([0,1.665,.346])+d*(.128 if k%2 else .112)],[.013,.011,.001],5);Bz.append((v,t,*one(v,'pelvis')))
v,t,ji,jw=join(Bz)
def brasspaint(P,n): q=fbm(P,(45,45,45),4);c=mix(np.tile(BRASS,(len(P),1)),C('#35240f'),sm(.35,.7,q)*.85);c=mix(c,C('#4d6a58'),sm(.66,.8,fbm(P,30,3,4.))*.3);return c*(.55+.85*q)[:,None],.34+.3*q,lambda p:.002*fbm(p,110,3)
parts.append(Part('brass',v,t,ji,jw,brasspaint,None,1.));print('brass',len(t))
# goat skull hanging from the belt
Kc=A([.0,1.415,.375]);Ks=Shape().ell((0,.045,.0),(.062,.058,.055),None,.03).cone((0,.02,.02),(0,-.13,.035),.046,.022,.03).both(lambda s,q:s.cone((q*.03,.05,.03),(q*.062,.02,.012),.018,.016,.012).line([(q*.045,.085,.0),(q*.10,.125,-.01),(q*.15,.095,-.012),(q*.165,.03,.0)],[.020,.017,.012,.003],.012)).both(lambda s,q:s.ell((q*.034,.024,.045),(.017,.016,.03),None,.006,1).cone((q*.009,-.105,.065),(q*.010,-.075,.062),.006,.007,.004,1))
kf=lambda P:Ks(P-Kc)+.0012*(fbm(P,60,3)-.5)*2;v,t=mesh(kf,Kc+A([-.20,-.17,-.08]),Kc+A([.20,.16,.09]),.0056,1700);ji,jw=one(v,'pelvis');parts.append(Part('skull',v,t,ji,jw,lambda P,n:(lambda q:(mix(np.tile(C('#b8a98c'),(len(P),1)),C('#4a3a2a'),sm(.4,.72,q)*.8)*(.65+.55*q)[:,None],np.full(len(P),.7),lambda p:.0016*fbm(p,120,3)))(fbm(P,(36,36,36),4)),kf,1.2))
# ---------------- cloth: cloak and rags
def strip(path,ou,w,L_,sd,bones,cuts_,n=16,m=6,wav=.030):
    r=np.random.default_rng(sd);V=[];N_=[];us=np.linspace(0,1,n)
    for u in us:
        c=path(u);t_=path(min(1,u+.02))-path(max(0,u-.02));t_/=np.linalg.norm(t_);sdv=np.cross(t_,ou);sdv/=np.linalg.norm(sdv);nn=np.cross(sdv,t_);nn*=np.sign(nn@ou) or 1;ww=w*(1+.45*u-.15*u*u)
        for k in range(m): s=k/(m-1)*2-1;V.append(c+nn*wav*math.sin(s*5.5+u*6+sd)*(.35+u)+sdv*s*ww/2);N_.append(nn+sdv*-.45*math.cos(s*5.5+u*6+sd))
    V=A(V);N_=A(N_);N_/=np.linalg.norm(N_,axis=1,keepdims=True);end=r.uniform(.74,1.,m-1);end[r.integers(0,m-1)]=1.;T=[]
    for j in range(n-1):
        for k in range(m-1):
            u=us[j]
            if u>end[k]-.05 or (k in cuts_ and u>.58) or (r.random()<.04 and u>.35): continue
            p=j*m+k;T+=[(p,p+m,p+1),(p+1,p+m,p+m+1)]
    T=A(T,np.int32);e=.007;q=len(V);fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);T=T if (fn*N_[T[:,0]]).sum()>0 else T[:,::-1]
    v=np.concatenate([V+N_*e,V-N_*e]).astype(np.float32);t=np.concatenate([T,T[:,::-1]+q]).astype(np.int32);uu=np.r_[np.repeat(us,m),np.repeat(us,m)]*L_;o=np.zeros((len(v),NB))
    pr=1.
    for b,a,z in bones: k=sm(a,z,uu) if z>a else np.ones(len(uu));o*=(1-k)[:,None];o[:,IX[b]]+=k
    us2,iv=np.unique(t,return_inverse=True);return v[us2],iv.reshape(-1,3).astype(np.int32),*top4(o[us2])
Cl=[]
for i in range(7):
    x,z=CAPE[i];l=math.hypot(x,z+.05);ou=A([x/l,.15,(z+.05)/l]);bo=[('chest',0,0),('cape%da'%i,.04,.16),('cape%db'%i,.30,.46),('cape%dc'%i,.62,.78)]
    Cl.append(strip(lambda u,i=i:capp(i,u),ou,.30,1.,30+i,bo,(1,) if i%2 else (3,)));Cl.append(strip(lambda u,i=i,ou=ou:capp(i,u*.80)+ou*.035+A([.04,0,0]),ou,.21,.80,50+i,bo,(2,)))
for i in range(8):
    a=math.radians(RAG[i][0]);ou=A([math.sin(a),.1,math.cos(a)]);bo=[('pelvis',0,0),('rag%da'%i,.03,.22),('rag%db'%i,.40,.62)];Cl.append(strip(lambda u,i=i:ragp(i,u),ou,.27,1.,70+i,bo,(2,)));Cl.append(strip(lambda u,i=i,ou=ou:ragp(i,u*.72)+ou*.022,ou,.17,.72,90+i,bo,(1,)))
v,t,ji,jw=join(Cl)
def clothp(P,n):
    q=fbm(P,(36,12,36),4);k=fbm(P,(7,3,7),4,3.);c=mix(np.tile(C('#8d1a20'),(len(P),1)),C('#2e070a'),sm(.30,.72,q*.55+k*.45));c=mix(c,C('#150707'),sm(1.15,.45,P[:,1])*.45);c=mix(c,C('#b9a7a4'),sm(.95,.995,ridge(P,(12,5,12),4,21.))*.14);sn=sm(.45,.7,fbm(P,(16,16,16),4,9.))*sm(2.30,2.55,P[:,1]);c=mix(c,C('#cfd3da'),sn*.75);return c*(.68+.62*q)[:,None],.86+.08*q,lambda p:.0045*fbm(p,(120,40,120),3)+.005*fbm(p,(14,5,14),3)
parts.append(Part('cloth',v,t,ji,jw,clothp,None,.62));print('cloth',len(t))
unwrap(parts,TEX);print('bake');CO,RO,NO,EM=bake(parts,TEX);G=geo(parts,SW);print('skin mesh',len(G['v']),len(G['t']))
# ---------------- the ring of fire behind the head
Hc=A([0,2.98,-.14]);HP=[]
def tb(p,r,s=8): v,t=tube(p,r,s);HP.append((v,t,*one(v,'halo')))
for R0,r in((.42,.020),(.365,.010)): g=np.linspace(0,2*math.pi,49);tb([Hc+A([math.sin(a)*R0,math.cos(a)*R0,0]) for a in g],[r]*49,8)
for k in range(16):
    a=2*math.pi*k/16;d=A([math.sin(a),math.cos(a),0]);L_=.20 if k%4==0 else .13 if k%2==0 else .075;tb([Hc+d*.415,Hc+d*(.42+L_*.35),Hc+d*(.42+L_)],[.017 if k%2==0 else .012,.013,.001],6);tb([Hc+d*.365,Hc+d*(.32 if k%4==0 else .345)],[.008,.001],5)
HALO=join(HP)
# ---------------- fur: snowy mantle, forearms, legs; mane and long beard
pt={p.name:p for p in parts};full=lambda v:(lambda P,n=None:np.full(len(P),v));FU=[]
def mantle(P): x=np.abs(P[:,0]);return sm(2.40,2.54,P[:,1]+.10*(P[:,2]<0)-.12*(P[:,2]>.10))*sm(.95,.82,x)
def arms(P): u=(P[:,1]-Wr[1])/(El[1]-Wr[1]);return sm(.70,.78,np.abs(P[:,0]))*sm(.62,.74,u)*sm(1.12,1.0,u)
def legs(P): return sm(1.66,1.52,P[:,1])*sm(.62,.58,np.abs(P[:,0]))
gc=lambda P,n:mix(np.tile(C('#ab9f93'),(len(P),1)),C('#6a5b4e'),sm(.38,.68,fbm(P,7,3))*.8)
def furc(P,n): c=gc(P,n);sn=mantle(P)*sm(.35,.6,fbm(P,10,3,5.))*sm(-.1,.5,n[:,1]);return mix(c,C('#dfe3ea'),sn*.85)
def ff(P,n): d=np.stack([np.sign(P[:,0])*.25*(P[:,1]>2.3),np.full(len(P),-1.),np.where(P[:,1]>2.3,np.sign(P[:,2])*.35,-.10)],1);d=d-n*(d*n).sum(1,keepdims=True)*.85;return d+n*.34
FU.append(grow(rng,pt['body'],5600,lambda P,n:mantle(P)*1.5+arms(P)*1.6+legs(P)*1.0,lambda P,n:.10+.13*mantle(P)+.07*arms(P)+.05*legs(P)*sm(.7,1.1,P[:,1])+.03*sm(.45,.30,P[:,1]),ff,furc,lambda P:.060+.030*mantle(P),3,.5,.28,.13,.5,.32))
FU.append(grow(rng,pt['hoofL'],420,lambda P,n:sm(.15,.20,P[:,1]),full(.13),lambda P,n:np.tile(A([0,-1.,.25]),(len(P),1))+n*.4,gc,full(.055),3,.3,.25,.13,.5,.32));FU.append(flip(FU[-1],SW))
hc=lambda P,n:mix(np.tile(C('#d6cfc6'),(len(P),1)),C('#8a8078'),sm(.40,.70,fbm(P-HL,(16,5,16),3))*.8)
hd_=pt['head']
def md(P,n): p=P-HL;ax=np.abs(p[:,0]);return (sm(.03,-.02,p[:,2])*sm(.185,.165,ax)*sm(-.18,-.08,p[:,1])+sm(.150,.185,p[:,1])*sm(.135,.10,p[:,2])*1.6)*(ax<.19)
def mflow(P,n): p=P-HL;s=np.sign(p[:,0]);return np.stack([s*(.35+.4*sm(.05,.15,np.abs(p[:,0]))),np.full(len(p),-.45),np.full(len(p),-.65)],1)+n*.5
FU.append(grow(rng,hd_,1000,md,lambda P,n:.42+.18*rng.random(len(P)),mflow,hc,full(.070),5,1.5,.35,.13,.5,.42))
def bdn(P,n): p=P-HL;ax=np.abs(p[:,0]);m=lipd(p);return (sm(-.150,-.185,p[:,1])*sm(-.03,.03,p[:,2])*2.2+sm(.095,.120,ax)*sm(.02,-.04,p[:,1])*sm(-.05,.0,p[:,2])*1.1)*sm(.006,.016,m)
def bfl(P,n): p=P-HL;return np.stack([p[:,0]*1.6,np.full(len(p),-1.),np.full(len(p),.22)],1)+n*.32
g=grow(rng,hd_,1000,bdn,lambda P,n:np.where(P[:,1]-HL[1]<-.15,.38,.24)*rng.uniform(.75,1.2,len(P)),bfl,hc,full(.056),5,.85,.26,.11,.5,.42);y=g['v'][:,1]-HL[1];o=np.zeros((len(g['v']),NB));a=sm(-.17,-.30,y);b=sm(-.42,-.58,y);o[:,IX['jaw']]=1-a;o[:,IX['beardA']]=a*(1-b);o[:,IX['beardB']]=a*b;up=sm(-.14,-.04,y);o*=(1-up)[:,None];o[:,IX['head']]+=up;g['ji'],g['jw']=top4(o);FU.append(g)
def mous(P,n): p=P-HL;ax=np.abs(p[:,0]);return sm(.012,.004,np.abs(p[:,1]+.078-.0*ax))*sm(.014,.03,ax)*sm(.095,.08,ax)*(p[:,2]>.1)
FU.append(grow(rng,hd_,120,mous,full(.085),lambda P,n:np.stack([np.sign(P[:,0])*.9,np.full(len(P),-.15),np.full(len(P),.1)],1)+n*.3,hc,full(.026),3,.5,.3,.12,.4,.35))
def ebd(P,n): p=P-HL;ax=np.abs(p[:,0]);return sm(.018,.008,np.abs(p[:,1]-.048-.045*(ax-.02)/.10))*sm(.014,.028,ax)*sm(.15,.13,ax)*(p[:,2]>.06)
FU.append(grow(rng,hd_,240,ebd,full(.085),lambda P,n:np.stack([np.sign(P[:,0])*.9,np.full(len(P),.45),np.full(len(P),.0)],1)+n*.42,hc,full(.028),3,.4,.4,.12,.3,.45))
gs=coat(FU);al,br=strands(512 if TEX>1024 else 256,4,9,50,.6,.38)
if __name__=='__main__':
    ex=lambda E:dict(v=E[0],n=vnorm(E[0],E[1]),uv=np.zeros((len(E[0]),2),np.float32),t=E[1],ji=E[2],jw=E[3])
    X=GLB();tc=X.tex(img(CO,q=86));tr=X.tex(img(np.stack([np.ones_like(RO),RO,np.zeros_like(RO)],-1),q=76));tn=X.tex(img(NO*.5+.5,q=84));tf_=X.tex(img(np.stack([br,br,br,al],-1),q=88));sk_={'pbrMetallicRoughness':{'baseColorTexture':{'index':tc},'metallicRoughnessTexture':{'index':tr},'metallicFactor':0},'normalTexture':{'index':tn}}
    X.mt=[{'name':'colossus_skin',**sk_},{'name':'colossus_hair','doubleSided':True,'alphaMode':'MASK','alphaCutoff':.42,'pbrMetallicRoughness':{'baseColorTexture':{'index':tf_},'metallicFactor':0,'roughnessFactor':.85}}]
    X.save(os.environ.get('OUT','colossus.glb'),[('colossus_body',X.prim(G,0)),('colossus_hair',X.prim(gs,1)),('colossus_eyes',X.prim(ex(EYE),0)),('halo_eyes',X.prim(ex(HALO),0))],BN,{'height':3.2,'joints':[b[0] for b in BN]},'Winter Colossus')
