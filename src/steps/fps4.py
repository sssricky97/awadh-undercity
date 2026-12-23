# Rumi Darwaza's middle version is now nearly the same as the full one (pack.mjs photo()), so phones never need the full one unless it is being broken
import os
p=os.path.join(os.path.dirname(__file__),'..','game.js'); s=open(p).read()
a="o.m.visible=false;o.k=0;const A=LOD,"; assert s.count(a)==1
s=s.replace(a,"o.m.visible=false;o.k=0;const A=coarse&&nm==='rumi'?[-1e9,LOD[1]]:LOD,"); open(p,'w').write(s)
