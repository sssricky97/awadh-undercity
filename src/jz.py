# gzip copies (.jz) of the larger json files, for hosts that send files as they are; prints their names for game.js
import os,gzip,glob,json
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); N=[]
for f in sorted(glob.glob(D+'/*.json')):
    n=os.path.basename(f)[:-5]
    if n.startswith(('lm_','o_')) or os.path.getsize(f)<60000: continue
    b=open(f,'rb').read(); z=f[:-5]+'.jz'; N.append(n)
    if not(os.path.exists(z) and gzip.decompress(open(z,'rb').read())==b): open(z,'wb').write(gzip.compress(b,9,mtime=0))
print(json.dumps(' '.join(N)))
