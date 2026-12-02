#!/usr/bin/env python3
"""Design checks used by the VCreate design standard.
Usage: design-check.py out.png poster1.png [poster2.png ...]
Makes one sheet per poster row: feed thumbnail (270px wide), squint test (heavy blur), grayscale test.
Also prints WCAG contrast for any 'fg,bg' hex pairs passed with --pairs."""
import sys
from PIL import Image, ImageFilter
def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def contrast(a,b):
    l1,l2=sorted((lum(a),lum(b)),reverse=True); return (l1+0.05)/(l2+0.05)
if __name__=='__main__':
    args=sys.argv[1:]
    if '--pairs' in args:
        i=args.index('--pairs')
        for p in args[i+1:]:
            fg,bg=p.split(','); print(f'{fg} on {bg}: {contrast(fg,bg):.1f}:1')
        args=args[:i]
    out,files=args[0],args[1:]
    W,H=270,338
    sheet=Image.new('RGB',(W*3+40,H*len(files)+10*(len(files)+1)),(60,60,60))
    for r,f in enumerate(files):
        im=Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS)
        views=[im, im.filter(ImageFilter.GaussianBlur(7)), im.convert('L').convert('RGB')]
        for c,v in enumerate(views): sheet.paste(v,(10+c*(W+10),10+r*(H+10)))
    sheet.save(out)
