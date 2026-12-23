# phones: spare time goes into a sharper picture (up to 1.7 points per css point), edges smoothed in one cheap pass, near shop fronts in full detail on rides
import os
p=os.path.join(os.path.dirname(__file__),'..','game.js'); s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("GFX==='med'?(coarse?1.1:1.25):(coarse?.85:1)),ring","GFX==='med'?(coarse?1.7:1.25):(coarse?1.25:1)),ring")
r("v==='med'?(coarse?1.1:1.25):(coarse?.85:1));PRMAX=p;","v==='med'?(coarse?1.7:1.25):(coarse?1.25:1));PRMAX=p;")
r("Q.pr=Math.min(Q.pr,p);if(v!=='low')Q.pr=p;","Q.pr=Math.min(Q.pr,p);if(LITE){PIC.cap=9;PIC.calm=0}else if(v!=='low')Q.pr=p;")
r("{v:4,t:Date.now(),","{v:5,t:Date.now(),")
r("ok=a&&Date.now()-a.t<6048e5&&store","ok=a&&(!LITE||a.v===5)&&Date.now()-a.t<6048e5&&store")
r("PRMAX*(a.v===4?a.p:LITE?.72:a.p)","PRMAX*a.p"); r("Q.pr=PRMAX*.72;size()","Q.pr=Math.min(PRMAX,GFX==='low'?.8:1.05);size()")
r("PIC={lo:.5,cap:9,","PIC={lo:.6,cap:9,")
r("if(PIC.up){PIC.cap=Q.pr*.97;PIC.capT=45;PIC.up=0;picSet(Q.pr/1.06);return}","if(PIC.up){PIC.cap=Q.pr*.97;PIC.capT=60;const u=PIC.up;PIC.up=0;picSet(Q.pr/u);return}")
r("PIC.calm+=.5;if(PIC.calm>=3){PIC.calm=0;PIC.up=0;if(Q.pr*1.06<PIC.cap&&Q.pr<PRMAX-.01)PIC.up=picSet(Q.pr*1.06)?1:0}}else PIC.calm=0}",
"/* a screen faster than 60 shows how much time is left, so the step can be as big as that; at 60 it is found out by trying */PIC.calm+=.5;const free=f<.0148,u=free?clamp(Math.sqrt((.0156-c)/Math.max(rest,.002)),1.03,1.22):PIC.capT>0?1.05:1.1;if(PIC.calm>=(free?1:2)){PIC.calm=0;PIC.up=0;if(Q.pr*u<PIC.cap&&Q.pr<PRMAX-.01)PIC.up=picSet(Q.pr*u)?u:0}}else PIC.calm=0}")
# edges
r("function show0(){ // one finished picture\n","""/* phones: the picture goes through one pass that softens stair-stepped edges (FXAA after T. Lottes, NVIDIA) and gives a little sharpness back */
const FXA={rt:null,m:null};
function fxRT(w,h){if(FXA.rt&&FXA.rt.width===w&&FXA.rt.height===h)return FXA.rt;if(FXA.rt)FXA.rt.setSize(w,h);else{FXA.rt=new T.WebGLRenderTarget(w,h,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,generateMipmaps:false,depthBuffer:true,stencilBuffer:false});FXA.rt.texture.encoding=T.sRGBEncoding;
  FXA.m=new T.ShaderMaterial({uniforms:{t:{value:null},p:{value:new T.Vector2()}},depthTest:false,depthWrite:false,toneMapped:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform sampler2D t;uniform vec2 p;vec3 E(vec2 u){return sqrt(texture2D(t,u).rgb);}
  void main(){const vec3 L=vec3(.299,.587,.114);vec3 m=E(v),a=E(v+vec2(-.5,-.5)*p),b=E(v+vec2(.5,-.5)*p),c=E(v+vec2(-.5,.5)*p),d=E(v+vec2(.5,.5)*p);float A=dot(a,L),B=dot(b,L),C=dot(c,L),D=dot(d,L),M=dot(m,L),lo=min(M,min(min(A,B),min(C,D))),hi=max(M,max(max(A,B),max(C,D)));vec3 o;
   if(hi-lo<max(.035,hi*.09))o=m+(m-(a+b+c+d)*.25)*.55;
   else{vec2 q=vec2(-((A+B)-(C+D)),(A+C)-(B+D));float e=max((A+B+C+D)*.03125,.0078);q=clamp(q/(min(abs(q.x),abs(q.y))+e),-6.,6.)*p;vec3 x=.5*(E(v+q*(-.16667))+E(v+q*.16667)),y=x*.5+.25*(E(v-q*.5)+E(v+q*.5));float Y=dot(y,L);o=Y<lo||Y>hi?x:y;}
   o=max(o,0.);o*=o;gl_FragColor=vec4(o,1.);
   #include <encodings_fragment>
   }`})}return FXA.rt}
function show0(){ // one finished picture
""")
r("if(!on){ren.toneMapping=T.ACESFilmicToneMapping;ren.setRenderTarget(null);ren.render(scene,cam);return}","if(!on){ren.toneMapping=T.ACESFilmicToneMapping;if(LITE&&CIN.q){ren.getDrawingBufferSize(_sz);const t=fxRT(_sz.x,_sz.y);ren.setRenderTarget(t);ren.render(scene,cam);FXA.m.uniforms.p.value.set(1/_sz.x,1/_sz.y);cinPass(FXA.m,null,t.texture);return}ren.setRenderTarget(null);ren.render(scene,cam);return}")
r("ren.setRenderTarget(CIN.rt)}ren.compile(scene,cam);","ren.setRenderTarget(CIN.rt)}else if(LITE&&CIN.q){ren.getDrawingBufferSize(_sz);ren.setRenderTarget(fxRT(_sz.x,_sz.y))}ren.compile(scene,cam);")
r("coarse&&nm==='rumi'?[-1e9,LOD[1]]:LOD,","coarse&&nm==='rumi'?[-1e9,LOD[1]]:LITE&&G.kind!=='dev'&&G.mode==='play'?LODR:LOD,")
r("const LOD=coarse?[-20,150]:[95,320];","const LOD=coarse?[-20,150]:[95,320],LODR=[8,170];")
r("'picture ${Math.round(Q.pr/PRMAX*100)}% ·" if False else "return`picture ${Math.round(Q.pr/PRMAX*100)}% ·","return`picture ${innerWidth*Q.pr|0}x${innerHeight*Q.pr|0} ·")
open(p,'w').write(s)
s=open(p).read()
# below 50 it shrinks; a sharp picture is kept above three quarters of a point per css point unless it would drop under 42
r("if(f>1/55){PIC.calm=0;if(PIC.up){","if(f>1/(PIC.up?55:50)){PIC.calm=0;if(PIC.up){")
r("picSet(Q.pr*clamp(Math.sqrt(Math.max(.004,.016-c)/rest),.74,.94))","const lo=f>1/42?PIC.lo:.78,v=Q.pr*clamp(Math.sqrt(Math.max(.004,.0175-c)/rest),.78,.95);if(Q.pr>lo)picSet(Math.max(lo,v))")
open(p,'w').write(s)
