import json,subprocess
D=25.808938; G=0.16
sil=[tuple(map(float,l.split())) for l in open('sil.txt')]
keep=[];cur=0.0
for a,b in sil:
    if a<0.05: cur=max(0,b-0.04); continue          # leading
    if b>D-0.05: keep.append((cur,a+0.06)); cur=None; break
    if b-a>G: keep.append((cur,a+G/2)); cur=b-G/2
if cur is not None: keep.append((cur,D))
L=sum(e-s for s,e in keep)
json.dump(keep,open('keep.json','w'))
print(len(keep),'pieces, edited',round(L,2))
f=';'.join(f'[0:a]atrim={s:.4f}:{e:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={e-s-0.006:.4f}:d=0.006[p{i}]' for i,(s,e) in enumerate(keep))
f+=';'+''.join(f'[p{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1[o]'
open('fc.txt','w').write(f)
