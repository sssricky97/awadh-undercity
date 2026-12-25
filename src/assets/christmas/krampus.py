import os
from kit import *
rng=np.random.default_rng(7)
A=np.array
# joints (metres, y up, z forward, left side x>0) from the reference sheet
HL=A([0,2.40,.60]);Sh=A([.33,2.18,.17]);El=A([.57,1.66,.08]);Wr=A([.65,1.25,.34]);Hp=A([.155,1.50,-.20]);Kn=A([.30,1.13,.25]);Ho=A([.32,.72,-.33]);Ba=A([.43,.10,.10])
hd=A([-.10,-1,.10]);hd/=np.linalg.norm(hd);hz=A([.05,.10,1.]);hz-=hd*(hz@hd);hz/=np.linalg.norm(hz);hx=np.cross(hd,hz)   # hand: down, forward across the knuckles, outwards
if hx[0]<0: hx=-hx
K1=Wr+hd*.165;K2=K1+hd*.115-hx*.02;Th=Wr+hd*.05+hz*.045
BN=[('pelvis',-1,A([0,1.52,-.20])),('spine',0,A([0,1.76,-.20])),('chest',1,A([0,2.02,-.05])),('neck',2,A([0,2.30,.28])),('head',3,HL+A([0,.02,-.10])),('jaw',4,HL+A([0,-.01,-.03]))]
for sd,q in(('L',1),('R',-1)):
    f=lambda p:p*A([q,1,1]);n=len(BN);BN+=[('arm'+sd,2,f(Sh)),('fore'+sd,n,f(El)),('hand'+sd,n+1,f(Wr)),('finA'+sd,n+2,f(K1)),('finB'+sd,n+3,f(K2)),('thumb'+sd,n+2,f(Th))]
for sd,q in(('L',1),('R',-1)):
    f=lambda p:p*A([q,1,1]);n=len(BN);BN+=[('thigh'+sd,0,f(Hp)),('shin'+sd,n,f(Kn)),('meta'+sd,n+1,f(Ho)),('toe'+sd,n+2,f(Ba+A([0,-.03,.06])))]
IX={b[0]:i for i,b in enumerate(BN)};SW=A([IX[b[0][:-1]+'R'] if b[0][-1]=='L' and b[0]!='L' and b[0][:-1]+'R' in IX else i for i,b in enumerate(BN)])
C=lambda s:hexc(s)
PALE,SKIN,DARK,BLOOD=C('#b39c88'),C('#9c8170'),C('#1c1512'),C('#54120e')
# ---------------- body under the fur
B=Shape()
B.cone((0,1.52,-.20),(0,1.80,-.20),.165,.175,.08).cone((0,1.80,-.20),(0,2.06,-.05),.19,.245,.09).cone((0,2.06,-.05),(0,2.20,.12),.24,.20,.09).cone((0,2.20,.12),(0,2.36,.42),.175,.115,.1)
B.ell((0,1.58,-.25),(.175,.16,.165),None,.08)
def side(s,q):
    f=lambda p:tuple(A(p)*A([q,1,1]))
    s.cone(f((.10,2.20,.02)),f(Sh),.15,.115,.08).cone(f(Sh),f(El),.105,.068,.05).cone(f((.40,2.02,.14)),f((.48,1.86,.11)),.095,.08,.05).cone(f(El),f(Wr),.066,.042,.03).cone(f(El+A([.01,-.06,.03])),f(El+A([.03,-.2,.12])),.064,.052,.04)
    s.cone(f(Hp),f(Kn),.148,.10,.09).cone(f(Hp+A([.05,-.05,.03])),f((.24,1.28,.07)),.145,.125,.07).cone(f(Kn),f(Ho),.095,.058,.05).cone(f(Kn+A([0,-.1,-.12])),f((.31,.88,-.17)),.095,.07,.05).cone(f(Ho),f(Ba+A([0,.12,-.05])),.058,.06,.04)
B.both(side)
def bodyf(P): return B(P)+.006*(fbm(P,14,3)-.5)*2
def bodypaint(P,n):
    c=np.tile(C('#2e2420'),(len(P),1));lo=np.maximum(sm(1.62,1.35,P[:,1])*sm(.5,.58,np.abs(P[:,0])),sm(1.05,.8,P[:,1]));c=mix(c,SKIN*.8,lo*.8);q=fbm(P,(60,14,60),4);c=c*(.55+.9*q)[:,None]
    r=sm(.18,.02,segd(np.abs(P)*[1,0,0]+P*[0,1,1],El+A([.02,-.05,.03]),El*.4+Wr*.6));c=mix(c,BLOOD*1.1,r*.5*sm(.4,.7,fbm(P,18,3)));return c,.85-.1*q,lambda p:.003*fbm(p,(90,20,90),3)
bs=[(IX['pelvis'],(0,1.45,-.2),(0,1.66,-.21),1.25),(IX['spine'],(0,1.70,-.2),(0,1.93,-.14),1.2),(IX['chest'],(0,1.98,-.08),(0,2.24,.12),1.5),(IX['neck'],(0,2.30,.28),(0,2.38,.42),1.1),(IX['head'],(0,2.40,.5),(0,2.42,.6),1)]
for sd,q in(('L',1),('R',-1)):
    f=lambda p:A(p)*A([q,1,1]);bs+=[(IX['arm'+sd],f(Sh+A([.03,-.02,0])),f(El),.9),(IX['fore'+sd],f(El),f(Wr),.62),(IX['hand'+sd],f(Wr),f(K1),.5),(IX['thigh'+sd],f(Hp+A([.03,-.06,.04])),f(Kn),1.1),(IX['shin'+sd],f(Kn),f(Ho),.7),(IX['meta'+sd],f(Ho),f(Ba),.6)]
parts=[]
v,t=mesh(bodyf,(-.86,.10,-.62),(.86,2.62,.72),.0135,7600);ji,jw=skin(v,bs,.07);parts.append(Part('body',v,t,ji,jw,bodypaint,bodyf,.75));print('body',len(t))
# ---------------- hand
H=Shape();H.cone(El*.45+Wr*.55,Wr,.047,.040,.02).cone(Wr,Wr+hd*.05,.040,.042,.02)
zo=(-.054,-.019,.017,.050);ln=(.20,.245,.25,.215);claws=[]
for i in range(4):
    base=Wr+hd*.045+hz*zo[i]*.55;kn=K1+hz*zo[i]*1.12+hx*(.012-.05*abs(zo[i]))+hd*(.012 if i in(1,2) else -.006);H.cone(base,kn,.026,.021,.02)
    sp=hz*zo[i]*1.5;L_=ln[i];p1=kn+hd*L_*.44+sp*.30+hx*.018;p2=p1+hd*L_*.33+sp*.14-hx*.035;p3=p2+hd*L_*.20-hx*.052
    H.ell(tuple(kn+hx*.006),(.024,.022,.024),None,.012).cone(kn,p1,.0185,.0145,.008).ell(tuple(p1),(.0195,.019,.0195),None,.010).cone(p1,p2,.0145,.0125,.007).ell(tuple(p2),(.0165,.016,.0165),None,.009).cone(p2,p3,.0125,.0115,.007);claws.append((p3,(p3-p2)/np.linalg.norm(p3-p2),1.))
    H.cone(Wr+hx*.034+hz*zo[i]*.3,kn+hx*.017,.006,.005,.012)   # tendons
t1=Th+hz*.045+hd*.055-hx*.012;t2=t1+hd*.075+hz*.03-hx*.03;t3=t2+hd*.05+hz*.004-hx*.035;H.cone(Wr+hd*.035+hz*.01,Th+hz*.02,.034,.028,.02).cone(Th+hz*.02,t1,.027,.019,.014).ell(tuple(t1),(.021,.02,.021),None,.01).cone(t1,t2,.0165,.014,.008).ell(tuple(t2),(.018,.017,.018),None,.009).cone(t2,t3,.0135,.012,.007);claws.append((t3,(t3-t2)/np.linalg.norm(t3-t2),.95))
def handf(P): return H(P)+.0016*(fbm(P,70,3)-.5)*2-.0011*sm(.86,.97,ridge(P,(38,14,38),2,3.))
def handpaint(P,n):
    k=(P-Wr)@hd;q=fbm(P,(90,26,90),4);c=mix(np.tile(PALE*.86,(len(P),1)),SKIN*.8,q);f=sm(.05,.30,k);c=mix(c,C('#7a3a31'),f*.66);c=mix(c,C('#3a1512'),sm(.30,.44,k)*.75);b=sm(.50,.66,fbm(P,17,4,5.))*sm(-.12,.12,k);c=mix(c,BLOOD,b*.75);ve=sm(.90,.98,ridge(P,(22,9,22),2,9.));c=mix(c,C('#6b4a55'),ve*.4*(1-f));c*=(.7+.55*q)[:,None]
    kn=np.minimum.reduce([np.linalg.norm(P-c_[0],axis=1) for c_ in claws]);c=mix(c,C('#2a0f0d'),sm(.035,.008,kn)*.8);return c,.62-.18*b+.1*q,lambda p:.0013*fbm(p,120,3)+.0006*sm(.75,1,ridge(p,(60,240,60),2))+.0007*fbm(p,420,2)
def handskin(P):
    k=(P-Wr)@hd;o=np.zeros((len(P),len(BN)));a=sm(-.045,.03,k);kA=sm(.140,.190,k);kB=sm(.262,.30,k);T_=np.minimum.reduce([segd(P,Th+hz*.02,t1),segd(P,t1,t2),segd(P,t2,t3+hd*.09)]);F_=np.minimum.reduce([segd(P,Wr+hd*.04+hz*z*.5,K1+hz*z*1.12) for z in zo]+[segd(P,K1+hz*z*1.12,K1+hd*.35+hz*z*1.7-hx*.05) for z in zo]);th=sm(.012,-.012,T_-F_+.006)*sm(.03,.07,k)
    o[:,IX['foreL']]=1-a;o[:,IX['handL']]=a*(1-kA)*(1-th);o[:,IX['finAL']]=a*kA*(1-kB)*(1-th);o[:,IX['finBL']]=a*kB*(1-th);o[:,IX['thumbL']]=a*th;return top4(o)
v,t=mesh(handf,Wr+A([-.24,-.46,-.22]),Wr+A([.13,.20,.24]),.0042,4200);ji,jw=handskin(v);parts.append(Part('handL',v,t,ji,jw,handpaint,handf,1.9,True));print('hand',len(t))
def clawpaint(col,tip):
    def f(P,n): q=fbm(P,(160,40,160),3);c=mix(np.tile(C(col),(len(P),1)),C(tip),sm(.3,.8,q)*.5);return c*(.65+.6*q)[:,None],.32+.2*q,lambda p:.0012*fbm(p,(260,60,260),2)
    return f
def claw(p,d,side_,L_,r,bone,name,down):
    pts=[p-d*r*.8]+[p+d*L_*u+down*L_*.42*u*u for u in(.18,.4,.62,.82,1)];v,t=tube(pts,[r*1.0,r*1.02,r*.86,r*.62,r*.34,r*.05],7);o=np.zeros((len(v),len(BN)));o[:,bone]=1;return v,t,*top4(o)
def join(L_):
    n=0;V=[];T=[];a=[];b=[]
    for v,t,i,w in L_: V.append(v);T.append(t+n);n+=len(v);a.append(i);b.append(w)
    return np.concatenate(V),np.concatenate(T),np.concatenate(a),np.concatenate(b)
v,t,ji,jw=join([claw(p,d,0,.098*s,.0135,IX['finBL'] if i<4 else IX['thumbL'],'',-hx*.9) for i,(p,d,s) in enumerate(claws)]);parts.append(Part('clawL',v,t,ji,jw,clawpaint('#2b211d','#6b5a4c'),None,2.0,True))
# ---------------- foot
F=Shape();F.cone(Ho+(Kn-Ho)*.18,Ho,.060,.056,.03).ell(tuple(Ho+A([0,.01,-.022])),(.045,.06,.05),None,.03).cone(Ho,Ba+A([-.01,.09,-.06]),.050,.056,.03).cone(Ba+A([0,.07,-.05]),Ba+A([0,-.01,.05]),.066,.064,.04).ell(tuple(Ba+A([0,-.045,-.03])),(.085,.045,.10),None,.04)
tc=[]
for i,(a,l) in enumerate(((-24,.215),(-8,.255),(9,.25),(27,.205))):
    d=A([math.sin(math.radians(a)),0,math.cos(math.radians(a))]);o=Ba+A([(-.06,-.02,.022,.062)[i],-.012,.035]);p1=o+d*l*.46+A([0,.028,0]);p2=o+d*l*.80+A([0,.004,0]);p3=o+d*l+A([0,-.030,0]);F.cone(o,p1,.042,.036,.02).ell(tuple(p1),(.039,.037,.041),None,.012).cone(p1,p2,.034,.031,.01).ell(tuple(p2+A([0,-.004,.004])),(.036,.034,.037),None,.012).cone(p2,p3,.031,.026,.01).cone(Ho*.45+Ba*.55+A([0,.05,.02]),o+d*.05+A([0,.03,0]),.012,.013,.02);tc.append((p3+A([0,.008,0]),d*.92+A([0,-.25,0])))
F.box((Ba[0],-.03,.1),(.4,.036,.6),None,.012,1,.002)
def footf(P): return F(P)+.0022*(fbm(P,50,3)-.5)*2-.0014*sm(.86,.97,ridge(P,(30,30,12),2,3.))
def footpaint(P,n):
    q=fbm(P,(80,24,80),4);c=mix(np.tile(SKIN*.85,(len(P),1)),PALE*.7,q);z=P[:,2]-Ba[2];c=mix(c,C('#7a5446'),sm(.05,.22,z)*.6);kn=np.minimum.reduce([np.linalg.norm(P-p,axis=1) for p,_ in tc]);c=mix(c,C('#4a1d18'),sm(.05,.012,kn)*.7);c=mix(c,C('#3b2c25'),sm(.05,.0,P[:,1])*.7);c*=(.6+.65*q)[:,None];return c,.75+.1*q,lambda p:.002*fbm(p,90,3)+.0022*sm(.7,1,ridge(p,(120,20,120),2))
def footskin(P):
    o=np.zeros((len(P),len(BN)));k=(P-Ho)@((Ba-Ho)/np.linalg.norm(Ba-Ho));a=sm(-.05,.04,k);tt=sm(.03,.10,P[:,2]-Ba[2])*sm(.22,.14,P[:,1]);o[:,IX['shinL']]=1-a;o[:,IX['metaL']]=a*(1-tt);o[:,IX['toeL']]=a*tt;return top4(o)
v,t=mesh(footf,(.14,-.01,-.48),(.72,.92,.50),.006,3000);ji,jw=footskin(v);parts.append(Part('footL',v,t,ji,jw,footpaint,footf,1.35,True));print('foot',len(t))
v,t,ji,jw=join([claw(p,d/np.linalg.norm(d),0,.105,.0165,IX['toeL'],'',A([0,-.62,0])) for p,d in tc]);v[:,1]=np.maximum(v[:,1],.004);parts.append(Part('toeclawL',v,t,ji,jw,clawpaint('#33281f','#7a6a58'),None,1.7,True))
# ---------------- head: pale mask-like face, hollow eyes, torn grin
yu=lambda x:-.098+(np.abs(x)/.092)**2*.060      # upper and lower edge of the grin
yl=lambda x:-.172+(np.abs(x)/.092)**1.9*.134
M=Shape();M.ell((0,.075,-.055),(.118,.135,.145),None,.05).cone((0,.03,.02),(0,-.09,.045),.100,.085,.06).cone((0,-.09,.045),(0,-.222,.068),.076,.030,.05).ell((0,.105,.035),(.098,.075,.085),None,.05)
def hs(s,q):
    s.cone((q*.016,.012,.128),(q*.098,.078,.070),.0195,.020,.020)     # brow
    s.cone((q*.060,-.030,.092),(q*.112,-.008,.030),.024,.022,.03)    # cheekbone
    s.cone((q*.085,-.045,.050),(q*.032,-.205,.075),.025,.020,.035)   # long jaw side
    s.cone((q*.118,.055,-.020),(q*.185,.120,-.075),.026,.004,.02)    # ear
    s.cone((q*.052,.150,.035),(q*.075,.185,.015),.040,.046,.03)      # horn root
M.both(hs);M.cone((0,.045,.118),(0,-.035,.138),.013,.017,.022).cone((0,-.225,.075),(0,-.235,.088),.026,.022,.03)
def cuts(s,q):
    s.ell((q*.054,.008,.125),(.042,.0215,.062),rot(0,q*18,q*33),.006,1)   # hollow eye
    s.cone((q*.0065,-.044,.166),(q*.012,-.056,.140),.0045,.0075,.005,1)    # nose slit
    s.cone((q*.150,.080,-.022),(q*.178,.112,-.050),.010,.003,.01,1)
M.both(cuts)
def lipd(p): x=p[:,0];a=np.maximum(yl(x)-p[:,1],p[:,1]-yu(x));return np.maximum(a*.75,np.abs(x)-.092)     # <0 in the open mouth
def headl(p):
    d=M(p);m=lipd(p);z=.028-p[:,2]+.0*p[:,0];cut=np.maximum(m,z);k=.010;h=np.maximum(k-np.abs(d+cut),0)/k;d=np.maximum(d,-cut)+h*h*k*.25
    lip=.0045*np.exp(-(m/.010)**2)*(p[:,2]>.02);wr=-.0024*sm(.80,.97,ridge(p,(26,9,20),3,2.))*sm(.35,.6,fbm(p,14,2,4.));cr=-.004*np.exp(-(p[:,0]+.003*np.sin(p[:,1]*90))**2/.0000045)*sm(.03,.08,p[:,1])*(p[:,2]>0)
    return d-lip-wr-cr+.0016*(fbm(p,44,3)-.5)*2
headf=lambda P:headl(P-HL)
def headpaint(P,n):
    p=P-HL;q=fbm(p,(80,34,80),4);g=ridge(p,(46,15,46),3,2.);c=mix(np.tile(PALE,(len(p),1)),C('#8f715f'),sm(.40,.72,fbm(p,(22,14,22),4,3.))*.8);c=mix(c,C('#4a3027'),sm(.90,.99,g)*.55);c*=(.72+.5*q)[:,None]
    ax=np.abs(p[:,0]);R_=rot(0,18,33);e=(np.stack([ax,p[:,1],p[:,2]],1)-A([.054,.008,.125]))@R_/A([.042,.0215,.062]);er=np.linalg.norm(e[:,:2],axis=1)+(p[:,2]<.02)*9;rim=sm(1.75,1.02,er);c=mix(c,C('#57281f'),rim*.75);hol=sm(1.06,.92,er)*sm(.126,.112,p[:,2]-.12*0+0);c=mix(c,A([.004,.003,.003]),sm(1.10,.95,er))
    m=lipd(p);fr=p[:,2]>.0;rag=fbm(p,(70,70,70),3,6.);gum=sm(.004+.017*rag,.0,m)*fr*sm(.1,.093,ax);c=mix(c,mix(np.tile(C('#5b1a16'),(len(p),1)),C('#8a3a30'),rag),gum*.92);ins=sm(.001,-.004,m)*sm(.02,.03,p[:,2]+.0)*fr;dp=sm(.115,.06,p[:,2]-.02*(1-ax/.092));c=mix(c,C('#3d0b09'),ins*.95);c=mix(c,A([.012,.004,.004]),ins*dp)
    # old blood runs down from the horns and out of the mouth
    for x0,w,a,b,o in((-.050,.0055,.19,.03,1.),(.034,.0045,.17,.055,3.),(.071,.0065,.16,-.02,5.),(-.082,.005,.02,-.10,7.),(.028,.006,-.175,-.25,2.),(-.022,.0045,-.18,-.24,6.)):
        x=x0+.006*np.sin(p[:,1]*38+o)+.004*np.sin(p[:,1]*95+o);s_=np.exp(-((p[:,0]-x)/w)**2)*sm(b-.02,b+.02,p[:,1])*sm(a+.02,a,p[:,1])*fr*sm(.3,.55,fbm(p,(40,16,40),3,o));c=mix(c,C('#4d0f0c'),s_*.8)
    sp=sm(.74,.80,fbm(p,58,2,8.))*fr;c=mix(c,C('#6a1a14'),sp*.5);bk=sm(.02,-.05,p[:,2])*sm(.10,.085,ax-.02)+sm(.12,.17,p[:,1])*sm(.06,.02,p[:,2]);c=mix(c,C('#2c211c'),np.clip(bk,0,1)*.85)
    ear=sm(.135,.15,ax);c=mix(c,C('#a5695a'),ear*.6)
    return c,.66-.3*gum*1.+.1*q,lambda P_:.0011*fbm(P_-HL,(150,60,150),4)-.0014*sm(.84,.98,ridge(P_-HL,(70,22,70),3,2.))+.0004*fbm(P_-HL,420,2)
def headskin(P):
    p=P-HL;ax=np.abs(p[:,0]);o=np.zeros((len(P),len(BN)));mid=(yu(p[:,0])+yl(p[:,0]))/2;line=np.where(ax<.088,mid,-.045+(.13-np.clip(p[:,2],-.1,.13))*.0);w=sm(.010,-.012,p[:,1]-line);side_=sm(.02,-.17,p[:,1])   # cheeks stretch between skull and jaw
    f=sm(.076,.096,ax);w=w*(1-f)+side_*f;w=w*sm(-.055,.015,p[:,2]);nk=sm(.0,-.10,p[:,2])*sm(.05,-.08,p[:,1])*.6;o[:,IX['jaw']]=w;o[:,IX['head']]=(1-w)*(1-nk);o[:,IX['neck']]=(1-w)*nk;return top4(o)
v,t=mesh(headf,HL+A([-.21,-.28,-.22]),HL+A([.21,.25,.20]),.0036,9000);ji,jw=headskin(v);parts.append(Part('head',v,t,ji,jw,headpaint,headf,2.6));print('head',len(t))
# teeth
tl=[];rn=np.random.default_rng(5)
def tooth(x,up):
    y=(yu(x)+.006) if up else (yl(x)-.006);z=.026+math.sqrt(max(.0,1-(x/.108)**2))*.098-(.006 if up else .012);L_=(.050 if up else .040)*(1-.45*abs(x)/.092)*rn.uniform(.62,1.12);r=.0068*(1-.25*abs(x)/.09)*rn.uniform(.85,1.1);d=A([-x*.5+rn.normal(0,.08),-1. if up else 1.,rn.normal(-.05,.07)]);d/=np.linalg.norm(d);p=HL+A([x,y,z]);bow=A([0,0,-.012]);v,t=tube([p-d*.008,p+d*L_*.25+bow*.2,p+d*L_*.62+bow*.5,p+d*L_],[r,r*.95,r*.55,r*.05],6);o=np.zeros((len(v),len(BN)));o[:,IX['head'] if up else IX['jaw']]=1;return v,t,*top4(o)
for x in np.linspace(-.080,.080,15): tl.append(tooth(x+rn.normal(0,.0012),True))
for x in np.linspace(-.074,.074,13): tl.append(tooth(x+rn.normal(0,.0012),False))
TB=[(HL[1]+(yu(0)+.006)),(HL[1]+(yl(0)-.006))]
def toothpaint(P,n):
    p=P-HL;x=p[:,0];a=np.abs(p[:,1]-(yu(x)+.004));b=np.abs(p[:,1]-(yl(x)-.004));k=np.minimum(a,b);q=fbm(p,(200,60,200),3);c=mix(np.tile(C('#d2c0a0'),(len(p),1)),C('#8c6a48'),q*.8);c=mix(c,C('#6d1a14'),sm(.018,.004,k)*.85);return c*(.8+.35*q)[:,None],np.full(len(p),.3),lambda p_:.0005*fbm(p_,(400,90,400),2)
v,t,ji,jw=join(tl);parts.append(Part('teeth',v,t,ji,jw,toothpaint,None,2.2))
tg=Shape().cone((0,-.150,.02),(0,-.158,.09),.026,.018,.02);tf=lambda P:tg(P-HL)
v,t=mesh(tf,HL+A([-.05,-.2,-.03]),HL+A([.05,-.11,.13]),.006,260);o=np.zeros((len(v),len(BN)));o[:,IX['jaw']]=1;ji,jw=top4(o);parts.append(Part('tongue',v,t,ji,jw,lambda P,n:(np.tile(C('#6b1c1a'),(len(P),1))*(.5+.8*fbm(P,80,3))[:,None],np.full(len(P),.35),lambda p:.001*fbm(p,300,2)),tf,1.2))
# ---------------- horn: rises outwards, sweeps back, tip turns up and in
hp=spline([HL+A(q) for q in((.058,.150,.030),(.100,.235,.040),(.180,.320,.005),(.285,.385,-.080),(.372,.450,-.175),(.415,.555,-.262),(.412,.680,-.318),(.392,.775,-.345))],46);hu=np.linspace(0,1,46);hr=.052*(1-hu)**.62*(1-.12*hu)+.0025
ring=1+.045*np.maximum(0,np.sin(hu*46*2*math.pi/4.6))*(1-hu);v,t=tube(hp,hr*ring,12);o=np.zeros((len(v),len(BN)));o[:,IX['head']]=1;ji,jw=top4(o)
def hornu(P): D=np.linalg.norm(P[:,None]-hp[None],axis=2) if len(P)<=4000 else None; return (np.argmin(D,1)/45. if D is not None else np.concatenate([hornu(P[i:i+4000]) for i in range(0,len(P),4000)]))
def hornpaint(P,n):
    u=hornu(P);q=fbm(P,(60,60,60),4);w=fbm(P,(20,110,20),3,4.);c=mix(np.tile(C('#1a1512'),(len(P),1)),C('#5d4d3f'),sm(.5,.8,q)*.65);rr=.5+.5*np.sin(u*150+3*fbm(P,14,2));c*=(.55+.75*rr*(1-u*.6)*w+.2)[:,None];c=mix(c,C('#6b5b4a'),sm(.90,.99,ridge(P,(60,30,60),2))*.5);c=mix(c,C('#0c0a09'),sm(.75,1,u)*.6);return c,.42+.35*q,lambda p:.0035*(fbm(p,(48,120,48),3))+.003*sm(.8,1,ridge(p,(26,80,26),2))
parts.append(Part('hornL',v,t,ji,jw,hornpaint,None,1.25,True))
S_=TEX
unwrap(parts,S_);print('bake');CO,RO,NO,_=bake(parts,S_)
# ---------------- put together, right side from the left
def geo(ps):
    n=0;o=dict(v=[],n=[],uv=[],t=[],ji=[],jw=[])
    for p in ps:
        for q in((1,-1) if p.mirror else (1,)):
            m=A([q,1,1]);o['v'].append(p.v*m);o['n'].append(p.n*m);o['uv'].append(p.uv);o['t'].append((p.t if q>0 else p.t[:,::-1])+n);o['ji'].append(p.ji if q>0 else SW[p.ji]);o['jw'].append(p.jw);n+=len(p.v)
    return {k:np.concatenate(x) for k,x in o.items()}
G=geo(parts);print('skin mesh',len(G['v']),len(G['t']))
# ---------------- fur
bp=parts[0];fp=[p for p in parts if p.name in('footL','handL')];FU=[]
def grow(v,t,n,ji,jw,N_,dens,length,flow,col,wid,segs=3,droop=.55):
    N_=int(N_*HAIR);w0=wid;wid=lambda P:w0(P)*HAIR**-.42
    a=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1)/2;w=a*dens(v[t].mean(1),n[t].mean(1));f=rng.choice(len(t),N_,p=w/w.sum());b=rng.dirichlet((1,1,1),N_);P=(v[t[f]]*b[...,None]).sum(1);n_=(n[t[f]]*b[...,None]).sum(1);n_/=np.linalg.norm(n_,axis=1,keepdims=True);k=b.argmax(1);r=t[f][np.arange(N_),k];L_=length(P,n_)*rng.uniform(.72,1.25,N_);D=flow(P,n_)+rng.normal(0,.13,(N_,3));c=col(P,n_)*rng.uniform(.68,1.32,(N_,1))
    return tufts(P,n_,D,L_,wid(P)*rng.uniform(.8,1.25,N_),c,ji[r],jw[r],rng,segs,droop)
seg=[(Sh,El),(El,Wr),(Hp,Kn),(Kn,Ho),(Ho,Ba)]
def region(P): q=np.abs(P)*[1,0,0]+P*[0,1,1];D=np.stack([segd(q,a,b)/s for (a,b),s in zip(seg,(1.,.62,1.35,.8,.6))],1);tor=np.minimum(segd(q*[1,1,1],(0,1.45,-.2),(0,2.1,0)),segd(q,(0,2.1,0),(0,2.4,.5)))/1.75;return q,D,tor
def blen(P,n):
    q,D,tor=region(P);i=D.argmin(1);L_=A([.135,.085,.135,.095,.060])[i];L_=np.where(tor<D.min(1),.165,L_);L_*=1+.25*sm(1.9,2.3,P[:,1]);u=(q[:,1]-Wr[1])/(El[1]-Wr[1]);L_=np.where(i==1,L_*(.45+.75*np.clip(u,0,1)),L_);return L_
def bdens(P,n): q,D,tor=region(P);i=D.argmin(1);d=np.where(i==1,.35+1.1*sm(1.25,1.6,q[:,1]),1.15);d=np.where(q[:,1]<.72,.9,d);return d*np.where((np.linalg.norm(P-(HL+A([0,0,.03])),axis=1)<.15),0,1)
def bflow(P,n):
    q,D,tor=region(P);i=D.argmin(1);dr=A([(b-a)/np.linalg.norm(b-a) for a,b in seg])[i]*np.stack([np.sign(P[:,0])+(P[:,0]==0),np.ones(len(P)),np.ones(len(P))],1);t_=tor<D.min(1);d=np.where(t_[:,None],A([0,-1.,-.28])*1.,dr);d=d-n*(d*n).sum(1,keepdims=True)*.85;return d+n*.27
def furc(P,n):
    q,D,tor=region(P);i=D.argmin(1);b=fbm(P,5,3);c=mix(np.tile(C('#57463b'),(len(P),1)),C('#8a715b'),sm(.4,.65,b)*.7);bel=sm(.12,.02,np.abs(P[:,0]))*sm(-.12,0,n[:,2]*1.)*sm(2.0,1.82,P[:,1])*sm(1.35,1.5,P[:,1]);c=mix(c,C('#a18b77'),bel*.8);pal=np.where(i==1,sm(1.60,1.32,q[:,1]),np.where(i==3,sm(1.12,.86,q[:,1]),np.where(i==4,1.,np.where(i==2,sm(1.32,1.12,q[:,1])*.7,0))));c=mix(c,C('#a08876'),pal*.85);red=np.maximum(sm(.17,.03,np.linalg.norm(q-(El*.72+Wr*.28),axis=1)),sm(.15,.03,np.linalg.norm(q-(Kn+A([0,.03,.05])),axis=1)));c=mix(c,C('#6a2a22'),red*.55*sm(.35,.6,fbm(P,16,2,3.)));up=sm(2.1,2.4,P[:,1]);return c*(1-.12*up)[:,None]*1.32
wd=lambda P:.046+.018*sm(1.3,1.9,P[:,1])
FU.append(grow(bp.v,bp.t,bp.n,bp.ji,bp.jw,7000,bdens,blen,bflow,furc,wd,3,.4))
# crown and mane round the face
hp_=[p for p in parts if p.name=='head'][0]
def md(P,n): p=P-HL;ax=np.abs(p[:,0]);return (sm(-.012,-.04,p[:,2])*sm(.142,.13,ax)*1.+sm(.13,.165,p[:,1])*sm(.075,.045,p[:,2])*sm(.05,.03,ax)*2.2)
def mflow(P,n): p=P-HL;top=sm(.08,.16,p[:,1]);d=A([0,-1.,-.25])*(1-top)[:,None]+top[:,None]*np.stack([p[:,0]*3,np.full(len(p),.75),np.full(len(p),-.55)],1);d=d-n*(d*n).sum(1,keepdims=True)*.7;return d+n*.6
FU.append(grow(hp_.v,hp_.t,hp_.n,hp_.ji,hp_.jw,620,md,lambda P,n:np.where(P[:,1]-HL[1]>.12,.12,.19),mflow,lambda P,n:mix(np.tile(C('#54443b'),(len(P),1)),C('#8a7564'),sm(.4,.7,fbm(P,30,2))),lambda P:np.full(len(P),.05),3,.35))
# short hair on the feet
ft=[p for p in parts if p.name=='footL'][0]
g=grow(ft.v,ft.t,ft.n,ft.ji,ft.jw,1300,lambda P,n:sm(.03,.07,P[:,1])*sm(.13,.05,P[:,2]-Ba[2])*sm(-.5,.1,n[:,1]+.4),lambda P,n:.06+.05*sm(.2,.5,P[:,1]),lambda P,n:(lambda d:d-n*(d*n).sum(1,keepdims=True)*.85+n*.22)(np.tile((Ba-Ho)/np.linalg.norm(Ba-Ho)+A([0,0,.35]),(len(P),1))),lambda P,n:np.tile(C('#a58e7b'),(len(P),1)),lambda P:np.full(len(P),.038),2,.2)
FU.append(g);r=dict(g);r['v']=g['v']*A([-1,1,1]);r['n']=g['n']*A([-1,1,1]);r['ji']=SW[g['ji']];r['t']=g['t'][:,::-1];FU.append(r)
def cat(L_):
    n=0;o={k:[] for k in('v','n','uv','c','t','ji','jw','k')}
    for g in L_:
        for k in o: o[k].append(g[k]+(n if k=='t' else 0))
        n+=len(g['v'])
    return {k:np.concatenate(x).astype(L_[0][k].dtype) for k,x in o.items()}
def shuffle(g,per):   # any first part of the list is an even thinner coat: phones draw fewer
    return g
gs=cat(FU)
# random order card by card (cards have 6 or 4 triangles)
from collections import OrderedDict
q=gs['t'].reshape(-1,3);root=np.minimum.reduce([q[:,0],q[:,1],q[:,2]]);cid=np.zeros(len(gs['v']),int);n=0;c=0
for g in FU:
    m=len(g['v']);per=8 if (g is FU[0] or g is FU[1]) else 6;cid[n:n+m]=c+np.arange(m)//per;n+=m;c+=m//per
key=np.random.default_rng(1).random(c)[cid[q[:,0]]];gs['t']=q[np.argsort(key,kind='stable')]
print('fur',c,'cards',len(gs['t']),'triangles')
al,br=strands(512 if TEX>1024 else 256,4,3);
if __name__=='__main__':
    X=GLB();tc=X.tex(img(CO,q=88));
    ao=np.ones_like(RO);tr=X.tex(img(np.stack([ao,RO,np.zeros_like(RO)],-1),q=80));tn=X.tex(img(NO*.5+.5,q=88));tf_=X.tex(img(np.stack([br,br,br,al],-1),q=90))
    X.mt=[{'name':'krampus_skin','pbrMetallicRoughness':{'baseColorTexture':{'index':tc},'metallicRoughnessTexture':{'index':tr},'metallicFactor':0},'normalTexture':{'index':tn}},{'name':'krampus_fur','doubleSided':True,'alphaMode':'MASK','alphaCutoff':.42,'pbrMetallicRoughness':{'baseColorTexture':{'index':tf_},'metallicFactor':0,'roughnessFactor':.82}}]
    import os;os.makedirs('out',exist_ok=True)
    X.save(os.environ.get('OUT','out/krampus.glb'),[('krampus_body',X.prim(G,0)),('krampus_fur',X.prim(gs,1))],BN,{'height':3.1,'joints':[b[0] for b in BN]},'Krampus')
    cv2.imwrite('out/k_col.png',(CO[...,::-1]*255).astype(np.uint8)[::2,::2])
