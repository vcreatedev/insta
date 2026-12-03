import numpy as np, subprocess, sys
SR=44100
rng=np.random.default_rng(7)
def n2f(n): return 440*2**((n-69)/12)
def env(L,a=0.005,d=0.2,s=0.0,r=0.05):
    t=np.arange(L)/SR; e=np.where(t<a,t/a,s+(1-s)*np.exp(-(t-a)/max(d,1e-3)))
    rl=int(r*SR)
    if rl<L: e[-rl:]*=np.linspace(1,0,rl)
    return e
def lp(x,c):  # one-pole lowpass, c in Hz
    a=np.exp(-2*np.pi*c/SR); y=np.zeros_like(x); p=0.0
    # vectorised via lfilter-like loop in chunks
    from scipy.signal import lfilter
    return lfilter([1-a],[1,-a],x)
def osc(f,L,kind='saw',det=0.0):
    t=np.arange(L)/SR
    out=0
    for dd in ([0] if det==0 else [-det,0,det]):
        ph=(f*(1+dd))*t
        if kind=='saw': out=out+2*(ph%1)-1
        elif kind=='sq': out=out+np.sign(np.sin(2*np.pi*ph))
        elif kind=='sin': out=out+np.sin(2*np.pi*ph)
        elif kind=='tri': out=out+2*np.abs(2*(ph%1)-1)-1
    return out/(1 if det==0 else 3)
def reverb(x,mix=0.25):
    from scipy.signal import lfilter
    y=np.zeros_like(x)
    for dly,g in ((1557,.84),(1617,.83),(1491,.82),(1422,.81),(1277,.8),(1356,.79)):
        b=np.zeros(dly+1); b[0]=0; a=np.zeros(dly+1); a[0]=1; a[dly]=-g
        y+=lfilter([1],a,x)*0.12
    for dly in (225,556,441):
        g=.5; b=np.zeros(dly+1); b[0]=-g; b[dly]=1; a=np.zeros(dly+1); a[0]=1; a[dly]=-g
        y=lfilter(b,a,y)
    return x*(1-mix)+y*mix
def place(buf,sig,t):
    i=int(t*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=sig[:j-i]
def kick(): 
    L=int(.35*SR); t=np.arange(L)/SR; f=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def snare():
    L=int(.25*SR); t=np.arange(L)/SR; return (rng.standard_normal(L)*0.6*np.exp(-t*18)+np.sin(2*np.pi*190*t)*np.exp(-t*25)*0.5)
def hat(op=False):
    L=int((.2 if op else .05)*SR); x=rng.standard_normal(L); x=x-lp(x,7000); return x*env(L,0.001,0.08 if op else 0.015)
def clap():
    L=int(.2*SR); x=rng.standard_normal(L); x=lp(x,2500)-lp(x,900); e=np.zeros(L)
    for k in (0,0.01,0.02): e+=np.where(np.arange(L)>=k*SR,np.exp(-(np.arange(L)/SR-k)*40),0)*(np.arange(L)>=k*SR)
    return x*e*0.8
def chordtone(notes,L,kind,cut,det,a=0.3,s=0.8,r=0.4):
    y=sum(osc(n2f(n),L,kind,det) for n in notes)/len(notes); return lp(y,cut)*env(L,a,10,s,r)
def make(name,bpm,prog,dur,style):
    beat=60/bpm; bar=4*beat; N=int(dur*SR)
    pad=np.zeros(N); bass=np.zeros(N); arp=np.zeros(N); drums=np.zeros(N)
    nb=int(np.ceil(dur/bar))
    for b in range(nb):
        ch=prog[b%len(prog)]; t0=b*bar; L=int(bar*SR)
        if style['pad']: place(pad,chordtone([n+12 for n in ch],L,style['pad'],style['padcut'],0.004,a=0.4 if style['pad']!='tri' else 0.02,s=0.7),t0)
        root=ch[0]-12
        for i,pt in enumerate(style['bassrhythm']):
            Lb=int(beat*style['bassdur']*SR); place(bass,lp(osc(n2f(root),Lb,'saw'),400)*env(Lb,0.005,0.25,0.4,0.05),t0+pt*beat)
        if style['arp']:
            steps=style['arpsteps']; seq=[ch[i%len(ch)]+12*(1+(i//len(ch))%2) for i in range(steps)]
            for i,n in enumerate(seq):
                La=int(beat*(4/steps)*1.6*SR); place(arp,lp(osc(n2f(n+12),La,style['arp']),style['arpcut'])*env(La,0.002,style['arpdec']),t0+i*beat*4/steps)
        if b>=style.get('drumsfrom',0):
            for k in range(4):
                tb=t0+k*beat
                if style['kick']=='four' or (style['kick']=='half' and k in (0,2)) or (style['kick']=='one' and k==0): place(drums,kick()*0.9,tb)
                if style['snare'] and k in (1,3): place(drums,(clap() if style['snare']=='clap' else snare())*0.45,tb)
                if style['hat']:
                    for h in range(style['hat']): place(drums,hat()*0.25,tb+h*beat/style['hat']+ (beat/(2*style['hat']) if style['hatoff'] else 0))
    mix=pad*style['padvol']+bass*style['bassvol']+reverb(arp,0.3)*style['arpvol']+drums*style['drumvol']
    mix=reverb(mix,style.get('rev',0.12))
    fade=int(1.5*SR); mix[-fade:]*=np.linspace(1,0,fade); mix[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))
    mix/=np.max(np.abs(mix))*1.05
    st=np.stack([mix,np.roll(mix,int(0.012*SR))],1)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5','-b:a','192k',name+'.mp3'],input=st.astype(np.float32).tobytes())
    print(name)
C=lambda r,q: [r+i for i in q]
M=[0,4,7,11]; m=[0,3,7,10]; M7=[0,4,7,14]
S=dict(pad='saw',padcut=1800,padvol=.35,bassrhythm=[0,1.5,2,3.5],bassdur=.5,bassvol=.5,arp='sq',arpsteps=8,arpcut=3000,arpdec=.12,arpvol=.35,kick='four',snare='clap',hat=2,hatoff=False,drumvol=.6)
# r00 promo: bright, 118bpm, F major I-V-vi-IV
make('r00',118,[C(53,M),C(60,M7),C(62,m),C(58,M)],27,{**S})
# r01 problem: 100bpm minor ticking
make('r01',100,[C(57,m),C(53,M),C(55,M),C(52,m)],33,{**S,'pad':'tri','padcut':1200,'padvol':.25,'arp':'tri','arpsteps':16,'arpcut':2500,'arpdec':.06,'kick':'half','snare':'snare','hat':4,'drumvol':.45,'bassrhythm':[0,2.5],'drumsfrom':1})
# r34 real estate: warm calm 84bpm
make('r34',84,[C(50,M7),C(55,M7),C(57,m),C(55,M)],34,{**S,'pad':'saw','padcut':900,'padvol':.5,'arp':'sin','arpsteps':8,'arpcut':5000,'arpdec':.35,'arpvol':.45,'kick':'half','snare':None,'hat':2,'hatoff':True,'drumvol':.35,'bassrhythm':[0,2],'bassdur':1.5,'rev':.25})
# r24 curious: 96bpm pizzicato
make('r24',96,[C(55,M),C(52,m),C(48,M7),C(50,M)],32,{**S,'pad':'tri','padcut':1500,'padvol':.25,'arp':'tri','arpsteps':8,'arpcut':4000,'arpdec':.08,'arpvol':.5,'kick':'half','snare':'clap','hat':2,'hatoff':True,'drumvol':.45,'bassrhythm':[0,1,2.5]})
# r21 tech: 110bpm, pulse bass
make('r21',110,[C(52,m),C(48,M7),C(55,M),C(50,m)],34,{**S,'pad':'saw','padcut':1100,'padvol':.3,'arp':'saw','arpsteps':16,'arpcut':1800,'arpdec':.07,'arpvol':.3,'bassrhythm':[0,.5,1,1.5,2,2.5,3,3.5],'bassdur':.4,'hat':4,'drumvol':.5,'drumsfrom':1})
