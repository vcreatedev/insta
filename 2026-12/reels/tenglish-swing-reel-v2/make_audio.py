# Synthesises the full soundtrack (SFX + soft music bed) timed to the animation's timeline.
import numpy as np, wave, sys
SR=44100; DUR=26.0; N=int(SR*DUR)
rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def tt(d): return np.arange(int(SR*d))/SR
def add(sig,t0,gain=1.0,pan=0.0):
    i=int(t0*SR); 
    if i<0: sig=sig[-i:]; i=0
    n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*gain*(1-max(0,pan)); R[i:i+n]+=sig[:n]*gain*(1+min(0,pan))
def env(n,a=0.003,d=None):
    t=np.arange(n)/SR; d=d or (n/SR)/4
    return np.minimum(t/a,1)*np.exp(-t/d)
def onepole(x,alpha):  # alpha scalar or array (0..1), lowpass
    y=np.zeros_like(x); s=0.0
    al=np.broadcast_to(alpha,x.shape)
    for i in range(len(x)):
        s+=al[i]*(x[i]-s); y[i]=s
    return y
def hp(x,fc=3000):
    a=np.exp(-2*np.pi*fc/SR); return x-onepole(x,1-a)
def tick(t0,g=1.0):
    d=0.12;t=tt(d)
    s=np.sin(2*np.pi*(950*np.exp(-t*18)+250)*t)*np.exp(-t/0.03)
    s+=0.7*np.sin(2*np.pi*170*t)*np.exp(-t/0.05)
    n=hp(rng.standard_normal(len(t)),2500)*np.exp(-t/0.004)*0.8
    add((s+n)*0.8,t0,g)
def key(t0,g=0.5):
    d=0.04;t=tt(d)
    n=hp(rng.standard_normal(len(t)),4000)*np.exp(-t/0.006)
    s=np.sin(2*np.pi*rng.uniform(1500,2300)*t)*np.exp(-t/0.01)*0.5
    add((n+s)*0.6,t0,g,pan=rng.uniform(-.2,.2))
def pop(t0,f0=420,f1=980,g=0.7):
    d=0.16;t=tt(d); f=f0+(f1-f0)*(1-np.exp(-t*40))
    ph=2*np.pi*np.cumsum(f)/SR
    add(np.sin(ph)*np.exp(-t/0.05)*env(len(t),0.002,0.05),t0,g)
def chime(t0,notes=(1318.5,1975.5),g=0.45,dec=0.55):
    d=1.4;t=tt(d);s=np.zeros(len(t))
    for k,f in enumerate(notes):
        tk=t-k*0.09; m=tk>0
        x=np.zeros(len(t)); x[m]=(np.sin(2*np.pi*f*tk[m])+0.3*np.sin(2*np.pi*f*2.76*tk[m])*np.exp(-tk[m]/0.08))*np.exp(-tk[m]/dec)
        s+=x
    add(s*0.5,t0,g,pan=0.1)
def whoosh(t0,d,f0=300,f1=6000,g=0.6,rev=False,pan=0.0):
    n=int(SR*d); t=np.arange(n)/SR; x=rng.standard_normal(n)
    k=np.linspace(0,1,n); k=k**2 if not rev else (1-k)**2
    fc=f0+(f1-f0)*k; alpha=1-np.exp(-2*np.pi*fc/SR)
    y=onepole(x,alpha)
    e=np.sin(np.pi*np.linspace(0,1,n))**1.5
    add(y*e*3.5,t0,g,pan)
def thud(t0,g=0.9,f=62):
    d=0.7;t=tt(d); fr=f*(1+1.5*np.exp(-t*30))
    ph=2*np.pi*np.cumsum(fr)/SR
    s=np.sin(ph)*np.exp(-t/0.16)
    n=onepole(rng.standard_normal(len(t)),0.05)*np.exp(-t/0.03)*2
    add(s+n*0.5,t0,g)
def boom(t0):
    thud(t0,1.0,48)
    d=1.8;t=tt(d); s=np.zeros(len(t))
    for f in (523.3,784,1046.5,1568,2093):
        s+=np.sin(2*np.pi*f*t)*np.exp(-t/0.7)*0.18
    s*=np.minimum(t/0.01,1)
    add(s,t0,0.6,0.05)
    whoosh(t0-0.28,0.3,400,9000,0.22)
def boing(t0,g=0.6):
    d=0.3;t=tt(d);f=140+260*np.exp(-t*14)
    add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.07),t0,g)

# ---------- SFX timeline (matches TL in index.html) ----------
for k in range(5): tick(0.95+k, 1.7)            # pendulum turn-arounds
for k in range(5): whoosh(0.18+k,0.55,250,1800,0.16,pan=(0.3 if k%2==0 else -0.3))
for tv in (1.45,2.45,3.45,4.45): pop(tv,520,760,0.45)   # V expression cuts
whoosh(4.95,0.85,300,6000,0.26)                 # dark panel chases the ball
whoosh(5.2,0.6,200,2500,0.10,rev=True)
thud(5.78,0.85,58)
pop(5.95,300,1400,0.5)                          # lamp lights up
n=int(SR*2.1); t=np.arange(n)/SR
add(np.sin(2*np.pi*np.cumsum(180+180*(t/2.1)**2)/SR)*0.10*np.minimum(t/0.2,1),5.9,0.9)
whoosh(5.95,1.1,400,3500,0.30,pan=-0.2); whoosh(7.0,0.9,500,5000,0.30,pan=0.25)
boom(8.0)
pop(8.3,350,1200,0.9); boing(8.35,0.35)         # excited V pops up
whoosh(9.8,0.65,300,5000,0.2)                   # ball flies to the timeline
pop(10.4,g=1.0); pop(12.35,g=1.0); pop(14.75,g=1.0)
pop(10.75,600,1100,0.35); pop(12.6,600,1100,0.35); pop(14.95,600,1100,0.35)
for i in range(21): key(10.95+i/20, 1.1)
chime(12.02,g=0.9)
for i in range(42): key(12.85+i/30, 1.0)
chime(14.3,(1174.7,1568))
for i in range(15):
    d=0.05;t=tt(d); add(np.sin(2*np.pi*(700+i*55)*t)*np.exp(-t/0.012)*0.4,15.35+i*(1.05/14),1.0)
chime(16.5,(1318.5,1568,2093),0.55,0.8)
whoosh(16.9,0.6,3000,300,0.2,rev=True)          # steps blur out
whoosh(17.0,0.55,400,4000,0.22,pan=-0.4)        # V slides in
whoosh(17.2,0.5,400,4000,0.22,pan=0.4)          # card slides in
thud(17.5,0.6,90); boing(17.52,0.35)            # ball lands on the card
for i in range(12):                             # price counter ticks
    d=0.04;t=tt(d); add(np.sin(2*np.pi*(900+i*70)*t)*np.exp(-t/0.01)*0.45,17.75+i*0.095,1.0)
chime(18.87,(1568,2093,2637),0.7,0.6)           # price lands
pop(19.05,500,1200,0.6); pop(19.35,700,1000,0.35)
whoosh(20.9,0.5,300,5000,0.2)                   # ball jumps, offer clears
whoosh(21.15,0.55,500,6000,0.16)                # logo wipe
whoosh(21.4,0.45,2000,200,0.30,rev=True)        # ball falls
thud(21.85,0.9,70); boing(21.87,0.5)
tick(22.0,0.4)
pop(22.17,380,1100,0.8)                         # CTA pill
whoosh(22.3,0.5,300,3500,0.14)                  # V slides up
chime(23.0,(1568,2093,2637),0.5,1.0)

# ---------- music bed ----------
def midi(m): return 440*2**((m-69)/12)
bar=4.0
chords=[(45,52,57,60),(41,48,53,57),(48,55,60,64),(43,50,55,59),(45,52,57,60),(41,48,53,57),(48,55,60,64)]  # Am F C G Am F
mus=np.zeros(N)
for ci,ch in enumerate(chords):
    t0=ci*bar; d=bar+0.6; t=tt(d); s=np.zeros(len(t))
    for m in ch:
        f=midi(m); s+=np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t)*np.exp(-t/1.5)
    s*=np.minimum(t/0.6,1)*np.minimum((d-t)/0.5,1)
    i=int(t0*SR); n=min(len(s),N-i)
    if n>0: mus[i:i+n]+=s[:n]*0.045
    # sub-bass on every beat (60 bpm)
    for b in range(int(bar)):
        tb=t0+b; db=0.5; tx=tt(db); sb=np.sin(2*np.pi*midi(ch[0]-12)*tx)*np.exp(-tx/0.22)*0.22
        i=int(tb*SR); n=min(len(sb),N-i)
        if n>0: mus[i:i+n]+=sb[:n]
    # plucks on the off-beats (8ths)
    for b in range(8):
        tb=t0+b*0.5+ (0.0 if b%2==0 else 0.0)
        note=ch[(b*2)%4]+12 if b%2 else ch[(b)%4]+24
        if b%2==0: continue
        tx=tt(0.5); sp=(np.sin(2*np.pi*midi(note)*tx)+0.4*np.sin(2*np.pi*2*midi(note)*tx))*np.exp(-tx/0.12)*0.05
        i=int(tb*SR); n=min(len(sp),N-i)
        if n>0: mus[i:i+n]+=sp[:n]
mus=onepole(mus,0.35)       # soften
fade=np.minimum(np.arange(N)/SR/0.6,1)*np.minimum((DUR-np.arange(N)/SR)/1.6,1)
# duck the bed slightly during the dark section for tension, lift for the finale
tsec=np.arange(N)/SR
duck=1-0.35*np.exp(-((tsec-6.9)/1.3)**2)
mus=mus*fade*duck
Lm=mus; Rm=np.roll(mus,int(0.011*SR))
Lx=L+Lm*1.8; Rx=R+Rm*1.8
pk=max(np.abs(Lx).max(),np.abs(Rx).max()); g=0.89/pk
out=np.stack([Lx*g,Rx*g],1)
out=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close()
print('ok',pk,g)
