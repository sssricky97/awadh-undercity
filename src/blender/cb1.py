# Burlington crossing, Vidhan Sabha Marg, Husainganj chowk and the first part of Motilal Nehru Marg, after the 60 street photos
exec(open('/home/claude/bl/cbkit.py').read())
LA=Line([(721,1377),(611,1420.6),(587,1429.7),(570,1436.2),(533,1451.9),(516,1460.6),(503,1468.2),(490,1476.3)])
LE=Line([(727,1375),(846,1325),(905,1298)])
LS=Line([(727,1384),(737,1410),(752,1447),(775,1500)])
LN=Line([(720.5,1370),(694.5,1299)])
LC=Line([(458.2,1520),(448.8,1548),(421.6,1649),(405,1712)])
HC=(466,1496)
def paths(m,LNx,t0,t1,oi,oo,side,skip=()):   # paved footpath with a striped kerb, broken at side roads
    n=int((t1-t0)/1.5)
    for i in range(n):
        a,b=t0+i*1.5,t0+(i+1)*1.5; c=LNx.W((a+b)/2,side*(oi+.4)); c2=LNx.W((a+b)/2,side*(oi+oo)/2)
        if not(free(c,.3) and free(c2,.6)): continue
        q=[L2(*LNx.W(t,side*o)) for t in (a,b) for o in (oi,oi+.28,oo)]
        V=[(*q[0],0),(*q[3],0),(*q[3],.15),(*q[0],.15),(*q[1],.15),(*q[4],.15),(*q[2],.15),(*q[5],.15)]
        f=[(0,1,2,3)]; g=[(3,2,5,4)]; p=[(4,5,7,6)]
        if side>0: f,g,p=[tuple(x[::-1]) for x in f],[tuple(x[::-1]) for x in g],[tuple(x[::-1]) for x in p]
        # right side of travel needs the mirrored winding
        col='#ece8dc' if i%2 else '#1f1f21'
        m.add(V,f+g,col,0,ST); m.add(V,p,'#d8a58c' if i%8 else '#c9bfae',0,PV)
def road(m,Lx,t0,t1,h,z=.02,dash=()):
    n=int((t1-t0)/5)+1
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n; O=[-h,-h/2,0,h/2,h]
        for p,q in zip(O,O[1:]): m.add([(*L2(*Lx.W(t,o)),z) for t,o in ((a,-p),(a,-q),(b,-q),(b,-p))],[(3,2,1,0)] ,'#ffffff',0,21)
    for o in dash:
        t=t0+3
        while t<t1-4: m.add([(*L2(*Lx.W(u,o+e)),z+.02) for u,e in ((t,.075),(t,-.075),(t+2.6,-.075),(t+2.6,.075))],[(0,1,2,3)],'#e6e2d6',.1,30); t+=7
def pave(m,c,R,keep=0):   # setts on the open ground round a crossing, never on a road
    n=int(R/2)
    for i in range(-n,n):
        for k in range(-n,n):
            p=(c[0]+i*2+1,c[1]+k*2+1); d=math.dist(p,c)
            if d>R or d<keep or not free(p,1.3): continue
            if any(abs(b[1])<(10.2 if X is LC else 11.7) for X in (LA,LE,LC) for b in [proj(X,p)] if b[0] is not None): continue
            x,y=L2(*p); m.add([(x-1,y-1,0),(x+1,y-1,0),(x+1,y+1,0),(x-1,y+1,0)],[(0,1,2,3)],'#cdb7a0',0,PV)
def proj(X,p):
    m_=(None,99)
    for k in range(len(X.P)-1):
        a,b=X.P[k],X.P[k+1]; l=math.dist(a,b); d=((b[0]-a[0])/l,(b[1]-a[1])/l); e=(p[0]-a[0])*d[0]+(p[1]-a[1])*d[1]
        if -1<e<l+1: o=abs((p[1]-a[1])*d[0]-(p[0]-a[0])*d[1]); m_=(X.S[k]+e,o) if o<m_[1] else m_
    return m_
def tr(t,LNx,o,s=1.2): T_.append([*LNx.W(t,o),s])
T_=[]
# ---------------- one-off buildings
def redpan(m,P_,w=12):
    m.box(0,0,0,10.6,.2,9.2,P_,.45,WH)
    for x in (-5.3,-1.8,1.8,5.3): m.cyl(x,-.2,-.4,.13,.13,10,'#f0efe9',8,.3,WH)
    dtext(m,'नवाबी मेहंदी',0,6.6,1.5,'#ffffff',-.14); dtext(m,'रंग गहरा, खुशबू असली',0,4.6,.7,'#ffd23f',-.14)
    for i in range(7): a=i*math.pi*2/7; m.lathe(3.6+.9*math.cos(a),-.2,2.0+.9*math.sin(a),[(.001,0),(.36,.2),(.001,.5)],'#f08bb5',6,.4,WH)
def redcorner(m,w=20,d=17):
    H=15.5; R,P_,S='#c9302c','#4a2f86','#d9d4cb'
    flat(m,w,d,3,S,'#8d8a86','#39424a',signs=(('फलाह मेडिकल स्टोर'.replace('फलाह','जनता'),'#0f7a4d','#f6f3d8'),('मोबाइल वर्ल्ड','#5a3a9c','#ffffff')),gf=4.4,fh=3.5)
    for (sx,ang) in ((1,0),(1,1)):
        if ang==0: m.push((-w/2+3.2,-.3,0),0)
        else: m.push((-w/2-.3,3.0,0),-math.pi/2)
        for x in (-2.7,2.7): m.box(x,0,4.6,1.3,.5,11.2,R,.4,WH); [m.box(x,-.27,4.6+k*1.4,1.3,.02,.05,'#8f1f1c',.2,WH) for k in range(1,8)]
        m.box(0,0,14.4,6.7,.6,1.8,R,.4,WH); m.box(0,-.05,4.4,6.7,.6,1.5,R,.4,WH); m.box(0,-.12,5.9,4.1,.2,8.5,P_,.5,WH)
        for i,ch in enumerate(('अवध','मेला','सीज़न','सेल')): dtext(m,ch,0,13.2-i*1.75,1.15,'#ffffff' if i<2 else '#ffd23f',-.24)
        m.lathe(0,0,0,[(.001,0)],R,3); m.pop()
    m.push((w/2-6.4,-.35,5.2),0); redpan(m,P_); m.pop(); m.push((-w/2-.3,d-5.6,5.2),-math.pi/2); redpan(m,P_); m.pop(); m.push((0,0,0),0)
    m.pop()
    for k in range(int(w/1.1)): m.box(-w/2+.5+k*1.1,-1.0,16.6,.07,1.7,.1,'#7a4a35',.2,WH)
    for y in (-1.8,-.2): m.box(0,y,16.6,w+1.5,.12,.14,'#7a4a35',.2,WH)
def hotelw(m,w=13,d=14): 
    H=flat(m,w,d,5,'#efeee8','#c9c6bc','#4a5a60',signs=(('होटल अवध','#8c1f2f','#ffffff'),),fh=3.2,cols=4,vs=('अवध','#20232a','#ffffff')) 
    for f in range(5):
        for i in (0,2): ac(m,-w/2+w/4*(i+.95),-.02,4.4+f*3.2+.7)
    tank(m,-3,8,H); tank(m,-1.4,8,H)
def lowoff(m,w=20,d=12):   # low offices behind a stained boundary wall
    m.push((0,3.5,0),0); old(m,w,d,1,'#d9cfbd','#b9ae9c',(('सरकारी कार्यालय','#1c3f7a','#ffffff'),),balc=False,sh='sssg'); m.pop()
    m.box(-2,.1,0,w-4,.3,2.0,'#cbb894',0,PL); m.box(-2,.1,2.0,w-3.7,.5,.14,'#e9ddc4',0,ST); solL(m,-w/2,w/2-4,-.1,.4,2.1)
    for i in range(5): m.box(-w/2+1+i*4,.05,0,.5,.5,2.4,'#dccbab',0,PL); m.lathe(-w/2+1+i*4,.05,2.4,[(.25,0),(.3,.15),(.001,.5)],'#dccbab',6,0,ST)
def screen(m,w=22,d=13):   # single storey market with a lit screen on the corner
    old(m,w,d,1,'#cfc4b0','#b5a78f',(('चाय कॉर्नर','#b3261e','#fff1c9'),('जूस सेंटर','#e08a1a','#ffffff'),('पान भंडार','#1f7a3d','#fff6d0'),('समोसा कचौड़ी','#5a2a7a','#ffe26a')),balc=False,sh='ggg')
    m.push((-w/2-.4,4,5),-math.pi/2); m.box(0,0,0,7.4,.5,4.6,'#30343a',.3,WH); m.box(0,-.28,.25,7,.06,4.1,'#eef4ff',.95,WH); dtext(m,'मुस्कुराइए',0,3.0,.95,'#c2185b',-.33); dtext(m,'आप लखनऊ में हैं',0,1.5,.8,'#1b3c8c',-.33); m.pop()
    for i in range(3): awning(m,-w/2+4+i*7,3.0,5.5,('#2a6fc0','#c9403a','#2a6fc0')[i],-.3,2.2)
def pump(m,w=24,c1='#1f3f94',c2='#d42a2a',c3='#f3f3ef',wave=False):
    for x in (-6.5,6.5):
        for y in (4,11): m.box(x,y,0,.7,.7,5.2,c3,.2,WH); m.box(x,y,0,.8,.8,1.6,c1,.3,WH); m.box(x,y,1.6,.82,.82,.18,c2,.3,WH); solL(m,x-.4,x+.4,y-.4,y+.4,5)
        for y in (6,9): m.box(x,y,0,.95,.55,1.9,c3,.3,WH); m.box(x,y,1.9,1.0,.6,.35,c2,.4,WH); m.box(x,y-.29,1.1,.6,.03,.5,'#151a20',.7,WH); m.tube((x+.5,y,1.5),(x+.75,y,.5),.03,'#111111',4,.1,WH)
        m.box(x,7.5,0,1.6,9,.16,'#d8d4c6',0,ST); solL(m,x-.6,x+.6,5.6,9.4,2)
    m.box(0,7.5,5.2,19.5,13,.25,'#eceae2',.3,WH); m.box(0,7.5,5.45,20,13.5,.12,'#cfcac0',.1,WH)
    for (x,y,a,L) in ((0,.85,0,20),(0,14.15,math.pi,20),(10,7.5,math.pi/2,13.3),(-10,7.5,-math.pi/2,13.3)):
        m.push((x,y,5.1),a); m.box(0,0,0,L,.2,1.15,c1,.45,WH); m.box(0,-.12,0,L,.05,.2,c3,.4,WH)
        if wave:
            for i in range(20): u=-L/2+(i+.5)*L/20; m.box(u,-.13,.0,L/20,.06,.38+.22*math.sin(i*.6),'#f2b81c',.4,WH)
        else: m.add([(-L/2,-.13,.2),(-L/2+3,-.13,.2),(-L/2+1.2,-.13,1.15),(-L/2,-.13,1.15)],[(0,1,2,3)],c2,.4,WH); m.add([(-L/2+3,-.135,.2),(-L/2+3.5,-.135,.2),(-L/2+1.7,-.135,1.15),(-L/2+1.2,-.135,1.15)],[(0,1,2,3)],c3,.4,WH)
        dtext(m,'पेट्रोल पंप',0,.62,.8,'#ffffff',-.16); m.pop()
    m.push((0,16,0),0); flat(m,15,6,0,'#eceae2',c1,'#33404a',signs=(('ऑफिस','#1f3f94','#ffffff'),('हवा पानी','#d42a2a','#ffffff')),gf=4,par=.5); m.pop()
    m.push((w/2+1,1.2,0),0); m.cyl(0,0,0,.2,.2,3,'#8a8f94',8,.4,WH); m.box(0,0,2.4,1.9,.35,4.6,c1,.5,WH); m.box(0,-.2,2.6,1.6,.05,1.7,'#f4f4f0',.6,WH); m.box(0,-.2,6.1,1.9,.06,.5,c2,.5,WH); dtext(m,'पेट्रोल',0,3.9,.42,'#1f3f94',-.24); dtext(m,'डीज़ल',0,3.1,.42,'#d42a2a',-.24); dtext(m,'पंप',0,5.4,.7,'#ffffff',-.2); solL(m,-.9,.9,-.3,.3,6); m.pop()
def hirise(m,w=20,d=16):
    c,t='#b58f4e','#8d6d38'; fl,fh=12,3.2; H=fl*fh+1
    P=ccw(rect(w,d,0)); 
    for i in range(4): wall(m,P[i],P[(i+1)%4],0,[(1.0,0,0,'rect',0)]+[(fh,.3,.42,'rect',1.0)]*fl,c,PL,bw=5.4,trim=c,back='#2b2620',cornice=False)
    m.add([(x,y,H) for x,y in P],[(0,1,2,3)],'#b9ad98',0,RF); m.box(0,8,H,w,16.2,.9,c,0,PL)
    for (a,L,cx,cy) in ((0,w,0,0),(math.pi/2,d,w/2,d/2),(-math.pi/2,d,-w/2,d/2)):
        m.push((cx,cy,0),a)
        for x in (-L*.3,L*.02,L*.3):
            for f in range(1,fl):
                z=1+f*fh; V=[(x+1.45*math.cos(k*math.pi/7),-1.5*math.sin(k*math.pi/7),q) for q in (z-.12,z+.1,z+.95) for k in range(8)]
                m.add(V,[tuple(range(8))[::-1]]+[(k+1,k,k+8,k+9) for k in range(7)]+[(k+9,k+8,k+16,k+17) for k in range(7)],c,0,PL)
                m.box(x,-.03,z+.1,1.5,.08,2.1,'#2b2620',.2,WD)
        m.pop()
    m.push((-w/2+2,-.6,0),0); m.cyl(0,0,0,2.1,2.1,H+3.5,c,20,0,PL)
    for f in range(fl*2): m.box(0,-2.02,1+f*fh/2,2.2,.25,.55,'#2b2620' if f%2 else '#e6ddc8',0,WH)
    m.pop(); m.box(4,8,H,5,5,4,c,0,PL); solL(m,-w/2,w/2,-2.6,d,H)
def glassy(m,w=22,d=13):   # corner showroom in grey cladding under a very large hoarding
    G='#5b5a5c'; H=flat(m,w,d,3,G,'#3c3b3d','#7fa6bd',signs=(('रोशनी गैलरी','#39383a','#f0efec'),('झूमर • पंखे • लाइट','#39383a','#ffd36a')),gf=4.8,fh=3.4)
    m.push((-w/2-.2,1.8,0),0)
    for f in range(4):
        for k in range(5): a,b=math.pi*.95+k*.22,math.pi*.95+(k+1)*.22; z=4.8+f*2.55; m.add([(2.6+2.9*math.cos(a),2.9*math.sin(a),z),(2.6+2.9*math.cos(b),2.9*math.sin(b),z),(2.6+2.9*math.cos(b),2.9*math.sin(b),z+2.45),(2.6+2.9*math.cos(a),2.9*math.sin(a),z+2.45)],[(0,1,2,3),(3,2,1,0)],'#8fb9d4' if (f+k)%3 else '#6e9ab8',.85,WH)
    m.pop()
    board(m,'कंप्यूटर कोचिंग',-3.5,11.9,11,2.0,'#1d4fa8','#ffffff',-.2,sub='टैली • जीएसटी • अंग्रेज़ी बोलना'); board(m,'कॉलेज दाखिला',6.8,11.9,8,2.0,'#2a63c4','#ffe26a',-.2)
    for x in (-9,-3,3,9): m.tube((x,.6,H),(x,.6,H+8),.12,'#6b4a35',6,.2,WH); m.tube((x,3,H),(x,.6,H+6),.08,'#6b4a35',5,.2,WH)
    m.box(0,.3,H+1.2,w-1,.3,7,'#6f7476',.2,WH); m.box(0,.1,H+1.4,w-1.4,.1,6.6,'#17356f',.5,WH); m.box(w*.18,.02,H+1.4,w*.55,.08,2.0,'#e9b44a',.5,WH)
    dtext(m,'नवाबी इलायची',2.4,H+6.1,1.7,'#ffd86b',-.04); dtext(m,'खुशबू लखनऊ की',2.4,H+4.3,1.0,'#ffffff',-.04); dtext(m,'सबसे महीन दाना',4,H+2.4,.8,'#17356f',-.06)
    m.push((-w*.36,-.1,H+1.8),0); m.lathe(0,0,0,[(1.5,0),(1.55,.2),(1.5,.4),(1.5,4.4),(1.6,4.5),(1.6,5.3),(1.4,5.5),(.001,5.5)],'#2450a8',20,.6,WH); m.box(0,-1.5,1.2,2.0,.12,2.4,'#e9b44a',.6,WH); dtext(m,'नवाबी',0,2.4,.7,'#17356f',-1.58); m.pop()
def domed(m,w=16,d=13):   # cream house with half round balconies and a dome over the corner
    C_,T='#e6d9bb','#f6efdc'; gf,fh,fl=4.4,3.6,3; H=gf+fl*fh
    old(m,w,d,fl,C_,T,(('डेंटल क्लिनिक','#ffffff','#1c5fa8'),('टेलर्स','#4a2368','#ffe08a'),('स्टेशनरी','#c22f2f','#ffffff')),balc=False,roofbits=False,gf=gf,fh=fh)
    for f in range(fl+1):
        z=gf+f*fh; x=w/2-3.4; V=[(x+3.4*math.cos(k*math.pi/10),-3.0*math.sin(k*math.pi/10),q) for q in (z-.2,z+.1,z+1.0) for k in range(11)]
        m.add(V,[tuple(range(10,-1,-1))[::-1],tuple(range(21,10,-1))]+[(k+1,k,k+11,k+12) for k in range(10)]+[(k+12,k+11,k+22,k+23) for k in range(10)]+[(k+11,k+12,k+23,k+22) for k in range(10)],T,0,PL)
        if f<fl:
            for k in (2,5,8): m.cyl(x+3.1*math.cos(k*math.pi/10),-2.7*math.sin(k*math.pi/10),z+.1,.2,.17,fh-.3,T,8,0,PL)
    for k in (2,5,8): m.cyl(w/2-3.4+3.1*math.cos(k*math.pi/10),-2.7*math.sin(k*math.pi/10),0,.26,.22,gf-.2,T,8,0,PL)
    m.push((w/2-3.4,1.4,H),0); m.cyl(0,0,0,2.7,2.7,1.5,C_,20,0,PL); 
    for k in range(8): m.cyl(2.3*math.cos(k*math.pi/4),2.3*math.sin(k*math.pi/4),1.5,.17,.15,2.0,T,8,0,PL)
    m.lathe(0,0,3.5,[(2.6,0),(3.0,.1),(3.0,.35),(2.5,.45),(2.45,.9),(2.1,1.7),(1.35,2.4),(.5,2.8),(.16,2.95),(.2,3.2),(.001,3.9)],'#d9c08c',24,.1,PL,.015); m.pop()
def grid9(m,w=15,d=13):   # white panels, nine framed windows, a pink flower arch in front
    H=16.2; W_='#e9ecee'; P=ccw(rect(w,d,0)); m.add([(-w/2,0,4.6),(w/2,0,4.6),(w/2,0,H),(-w/2,0,H)],[(0,1,2,3)],W_,.3,WH)
    for (p,q) in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0])): wall(m,p,q,0,[(4.6,0,0,'rect',0)]+[(3.8,.3,.5,'rect',1)]*3,W_,WH,trim='#b9bdc0',back='#33404a',cornice=False)
    for k in range(1,5): m.box(0,-.02,4.6+k*2.32,w,.04,.05,'#a9adb0',.1,WH); m.box(-w/2+k*w/5,-.02,4.6,.05,.04,H-4.6,'#a9adb0',.1,WH)
    for a in range(3):
        for b in range(3):
            x,z=-w*.32+a*w*.32,5.5+b*3.6
            for k in range(6): m.box(x,-.05,z-.15+k*.5,3.3,.1,.2,'#3a3d40',.2,WH); 
            m.box(x,-.12,z-.1,2.3,.12,2.7,'#5c6166',.3,WH); m.box(x,-.2,z+.12,1.85,.06,2.25,['#c9d0d4','#e0b43a','#7f9fc4','#c9d0d4','#d9d3c4','#b03a35','#c9d0d4','#8fae8a','#d9d3c4'][a*3+b],.6,WH)
    m.box(0,-.2,H,w+.8,1.2,.35,'#3a3d40',.2,WH); m.add([(x,y,H) for x,y in P],[(0,1,2,3)],'#c9bfae',0,RF); dtext(m,'गुरप्रीत भवन',1.5,H-.75,.7,'#3a3d40',-.05)
    board(m,'रफ़्तार मोटर्स',0,3.5,w,1.2,'#20409a','#ffffff',-.1,edge='#d42a2a')
    for i in range(3): shop(m,-w/3+i*w/3,w/3-.3,3.4,0,0,goods=False); m.box(-w/2+i*w/3,0,0,.3,.3,3.5,'#c9ccce',.2,WH)
    for i in range(6):   # new bikes on show
        x=-w/2+1.6+i*2.3; 
        for y in (-.2,1.0): m.push((x,y,.32),math.pi/2); m.pop(); m.add([(x+s*.05,y+.31*math.cos(k*math.pi/5),.31+.31*math.sin(k*math.pi/5)) for s in (-1,1) for k in range(10)],[tuple(range(10)),tuple(range(19,9,-1))]+[(k,(k+1)%10,10+(k+1)%10,10+k) for k in range(10)],'#1a1a1c',.1,WH)
        c=['#c4202a','#1f4fa8','#222428','#e8e6e0','#1f4fa8','#c4202a'][i]; m.box(x,.45,.45,.28,.75,.4,'#3a3a3c',.3,WH); m.box(x,.2,.8,.32,.6,.26,c,.7,WH); m.box(x,.85,.86,.26,.6,.12,'#17171a',.1,WH); m.tube((x-.32,-.05,1.12),(x+.32,-.05,1.12),.025,'#222222',4,.3,WH)
    for (x) in (-3.3,3.3): m.box(x-1,-2.4,0,.55,.55,3.7,'#d62f7f',.2,WH)
    m.box(-1,-2.4,3.4,7.2,.55,.6,'#d62f7f',.2,WH)
    for i in range(120):
        if i%2: x,z=-4.6+rn.random()*7.2,3.3+rn.random()*.9
        else: x,z=(-4.3 if i%4 else 2.3)+rn.random()*.5-.25,rn.random()*3.6
        m.lathe(x,-2.75-rn.random()*.12,z,[(.001,0),(.17,.12),(.001,.28)],['#f0508c','#ff8fb5','#e23a72','#5f8f3a'][i%7%4],5,.2,WH)
    solL(m,-w/2,w/2,-.6,d,H); solL(m,-4.6,-4.0,-2.7,-2.1,4); solL(m,2.0,2.6,-2.7,-2.1,4)
def beige(m,w=15,d=13):   # beige panels with red diamonds and tall green arched glass
    H=14.6; B,R,G='#cdbfa2','#c9502f','#3f9a6b'; P=ccw(rect(w,d,0))
    m.add([(-w/2,0,0),(w/2,0,0),(w/2,0,H),(-w/2,0,H)],[(0,1,2,3)],B,.15,WH)
    for (p,q) in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0])): wall(m,p,q,0,[(4.2,0,0,'rect',0)]+[(3.45,.3,.5,'rect',1)]*3,B,WH,trim='#a99c82',back='#2f5a48',cornice=False)
    for k in range(5): m.box(0,-.02,1.4+k*2.9,w,.04,.06,'#8d816a',.1,WH)
    for k in range(7): m.box(-w/2+.05+k*(w-.1)/6,-.02,0,.06,.04,H,'#8d816a',.1,WH)
    for x in (-w/2+.05+(w-.1)/6,-w/2+.05+3*(w-.1)/6,-w/2+.05+5*(w-.1)/6):
        for z in (4.3,7.2,10.1): m.add([(x-.45,-.07,z),(x,-.07,z-.45),(x+.45,-.07,z),(x,-.07,z+.45)],[(0,1,2,3)],R,.3,WH)
    for x in (-w/3+.1,w/3-.1):
        A=[(x+p[0],2.2+p[1]) for p in arch(2.9,10.2,'seg',5)]; m.add([(a,-.1,b) for a,b in A],[tuple(range(len(A)))[::-1]],G,.85,WH)
        for u,v in zip(A,A[1:]): m.tube((u[0],-.12,u[1]),(v[0],-.12,v[1]),.13,R,5,.2,WH)
        for k in range(1,7): m.box(x,-.14,2.2+k*1.4,2.8,.05,.06,'#1f5a3c',.3,WH)
        for s in (-.5,.5): m.box(x+s,-.14,2.2,.06,.05,9.7,'#1f5a3c',.3,WH)
    m.box(0,-.1,H,w+.4,.7,.3,R,.2,WH); m.add([(x,y,H) for x,y in P],[(0,1,2,3)],'#c9bfae',0,RF)
    m.push((-w/2+2.4,2.2,H+.3),0); m.box(0,0,0,4.2,4.2,3.0,B,.1,WH); m.box(0,-2.12,.7,2.2,.08,1.7,G,.8,WH)
    for i in range(6): a,b=i/6*4.9-2.45,(i+1)/6*4.9-2.45; m.add([(a,-2.7,3.0+.6*(1-(a/2.45)**2)),(b,-2.7,3.0+.6*(1-(b/2.45)**2)),(b,2.5,3.0+.6*(1-(b/2.45)**2)),(a,2.5,3.0+.6*(1-(a/2.45)**2))],[(0,1,2,3),(3,2,1,0)],R,.2,WH)
    m.pop(); board(m,'शाम-ए-अवध दैनिक',0,12.9,8,1.1,'#7c1f2a','#ffffff',-.12); solL(m,-w/2,w/2,-.3,d,H)
def greyst(m,w=22,d=15):   # grey clad store with picture panels
    c='#6d7278'; H=15; P=ccw(rect(w,d,0)); m.add([(-w/2,0,4.4),(w/2,0,4.4),(w/2,0,H),(-w/2,0,H)],[(0,1,2,3)],c,.35,WH)
    for (p,q) in ((P[1],P[2]),(P[2],P[3]),(P[3],P[0])): wall(m,p,q,0,[(4.4,0,0,'rect',0)]+[(3.53,.2,.4,'rect',1)]*3,c,WH,trim='#5a5f64',back='#22282c',cornice=False)
    for k in range(8): m.box(0,-.02,4.4+k*1.4,w,.05,.06,'#4c5055',.2,WH)
    m.add([(x,y,H) for x,y in P],[(0,1,2,3)],'#c9bfae',0,RF); m.box(0,.1,H,w,.3,.8,c,.3,WH)
    X=[(-w*.33,'#d9c23a','#7a4fa0'),(0,'#c94f5e','#f3e2c9'),(w*.33,'#8c6bb0','#f0c75a')]
    for x,a,b in X:
        m.box(x,-.12,5.4,w*.3,.18,5.6,a,.5,WH); m.box(x-w*.07,-.24,5.6,w*.1,.06,4.6,b,.5,WH); m.lathe(x+w*.06,-.24,7.2,[(.001,0),(1.0,.4),(1.2,1.4),(.7,2.4),(.25,3.0),(.001,3.3)],b,12,.4,WH)
        dtext(m,'सेल',x+w*.05,6.2,1.0,'#ffffff',-.3)
    m.push((-w/2-.1,d/2,4.6),-math.pi/2); m.box(0,0,0,d-1.5,.3,9.4,'#5a5f64',.2,WH); m.box(0,-.2,.2,d-1.9,.1,9,'#d9782a',.5,WH); m.box(0,-.27,.2,d-1.9,.06,2.6,'#7a1f3a',.5,WH); dtext(m,'लखनवी चिकन',0,7.2,1.7,'#ffffff',-.32); dtext(m,'सीधा कारीगर से',0,5.2,1.0,'#5a1f0f',-.32); dtext(m,'हुसैनगंज चौराहा',0,1.5,1.0,'#ffe2a0',-.34); m.pop()
    board(m,'सस्ता बाज़ार',0,3.3,w*.7,1.3,'#d42a35','#ffffff',-.15); flatg=round(w/3)
    m.box(0,.5,0,w,.1,3.3,'#26343a',.85,WH)
    for i in range(flatg+1): m.box(-w/2+i*w/flatg,.4,0,.12,.16,3.3,'#c0c4c8',.4,WH)
    for x in range(4): m.tube((-w/2+3+x*5,.5,H),(-w/2+3+x*5,.5,H+6.5),.1,'#5a5f64',5,.2,WH)
    m.box(-w*.1,.3,H+1.4,w*.75,.25,5,'#777b7e',.2,WH); m.box(-w*.1,.12,H+1.55,w*.75-.3,.1,4.7,'#8b3f86',.5,WH); dtext(m,'मृगनयनी ज्वेलर्स',-w*.1,H+4.6,1.35,'#ffe2a0',.02); dtext(m,'शादी के गहने',-w*.1,H+2.7,.95,'#ffffff',.02)
    solL(m,-w/2,w/2,-.3,d,H)
def showroom(m,w=26,d=14):   # long white building, dark ground floor, bougainvillea
    flat(m,w,d,2,'#e7e5df','#8f938f','#3a474c',signs=(),gf=4.6,fh=3.6,cols=6); 
    m.box(0,-.12,3.4,w,.16,1.3,'#1c1d1f',.4,WH); dtext(m,'अवध कार बाज़ार',-w/4,4.05,.85,'#ffffff',-.28); dtext(m,'एसी सर्विस',w/4,4.05,.75,'#ffffff',-.28)
    for x in (-w/2+1.4,-w/2+8.5,w/2-8,w/2-1.4):
        m.box(x,-.9,0,1.5,.9,.6,'#8a5a3a',0,ST)
        for i in range(26): a,r=rn.random()*6.28,rn.random()**.5; z=.6+rn.random()*2.5; q=.8*(1-(z-1.8)**2/4.5); m.lathe(x+q*r*math.cos(a),-.9+q*r*.7*math.sin(a),z,[(.001,0),(.27,.16),(.001,.42)],['#c22f7a','#d94a94','#4f7f35','#a8245f'][i%4],5,.1,WH)
def hotelb(m,w=20,d=15): 
    H=flat(m,w,d,5,'#6b3129','#e9e5da','#93a5ad',signs=(('होटल लखनवी','#1d2430','#e6d6a8'),),gf=5,fh=3.2,cols=5,clad='#5a271f'); m.box(-w/2+1.4,-.35,0,2.8,.9,H+1.4,'#efece4',.1,WH); m.box(w/2-.9,-.3,0,1.8,.8,H+1.4,'#efece4',.1,WH); m.box(0,-.4,H,w,.9,1.5,'#efece4',.1,WH); dtext(m,'होटल लखनवी',1,H+.75,.95,'#1d3a5a',-.88)
    m.box(0,-2.2,4.4,9,4.0,.35,'#efece4',.2,WH); [m.cyl(x,-3.8,0,.22,.2,4.4,'#efece4',10,.2,WH) for x in (-4,4)]
    for x in (-w/2-3,): m.box(x,6,0,6,12,H*.85,'#ddd9ce',0,PL); [m.lathe(x-1.6+i*1.6,-.08,H*.7,[(.001,0)],'#222222',3) for i in range(0)]
def oldrow(m,w,i,fl=None):
    C=[('#cdb98f','#e6d8b6'),('#d9d3c6','#b9b0a0'),('#c99f86','#ead2c0'),('#b9c0b4','#dfe2d8'),('#d9b56a','#f0dca4'),('#c4b5a4','#e7dccd'),('#a9b7bd','#d9e0e2')][i%7]
    S=[('मिठाई भंडार','#c22f2f','#ffe26a'),('साड़ी घर','#7a1f5a','#ffd6ea'),('मोबाइल शॉप','#1f4fa8','#ffffff'),('कबाब पराठा','#1d1d1f','#ff9a2e'),('दवा खाना','#0f7a4d','#ffffff'),('फोटो स्टूडियो','#20232a','#ffd23f'),('बैग हाउस','#b3561a','#ffffff'),('किताब घर','#234a3a','#f3e6c0'),('जूता महल','#8c1f2f','#ffffff'),('चिकन कुर्ता','#e9e4d6','#2a3f7a'),('लस्सी कॉर्नर','#f0a51f','#5a1f0f'),('टूर ट्रैवल','#1c6f8c','#ffffff'),('चश्मा घर','#5a3a9c','#ffffff')]
    n=max(1,round(w/3.8)); old(m,w,13+i%3,fl or 2+(i*7)%3,C[0],C[1],[S[(i*3+k)%13] for k in range(n)],arch_=i%2==0,balc=[True,False,True,[0,1]][i%4],sh=['ggs','gsg','ggg'][i%3])
def shiv(m):   # half built statue of an armoured rider on a walking horse
    B,D='#8a5a33','#6d4425'
    m.lathe(0,0,0,[(9.0,0),(9.0,.42),(8.6,.46),(8.6,.5)],'#1c1c1e',40,.05,ST)
    for k in range(40):
        a,b=k*math.pi/20,(k+1)*math.pi/20
        if k%2: m.add([(9.03*math.cos(a),9.03*math.sin(a),0),(9.03*math.cos(b),9.03*math.sin(b),0),(9.03*math.cos(b),9.03*math.sin(b),.43),(9.03*math.cos(a),9.03*math.sin(a),.43)],[(0,1,2,3)],'#ece8dc',0,ST)
    m.lathe(0,0,.5,[(8.6,0),(5.2,.02)],'#c98f70',32,0,PV); m.lathe(0,0,.5,[(5.2,0),(5.2,.35),(4.5,.35),(4.5,.7),(3.9,.7),(3.9,1.0),(.001,1.0)],'#d8cfc0',28,.1,ST)
    for k in range(26):   # saffron cloth along the rail
        a,b=k*math.pi/13,(k+1)*math.pi/13; p=lambda t,r,z:(r*math.cos(t),r*math.sin(t),z)
        if k in (6,7,19,20): continue
        m.cyl(8.1*math.cos(a),8.1*math.sin(a),.5,.05,.05,1.15,'#6b6f72',6,.3,WH); q=(a+b)/2
        m.add([p(a,8.1,.62),p(q,8.02,.58),p(b,8.1,.62),p(b,8.1,1.55),p(q,8.16,1.46),p(a,8.1,1.55)],[(0,1,4,5),(1,2,3,4),(5,4,1,0),(4,3,2,1)],'#f2641c' if k%2 else '#e8530f',.1,WH)
        if k%4==1: m.tube(p(a,8.1,1.6),p(a,8.1,3.0),.025,'#7a5a3a',4,0,WD); u=(-math.sin(a),math.cos(a)); x,y,_=p(a,8.1,0); m.add([(x,y,3.0),(x+u[0]*.95,y+u[1]*.95,2.72),(x,y,2.35)],[(0,1,2),(2,1,0)],'#f2641c',.1,WH)
    m.box(0,0,1.4,5.6,2.6,.35,'#2a2a2c',.4,ST); m.box(0,0,1.75,5.0,2.1,2.3,'#17181a',.7,WH); m.box(0,0,4.05,5.5,2.5,.22,'#2a2a2c',.5,ST)
    for s in (-1,1): m.push((0,s*1.06,2.9),0 if s<0 else math.pi); m.add([(.75*math.cos(k*math.pi/8),-.04,.75*math.sin(k*math.pi/8)) for k in range(16)],[tuple(range(16))],'#a9542c',.4,WH); m.add([(.35*math.cos(k*math.pi/8),-.07,.35*math.sin(k*math.pi/8)) for k in range(16)],[tuple(range(16))],'#e0a03a',.5,WH); [m.tube((.36*math.cos(k*math.pi/8),-.06,.36*math.sin(k*math.pi/8)),(.72*math.cos(k*math.pi/8),-.06,.72*math.sin(k*math.pi/8)),.03,'#e0a03a',3,.5,WH) for k in range(16)]; m.pop()
    def loft(P,col=B,n=12):   # P: (x,y,z,rx,rz) rings, the ring plane follows the path
        V=[];F=[]
        for i,(x,y,z,a,b) in enumerate(P):
            q,p=P[min(i+1,len(P)-1)],P[max(i-1,0)]; T=np.array([q[0]-p[0],q[1]-p[1],q[2]-p[2]],float); T/=np.linalg.norm(T); S=np.array([0,1,0.]); S=S-T*T.dot(S); S/=np.linalg.norm(S); U=np.cross(T,S)
            for k in range(n): t=2*math.pi*k/n; V.append(np.array([x,y,z])+S*a*math.cos(t)+U*b*math.sin(t))
        for i in range(len(P)-1):
            for k in range(n): F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
        F.append(tuple(range(n))[::-1]); F.append(tuple(range((len(P)-1)*n,len(P)*n))); 
        m.add(V,F+[f[::-1] for f in F[-2:]],col,.45,WH,True); return
    m.push((0,0,4.27),0,1.12)
    loft([(-1.75,0,2.05,.2,.25),(-1.6,0,2.05,.5,.58),(-1.15,0,2.05,.62,.72),(-.4,0,1.95,.6,.66),(.35,0,1.95,.58,.68),(.95,0,2.12,.52,.68),(1.3,0,2.35,.36,.5)])          # barrel
    loft([(1.0,0,2.35,.34,.6),(1.35,0,2.75,.28,.48),(1.62,0,3.2,.22,.36),(1.78,0,3.55,.19,.28),(1.95,0,3.72,.17,.24)])                                               # neck
    loft([(1.72,0,3.78,.16,.2),(2.0,0,3.7,.19,.25),(2.35,0,3.42,.14,.18),(2.62,0,3.15,.12,.14),(2.7,0,3.05,.08,.1)])                                                   # head
    for s in (-1,1): m.lathe(1.8,s*.13,3.88,[(.07,0),(.08,.1),(.001,.3)],B,6,.4,WH)
    for k in range(9): t=k/8; m.box(1.02+t*.75-.12,0,2.95+t*.95,.3,.09,.34,D,.3,WH)      # mane
    def leg(x,y,J,r=.2): loft([(x+a,y,z,r*f,r*f*1.15) for a,z,f in J],B,8); a,z,_=J[-1]; m.lathe(x+a,y,z-.16,[(.17,0),(.13,.2)],D,8,.4,WH)
    leg(.85,.3,[(0,1.9,1.7),(.05,1.4,1.1),(.02,.95,.75),(0,.5,.55),(.02,.16,.6)]); leg(.95,-.3,[(0,1.9,1.7),(.35,1.55,1.1),(.72,1.35,.75),(.62,.95,.55),(.5,.72,.6)])   # raised foreleg
    leg(-1.35,.32,[(0,1.95,2.2),(-.05,1.4,1.35),(-.28,1.0,.8),(-.2,.55,.58),(-.12,.16,.6)]); leg(-1.2,-.32,[(0,1.95,2.2),(.12,1.4,1.35),(-.02,.95,.8),(.12,.5,.58),(.2,.16,.6)])
    loft([(-1.72,0,2.35,.1,.12),(-2.05,0,2.3,.16,.2),(-2.3,0,1.8,.2,.22),(-2.35,0,1.2,.15,.16),(-2.25,0,.75,.03,.04)],D,8)      # tail
    m.box(-.1,0,2.5,1.15,1.28,.12,'#a56a34',.3,WH); m.box(-.1,.63,1.75,1.0,.06,.8,'#a56a34',.3,WH); m.box(-.1,-.63,1.75,1.0,.06,.8,'#a56a34',.3,WH)
    loft([(-.1,0,2.55,.36,.3),(-.08,0,2.95,.33,.27),(-.05,0,3.4,.42,.31),(-.05,0,3.7,.4,.26),(-.04,0,3.86,.15,.14),(-.02,0,3.98,.13,.13)])     # chest
    m.lathe(0,0,3.92,[(.001,0),(.17,.08),(.21,.26),(.19,.42),(.24,.45),(.2,.6),(.08,.82),(.05,.9),(.001,1.25)],B,12,.5,WH); m.box(.18,0,4.08,.1,.26,.05,D,.3,WH)     # head and helmet
    for s in (-1,1):
        loft([(0,s*.3,2.6,.2,.22),(.35,s*.62,2.35,.18,.2),(.42,s*.72,1.85,.13,.15),(.35,s*.72,1.35,.1,.11)],B,8); m.box(.45,s*.72,1.2,.42,.17,.15,D,.3,WH)
    loft([(0,.42,3.62,.16,.16),(.2,.6,3.2,.12,.12),(.6,.35,3.0,.09,.09)],B,8); loft([(0,-.42,3.62,.16,.16),(-.05,-.68,3.2,.12,.12),(.3,-.75,2.95,.09,.09)],B,8)
    m.tube((.95,-.78,1.2),(-.35,-.72,4.9),.035,D,6,.4,WH); m.lathe(-.4,-.72,4.88,[(.05,0),(.1,.12),(.001,.55)],D,6,.5,WH)
    m.push((-.32,.55,2.9),.15); m.lathe(0,0,0,[(.5,0),(.42,.02)],D,3) if 0 else None; m.pop()
    V=[(-.35-.12*math.sin(k)-.35*t,(-.45+.9*k/5)*(1+.35*t),3.7-1.35*t) for t in (0,.33,.66,1) for k in range(6)]; m.add(V,[(i*6+k,i*6+k+1,i*6+k+7,i*6+k+6) for i in range(3) for k in range(5)]+[(i*6+k+6,i*6+k+7,i*6+k+1,i*6+k) for i in range(3) for k in range(5)],D,.3,WH)      # cloak
    m.pop()
    # tall pole that carries a bronze umbrella over the rider
    m.tube((-3.4,0,.5),(-3.4,0,12.2),.13,'#7d5230',8,.4,WH); p=(-3.4,0,11.2)
    for i in range(1,9): t=i/8; q=(-3.4+3.2*t,0,11.2+.75*math.sin(t*math.pi*.6)); m.tube(p,q,.07,'#7d5230',6,.4,WH); p=q
    m.lathe(p[0],0,10.55,[(1.75,0),(1.7,.12),(1.35,.6),(.75,1.0),(.2,1.18),(.12,1.4)],'#7a4d2c',24,.5,WH,.02); m.lathe(p[0],0,10.5,[(.05,1.2),(1.2,.6),(1.72,.05)],'#5a3820',24,.2,WH)
    for k in range(18): m.lathe(p[0]+1.74*math.cos(k*math.pi/9),1.74*math.sin(k*math.pi/9),10.3,[(.001,0),(.07,.1),(.03,.28)],'#c98a4a',5,.5,WH)
    m.tube((-3.4,0,12.2),(-3.4,0,15.2),.05,'#7d5230',6,.4,WH); V=[(-3.4+2.0*u,.16*math.sin(u*5),15.1-1.3*u*.5*(1)-(1.3-1.3*u)*v) for u in (0,.25,.5,.75,1) for v in (0,1)]; m.add(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)]+[(2*i+2,2*i+3,2*i+1,2*i) for i in range(4)],'#f2641c',.1,WH)
def orange(m,LNx,t,w):   # welcome arch over the whole road
    x,z=LNx.W(t,0); m.push((*L2(x,z),0),LNx.ang(t)-math.pi/2); O='#e8551c'
    for s in (-1,1): m.lathe(s*w/2,0,0,[(.5,0),(.5,.12),(.3,.18),(.3,7.0)],O,12,.3,WH); m.box(s*w/2,0,0,1.6,1.6,.35,'#cfc6b8',0,ST); solL(m,s*w/2-.7,s*w/2+.7,-.7,.7,7)
    for z in (6.0,6.7):
        for y in (-.45,.45): m.box(0,y,z,w+1,.12,.12,O,.3,WH)
    for i in range(int(w/1.2)): a=-w/2+i*1.2; [m.tube((a,y,6.05),(a+1.2,y,6.75) if i%2 else (a+.6,y,6.75),.04,O,4,.2,WH) for y in (-.45,.45)]; m.tube((a,-.45,6.05),(a,.45,6.05),.04,O,4,.2,WH)
    m.box(0,0,6.8,w+1.4,.5,2.5,'#c9461a',.3,WH)
    for s in (0,math.pi):
        m.push((0,0,0),s); m.box(0,-.28,6.95,w+1.1,.06,2.2,O,.45,WH); m.box(0,-.3,8.95,w+1.1,.06,.14,'#ffd23f',.5,WH); m.box(0,-.3,6.95,w+1.1,.06,.14,'#ffd23f',.5,WH)
        dtext(m,'महाराणा प्रताप स्मृति द्वार',0,8.3,1.0,'#ffffff',-.33); dtext(m,'लखनऊ में आपका स्वागत है',0,7.4,.55,'#ffe9b0',-.33)
        for q in (-1,1): m.add([(q*(w/2-1.2)+.62*math.cos(k*math.pi/9),-.33,8.0+.62*math.sin(k*math.pi/9)) for k in range(18)],[tuple(range(18))],'#ffd23f',.6,WH); m.add([(q*(w/2-1.2)+.4*math.cos(k*math.pi/9),-.36,8.0+.4*math.sin(k*math.pi/9)) for k in range(18)],[tuple(range(18))],'#c9461a',.4,WH)
        m.pop()
    m.pop()
def gate_brick(m,w=30):
    for i in range(int(w/3)):
        x=-w/2+1.5+i*3
        if 3<=i<5: continue
        m.box(x,0,0,3,.3,2.3,'#c9b8a4' if i%3 else '#b98d72',0,BR if i%3==0 else PL); m.box(x,0,2.3,3,.42,.12,'#8f7f6d',0,ST); m.box(x-1.5,0,0,.5,.5,2.6,'#a86a4c',0,BR); solL(m,x-1.5,x+1.5,-.2,.2,2.4)
    x0=-w/2+9; 
    for s in (0,1): 
        m.push((x0+s*6,0,0),(1.2 if s else math.pi-1.2)); m.box(1.4,0,.1,2.8,.07,.1,IRN,.3,WH); m.box(1.4,0,2.0,2.8,.07,.1,IRN,.3,WH); [m.box(.15+i*.28,0,.1,.04,.04,2.1+.3*math.sin(i/9*math.pi),IRN,.3,WH) for i in range(10)]; m.pop()
    for (x,s,c) in ((x0-2,'कोचिंग','#ffffff'),(x0+8,'किराये के लिए','#f3e9c8')): m.box(x,-.25,2.6,2.6,.1,1.3,c,.4,WH); dtext(m,s,x,3.25,.5,'#c22f2f',-.32)
m1=None
# =============================================================== file 1: Burlington crossing and Vidhan Sabha Marg
def burl(part):
    setO(*((740,1390) if part else (590,1430))); m=M(); lo,hi=(0,70) if part else (70,999)
    # filled carriageway between the two mapped lanes
    for (Lx,t0,t1,h) in (((LA,10,70,11.5),(LE,10,108,11.5)) if part else ((LA,70,LA.L+6,11.5),)):
        road(m,Lx,t0,t1,h,dash=(-8,-4.6,4.6,8))
    if part: pave(m,(723,1376),44)
    if part: median(m,LA,17,70); median(m,LE,17,106)
    else: median(m,LA,70,112); median(m,LA,124,140); median(m,LA,150,234)
    for s in (-1,1):
        if part: paths(m,LA,16,70,11.5,16.4,s); paths(m,LE,16,106,11.5,16.4,s)
        else: paths(m,LA,70,236,11.5,16.4,s)
    def bl(Lx,t,side,fn,off=16.6,**k):
        if (part==1)==(Lx is LE or t<70): place(m,Lx,t,side*off,fn,**k)
    # ---- crossing: patterned house and the arched row (north east)
    bl(LE,21,-1,lambda m:patt(m,14,12)); bl(LE,33.2,-1,lambda m:arcs(m,9.6,12)); bl(LE,43.2,-1,lambda m:arcs(m,9.6,12,('कंपनी रजिस्ट्रेशन','#1c4fa0','#ffffff'),('फोटोकॉपी • प्रिंट','#e0a21a','#1b1b1d'),'#cfcac0','#e8e2d4')); 
    bl(LE,55,-1,lambda m:oldrow(m,12.5,4,3)); bl(LE,69,-1,lambda m:old(m,14,13,3,'#e9d9d3','#c98f86',(('ब्यूटी पार्लर','#d62f5f','#ffffff'),('नमकीन','#f0a51f','#5a1f0f'),('जूते चप्पल','#8c1f2f','#ffffff'),('चाय नाश्ता','#1d1d1f','#ffb03a')),arch_=True)); bl(LE,90,-1,lambda m:colonial(m,26,13,'#d9c7a2','#f0e4c4',2,(('पुस्तक भवन','#234a3a','#f3e6c0'),('वस्त्रालय','#7a1f5a','#ffd6ea'),('घड़ी साज़','#20232a','#ffd23f'))))
    bl(LE,28,1,lambda m:screen(m)); bl(LE,48,1,lambda m:oldrow(m,15,1)); bl(LE,64,1,lambda m:oldrow(m,13,3)); bl(LE,79,1,lambda m:oldrow(m,14,6)); bl(LE,94,1,lambda m:oldrow(m,13,2))
    # ---- west of the crossing
    bl(LA,28,1,lambda m:lowoff(m)); bl(LA,56,1,lambda m:colonial(m,32,13,signs=(('पुराना लखनऊ रेस्टोरेंट','#1d3f2c','#f3e6c0'),('चिकन एम्पोरियम','#20409a','#ffffff'),('मिठाई वाले','#c9302c','#ffe26a')),aw=((1,'#2a5fc0'),(2,'#2a5fc0'),(6,'#c9b98f'))))
    bl(LA,79.5,1,lambda m:oldrow(m,12,0,3)); bl(LA,101,1,lambda m:colonial(m,28,13,'#dfe0da','#f6f4ea',2,(('अवध बैंड बाजा','#b3271f','#ffd76a'),('सूट साड़ी','#7a1f5a','#ffd6ea'),('बर्तन भंडार','#8a5a1f','#ffffff')),((2,'#c94f3a'),))); bl(LA,124,1,lambda m:oldrow(m,14,5))
    bl(LA,176,1,lambda m:oldrow(m,14,4,3)); bl(LA,196,1,lambda m:colonial(m,22,13,'#d9b878','#f0e0b8',1,(('हलवाई','#c9302c','#ffe26a'),('कपड़ा मार्केट','#20409a','#ffffff')),((3,'#2a5fc0'),))); bl(LA,216,1,lambda m:oldrow(m,14,6,3))
    bl(LA,27,-1,lambda m:redcorner(m)); bl(LA,45.5,-1,lambda m:hotelw(m)); bl(LA,59.5,-1,lambda m:oldrow(m,13,2,3)); bl(LA,74,-1,lambda m:oldrow(m,14,1,4)); bl(LA,88.5,-1,lambda m:oldrow(m,13,6)); bl(LA,102,-1,lambda m:oldrow(m,12,3,3))
    bl(LA,134,-1,lambda m:oldrow(m,14,5,3)); bl(LA,150,-1,lambda m:flat(m,15,13,4,'#c9ced2','#5d6a72','#4f7f96',(('टूर ट्रैवल','#1c6f8c','#ffffff'),('बीमा ऑफिस','#f0a51f','#1b1b1d')))); bl(LA,166,-1,lambda m:oldrow(m,14,0,3)); bl(LA,181,-1,lambda m:oldrow(m,14,4)); bl(LA,197,-1,lambda m:oldrow(m,14,1,3)); bl(LA,213,-1,lambda m:oldrow(m,13,2))
    # Cantonment Road: pump, tall flats
    if part: place(m,LS,52,-12.5,pump); place(m,LS,62,17,hirise)
    # ---- street furniture
    P='#8f3f63'
    for t in range(24,232,26):
        if t not in (128,): x,z=LA.W(t,0); 
        if (t<70)!=(part==1): continue
        if 112<t<124 or 140<t<150: continue
        twin(m,*L2(x,z),LA.ang(t),poster=['#8f3f63','#2f5a8c','#b3561a'][t%3]); m.st
    for t in (30,56,82) if part else (): x,z=LE.W(t,0); twin(m,*L2(x,z),LE.ang(t),poster='#2f5a8c')
    for (Lx,t,o,a,arm) in ((LA,16,-12.6,1,6),(LE,16,-12.6,1,6),(LS,17,-12.5,1,4.5),(LN,14,-11.5,1,4.5)) if part else ():
        x,z=Lx.W(t,o); signal(m,*L2(x,z),Lx.ang(t)+math.pi/2,arm,red=Lx in (LA,LE)); solW([(x-.25,z-.25),(x+.25,z-.25),(x+.25,z+.25),(x-.25,z+.25)],6)
    def bar(Lx,t,o,da=0):
        x,z=Lx.W(t,o); m.push((*L2(x,z),0),Lx.ang(t)-math.pi/2+da); stand(m); solL(m,-1.15,1.15,-.3,.3,1.3); m.pop()
    for a in ((LA,114,.6,.2),(LA,122,0,-.15)) if not part else ((LA,15.5,-1.3,.1),(LA,16,1.2,-.1),(LE,15.5,1.3,.12),(LE,15.5,-1.4,0),(LA,17,13.4,.6),(LE,13,-13.2,.5)) : bar(*a)
    if not part: x,z=LA.W(188,-6); gantry(m,*L2(x,z),LA.ang(188)-math.pi/2,12.4,(('चारबाग स्टेशन','Charbagh Station','2',0),('लाल कुआँ','Lal Kuan','1',-.75),('शिवाजी मार्ग','Shivaji Marg','.5',-math.pi/2)),'प्रान्तीय खण्ड, लोक निर्माण विभाग, लखनऊ')
    if not part: orange(m,LA,236,27)
    for (Lx,t,o) in ((LA,33,13.4),(LA,95,-13.4),(LA,171,-13.2),(LE,62,-13.3)):
        if (Lx is LE or t<70)!=(part==1): continue
        x,z=Lx.W(t,o); epanel(m,*L2(x,z),Lx.ang(t)+(math.pi if o>0 else 0))
    for (t,o) in ((68,-14.6),(190,14.8),(112,14.7)):
        if (t<70)!=(part==1): continue
        x,z=LA.W(t,o); poleT(m,*L2(x,z),LA.ang(t)+(math.pi if o>0 else 0))
    x,z=LA.W(131,17.5); hoarding(m,*L2(x,z),LA.ang(131)+math.pi*.72,10,5,8,'#1d7a4a',((('अवध घी'),0,.62,1.5,'#ffffff'),('शुद्धता का स्वाद',0,.28,.8,'#ffe26a'))) if 0 else None
    for t in (30,32.5,20) if part else (): tr(t,LA,13.8 if t!=20 else 14.4,1.6)
    for (Lx,t,o,s) in ((LN,26,-14,2.0),(LN,36,-13.5,1.8),(LN,46,-14,2.1),(LN,30,14,1.9),(LN,42,14,2.0),(LS,30,-14,1.7),(LS,26,13.5,1.9),(LS,42,14,2.1),(LS,80,14,1.8),(LA,140,14,1.6),(LA,66,-13.8,1.2),(LA,165,14,1.7),(LE,60,13.6,1.4),(LE,22,14,1.5)) if part else (): tr(t,Lx,o,s)
    finish('burl' if part else 'vsm',m)
# =============================================================== file 2: Husainganj chowk and Motilal Nehru Marg
def husg():
    setO(450,1550); m=M(); cx,cy=L2(*HC)
    m.lathe(cx,cy,.02,[(23.5,0),(.001,0)],'#ffffff',40,0,21)
    m.push((cx,cy,0),LA.ang(230)+math.pi); shiv(m); m.pop(); solW([(HC[0]+9*math.cos(k*math.pi/6),HC[1]+9*math.sin(k*math.pi/6)) for k in range(12)],6)
    road(m,LC,2,LC.L,10,.02,(-5.4,5.4))
    pave(m,HC,46,23.6)
    median(m,LC,10,96); median(m,LC,108,LC.L-3)
    for s in (-1,1): paths(m,LC,6,LC.L-1,10,14.8,s)
    def atc(ang,r,fn): x,z=HC[0]+r*math.cos(ang),HC[1]+r*math.sin(ang); m.push((*L2(x,z),0),math.atan2(-math.cos(ang),-math.sin(ang))); fn(m); m.pop()   # looks at the chowk
    def bl(t,side,fn,off=15.0): place(m,LC,t,side*off,fn)
    atc(-1.95,31,lambda m:glassy(m)); atc(2.66,37,lambda m:domed(m)); atc(.28,33,lambda m:oldrow(m,14,4,3)); atc(.78,34,lambda m:flat(m,15,12,4,'#a8443a','#ece6dc','#40525c',(('लखनऊ लॉज','#1d2430','#ffd76a'),('ढाबा','#c9302c','#ffffff')))) 
    bl(39,-1,lambda m:greyst(m)); bl(62,-1,lambda m:hotelb(m)); bl(90,-1,lambda m:showroom(m)); bl(112,-1,lambda m:oldrow(m,14,1,3)); bl(128,-1,lambda m:oldrow(m,14,3)); bl(144,-1,lambda m:oldrow(m,14,0,3)); bl(160,-1,lambda m:oldrow(m,14,5)); bl(177,-1,lambda m:oldrow(m,15,2,3))
    bl(48,1,lambda m:oldrow(m,14,6,3)); bl(64,1,lambda m:oldrow(m,14,4)); bl(82,1,lambda m:grid9(m)); bl(99,1,lambda m:beige(m)); bl(124,1,lambda m:gate_brick(m)); bl(150,1,lambda m:old(m,15,13,2,'#e6e4dc','#c3b9a6',(('नर्सिंग होम','#ffffff','#c22f2f'),('पैथोलॉजी','#1f7a8c','#ffffff'),('मेडिकल','#0f7a4d','#ffffff'),('चाय','#b3271f','#ffe26a')))); bl(168,1,lambda m:oldrow(m,15,1,3))
    for t in range(18,int(LC.L)-4,25): 
        if not 95<t<109: x,z=LC.W(t,0); twin(m,*L2(x,z),LC.ang(t),poster=['#8f3f63','#b3561a','#2f5a8c'][t%3])
    x,z=LC.W(75,13.6); hoarding(m,*L2(x,z),LC.ang(75)-math.pi/2,9,5,6.5,'#5a2436',(('रंग महल',0,.68,1.4,'#ffd86b'),('दीपावली ऑफर',0,.36,.95,'#ffffff')))
    x,z=LC.W(LC.L-14,-1.0*0); 
    for (a,r,d) in ((-.62,21.5,0),(-.4,21.5,0),(2.9,22,0),(1.25,22.5,0),(.95,22,0)): pass
    for (t,o,d) in ((7,-1.5,.1),(7,1.6,-.1),(98,.4,.2),(106,-.2,-.2)): x,z=LC.W(t,o); m.push((*L2(x,z),0),LC.ang(t)-math.pi/2+d); stand(m); solL(m,-1.15,1.15,-.3,.3,1.3); m.pop()
    for (t,o) in ((30,12.4),(105,-12.4)): x,z=LC.W(t,o); epanel(m,*L2(x,z),LC.ang(t)+(math.pi if o>0 else 0))
    x,z=LC.W(55,-13.4); poleT(m,*L2(x,z),LC.ang(55))
    for (t,o,s) in ((57,-12.4,1.5),(68,-12.4,1.6),(116,12.3,2.2),(126,12.4,2.0),(136,12.3,2.2),(150,-12.6,1.4),(24,12.4,1.5),(176,12.4,1.7)): tr(t,LC,o,s)
    finish('husg',m)
import sys as _s,os as _o
w=_o.environ.get('ONLY','')
if w in('','burl'): burl(1)
if w in('','vsm'): burl(0)
if w in('','husg'): husg()
for Lx,n in ((LA,'LA'),(LE,'LE'),(LS,'LS'),(LN,'LN'),(LC,'LC')): print(n,round(Lx.L,1),Lx.P)
json.dump([[round(c,2) for c in t] for t in T_ if free(t[:2],1.0)],open('/home/claude/bl/cb1_trees.json','w')); print(len(T_),open('/home/claude/bl/cb1_trees.json').read()[:200])
