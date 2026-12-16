# Website showcase compositor: the website is the main attraction.
# Desktop monitor dominant, phone beside it (lower right), quiet room lit softly by the site's colours,
# no camera moves, no beat pulses, grain only on the room. Text: a short intro and a short end credit only.
# usage: python3 showcase.py SHOTS.json DESKTOP_DIR MOBILE_DIR OUT_DIR   (env BG, SCALE, SCREEN_Y, PHONE_W)
import sys, os, glob, json, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
shots, ddir, mdir, out = sys.argv[1:5]
S_ = json.load(open(shots)); HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
S = float(os.environ.get('SCALE', 1.24))
bg = cv2.imread(os.environ.get('BG', f'{HERE}/bg-monitor-C-straight-16x9.png')); bh, bw = bg.shape[:2]
# ---- screen geometry from the green screen in the background ----
hsv = cv2.cvtColor(bg, cv2.COLOR_BGR2HSV)
g = ((hsv[..., 0] > 40) & (hsv[..., 0] < 85) & (hsv[..., 1] > 150) & (hsv[..., 2] > 170)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(g); g = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
xs = np.nonzero(g.any(0))[0]; x0, x1 = xs.min(), xs.max()
cx_ = np.arange(x0 + 3, x1 - 2); pt = np.polyfit(cx_, [np.nonzero(g[:, x])[0].min() for x in cx_], 3); pb = np.polyfit(cx_, [np.nonzero(g[:, x])[0].max() for x in cx_], 3)
ys = np.nonzero(g.any(1))[0]; scy_b = (ys.min() + ys.max()) / 2; scx_b = (x0 + x1) / 2
XO = int(np.clip(scx_b * S - W / 2, 0, bw * S - W)); Y0 = int(float(os.environ.get('SCREEN_Y', 740)) - scy_b * S)
f = bg.astype(np.float32); spill = np.clip(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), 0, None); f[..., 1] -= spill
spill = cv2.GaussianBlur(spill, (0, 0), 6) / 255.0
def place(img, interp=cv2.INTER_LANCZOS4):
    r = cv2.resize(img, (int(bw * S), int(bh * S)), interpolation=interp)[:, XO:XO + W]
    o = np.zeros((H, W) + r.shape[2:], np.float32); s0 = max(0, -Y0); d0 = max(0, Y0); k = min(r.shape[0] - s0, H - d0); o[d0:d0 + k] = r[s0:s0 + k]
    if d0 > 0 and r.ndim == 3:
        strip = cv2.GaussianBlur(r[:60], (0, 0), 25).mean(0)
        for y in range(d0): o[y] = strip * (0.35 + 0.65 * y / d0)
    return o, d0 + k
room, hb = place(f); spillm, _ = place(spill, cv2.INTER_LINEAR)
botc = room[hb - 30:hb].mean((0, 1))
for y in range(hb - 80, H):
    a_ = min(1, (y - (hb - 80)) / 80); base = room[y] if y < hb else botc
    room[y] = (1 - a_) * base + a_ * botc * max(0.2, 1 - (y - hb) / 400)
gm, _ = place(g.astype(np.float32), cv2.INTER_LINEAR); smask = cv2.GaussianBlur(cv2.dilate(gm, np.ones((3, 3))), (3, 3), 0)
room *= (1 - smask[..., None]) * 0.8
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
room *= (1 - 0.45 * np.clip((((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.5) / (H * 0.55)) ** 2) - 0.2, 0, 1))[..., None]
bx = (xx + XO) / S; by = (yy - Y0) / S; T = np.polyval(pt, bx); B = np.polyval(pb, bx)
dfiles = sorted(glob.glob(ddir + '/s*.jpg')); mfiles = sorted(glob.glob(mdir + '/s*.jpg'))
sh, sw = cv2.imread(dfiles[0]).shape[:2]
colx = np.arange(bw, dtype=np.float64); hcol = np.clip(np.polyval(pb, colx) - np.polyval(pt, colx), 10, None)
cum = np.cumsum(1 / hcol); u_of = (cum - cum[int(x0)]) / (cum[int(x1)] - cum[int(x0)])
mapx = (np.interp(bx, colx, u_of) * sw).astype(np.float32); mapy = ((by - T) / (B - T) * sh).astype(np.float32)
shade = (1 - 0.10 * ((bx - scx_b) / ((x1 - x0) / 2)) ** 2).astype(np.float32)
scx = scx_b * S - XO; scy = scy_b * S + Y0; rows = np.nonzero(smask.max(1) > 0.5)[0]; s_top, s_bot = rows.min(), rows.max()
halo = np.exp(-(((xx - scx) / 720) ** 2 + ((yy - scy) / 540) ** 2) * 2.2).astype(np.float32)
glow = np.clip(spillm / max(spillm.max(), 1e-3) * 1.1 + halo * 0.3, 0, 1.2) * (1 - smask)
small = (W // 4, H // 4); smx, smy, ssm = cv2.resize(mapx, small), cv2.resize(mapy, small), cv2.resize(smask, small)
# ---- phone ----
PWID = int(os.environ.get('PHONE_W', 340)); BZ = 12; SCW = PWID - 2 * BZ; SCH = int(SCW * 844 / 390); PHH = SCH + 2 * BZ
PX = W - PWID - 34; PY = int(s_bot + int(os.environ.get('PHONE_GAP', 18)))  # below the screen: no desktop content hidden
def _phone():
    k = 3; im = Image.new('RGBA', (PWID * k, PHH * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, PWID * k - 1, PHH * k - 1), radius=54 * k, fill=(14, 14, 16, 255), outline=(78, 80, 86, 255), width=3 * k)
    d.rounded_rectangle((BZ * k, BZ * k, (BZ + SCW) * k - 1, (BZ + SCH) * k - 1), radius=42 * k, fill=(0, 0, 0, 0))
    d.rounded_rectangle(((PWID / 2 - 38) * k, (BZ + 9) * k, (PWID / 2 + 38) * k, (BZ + 31) * k), radius=11 * k, fill=(0, 0, 0, 255))
    a = np.array(im.resize((PWID, PHH), Image.LANCZOS)).astype(np.float32) / 255
    m = Image.new('L', (SCW * k, SCH * k), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, SCW * k - 1, SCH * k - 1), radius=42 * k, fill=255)
    return a, np.array(m.resize((SCW, SCH), Image.LANCZOS)).astype(np.float32)[..., None] / 255
PHA, SCM = _phone()
shadow = np.zeros((PHH + 160, PWID + 160), np.float32); shadow[80:80 + PHH, 80:80 + PWID] = 1; shadow = cv2.GaussianBlur(shadow, (0, 0), 28)
pmask = np.zeros((H, W), np.float32); h_ = min(PHH, H - PY); pmask[PY:PY + h_, PX:PX + PWID] = PHA[:h_, :, 3]
pmask[PY + BZ:PY + BZ + SCH, PX + BZ:PX + BZ + SCW] = np.maximum(pmask[PY + BZ:PY + BZ + SCH, PX + BZ:PX + BZ + SCW], SCM[..., 0])
def draw_phone(fr, sc):
    c = sc.mean((0, 1)); gy, gx = PY - 80, PX - 80
    a0, a1 = max(0, gy), min(H, gy + shadow.shape[0]); w_ = min(shadow.shape[1], W - gx)
    sa = shadow[a0 - gy:a1 - gy, :w_][..., None]; fr[a0:a1, gx:gx + w_] = fr[a0:a1, gx:gx + w_] * (1 - 0.6 * sa) + sa * c * 0.12
    layer = np.zeros((PHH, PWID, 3), np.float32); am = np.zeros((PHH, PWID, 1), np.float32)
    layer[BZ:BZ + SCH, BZ:BZ + SCW] = sc * SCM; am[BZ:BZ + SCH, BZ:BZ + SCW] = SCM
    pa = PHA[..., 3:4]; layer = layer * (1 - pa) + PHA[..., 2::-1] * 255 * pa; am = np.maximum(am, pa)
    fr[PY:PY + h_, PX:PX + PWID] = fr[PY:PY + h_, PX:PX + PWID] * (1 - am[:h_]) + layer[:h_] * am[:h_]
    return fr
# ---- cursor (only during the interaction, fading in/out) ----
cj = json.load(open(ddir + '/cursor.json')) if os.path.exists(ddir + '/cursor.json') else {'path': [], 'windows': []}
CUR = np.array(cj['path'], np.float64).reshape(-1, 3); WINS = cj['windows']
def _sprite(hh=30):
    k = 4; im = Image.new('RGBA', (hh * k, hh * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = [(0, 0), (0, 26), (6.5, 20), (10.5, 29.5), (14.5, 27.8), (10.6, 18.6), (19, 18.6)]; sc = hh / 30 * k; P = [(x * sc + 2 * k, y * sc + 2 * k) for x, y in P]
    d.polygon(P, fill=(255, 255, 255, 255)); d.line(P + [P[0]], fill=(17, 17, 17, 255), width=int(1.6 * k), joint='curve')
    a = np.array(im.resize((hh, hh), Image.LANCZOS)).astype(np.float32) / 255; return a[..., [2, 1, 0]] * 255, a[..., 3:4]
CRGB, CA = _sprite()
def cursor_alpha(t):
    for a, b in WINS:
        if a - 0.2 <= t <= b + 0.2: return float(np.clip(min(t - (a - 0.2), (b + 0.2) - t) / 0.25, 0, 1))
    return 0.0
def draw_cursor(s, t):
    al = cursor_alpha(t)
    if al <= 0 or not len(CUR): return s
    x, y = int(np.interp(t, CUR[:, 0], CUR[:, 1])) - 2, int(np.interp(t, CUR[:, 0], CUR[:, 2])) - 2; h, w = CA.shape[:2]
    X0, Y0_, X1, Y1 = max(0, x), max(0, y), min(sw, x + w), min(sh, y + h)
    if X1 <= X0 or Y1 <= Y0_: return s
    a = CA[Y0_ - y:Y1 - y, X0 - x:X1 - x] * al; s = s.copy()
    s[Y0_:Y1, X0:X1] = (s[Y0_:Y1, X0:X1] * (1 - a) + CRGB[Y0_ - y:Y1 - y, X0 - x:X1 - x] * a).astype(np.uint8); return s
# ---- text: short intro and end credit (VCreate identity) ----
GROT = f'{HERE}/SpaceGrotesk.ttf'; INTER = '/usr/share/fonts/opentype/inter/Inter-{}.otf'
def font(p, size, w=None):
    ft = ImageFont.truetype(p, size)
    if w: ft.set_variation_by_axes([w])
    return ft
def text_layer(lines):
    im = Image.new('RGBA', (W, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 0
    for txt, ft, col, track in lines:
        tw = sum(d.textlength(c, font=ft) + track for c in txt) - track; x = (W - tw) / 2
        for c in txt: d.text((x, y), c, font=ft, fill=col); x += d.textlength(c, font=ft) + track
        y += ft.size + 18
    return np.array(im).astype(np.float32) / 255
intro = text_layer([(S_['client'], font(GROT, 62, 600), (255, 255, 255, 255), 0),
                    ('WEBSITE BY VCREATE', font(INTER.format('Medium'), 24), (56, 103, 255, 255), 5)])
outro = text_layer([(S_['site'], font(INTER.format('Medium'), 40), (255, 255, 255, 255), 0),
                    ('WEBSITE BY VCREATE', font(INTER.format('Medium'), 22), (56, 103, 255, 255), 5)])
INTRO_Y = int(s_top - 230); OUTRO_Y = int(PY + PHH + 60) if PY + PHH + 200 < H else INTRO_Y
def put(fr, lay, y, al, dy=0):
    if al <= 0.003: return fr
    y = int(y + dy); hh = min(lay.shape[0], H - y); a = lay[:hh, :, 3:4] * al
    fr[y:y + hh] = fr[y:y + hh] * (1 - a) + lay[:hh, :, 2::-1] * 255 * a; return fr
ease = lambda u: 1 - (1 - min(max(u, 0), 1)) ** 3
L = S_['length']; N = min(len(dfiles), len(mfiles), int(L * FPS))
GR = np.random.default_rng(3); roommask = ((1 - smask) * (1 - pmask))[..., None]
os.makedirs(out, exist_ok=True); col = None
ONLY = set(int(x) for x in os.environ.get('ONLY', '').split(',') if x)
for i in range(N):
    t = i / FPS
    if ONLY and i not in ONLY: continue
    s = draw_cursor(cv2.imread(dfiles[i]), t); m = cv2.imread(mfiles[i])
    c = cv2.resize(s, (16, 8), interpolation=cv2.INTER_AREA).astype(np.float32).mean((0, 1)); c = c / (c.max() + 1e-3) * min(255, c.max() * 1.2)
    col = c if col is None else col * 0.96 + c * 0.04                      # slow, steady colour drift (no pulses)
    lit = cv2.remap(s, smx, smy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) * ssm[..., None]
    bloom = cv2.resize(cv2.GaussianBlur(lit, (0, 0), 9), (W, H))
    fr = room + glow[..., None] * col * 0.42 + bloom * 0.30 * (1 - smask[..., None])
    scr = cv2.remap(s, mapx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) * shade[..., None]
    fr = fr * (1 - smask[..., None]) + np.clip(scr, 0, 255) * smask[..., None]
    fr = draw_phone(fr, cv2.resize(m, (SCW, SCH), interpolation=cv2.INTER_AREA).astype(np.float32))
    top = np.clip(1 - np.arange(H) / 360, 0, 1)[:, None, None] * 0.4; fr *= (1 - top * roommask)
    ai = ease((t - 0.15) / 0.5) * (1 - ease((t - 2.1) / 0.5)); fr = put(fr, intro, INTRO_Y, ai, (1 - ease((t - 0.15) / 0.5)) * 14)
    ao = ease((t - (L - 2.4)) / 0.6); fr = put(fr, outro, OUTRO_Y, ao, (1 - ao) * 14)
    o8 = np.clip(fr, 0, 255)
    o8 = o8 + GR.integers(-3, 4, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1) * roommask   # grain on the room only
    cv2.imwrite(f'{out}/c{i:04d}.jpg', np.clip(o8, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
print('frames', N, '| screen', s_top, s_bot, '| phone', PX, PY, PWID, PHH, '| intro y', INTRO_Y, 'outro y', OUTRO_Y)
