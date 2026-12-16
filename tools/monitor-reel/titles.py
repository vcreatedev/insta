# Animated, beat-aware titles for monitor reels (vcreate brand: Space Grotesk / Inter, one blue accent #3867FF).
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
BLUE=(56,103,255); WHITE=(255,255,255)
INTER='/usr/share/fonts/opentype/inter/Inter-{}.otf'

def _font(path,size,wght=None):
    f=ImageFont.truetype(path,size)
    if wght: f.set_variation_by_axes([wght])
    return f

def _layer(w,h,draw):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); draw(ImageDraw.Draw(im),im); a=np.array(im).astype(np.float32)/255
    return a

def _spaced(d,xy,text,font,fill,track):
    x,y=xy
    for ch in text: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+track
def _spaced_w(d,text,font,track): return sum(d.textlength(c,font=font)+track for c in text)-track

class Titles:
    def __init__(s,W,H,name,url,tagline,grotesk,logo_path,screen_bottom,duration,benefits=(),col_x=None,col_y=None,col_w=480):
        s.W,s.H,s.dur=W,H,duration; s.bar=1.88
        s.colx=col_x; s.coly=col_y  # left text column (used when a phone sits on the right)
        fb=_font(grotesk,36,600); tmp0=ImageDraw.Draw(Image.new('RGBA',(1,1)))
        def chip(txt):
            tw=int(tmp0.textlength(txt,font=fb)); w,h=min(col_w,tw+86),70
            def d_(d,im):
                d.rounded_rectangle((0,0,w-1,h-1),radius=20,fill=(17,17,17,215),outline=(56,103,255,150),width=2)
                d.ellipse((22,25,42,45),fill=BLUE+(255,)); d.line((27,35,31,39,37,30),fill=WHITE+(255,),width=3)
                d.text((58,13),txt,font=fb,fill=WHITE+(255,))
            return _layer(w,h,d_)
        s.benefits=[chip(b) for b in benefits]
        fm=_font(grotesk,34,700); mt='Website kavala? DM “WEBSITE”'; mw=int(tmp0.textlength(mt,font=fm))+60
        s.mid=_layer(mw,74,lambda d,im:(d.rounded_rectangle((0,0,mw-1,73),radius=37,fill=BLUE+(255,)),d.text((30,14),mt,font=fm,fill=WHITE+(255,))))
        s.mid_glow=cv2.GaussianBlur(s.mid[...,3],(0,0),16)
        tmp=ImageDraw.Draw(Image.new('RGBA',(1,1)))
        # eyebrow
        fe=_font(INTER.format('SemiBold'),30); ew=int(_spaced_w(tmp,'WE BUILT THIS WEBSITE FOR',fe,5))+4
        s.eyebrow=_layer(ew,44,lambda d,im:_spaced(d,(0,0),'WE BUILT THIS WEBSITE FOR',fe,BLUE+(255,),5))
        # client name, big; auto-fit width
        size=132
        while True:
            fn=_font(grotesk,size,700); nw=int(tmp.textlength(name,font=fn))
            if nw<=W-120 or size<60: break
            size-=6
        s.name=_layer(nw+40,size+50,lambda d,im:d.text((20,6),name,font=fn,fill=WHITE+(255,)))
        # soft glow behind the name
        g=cv2.GaussianBlur(s.name[...,3],(0,0),14); s.name_glow=g
        # url pill
        fu=_font(INTER.format('Medium'),32); uw=int(tmp.textlength(url,font=fu)); pw,ph=uw+150,68
        def pill(d,im):
            d.rounded_rectangle((0,0,pw-1,ph-1),radius=34,fill=(17,17,17,200),outline=(255,255,255,60),width=2)
            d.ellipse((28,26,44,42),fill=(46,204,113,255)); d.text((56,17),'LIVE',font=_font(INTER.format('Bold'),22),fill=(46,204,113,255))
            d.text((118,13),url,font=fu,fill=WHITE+(240,))
        s.pill=_layer(pw,ph,pill); s.pill_y=int(screen_bottom+150)
        # tagline
        ft=_font(INTER.format('SemiBold'),40 if col_x else 38)
        lines=[tagline]
        if col_x and tmp.textlength(tagline,font=ft)>col_w:
            wds=tagline.split(); lines=['']
            for w_ in wds:
                if tmp.textlength((lines[-1]+' '+w_).strip(),font=ft)>col_w: lines.append(w_)
                else: lines[-1]=(lines[-1]+' '+w_).strip()
        tw=int(max(tmp.textlength(l,font=ft) for l in lines))
        s.tag=_layer(tw+4,54*len(lines)+6,lambda d,im:[d.text(((tw-d.textlength(l,font=ft))/2,54*k),l,font=ft,fill=(235,235,235,255)) for k,l in enumerate(lines)])
        # CTA button
        fc=_font(grotesk,40,700); cta='DM us “WEBSITE”'; cw=int(tmp.textlength(cta,font=fc)); bw,bh=cw+110,96
        def btn(d,im):
            d.rounded_rectangle((0,0,bw-1,bh-1),radius=48,fill=BLUE+(255,))
            d.text((55,20),cta,font=fc,fill=WHITE+(255,))
        s.cta=_layer(bw,bh,btn)
        s.cta_glow=cv2.GaussianBlur(s.cta[...,3],(0,0),18)
        lg=Image.open(logo_path).convert('RGBA'); lw=200; lg=lg.resize((lw,int(lg.height*lw/lg.width)),Image.LANCZOS)
        s.logo=np.array(lg).astype(np.float32)/255

    def _put(s,fr,lay,cx,y,alpha=1.0,scale=1.0,dy=0,reveal=1.0,glow=None,glow_col=(255,255,255),glow_k=0.0):
        if alpha<=0.003: return fr
        L=lay; G=glow
        if abs(scale-1)>1e-3:
            nw,nh=max(1,int(L.shape[1]*scale)),max(1,int(L.shape[0]*scale))
            L=cv2.resize(L,(nw,nh),interpolation=cv2.INTER_LINEAR)
            if G is not None: G=cv2.resize(G,(nw,nh),interpolation=cv2.INTER_LINEAR)
        h,w=L.shape[:2]; x=int(cx-w/2); y=int(y+dy-(h-lay.shape[0])/2)
        x0,y0=max(0,x),max(0,y); x1,y1=min(s.W,x+w),min(s.H,y+h)
        if x1<=x0 or y1<=y0: return fr
        sub=L[y0-y:y1-y,x0-x:x1-x]
        a=sub[...,3:4]*alpha
        if reveal<1:  # left-to-right wipe with a soft edge
            xs=np.arange(sub.shape[1])[None,:,None]/max(1,w); edge=0.04
            a=a*np.clip((reveal*(1+edge)-xs)/edge,0,1)
        if G is not None and glow_k>0:
            gg=G[y0-y:y1-y,x0-x:x1-x][...,None]*alpha*glow_k
            if reveal<1: gg=gg*np.clip((reveal*(1.04)-xs)/0.04,0,1)
            fr[y0:y1,x0:x1]+=gg*np.array(glow_col[::-1],np.float32)
        rgb=sub[...,2::-1]*255
        fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-a)+rgb*a
        return fr

    def draw_col(s,fr,t,beat_env,away=0.0):
        # hook layout: big name for the first ~2.3s, then it shrinks into a header; text column on the left of the phone
        W,H=s.W,s.H; ease=lambda u:1-(1-min(max(u,0),1))**3
        top=np.clip(1-np.arange(H)/380,0,1)[:,None,None]*0.5; fr*=(1-top)
        eb,ed=beat_env(t,0.18); bar=s.bar
        sh=ease((t-2.3)/0.7)                        # 0 -> 1 shrink
        u=ease(t/0.35)*(1-sh); fr=s._put(fr,s.eyebrow,W/2,150,alpha=u,dy=(1-ease(t/0.35))*16)
        rev=min(1,max(0,(t-0.1)/0.45))
        sc=(1-0.42*sh)*(1+0.012*ed+0.004*eb)
        fr=s._put(fr,s.name,W/2,192-92*sh,alpha=1.0,scale=sc,reveal=rev,glow=s.name_glow,glow_col=(56,103,255),glow_k=0.55+0.9*ed)
        vis=1-away; cx=s.colx; y=s.coly
        u=ease((t-0.9)/0.5)*vis; fr=s._put(fr,s.pill,cx,y,alpha=u,dy=(1-u)*24)
        tc=s.dur-max(3.4,1.6*bar)
        for k,b in enumerate(s.benefits):            # one benefit per bar
            t0=1.5+k*bar; u=ease((t-t0)/0.45)*vis*(1-ease((t-tc+0.6)/0.4))
            fr=s._put(fr,b,cx,y+110+k*92,alpha=u,dy=(1-ease((t-t0)/0.45))*30)
        tm=s.dur*0.5; u=ease((t-tm)/0.4)*(1-ease((t-tm-3.0)/0.4))*vis   # mid-video CTA
        if u>0.003:
            sc=1+0.2*np.exp(-max(0,t-tm)*4)*np.cos(max(0,t-tm)*10)+0.03*ed
            fr=s._put(fr,s.mid,W/2 if away>0.5 else cx,y+110+len(s.benefits)*92+20,alpha=u,scale=sc*min(1,490/s.mid.shape[1]),glow=s.mid_glow,glow_col=(56,103,255),glow_k=0.6)
        u=ease((t-tc)/0.6); fr=s._put(fr,s.tag,cx,y+150,alpha=u,dy=(1-u)*24)
        u2=(t-tc-0.4)/0.45
        if u2>0:
            pop=1+0.25*np.exp(-u2*3)*np.cos(u2*9) if u2<1.6 else 1
            fr=s._put(fr,s.cta,cx,y+150+s.tag.shape[0]+40,alpha=min(1,u2*2),scale=pop*(1+0.05*ed+0.02*eb),glow=s.cta_glow,glow_col=(56,103,255),glow_k=0.5+0.8*ed)
        u=ease((t-0.4)/0.8); fr=s._put(fr,s.logo,cx,H-175,alpha=u)
        return fr

    def draw(s,fr,t,beat_env,first_down,zoom=1.0):
        W,H=s.W,s.H; ease=lambda u:1-(1-min(max(u,0),1))**3
        # darken top & bottom bands slightly for legibility
        top=np.clip(1-np.arange(H)/420,0,1)[:,None,None]*0.45; fr*=(1-top)
        eb,ed=beat_env(t,0.18)
        # eyebrow: slide up + fade
        u=ease((t-0.2)/0.6); fr=s._put(fr,s.eyebrow,W/2,150,alpha=u,dy=(1-u)*20)
        # name: wipe in over the first two bars after the first downbeat, then pulse on downbeats
        r0=first_down if first_down is not None else 0.6; bar=s.bar
        rev=min(1,max(0,(t-r0)/(bar*1.0)))
        rev=np.floor(rev*8+1e-6)/8 if rev<1 else 1  # step on each beat (8 steps)
        sc=1+0.012*ed+0.004*eb
        fr=s._put(fr,s.name,W/2,192,alpha=1.0 if t>=r0 else 0,scale=sc,reveal=rev,glow=s.name_glow,glow_col=(56,103,255),glow_k=0.55+0.9*ed)
        # live pill
        u=ease((t-r0-bar*1.2)/0.5)*float(np.clip((1.25-zoom)/0.2,0,1)); fr=s._put(fr,s.pill,W/2,s.pill_y,alpha=u,dy=(1-u)*24)
        # tagline + CTA for the final stretch
        tc=max(r0+bar*3,s.dur-max(3.2,1.4*bar))
        u=ease((t-tc)/0.6); fr=s._put(fr,s.tag,W/2,H-400,alpha=u,dy=(1-u)*24)
        u2=(t-tc-0.4)/0.45
        if u2>0:
            pop=1+0.25*np.exp(-u2*3)*np.cos(u2*9) if u2<1.6 else 1  # elastic pop
            sc=pop*(1+0.05*ed+0.02*eb)
            fr=s._put(fr,s.cta,W/2,H-320,alpha=min(1,u2*2),scale=sc,glow=s.cta_glow,glow_col=(56,103,255),glow_k=0.5+0.8*ed)
        u=ease((t-0.4)/0.8); fr=s._put(fr,s.logo,W/2,H-170,alpha=u)
        return fr
