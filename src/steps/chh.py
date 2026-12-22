# film: the 3D chhatri on Rumi stood between the camera and the hero/Doom Raja. While the film camera runs at Rumi, the chhatri above the drum is cut away
r('function tnCam(dt){if(!TN.on',"""const BRK={n:coarse?160:380,m:null,L:[],F:null},brkQ=new T.Quaternion(),brkE=new T.Euler(),brkM=new T.Matrix4(),brkP=new T.Vector3(),brkS=new T.Vector3();
/* bricks and plaster lumps that fly from a broken wall, bounce and settle; and a short fireball flash */
function brkKit(){if(BRK.m)return;const g=new T.BoxGeometry(.5,.17,.26),im=new T.InstancedMesh(g,new T.MeshLambertMaterial(),BRK.n),c=new T.Color();im.instanceMatrix.setUsage(T.DynamicDrawUsage);im.count=0;im.frustumCulled=false;for(let i=0;i<BRK.n;i++){c.setHex([0x8a4a30,0x7a3c26,0x9c5a3a,0xc2ad8c,0xa08a6a,0x6e3a28,0x8f4f33][i%7]);im.setColorAt(i,c)}scene.add(im);BRK.m=im;
  const cv=document.createElement('canvas');cv.width=cv.height=64;const x=cv.getContext('2d'),gr=x.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,248,215,1)');gr.addColorStop(.22,'rgba(255,190,90,.95)');gr.addColorStop(.55,'rgba(215,85,25,.5)');gr.addColorStop(1,'rgba(70,25,8,0)');x.fillStyle=gr;x.fillRect(0,0,64,64);const t=new T.CanvasTexture(cv);BRK.F=[];for(let i=0;i<4;i++){const s=new T.Sprite(new T.SpriteMaterial({map:t,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.visible=false;s.frustumCulled=false;scene.add(s);BRK.F.push({s,t:9,S:1})}}
function brkBlast(x,y,z,S,H,dx=0,dz=0,n=40){brkKit();const f=BRK.F.find(q=>q.t>.7)||BRK.F[0];f.t=0;f.S=S;f.s.position.set(x,y,z);f.s.visible=true;const g0=Math.max(0,topAt(x,z,1e9)<y?0:0);
  for(let i=0;i<(coarse?n*.5:n);i++){const a=rr(0,6.28),q=rr(0,.5)*S,e=rr(3,13);if(BRK.L.length>=BRK.n)BRK.L.shift();BRK.L.push({x:x+Math.cos(a)*q,y:rr(.6,Math.max(1.2,H)),z:z+Math.sin(a)*q,vx:Math.cos(a)*e+dx*rr(2,8),vy:rr(2,12),vz:Math.sin(a)*e+dz*rr(2,8),rx:rr(0,6),ry:rr(0,6),wx:rr(-10,10),wy:rr(-10,10),s:rr(.8,2.1),t:0,gy:g0})}
  for(let i=0;i<(coarse?2:5);i++)rdCloud(x+rr(-.3,.3)*S,y+rr(0,H*.4),z+rr(-.3,.3)*S,S*rr(.3,.5)+2,rr(-1.5,1.5),rr(1.5,3.5),rr(-1.5,1.5),rr(6,9),.9)}
function brkDraw(dt){if(!BRK.m)return;for(const f of BRK.F){if(f.t>.7){f.s.visible=false;continue}f.t+=dt;const k=Math.min(1,f.t/.7);f.s.scale.setScalar(f.S*(.35+1.7*Math.sqrt(k)));f.s.material.opacity=(1-k)*(1-k)}
  let n=0;for(const p of BRK.L){p.t+=dt;if(!p.rest){p.vy-=14*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.rx+=p.wx*dt;p.ry+=p.wy*dt;if(p.y<p.gy+.09*p.s){p.y=p.gy+.09*p.s;if(Math.abs(p.vy)<2.6)p.rest=1;else{p.vy*=-.3;p.vx*=.5;p.vz*=.5;p.wx*=.45;p.wy*=.45}}}
    brkP.set(p.x,p.y-Math.max(0,p.t-7)*.25,p.z);brkE.set(p.rest?Math.round(p.rx/1.5708)*1.5708:p.rx,p.ry,0);brkQ.setFromEuler(brkE);brkS.setScalar(p.s);brkM.compose(brkP,brkQ,brkS);BRK.m.setMatrixAt(n++,brkM)}
  BRK.L=BRK.L.filter(p=>p.t<9);BRK.m.count=n;BRK.m.instanceMatrix.needsUpdate=true}
const qyChB=(x,z,y)=>QYS.key==='rumi'&&Math.hypot(x-QYC[0],z-QYC[1])<2.9&&y<37.2;
function tnCam(dt){if(!BRK.m&&TN.on)brkKit();brkDraw(dt);if(!TN.on""")
# film camera never inside the chhatri, and the circling shot rises over it rather than look through it
r('if(topAt(lerp(x,E.x,q),lerp(z,E.z,q),1e9)>E.y+lerp(Y,.4,q)-.2)ok=0}if(ok)break;Y+=.7}','if(topAt(lerp(x,E.x,q),lerp(z,E.z,q),1e9)>E.y+lerp(Y,.4,q)-.2||qyChB(lerp(x,E.x,q),lerp(z,E.z,q),E.y+lerp(Y,.4,q)))ok=0}if(ok)break;Y+=.7}')
r('for(let k=0;k<12;k++){let ok=1;for(let i=1;i<10&&ok;i++){const q=i/10;','for(let k=0;k<22;k++){let ok=1;for(let i=1;i<10&&ok;i++){const q=i/10;')
r('  cam.lookAt(QYS.lk);cam.fov=TN.fv=damp(cam.fov,fov,snap?60:3,dt);cam.updateProjectionMatrix()}','  if(QYS.key==="rumi"){const dx=cam.position.x-QYC[0],dz=cam.position.z-QYC[1],d=Math.hypot(dx,dz);if(d<3.7&&cam.position.y>26.5&&cam.position.y<37.5){const k=3.7/(d||1);cam.position.x=QYC[0]+dx*k;cam.position.z=QYC[1]+dz*k}}\n  cam.lookAt(QYS.lk);cam.fov=TN.fv=damp(cam.fov,fov,snap?60:3,dt);cam.updateProjectionMatrix()}')
# bricks and a flash wherever a building or the gate breaks
r("tnRubble(tA.set(x,Math.max(2,H*.6),z),13,coarse?8:18);","tnRubble(tA.set(x,Math.max(2,H*.6),z),13,coarse?8:18);brkBlast(x,Math.max(2,H*.5),z,S*.8,H,dx,dz,45);")
r("devSnd('boom',1.3,.18,500,.25);devSnd('boom',1,.3,800,.6);quake(2.6)","brkBlast(cx+sx*6,yc+6,cz+sz*6,16,top-6,sx,sz,80);devSnd('boom',1.3,.18,500,.25);devSnd('boom',1,.3,800,.6);quake(2.6)")
open('/home/claude/game/game.js','w').write(s)
# the film used to wait 17 s for the music build-up; start the music 11.5 s in, so the film comes in about 6 s
s=open('/home/claude/game/game.js').read()
r("on:1,go:1,ft:0,ph:'pre'","on:1,go:1,ft:QYSK,ph:'pre'")
r("if(e&&!QYS.bad){try{e.currentTime=0}catch(x){}e.volume","if(e&&!QYS.bad){try{e.currentTime=QYSK}catch(x){}e.volume")
r("function qyBegin(){","const QYSK=11.5;\nfunction qyBegin(){")
open('/home/claude/game/game.js','w').write(s)
# the new Rumi has ~80k triangles: 5000 rays against it froze the film ~7 s. Rays now hit a small copy of only the top, flat-ish faces near the chhatri
s=open('/home/claude/game/game.js').read()
r("function qyApex(){const m=LMK.rumi&&LMK.rumi.m;if(!m)return null;","function qyTop(m){if(m.userData.top)return m.userData.top;m.updateMatrixWorld();const g=m.geometry,p=g.attributes.position,I=g.index?g.index.array:null,n=I?I.length:p.count,W=m.matrixWorld,a=new T.Vector3(),b=new T.Vector3(),c=new T.Vector3(),u=new T.Vector3(),v=new T.Vector3(),o=[];for(let i=0;i<n;i+=3){a.fromBufferAttribute(p,I?I[i]:i).applyMatrix4(W);b.fromBufferAttribute(p,I?I[i+1]:i+1).applyMatrix4(W);c.fromBufferAttribute(p,I?I[i+2]:i+2).applyMatrix4(W);if(Math.max(a.y,b.y,c.y)<20||Math.hypot(a.x-QYC[0],a.z-QYC[1])>11)continue;u.subVectors(b,a);v.subVectors(c,a);u.cross(v);if(Math.abs(u.y)<u.length()*.3)continue;o.push(a.x,a.y,a.z,b.x,b.y,b.z,c.x,c.y,c.z)}const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(o,3));const t=new T.Mesh(q,new T.MeshBasicMaterial({side:T.DoubleSide}));t.updateMatrixWorld();return m.userData.top=t}\nfunction qyApex(){const m0=LMK.rumi&&LMK.rumi.m;if(!m0)return null;const m=qyTop(m0);")
s=s.replace("let b=null;m.updateMatrixWorld();for(let r=4;r<=8;r+=.25)","let b=null;for(let r=4;r<=8;r+=.25)",1)
open('/home/claude/game/game.js','w').write(s)
# do not hold the film more than 2.5 s waiting for the city round the perch
s=open('/home/claude/game/game.js').read()
r("if((qyReady()||m-QYS.tw>7)&&m>=19.15)","if((qyReady()||m-QYS.tw>2.5)&&m>=19.15)")
open('/home/claude/game/game.js','w').write(s)
s=open('/home/claude/game/game.js').read()
r("const qyChB=(x,z,y)=>","setTimeout(()=>{if(window.LR)Object.assign(window.LR,{brkBlast,rdAround,rdAt})},0);\nconst qyChB=(x,z,y)=>")
open('/home/claude/game/game.js','w').write(s)
# landmarks: the model itself becomes ground and walls for the bike: steps and platforms can be ridden up, walls stop you
s=open('/home/claude/game/game.js').read()
r("scene.add(m);LMK[L[0]].m=m}).catch(","scene.add(m);LMK[L[0]].m=m;try{lmMap(L[0],m)}catch(x){}}).catch(")
r("function ground(x,z){let y=0;const[i,j]=tij(x,z),t=TL[i+','+j];if(!t||t.none)return 0;","function ground(x,z,yb){if(yb!==undefined&&LMG.length){const q=lmGround(x,z,yb);if(q>.05)return Math.max(q,ground(x,z))}let y=0;const[i,j]=tij(x,z),t=TL[i+','+j];if(!t||t.none)return 0;")
s=s.replace("ground(P.x,P.z)","ground(P.x,P.z,P.y)")
r("function blocked(x,z,r,out){ // returns push vector list","function blocked(x,z,r,out){ // returns push vector list\n  if(PB&&LMG.length){for(let k=0;k<8;k++){const a=k*.785,dx=Math.sin(a)*r,dz=Math.cos(a)*r;if(lmWall(x+dx,z+dz,P.y))out.push([-Math.sin(a),-Math.cos(a),.12])}if(lmHas(x,z))return out}")
r("const qyChB=(x,z,y)=>","""const LMG=[];
/* each landmark read once into a grid: floors (up to 3 heights a cell) and wall spans (up to 3 a cell) */
function lmMap(k,m){if(m.userData.lg)return;m.userData.lg=1;const g=m.geometry,p=g.attributes.position,I=g.index?g.index.array:null,n=I?I.length:p.count,W=m.matrix.elements,S=.5;let a=1e9,b=1e9,c=-1e9,d=-1e9;const V=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),X=W[0]*x+W[4]*y+W[8]*z+W[12],Y=W[1]*x+W[5]*y+W[9]*z+W[13],Z=W[2]*x+W[6]*y+W[10]*z+W[14];V[i*3]=X;V[i*3+1]=Y;V[i*3+2]=Z;if(Y<14){a=Math.min(a,X);b=Math.min(b,Z);c=Math.max(c,X);d=Math.max(d,Z)}}
  a-=12;b-=12;c+=12;d+=12;const w=Math.ceil((c-a)/S)+1,h=Math.ceil((d-b)/S)+1;if(w*h>3e6||w<1||h<1)return;const F=new Float32Array(w*h*3).fill(-99),Wl=new Float32Array(w*h*6).fill(-99),cell=(x,z)=>{const i=Math.floor((x-a)/S),j=Math.floor((z-b)/S);return i<0||j<0||i>=w||j>=h?-1:j*w+i};
  const fput=(q,y)=>{const o=q*3;for(let e=0;e<3;e++){if(F[o+e]<-90){F[o+e]=y;return}if(Math.abs(F[o+e]-y)<.45){if(y>F[o+e])F[o+e]=y;return}}let lo=0;for(let e=1;e<3;e++)if(F[o+e]<F[o+lo])lo=e;if(y>F[o+lo])F[o+lo]=y};
  const wput=(q,l,u)=>{const o=q*6;for(let e=0;e<3;e++){const A=Wl[o+e*2],B=Wl[o+e*2+1];if(A<-90){Wl[o+e*2]=l;Wl[o+e*2+1]=u;return}if(l<=B+.15&&u>=A-.15){Wl[o+e*2]=Math.min(A,l);Wl[o+e*2+1]=Math.max(B,u);return}}Wl[o+4]=Math.min(Wl[o+4],l);Wl[o+5]=Math.max(Wl[o+5],u)};
  for(let t=0;t<n;t+=3){const A=(I?I[t]:t)*3,B=(I?I[t+1]:t+1)*3,C_=(I?I[t+2]:t+2)*3;const ax=V[A],ay=V[A+1],az=V[A+2],bx=V[B],by=V[B+1],bz=V[B+2],cx=V[C_],cy=V[C_+1],cz=V[C_+2];if(Math.min(ay,by,cy)>13)continue;
    const ux=bx-ax,uy=by-ay,uz=bz-az,vx=cx-ax,vy=cy-ay,vz=cz-az,nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx,nl=Math.hypot(nx,ny,nz)||1,up=Math.abs(ny)/nl;if(up>.35&&up<.7&&ny/nl<0)continue;
    const L=Math.max(Math.hypot(ux,uz),Math.hypot(vx,vz),Math.hypot(cx-bx,cz-bz),up<.4?Math.max(Math.abs(uy),Math.abs(vy)):0),q=Math.min(400,Math.max(1,Math.ceil(L/.3)));
    if(up>=.35){if(ny/nl<0)continue;for(let i=0;i<=q;i++)for(let j=0;j<=q-i;j++){const u=i/q,v=j/q,y=ay+uy*u+vy*v;if(y>12.5)continue;const c_=cell(ax+ux*u+vx*v,az+uz*u+vz*v);if(c_>=0)fput(c_,y)}}
    else{const M_=new Map();for(let i=0;i<=q;i++)for(let j=0;j<=q-i;j++){const u=i/q,v=j/q,y=ay+uy*u+vy*v,c_=cell(ax+ux*u+vx*v,az+uz*u+vz*v);if(c_<0)continue;const o=M_.get(c_);if(o){o[0]=Math.min(o[0],y);o[1]=Math.max(o[1],y)}else M_.set(c_,[y,y])}for(const[c_,o]of M_)wput(c_,o[0],o[1])}}
  const NR=new Uint8Array(w*h),T_=new Uint8Array(w*h);for(let q=0;q<w*h;q++)NR[q]=F[q*3]>-90||Wl[q*6]>-90?1:0;const R_=22;for(let j=0;j<h;j++){let last=-1e9;for(let i=0;i<w;i++){if(NR[j*w+i])last=i;if(i-last<=R_)T_[j*w+i]=1}last=1e9;for(let i=w-1;i>=0;i--){if(NR[j*w+i])last=i;if(last-i<=R_)T_[j*w+i]=1}}NR.fill(0);for(let i=0;i<w;i++){let last=-1e9;for(let j=0;j<h;j++){if(T_[j*w+i])last=j;if(j-last<=R_)NR[j*w+i]=1}last=1e9;for(let j=h-1;j>=0;j--){if(T_[j*w+i])last=j;if(last-j<=R_)NR[j*w+i]=1}}
  LMG.push({k,a,b,w,h,S,F,Wl,NR})}
function lmHas(x,z){const c=lmCell(x,z);if(!c)return false;const[G_,q]=c;return G_.NR[q]===1}
function lmCell(x,z){for(const G_ of LMG){const i=Math.floor((x-G_.a)/G_.S),j=Math.floor((z-G_.b)/G_.S);if(i>=0&&j>=0&&i<G_.w&&j<G_.h)return[G_,j*G_.w+i]}return null}
function lmGround(x,z,y){const c=lmCell(x,z);if(!c)return 0;const[G_,q]=c;let best=0;for(let e=0;e<3;e++){const f=G_.F[q*3+e];if(f>-90&&f<=y+1.65&&f>best)best=f}return best}
function lmWall(x,z,y){const c=lmCell(x,z);if(!c)return false;const[G_,q]=c;for(let e=0;e<3;e++){const l=G_.Wl[q*6+e*2],u=G_.Wl[q*6+e*2+1];if(l>-90&&l<y+1.5&&u>y+1.65)return true}return false}
const qyChB=(x,z,y)=>""")
open('/home/claude/game/game.js','w').write(s)
s=open('/home/claude/game/game.js').read()
r("setTimeout(()=>{if(window.LR)Object.assign(window.LR,{brkBlast,rdAround,rdAt})},0);","setTimeout(()=>{if(window.LR)Object.assign(window.LR,{brkBlast,rdAround,rdAt,LMG,lmGround,lmWall,blk:(x,z,y)=>{const o=P.y;P.y=y;PB=1;const r=blocked(x,z,.5,[]);PB=0;P.y=o;return r}})},0);")
open('/home/claude/game/game.js','w').write(s)
# no park trees on the Ghanta Ghar square, the tank, the Picture Gallery and Satkhanda
s=open('/home/claude/game/game.js').read()
r("for(const L of far)for(let i=L.length-1;i>=0;i--){const q=L[i][1];","for(const L of far)for(let i=L.length-1;i>=0;i--){const q=L[i][1];if(FCLR.some(c=>Math.hypot(q[1]-c[0],q[2]-c[1])<c[2])){L.splice(i,1);continue}")
r("const LMG=[];","const LMG=[],FCLR=[[-2184,-2323,64],[-2222.5,-2389.7,36],[-2238.5,-2417.4,26],[-2245.5,-2355.6,14]];")
open('/home/claude/game/game.js','w').write(s)
# ramps (road mounds and the big Rumi ramp) only in race mode
s=open('/home/claude/game/game.js').read()
r("function jumpFar(){const D=j=>Math.hypot(j.x-P.x,j.z-P.z)-(j.k?200:0);JH.L=JR.filter(j=>D(j)<330)","function jumpFar(){const D=j=>Math.hypot(j.x-P.x,j.z-P.z)-(j.k?200:0);JH.L=G.kind!=='race'?[]:JR.filter(j=>D(j)<330)")
r("for(const v of C.solid){if(PB&&(v.rm&&P.y>.35||","for(const v of C.solid){if(v.rm&&G.kind!=='race'||PB&&(v.rm&&P.y>.35||")
open('/home/claude/game/game.js','w').write(s)
# ---------- Husainabad Trust Road, Rumi chowk and the Ghanta Ghar entrance as on the street (Google Street View, Oct 2025) ----------
s=open('/home/claude/game/game.js').read()
r("function buildTile(key,t){if(!t.hk){t.hk=1;","""const HsU=(x,z)=>[(x+1771)*-.892+(z+2014)*-.4519,(x+1771)*.4519-(z+2014)*.892],HsW=(u,v)=>[-1771-u*.892+v*.4519,-2014-u*.4519-v*.892],HMU=[[0,4],[83,10.7],[159.5,7.2],[269,7.1],[332,3.2],[452,-.6],[542,.9],[700,1]],hMid=u=>{if(u<=0)return 4;for(let k=1;k<HMU.length;k++)if(u<=HMU[k][0])return lerp(HMU[k-1][1],HMU[k][1],(u-HMU[k-1][0])/(HMU[k][0]-HMU[k-1][0]));return 1},hHw=u=>u<268?9.6:Math.max(3.8,9.6-(u-268)*.35);
const hZone=(x,z)=>{if(Math.abs(x+2050)>420||Math.abs(z+2170)>330)return false;const[u,v]=HsU(x,z);return u>-70&&u<650&&v>-62&&v<135||Math.hypot(x+1768,z+2013)<118},hMed=(x,z)=>{if(Math.abs(x+2050)>420||Math.abs(z+2170)>330)return false;const[u,v]=HsU(x,z);return u>28&&u<640&&Math.abs(v-hMid(u))<8.5};
function hTrees(){let q=11;const r=()=>(q=(q*16807)%2147483647)/2147483647;const put=(u,v)=>{const[x,z]=HsW(u,v);if(Math.hypot(x+1768,z+2013)<62||FCLR.some(c=>Math.hypot(x-c[0],z-c[1])<c[2])||!clearOf(null,x,z,3.4))return;const k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([r()<.35?0:1,x,z,.95+r()*.55,r()*6.28])};
  for(let u=78;u<640;u+=9.5)for(const s of[-1,1])for(let e=0;e<4;e++){if(s>0&&u>425)continue;put(u+r()*5,hMid(u)+s*(hHw(u)+10.5+e*11+r()*4))}
  const lp=(u,s)=>{const[x,z]=HsW(u,hMid(u)+s*(hHw(u)+1.3));if(!clearOf(null,x,z,.6))return;const k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([3,x,z,1,s>0?-.44:2.7])};for(let u=40;u<600;u+=30){lp(u,1);lp(u+15,-1)}}
function buildTile(key,t){if(!t.hk){t.hk=1;t.t=t.t.filter(q=>!(q[0]===3&&hMed(q[1],q[2])||q[0]===4&&hZone(q[1],q[2])));""")
# median level with the road
r("B.v(x,y,z,0,1,0,x/s,z/s,l,255,255,255,0)}for(let k=0;k<I.length;k++)B.I[B.k++]=b+I[k];if(l===23||l===31||y>.2)surf.push([l,y,V,I])}",
  "B.v(x,l===25&&hMed(x,z)?.012:y,z,0,1,0,x/s,z/s,l,255,255,255,0)}for(let k=0;k<I.length;k++)B.I[B.k++]=b+I[k];if(l===23||l===31||y>.2)surf.push([l,y,V,l===25?I.filter((_,k)=>{const a=I[k-k%3];return!hMed(ox+V[a*2]/100,oz+V[a*2+1]/100)}):I])}")
r("L=Math.hypot(bx-ax,bz-az);B.wall(ax,az,bx,bz,0,y,kind===2?26:22","L=Math.hypot(bx-ax,bz-az);if(kind===2&&hMed((ax+bx)/2,(az+bz)/2))continue;B.wall(ax,az,bx,bz,0,y,kind===2?26:22")
r("for(const[ax,az,bx,bz]of t.l){const L=","for(const[ax,az,bx,bz]of t.l){if(hMed(ox+ax,oz+az))continue;const L=")
r("if(HOLE(x,z,Math.max(w,d)/2+.5))continue;if(b[k+12]","if(HOLE(x,z,Math.max(w,d)/2+.5)||hZone(x,z))continue;if(b[k+12]")
# ground: setts across the whole road, worn slabs beside it and in the chowk, park grass behind the walls
r("L=34.;uT.y*=4.9;}}}","""L=34.;uT.y*=4.9;}}
       float zc=dot(zq,vec2(.4519,-.892)),rr=distance(vWP.xz,vec2(-1768.,-2013.));bool up_=abs(vWN.y)>.5;
       if(up_&&za>-70.&&za<650.&&zc>-62.&&zc<135.||up_&&rr<78.){bool chk=rr<78.;
         if(abs(L-25.)<.4&&zb<19.&&vWP.y<.1&&za>22.){L=32.;uT*=2.667;}
         else if(abs(L-24.)<.4){if(chk||zb<27.){L=33.;uT*=3.;}else{L=25.;uT*=1.5;}}
         else if(abs(L-23.)<.4&&za>424.&&za<548.&&zc>0.&&zc<53.)L=33.;else if(chk&&abs(L-21.)<.4){L=32.;uT*=2.;}else if(chk&&abs(L-23.)<.4)L=33.;}}""")
r("['airport2','',-1399,2434]]){if(NEWL","['airport2','',-1399,2434],['husn','',-2050,-2170]]){if(NEWL")
r("LMK[L[0]].m=m;try{lmMap(L[0],m)}catch(x){}","LMK[L[0]].m=m;if(e.sol){if(!C.hs){C.hs=1;for(const[p,h]of e.sol){p.ht=h;p.hu=1;if(h<2.6)p.nd=1;C.solid.push(p)}}}else try{lmMap(L[0],m)}catch(x){}")
r("if(v.rm&&G.kind!=='race'||PB&&(","if(v.rm&&G.kind!=='race'||v.nd&&G.kind==='dev'||PB&&(")
r("for(const v of C.solid)if(v.bb&&v.length>8)","for(const v of C.solid)if(v.bb&&v.length>8&&!v.hu)")
r("FCLR=[[-2184,-2323,64],[-2222.5,-2389.7,36],[-2238.5,-2417.4,26],[-2245.5,-2355.6,14]]","FCLR=[[-2184,-2323,60],[-2200,-2264,50],[-2275,-2330,34],[-2254.5,-2370,29],[-2329.6,-2363,12],[-1931,-2133,14],[-1890,-2111,9]]")
r("function newStreets(){","function newStreets(){hTrees();")
# no golden railing between the road and the chowk
r("if(Math.hypot(x-GATE.x,z-GATE.z)<15)continue;let ok=true;","if(Math.hypot(x-GATE.x,z-GATE.z)<15)continue;{const[hu,hv]=HsU(x,z);if(hu>-20&&hu<76&&Math.abs(hv)<40||hu>425&&hu<540&&hv>0&&hv<30)continue}let ok=true;")
# life of the chowk: food carts, waiting autos and tangas, and the crowd
r("function mlCrowd(al,dt){","""const HL={P:null,on:0,S:[]};
const hFree=(u,v,m)=>{const[x,z]=HsW(u,v);return clearOf(null,x,z,m)};
function hStalls(){const H=Math.atan2(-.892,-.4519);for(const[u,o,k]of[[24,-17,4],[30,-17.4,1],[36,-17,5],[41.5,-17.4,2],[58,-17,0],[64,-17.4,7],[25,17.5,3],[46,16,6],[446,24,4],[497,23,6],[506,24,1]]){const v=hMid(u)+o;if(!hFree(u,v,1.6))continue;const[x,z]=HsW(u,v);HL.S.push([u,v,o<0?-1:1]);ST.push({x,z,h:o<0?H+Math.PI:H,k,c:CART[k%6],hw:.5,hl:1,ok:true,y:.02})}}
function hPark(){const mk=(k,g,L)=>{const m=PO[k]=pool(g,L.length,true);L.forEach((q,i)=>{const[x,z]=HsW(q[0],q[1]);O.position.set(x+(q[3]||0),q[4]||.02,z+(q[5]||0));O.rotation.set(0,q[2],0);O.scale.setScalar(1);O.updateMatrix();m.setMatrixAt(i,O.matrix);if(q[6])m.setColorAt(i,_c.set(q[6]))});m.count=L.length;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true;HL.M.push(m);return m};HL.M=[];
  const H=Math.atan2(-.892,-.4519),out=H+Math.PI/2,g=(k,c)=>lodGeo(MD[k],c),row=(k,n,u,v,du,h)=>{const L=[];for(let i=0;i<n;i++){const a=u+i*du;if(hFree(a,v,2)){L.push([a,v,h+Math.sin(i*7.1)*.09]);if(!C.hp){const c=HsW(a,v),s=Math.sin(h),q=Math.cos(h),w=.75,l=1.4,p=[c[0]+q*w+s*l,c[1]-s*w+q*l,c[0]-q*w+s*l,c[1]+s*w+q*l,c[0]-q*w-s*l,c[1]+s*w-q*l,c[0]+q*w-s*l,c[1]-s*w-q*l];p.nd=1;p.hu=1;p.ht=1.7;C.solid.push(p)}}}return L};
  const A=[...row('auto',4,28,hMid(35)-25,2.7,out),...row('auto',2,455,31,2.8,out)],E1=[...row('erick',5,42,hMid(45)-25,2.5,out)],E2=[...row('erick2',2,515,30,2.6,out)];if(A.length)mk('hauto',g('auto',.035),A);if(E1.length+E2.length)mk('hrick',g('erick',.035),[...E1,...E2]);
  const T_=[...row('tanga',2,24,hMid(24)-31,4.4,H),...row('tanga',1,520,24,1,H+Math.PI)];if(T_.length){mk('htan',MD.tanga,T_);const w=[],h=[];for(const[u,v,a]of T_){const s=Math.sin(a),c=Math.cos(a);for(const q of[-1,1])w.push([u,v,a,-s+c*.72*q,.626,-c-s*.72*q]);h.push([u,v,a,s*2.32,.02,c*2.32])}mk('htw',MD.twheel,w);mk('hhz',MD.horse0,h)}C.hp=1}
function hCrowd(al,dt){const d=Math.min(Math.hypot(P.x+1800,P.z+2030),Math.hypot(P.x+2195,P.z+2262)),on=d<230&&G.kind!=='dev';if(HL.M)for(const m of HL.M)m.visible=on;if(!on||!PO.q0)return;if(!HL.M){try{hPark()}catch(e){HL.M=[];console.warn(e)}}
  if(!PO.hq0)for(let i=0;i<16;i++){MD['hq'+i]=MD['q'+i].clone();PO['hq'+i]=wpool('hq'+i,coarse?4:8,true,MATWP)}
  const AR=[[16,70,-36,-13.2,1],[18,48,13.5,24,1],[438,532,10,50,0],[74,140,-14.6,-11.2,1],[74,140,11.2,14.6,1]],go=p=>{const a=AR[p.a];for(let t=0;t<9;t++){const u=rr(a[0],a[1]),v=rr(a[2],a[3])+(a[4]?hMid(u):0);if(hFree(u,v,.7)&&!HL.S.some(s=>Math.hypot(s[0]-u,s[1]-v)<1.5)){p.tu=u;p.tv=v;return true}}return false};
  if(!HL.P){HL.P=[];const N=coarse?54:120;for(let i=0;i<N;i++){const p={q:'hq'+(i%16),ph:rnd()*9,ox:0,oz:0,h:rnd()*6,sp:rr(.7,1.3)};if(i%3===0&&HL.S.length){const s=HL.S[(i/3|0)%HL.S.length];p.id=1;p.u=s[0]+rr(-1.7,1.7);p.v=s[1]-s[2]*rr(1.2,2.3);const f=HsW(s[0],s[1]),e=HsW(p.u,p.v);p.h=Math.atan2(f[0]-e[0],f[1]-e[1])+rr(-.5,.5)}else{p.a=[0,0,0,1,2,2,3,4][i%8];if(!go(p))continue;p.u=p.tu;p.v=p.tv;go(p)}HL.P.push(p)}}
  const[pu,pv]=HsU(P.x,P.z),bs=Math.abs(P.v);
  for(const p of HL.P){if(dt>0){if(!p.id){if(p.w>0){p.w-=dt}else{const dx=p.tu-p.u,dz=p.tv-p.v,e=Math.hypot(dx,dz);if(e<.6){go(p);p.w=rnd()<.4?rr(2,7):0}else{p.u+=dx/e*p.sp*dt;p.v+=dz/e*p.sp*dt;const a=HsW(p.u,p.v),b=HsW(p.u+dx/e,p.v+dz/e);p.h+=wrap(Math.atan2(b[0]-a[0],b[1]-a[1])-p.h)*Math.min(1,dt*5);p.ph+=dt*p.sp*5.4}}}
      const ex=p.u+p.ox-pu,ez=p.v+p.oz-pv,e=Math.hypot(ex,ez)||1,R=bs>3?3.2:1.4;if(e<R){const k=(R-e)/e;p.ox+=ex*k*.6;p.oz+=ez*k*.6;if(bs>6&&e<1.1&&!(p.sh>clock)){p.sh=clock+3;at3(rnd()<.5&&VAR.aahf?'aahf':'aah',P.x,P.z,.55,{ref:12})}}p.ox*=1-dt*.7;p.oz*=1-dt*.7}
    const[x,z]=HsW(p.u+p.ox,p.v+p.oz);if(unseen(x,z,4)||Math.abs(x-cam.position.x)+Math.abs(z-cam.position.z)>(coarse?110:170))continue;const st=p.id||p.w>0;wput(PO[p.q],x,p.a>2?.14:.03,z,p.h,1,st?clock*.9+p.ph:p.ph,st?.07:1)}}
function mlCrowd(al,dt){hCrowd(al,dt);""")
r("}}ST=J}","}}ST=J;hStalls()}")
r("setTimeout(()=>{if(window.LR)Object.assign(window.LR,{brkBlast,","setTimeout(()=>{if(window.LR)Object.assign(window.LR,{HL,HsU,HsW,brkBlast,")
open('/home/claude/game/game.js','w').write(s)
# no digging machine in the Rumi chowk
s=open('/home/claude/game/game.js').read()
r("const SITES=[[-1837.9,-2043.4,-1.654],","const SITES=[")
open('/home/claude/game/game.js','w').write(s)
# leaves against the sun: no glassy cream glare at the edge of the crown
s=open('/home/claude/game/game.js').read()
r("roughnessFactor=mix(.93,.13,gG);')\n     .replace(","roughnessFactor=mix(.93,.13,gG);').replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\\nif(abs(L-120.)<.4){material.specularColor=vec3(0.);material.specularF90=0.;}').replace(")
open('/home/claude/game/game.js','w').write(s)
# new street things stay solid inside the landmark zones too; no grass tufts through the paving
s=open('/home/claude/game/game.js').read()
r("if(lmHas(x,z))return out}\n  around(","if(lmHas(x,z)){for(const v of C.solid)if(v.hu)solPush(v,x,z,r,out);return out}}\n  around(")
i=s.index("  for(const v of C.solid){if(v.rm&&G.kind!=='race'"); j=s.index("\n",i); L=s[i:j]
body=L[len("  for(const v of C.solid){"):-1]
assert body.count("continue")==2 and L.endswith("}"),L
s=s[:i]+"  for(const v of C.solid)solPush(v,x,z,r,out);"+s[j:]
r("function blocked(x,z,r,out){","function solPush(v,x,z,r,out){"+body.replace("continue","return")+"}\nfunction blocked(x,z,r,out){")
r("g=h2>.12&&grows(X,Z)?","g=h2>.12&&!hPave(X,Z)&&grows(X,Z)?")
r("function hTrees(){","const hPave=(x,z)=>{if(!hZone(x,z))return false;const[u,v]=HsU(x,z);return u>420&&u<548&&v>-2&&v<130||Math.abs(v-hMid(u))<hHw(u)+8.5||Math.hypot(x+1768,z+2013)<80||FCLR.slice(2).some(c=>Math.hypot(x-c[0],z-c[1])<c[2])};\nfunction hTrees(){")
open('/home/claude/game/game.js','w').write(s)
# ---------- Bara Imambara: hall, two gates, garden, the big road outside and the chauraha (Sitapur Road / city) ----------
s=open('/home/claude/game/game.js').read()
r("const hPave=(x,z)=>{if(!hZone(x,z))return false;","""const ImU=(x,z)=>[(x+1714)*.951+(z+1727)*.309,(x+1714)*.309-(z+1727)*.951],ImW=(a,b)=>[-1714+a*.951+b*.309,-1727+a*.309-b*.951],iFar=(x,z)=>Math.abs(x+1580)>330||Math.abs(z+1900)>300;
const iZone=(x,z)=>{if(iFar(x,z))return false;const[a,b]=ImU(x,z);return b>-48&&b<300&&a>-118&&a<98||Math.abs(b-263)<24&&a>-120&&a<200||b>238&&b<405&&a>90&&a<200||Math.hypot(a-224,b-341)<72},iWide=(x,z)=>{if(iFar(x,z))return false;const[a,b]=ImU(x,z);return Math.abs(b-263)<15&&a>-76&&a<156};
const iClr=(x,z)=>{if(iFar(x,z))return false;const[a,b]=ImU(x,z);return a>-90&&a<90&&b>-45&&b<250&&!(Math.abs(a)>23&&a<50&&b>40&&b<138&&Math.sin(a*7.3+b*3.1)>.1)||Math.hypot(a-224,b-341)<28||a>136&&a<186&&b>300&&b<352||Math.abs(a)<24&&b>270&&b<300||Math.abs(b-263)<17&&a>-62&&a<150};
const hPave=(x,z)=>{if(iClr(x,z)){const[a,b]=ImU(x,z);if(b>146||Math.abs(a)<6||b<38)return true}if(!hZone(x,z))return false;""")
r("t.t=t.t.filter(q=>!(q[0]===3&&hMed(","t.t=t.t.filter(q=>!(q[0]<2&&iClr(q[1],q[2])||q[0]>2&&iWide(q[1],q[2])||q[0]===4&&iZone(q[1],q[2])||q[0]===3&&hMed(")
r("B.v(x,l===25&&hMed(x,z)?.012:y,z,0,1,0,x/s,z/s,l,","const wd=(l===23||l===22)&&iWide(x,z);B.v(x,l===25&&hMed(x,z)||wd?.012:y,z,0,1,0,x/s,z/s,wd?21:l,")
r("l===25?I.filter((_,k)=>{const a=I[k-k%3];return!hMed(","l===25||l===23?I.filter((_,k)=>{const a=I[k-k%3];return!(l===25?hMed:iWide)(")
r("if(kind===2&&hMed((ax+bx)/2,(az+bz)/2))continue;","if(kind===2&&hMed((ax+bx)/2,(az+bz)/2)||iWide((ax+bx)/2,(az+bz)/2))continue;")
r("||hZone(x,z))continue;if(b[k+12]","||hZone(x,z)||iZone(x,z))continue;if(b[k+12]")
r("else if(chk&&abs(L-23.)<.4)L=33.;}}","""else if(chk&&abs(L-23.)<.4)L=33.;}
       if(up_){vec2 iq=vWP.xz-vec2(-1714.,-1727.);float ix=dot(iq,vec2(.951,.309)),iy=dot(iq,vec2(.309,-.951));
         if(abs(iy-263.)<11.5&&ix>-60.&&ix<146.&&abs(L-24.)<.4){L=21.;uT*=2.;}
         else if(abs(iy-263.)<11.&&ix>-60.&&ix<146.&&abs(L-22.6)<.9&&vWP.y<.3){L=21.;uT*=.667;}
         else if(abs(L-25.)<.4&&iy>156.&&iy<238.&&abs(ix)<80.&&distance(vec2(ix,iy),vec2(0.,205.8))>25.){L=33.;uT*=2.;}
         else if(abs(L-24.)<.4&&(distance(vec2(ix,iy),vec2(0.,205.8))<25.||abs(ix)<42.&&iy>37.&&iy<143.)){L=25.;uT*=1.5;}
         else if(abs(L-24.)<.4&&(ix>-118.&&ix<98.&&iy>-48.&&iy<300.||ix>90.&&ix<200.&&iy>238.&&iy<405.||distance(vec2(ix,iy),vec2(224.,341.))<72.)){L=33.;uT*=3.;}}}""")
r("['husn','',-2050,-2170]]","['husn','',-2050,-2170],['imam','',-1653,-1913],['azad','',-1574,-1965]]")
r("L[0]!=='airport'?MATL:MAT);","L[0]!=='airport'&&!e.mat?MATL:MAT);")
r("if(!C.hs){C.hs=1;for(","if(!(C.hs=C.hs||{})[L[0]]){C.hs[L[0]]=1;for(")
r("const e={id,c,o,w,n,a,b,p,s,L:","if(id===152)w=20;const e={id,c,o,w,n,a,b,p,s,L:")
# place menu and the tour stop
r("['Baraat (raat)',1050,180,1300,420]];const BI=STARTS.length-1;","['Baraat (raat)',1050,180,1300,420],['Bara Imambara',-1675.5,-1991,-1639.5,-1956]];const BI=STARTS.length-2;")
r("STARTS.map((s,i)=>`<option value=\"${i}\">${s[0]}</option>`).join('')","(o=>{o.splice(1,0,o.pop());return o.join('')})(STARTS.map((s,i)=>`<option value=\"${i}\">${s[0]}</option>`))")
r("STARTS.slice(1,-1)","STARTS.slice(1,BI)")
r("['bara','Bara Imambara',-1714,-1727,[-1640,-1900],","['bara','Bara Imambara',-1714,-1727,[-1634.6,-1971.4],")
# lamps along the big road
r("function hTrees(){","function iLamps(){for(let a=-52;a<140;a+=27)for(const s of[-1,1]){const[x,z]=ImW(a+(s>0?0:13),263+s*12.6);if(s<0&&Math.abs(a+13)<20)continue;const k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([3,x,z,1,s>0?-.314:2.828])}}\nfunction hTrees(){iLamps();")
# people, carts and waiting autos here too
r("ok:true,y:.02})}}\nfunction hPark(){","""ok:true,y:.02})}
  const J=Math.atan2(.951,.309);for(const[a,b,k]of[[-47,250.3,5],[-41,250.3,1],[-35,250.3,4],[-29,250.3,0],[22,250.3,6],[28,250.3,2],[34,250.3,7],[-44,275.8,3],[-37,275.8,4],[22,275.8,1]]){const[x,z]=ImW(a,b);HL.S.push([a,b,b<263?-1:1,1]);ST.push({x,z,h:b<263?J:J+Math.PI,k,c:CART[k%6],hw:.5,hl:1,ok:true,y:.12})}}
function hPark(){""")
r("L.forEach((q,i)=>{const[x,z]=HsW(q[0],q[1]);","L.forEach((q,i)=>{const[x,z]=(q[7]?ImW:HsW)(q[0],q[1]);")
r("row=(k,n,u,v,du,h)=>{const L=[];for(let i=0;i<n;i++){const a=u+i*du;if(hFree(a,v,2)){L.push([a,v,h+Math.sin(i*7.1)*.09]);if(!C.hp){const c=HsW(a,v),","row=(k,n,u,v,du,h,f)=>{const L=[];for(let i=0;i<n;i++){const a=u+i*du;if(f||hFree(a,v,2)){L.push([a,v,h+Math.sin(i*7.1)*(f?.03:.09),0,0,0,0,f]);if(!C.hp){const c=(f?ImW:HsW)(a,v),")
r("...row('auto',2,455,31,2.8,out)]","...row('auto',2,455,31,2.8,out),...row('auto',3,-34,272.4,3.6,J,1)]")
r("E2=[...row('erick2',2,515,30,2.6,out)]","E2=[...row('erick2',2,515,30,2.6,out),...row('erick2',4,24,272.4,3.6,J,1),...row('erick2',3,-33,253.4,3.7,J+Math.PI,1)]")
r("...row('tanga',1,520,24,1,H+Math.PI)]","...row('tanga',1,520,24,1,H+Math.PI),...row('tanga',2,34,253.6,6.4,J+Math.PI,1)]")
r("  const H=Math.atan2(-.892,-.4519),out=","  const J=Math.atan2(.951,.309),H=Math.atan2(-.892,-.4519),out=")
r("for(const[u,v,a]of T_){const s=Math.sin(a),c=Math.cos(a);for(const q of[-1,1])w.push([u,v,a,-s+c*.72*q,.626,-c-s*.72*q]);h.push([u,v,a,s*2.32,.02,c*2.32])}","for(const[u,v,a,,,,,f]of T_){const s=Math.sin(a),c=Math.cos(a);for(const q of[-1,1])w.push([u,v,a,-s+c*.72*q,.626,-c-s*.72*q,0,f]);h.push([u,v,a,s*2.32,.02,c*2.32,0,f])}")
r("Math.hypot(P.x+2195,P.z+2262)),on=","Math.hypot(P.x+2195,P.z+2262),Math.hypot(P.x+1626,P.z+1943)-20,Math.hypot(P.x+1680,P.z+1832)),on=")
r("[74,140,11.2,14.6,1]],go=","[74,140,11.2,14.6,1],[-56,62,249,251.6,0,1,.12],[-56,40,275.4,277.4,0,1,.12],[-60,-29,160,232,0,1],[29,73,160,232,0,1],[-2.6,2.6,42,142,0,1,.05],[-60,60,28,37,0,1],[176,181,312,340,0,1]],F=f=>f?ImW:HsW,go=")
r("if(hFree(u,v,.7)&&!HL.S.some(s=>Math.hypot(s[0]-u,s[1]-v)<1.5)){","if((a[5]||hFree(u,v,.7))&&!HL.S.some(s=>!s[3]===!a[5]&&Math.hypot(s[0]-u,s[1]-v)<1.5)){")
r("const N=coarse?54:120;for(","const N=coarse?92:200;for(")
r("const f=HsW(s[0],s[1]),e=HsW(p.u,p.v);","p.f=s[3]?1:0;p.y=p.f?.12:.03;const f=F(p.f)(s[0],s[1]),e=F(p.f)(p.u,p.v);")
r("p.a=[0,0,0,1,2,2,3,4][i%8];","p.a=[0,0,0,1,2,2,3,4,5,5,6,7,8,9,9,10,11][i%17];p.f=AR[p.a][5]?1:0;p.y=p.f?AR[p.a][6]||.03:p.a>2?.14:.03;")
r("const a=HsW(p.u,p.v),b=HsW(p.u+dx/e,p.v+dz/e);","const a=F(p.f)(p.u,p.v),b=F(p.f)(p.u+dx/e,p.v+dz/e);")
r("const[pu,pv]=HsU(P.x,P.z),bs=Math.abs(P.v);\n  for(const p of HL.P){","const U0=HsU(P.x,P.z),U1=ImU(P.x,P.z),bs=Math.abs(P.v);\n  for(const p of HL.P){const[pu,pv]=p.f?U1:U0;")
r("const[x,z]=HsW(p.u+p.ox,p.v+p.oz);","const[x,z]=F(p.f)(p.u+p.ox,p.v+p.oz);")
r("wput(PO[p.q],x,p.a>2?.14:.03,z,","wput(PO[p.q],x,p.y,z,")
r("Object.assign(window.LR,{HL,","Object.assign(window.LR,{ImW,ImU,HL,")
open('/home/claude/game/game.js','w').write(s)
# the long building opposite the Imambara is the Naubat Khana, now modelled
s=open('/home/claude/game/game.js').read()
r("for(let i=0;i<v.length;i+=2)if(HOLE(v[i],v[i+1],1))return false;return true})}","for(let i=0;i<v.length;i+=2)if(HOLE(v[i],v[i+1],1))return false;if(!iFar(v[0],v[1])){const[a,b]=ImU(v[0],v[1]);if(a>-20&&a<110&&b>270&&b<299)return false}return true})}")
open('/home/claude/game/game.js','w').write(s)
# a fight started at the Bara Imambara plays its film on Rumi Darwaza next door, never on a mosque roof
s=open('/home/claude/game/game.js').read()
r("14:'mela',16:'airport'}","14:'mela',16:'airport',18:'rumi'}")
open('/home/claude/game/game.js','w').write(s)
# ---------- Gomti side: New Pakka Pul, river road, Kudiya Ghat, tiraha, Sitapur Road; terrace edges of the Imambara solid ----------
s=open('/home/claude/game/game.js').read()
r("['azad','',-1574,-1965]]","['azad','',-1574,-1965],['pulb','',-1675,-2282],['nadi','',-1760,-2200]]")
r("p.ht=h;p.hu=1;if(h<2.6)p.nd=1;C.solid.push(p)}}}else try{","p.ht=h;p.hu=1;if(h<2.6)p.nd=1;if(L[0]==='bara')p.pl=1;C.solid.push(p)}}}if(!e.sol||e.lg)try{")
r("v.nd&&G.kind==='dev'||PB&&(","v.nd&&G.kind==='dev'||v.pl&&(!PB||P.y>v.pl)||PB&&(")
r("if(id===152)w=20;","if(id===152)w=20;if(id===318)w=13;")
r("function iLamps(){","""const RVM=[[-1869,-2190],[-1828,-2176.5],[-1768.5,-2153.5],[-1733.5,-2138],[-1701,-2128.5],[-1647,-2123.5],[-1608,-2127],[-1554,-2134.5],[-1508,-2129.5],[-1480,-2118],[-1456,-2100],[-1419,-2057]],rvD=(x,z)=>{let b=1e9;for(let k=1;k<RVM.length;k++){const a=RVM[k-1],c=RVM[k],dx=c[0]-a[0],dz=c[1]-a[1],t=clamp(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz),0,1);b=Math.min(b,Math.hypot(a[0]+dx*t-x,a[1]+dz*t-z))}return b};
const rBox=(x,z)=>x>-2150&&x<-1390&&z>-2460&&z<-1960,rvMed=(x,z)=>rBox(x,z)&&x>-1862&&x<-1424&&rvD(x,z)<6.2;
const rZone=(x,z)=>{if(!rBox(x,z))return false;if(x<-1755&&z<-2160&&x>-2130&&!(z<-2380&&x<-1960))return true;const d=rvD(x,z);return d<48||x>-1640&&x<-1420&&z>-2130&&z<-1990||Math.abs((x+1760)*.808+(z+2166)*.589)<26&&z<-2150};
const rBr=(x,z)=>rBox(x,z)&&Math.abs((x+1760)*.808+(z+2166)*.589)<9&&z<-2185;
function rTrees(){let q=29;const r=()=>(q=(q*16807)%2147483647)/2147483647,put=(x,z,s)=>{if(!clearOf(null,x,z,3.2)||HOLE0r(x,z))return;const k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([r()<.4?0:1,x,z,s||1+r()*.7,r()*6.28])},lamp=(x,z,h)=>{const k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([3,x,z,1,h])};
  const HOLE0r=(x,z)=>z<-2189&&x>-1752&&!(x<-1600&&z<-2400)||x>-1800&&x<-1752&&z<-2200||Math.hypot(x+1882,z+2190)<24||Math.hypot(x+1861,z+2217)<14||Math.hypot(x+1795,z+2286)<11||Math.abs((x+1988)*.93+(z+2229)*.36)<13&&Math.hypot(x+1988,z+2229)<48||iFar(x,z)===false&&(([a,b])=>b<301&&a<118||a>136&&a<196&&b>296&&b<412||a>180&&a<262&&b>290&&b<395)(ImU(x,z));
  for(let k=1;k<RVM.length;k++){const a=RVM[k-1],c=RVM[k],L=Math.hypot(c[0]-a[0],c[1]-a[1]),ux=(c[0]-a[0])/L,uz=(c[1]-a[1])/L;for(let d=0;d<L;d+=8.5)for(const s of[-1,1]){for(let e=0;e<3;e++){const o=s*(17+e*9+r()*5),dd=d+r()*5;put(a[0]+ux*dd-uz*o,a[1]+uz*dd+ux*o)}}
    for(let d=10;d<L;d+=30)for(const s of[-1,1]){const x=a[0]+ux*d-uz*11.6*s,z=a[1]+uz*d+ux*11.6*s;if(clearOf(null,x,z,.9))lamp(x,z,Math.atan2(uz,-ux)+(s>0?0:Math.PI)+Math.PI)}}
  for(let i=0;i<150;i++){const x=-1810-r()*300,z=-2205-r()*210;put(x,z,.72+r()*.3)}
  for(let i=0;i<34;i++){const t=r();put(-1800-r()*14,-2215-t*120,.8+r()*.4)}
  for(let i=0;i<26;i++)put(-1640+r()*190,-2015-r()*85);
  {const B=(a,b,s)=>{const[x,z]=ImW(a,b),k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([r()<.5?0:1,x,z,s,r()*6])};for(const[a,b,s]of[[212,346,2.0],[234,352,2.2],[241,360,1.8],[214,362,1.9],[206,284,1.9],[216,284,1.7],[226,287,2.1],[238,296,1.8],[247,306,2],[258,318,1.8],[270,330,2],[112,240,1.6],[126,240,1.8],[142,242,1.7],[158,243,1.9],[174,245,1.7],[178,392,1.8],[172,384,1.6],[136,338,1.6],[134,322,1.7],[128,310,1.5],[140,352,1.6]])B(a,b,s);}
  {const[x,z]=HsW(121,30),k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([0,x,z,2.1,1]);const[x2,z2]=HsW(128.5,29),k2=tij(x2,z2).join(',');(XT[k2]||(XT[k2]=[])).push([1,x2,z2,1.8,2])}
  for(let d=44;d<250;d+=29)for(const s of[-1,1])lamp(-1760+d*.589-s*.808*7,-2166-d*.808-s*.589*7,s>0?Math.PI+.63:.63)}
function iLamps(){rTrees();""")
r("||iZone(x,z))continue;if(b[k+12]","||iZone(x,z)||rZone(x,z))continue;if(b[k+12]")
r("if(a>-20&&a<110&&b>270&&b<299)return false}return true})}","if(a>-20&&a<110&&b>270&&b<299)return false}if(Math.hypot(v[0]+1988,v[1]+2231)<45)return false;return true})}")
r("q[0]===4&&iZone(q[1],q[2])","q[0]===4&&(iZone(q[1],q[2])||rZone(q[1],q[2]))||q[0]===3&&(rvMed(q[1],q[2])||rBr(q[1],q[2]))||q[0]<2&&rBr(q[1],q[2])")
r("const wd=(l===23||l===22)&&iWide(x,z);","const wd=(l===23||l===22)&&iWide(x,z)||l===25&&rvMed(x,z);")
r("wd?21:l,255,255,255,0)}","wd?21:l,255,255,255,0)}")
r("return!(l===25?hMed:iWide)(","return!(l===25?(x,z)=>hMed(x,z)||rvMed(x,z):iWide)(")
r("||iWide((ax+bx)/2,(az+bz)/2))continue;","||iWide((ax+bx)/2,(az+bz)/2)||kind===2&&rvMed((ax+bx)/2,(az+bz)/2))continue;")
r("0,L/4,0,.85,0xb9a98e,.6);if(r){","0,L/4,0,.85,0xb9a98e,.6);if(r&&!rBr((ax+bx)/2,(az+bz)/2)){")
# setts on the short road from the tiraha to Husainabad Trust Road
r("else if(abs(L-23.)<.4&&za>424.","else if(abs(L-21.)<.4&&za>118.&&za<214.&&zc>8.&&zc<90.){L=32.;uT*=2.;}else if(abs(L-23.)<.4&&za>424.")
# start places
r("['Bara Imambara',-1675.5,-1991,-1639.5,-1956]];const BI=STARTS.length-2;","['Bara Imambara',-1675.5,-1991,-1639.5,-1956],['Naya Pakka Pul',-1800,-2163,-1742,-2190]];const BI=STARTS.length-3;")
r("(o=>{o.splice(1,0,o.pop());return o.join('')})","(o=>{const b=o.pop(),a=o.pop();o.splice(1,0,a,b);return o.join('')})")
r("18:'rumi'}","18:'rumi',19:'rumi'}")
# people, carts, waiting autos in plain world coordinates
r("F=f=>f?ImW:HsW,","F=f=>f===2?(u,v)=>[u,v]:f?ImW:HsW,")
r("[176,181,312,340,0,1]],","[176,181,312,340,0,1],[-1812,-1722,-2170,-2118,0,2,.1],[-1908,-1852,-2224,-2160,0,2,.1],[-1798,-1784,-2318,-2262,0,2,.1],[-1470,-1400,-2030,-1925,0,2,.1]],")
r("(a[5]||hFree(u,v,.7))&&!HL.S.some(s=>!s[3]===!a[5]&&","(a[5]===1||(a[5]===2?clearOf(null,u,v,.9):hFree(u,v,.7)))&&!HL.S.some(s=>(s[3]|0)===(a[5]|0)&&")
r("p.f=s[3]?1:0;p.y=p.f?.12:.03;","p.f=s[3]|0;p.y=p.f?.12:.03;")
r("[0,0,0,1,2,2,3,4,5,5,6,7,8,9,9,10,11][i%17];p.f=AR[p.a][5]?1:0;","[0,0,0,1,2,2,3,4,5,5,6,7,8,9,9,10,11,12,12,12,13,13,14,15][i%24];p.f=AR[p.a][5]|0;")
r("const[pu,pv]=p.f?U1:U0;","const[pu,pv]=p.f===2?[P.x,P.z]:p.f?U1:U0;")
r("const N=coarse?92:200;for(","const N=coarse?120:270;for(")
r("Math.hypot(P.x+1680,P.z+1832)),on=","Math.hypot(P.x+1680,P.z+1832),Math.hypot(P.x+1765,P.z+2160),Math.hypot(P.x+1880,P.z+2195),Math.hypot(P.x+1450,P.z+1990)),on=")
r("const[x,z]=(q[7]?ImW:HsW)(q[0],q[1]);","const[x,z]=q[7]===2?q:(q[7]?ImW:HsW)(q[0],q[1]);")
r("const c=(f?ImW:HsW)(a,v),","const c=f===2?[a,v]:(f?ImW:HsW)(a,v),")
r("if(f||hFree(a,v,2)){","if(f===1||(f===2?clearOf(null,a,v,.9):hFree(a,v,2))){")
r("...row('auto',3,-34,272.4,3.6,J,1)]","...row('auto',3,-34,272.4,3.6,J,1),...row('auto',5,-1800,-2141,3,.5,2),...row('auto',3,-1868,-2168,3.1,.4,2)]")
r("...row('erick2',3,-33,253.4,3.7,J+Math.PI,1)]","...row('erick2',3,-33,253.4,3.7,J+Math.PI,1),...row('erick2',5,-1735,-2116,2.9,-.4,2),...row('erick2',3,-1908,-2196,2.6,1.2,2)]")
r("hw:.5,hl:1,ok:true,y:.12})}}\nfunction hPark(){","""hw:.5,hl:1,ok:true,y:.12})}
  for(const[x,z,h,k]of[[-1783,-2141,-.4,1],[-1777,-2138.5,-.4,5],[-1720,-2113,.35,4],[-1713,-2110.5,.35,0],[-1903,-2181,1.2,4],[-1852,-2202,2.8,2],[-1792,-2272,-1.6,7],[-1452,-2030,1.2,3]]){if(!clearOf(null,x,z,1.2))continue;HL.S.push([x,z,1,2]);ST.push({x,z,h,k,c:CART[k%6],hw:.5,hl:1,ok:true,y:.05})}}
function hPark(){""")
r("p.v=s[1]-s[2]*rr(1.2,2.3);","p.v=s[1]-s[2]*rr(1.2,2.3)*(s[3]===2&&rnd()<.5?-1:1);")
r("Math.hypot(a-224,b-341)<28||a>136","a>192&&a<258&&b>306&&b<378||a>136")
r("FCLR=[","FCLR=[[-1861,-2217,14],[-1795,-2286,9],")
r("FCLR.slice(2)","FCLR.slice(4)")
open('/home/claude/game/game.js','w').write(s)
s=open('/home/claude/game/game.js').read()
r("||distance(vec2(ix,iy),vec2(224.,341.))<72.)){L=33.;uT*=3.;}","||distance(vec2(ix,iy),vec2(224.,341.))<72.)){L=33.;uT*=3.;}\n         else if(abs(L-24.)<.4&&(vWP.x>-1830.&&vWP.x<-1420.&&vWP.z>-2215.&&vWP.z<-2075.||vWP.x>-2130.&&vWP.x<-1750.&&vWP.z<-2160.&&vWP.z>-2400.)){L=25.;uT*=1.5;}")
open('/home/claude/game/game.js','w').write(s)
s=open('/home/claude/game/game.js').read()
r("for(const[x,z,h,l,w]of C.arch)for(","for(const[x,z,h,l,w]of C.arch.filter(a=>!(rBox(a[0],a[1])&&Math.abs((a[0]+1760)*.808+(a[1]+2166)*.589)<14)))for(")
open('/home/claude/game/game.js','w').write(s)
# ---------- landmark floors: several models can share a spot (gates, hall, mosque), so all their maps are read, not only the first one loaded
s=open('/home/claude/game/game.js').read()
i=s.index("function lmHas(x,z){"); j=s.index("const qyChB=")
s=s[:i]+"""const lmIx=(G_,x,z)=>{const i=Math.floor((x-G_.a)/G_.S),j=Math.floor((z-G_.b)/G_.S);return i>=0&&j>=0&&i<G_.w&&j<G_.h?j*G_.w+i:-1};
function lmHas(x,z){for(const G_ of LMG){const q=lmIx(G_,x,z);if(q>=0&&G_.NR[q]===1)return true}return false}
function lmGround(x,z,y){let best=0;for(const G_ of LMG){const q=lmIx(G_,x,z);if(q<0)continue;for(let e=0;e<3;e++){const f=G_.F[q*3+e];if(f>-90&&f<=y+1.65&&f>best)best=f}}return best}
function lmWall(x,z,y){for(const G_ of LMG){const q=lmIx(G_,x,z);if(q<0)continue;for(let e=0;e<3;e++){const l=G_.Wl[q*6+e*2],u=G_.Wl[q*6+e*2+1];if(l>-90&&l<y+1.5&&u>y+1.65)return true}}return false}
"""+s[j:]
# the narrow sett road in front of Kudiya Ghat
r("function iLamps(){rTrees();","""const KCL=[[-1887,-2181],[-1902.5,-2138],[-1916.5,-2100]],KL1=Math.hypot(15.5,43),KW=(t,o)=>{const k=t<KL1?0:1,a=KCL[k],b=KCL[k+1],L=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L,d=t-(k?KL1:0);return[a[0]+ux*d+uz*o,a[1]+uz*d-ux*o]},kUV=(x,z)=>{let R=[0,99];for(let k=0;k<2;k++){const a=KCL[k],b=KCL[k+1],L=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L,d=(x-a[0])*ux+(z-a[1])*uz,e=clamp(d,k?0:-9,k?L+9:L),px=a[0]+ux*e,pz=a[1]+uz*e,D=Math.hypot(x-px,z-pz);if(D<Math.abs(R[1]))R=[e+(k?KL1:0),((x-px)*uz-(z-pz)*ux<0?-1:1)*D]}return R};
const kIn=(x,z,w)=>{if(x<-1945||x>-1865||z<-2195||z>-2085)return false;const[t,o]=kUV(x,z);return Math.abs(o)<w&&t>4&&t<79};
function kLamps(){for(const[t,s]of[[10,1],[24,-1],[31,1],[44,-1],[48,1],[64,-1],[68,1]]){const[x,z]=KW(t,s*5.3),k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([3,x,z,1,s>0?2.79:-.35])}}
function iLamps(){rTrees();kLamps();""")
r("||l===25&&rvMed(x,z);","||l===25&&rvMed(x,z)||(l===23||l===22||l===25)&&kIn(x,z,12);")
r("return!(l===25?(x,z)=>hMed(x,z)||rvMed(x,z):iWide)(","return!(l===25?(x,z)=>hMed(x,z)||rvMed(x,z)||kIn(x,z,12):(x,z)=>iWide(x,z)||kIn(x,z,12))(")
r("||iWide((ax+bx)/2,(az+bz)/2)||kind===2&&","||iWide((ax+bx)/2,(az+bz)/2)||kIn((ax+bx)/2,(az+bz)/2,12)||kind===2&&")
r("t.t=t.t.filter(q=>!(q[0]<2&&iClr(q[1],q[2])||","t.t=t.t.filter(q=>!(kIn(q[1],q[2],q[0]<2?14.5:9)||q[0]<2&&iClr(q[1],q[2])||")
r("const put=(u,v)=>{const[x,z]=HsW(u,v);if(","const put=(u,v)=>{const[x,z]=HsW(u,v);if(kIn(x,z,15)||")
r("if(!clearOf(null,x,z,3.2)||HOLE0r(x,z))return;","if(!clearOf(null,x,z,3.2)||HOLE0r(x,z)||kIn(x,z,15))return;")
r("if(id===318)w=13;","if(id===318)w=13;if(id===398||id===399)w=4;")
r("function graph(){C.E=C.edges.map(([c,o,w,n,a,b,p,x],id)=>{const s=[0];","function graph(){C.E=C.edges.map(([c,o,w,n,a,b,p,x],id)=>{if(id===398||id===399)p=id===398?[-1902,-2139,-1900.6,-2135.5,-1911.6,-2106,-1914,-2100]:[-1920,-2103,-1916.6,-2106.5,-1905.3,-2136.6,-1902,-2139];const s=[0];")
r("function ground(x,z,yb){","function ground(x,z,yb){if(x>-1945&&x<-1865&&z>-2195&&z<-2085){const[t,o]=kUV(x,z);if(t>6.5&&t<76.5&&Math.abs(o)>4.5&&Math.abs(o)<8.6)return .16}")
r("&&zc>8.&&zc<90.){L=32.","&&zc>8.&&zc<95.){L=32.")
r("F=f=>f===2?(u,v)=>[u,v]:f?ImW:HsW,","F=f=>f===3?KW:f===2?(u,v)=>[u,v]:f?ImW:HsW,")
r("[-1470,-1400,-2030,-1925,0,2,.1]],","[-1470,-1400,-2030,-1925,0,2,.1],[9,75,5,8.3,0,3,.16],[9,75,-8.3,-5,0,3,.16]],")
r("12,12,12,13,13,14,15][i%24]","12,12,12,13,13,14,15,16,16,16,17][i%28]")
r("(a[5]===1||(a[5]===2?","(a[5]===1||a[5]===3||(a[5]===2?")
r("const[pu,pv]=p.f===2?[P.x,P.z]:","const[pu,pv]=p.f===3?U3:p.f===2?[P.x,P.z]:")
r("U1=ImU(P.x,P.z),bs=","U1=ImU(P.x,P.z),U3=kUV(P.x,P.z),bs=")
r("const N=coarse?120:270;for(","const N=coarse?132:300;for(")
# snack carts at the corner and on the way
r("for(const[x,z,h,k]of[[-1783,-2141,-.4,1],","{const K=(t,o,k)=>{const[x,z]=KW(t,o),[a,b]=KW(t,0),h=Math.atan2(a-x,b-z)-Math.PI/2;ST.push({x,z,h:h+HL.kr,k,c:CART[k%6],hw:.5,hl:1,ok:true,y:.16});HL.S.push([t,o,o>0?1:-1,3])};K(69,7.6,1);K(44.5,7.5,5);K(30,-7.5,1);K(48,-7.5,4);K(72,-7.4,7)}\n  for(const[x,z,h,k]of[[-1783,-2141,-.4,1],")
r("const HL={P:null,","const HL={kr:Math.PI,P:null,")
r("p.f=s[3]|0;p.y=p.f?.12:.03;","p.f=s[3]|0;p.y=p.f===3?.16:p.f?.12:.03;")
r("Object.assign(window.LR,{ImW,","Object.assign(window.LR,{KW,kUV,ImW,")
open('/home/claude/game/game.js','w').write(s)
# on stairs of the landmarks the bike follows the slope with both wheels instead of sinking into the treads
s=open('/home/claude/game/game.js').read()
r("if(!jumpStep(dt,gy,sp)){trickSettle(dt);gy-=gaddha(dt,sp);const dy=gy-P.y;","if(!jumpStep(dt,gy,sp)){trickSettle(dt);gy-=gaddha(dt,sp);let lp=0,lz=0;if(LMG.length&&!P.fl&&lmHas(P.x,P.z)){const s=Math.sin(P.h)*.62,c=Math.cos(P.h)*.62,a=ground(P.x+s,P.z+c,P.y),b=ground(P.x-s,P.z-c,P.y);if(Math.abs(a-gy)<.85&&Math.abs(b-gy)<.85&&a>-1&&b>-1){lp=Math.atan2(a-b,1.24);if(Math.abs(a-b)>.1){gy=Math.max(gy-.05,(a+b)/2+.03);lz=1}}}P.lp=damp(P.lp||0,lp,13,dt);if(lz&&P.y<gy-.1&&gy-P.y<1.7)P.y=Math.max(P.y,Math.min(gy-.1,P.y+5*dt));const dy=gy-P.y;")
r("P.vy=0}}}P.ap=J.ap;","P.vy=0}}}else P.lp=0;P.ap=J.ap+(P.lp||0);")
open('/home/claude/game/game.js','w').write(s)
# ---------- Chhota Imambara: courtyard, tank, tombs, gate, bazaar road in front ----------
s=open('/home/claude/game/game.js').read()
r("['nadi','',-1760,-2200]]","['nadi','',-1760,-2200],['chbag','',-2540,-2314]]")
r("const iZone=(x,z)=>{","""const ChU=(x,z)=>[(x+2574)*.906+(z+2238)*.423,(x+2574)*.423-(z+2238)*.906],ChW=(a,b)=>[-2574+a*.906+b*.423,-2238+a*.423-b*.906],chIn=(x,z,p)=>{if(x<-2720||x>-2400||z<-2470||z>-2160)return false;const[a,b]=ChU(x,z);return Math.abs(a)<64+p&&b>-26-p&&b<149+p};
const chTr=(x,z)=>{if(x<-2720||x>-2400||z<-2470||z>-2160)return false;const[a,b]=ChU(x,z);if(Math.abs(a)<13&&b>140&&b<180)return true;if(!(Math.abs(a)<64&&b>-28&&b<149))return false;return!(Math.abs(a)>49&&Math.abs(a)<60&&b>44&&Math.sin(a*5.1+b*2.3)>.1)};
const iZone=(x,z)=>{if(chIn(x,z,5))return true;{if(x>-2720&&x<-2400&&z>-2470&&z<-2160){const[a,b]=ChU(x,z);if(Math.abs(a)<34&&b>140&&b<181)return true}}""")
r("t.t=t.t.filter(q=>!(kIn(","t.t=t.t.filter(q=>!(q[0]!==3&&chTr(q[1],q[2])||q[0]===3&&chIn(q[1],q[2],0)||kIn(")
r("const hPave=(x,z)=>{","const hPave=(x,z)=>{if(chIn(x,z,0)){const[a,b]=ChU(x,z);return Math.abs(a)<17||b<44||b>126}")
r("       if(up_){vec2 iq=vWP.xz-vec2(-1714.,-1727.);","""       if(up_&&(abs(L-24.)<.4||abs(L-25.)<.4)){vec2 cq=vWP.xz-vec2(-2574.,-2238.);float qx=abs(dot(cq,vec2(.906,.423))),qy=dot(cq,vec2(.423,-.906));
         if(qx<62.&&qy>-24.&&qy<146.){bool lw=qx>14.5&&qy>40.&&qy<124.;if(lw&&L<24.5){L=25.;uT*=1.5;}else if(!lw){uT*=L<24.5?3.:2.;L=33.;}}
         else if(qx<66.&&qy>-28.&&qy<182.&&L<24.5){L=33.;uT*=3.;}}
       if(up_){vec2 iq=vWP.xz-vec2(-1714.,-1727.);""")
r("['Naya Pakka Pul',-1800,-2163,-1742,-2190]];const BI=STARTS.length-3;","['Naya Pakka Pul',-1800,-2163,-1742,-2190],['Chhota Imambara',-2466,-2362,-2512,-2371]];const BI=STARTS.length-4;")
r("const b=o.pop(),a=o.pop();o.splice(1,0,a,b);","const c=o.pop(),b=o.pop(),a=o.pop();o.splice(1,0,a,b,c);")
r("18:'rumi',19:'rumi'}","18:'rumi',19:'rumi',20:'clock'}")
r("'Chhota Imambara',-2574,-2238,[-2530,-2300],","'Chhota Imambara',-2574,-2238,[-2509,-2379],")
r("F=f=>f===3?KW:","F=f=>f===4?ChW:f===3?KW:")
r("[9,75,-8.3,-5,0,3,.16]],","[9,75,-8.3,-5,0,3,.16],[8,13,42,122,0,4,.05],[-13,-8,42,122,0,4,.05],[-22,22,30,39,0,4,.04],[-12,12,127,141,0,4,.04],[-50,50,151,152.8,0,4,.14],[-50,50,163.6,165.4,0,4,.14]],")
r("16,16,16,17][i%28]","16,16,16,17,18,19,20,21,22,22,23,23][i%36]")
r("(a[5]===1||a[5]===3||","(a[5]===1||a[5]>2||")
r("const[pu,pv]=p.f===3?U3:","const[pu,pv]=p.f===4?U4:p.f===3?U3:")
r("U3=kUV(P.x,P.z),bs=","U3=kUV(P.x,P.z),U4=ChU(P.x,P.z),bs=")
r("const N=coarse?132:300;for(","const N=coarse?165:380;for(")
r("Math.hypot(P.x+1450,P.z+1990)),on=","Math.hypot(P.x+1450,P.z+1990),Math.hypot(P.x+2525,P.z+2340)),on=")
r("{const K=(t,o,k)=>{","for(const[a,b,k]of[[-34,152,4],[-28,152,1],[-20,152,6],[22,152,5],[29,152,2],[37,152,3],[-36,164.4,0],[34,164.4,7],[41,164.4,4]]){const[x,z]=ChW(a,b),c=ChW(a,158),h=Math.atan2(c[0]-x,c[1]-z)+Math.PI/2;HL.S.push([a,b,b<158?-1:1,4]);ST.push({x,z,h,k,c:CART[k%6],hw:.5,hl:1,ok:true,y:.14})}\n  {const K=(t,o,k)=>{")
r("p.y=p.f===3?.16:p.f?.12:.03;","p.y=p.f===3?.16:p.f===4?.14:p.f?.12:.03;")
r("Object.assign(window.LR,{KW,","Object.assign(window.LR,{ChW,ChU,KW,")
open('/home/claude/game/game.js','w').write(s)
