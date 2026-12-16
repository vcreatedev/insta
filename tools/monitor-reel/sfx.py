# Whoosh sound effects for camera zoom-ins (layered under the song).
# usage: python3 sfx.py TIMES_FILE DURATION OUT.wav   (times = zoom moment starts, seconds)
import sys,numpy as np,wave
tf,dur,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]; sr=44100
times=[float(l) for l in open(tf) if l.strip()]
y=np.zeros((int(dur*sr)+sr,2)); rng=np.random.default_rng(1)
def whoosh(L=0.9):
    n=int(L*sr); t=np.arange(n)/sr; x=rng.standard_normal(n)
    # band-pass sweep: one-pole low-pass whose cutoff rises then falls, minus a slower low-pass
    fc=300+2600*np.sin(np.pi*t/L)**2; a=np.exp(-2*np.pi*fc/sr); lp=np.zeros(n); s=0.0
    for i in range(n): s=a[i]*s+(1-a[i])*x[i]; lp[i]=s
    a2=np.exp(-2*np.pi*180/sr); hp=lp.copy(); s=0.0
    for i in range(n): s=a2*s+(1-a2)*lp[i]; hp[i]=lp[i]-s
    env=np.sin(np.pi*np.clip(t/L,0,1))**3; w=hp*env; w/=np.abs(w).max()+1e-9
    pan=np.linspace(-0.35,0.35,n); return np.stack([w*(1-pan),w*(1+pan)],1)*0.5
for t in times:
    w=whoosh(); i0=int(max(0,t-0.45)*sr)  # peaks as the camera starts moving in
    y[i0:i0+len(w)]+=w[:len(y)-i0]
y=y[:int(dur*sr)]; pcm=(np.clip(y,-1,1)*32767).astype('<i2')
with wave.open(out,'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr); f.writeframes(pcm.tobytes())
print('sfx',len(times),'whooshes ->',out)
