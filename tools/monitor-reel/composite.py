# usage: python3 composite.py BG_GREEN SITE_DIR V_PNG|none LOGO FONT OUT_DIR "line1" "line2"
import sys,glob,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
bgp,sited,vp,logop,fontp,out,l1,l2=sys.argv[1:9]
W,H=1080,1920; S=1.1; Y0=-158; XO=int((1024*S-W)/2)
bg=cv2.imread(bgp); hsv=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV)
g=((hsv[...,0]>45)&(hsv[...,0]<80)&(hsv[...,1]>120)&(hsv[...,2]>120)).astype(np.uint8); g[870:]=0; g[:500]=0
n,lab,st,_=cv2.connectedComponentsWithStats(g); g=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
xs=np.nonzero(g.any(0))[0]; x0,x1=xs.min(),xs.max()
cx=np.arange(x0+3,x1-2); top=[np.nonzero(g[:,x])[0].min() for x in cx]; bot=[np.nonzero(g[:,x])[0].max() for x in cx]
pt=np.polyfit(cx,top,2); pb=np.polyfit(cx,bot,2)
# canvas background
big=cv2.resize(bg,(int(1024*S),int(1536*S)),interpolation=cv2.INTER_LANCZOS4)[:,XO:XO+W]
canvas=np.zeros((H,W,3),np.float32); hb=big.shape[0]+Y0; canvas[:hb]=big[-Y0:]
botc=big[-30:].mean((0,1))
for y in range(hb-80,H):  # fade floor into near-black
    a=min(1,(y-(hb-80))/80); base=canvas[y] if y<hb else botc
    canvas[y]=(1-a)*base+a*botc*max(0.25,1-(y-hb)/400)
gm=cv2.resize(g.astype(np.float32),(int(1024*S),int(1536*S)),interpolation=cv2.INTER_LINEAR)[:,XO:XO+W]
gm=cv2.dilate(gm,np.ones((3,3)),1); gm=cv2.GaussianBlur(gm,(3,3),0)
smask=np.zeros((H,W),np.float32); smask[:hb]=gm[-Y0:]
canvas*=(1-smask[...,None])  # remove green
canvas*=0.82
# remap grid: output (y,x) -> site (u,v)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); bx=(xx+XO)/S; by=(yy-Y0)/S
T=np.polyval(pt,bx); B=np.polyval(pb,bx)
sw,sh=1500,520
mapx=((bx-x0)/(x1-x0)*sw).astype(np.float32); mapy=((by-T)/(B-T)*sh).astype(np.float32)
# curvature shading: edges of curved screen slightly darker
shade=(1-0.18*((bx-(x0+x1)/2)/((x1-x0)/2))**2).astype(np.float32)
# glow mask (ellipse around screen spilling on wall + desk)
scx=W/2-XO*0+0; scy=Y0+np.polyval(pt,512)*S/2+np.polyval(pb,512)*S/2
d=((xx-scx)/700)**2+((yy-scy)/520)**2; glow=np.exp(-d*2.2).astype(np.float32)
desk=np.exp(-(((xx-scx)/650)**2+((yy-(Y0+1000*S))/180)**2)*2).astype(np.float32)
glow=np.clip(glow*0.9+desk*0.8,0,1)*(1-smask)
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
for i,f in enumerate(files):
    s=cv2.imread(f).astype(np.float32)
    scr=cv2.remap(s,mapx,mapy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*shade[...,None]*1.05
    m=cv2.resize(s,(8,4),interpolation=cv2.INTER_AREA).astype(np.float32)
    c=m.mean((0,1)); c=c/ (c.max()+1e-3)*min(255,c.max()*1.3)  # saturate-ish
    col=c if col is None else col*0.85+c*0.15
    fr=canvas+scr*smask[...,None]
    fr=fr+glow[...,None]*col*0.42
    vin=vlayer[...,:3][...,::-1]*255*(0.9)+col*0.06
    vin=vin+vrim[...,None]*col*0.3
    fr=fr*(1-vlayer[...,3:4])+vin*vlayer[...,3:4]
    fa=min(1,i/15)
    fr=fr*(1-ova_a*fa)+ovc*ova_a*fa
    cv2.imwrite(f'{out}/c{i:04d}.jpg',np.clip(fr,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
print('done',len(files))
