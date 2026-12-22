import sys; sys.argv=[sys.argv[0]]; sys.path.insert(0,'/home/claude/bl')
exec(open('/home/claude/bl/chhota.py').read().split("def hall(m):")[0])
exec("def weather"+open('/home/claude/bl/imam.py').read().split("def weather")[1].split("\ndef ")[0])
# Asfi Masjid: broad plinth with a sweep of steps, eleven arches with green doors, tall central arch with slim turrets, three ribbed
# onion domes, two eight sided minarets with balconies, arcaded sides and domed corner pavilions. Front looks to -y.
C1,C2,TR='#ead6ae','#dcc598','#f7ead0'; DM,DG,MN,MN2='#d2c4a4','#978669','#e0bb90','#c99c70'; GRN,BRK='#2f6f5c','#3a2b1f'
WT,WT2,GY=C1,TR,'#b9a582'      # parapet helper uses these
def bz(m,x,y,z,r,h=None): rdome(m,x,y,z,r,ON,DM,DG,24,.12,.13); finial(m,x,y,z+r*1.47,r*.72,'#6b5636',.95,.4,False)
def small(m,x,y,z,r): rdome(m,x,y,z,r,ON[::2]+[ON[-1]],DM,DG,8,.1,.12); m.lathe(x,y,z+r*1.45,[(r*.2,0),(r*.1,r*.3),(r*.16,r*.5),(.001,r*1.1)],'#6b5636',5,.3,WH)
def octo(m,x,y,z,h,r0,r1,rows,col,back='#a88560'):   # tapering eight sided shaft with blind arches on each face
    n=8; H=0
    for (hh,ow,oh,open_) in rows:
        a0=r0+(r1-r0)*H/h; a1=r0+(r1-r0)*(H+hh)/h
        for k in range(n):
            t0,t1=(k-.5)*math.pi/4,(k+.5)*math.pi/4; f=lambda t,R,q:(x+R*math.cos(t),y+R*math.sin(t),z+H+q)
            A,B,C_,D_=f(t0,a0,0),f(t1,a0,0),f(t1,a1,hh),f(t0,a1,hh); m.add([A,B,C_,D_],[(0,1,2,3)],col,0,WH)
            L=lambda u,v,o=0:tuple((A[i]*(1-u)+B[i]*u)*(1-v)+(D_[i]*(1-u)+C_[i]*u)*v+(math.cos(k*math.pi/4)*o if i==0 else math.sin(k*math.pi/4)*o if i==1 else 0) for i in range(3))
            p=[(.5-ow/2,.12),(.5+ow/2,.12),(.5+ow/2,.12+oh*.62),(.5+ow*.28,.12+oh*.88),(.5,.12+oh),(.5-ow*.28,.12+oh*.88),(.5-ow/2,.12+oh*.62)]
            m.add([L(u,v,.03) for u,v in p],[tuple(range(7))],BRK if open_ else back,0,WH)
            fr=[(.5+(u-.5)*1.32,.12+(v-.12)*1.1-(.03 if v<.13 else 0)) for u,v in p]; V=[L(u,v,.12) for u,v in p]+[L(u,v,.12) for u,v in fr]; m.add(V,[(i,7+i,7+(i+1)%7,(i+1)%7) for i in range(7)],TR if not open_ else MN2,0,WH)
        H+=hh
def balcony(m,x,y,z,r,h=1.0):
    m.lathe(x,y,z-1.3,[(r,0),(r*1.12,.35),(r*1.18,.55),(r*1.42,1.0),(r*1.46,1.3),(r*1.46,1.42),(r*.9,1.42)],MN2,8,0,WH,0,False)
    for k in range(8):
        a,b=(k-.5)*math.pi/4+.3927*0,(k+.5)*math.pi/4; R=r*1.42; p,q=(x+R*math.cos(a),y+R*math.sin(a)),(x+R*math.cos(b),y+R*math.sin(b)); L=math.dist(p,q); m.push((*p,z+.1),math.atan2(q[1]-p[1],q[0]-p[0])); m.box(L/2,0,h-.14,L,.16,.14,MN,0,WH); m.box(L/2,0,.0,L,.1,.3,MN,0,WH)
        for i in range(5): m.box((i+.5)*L/5,0,.25,.12,.1,h-.35,MN,0,WH)
        m.box(0,0,0,.26,.26,h+.15,MN2,0,WH); m.pop()
def ominar(m,x,y):
    octo(m,x,y,0,10.5,4.3,3.9,[(5.2,.5,.66,0),(5.3,.5,.66,0)],C1); m.lathe(x,y,-4.6,[(4.7,0),(4.5,4.6)],C2,8,0,WH,0,False); balcony(m,x,y,11.4,3.7)
    octo(m,x,y,11.4,13.4,3.35,2.95,[(4.4,.42,.66,0),(4.5,.42,.66,0),(4.5,.42,.66,0)],MN); balcony(m,x,y,25.6,2.95)
    octo(m,x,y,25.6,12.4,2.7,2.35,[(4.1,.42,.66,0),(4.1,.42,.66,0),(4.2,.42,.66,0)],MN); balcony(m,x,y,38.9,2.4)
    m.lathe(x,y,38.9,[(2.1,0),(2.1,.7)],MN,8,0,WH,0,False)
    for k in range(8): a=k*math.pi/4; m.push((x+1.75*math.cos(a),y+1.75*math.sin(a),39.4),a+math.pi/2); m.box(0,0,0,.42,.42,3.3,MN,0,WH); m.pop()
    for k in range(8):
        a,b=k*math.pi/4,(k+1)*math.pi/4; p,q=(x+1.75*math.cos(a),y+1.75*math.sin(a)),(x+1.75*math.cos(b),y+1.75*math.sin(b)); L=math.dist(p,q); m.push((*p,41.6),math.atan2(q[1]-p[1],q[0]-p[0])); A=arch(L-.3,1.0,'cusp',3); V=[(L/2+u,-.12,v) for u,v in A]+[(L/2+u,-.12,1.5) for u,v in A]; kk=len(A); m.add(V,[(i,i+1,kk+i+1,kk+i) for i in range(kk-1)]+[(kk+i,kk+i+1,i+1,i) for i in range(kk-1)],MN,0,WH); m.pop()
    m.lathe(x,y,43.0,[(1.9,0),(2.65,-.1),(2.7,.06),(1.95,.35),(1.9,.6)],MN2,16,0,WH); rdome(m,x,y,43.5,1.95,ON,DM,DG,14,.1,.1); finial(m,x,y,46.3,2.0,'#6b5636',1,.4,False)
def corner(m,x,y):   # two storey eight sided pavilion with a ribbed cap
    octo(m,x,y,0,4.6,4.5,4.4,[(4.6,.5,.7,1)],C1); m.lathe(x,y,4.5,[(4.4,0),(4.95,.15),(4.95,.35),(4.0,.36)],C2,8,0,WH,0,False); balcony(m,x,y,5.0,3.35,.9)
    for k in range(8): a=(k+.5)*math.pi/4; m.lathe(x+3.0*math.cos(a),y+3.0*math.sin(a),4.8,[(.36,0),(.36,.3),(.24,.45),(.22,2.9),(.38,3.2),(.38,3.4)],TR,8,0,WH)
    for k in range(8):
        a,b=(k-.5)*math.pi/4,(k+.5)*math.pi/4; p,q=(x+3*math.cos(a),y+3*math.sin(a)),(x+3*math.cos(b),y+3*math.sin(b)); L=math.dist(p,q); m.push((*p,7.4),math.atan2(q[1]-p[1],q[0]-p[0])); A=arch(L-.5,.8,'cusp',3); V=[(L/2+u,-.1,v) for u,v in A]+[(L/2+u,-.1,1.5) for u,v in A]; kk=len(A); m.add(V,[(i,i+1,kk+i+1,kk+i) for i in range(kk-1)]+[(kk+i,kk+i+1,i+1,i) for i in range(kk-1)],TR,0,WH); m.pop()
    m.lathe(x,y,8.8,[(3.2,0),(4.1,-.1),(4.15,.1),(3.3,.4),(3.2,.7)],C2,16,0,WH); rdome(m,x,y,9.4,3.05,ON,DM,DG,18,.1,.1); finial(m,x,y,13.8,2.7,'#6b5636',1,.4,False)
@lm('asfi',-1768,-1826,-8)
def asfi(m):
    PZ=4.6; A_,B_=46,26
    m.box(0,0,0,2*A_,2*B_,PZ,C2,0,WH); m.box(0,0,PZ,2*A_,2*B_,.05,'#d9a98c',0,PV)
    # arcades around the plinth
    for (p,q) in (((A_,-B_+4),(A_,B_)),((A_,B_),(-A_,B_)),((-A_,B_),(-A_,-B_+4))):
        L=math.dist(p,q); n=round(L/4.2); w=L/n; m.push((*p,0),math.atan2(q[1]-p[1],q[0]-p[0]))
        for i in range(n): bay(m,(i+.5)*w,0,w,PZ-.6,w*.56,3.0,'round',C1,BRK,.5,-.45,.15,0,WH,WH,TR,3)
        m.add([(0,-.45,PZ-.6),(L,-.45,PZ-.6),(L,-.45,PZ),(0,-.45,PZ)],[(0,1,2,3)],C1,0,WH); m.box(L/2,-.5,PZ-.02,L,.8,.2,TR,0,WH)
        ppt(m,0,L,-.45,PZ+.15,1.0,1.1); m.pop()
    # steps, wider toward the ground
    for k in range(17): m.box(0,-B_-.25-k*.5,0,70+k*.55,.5,PZ-.27*(k+1)+.02,'#dcb9a0' if k%2 else '#e6c8ae',0,ST)
    for s in (-1,1): corner(m,s*(A_-3.2),-B_+1.2)
    # ablution tank on the terrace
    for (x,y,w,d) in ((0,-22.3,10,.5),(0,-15.7,10,.5),(-4.75,-19,.5,6.1),(4.75,-19,.5,6.1)): m.box(x,y,PZ+.05,w,d,.42,'#efe3cc',0,ST)
    m.add([(-4.5,-22,PZ+.3),(4.5,-22,PZ+.3),(4.5,-16,PZ+.3),(-4.5,-16,PZ+.3)],[(0,1,2,3)],'#7fd9b0',0,31)
    # prayer hall
    m.push((0,8,PZ)); W2,D2,H=42,12,11; y=-D2
    n=5; x0=7.4; bw=(W2-3.2-x0)/n
    for s in (-1,1):
        for i in range(n):
            x=s*(x0+(i+.5)*bw); bay(m,x,0,bw,7.6,3.7,5.9,'cusp',C1,GRN,.9,y,0,0,WH,WD,TR,9)
            for t in (-.9,0,.9): m.box(x+t,y+.8,0,.07,.06,5.0,'#1f4f41',0,WD)
            m.box(x,y+.8,3.7,3.4,.06,.09,'#1f4f41',0,WD); m.lathe(x,y-.05,6.5,[(.001,0),(.3,.3),(.001,.6)],TR,6,0,WH)
        a,b=sorted((s*x0,s*W2)); m.box((a+b)/2,y-.02,0,.01,.01,.01,C1,0,WH); quad(m,a,b,7.6,H,y,C1); m.box((a+b)/2,y-.12,7.7,b-a,.3,.2,TR,0,WH); m.box((a+b)/2,y-.3,10.0,b-a,.8,.24,C2,0,WH)
        k=round((b-a)/1.05)
        for i in range(k): u=a+(i+.5)*(b-a)/k; m.add([(u-.34,y-.03,8.1),(u+.34,y-.03,8.1),(u+.34,y-.03,9.1),(u,y-.03,9.6),(u-.34,y-.03,9.1)],[(0,1,2,3,4)],'#bfa273',0,WH)
        for i in range(n+1): m.box(s*(x0+i*bw),y-.08,0,.4,.26,7.6,TR,0,WH)
        quad(m,*sorted((s*(W2-3.2),s*W2)),0,7.6,y,C1)
        ppt(m,a+.2 if s>0 else a+3.6,b-3.6 if s>0 else b-.2,y+.35,H,2.3,1.55)
        for i in range(8): small(m,s*(x0+2+i*3.9),y+2.6,H,.75) if 0 else None
    for (p,q) in (((W2,-D2),(W2,D2)),((W2,D2),(-W2,D2)),((-W2,D2),(-W2,-D2))): wall(m,p,q,0,[(7.6,.5,.74,'round',.6),(3.4,0,0,'rect',0)],C1,WH,bw=6,trim=TR,back=BRK)
    m.push((W2-.35,0,0),math.pi/2); ppt(m,-D2+3,D2-.4,0,H,2.3,1.6); m.pop(); m.push((-W2+.35,0,0),math.pi/2); ppt(m,-D2+3,D2-.4,0,H,2.3,1.6); m.pop(); ppt(m,-W2+1,W2-1,D2-.4,H,2.3,1.6)
    m.box(0,0,H-.05,2*W2,2*D2,.1,'#c9b48c',0,WH)
    # central portal
    yp=y-1.6; bay(m,0,0,13.6,14.6,9.0,11.4,'cusp',C1,C2,2.6,yp,0,0,WH,WH,TR,11); m.push((0,yp+1.75,0)); bay(m,0,0,6.2,8.6,4.0,6.6,'cusp',C1,GRN,.8,0,0,0,WH,WD,TR,9); m.pop()
    for s in (-1,1):
        for z in (1.0,4.4,7.8): bay(m,s*5.55,z,2.0,3.1,1.15,2.3,'round',C1,C2,.18,yp-.14,.3,0,WH,WH,TR,3)
        m.push((s*6.8,yp,0),s*math.pi/2); quad(m,min(0,s*1.7),max(0,s*1.7),0,17.4,0,C1); m.pop()
        for u in (6.3,7.6):
            m.lathe(s*u,yp-.1,0,[(.75,0),(.75,1.0),(.52,1.2),(.5,17.2),(.85,17.7),(.85,17.9),(.45,18),(.42,20.2),(.95,20.6),(.95,20.8),(.001,20.8)],C1 if u<7 else C2,8,0,WH) if u<7 else None
        for k in range(6): a=k*math.pi/3; m.cyl(s*6.3+.7*math.cos(a),yp-.1+.7*math.sin(a),20.8,.1,.09,1.4,TR,4,0,WH)
        small(m,s*6.3,yp-.1,22.3,.95)
        m.box(s*6.8,yp+1.6,H,.6,3.2,6.4,C1,0,WH)
    quad(m,-6.8,6.8,14.6,17.4,yp,C1); m.box(0,yp-.15,14.5,13.6,.4,.24,TR,0,WH); m.box(0,yp-.3,17.3,14.2,.9,.25,C2,0,WH)
    for i in range(12): u=-6+i*1.09; m.add([(u-.36,yp-.03,15.0),(u+.36,yp-.03,15.0),(u+.36,yp-.03,16.2),(u,yp-.03,16.8),(u-.36,yp-.03,16.2)],[(0,1,2,3,4)],'#bfa273',0,WH)
    m.box(0,yp+1.6,17.2,13.6,3.2,.2,'#c9b48c',0,WH); ppt(m,-6,6,yp+.3,17.5,1.9,1.3); m.add([(-6.8,yp+3.2,H),(6.8,yp+3.2,H),(6.8,yp+3.2,17.4),(-6.8,yp+3.2,17.4)],[(3,2,1,0)],C1,0,WH)
    # domes on arcaded drums
    for x,r in ((0,7.4),(-23,6.1),(23,6.1)):
        for k in range(16): a=k*math.pi/8; m.push((x,1.5,H),a); bay(m,0,0,2*r*1.08*math.tan(math.pi/16)*1.02,r*.5,1.3,r*.36,'round',C1,'#8a7250',.3,-r*1.08,.2,0,WH,WH,TR,3); m.pop()
        m.cyl(x,1.5,H+r*.5,r*1.14,r*1.1,.5,TR,32,0,WH); m.cyl(x,1.5,H+r*.5+.5,r*1.0,r*.98,.6,C2,32,0,WH); bz(m,x,1.5,H+r*.5+1.0,r)
    m.pop()
    for s in (-1,1): m.push((0,0,PZ)); ominar(m,s*43.2,-5.5); m.pop()
reset(); x,z_,fn=LM['asfi']; m=fn(); weather(m,lambda x,y:True); o=m.obj('asfi'); e=export(o,True,.42); e['x'],e['z']=x,z_
json.dump(e,open('/home/claude/game/data/lm_asfi.json','w')); print('asfi',e['n'],e['t'],os.path.getsize('/home/claude/game/data/lm_asfi.json')//1024,'KB')
