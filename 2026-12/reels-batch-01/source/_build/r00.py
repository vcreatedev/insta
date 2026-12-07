from lib import *
R = 'r00'
DUR = 26.6
L = lambda i: lt(R, i)

css = """
body{background:#0B0B0D}
#bg{position:absolute;inset:0;background:radial-gradient(900px 700px at 70% 30%,rgba(56,103,255,.22),transparent 60%),#0B0B0D}
#gridbg{position:absolute;inset:-200px;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:90px 90px}
.h{position:absolute;color:#fff}
.mute{color:#A3A8B0}
.blue{color:#3867FF}
.tcard{position:absolute;width:240px;height:330px;border-radius:22px;background:#1A1B1F;border:2px solid #2A2C31;padding:22px;overflow:hidden}
.tcard i{display:block;background:#2A2C31;border-radius:8px;margin-bottom:14px}
.stamp{position:absolute;left:14px;top:130px;transform:rotate(-14deg);border:4px solid #A3A8B0;color:#A3A8B0;font:700 28px Inter;padding:6px 14px;border-radius:10px;letter-spacing:.08em}
#custom{position:absolute;left:150px;top:330px;width:780px;height:640px;border-radius:30px;background:#161616;border:2px solid #292929;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.5)}
.pcard{position:absolute;left:420px;top:330px;width:590px;height:700px;border-radius:36px;background:#161616;border:2px solid #292929;color:#fff;padding:48px 44px;box-shadow:0 30px 90px rgba(56,103,255,.25)}
.panel{position:absolute;border-radius:28px;overflow:hidden}
.tile{position:absolute;width:420px;height:200px;border-radius:28px;background:#18191D;border:2px solid #2A2C31;padding:30px 30px;color:#fff}
.tile .lab{font:700 38px Inter;line-height:1.12;margin-top:18px}
.tick{position:absolute;right:26px;top:26px;width:50px;height:50px;border-radius:50%;background:#3867FF;display:flex;align-items:center;justify-content:center}
.pill{position:absolute;border-radius:999px;font-family:'Space Grotesk';font-weight:600;display:flex;align-items:center;justify-content:center;gap:22px}
"""

def vimg(i, f, x, y, h, op=0):
    return f'<img id="{i}" class="v" src="assets/{f}" style="left:{x}px;top:{y}px;height:{h}px;opacity:{op}" alt="V">'

body = []
js = []
S = lambda *a, **k: body.append(scene(*a, **k))

body.append('<div id="bg"></div><div id="gridbg"></div>')
js.append('tl.fromTo("#gridbg",{x:0,y:0},{x:-90,y:-90,duration:%s,ease:"none"},0);' % DUR)

# ---------- S1 hook 0 - 3.3
t1e = 3.3
S('s1', 0, t1e, f"""
<div class="h disp mute" id="s1a" style="left:84px;top:330px;font-size:66px">Budget lo</div>
<div class="h disp" id="s1b" style="left:80px;top:410px;font-size:92px;line-height:1">E-commerce</div>
<div class="h disp" id="s1c" style="left:80px;top:515px;font-size:92px;line-height:1">website</div>
<div class="h disp blue" id="s1d" style="left:80px;top:620px;font-size:92px;line-height:1">kavala?</div>
<div class="abs" id="s1cart" style="left:84px;top:800px;width:120px;height:120px;border-radius:30px;background:#18191D;border:2px solid #2A2C31;display:flex;align-items:center;justify-content:center">{icon('cart',64,'#fff',1.8)}</div>
<div class="abs" id="s1tag" style="left:226px;top:822px;padding:18px 28px;border-radius:20px;background:#1F1F1F;border:2px solid #292929;color:#fff;font:700 44px Inter">₹ ???</div>
{vimg('s1v','v-pose-waving.png',640,340,730,1)}
""")
js += [
 'tl.fromTo("#s1b,#s1c,#s1d",{scale:1.06,transformOrigin:"0% 50%"},{scale:1,duration:.6,ease:"expo.out",stagger:.05},0);',
 'tl.fromTo("#s1v",{y:30},{y:0,duration:.7,ease:"expo.out"},0);',
 'tl.to("#s1v",{rotation:-2,transformOrigin:"50% 100%",duration:.35,yoyo:true,repeat:3,ease:"sine.inOut"},0.1);',
 f'tl.fromTo("#s1cart",{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:.45,ease:"back.out(2)"}},{L(1)[0]});',
 f'tl.fromTo("#s1tag",{{x:-40,opacity:0,rotation:-8}},{{x:0,opacity:1,rotation:-3,duration:.5,ease:"back.out(2)"}},{L(1)[0]+0.25});',
 f'tl.to("#s1tag",{{rotation:3,duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{L(1)[0]+0.75});',
 f'tl.to("#s1a,#s1b,#s1c,#s1d,#s1cart,#s1tag",{{x:-140,opacity:0,filter:"blur(10px)",duration:.3,ease:"power3.in",stagger:.03}},{t1e-0.34});',
 f'tl.to("#s1v",{{x:300,opacity:0,duration:.3,ease:"power3.in"}},{t1e-0.32});',
]

# ---------- S2 custom vs template 3.3 - 6.2
t2s, t2e = t1e, 6.22
cards = []
for i in range(6):
    x = 130 + (i % 3) * 280; y = 330 + (i // 3) * 370
    cards.append(f'<div class="tcard" id="tc{i}" style="left:{x}px;top:{y}px"><i style="height:110px"></i><i style="height:22px;width:80%"></i><i style="height:22px;width:60%"></i><i style="height:46px;width:50%;margin-top:26px"></i><div class="stamp" id="st{i}">TEMPLATE</div></div>')
S('s2', t2s, t2e, ''.join(cards) + f"""
<div id="custom">
  <div id="cu-nav" class="abs" style="left:0;top:0;width:780px;height:84px;background:#111;display:flex;align-items:center;padding:0 34px;gap:26px">
    <img src="assets/monogram-v.png" style="height:38px;filter:invert(1)"><span style="color:#fff;font:600 28px Inter;opacity:.8">Shop</span><span style="color:#fff;font:600 28px Inter;opacity:.5">Collections</span><span style="color:#fff;font:600 28px Inter;opacity:.5">About</span>
  </div>
  <div id="cu-hero" class="abs" style="left:34px;top:116px;width:712px;height:270px;border-radius:22px;background:linear-gradient(120deg,#111 0%,#2b2f3a 100%)"></div>
  <div id="cu-title" class="abs disp" style="left:70px;top:160px;color:#fff;font-size:62px;line-height:1">Your brand.<br>Your design.</div>
  <div id="cu-btn" class="abs" style="left:70px;top:316px;padding:10px 26px;border-radius:999px;background:#3867FF;color:#fff;font:700 28px Inter">Shop now</div>
  <div id="cu-p1" class="abs" style="left:34px;top:410px;width:220px;height:200px;border-radius:18px;background:#262626"></div>
  <div id="cu-p2" class="abs" style="left:280px;top:410px;width:220px;height:200px;border-radius:18px;background:#262626"></div>
  <div id="cu-p3" class="abs" style="left:526px;top:410px;width:220px;height:200px;border-radius:18px;background:#262626"></div>
  <svg id="cu-pen" class="abs" style="left:600px;top:250px" width="80" height="80" viewBox="0 0 24 24" fill="#fff" stroke="#111" stroke-width="1.2"><path d="M4 2l14 9-6 1.5L9 19z"/></svg>
</div>
<div class="h disp" id="s2lab" style="left:0;width:1080px;text-align:center;top:1010px;font-size:58px;opacity:0">100% <span class="blue">custom design</span></div>
""")
ts = wt(R, 'completely')
tc = wt(R, 'custom')
for i in range(6):
    js.append(f'tl.fromTo("#tc{i}",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},{t2s+0.02+i*0.05});')
    js.append(f'tl.fromTo("#st{i}",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"power4.in"}},{ts+0.05+i*0.06});')
    js.append(f'tl.to("#tc{i}",{{y:900,rotation:{(-1)**i*18},opacity:0,duration:.45,ease:"power3.in"}},{tc-0.05+i*0.03});')
js += [
 f'tl.fromTo("#custom",{{scale:.4,opacity:0,y:120}},{{scale:1,opacity:1,y:0,duration:.6,ease:"expo.out"}},{tc+0.1});',
 f'tl.fromTo("#cu-hero",{{scaleX:0,transformOrigin:"0 50%"}},{{scaleX:1,duration:.4,ease:"power3.out"}},{tc+0.35});',
 f'tl.fromTo("#cu-title",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{tc+0.6});',
 f'tl.fromTo("#cu-btn",{{scale:0}},{{scale:1,duration:.35,ease:"back.out(2.5)"}},{tc+0.8});',
 f'tl.fromTo("#cu-p1,#cu-p2,#cu-p3",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.35,stagger:.08,ease:"expo.out"}},{tc+0.85});',
 f'tl.fromTo("#cu-pen",{{x:0,y:0}},{{x:-470,y:70,duration:.7,ease:"power2.inOut"}},{tc+0.35});',
 f'tl.to("#cu-pen",{{x:-300,y:-60,duration:.5,ease:"power2.inOut"}},{tc+1.05});',
 f'tl.fromTo("#s2lab",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2}},{tc+0.3});',
 # carry-across exit: custom card shrinks to the left
 f'tl.to("#custom",{{scale:.25,x:-420,y:-260,opacity:0,filter:"blur(6px)",duration:.35,ease:"power3.in"}},{t2e-0.36});',
 f'tl.to("#s2lab",{{opacity:0,duration:.15}},{t2e-0.3});',
]

# ---------- S3 price reveal 6.22 - 10.32
t3s, t3e = t2e, 10.32
S('s3', t3s, t3e, f"""
<img id="s3logo" src="assets/logo-white.png" class="abs" style="left:300px;top:310px;width:480px;opacity:0" alt="vcreate">
{vimg('s3v','v-pose-presenting.png',-40,420,700)}
<div class="pcard" id="s3card" style="opacity:0">
  <div style="font:700 26px Inter;letter-spacing:.14em;color:#A3A8B0">PACKAGE</div>
  <div class="disp" style="font-size:64px;line-height:1.02;margin-top:14px">Complete<br>E-commerce</div>
  <div style="height:2px;background:#292929;margin:34px 0"></div>
  <div class="disp" id="s3price" style="font-size:132px;line-height:1;color:#3867FF">₹0</div>
  <div style="font:600 28px Inter;color:#A3A8B0;margin-top:14px">fixed price · one time</div>
  <div style="margin-top:38px;display:flex;flex-direction:column;gap:18px;font:600 30px Inter">
    <div id="s3f1" style="display:flex;gap:14px;align-items:center">{icon('cart',36,'#fff')}Full online store</div>
    <div id="s3f2" style="display:flex;gap:14px;align-items:center">{icon('layout',36,'#fff')}Custom design</div>
  </div>
</div>
""")
tv = wt(R, 'vee'); tf = wt(R, 'fifteen'); tcomp = wt(R, 'complete')
js += [
 f'tl.fromTo("#s3logo",{{opacity:0,scale:1.3,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.4,ease:"expo.out"}},{tv-0.05});',
 f'tl.to("#s3logo",{{opacity:0,y:-40,duration:.25,ease:"power3.in"}},{tf-0.35});',
 f'tl.fromTo("#s3card",{{opacity:0,x:200,rotation:6}},{{opacity:1,x:0,rotation:0,duration:.6,ease:"expo.out"}},{tf-0.3});',
 f'tl.fromTo("#s3v",{{opacity:0,x:-200}},{{opacity:1,x:0,duration:.6,ease:"expo.out"}},{tf-0.2});',
 f'(function(){{const o={{v:0}};tl.to(o,{{v:15000,duration:1.0,ease:"power3.out",onUpdate:()=>{{document.getElementById("s3price").textContent="₹"+Math.round(o.v).toLocaleString("en-IN")}}}},{tf});}})();',
 f'tl.fromTo("#s3price",{{scale:1}},{{scale:1.08,duration:.12,yoyo:true,repeat:1,transformOrigin:"0 50%"}},{tf+1.0});',
 f'tl.fromTo("#s3f1,#s3f2",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.35,stagger:.15,ease:"expo.out"}},{tcomp});',
 f'tl.to("#s3card,#s3v",{{opacity:0,y:-60,filter:"blur(8px)",duration:.28,ease:"power3.in"}},{t3e-0.3});',
]

# ---------- S4 CMS admin 10.32 - 14.5
t4s, t4e = t3e, 14.5
rows = ''.join(f'<div id="sb{i}" style="display:flex;gap:14px;align-items:center;padding:14px 18px;border-radius:12px;color:{"#fff" if i==2 else "#A3A8B0"};background:{"#2A2C31" if i==2 else "transparent"};font:600 28px Inter">{icon(n,28,"currentColor")}{lab}</div>' for i,(n,lab) in enumerate([('box','Products'),('cart','Orders'),('layout','Banners'),('edit','Pages')]))
S('s4', t4s, t4e, f"""
<div class="h disp" id="s4t" style="left:80px;top:300px;font-size:58px">Custom <span class="blue">CMS admin</span></div>
<div class="panel" id="adm" style="left:80px;top:400px;width:920px;height:330px;background:#18191D;border:2px solid #2A2C31">
  <div class="abs" style="left:0;top:0;width:250px;height:330px;border-right:2px solid #2A2C31;padding:22px 14px">{rows}</div>
  <div class="abs" style="left:280px;top:28px;font:700 26px Inter;color:#A3A8B0;letter-spacing:.1em">HOME BANNER</div>
  <div class="abs" style="left:280px;top:72px;width:600px;height:74px;border-radius:14px;background:#0B0B0D;border:2px solid #3867FF;padding:18px 22px;font:600 30px Inter;color:#fff"><span id="ftext">Festive Sale</span><span id="caret" style="display:inline-block;width:3px;height:34px;background:#fff;vertical-align:middle;margin-left:4px"></span></div>
  <div class="abs" style="left:280px;top:172px;font:700 26px Inter;color:#A3A8B0;letter-spacing:.1em">COLOUR</div>
  <div class="abs" id="sw1" style="left:280px;top:212px;width:64px;height:64px;border-radius:16px;background:#111;border:3px solid #fff"></div>
  <div class="abs" id="sw2" style="left:364px;top:212px;width:64px;height:64px;border-radius:16px;background:#3867FF;border:3px solid transparent"></div>
  <div class="abs" id="sw3" style="left:448px;top:212px;width:64px;height:64px;border-radius:16px;background:#E3E5E9;border:3px solid transparent"></div>
  <div class="abs" id="save" style="left:720px;top:218px;padding:14px 30px;border-radius:999px;background:#3867FF;color:#fff;font:700 28px Inter">Publish</div>
  <svg id="cur" class="abs" style="left:560px;top:280px" width="54" height="54" viewBox="0 0 24 24" fill="#fff" stroke="#111" stroke-width="1.2"><path d="M4 2l14 9-6 1.5L9 19z"/></svg>
</div>
<svg class="abs" style="left:520px;top:732px" width="40" height="60"><path id="flow" d="M20 0V60" stroke="#3867FF" stroke-width="4" stroke-dasharray="8 8"/></svg>
<div class="panel" id="site" style="left:80px;top:794px;width:920px;height:250px;background:#292929">
  <div id="sban" class="abs" style="left:20px;top:20px;width:880px;height:210px;border-radius:20px;background:#111;display:flex;align-items:center;padding:0 40px">
    <div><div class="disp" id="stext" style="color:#fff;font-size:64px;line-height:1">Festive Sale</div><div style="margin-top:14px;font:600 28px Inter;color:#fff;opacity:.7">yourstore.com</div></div>
  </div>
  <div class="abs cnr" style="left:6px;top:6px;width:44px;height:44px;border-left:6px solid #3867FF;border-top:6px solid #3867FF;opacity:0"></div>
  <div class="abs cnr" style="right:6px;top:6px;width:44px;height:44px;border-right:6px solid #3867FF;border-top:6px solid #3867FF;opacity:0"></div>
  <div class="abs cnr" style="left:6px;bottom:6px;width:44px;height:44px;border-left:6px solid #3867FF;border-bottom:6px solid #3867FF;opacity:0"></div>
  <div class="abs cnr" style="right:6px;bottom:6px;width:44px;height:44px;border-right:6px solid #3867FF;border-bottom:6px solid #3867FF;opacity:0"></div>
</div>
""")
tw = wt(R, 'website', 1); tcorner = wt(R, 'corner'); tchange = wt(R, 'change')
js += [
 f'tl.fromTo("#s4t",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2}},{t4s+0.02});',
 f'tl.fromTo("#adm",{{opacity:0,y:60,scale:.96}},{{opacity:1,y:0,scale:1,duration:.5,ease:"expo.out"}},{t4s+0.05});',
 f'tl.fromTo("#site",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{t4s+0.2});',
 f'tl.fromTo("#flow",{{strokeDashoffset:0}},{{strokeDashoffset:-64,duration:{t4e-t4s},ease:"none"}},{t4s});',
 f'tl.fromTo("#caret",{{opacity:1}},{{opacity:0,duration:.01,repeat:7,yoyo:true,repeatDelay:.25}},{t4s+0.3});',
]
# type "New Arrivals" replacing text
old, new = 'Festive Sale', 'New Arrivals'
t0 = t4s + 0.7
for k in range(len(old), -1, -1):
    js.append(f'tl.set("#ftext",{{textContent:"{old[:k]}"}},{round(t0 + (len(old)-k)*0.03,3)});')
t1 = t0 + len(old)*0.03 + 0.08
for k in range(1, len(new)+1):
    js.append(f'tl.set("#ftext",{{textContent:"{new[:k]}"}},{round(t1 + k*0.055,3)});')
t2 = t1 + len(new)*0.055
js += [
 f'tl.to("#cur",{{x:-170,y:-50,duration:.35,ease:"power2.inOut"}},{t2+0.02});',
 f'tl.set("#sw1",{{borderColor:"transparent"}},{t2+0.38}); tl.set("#sw2",{{borderColor:"#fff"}},{t2+0.38});',
 f'tl.to("#cur",{{x:200,y:-40,duration:.4,ease:"power2.inOut"}},{t2+0.5});',
 f'tl.fromTo("#save",{{scale:1}},{{scale:.9,duration:.08,yoyo:true,repeat:1}},{t2+0.92});',
 f'tl.set("#stext",{{textContent:"{new}"}},{t2+1.0});',
 f'tl.fromTo("#sban",{{backgroundColor:"#111111"}},{{backgroundColor:"#3867FF",duration:.3,immediateRender:false}},{t2+1.0});',
 f'tl.fromTo("#stext",{{y:30,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"expo.out",immediateRender:false}},{t2+1.0});',
 f'tl.fromTo("#s4 .cnr",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.3,stagger:.06,ease:"expo.out"}},{max(tcorner, t2+1.1)});',
 f'tl.to("#adm,#site,#s4t",{{opacity:0,scale:.9,filter:"blur(8px)",duration:.28,ease:"power3.in"}},{t4e-0.3});',
]
CMS_TIMES = (t0, t2, t2+1.0)

# ---------- S5 features 14.5 - 19.82
t5s, t5e = t4e, 19.82
feats = [('card', 'Online<br>payments', 'online'), ('search', 'Google<br>SEO', 'seo'), ('phone', 'Mobile<br>friendly', 'mobile'),
         ('rocket', 'Free<br>deployment', 'free'), ('wrench', '1 year service<br>&amp; maintenance', 'one')]
tiles = ''
for i, (ic, lab, key) in enumerate(feats):
    x = 90 + (i % 2) * 480 if i < 4 else 330
    y = 330 + (i // 2) * 240
    tiles += f'<div class="tile" id="ft{i}" style="left:{x}px;top:{y}px">{icon(ic,58,"#fff",1.8)}<div class="lab">{lab}</div><div class="tick" id="tk{i}">{icon("check",30,"#fff",3)}</div></div>'
S('s5', t5s, t5e, f'<div class="h disp" id="s5t" style="left:0;width:1080px;text-align:center;top:300px;font-size:0px"></div>' + tiles)
for i, (_, _, key) in enumerate(feats):
    t = wt(R, key) if key != 'one' else wt(R, 'one')
    js.append(f'tl.fromTo("#ft{i}",{{opacity:0,y:70,scale:.85}},{{opacity:1,y:0,scale:1,duration:.4,ease:"back.out(1.6)"}},{t-0.08});')
    js.append(f'tl.fromTo("#tk{i}",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(3)"}},{t+0.25});')
    js.append(f'tl.fromTo("#ft{i}",{{borderColor:"#3867FF"}},{{borderColor:"#2A2C31",duration:.6}},{t+0.25});')
js.append(f'tl.to("#s5 .tile",{{opacity:0,y:-80,duration:.3,stagger:.03,ease:"power3.in"}},{t5e-0.38});')
FEAT_T = [wt(R, k) for _, _, k in feats]

# ---------- S6 10-15 days live 19.82 - 21.72
t6s, t6e = t5e, 21.72
S('s6', t6s, t6e, f"""
<div class="h disp mute" style="left:90px;top:330px;font-size:54px" id="s6a">Launch in</div>
<div class="h disp" id="s6n" style="left:84px;top:400px;font-size:190px;line-height:1">10–15</div>
<div class="h disp" style="left:90px;top:640px;font-size:80px" id="s6b">days</div>
<div class="abs" style="left:90px;top:790px;width:540px;height:22px;border-radius:11px;background:#2A2C31"><div id="s6bar" style="width:540px;height:22px;border-radius:11px;background:#3867FF;transform-origin:0 50%"></div></div>
<div class="pill" id="s6live" style="left:90px;top:860px;width:300px;height:110px;background:#1F1F1F;border:2px solid #292929;color:#fff;font-size:60px"><span style="width:22px;height:22px;border-radius:50%;background:#3867FF;display:inline-block"></span>LIVE</div>
{vimg('s6v','v-pose-celebrating.png',650,320,720)}
""")
tlive = wt(R, 'live')
js += [
 f'tl.fromTo("#s6a,#s6n,#s6b",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.45,stagger:.06,ease:"expo.out"}},{t6s});',
 f'tl.fromTo("#s6bar",{{scaleX:0}},{{scaleX:1,duration:{tlive-t6s-0.05},ease:"power1.inOut"}},{t6s+0.05});',
 f'tl.fromTo("#s6live",{{scale:0,rotation:-10}},{{scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},{tlive});',
 f'tl.fromTo("#s6v",{{opacity:0,y:300}},{{opacity:1,y:0,duration:.5,ease:"back.out(1.5)"}},{tlive-0.15});',
 f'tl.to("#s6v",{{y:-30,duration:.25,yoyo:true,repeat:1,ease:"sine.out"}},{tlive+0.4});',
 f'tl.to("#s6a,#s6n,#s6b,#s6live,#s6v",{{opacity:0,filter:"blur(8px)",duration:.2}},{t6e-0.2});',
]

# ---------- S7 CTA 21.72 - end
t7s = t6e
S('s7', t7s, DUR, f"""
{vimg('s7v','v-pose-pointing-down.png',300,290,640)}
<div class="pill" id="s7num" style="left:110px;top:950px;width:860px;height:120px;background:#3867FF;color:#fff;font-size:62px">{icon('phonecall',52,'#fff',2.2)}{PHONE}</div>
<img id="s7logo" src="assets/logo-white.png" class="abs" style="left:350px;top:1090px;width:380px;opacity:0" alt="vcreate">
<div class="h disp" id="s7tag" style="left:0;width:1080px;text-align:center;top:1170px;font-size:40px;opacity:0;color:#A3A8B0">We Build. You Grow.</div>
""")
tend = T[R]['lineT'][7][1]
js += [
 f'tl.fromTo("#s7v",{{opacity:0,y:-120}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{t7s});',
 f'tl.fromTo("#s7num",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{wt(R,"number")-0.25});',
 f'tl.to("#s7v",{{y:16,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{wt(R,"number")});',
 f'tl.fromTo("#s7logo",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{tend+0.25});',
 f'tl.fromTo("#s7tag",{{opacity:0}},{{opacity:1,duration:.4}},{tend+0.45});',
]

cap_h, cap_j = captions(R, 'pop', keywords=('fifteen','thousand','custom','live'), top=1080, height=160, fs=60, maxw=4, maxc=24)
body.append(cap_h); js.append(cap_j)

sfx = [('whoosh-short', t1e - 0.3, 0.35), ('pop', L(1)[0], 0.3), ('glitch-1', ts + 0.05, 0.18), ('whoosh', tc, 0.3),
       ('impact-bass-1', tf, 0.45), ('riser', tf - 0.9, 0.15), ('whoosh-short', t4s - 0.05, 0.3), ('typing', CMS_TIMES[0], 0.25),
       ('click', CMS_TIMES[1] + 0.38, 0.4), ('click', CMS_TIMES[1] + 0.92, 0.4), ('sparkle', CMS_TIMES[2], 0.25)]
sfx += [('pop', t + 0.25, 0.3) for t in FEAT_T]
sfx += [('chime', tlive, 0.4), ('whoosh-short', t7s, 0.3), ('ping', wt(R, 'number') - 0.25, 0.35)]
build(R, 'VCreate · Complete E-commerce ₹15,000', '#0B0B0D', css, '\n'.join(body), '\n'.join(js), DUR, sfx=sfx, music_vol=0.12)
