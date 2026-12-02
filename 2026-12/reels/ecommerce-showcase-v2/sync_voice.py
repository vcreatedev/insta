# Finds the 6 spoken lines in the ElevenLabs MP3 and writes timing.json so cards, site cuts and the CTA land on the words.
# usage: python3 sync_voice.py <voice.mp3> [timing.json]
import subprocess,re,json,sys
mp3=sys.argv[1]; out=sys.argv[2] if len(sys.argv)>2 else 'timing.json'
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3],capture_output=True,text=True).stdout)
log=subprocess.run(['ffmpeg','-i',mp3,'-af','silencedetect=n=-32dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
sil=sorted(zip(st,en[:len(st)]+[dur]*(len(st)-len(en))))
# speech segments = gaps between silences
seg=[];t=0.0
for a,b in sil:
    if a-t>0.15: seg.append([t,a])
    t=b
if dur-t>0.15: seg.append([t,dur])
# Choose the 5 line breaks among the pauses so each line's length best matches its word count
import itertools
WORDS=[13,10,10,12,6,7]   # words per script line (ecommerce-promo-voice.txt)
if len(seg)>=6:
    cuts=[(seg[i][1],seg[i+1][0]) for i in range(len(seg)-1)]
    sp_start,sp_end=seg[0][0],seg[-1][1]; tot=sum(WORDS)
    best=None
    for combo in itertools.combinations(range(len(cuts)),5):
        b=[sp_start]+[x for i in combo for x in cuts[i]]+[sp_end]
        lines=[[b[2*j],b[2*j+1]] for j in range(6)]
        err=sum(((l[1]-l[0])-(sp_end-sp_start)*w/tot)**2 for l,w in zip(lines,WORDS))
        if best is None or err<best[0]: best=(err,lines)
    seg=best[1]
else:
    print(f'WARNING: found only {len(seg)} speech parts; falling back to a word-count split'); tot=sum(WORDS); t=seg[0][0] if seg else 0.0; seg=[]
    for k in WORDS: seg.append([t,t+(dur-t)*k/tot*0.98]); t=seg[-1][1]+0.02
L=seg; starts=[round(s[0],2) for s in L]; ends=[round(s[1],2) for s in L]
cta=round(starts[5]-0.1,2); devOut=round(cta-0.6,2)
tl={'site':round(min(4.3,devOut/6),3),'devOut':devOut,'cta':cta,'end':round(ends[5]+0.7,2),
 'cards':[[starts[k] if k else 0,round((starts[k+1] if k<4 else starts[5])-0.1,2)] for k in range(5)],
 'price':[round(starts[1]+0.3,2),round(starts[1]+1.3,2)],
 'checks':[round(starts[3]+0.25+i*(ends[3]-starts[3]-0.9)/4,2) for i in range(5)],
 'vcut':[[0,'happy'],[starts[1],'excited'],[starts[2],'smirk'],[starts[3],'happy'],[starts[4],'excited']]}
json.dump(tl,open(out,'w'),indent=1); print('lines:',list(zip(starts,ends))); print('wrote',out)
