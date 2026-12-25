# sculpting kit: signed distance shapes -> mesh -> unwrap -> baked colour, roughness and normal pictures -> skinned GLB
import numpy as np, numba as nb, json, struct, math, io
from skimage.measure import marching_cubes
import fast_simplification, xatlas, cv2, os
LOD=float(os.environ.get('LOD','1'));HAIR=float(os.environ.get('HAIR','1'));TEX=int(os.environ.get('TEX','2048'))   # lighter copies of the same sculpture for crowds and phones
J=nb.njit
@J(fastmath=True)
def h3(x,y,z):
    n=(x*374761393+y*668265263+z*1274126177)&0x7fffffff; n=((n^(n>>13))*1274126177)&0x7fffffff; return ((n^(n>>16))&0xffff)/65535.0
@J(fastmath=True)
def vn(x,y,z):
    i=int(math.floor(x)); j=int(math.floor(y)); k=int(math.floor(z)); x-=i;y-=j;z-=k; x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z); r=0.
    for a in range(2):
        for b in range(2):
            for c in range(2): r+=h3(i+a,j+b,k+c)*(x if a else 1-x)*(y if b else 1-y)*(z if c else 1-z)
    return r
@nb.njit(parallel=True,fastmath=True)
def _fbm(P,oc):
    R=np.zeros(len(P),np.float32)
    for i in nb.prange(len(P)):
        a=.5;f=1.;s=0.;t=0.
        for o in range(oc): s+=a*vn(P[i,0]*f+o*17.3,P[i,1]*f+o*5.1,P[i,2]*f+o*9.7);t+=a;a*=.5;f*=2.03
        R[i]=s/t
    return R
def fbm(P,f=1.,oc=4,off=0.): return _fbm((P*np.asarray(f,float)+off).astype(np.float64),oc)
def ridge(P,f=1.,oc=3,off=0.): return 1-np.abs(fbm(P,f,oc,off)*2-1)     # bright thin lines
@nb.njit(parallel=True,fastmath=True)
def _wor(P):
    R=np.zeros((len(P),2),np.float32)
    for q in nb.prange(len(P)):
        i=int(math.floor(P[q,0]));j=int(math.floor(P[q,1]));k=int(math.floor(P[q,2]));a=9.;b=9.
        for x in range(i-1,i+2):
            for y in range(j-1,j+2):
                for z in range(k-1,k+2):
                    d=(x+h3(x,y,z)-P[q,0])**2+(y+h3(x+91,y,z)-P[q,1])**2+(z+h3(x,y+57,z)-P[q,2])**2
                    if d<a: b=a;a=d
                    elif d<b: b=d
        R[q,0]=math.sqrt(a);R[q,1]=math.sqrt(b)
    return R
def worley(P,f=1.): return _wor((P*np.asarray(f,float)).astype(np.float64))
# ---- shapes: rows of 20 numbers: type, op(0 add,1 cut), k, then values
@nb.njit(parallel=True,fastmath=True)
def _sdf(P,S):
    R=np.empty(len(P),np.float32)
    for i in nb.prange(len(P)):
        d=1e3
        for s in range(len(S)):
            t=int(S[s,0]);k=S[s,2];x=P[i,0]-S[s,3];y=P[i,1]-S[s,4];z=P[i,2]-S[s,5]
            if t==0:   # round cone a, b, ra, rb
                bx=S[s,6]-S[s,3];by=S[s,7]-S[s,4];bz=S[s,8]-S[s,5];l=bx*bx+by*by+bz*bz+1e-12;u=(x*bx+y*by+z*bz)/l;u=0. if u<0 else (1. if u>1 else u)
                e=math.sqrt((x-bx*u)**2+(y-by*u)**2+(z-bz*u)**2)-(S[s,9]*(1-u)+S[s,10]*u)
            else:
                a=x*S[s,9]+y*S[s,10]+z*S[s,11];b=x*S[s,12]+y*S[s,13]+z*S[s,14];c=x*S[s,15]+y*S[s,16]+z*S[s,17]
                if t==1:
                    k0=math.sqrt((a/S[s,6])**2+(b/S[s,7])**2+(c/S[s,8])**2);k1=math.sqrt((a/S[s,6]**2)**2+(b/S[s,7]**2)**2+(c/S[s,8]**2)**2);e=k0*(k0-1)/(k1+1e-9)
                else:
                    q=S[s,18];a=abs(a)-S[s,6]+q;b=abs(b)-S[s,7]+q;c=abs(c)-S[s,8]+q;e=math.sqrt(max(a,0)**2+max(b,0)**2+max(c,0)**2)+min(max(a,max(b,c)),0.)-q
            if S[s,1]==0:
                h=max(k-abs(d-e),0.)/k if k>0 else 0.; d=min(d,e)-h*h*k*.25
            else:
                e=-e; h=max(k-abs(d-e),0.)/k if k>0 else 0.; d=max(d,e)+h*h*k*.25
        R[i]=d
    return R
def rot(rx=0,ry=0,rz=0):
    a,b,c=[math.radians(v) for v in(rx,ry,rz)];X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);return Z@Y@X
class Shape:
    def __init__(s): s.r=[]
    def cone(s,a,b,ra,rb=None,k=.05,cut=0): s.r.append([0,cut,k,*a,*b,ra,ra if rb is None else rb]+[0]*9); return s
    def line(s,pts,rs,k=.05,cut=0):
        for a,b,x,y in zip(pts,pts[1:],rs,rs[1:]): s.cone(a,b,x,y,k,cut)
        return s
    def ell(s,c,r,R=None,k=.05,cut=0): M=np.eye(3) if R is None else np.asarray(R).T; s.r.append([1,cut,k,*c,*r,*M.ravel(),0,0]); return s
    def box(s,c,r,R=None,k=.02,cut=0,q=.01): M=np.eye(3) if R is None else np.asarray(R).T; s.r.append([2,cut,k,*c,*r,*M.ravel(),q,0]); return s
    def both(s,f):   # the same on both sides
        n=len(s.r); f(s,1); f(s,-1); return s
    def __call__(s,P): return _sdf(np.ascontiguousarray(P,np.float64),np.array(s.r,np.float64))
def mesh(f,lo,hi,step,tris):
    tris=int(tris*LOD)
    lo=np.array(lo,float);hi=np.array(hi,float);n=np.ceil((hi-lo)/step).astype(int)+1
    ax=[lo[i]+np.arange(n[i])*step for i in range(3)];V=np.empty(n,np.float32)
    for i in range(0,n[0],24):
        g=np.stack(np.meshgrid(ax[0][i:i+24],ax[1],ax[2],indexing='ij'),-1).reshape(-1,3);V[i:i+24]=f(g).reshape(-1,n[1],n[2])
    v,t,_,_=marching_cubes(V,0,spacing=(step,)*3);v=v+lo
    # keep only big pieces
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
    A=sp.coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),shape=(len(v),)*2);m,l=cc(A,False);c=np.bincount(l);keep=c[l]>max(60,c.max()*.02);t=t[keep[t[:,0]]]
    u,iv=np.unique(t,return_inverse=True);v=v[u];t=iv.reshape(-1,3)
    if len(t)>tris: v,t=fast_simplification.simplify(v.astype(np.float32),t.astype(np.int32),target_count=int(tris),agg=3)
    e=.004;g=grad(f,v.astype(float),e);a=v[t[:,1]]-v[t[:,0]];b=v[t[:,2]]-v[t[:,0]];fn=np.cross(a,b)
    if (fn*g[t[:,0]]).sum()<0: t=t[:,::-1]
    return v.astype(np.float32),t.astype(np.int32)
def grad(f,P,e=.003):
    g=np.stack([f(P+np.eye(3)[i]*e)-f(P-np.eye(3)[i]*e) for i in range(3)],1);return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)
def vnorm(v,t):
    n=np.zeros_like(v,dtype=np.float64);f=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    for i in range(3): np.add.at(n,t[:,i],f)
    return (n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)).astype(np.float32)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def mix(a,b,t): t=np.asarray(t)[...,None] if np.ndim(t) else t; return a*(1-t)+np.asarray(b)*t
def hexc(s): return np.array([int(s[i:i+2],16)/255 for i in(1,3,5)])
def tube(pts,rs,sides=10,cap=True,rf=None):   # swept tube, rs radii, returns v,t,uv(len,angle)
    pts=np.array(pts,float);n=len(pts);T=np.gradient(pts,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N=np.cross(T[0],[0,0,1.]);N=N if np.linalg.norm(N)>.1 else np.cross(T[0],[1.,0,0]);N/=np.linalg.norm(N);v=[]
    for i in range(n):
        N=N-T[i]*(N@T[i]);N/=np.linalg.norm(N);B=np.cross(T[i],N)
        for k in range(sides):
            a=2*math.pi*k/sides;v.append(pts[i]+(N*math.cos(a)+B*math.sin(a))*rs[i])
    t=[]
    for i in range(n-1):
        for k in range(sides):
            a=i*sides+k;b=i*sides+(k+1)%sides;t+=[(a,b,a+sides),(b,b+sides,a+sides)]
    if cap: v.append(pts[0]);c=len(v)-1;t+=[(c,(k+1)%sides,k) for k in range(sides)];v.append(pts[-1]+T[-1]*rs[-1]);c=len(v)-1;m=(n-1)*sides;t+=[(c,m+k,m+(k+1)%sides) for k in range(sides)]
    return np.array(v,np.float32),np.array(t,np.int32)[:,::-1] if False else np.array(t,np.int32)
def spline(P,n):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(s,P)(np.linspace(0,s[-1],n))
def segd(P,a,b):
    a=np.asarray(a,float);b=np.asarray(b,float);d=b-a;u=np.clip(((P-a)@d)/(d@d+1e-9),0,1);return np.linalg.norm(P-a-u[:,None]*d,axis=1)
def skin(P,segs,sig=.09):   # segs: [(bone,a,b,scale)]
    D=np.stack([segd(P,a,b)/sc for _,a,b,sc in segs],1);D=D-D.min(1,keepdims=True);W=np.exp(-(D/sig)**2);nb_=max(b for b,*_ in segs)+1;O=np.zeros((len(P),nb_))
    for i,(b,*_) in enumerate(segs): O[:,b]=np.maximum(O[:,b],W[:,i])
    return top4(O)
def top4(O):
    O=O/O.sum(1,keepdims=True);I=np.argsort(-O,1)[:,:4]
    if I.shape[1]<4: I=np.pad(I,((0,0),(0,4-I.shape[1])))
    W=np.take_along_axis(O,I,1);W[W<.02]=0;W/=W.sum(1,keepdims=True);I=np.where(W>0,I,0);return I.astype(np.uint8),W.astype(np.float32)
@J
def _rast(UV,T,S,ID,BC):
    for f in range(len(T)):
        a=UV[T[f,0]]*S;b=UV[T[f,1]]*S;c=UV[T[f,2]]*S;D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(D)<1e-9: continue
        for y in range(max(0,int(min(a[1],b[1],c[1])-1)),min(S,int(max(a[1],b[1],c[1])+2))):
            for x in range(max(0,int(min(a[0],b[0],c[0])-1)),min(S,int(max(a[0],b[0],c[0])+2))):
                px=x+.5;py=y+.5;w1=((px-a[0])*(c[1]-a[1])-(c[0]-a[0])*(py-a[1]))/D;w2=((b[0]-a[0])*(py-a[1])-(px-a[0])*(b[1]-a[1]))/D;w0=1-w1-w2;m=min(w0,w1,w2)
                if m>-.35/ max(1.,math.sqrt(abs(D))*.05+1) and (m>=0 or ID[y,x]<0): 
                    if ID[y,x]>=0 and m<0: continue
                    ID[y,x]=f;BC[y,x,0]=w0;BC[y,x,1]=w1;BC[y,x,2]=w2
class Part:   # one sculpted or swept piece
    def __init__(s,name,v,t,ji,jw,paint,field=None,dens=1.,mirror=None):
        s.name=name;s.v=v;s.t=t;s.ji=ji;s.jw=jw;s.paint=paint;s.field=field;s.dens=dens;s.mirror=mirror
def unwrap(parts,S,pad=3):
    at=xatlas.Atlas()
    for p in parts: at.add_mesh((p.v*p.dens).astype(np.float32),p.t.astype(np.uint32),vnorm(p.v,p.t))
    co=xatlas.ChartOptions();co.max_iterations=2;co.normal_deviation_weight=1.6;po=xatlas.PackOptions();po.resolution=S;po.padding=pad;po.bilinear=True;po.create_image=False
    lo=200.;hi=4000.;at.generate(co,po)   # texels per unit found by xatlas itself
    print('atlas',at.width,at.height,'pages',at.atlas_count,'charts',at.chart_count,'use',[round(float(at.get_utilization(i)),2) for i in range(at.atlas_count)])
    for i,p in enumerate(parts):
        vm,ix,uv=at[i];p.v0=p.v;n=vnorm(p.v,p.t);p.v=p.v[vm];p.n=n[vm];p.ji=p.ji[vm];p.jw=p.jw[vm];p.t=ix.astype(np.int32);p.uv=uv.astype(np.float32)*[at.width/max(at.width,at.height),at.height/max(at.width,at.height)]
def bake(parts,S,bump=1.):
    C=np.zeros((S,S,3),np.float32);R=np.zeros((S,S),np.float32);N=np.zeros((S,S,3),np.float32);N[...,2]=1;E=np.zeros((S,S,3),np.float32);M=np.zeros((S,S),bool)
    for p in parts:
        ID=np.full((S,S),-1,np.int32);BC=np.zeros((S,S,3),np.float32);_rast(p.uv.astype(np.float64),p.t,S,ID,BC);m=(ID>=0)&~M
        if not m.any(): continue
        T=p.t[ID[m]];b=BC[m][...,None];P=(p.v[T]*b).sum(1).astype(np.float64);n=(p.n[T]*b).sum(1).astype(np.float64);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        if p.field is not None:
            for _ in range(2): P=P-n*np.clip(p.field(P),-.012,.012)[:,None]
            g=grad(p.field,P,.0018*(1 if p.dens>1 else 2));ok=(g*n).sum(1)>.1;hn=np.where(ok[:,None],g,n)
        else: hn=n
        r=p.paint(P,hn);col,ro,hf=r[:3];em=r[3] if len(r)>3 else None   # fourth: metal 0..1
        if hf is not None:   # fine relief from a height function (metres)
            e=.0012 if p.dens>1 else .002;h0=hf(P);G=np.stack([(hf(P+np.eye(3)[i]*e)-h0)/e for i in range(3)],1);G-=hn*(G*hn).sum(1,keepdims=True);hn=hn-G*bump;hn/=np.linalg.norm(hn,axis=1,keepdims=True)
        # tangent frame as three.js builds it from the picture coordinates
        a,b_,c=p.v[p.t[:,0]],p.v[p.t[:,1]],p.v[p.t[:,2]];ua,ub,uc=p.uv[p.t[:,0]],p.uv[p.t[:,1]],p.uv[p.t[:,2]];d1,d2=ub-ua,uc-ua;D=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1];D=np.where(np.abs(D)<1e-12,1e-12,D);X=((b_-a)*d2[:,1:]-(c-a)*d1[:,1:])/D[:,None];Y=((c-a)*d1[:,:1]-(b_-a)*d2[:,:1])/D[:,None]
        f=ID[m];tx=X[f];tx=tx-n*(tx*n).sum(1,keepdims=True);tx/=np.linalg.norm(tx,axis=1,keepdims=True)+1e-9;ty=Y[f];ty=ty-n*(ty*n).sum(1,keepdims=True);ty/=np.linalg.norm(ty,axis=1,keepdims=True)+1e-9
        q=np.stack([(hn*tx).sum(1),(hn*ty).sum(1),np.maximum((hn*n).sum(1),.12)],1);q/=np.linalg.norm(q,axis=1,keepdims=True)
        C[m]=np.clip(col,0,1);R[m]=np.clip(ro,.04,1);N[m]=q;M|=m
        if em is not None: E[m]=np.asarray(em)[:,None]
    k=cv2.distanceTransform((~M).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL) if False else None
    from scipy.ndimage import distance_transform_edt as edt
    ix=edt(~M,return_distances=False,return_indices=True)
    return C[ix[0],ix[1]],R[ix[0],ix[1]],N[ix[0],ix[1]],E[ix[0],ix[1]]
def tufts(P,Nm,D,L,W,col,ji,jw,rng,segs=3,droop=.5,var=4,curl=.25,tilt=.5,lo=.30):
    """hair cards: P root, Nm skin normal, D flow direction, L length, W width; returns arrays. Each card is a bent strip with a point"""
    n=len(P);D=D/(np.linalg.norm(D,axis=1,keepdims=True)+1e-9);S=np.cross(D,Nm);S/=np.linalg.norm(S,axis=1,keepdims=True)+1e-9;a=rng.normal(0,tilt,n)[:,None];S=S*np.cos(a)+np.cross(D,S)*np.sin(a);dn=np.array([0,-1.,0]);k=rng.integers(0,var,n)
    V=[];U=[];Nn=[];Cc=[];Tt=[];p=P-Nm*.012;d=D.copy();side=rng.normal(0,curl,(n,1))*S
    for i in range(segs+1):
        f=i/segs;w=(W*(1-.55*f*f))[:,None]
        for s in((-1,1)): V.append(p+S*w*.5*s);U.append(np.stack([(k+.5+.5*s*(1-.0*f))/var,np.full(n,1-f)],1));nn=Nm*.75+S*s*.45+D*.1;Nn.append(nn/np.linalg.norm(nn,axis=1,keepdims=True));Cc.append(col*(lo+(1.15-lo)*f));Tt.append(np.full(n,f))
        d=d+dn*droop/segs*(.4+f)+side/segs;d/=np.linalg.norm(d,axis=1,keepdims=True);p=p+d*(L/segs)[:,None]
    m=2*(segs+1);V=np.stack(V,1).reshape(-1,3);U=np.stack(U,1).reshape(-1,2);Nn=np.stack(Nn,1).reshape(-1,3);Cc=np.stack(Cc,1).reshape(-1,3);Tt=np.stack(Tt,1).ravel()
    T=np.array([[2*i,2*i+1,2*i+2] if q==0 else [2*i+1,2*i+3,2*i+2] for i in range(segs) for q in(0,1)]);I=(np.arange(n)[:,None,None]*m+T[None]).reshape(-1,3)
    return dict(v=V.astype(np.float32),n=Nn.astype(np.float32),uv=U.astype(np.float32),c=(np.clip(Cc,0,1)**2.2).astype(np.float32),t=I.astype(np.int32),ji=np.repeat(ji,m,0),jw=np.repeat(jw,m,0),k=Tt.astype(np.float32))
def strands(S=512,var=4,seed=3,n=44,wave=.35,thick=.42):   # picture of pointed locks: rgb brightness, alpha
    rng=np.random.default_rng(seed);A=np.zeros((S,S),np.float32);B=np.full((S,S),.5,np.float32);w=S//var
    for k in range(var):
        L=np.zeros((S*2,w*2),np.uint8);G=np.zeros((S*2,w*2),np.uint8)
        for i in np.argsort(rng.random(n)):
            x0=w*2*(.14+.72*(i+.5)/n);x1=w*(1+rng.normal(0,.30))*1.;ln=S*2*(.45+.53*rng.random()*(1-.7*abs((i+.5)/n-.5))) ;ph=rng.random()*6;am=w*wave*rng.random()*.35;q=[(x0+(x1-x0)*(u**1.15)*.92+math.sin(ph+u*5)*am*u,S*2-ln*u) for u in np.linspace(0,1,18)]
            br=int(70+185*rng.random())
            for (a,b),(c,d),u in zip(q,q[1:],np.linspace(0,1,17)): th=max(1,int(w*.13*thick*(1-u)**.8+1));cv2.line(L,(int(a),int(b)),(int(c),int(d)),255,th,cv2.LINE_AA);cv2.line(G,(int(a),int(b)),(int(c),int(d)),br,max(1,th-1),cv2.LINE_AA)
        A[:,k*w:(k+1)*w]=cv2.resize(L,(w,S),interpolation=cv2.INTER_AREA)/255.;B[:,k*w:(k+1)*w]=cv2.resize(G,(w,S),interpolation=cv2.INTER_AREA)/255.
    return A,np.clip(np.where(A>.02,B/np.maximum(A,.1),.6),.2,1)
def img(a,fmt='.webp',q=90): return cv2.imencode(fmt,(np.clip(a,0,1)*255+.5).astype(np.uint8)[...,[2,1,0]+([3] if a.shape[2]==4 else [])],[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes()
class GLB:
    def __init__(s): s.b=bytearray();s.bv=[];s.ac=[];s.im=[];s.tx=[];s.mt=[];s.ms=[];s.nd=[]
    def view(s,d,tg=None):
        while len(s.b)%4: s.b.append(0)
        s.bv.append({'buffer':0,'byteOffset':len(s.b),'byteLength':len(d),**({'target':tg} if tg else {})});s.b+=d;return len(s.bv)-1
    def acc(s,a,ty,tg=34962,norm=False):
        a=np.ascontiguousarray(a);ct={'float32':5126,'uint32':5125,'uint16':5123,'uint8':5121,'int8':5120,'int16':5122}[a.dtype.name];o={'bufferView':s.view(a.tobytes(),tg),'componentType':ct,'count':len(a) if ty!='SCALAR' else a.size,'type':ty}
        if norm:o['normalized']=True
        if ty=='VEC3' and ct==5126:o['min']=a.min(0).tolist();o['max']=a.max(0).tolist()
        s.ac.append(o);return len(s.ac)-1
    def tex(s,data,mime='image/webp'): s.im.append({'bufferView':s.view(data),'mimeType':mime});s.tx.append({'extensions':{'EXT_texture_webp':{'source':len(s.im)-1}}} if mime=='image/webp' else {'source':len(s.im)-1});return len(s.tx)-1
    def prim(s,g,mat):
        at={'POSITION':s.acc(g['v'].astype(np.float32),'VEC3'),'NORMAL':s.acc(np.c_[np.clip(np.round(g['n']*127),-127,127),np.zeros(len(g['n']))].astype(np.int8),'VEC4',norm=True),'TEXCOORD_0':s.acc((np.clip(g['uv'],0,1)*65535+.5).astype(np.uint16),'VEC2',norm=True),'JOINTS_0':s.acc(g['ji'].astype(np.uint8),'VEC4'),'WEIGHTS_0':s.acc((lambda q:(q+np.eye(4,dtype=int)[0]*(255-q.sum(1,keepdims=True))).astype(np.uint8))(np.floor(g['jw']*255).astype(int)),'VEC4',norm=True)}
        if 'c' in g: at['COLOR_0']=s.acc(np.c_[g['c'],g['k']].clip(0,1).__mul__(255).astype(np.uint8),'VEC4',norm=True)
        return {'attributes':at,'indices':s.acc(g['t'].astype(np.uint32).ravel(),'SCALAR',34963),'material':mat}
    def save(s,fn,prims,bones,extras,name):   # bones: [(name,parent,(x,y,z))] in rest pose, no turns
        P=np.array([b[2] for b in bones],float);n0=len(bones);nd=[]
        for i,(nm,pa,p) in enumerate(bones): nd.append({'name':nm,'translation':(P[i]-(P[pa] if pa>=0 else 0)).tolist()})
        for i,(nm,pa,p) in enumerate(bones):
            if pa>=0: nd[pa].setdefault('children',[]).append(i)
        ib=np.tile(np.eye(4,dtype=np.float32),(n0,1,1));ib[:,3,:3]=-P
        sk={'joints':list(range(n0)),'inverseBindMatrices':s.acc(ib.reshape(n0,16),'MAT4',None),'skeleton':0}
        ms=[{'name':k,'primitives':[p]} for k,p in prims];nd+=[{'name':k,'mesh':i,'skin':0} for i,(k,_) in enumerate(prims)]
        js={'asset':{'version':'2.0','generator':'awadh sculpt kit'},'scene':0,'scenes':[{'name':name,'nodes':[0]+list(range(n0,len(nd)))}],'nodes':nd,'meshes':ms,'skins':[sk],'materials':s.mt,'textures':s.tx,'images':s.im,'samplers':[],'accessors':s.ac,'bufferViews':s.bv,'buffers':[{'byteLength':len(s.b)}],'extensionsUsed':['EXT_texture_webp'],'extras':extras}
        j=json.dumps(js,separators=(',',':')).encode();j+=b' '*(-len(j)%4);b=bytes(s.b)+b'\0'*(-len(s.b)%4);open(fn,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(b))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(b),0x004E4942)+b);print(fn,round((28+len(j)+len(b))/1e6,2),'MB')
# ---- shared helpers for whole characters
def geo(ps,SW,mt=None):
    n=0;o=dict(v=[],n=[],uv=[],t=[],ji=[],jw=[])
    for p in ps:
        for q in((1,-1) if p.mirror else (1,)):
            m=np.array([q,1,1]);o['v'].append(p.v*m);o['n'].append(p.n*m);o['uv'].append(p.uv);o['t'].append((p.t if q>0 else p.t[:,::-1])+n);o['ji'].append(p.ji if q>0 else SW[p.ji]);o['jw'].append(p.jw);n+=len(p.v)
    return {k:np.concatenate(x) for k,x in o.items()}
def grow(rng,p,N_,dens,length,flow,col,wid,segs=3,droop=.4,curl=.25,jit=.13,tilt=.5,lo=.30):
    N_=int(N_*HAIR);w0=wid;wid=lambda P:w0(P)*HAIR**-.42
    v,t,n,ji,jw=p.v,p.t,p.n,p.ji,p.jw;a=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1)/2;w=a*np.maximum(dens(v[t].mean(1),n[t].mean(1)),0);m=v[t].mean(1);cell=np.floor(m/.045).astype(int);od=np.lexsort((m[:,0],cell[:,0]+(cell[:,2]%2)*0,cell[:,2],cell[:,1]));cw=np.cumsum(w[od])/w.sum();f=od[np.minimum(np.searchsorted(cw,(np.arange(N_)+rng.random(N_))/N_),len(t)-1)];b=rng.dirichlet((1,1,1),N_);P=(v[t[f]]*b[...,None]).sum(1);q=(n[t[f]]*b[...,None]).sum(1);q/=np.linalg.norm(q,axis=1,keepdims=True)
    r=t[f][np.arange(N_),b.argmax(1)];D=flow(P,q);D=D/np.linalg.norm(D,axis=1,keepdims=True)+rng.normal(0,jit,(N_,3));return tufts(P,q,D,length(P,q)*rng.uniform(.72,1.25,N_),wid(P)*rng.uniform(.8,1.25,N_),col(P,q)*rng.uniform(.74,1.2,(N_,1)),ji[r],jw[r],rng,segs,droop,4,curl,tilt,lo)
def flip(g,SW): r=dict(g);m=np.array([-1,1,1]);r['v']=g['v']*m;r['n']=g['n']*m;r['ji']=SW[g['ji']];r['t']=g['t'][:,::-1];return r
def coat(FU,seed=1):   # all hair in one mesh, cards in random order so a first part of the list is an even thinner coat
    n=0;o={k:[] for k in('v','n','uv','c','t','ji','jw','k')};cid=[];c=0
    for g in FU:
        for k in o:o[k].append(g[k]+(n if k=='t' else 0))
        m=len(g['v']);per=2*int(round(1+1/np.diff(np.unique(np.round(g['k'],4))).min()));cid.append(c+np.arange(m)//per);c+=m//per;n+=m
    r={k:np.concatenate(x).astype(FU[0][k].dtype) for k,x in o.items()};cid=np.concatenate(cid);key=np.random.default_rng(seed).random(c)[cid[r['t'][:,0]]];r['t']=r['t'][np.argsort(key,kind='stable')];print('hair',c,'cards',len(r['t']),'triangles');return r
