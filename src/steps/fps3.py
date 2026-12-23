# phones: street lamps and carts further away use a much lighter copy; friends behind the camera are not drawn in a fight
import os
p=os.path.join(os.path.dirname(__file__),'..','game.js'); s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("liteG(PO.street,.085);","if(coarse)PO.streetF=pool(lodGeo(MD.street,.24),40,false);liteG(PO.street,.085);")
r("for(const m of PO.pani)liteG(m,.04);","if(coarse)PO.paniF=PO.pani.map(m=>pool(lodGeo(m.geometry,.13),4,false));for(const m of PO.pani)liteG(m,.04);")
r("[PO.lamp,PO.street,PO.pole].forEach((m,i)=>set(m,K[i].sort((a,b)=>a[0]-b[0])));","[PO.lamp,PO.street,PO.pole].forEach((m,i)=>{const L=K[i].sort((a,b)=>a[0]-b[0]);if(i===1&&PO.streetF){let n=0;while(n<L.length&&L[n][0]<32)n++;set(m,L.slice(0,n));set(PO.streetF,L.slice(n))}else set(m,L)});")
r("for(const m of[...PO.pani,PO.cart])m.count=0;","const PA=PO.paniF?[...PO.pani,PO.cart,...PO.paniF]:[...PO.pani,PO.cart];for(const m of PA)m.count=0;")
r("const m=s.k<0?PO.cart:PO.pani[s.k];if(m.count","const m=s.k<0?PO.cart:PO.paniF&&s.d>22?PO.paniF[s.k]:PO.pani[s.k];if(m.count")
r("for(const m of[...PO.pani,PO.cart]){m.instanceMatrix","for(const m of PA){m.instanceMatrix")
r("&&!(f!==TN.me&&f.ce.distanceToSquared(cam.position)<6.2);","&&!(f!==TN.me&&(f.ce.distanceToSquared(cam.position)<6.2||coarse&&fbk(f.ce)));")
r("function tnDraw(al,dt){","const fbk=c=>{cam.getWorldDirection(_v);const x=c.x-cam.position.x,y=c.y-cam.position.y,z=c.z-cam.position.z;return x*_v.x+y*_v.y+z*_v.z<-1.5};\nfunction tnDraw(al,dt){")
open(p,'w').write(s)
