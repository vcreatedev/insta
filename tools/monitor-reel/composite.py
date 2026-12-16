# usage: python3 composite.py BG_GREEN SITE_DIR V_PNG|none LOGO FONT OUT_DIR "Client name" "client-url.com"  (env TAGLINE, BEATS)
import sys,glob,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
bgp,sited,vp,logop,fontp,out,l1,l2=sys.argv[1:9]
import os as _os0
W,H=1080,1920; S=float(_os0.environ.get('SCALE',1.1))
bg=cv2.imread(bgp); hsv=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV); bh,bw=bg.shape[:2]
g=((hsv[...,0]>40)&(hsv[...,0]<85)&(hsv[...,1]>150)&(hsv[...,2]>170)).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(g); g=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
xs=np.nonzero(g.any(0))[0]; x0,x1=xs.min(),xs.max()
cx=np.arange(x0+3,x1-2); top=[np.nonzero(g[:,x])[0].min() for x in cx]; bot=[np.nonzero(g[:,x])[0].max() for x in cx]
pt=np.polyfit(cx,top,3); pb=np.polyfit(cx,bot,3)
ys=np.nonzero(g.any(1))[0]; scy_b=(ys.min()+ys.max())/2; scx_b=(x0+x1)/2
XO=int(np.clip(scx_b*S-W/2,0,bw*S-W)); Y0=int(float(_os0.environ['SCREEN_Y'])-scy_b*S) if _os0.environ.get('SCREEN_Y') else int(max(410-ys.min()*S, 640-scy_b*S))
# despill: green light baked into the room -> neutral, keep its shape as a light map
f=bg.astype(np.float32); spill=np.clip(f[...,1]-np.maximum(f[...,0],f[...,2]),0,None)
f[...,1]-=spill; spill=cv2.GaussianBlur(spill,(0,0),6)/255.0
# canvas background
def place(img,interp=cv2.INTER_LANCZOS4):
    r=cv2.resize(img,(int(bw*S),int(bh*S)),interpolation=interp)[:,XO:XO+W]
    o=np.zeros((H,W)+r.shape[2:],np.float32)
    s0=max(0,-Y0); d0=max(0,Y0); n=min(r.shape[0]-s0,H-d0); o[d0:d0+n]=r[s0:s0+n]
    if d0>0 and r.ndim==3:  # extend wall upward: blurred, darkening top rows
        strip=cv2.GaussianBlur(r[:60],(0,0),25).mean(0)
        for y in range(d0): o[y]=strip*(0.45+0.55*y/d0)
    return o,d0+n
canvas,hb=place(f); spillm,_=place(spill,cv2.INTER_LINEAR)
botc=canvas[hb-30:hb].mean((0,1))
for y in range(hb-80,H):  # fade floor into near-black
    a_=min(1,(y-(hb-80))/80); base=canvas[y] if y<hb else botc
    canvas[y]=(1-a_)*base+a_*botc*max(0.25,1-(y-hb)/400)
gm,_=place(g.astype(np.float32),cv2.INTER_LINEAR)
gm=cv2.dilate(gm,np.ones((3,3)),1); smask=cv2.GaussianBlur(gm,(3,3),0)
canvas*=(1-smask[...,None]); canvas*=0.85
bshade=np.clip((np.arange(H)-(H-560))/560,0,1)[:,None,None]*0.75; canvas*=(1-bshade)
# remap grid: output (y,x) -> site (u,v); u spaced by 1/height for perspective
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); bx=(xx+XO)/S; by=(yy-Y0)/S
T=np.polyval(pt,bx); B=np.polyval(pb,bx)
sh_,sw_=cv2.imread(sorted(glob.glob(sited+'/*.jpg'))[0]).shape[:2]; sw,sh=sw_,sh_
colx=np.arange(bw,dtype=np.float64); hcol=np.clip(np.polyval(pb,colx)-np.polyval(pt,colx),10,None)
cum=np.cumsum(1/hcol); u_of=(cum-cum[int(x0)])/(cum[int(x1)]-cum[int(x0)])
mapx=(np.interp(bx,colx,u_of)*sw).astype(np.float32); mapy=((by-T)/(B-T)*sh).astype(np.float32)
shade=(1-0.14*((bx-scx_b)/((x1-x0)/2))**2).astype(np.float32)
# glow = baked spill shape + soft halo around the screen
scx=scx_b*S-XO; scy=scy_b*S+Y0
d=((xx-scx)/700)**2+((yy-scy)/520)**2; halo=np.exp(-d*2.2).astype(np.float32)
glow=np.clip(spillm/ max(spillm.max(),1e-3)*1.2+halo*0.35,0,1.2)*(1-smask)
# V
v=Image.open(vp).convert('RGBA') if vp!='none' else Image.new('RGBA',(10,10)); vh=1450; v=v.resize((int(v.width*vh/v.height),vh),Image.LANCZOS)
va=np.array(v).astype(np.float32)/255; vx,vy=-90,600
vlayer=np.zeros((H,W,4),np.float32); hh=min(vh,H-vy); ww=min(v.width,W-vx)
vlayer[vy:vy+hh,max(vx,0):vx+ww]=va[:hh,-vx if vx<0 else 0:ww]
vrim=np.zeros((H,W),np.float32)
a=vlayer[...,3]; ain=cv2.erode(a,np.ones((5,5)))
vrim=np.clip(a-ain,0,1)*np.clip((1-(yy-vy)/vh)*1.4,0,1)  # rim on upper body edges
files=sorted(glob.glob(sited+'/*.jpg')); col=None
import os; os.makedirs(out,exist_ok=True)
N=len(files); FPS=30
from titles import Titles
import os as _o2
sb=float(np.nonzero(smask.max(1)>0.5)[0].max())
START=float(_o2.environ.get('START',0)); i_start=int(round(START*FPS))
MOB=_o2.environ.get('MOBILE_DIR'); PH_X,PH_Y=612,int(_o2.environ.get('PHONE_Y',880))
BEN=[b for b in _o2.environ.get('BENEFITS','').split('|') if b]
TT=Titles(W,H,l1,l2,_o2.environ.get('TAGLINE','Your business deserves a website like this.'),fontp,logop,sb,N/FPS-START,
          benefits=BEN,col_x=(PH_X-20)/2+10 if MOB else None,col_y=PH_Y+40,col_w=500)
if MOB:
    mfiles=sorted(glob.glob(MOB+'/*.jpg')); mm=__import__('json').load(open(_o2.path.join(_o2.path.dirname(MOB.rstrip('/')),'meta_m.json')))
    SCW,SCH=400,866; BZ=14; PW,PHH=SCW+2*BZ,SCH+2*BZ
    def _phone():
        k=3; im=Image.new('RGBA',(PW*k,PHH*k),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.rounded_rectangle((0,0,PW*k-1,PHH*k-1),radius=64*k,fill=(14,14,16,255),outline=(70,72,78,255),width=3*k)
        d.rounded_rectangle((BZ*k,BZ*k,(BZ+SCW)*k-1,(BZ+SCH)*k-1),radius=50*k,fill=(0,0,0,0))
        d.rounded_rectangle(((PW/2-44)*k,(BZ+10)*k,(PW/2+44)*k,(BZ+36)*k),radius=13*k,fill=(0,0,0,255))   # dynamic island
        im=im.resize((PW,PHH),Image.LANCZOS); a=np.array(im).astype(np.float32)/255
        m=Image.new('L',(SCW*k,SCH*k),0); ImageDraw.Draw(m).rounded_rectangle((0,0,SCW*k-1,SCH*k-1),radius=50*k,fill=255)
        m=np.array(m.resize((SCW,SCH),Image.LANCZOS)).astype(np.float32)[...,None]/255
        return a,m
    PHA,SCM=_phone()
    sh_a=np.zeros((PHH+160,PW+160),np.float32); sh_a[80:80+PHH,80:80+PW]=1; sh_a=cv2.GaussianBlur(sh_a,(0,0),30)
    glare=(np.clip(1-np.abs(np.linspace(-1,1,SCW)[None,:]*0.7+np.linspace(-1,1,SCH)[:,None]*0.9+0.2)*2.2,0,1)*0.06)[...,None].astype(np.float32)
    def draw_phone(fr,t,off):
        j=int(round((t-meta['scrollStart']+mm['scrollStart'])*FPS)); j=min(len(mfiles)-1,max(0,j))
        sc=cv2.resize(cv2.imread(mfiles[j]),(SCW,SCH),interpolation=cv2.INTER_AREA).astype(np.float32)
        y0=PH_Y+int(off); x0=PH_X
        if y0>=H: return fr
        # shadow + screen-coloured glow on the desk
        c=sc.mean((0,1)); gy,gx=y0-80,x0-80
        a0,a1=max(0,gy),min(H,gy+sh_a.shape[0]); 
        if a1>a0:
            sa=sh_a[a0-gy:a1-gy,:W-gx][...,None]; fr[a0:a1,gx:gx+sa.shape[1]]*= (1-0.55*sa); fr[a0:a1,gx:gx+sa.shape[1]]+=sa*c*0.22
        layer=np.zeros((PHH,PW,3),np.float32); am=np.zeros((PHH,PW,1),np.float32)
        scr=sc+glare*255
        layer[BZ:BZ+SCH,BZ:BZ+SCW]=scr*SCM; am[BZ:BZ+SCH,BZ:BZ+SCW]=SCM
        pa=PHA[...,3:4]; layer=layer*(1-pa)+PHA[...,2::-1]*255*pa; am=np.maximum(am,pa)
        h_=min(PHH,H-y0); fr[y0:y0+h_,x0:x0+PW]=fr[y0:y0+h_,x0:x0+PW]*(1-am[:h_])+layer[:h_]*am[:h_]
        return fr
import os as _os, json as _json
BEATS=[]  # (time_in_video, is_downbeat)
if _os.environ.get('BEATS'):
    BEATS=[(float(a),int(b)) for a,b in (l.split() for l in open(_os.environ['BEATS']) if l.strip())]
bt=np.array([b[0] for b in BEATS]) if BEATS else np.zeros(0); bd=np.array([b[1] for b in BEATS]) if BEATS else np.zeros(0)
def beat_env(t,tau):
    if not len(bt): return 0.0,0.0
    dt=t-bt; m=dt>=0
    if not m.any(): return 0.0,0.0
    k=np.exp(-dt[m]/tau); return float((k*(bd[m]==0)).max(initial=0)), float((k*(bd[m]==1)).max(initial=0))
def zoom_at(i):  # camera: pull-out reveal, slow push in, ease out, push in, settle
    t=i/FPS; T_=N/FPS
    keys=[(0,1.16),(2.5,1.0),(T_*0.45,1.09),(T_*0.7,1.01),(max(T_-2.0,T_*0.75),1.06),(T_,1.0)]
    for (t0,z0),(t1,z1) in zip(keys,keys[1:]):
        if t<=t1:
            u=0 if t1==t0 else (t-t0)/(t1-t0); u=0.5-0.5*np.cos(np.pi*min(max(u,0),1)); return z0+(z1-z0)*u
    return keys[-1][1]
sweep_x=np.linspace(-1,1,W)[None,:].astype(np.float32); sweep_y=np.linspace(0,1,H)[:,None].astype(np.float32)
flash=0.0; mprev=None
_ONLY=set(int(x) for x in _os.environ.get('ONLY','').split(',') if x)
# ---------- smart camera ----------
OX,OY=W/2.0,float(_os.environ.get('CAM_Y',900))
sel=(smask>0.5); ys_,xs_=np.nonzero(sel); step=max(1,len(xs_)//6000)
inv_u=mapx[ys_,xs_][::step]; inv_v=mapy[ys_,xs_][::step]; inv_x=xs_[::step]; inv_y=ys_[::step]
def site2canvas(u,v):
    k=np.argmin((inv_u-u)**2+(inv_v-v)**2); return float(inv_x[k]),float(inv_y[k])
meta={}
mp=_os.path.join(_os.path.dirname(sited.rstrip('/')),'meta.json')
if _os.path.exists(mp): meta=_json.load(open(mp))
if meta.get('bar'): TT.bar=meta['bar']
cp=_os.path.join(_os.path.dirname(sited.rstrip('/')),'cursor.json')
CUR=np.array(_json.load(open(cp)),np.float64) if _os.path.exists(cp) and _os.environ.get('CURSOR')!='0' else np.zeros((0,3))
if len(CUR): CUR[:,1]*=sw/float(_os.environ.get('VW',sw)); CUR[:,2]*=sh/float(_os.environ.get('VH',sh))
def cursor_at(t):
    if not len(CUR) or t<CUR[0,0]: return None
    return float(np.interp(t,CUR[:,0],CUR[:,1])),float(np.interp(t,CUR[:,0],CUR[:,2]))
def _sprite(hh=34):
    k=4; im=Image.new('RGBA',(hh*k,hh*k),(0,0,0,0)); d=ImageDraw.Draw(im)
    P=[(0,0),(0,26),(6.5,20),(10.5,29.5),(14.5,27.8),(10.6,18.6),(19,18.6)]; sc=hh/30*k
    P=[(x*sc+3*k,y*sc+3*k) for x,y in P]
    sh_=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh_).polygon([(x+2*k,y+3*k) for x,y in P],fill=(0,0,0,110))
    from PIL import ImageFilter; sh_=sh_.filter(ImageFilter.GaussianBlur(2.5*k)); im=Image.alpha_composite(sh_,im); d=ImageDraw.Draw(im)
    d.polygon(P,fill=(255,255,255,255)); d.line(P+[P[0]],fill=(17,17,17,255),width=int(1.8*k),joint='curve')
    im=im.resize((hh,hh),Image.LANCZOS); a=np.array(im).astype(np.float32)/255; return a[...,[2,1,0]]*255,a[...,3:4]
CS_RGB,CS_A=_sprite(int(_os.environ.get('CURSOR_PX',34)))
def draw_cursor(s_,t):
    c=cursor_at(t)
    if c is None: return s_
    x,y=int(c[0])-3,int(c[1])-3; h,w=CS_A.shape[:2]; H_,W_=s_.shape[:2]
    x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0: return s_
    a=CS_A[y0-y:y1-y,x0-x:x1-x]; s_=s_.copy()
    s_[y0:y1,x0:x1]=(s_[y0:y1,x0:x1]*(1-a)+CS_RGB[y0-y:y1-y,x0-x:x1-x]*a).astype(np.uint8); return s_
lo=[cv2.resize(cv2.imread(f,cv2.IMREAD_GRAYSCALE),(160,int(160*sh/sw)),interpolation=cv2.INTER_AREA).astype(np.float32) for f in files]
def focus(t0,t1):
    i0,i1=max(0,int(t0*FPS)),min(N-1,int(t1*FPS))
    if i1<=i0+1: return sw/2,sh/2,0
    seg=np.stack(lo[i0:i1+1]); mot=np.abs(np.diff(seg,axis=0)).mean(0)
    det=np.abs(cv2.Laplacian(seg.mean(0),cv2.CV_32F))
    sc=cv2.GaussianBlur(det/(det.mean()+1e-3)*0.6+mot/(mot.mean()+1e-3)*1.0,(0,0),10)
    yy_,xx_=np.unravel_index(np.argmax(sc),sc.shape); hh,ww=sc.shape
    u=np.clip(xx_/ww,0.33,0.67)*sw; v=np.clip(yy_/hh,0.3,0.7)*sh
    return u,v,float(mot.mean())
def clampc(z,cx,cy):
    cx=np.clip(cx,OX/z,W-(W-OX)/z) if z>1 else OX; cy=np.clip(cy,OY/z,H-(H-OY)/z) if z>1 else OY
    return cx,cy
T_=N/FPS
ZMAX=float(_os.environ.get('ZMAX',1.65))
zt=np.ones(N); xt=np.full(N,OX); yt=np.full(N,float(scy))
if meta.get('segs'):
    sv,bar,segs=meta['scrollStart'],meta['bar'],meta['segs']
    # candidate moments: the preloader/hero, then each rest between scroll moves
    cands=([(0.8,sv-0.2)] if not START else [])+[(sv+k_*bar+bar*0.55,sv+(k_+1)*bar) for k_ in range(segs)]
    info=[]
    for j,(t0,t1) in enumerate(cands):
        u,v,mot=focus(t0,t1)
        i0,i1=int(t0*FPS),min(N-1,int(t1*FPS))
        det=float(np.mean([np.abs(cv2.Laplacian(lo[q],cv2.CV_32F)).mean() for q in range(i0,i1+1,5)])) if i1>i0 else 0
        info.append([j,t0,t1,u,v,mot,det])
    mots=np.array([x[5] for x in info]); dets=np.array([x[6] for x in info])
    score=mots/(mots.max()+1e-6)*0.6+dets/(dets.max()+1e-6)*0.4
    nz=max(2,min(4,round((segs+1)/2)))
    chosen=[]
    for j in np.argsort(-score):
        if all(abs(j-c_)>1 for c_ in chosen): chosen.append(int(j))
        if len(chosen)>=nz: break
    for j in chosen:
        _,t0,t1,u,v,mot,det=info[j]
        if len(CUR):
            m_=(CUR[:,0]>=t0)&(CUR[:,0]<=t1)
            if m_.any(): u=0.35*u+0.65*float(np.clip(CUR[m_,1].mean(),0.3*sw,0.7*sw)); v=0.35*v+0.65*float(np.clip(CUR[m_,2].mean(),0.3*sh,0.7*sh))
        px,py=site2canvas(u,v)
        zf=1.35 if (j==0 and not START) else ZMAX
        a0,a1=int(t0*FPS),min(N,int(t1*FPS)+1)
        zt[a0:a1]=zf; xt[a0:a1]=px; yt[a0:a1]=scy
    print('zoom moments at',[round(info[j][1],1) for j in sorted(chosen)])
    if _os.environ.get('SFX_TIMES'): open(_os.environ['SFX_TIMES'],'w').write('\n'.join(f"{info[j][1]-START:.3f}" for j in sorted(chosen) if info[j][1]>START+0.5))
else:
    zt[:]=1.0
if START:   # hook: open close on the hero, then pull back to reveal the room
    hz=int(START*FPS); zt[:hz+int(0.5*FPS)]=1.75; u_,v_,_=focus(START,START+0.6); xt[:hz+int(0.5*FPS)]=site2canvas(u_,sh*0.42)[0]; yt[:hz+int(0.5*FPS)]=scy
if _os.environ.get('NOZOOM')=='1':   # static camera: website shown straight, desktop + phone always visible
    zt[:]=1.0; xt[:]=OX; yt[:]=scy
    if _os.environ.get('SFX_TIMES'): open(_os.environ['SFX_TIMES'],'w').write('')
# very smooth, non-random camera: heavy temporal smoothing (anticipates and eases)
def smooth(a,sig): 
    k_=np.arange(-int(3*sig),int(3*sig)+1); w=np.exp(-k_**2/(2*sig**2)); w/=w.sum()
    p_=np.pad(a,(len(k_)//2,len(k_)//2),mode='edge'); return np.convolve(p_,w,mode='valid')
sig=0.55*FPS
zt=smooth(zt,sig); xt=smooth(xt,sig); yt=smooth(yt,sig)
if _os.environ.get('NOZOOM')!='1': zt=zt*(1+0.03*np.linspace(0,1,N))  # barely-there slow push across the whole video
def cam(t):
    q=min(N-1,max(0,int(round(t*FPS)))); return zt[q],xt[q],yt[q]
vig=(1-0.38*np.clip((((xx-W/2)/(W*0.62))**2+((yy-H*0.47)/(H*0.6))**2)-0.25,0,1)**1.2)[...,None].astype(np.float32)
LUT=np.clip(255*(lambda x:x+0.10*(x-0.5)*(1-np.abs(2*x-1)))(np.arange(256)/255.0),0,255).astype(np.uint8)  # gentle S-curve
GR=np.random.default_rng(3)
small_mx=cv2.resize(mapx,(W//4,H//4)); small_my=cv2.resize(mapy,(W//4,H//4)); small_sm=cv2.resize(smask,(W//4,H//4))
for i,f in enumerate(files):
    t=i/FPS
    s=draw_cursor(cv2.imread(f),t)
    m=cv2.resize(s,(16,8),interpolation=cv2.INTER_AREA).astype(np.float32)
    c=m.mean((0,1)); c=c/ (c.max()+1e-3)*min(255,c.max()*1.3)
    col=c if col is None else col*0.85+c*0.15
    dchg=0 if mprev is None else float(np.abs(m-mprev).mean()); mprev=m
    flash=max(flash*0.9, float(np.clip((dchg-5)/35,0,1)))
    if i<i_start or (_ONLY and i not in _ONLY): continue
    breathe=1+0.18*np.sin(2*np.pi*t/4.0)
    eb,ed=beat_env(t,0.16)
    if len(bt): breathe=1+0.06*np.sin(2*np.pi*t/4.0)+0.10*eb+0.22*ed
    k=0.5*breathe*(1+0.9*flash)
    # room (canvas space, no screen): base + coloured spill + bloom + sweep
    room=canvas*(0.92+0.08*breathe)+glow[...,None]*col*k
    lit_s=cv2.remap(s,small_mx,small_my,cv2.INTER_AREA if False else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*small_sm[...,None]
    bloom=cv2.resize(cv2.GaussianBlur(lit_s,(0,0),9),(W,H),interpolation=cv2.INTER_LINEAR)
    room=room+bloom*(0.35+0.45*flash)*(1-smask[...,None])
    ph=((t%7.0)/7.0)*3-1.5
    room=room*(1+(np.exp(-((sweep_x-ph+sweep_y*0.6)**2)/0.02)*0.06)[...,None])
    # camera
    z,cx,cy=cam(t) if N>3 else (1.0,OX,OY)
    cx,cy=clampc(z,cx,cy)
    M=np.float32([[z,0,OX-z*cx],[0,z,OY-z*cy]])
    ident=abs(z-1)<1e-4 and abs(cx-OX)<1e-3 and abs(cy-OY)<1e-3
    wf=(lambda a_,fl=cv2.INTER_LINEAR: a_) if ident else (lambda a_,fl=cv2.INTER_LINEAR: cv2.warpAffine(a_,M,(W,H),flags=fl,borderMode=cv2.BORDER_REPLICATE))
    fr=wf(room)
    mx,my,sm,sh_=wf(mapx),wf(mapy),wf(smask),wf(shade)
    scr=cv2.remap(s,mx,my,cv2.INTER_CUBIC if z>1.2 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*sh_[...,None]*1.05
    fr=fr*(1-sm[...,None])+np.clip(scr,0,255)*sm[...,None]
    if vp!='none':
        vin=vlayer[...,:3][...,::-1]*255*(0.9)+col*0.06+vrim[...,None]*col*0.3
        fr=fr*(1-vlayer[...,3:4])+vin*vlayer[...,3:4]
    fr=fr*vig
    fd=float(bt[bd==1][0]) if len(bt) and (bd==1).any() else None
    if MOB:
        away=float(np.clip((z-1.12)/(ZMAX-1.25),0,1)); away=away*away*(3-2*away)
        fr=draw_phone(fr,t,away*1150)
        fr=TT.draw_col(fr,t-START,lambda tt,tau:beat_env(tt+START,tau),away)
    else:
        fr=TT.draw(fr,t if N>3 else 6.0,beat_env,fd,z)
    o8=cv2.LUT(np.clip(fr,0,255).astype(np.uint8),LUT)
    o8=np.clip(o8.astype(np.int16)+GR.integers(-3,4,(H//2,W//2,1),dtype=np.int16).repeat(2,0).repeat(2,1),0,255).astype(np.uint8)
    cv2.imwrite(f'{out}/c{i-i_start:04d}.jpg',o8,[cv2.IMWRITE_JPEG_QUALITY,95])
print('done',len(files))
