# Beat sync for monitor reels.
#   python3 beatsync.py analyze SONG            -> prints "BAR SEGS" (bar length, scroll segments that fit the song)
#   python3 beatsync.py align SONG CACHE_DIR    -> writes CACHE_DIR/a0.txt (song start) and beats_video.txt
import sys,json,numpy as np,librosa
mode,song=sys.argv[1],sys.argv[2]
y,sr=librosa.load(song,sr=22050); dur=len(y)/sr
_,beats=librosa.beat.beat_track(y=y,sr=sr,units='time')
S=np.abs(librosa.stft(y)); f=librosa.fft_frequencies(sr=sr); low=S[f<150].sum(0); lt=librosa.times_like(low,sr=sr)
kl=np.interp(beats,lt,low); ph=int(np.argmax([kl[p::4].mean() for p in range(4)]))  # downbeat = strongest kick phase
db=beats[ph::4]; p=np.polyfit(np.arange(len(db)),db,1); bar=float(p[0])
if mode=='analyze':
    preroll=6.0  # preloader + hero hold before the first scroll
    segs=max(4,int((dur-preroll-2.0)//bar)); print(f"{bar:.4f} {segs}")
else:
    cache=sys.argv[3]; m=json.load(open(cache+'/meta.json')); sv=m['scrollStart']
    grid=p[1]+np.arange(0,200)*bar; D=grid[grid>=sv][0]; a0=D-sv
    open(cache+'/a0.txt','w').write(f"{a0:.3f}")
    with open(cache+'/beats_video.txt','w') as fo:
        for j in range(-4,800):
            t=p[1]+j*bar/4-a0
            if 0<=t<=m['duration']: fo.write(f"{t:.3f} {1 if j%4==0 else 0}\n")
    print('song starts at',round(a0,2),'s; bar',round(bar,3))
