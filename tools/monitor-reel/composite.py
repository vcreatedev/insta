# usage: python3 composite.py BG_GREEN SITE_DIR V_PNG|none LOGO FONT OUT_DIR "line1" "line2"
import sys,glob,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
bgp,sited,vp,logop,fontp,out,l1,l2=sys.argv[1:9]
W,H=1080,1920; S=1.1
bg=cv2.imread(bgp); hsv=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV); bh,bw=bg.shape[:2]
g=((hsv[...,0]>40)&(hsv[...,0]<85)&(hsv[...,1]>150)&(hsv[...,2]>170)).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(g); g=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
xs=np.nonzero(g.any(0))[0]; x0,x1=xs.min(),xs.max()
cx=np.arange(x0+3,x1-2); top=[np.nonzero(g[:,x])[0].min() for x in cx]; bot=[np.nonzero(g[:,x])[0].max() for x in cx]
pt=np.polyfit(cx,top,3); pb=np.polyfit(cx,bot,3)
ys=np.nonzero(g.any(1))[0]; scy_b=(ys.min()+ys.max())/2; scx_b=(x0+x1)/2
XO=int(np.clip(scx_b*S-W/2,0,bw*S-W)); Y0=int(max(410-ys.min()*S, 640-scy_b*S))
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
# text overlay (PIL, RGBA)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d_=ImageDraw.Draw(ov)
f1=ImageFont.truetype(fontp,56); f1.set_variation_by_axes([600]); f2=ImageFont.truetype(fontp,44); f2.set_variation_by_axes([600])
def ctext(y,t,f,fill):
    w=d_.textlength(t,font=f); d_.text(((W-w)/2,y),t,font=f,fill=fill)
ctext(200,l1,f1,(255,255,255,255)); ctext(290,l2,f2,(56,103,255,255))
logo=Image.open(logop).convert('RGBA'); lw=230; logo=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
ov.alpha_composite(logo,(W-lw-60,H-150) if vp!='none' else ((W-lw)//2,H-220))
f3=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',34)
t='DM us "WEBSITE"'
d_.text((W-60-d_.textlength(t,font=f3),H-230) if vp!='none' else ((W-d_.textlength(t,font=f3))/2,H-300),t,font=f3,fill=(255,255,255,235))
ova=np.array(ov).astype(np.float32)/255; ovc=ova[...,2::-1]*255; ova_a=ova[...,3:4]
files=sorted(glob.glob(sited+'/*.jpg')); col=None
import os; os.makedirs(out,exist_ok=True)
N=len(files); FPS=30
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
for i,f in enumerate(files):
    t=i/FPS
    s=cv2.imread(f).astype(np.float32)
    scr=cv2.remap(s,mapx,mapy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*shade[...,None]*1.05
    m=cv2.resize(s,(16,8),interpolation=cv2.INTER_AREA).astype(np.float32)
    c=m.mean((0,1)); c=c/ (c.max()+1e-3)*min(255,c.max()*1.3)
    col=c if col is None else col*0.85+c*0.15
    # light: breathing + flash when the screen content changes
    dchg=0 if mprev is None else float(np.abs(m-mprev).mean()); mprev=m
    flash=max(flash*0.9, float(np.clip((dchg-5)/35,0,1)))
    breathe=1+0.18*np.sin(2*np.pi*t/4.0)
    eb,ed=beat_env(t,0.16)
    if len(bt): breathe=1+0.06*np.sin(2*np.pi*t/4.0)+0.25*eb+0.55*ed
    k=0.5*breathe*(1+0.9*flash)
    lit=scr*smask[...,None]
    fr=canvas*(0.92+0.08*breathe)+lit
    fr=fr+glow[...,None]*col*k
    # bloom around the screen
    small=cv2.resize(lit,(W//4,H//4),interpolation=cv2.INTER_AREA); small=cv2.GaussianBlur(small,(0,0),9)
    bloom=cv2.resize(small,(W,H),interpolation=cv2.INTER_LINEAR)
    fr=fr+bloom*(0.35+0.45*flash)*(1-smask[...,None])
    # soft light sweep across the room every 7s
    ph=((t%7.0)/7.0)*3-1.5
    beam=np.exp(-((sweep_x-ph+sweep_y*0.6)**2)/0.02)*0.06
    fr=fr*(1+beam[...,None])
    vin=vlayer[...,:3][...,::-1]*255*(0.9)+col*0.06
    vin=vin+vrim[...,None]*col*0.3
    fr=fr*(1-vlayer[...,3:4])+vin*vlayer[...,3:4]
    # camera zoom about the screen centre (text stays fixed)
    z=zoom_at(i) if N>3 else 1.0
    if len(bt): zb,zd=beat_env(t,0.14); z=z*(1+0.010*zb+0.028*zd)
    if abs(z-1)>1e-3:
        cxz=scx+6*np.sin(2*np.pi*t/9); cyz=scy
        M=np.float32([[z,0,(1-z)*cxz],[0,z,(1-z)*cyz]])
        fr=cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    fa=min(1,i/15) if N>3 else 1
    fr=fr*(1-ova_a*fa)+ovc*ova_a*fa
    cv2.imwrite(f'{out}/c{i:04d}.jpg',np.clip(fr,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
print('done',len(files))
