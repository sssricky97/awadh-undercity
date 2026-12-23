import json
p='/home/claude/repo/src/game.js'; s=open(p).read()
exec(open('/home/claude/bl/vs.py').read().split("if __name__=='__main__':")[0])
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("['hzd','',1020,220]]","['hzd','',1020,220],['vma','',930,1286],['vmb','',1105,1183],['vmc','',1330,1000],['lokb','',1175,965],['vmd','',1505,815]]")
r("[913,146.5]]],BLS","[913,146.5]],"+json.dumps(VM.P).replace(' ','')+"],BLS")
r("7 Hazratganj from the flag mast crossing to the north-west */","7 Hazratganj from the flag mast crossing to the north-west, 8 Vidhan Sabha Marg from Burlington to that crossing */")
r("x>880&&x<1660&&z>90&&z<760),BLW","x>880&&x<1660&&z>90&&z<760||x>800&&x<1620&&z>690&&z<1370||x>1080&&x<1260&&z>860&&z<1140),BLW")
r("if(x>880&&z<760){const[t,o]=BLU(7,x,z);return Math.abs(o)<w[8]&&t>-2&&t<846}",
"if(x>800&&z<1370){if(x>880&&z<760){const[t,o]=BLU(7,x,z);if(Math.abs(o)<w[8]&&t>-2&&t<846)return true}if(z>690){const[t,o]=BLU(8,x,z);if(Math.abs(o)<w[9]&&t>1&&t<962)return true}if(x>970||z<1230)return false}")
for a in ("38,36,38,44,36,58,43,43,42","11.6,10.1,11.6,0,0,29,18,21,18","34,32,34,32,30,60,40,42,36"): r("["+a+"]","["+a+","+a.split(',')[-1]+"]")
r("[18,16,18,0,0,26,17,19,18.6]","[18,16,18,0,0,26,17,19,18.6,18.6]"); r("[17,15.5,17,0,0,24,16,18,18]","[17,15.5,17,0,0,24,16,18,18,18]"); r("[0,0,0,0,0,24,0,0,0]","[0,0,0,0,0,24,0,0,0,0]"); r("[33,31,33,34,30,50,40,40,37]","[33,31,33,34,30,50,40,40,37,37]")
r("const hzPk=(x,z)=>{","/* the grounds of the assembly, of the secretariat across the road and the tower at the crossing */const vsZ=(x,z)=>{if(x<1105||x>1475||z<895||z>1150)return false;if(x<1232&&z<1030)return true;const[t,o]=BLU(8,x,z);return o>0?t>452&&t<764&&o<(t<530?78:62):t>446&&t<768&&o>-40};\nconst hzPk=(x,z)=>{")
r("z<760&&hzPk(x,z)||","z<760&&hzPk(x,z)||vsZ(x,z)||"); r("if(hzPk(v[i],v[i+1]))return false;","if(hzPk(v[i],v[i+1])||vsZ(v[i],v[i+1]))return false;")
r("||bSt(q[1],q[2])||bTri(q[1],q[2]))","||bSt(q[1],q[2])||bTri(q[1],q[2])||vsZ(q[1],q[2]))")
i=s.index("if(x>880&&z<760){const[t,o]=BLU(7,x,z),q=Math.abs(o);return q>11.6"); 
s=s[:i]+"if(x>800&&z<1370){const[t,o]=BLU(8,x,z),q=Math.abs(o);if(q>11.6&&q<18&&t>4&&t<940&&!(Math.abs(t-433)<14||(o>0?Math.abs(t-367)<4:Math.abs(t-635)<8||t>772&&t<820)))return true}"+s[i:]
r("oz>-10&&oz<760))","oz>-10&&oz<1380))")
# trees
rn.seed(8); T=[]
def tr(a,b,sd,o0,o1,st): 
    for t in np.arange(a,b,st):
        c=HZ.W(t+rn.random()*3,sd*(o0+rn.random()*(o1-o0))); 
        if free(c,1.6): T.append([round(c[0],2),round(c[1],2),round(1.5+rn.random()*.7,2)])
tr(450,622,-1,25,33,8); tr(650,762,-1,25,33,7.5); tr(650,762,-1,36,44,9); tr(772,812,1,24,34,7); tr(836,872,1,24,34,7); tr(182,204,1,24,32,7); tr(182,212,-1,24,32,7); tr(217,246,1,24,32,7); tr(906,932,1,24,32,7); tr(752,768,1,24,34,6)
T+= [[round(c[0],2),round(c[1],2),1.9] for c in (HZ.W(577,27),)]
i=s.index("const BTR="); j=s.index("]];",i); s=s[:j+1]+","+json.dumps(T).replace(' ','')[1:]+s[j+2:]
# people
r("P.x>880&&P.z<900?3:P.z<1715?1:2;","P.x>800&&P.z<1360?(P.x>880&&P.z<745?3:4):P.z<1715?1:2;")
r("rg===3?Math.abs(BLU(7,P.x,P.z)[1]):900","rg>2?Math.abs(BLU(rg+4,P.x,P.z)[1]):900")
W=[(6,212,-1),(48,212,1),(218,412,-1),(218,360,1),(456,626,1),(650,750,1),(450,620,-1),(650,764,-1),(772,930,1),(824,930,-1)]
r("AR=[[16,70","AR_=0,AR=[[16,70") if 0 else None
r("652,13.4,17,0,13,.17]]","652,13.4,17,0,13,.17],"+",".join(f"[{a},{b},{13.4 if q>0 else -17},{17 if q>0 else -13.4},0,14,.17]" for a,b,q in W)+"]")
r("F=f=>f===13?","F=f=>f===14?(u,v)=>BLW(8,u,v):f===13?")
r("(e[3]>12?3:","(e[3]>13?4:e[3]>12?3:"); r("p.a=rg>2?[43,","p.a=rg>3?[51,52,53,54,55,56,56,57,58,59,60,55,56][i%13]:rg>2?[43,")
r("p.f===13?.17:","p.f>12?.17:"); r("BLU(7,P.x,P.z)]):0","BLU(7,P.x,P.z),BLU(8,P.x,P.z)]):0")
C=[(30,-16.4,1),(64,16.4,4),(110,-16.4,2),(150,16.4,0),(236,-16.4,5),(275,16.4,3),(330,-16.4,1),(356,16.4,2),(474,16.4,4),(515,-16.4,0),(720,-16.4,3),(744,16.4,1),(790,16.4,2),(850,-16.4,4),(880,16.4,5),(915,-16.4,1)]
r("for(const[l,t,o,k]of[[8,28","for(const[l,t,o,k]of["+",".join(f"[9,{t},{o},{k}]" for t,o,k in C)+",[8,28"); r("L=l>7?7:l,","L=l>7?l-1:l,")
# night
r("if(z>1600&&x<560){for(let t=10;","if(x>740&&x<1680&&z>640&&z<1420){for(let t=9;t<960;t+=26)for(const s of[-1,1]){if(Math.abs(t-433)<16)continue;const p=BLW(8,t,s*10.8);dot(BW,p[0],p[1],13,.9);n=addGlow(n,p[0],9,p[1],1,.86,.6,2.4)}for(let t=8;t<930;t+=8)for(const s of[-1,1]){if(t>450&&t<768&&(s<0||t>560))continue;const p=BLW(8,t,s*15.6);dot(BS2,p[0],p[1],6,.55)}for(let t=584;t<700;t+=12)for(const o of[24,42]){const p=BLW(8,t,o);dot(BW,p[0],p[1],11,.6)}for(const a of[-7,0,7]){const p=BLW(8,638+a,47);dot(BS2,p[0],p[1],8,1);n=addGlow(n,p[0],8.6,p[1],1,.8,.5,3)}}if(z>1600&&x<560){for(let t=10;")
a=HZ.W(592,-6.5); r("'Vidhan Sabha',1322,990,1423,1050]",f"'Vidhan Sabha',{a[0]:.1f},{a[1]:.1f},1376,1000]")
open(p,'w').write(s); print(len(T),a)
