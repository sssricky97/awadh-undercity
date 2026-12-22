# ---------- Burlington -> Husainganj -> Charbagh, rebuilt after the user's 60 street photos. Part 1: up to the start of Motilal Nehru Marg ----------
import json as _j
s=open('/home/claude/game/game.js').read()
r("['chbag','',-2540,-2314]]","['chbag','',-2540,-2314],['burl','',740,1390],['vsm','',590,1430],['husg','',450,1550]]")
_t=_j.load(open('/home/claude/bl/cb1_trees.json'))
r("const ChU=(x,z)=>","""const BLN=[[[721,1377],[611,1420.6],[587,1429.7],[570,1436.2],[533,1451.9],[516,1460.6],[503,1468.2],[490,1476.3]],[[458.2,1520],[448.8,1548],[421.6,1649],[405,1712]],[[727,1375],[846,1325],[905,1298]],[[727,1384],[737,1410],[752,1447],[775,1500]],[[720.5,1370],[694.5,1299]]],BLS=BLN.map(P=>{const s=[0];for(let i=1;i<P.length;i++)s.push(s[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));return s});
/* road frames: t metres along, o metres to the right of travel; 0 Vidhan Sabha Marg, 1 Motilal Nehru Marg, 2 toward Vidhan Sabha, 3 and 4 Cantonment Road */
const bFar=(x,z)=>x<340||x>970||z<1230||z>1770,BLW=(l,t,o)=>{const P=BLN[l],S=BLS[l];let k=0;while(k<P.length-2&&t>S[k+1])k++;const a=P[k],b=P[k+1],L=S[k+1]-S[k],dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L,e=t-S[k];return[a[0]+dx*e-dz*o,a[1]+dz*e+dx*o]},BLU=(l,x,z)=>{const P=BLN[l],S=BLS[l];let R=[0,1e4],m=1e9;for(let k=0;k<P.length-1;k++){const a=P[k],b=P[k+1],L=S[k+1]-S[k],dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L,px=x-a[0],pz=z-a[1],e=px*dx+pz*dz,q=clamp(e,k?0:-40,k===P.length-2?L+40:L),d=Math.hypot(px-dx*q,pz-dz*q);if(d<m){m=d;const s=pz*dx-px*dz;R=[S[k]+q,s<0?-d:d]}}return R};
const bHit=(x,z,w)=>{if(bFar(x,z))return false;if(Math.hypot(x-466,z-1496)<w[5])return true;for(let l=0;l<5;l++){const[t,o]=BLU(l,x,z);if(Math.abs(o)<w[l]&&t>-2&&t<[254,192,109,88,58][l])return true}return false};
const bZone=(x,z)=>bHit(x,z,[38,36,38,44,36,58]),bRd=(x,z)=>bHit(x,z,[11.6,10.1,11.6,0,0,29]);
const bFoot=(x,z)=>{if(bFar(x,z))return false;for(let l=0;l<3;l++){const[t,o]=BLU(l,x,z),a=l===1?10:11.5,b=l===1?14.8:16.4,q=Math.abs(o);if(q>a&&q<b&&t>16&&t<[236,192,106][l]&&!(l===0&&(o>0&&t>140&&t<163||o<0&&t>111&&t<126)))return true}return false};
const ChU=(x,z)=>""")
r("t.t=t.t.filter(q=>!(q[0]!==3&&chTr(","t.t=t.t.filter(q=>!(!bFar(q[1],q[2])&&(q[0]===3?bHit(q[1],q[2],[18,16,18,0,0,26]):bHit(q[1],q[2],[34,32,34,32,30,60]))||q[0]!==3&&chTr(")
s=s.replace("kIn(x,z,12)","(kIn(x,z,12)||bRd(x,z))")
r("||kIn((ax+bx)/2,(az+bz)/2,12)||kind===2&&","||kIn((ax+bx)/2,(az+bz)/2,12)||bHit((ax+bx)/2,(az+bz)/2,[17,15.5,17,0,0,24])||kind===2&&")
r("{if(hMed(ox+ax,oz+az))continue;","{if(hMed(ox+ax,oz+az)||bHit(ox+ax,oz+az,[0,0,0,0,0,24]))continue;")
r("if(HOLE(x,z,Math.max(w,d)/2+.5)||hZone(x,z)||iZone(x,z)||rZone(x,z))continue;","if(HOLE(x,z,Math.max(w,d)/2+.5)||hZone(x,z)||iZone(x,z)||rZone(x,z)||bZone(x,z))continue;")
r("if(Math.hypot(v[0]+1988,v[1]+2231)<45)return false;return true})}","if(Math.hypot(v[0]+1988,v[1]+2231)<45)return false;if(!bFar(v[0],v[1])){let a=0,b=0;for(let i=0;i<v.length;i+=2){if(bHit(v[i],v[i+1],[33,31,33,34,30,50]))return false;a+=v[i];b+=v[i+1]}if(bZone(a*2/v.length,b*2/v.length))return false}return true})}")
r("function iLamps(){rTrees();","const BTR="+_j.dumps(_t).replace(' ','')+";\nfunction iLamps(){rTrees();BTR.forEach(([x,z,s],i)=>{const k=tij(x,z).join(',');(XT[k]||(XT[k]=[])).push([i%3?1:0,x,z,s,i*2.1])});")
r("function ground(x,z,yb){","function ground(x,z,yb){if(!bFar(x,z)&&bFoot(x,z))return .15;")
# start place
r("['Chhota Imambara',-2466,-2362,-2512,-2371]];const BI=STARTS.length-4;","['Chhota Imambara',-2466,-2362,-2512,-2371],['Burlington Chauraha',698,1394.5,611,1429]];const BI=STARTS.length-5;")
r("const c=o.pop(),b=o.pop(),a=o.pop();o.splice(1,0,a,b,c);","const e=o.pop(),c=o.pop(),b=o.pop(),a=o.pop();o.splice(1,0,a,b,c,e);")
r("20:'clock'}","20:'clock',21:'vidhan'}")
# people: one set per neighbourhood
r("function hCrowd(al,dt){const d=Math.min(","function hCrowd(al,dt){const rg=P.x>-600?1:0;if(HL.rg!==rg){(HL.Q=HL.Q||{})[HL.rg|0]=HL.P;HL.rg=rg;HL.P=HL.Q[rg]||null}const dB=bFar(P.x,P.z)?900:Math.min(...[0,1,2].map(l=>Math.abs(BLU(l,P.x,P.z)[1])));const d=Math.min(dB+70,")
r("F=f=>f===4?ChW:","F=f=>f>4?(u,v)=>BLW(f-5,u,v):f===4?ChW:")
r("[-50,50,163.6,165.4,0,4,.14]],","[-50,50,163.6,165.4,0,4,.14],[18,138,12.4,16,0,5,.15],[164,232,12.4,16,0,5,.15],[18,110,-16,-12.4,0,5,.15],[127,232,-16,-12.4,0,5,.15],[18,104,12.4,16,0,7,.15],[18,104,-16,-12.4,0,7,.15],[16,180,10.7,14.3,0,6,.15],[16,180,-14.3,-10.7,0,6,.15]],")
r("i%3===0&&HL.S.length){const s=HL.S[(i/3|0)%HL.S.length];","i%3===0&&HL.S.length){const S_=HL.S.filter(e=>(e[3]>4)===!!rg),s=S_[(i/3|0)%S_.length];")
r("p.a=[0,0,0,1,2,2,3,","p.a=rg?[24,25,26,27,28,29,30,31,24,26,28,29][i%12]:[0,0,0,1,2,2,3,")
r("p.f===4?.14:p.f?.12:.03;","p.f>4?.15:p.f===4?.14:p.f?.12:.03;")
r("const[pu,pv]=p.f===4?U4:","const[pu,pv]=p.f>4?UB[p.f-5]:p.f===4?U4:")
r("U4=ChU(P.x,P.z),bs=","U4=ChU(P.x,P.z),UB=rg?[0,1,2].map(l=>BLU(l,P.x,P.z)):0,bs=")
# carts along the kerb
_c=[(0,22,-13.2,1),(0,37,13.2,4),(0,52,-13.2,2),(0,61,13.3,5),(0,83,-13.2,0),(0,90,13.2,3),(0,106,13.2,1),(0,130,-13.2,6),(0,143,-13.2,4),(0,172,13.2,2),(0,186,-13.2,5),(0,204,13.2,0),(0,226,-13.3,1),(0,229,13.3,4),(2,20,-13.2,4),(2,26,-13.2,1),(2,37,-13.2,5),(2,52,13.2,2),(2,70,13.2,3),(2,84,-13.2,0),(1,21,-11.6,4),(1,34,11.6,1),(1,60,11.6,5),(1,92,11.6,2),(1,110,-11.6,3),(1,142,-11.6,4),(1,158,11.6,0)]
r("  for(const[a,b,k]of[[-34,152,4]","  for(const[l,t,o,k]of"+_j.dumps(_c).replace('(','[').replace(')',']').replace(' ','')+"){const[x,z]=BLW(l,t,o),c=BLW(l,t,0),h=Math.atan2(c[0]-x,c[1]-z)+Math.PI/2;HL.S.push([t,o,o<0?-1:1,l+5]);ST.push({x,z,h,k,c:CART[k%6],hw:.5,hl:1,ok:true,y:.15})}\n  for(const[a,b,k]of[[-34,152,4]") if s.count("  for(const[a,b,k]of[[-34,152,4]")==1 else r("for(const[a,b,k]of[[-34,152,4]","for(const[l,t,o,k]of"+_j.dumps(_c).replace('(','[').replace(')',']').replace(' ','')+"){const[x,z]=BLW(l,t,o),c=BLW(l,t,0),h=Math.atan2(c[0]-x,c[1]-z)+Math.PI/2;HL.S.push([t,o,o<0?-1:1,l+5]);ST.push({x,z,h,k,c:CART[k%6],hw:.5,hl:1,ok:true,y:.15})}for(const[a,b,k]of[[-34,152,4]")
# night: the double lamps in the divider, lit shops and the statue
r("n=mlLight(dot,x,z,n);","""if(!bFar(x,z)){for(const[l,L]of[[0,[24,50,76,102,154,180,206]],[2,[30,56,82]],[1,[18,43,68,118,143,168]]])for(const t of L)for(const s of[-1,1]){const p=BLW(l,t,s*2.7);dot(BW,p[0],p[1],12,.85);n=addGlow(n,p[0],10.1,p[1],1,.86,.6,2.6)}
    for(const[l,a,b]of[[0,20,232],[2,18,104],[1,20,184]])for(let t=a;t<b;t+=7)for(const s of[-1,1]){if(l===0&&(s>0&&t>139&&t<165||s<0&&t>110&&t<127))continue;const p=BLW(l,t,s*(l===1?13.2:14.8));dot(BS2,p[0],p[1],5.5,.62)}dot(BW,466,1496,17,.8);const e=BLW(3,52,-19);dot(BC,e[0],e[1],15,.9)}n=mlLight(dot,x,z,n);""")
r("Object.assign(window.LR,{ChW,","Object.assign(window.LR,{BLW,BLU,bZone,bRd,bFoot,ChW,")
open('/home/claude/game/game.js','w').write(s)
