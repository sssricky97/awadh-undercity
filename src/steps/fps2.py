# phone smoothness, second pass: rivals look only at ramps near them, street things placed over three frames, picture size knows when the processor is the limit
import os
p=os.path.join(os.path.dirname(__file__),'..','game.js'); s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("for(const j of JR)if(Math.hypot(j.x-u.x,j.z-u.z)<36)see(","if(!u.jn||Math.abs(u.x-u.jx)+Math.abs(u.z-u.jz)>24){u.jx=u.x;u.jz=u.z;u.jn=JR.filter(j=>Math.abs(j.x-u.x)<62&&Math.abs(j.z-u.z)<62)}for(const j of u.jn)if(Math.hypot(j.x-u.x,j.z-u.z)<36)see(")
r("function foliage(x,z,force){if(!force&&Math.hypot(x-lastF[0],z-lastF[1])<5&&!bhdTurned())return;lastF=[x,z];bhdSet();","let FQ=null;/* phones: the second and third part of the placing wait for the next two frames */function foliage(x,z,force){if(FQ&&!force){FQ.shift()();if(!FQ.length)FQ=null;return}FQ=null;if(!force&&Math.hypot(x-lastF[0],z-lastF[1])<(coarse?clamp(Math.abs(P.v)*.36,5,11):5)&&!bhdTurned())return;force=force||lastF[0]>1e8||Math.hypot(x-lastF[0],z-lastF[1])>40;lastF=[x,z];bhdSet();")
r("  stalls(x,z);nakas(x,z);festStatic(x,z);parkStatic(x,z);\n  [PO.lamp","  const p2=()=>{stalls(x,z);nakas(x,z);festStatic(x,z);parkStatic(x,z)},p3=()=>{\n  [PO.lamp")
r("<420)?ARC.length:0;lightMap(x,z,K)}","<420)?ARC.length:0;lightMap(x,z,K)};if(coarse&&!force&&G.mode==='play')FQ=[p2,p3];else{p2();p3()}}")
# picture size
r("const PRT={p:0,f:0};","const PRT={p:0,f:0},CPT={s:0,t:0};/* CPT: our own time in the frame; when that is most of it, a smaller picture can't help */")
r("function frame_(now){let dt=","function frame_(now){const c0=performance.now();try{frame1(now)}finally{CPT.s+=performance.now()-c0}}\nfunction frame1(now){let dt=")
r("if(slowT>.5){const f=slowT/frames;frames=slowT=0;","if(slowT>.5){const f=slowT/frames,cb=coarse&&CPT.s/1000/frames>f*.56;CPT.s=0;CPT.t+=slowT;if(ups>8&&CPT.t>40)ups=0;frames=slowT=0;")
r("if(f>1/51){slow+=.5;fast=0}else{slow=0;fast=f<1/56?fast+.5:0}","if(f>1/(coarse?47:51)){slow+=.5;fast=0}else{slow=0;fast=f<1/(coarse?53:56)?fast+.5:0}")
r("if(slow>=1){slow=0;if(ups&&fast<4)ups=9;","if(slow>=1){slow=0;if(ups){ups=9;CPT.t=0}")
r("else if(Q.pr>PRMIN+.01){","else if(Q.pr>PRMIN+.01&&!(cb&&Q.pr<=PRMAX*.78)){")
r("if(fast>=10&&ups<2&&","if(fast>=(coarse?5:10)&&ups<(coarse?5:2)&&")
r("Q.pr=Math.min(PRMAX,Q.pr*1.08);size()}","Q.pr=Math.min(PRMAX,Q.pr*1.08);size();autoSave()}")
r("store.set('lr-auto2',{t:Date.now(),","store.set('lr-auto2',{v:3,t:Date.now(),")
r("if(ok&&a.p<1&&a.p>.4){Q.pr=Math.max(PRMIN,PRMAX*a.p);","if(ok&&a.p<1&&a.p>.4){Q.pr=Math.max(PRMIN,PRMAX*(a.v===3?a.p:Math.max(a.p,.74)));")
r("of ${fr.toFixed(1)}\\npicture","of ${fr.toFixed(1)}, worst ${pfStats(PF.fr).worst.toFixed(0)}\\npicture")
open(p,'w').write(s)
