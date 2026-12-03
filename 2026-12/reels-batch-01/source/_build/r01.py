from lib import *
R = 'r01'
DUR = 33.0
L = lambda i: lt(R, i)

css = """
body{background:#F3F4F6}
#bg{position:absolute;inset:0;background:radial-gradient(800px 600px at 50% 35%,#FFFFFF,#F3F4F6 70%)}
.h{position:absolute;color:#111}
.mute{color:#62666D}
.blue{color:#3867FF}
#ph{position:absolute;left:325px;top:300px;width:430px;height:760px;border-radius:58px;background:#111;padding:14px;box-shadow:0 40px 90px rgba(17,17,17,.22)}
#scr{position:relative;width:402px;height:732px;border-radius:46px;background:#fff;overflow:hidden}
.notch{position:absolute;left:146px;top:12px;width:110px;height:30px;border-radius:20px;background:#111;z-index:5}
.screen{position:absolute;inset:0;background:#fff}
.t28{font:600 28px Inter}
.tile{position:absolute;width:126px;height:126px;border-radius:6px;display:flex;align-items:center;justify-content:center}
.bub{position:absolute;max-width:300px;padding:16px 22px;border-radius:26px;font:600 28px Inter}
.portal{position:absolute;width:250px;height:250px;border-radius:50%;overflow:hidden;background:#E3E5E9;border:6px solid #fff;box-shadow:0 20px 50px rgba(17,17,17,.18)}
.portal img{position:absolute;left:-10px;top:10px;width:270px}
.ann{position:absolute;display:flex;align-items:center;gap:12px;padding:14px 20px;border-radius:18px;background:#111;color:#fff;font:700 30px Inter}
.ann .dot{width:34px;height:34px;border-radius:50%;background:#3867FF;display:flex;align-items:center;justify-content:center}
.big{position:absolute;top:330px;width:420px;height:640px;border-radius:40px;padding:44px 38px;box-shadow:0 30px 70px rgba(17,17,17,.14)}
"""

body = ['<div id="bg"></div>']
js = []
S = lambda *a, **k: body.append(scene(*a, **k))

def portal(i, f, x, y):
    return f'<div class="portal" id="{i}" style="left:{x}px;top:{y}px;opacity:0"><img src="assets/{f}" alt="V"></div>'

# ---------- the phone lives 0 -> 23.9 (scene s1)
p_end = 23.75
tiles = ''
icons_t = ['bag', 'heart', 'box', 'star', 'bag', 'box', 'heart', 'bag', 'star']
shades = ['#E7E9EE', '#DADDE3', '#EEF0F3', '#D5D9E0', '#C9D3F5', '#E3E5E9', '#EDEFF2', '#DCDFE5', '#E6E8EC']
for i in range(9):
    x = 6 + (i % 3) * 130; y = 300 + (i // 3) * 130
    tiles += f'<div class="tile" id="tl{i}" style="left:{x}px;top:{y}px;background:{shades[i]}">{icon(icons_t[i],46,"#9AA0A8",1.6)}</div>'

S('s1', 0, p_end, f"""
<div class="h disp" id="hk1" style="left:0;width:1080px;text-align:center;top:300px;font-size:92px;line-height:1">Instagram okkate</div>
<div class="h disp blue" id="hk2" style="left:0;width:1080px;text-align:center;top:400px;font-size:92px;line-height:1">saripothunda?</div>
<div id="ph"><div id="scr"><div class="notch"></div>
  <div class="screen" id="pf">
    <div class="abs" style="left:24px;top:64px;font:800 32px Inter;color:#111">yourshop</div>
    <div class="abs" style="left:24px;top:124px;width:110px;height:110px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center">{icon('bag',50,'#fff',1.8)}</div>
    <div class="abs" style="left:160px;top:140px;font:800 30px Inter;color:#111">128</div><div class="abs" style="left:150px;top:180px;font:500 22px Inter;color:#62666D" data-layout-ignore>posts</div>
    <div class="abs" style="left:262px;top:140px;font:800 30px Inter;color:#111">4.2k</div><div class="abs" style="left:250px;top:180px;font:500 22px Inter;color:#62666D" data-layout-ignore>followers</div>
    <div class="abs" style="left:24px;top:248px;width:354px;height:40px;border-radius:10px;background:#EEF0F3"></div>
    {tiles}
    <svg id="tap" class="abs" style="left:240px;top:520px;opacity:0" width="70" height="70" viewBox="0 0 70 70"><circle cx="35" cy="35" r="26" fill="rgba(17,17,17,.18)" stroke="#111" stroke-width="3"/></svg>
  </div>
  <div class="screen" id="post" style="opacity:0">
    <div class="abs" style="left:24px;top:64px;font:800 30px Inter;color:#111">yourshop</div>
    <div class="abs" style="left:0;top:116px;width:402px;height:402px;background:#C9D3F5;display:flex;align-items:center;justify-content:center">{icon('bag',150,'#3867FF',1.2)}</div>
    <div class="abs" id="hrt" style="left:24px;top:540px;color:#111">{icon('heart',56,'currentColor',2)}</div>
    <div class="abs" style="left:100px;top:540px;color:#111">{icon('send',52,'#111',2)}</div>
    <svg id="bighrt" class="abs" style="left:126px;top:242px;opacity:0" width="150" height="150" viewBox="0 0 24 24" fill="#fff" stroke="none"><path d="{''}M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/></svg>
    <div class="abs" style="left:24px;top:620px;font:600 28px Inter;color:#111">New collection 🛍</div>
  </div>
  <div class="screen" id="dm" style="opacity:0;background:#fff">
    <div class="abs" style="left:0;top:0;width:402px;height:118px;border-bottom:2px solid #EEF0F3"></div>
    <div class="abs" style="left:24px;top:60px;width:46px;height:46px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center">{icon('bag',24,'#fff',2)}</div>
    <div class="abs" style="left:84px;top:66px;font:800 30px Inter;color:#111">yourshop</div>
    <div class="abs" style="left:110px;top:150px;width:180px;height:180px;border-radius:18px;background:#C9D3F5;display:flex;align-items:center;justify-content:center" id="dmimg">{icon('bag',80,'#3867FF',1.4)}</div>
    <div class="bub" id="b1" style="right:20px;top:360px;background:#111;color:#fff">Hi, price entha?</div>
    <div class="abs" id="sent" style="right:26px;top:440px;font:600 24px Inter;color:#9AA0A8" data-layout-ignore>Sent</div>
    <div class="abs" id="waitdots" style="left:24px;top:500px;padding:18px 24px;border-radius:26px;background:#EEF0F3;display:flex;gap:10px"><i class="d" style="width:14px;height:14px;border-radius:50%;background:#9AA0A8;display:block"></i><i class="d" style="width:14px;height:14px;border-radius:50%;background:#9AA0A8;display:block"></i><i class="d" style="width:14px;height:14px;border-radius:50%;background:#9AA0A8;display:block"></i></div>
    <div class="abs" style="left:20px;top:650px;width:362px;height:60px;border-radius:30px;border:2px solid #E3E5E9;font:500 26px Inter;color:#9AA0A8;padding:14px 22px" data-layout-ignore>Message…</div>
  </div>
  <div class="screen" id="other" style="opacity:0;background:#fff">
    <div class="abs" style="left:24px;top:64px;font:800 30px Inter;color:#111">othershop</div>
    <div class="abs" style="left:0;top:116px;width:402px;height:402px;background:#C9D3F5;display:flex;align-items:center;justify-content:center">{icon('bag',150,'#3867FF',1.2)}</div>
    <div class="abs" style="left:24px;top:540px;font:800 34px Inter;color:#111">₹2,499</div>
    <div class="abs" id="obtn" style="left:24px;top:610px;width:354px;height:74px;border-radius:16px;background:#111;color:#fff;font:700 30px Inter;display:flex;align-items:center;justify-content:center">Order now</div>
  </div>
  <div class="screen" id="web" style="opacity:0;background:#fff">
    <div class="abs" style="left:16px;top:56px;width:370px;height:50px;border-radius:25px;background:#EEF0F3;font:600 24px Inter;color:#62666D;display:flex;align-items:center;justify-content:center;gap:8px" data-layout-ignore>{icon('shield',20,'#62666D',2)}yourshop.com</div>
    <div class="abs" style="left:16px;top:124px;width:370px;height:270px;border-radius:20px;background:#C9D3F5;display:flex;align-items:center;justify-content:center">{icon('bag',120,'#3867FF',1.2)}</div>
    <div class="abs" style="left:24px;top:410px;font:700 30px Inter;color:#111">Handloom Saree</div>
    <div class="abs" id="wprice" style="left:24px;top:452px;font:800 40px Inter;color:#111">₹2,499</div>
    <div class="abs" id="wstock" style="left:220px;top:458px;padding:6px 14px;border-radius:12px;background:#E8F0FF;color:#3867FF;font:700 24px Inter" data-layout-ignore>In stock</div>
    <div class="abs" id="wdel" style="left:24px;top:518px;display:flex;gap:10px;align-items:center;font:600 26px Inter;color:#292929" data-layout-ignore>{icon('truck',30,'#292929',2)}Delivery in 3–5 days</div>
    <div class="abs" id="wbtn" style="left:16px;top:590px;width:370px;height:80px;border-radius:18px;background:#3867FF;color:#fff;font:700 30px Inter;display:flex;align-items:center;justify-content:center">Buy now</div>
    <div class="abs" id="wok" style="left:16px;top:590px;width:370px;height:80px;border-radius:18px;background:#111;color:#fff;font:700 30px Inter;display:flex;align-items:center;justify-content:center;gap:10px;opacity:0">{icon('check',30,'#fff',3)}Order placed</div>
  </div>
</div></div>
<div class="abs" id="clk" style="left:40px;top:560px;width:250px;opacity:0">
  <div style="width:150px;height:150px;border-radius:50%;background:#fff;border:6px solid #111;position:relative;margin:0 auto">
    <div id="hand1" style="position:absolute;left:69px;top:24px;width:6px;height:52px;background:#111;border-radius:3px;transform-origin:3px 51px"></div>
    <div id="hand2" style="position:absolute;left:69px;top:40px;width:6px;height:36px;background:#3867FF;border-radius:3px;transform-origin:3px 35px"></div>
  </div>
  <div class="disp" id="clkt" style="text-align:center;font-size:44px;margin-top:18px;color:#111">10:02</div>
  <div style="text-align:center;font:700 28px Inter;color:#62666D">no reply yet</div>
</div>
<div class="ann" id="a1" style="left:775px;top:740px;opacity:0"><span class="dot">{icon('check',22,'#fff',3)}</span>Price</div>
<div class="ann" id="a2" style="left:775px;top:820px;opacity:0"><span class="dot">{icon('check',22,'#fff',3)}</span>Stock</div>
<div class="ann" id="a3" style="left:40px;top:800px;opacity:0"><span class="dot">{icon('check',22,'#fff',3)}</span>Delivery</div>
<div class="ann" id="a4" style="left:40px;top:560px;opacity:0;background:#3867FF">{icon('clock',34,'#fff',2)}0 min wait</div>
{portal('pv1','v-confused.png',770,600)}
{portal('pv2','v-worried.png',780,330)}
{portal('pv3','v-excited.png',780,330)}
""")
tprob = wt(R, 'common')
js += [
 # hook: phone small under title
 'tl.fromTo("#ph",{scale:.62,y:150},{scale:.62,y:150,duration:.01},0);',
 'tl.fromTo("#hk1,#hk2",{scale:1.04},{scale:1,duration:.6,ease:"expo.out"},0);',
 'tl.fromTo("#tl0,#tl1,#tl2,#tl3,#tl4,#tl5,#tl6,#tl7,#tl8",{scale:.6,opacity:0},{scale:1,opacity:1,duration:.35,stagger:.06,ease:"back.out(2)"},0.15);',
 f'tl.fromTo("#pv1",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{tprob-0.1});',
 f'tl.to("#pv1",{{rotation:-6,duration:.2,yoyo:true,repeat:1}},{tprob+0.4});',
 f'tl.to("#hk1,#hk2",{{opacity:0,y:-60,filter:"blur(8px)",duration:.3,ease:"power3.in"}},{L(1)[0]-0.45});',
 f'tl.to("#pv1",{{opacity:0,scale:.5,duration:.25,ease:"power3.in"}},{L(1)[0]-0.4});',
 f'tl.to("#ph",{{scale:1,y:0,duration:.6,ease:"power3.inOut"}},{L(1)[0]-0.45});',
]
# product liked
tn = wt(R, 'nachindi')
js += [
 f'tl.fromTo("#tap",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.2}},{L(1)[0]+0.4});',
 f'tl.to("#tap",{{opacity:0,duration:.15}},{L(1)[0]+0.75});',
 f'tl.fromTo("#post",{{opacity:0,scale:.3,transformOrigin:"68% 72%"}},{{opacity:1,scale:1,duration:.4,ease:"expo.out"}},{L(1)[0]+0.7});',
 f'tl.fromTo("#bighrt",{{opacity:0,scale:.2}},{{opacity:1,scale:1.15,duration:.3,ease:"back.out(3)"}},{tn});',
 f'tl.to("#bighrt",{{opacity:0,scale:1.4,duration:.3}},{tn+0.6});',
 f'tl.to("#hrt",{{color:"#3867FF",duration:.1}},{tn});',
 f'tl.fromTo("#hrt",{{scale:1}},{{scale:1.35,duration:.12,yoyo:true,repeat:1}},{tn});',
]
# DM
js.append(f'tl.set("#pf",{{opacity:0}},{L(1)[0]+1.15});')
tmsg = wt(R, 'message')
js += [
 f'tl.fromTo("#dm",{{opacity:0,x:402}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{L(2)[0]-0.1});',
 f'tl.fromTo("#b1",{{opacity:0,y:30,scale:.8,transformOrigin:"100% 100%"}},{{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(2)"}},{tmsg-0.1});',
 f'tl.fromTo("#sent",{{opacity:0}},{{opacity:1,duration:.2}},{tmsg+0.4});',
 f'tl.fromTo("#waitdots",{{opacity:0}},{{opacity:1,duration:.2}},{L(3)[0]});',
 f'tl.fromTo("#dm .d",{{y:0}},{{y:-8,duration:.25,stagger:.12,yoyo:true,repeat:9,ease:"sine.inOut"}},{L(3)[0]});',
]
js.append(f'tl.set("#post",{{opacity:0}},{L(2)[0]+0.35});')
# waiting clock 10:02 -> 1:47, customer leaves
tvere = wt(R, 'vere')
js += [
 f'tl.fromTo("#clk",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{L(3)[0]});',
 f'tl.fromTo("#hand1",{{rotation:0}},{{rotation:1440,duration:{tvere-L(3)[0]},ease:"power1.in"}},{L(3)[0]});',
 f'tl.fromTo("#hand2",{{rotation:60}},{{rotation:180,duration:{tvere-L(3)[0]},ease:"power1.in"}},{L(3)[0]});',
 f'(function(){{const o={{m:602}};tl.to(o,{{m:827,duration:{round(tvere-L(3)[0],2)},ease:"power1.in",onUpdate:()=>{{const h=Math.floor(o.m/60),mm=Math.floor(o.m%60);document.getElementById("clkt").textContent=((h-1)%12+1)+":"+String(mm).padStart(2,"0")}}}},{L(3)[0]});}})();',
 f'tl.fromTo("#pv2",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{tvere-0.3});',
 f'tl.fromTo("#other",{{opacity:0,x:402}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{tvere});',
 f'tl.fromTo("#obtn",{{scale:1}},{{scale:.92,duration:.1,yoyo:true,repeat:1}},{wt(R,"chusi")+0.2});',
 f'tl.fromTo("#obtn",{{backgroundColor:"#111111"}},{{backgroundColor:"#3867FF",duration:.2,immediateRender:false}},{wt(R,"chusi")+0.3});',
 f'tl.to("#clk",{{opacity:0,x:-60,duration:.25,ease:"power3.in"}},{L(4)[0]-0.35});',
 f'tl.to("#pv2",{{opacity:0,scale:.5,duration:.2}},{L(4)[0]-0.3});',
]
js.append(f'tl.set("#dm",{{opacity:0}},{tvere+0.45});')
# website: same phone, product page
tpr = wt(R, 'price', 1); tst = wt(R, 'stock'); tde = wt(R, 'delivery')
js += [
 f'tl.fromTo("#web",{{clipPath:"circle(0px at 200px 360px)"}},{{clipPath:"circle(900px at 200px 360px)",duration:.55,ease:"power2.inOut"}},{L(4)[0]-0.1});',
 f'tl.fromTo("#web",{{opacity:0}},{{opacity:1,duration:.01}},{L(4)[0]-0.1});',
 f'tl.set("#other",{{opacity:0}},{L(4)[0]+0.5});',
 f'tl.fromTo("#pv3",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{L(4)[0]+0.2});',
 f'tl.to("#pv3",{{opacity:0,scale:.5,duration:.2}},{tpr-0.35});',
 f'tl.fromTo("#a1",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{tpr});',
 f'tl.fromTo("#wprice",{{scale:1}},{{scale:1.15,duration:.15,yoyo:true,repeat:1,transformOrigin:"0 50%"}},{tpr});',
 f'tl.fromTo("#a2",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{tst});',
 f'tl.fromTo("#wstock",{{scale:1}},{{scale:1.2,duration:.15,yoyo:true,repeat:1}},{tst});',
 f'tl.fromTo("#a3",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{tde});',
 f'tl.fromTo("#wdel",{{scale:1}},{{scale:1.08,duration:.15,yoyo:true,repeat:1,transformOrigin:"0 50%"}},{tde});',
 f'tl.to("#a1,#a2,#a3",{{opacity:0,duration:.2}},{L(5)[0]-0.1});',
]
tw = wt(R, 'wait')
js += [
 f'tl.fromTo("#a4",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{tw-0.1});',
 f'tl.fromTo("#wbtn",{{scale:1}},{{scale:.93,duration:.1,yoyo:true,repeat:1}},{tw+0.6});',
 f'tl.fromTo("#wok",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{tw+0.8});',
 f'tl.to("#ph",{{scale:.55,y:-120,opacity:0,filter:"blur(10px)",duration:.35,ease:"power3.in"}},{p_end-0.38});',
 f'tl.to("#a4",{{opacity:0,duration:.2}},{p_end-0.3});',
]

# ---------- s2 Instagram vs website purposes
s2s, s2e = p_end, 30.2
S('s2', s2s, s2e, f"""
<div class="big" id="c1" style="left:90px;background:#111;color:#fff">
  {icon('megaphone',80,'#fff',1.6)}
  <div style="font:700 30px Inter;color:#A3A8B0;margin-top:40px;letter-spacing:.08em">INSTAGRAM</div>
  <div class="disp" style="font-size:70px;line-height:1;margin-top:12px">Marketing</div>
  <svg width="340" height="160" viewBox="0 0 340 160" style="margin-top:60px"><path id="reach" d="M0 150 C60 140 90 110 140 100 S230 40 340 10" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>
  <div style="font:600 28px Inter;color:#A3A8B0;margin-top:20px">Reach · reels · followers</div>
</div>
<div class="big" id="c2" style="left:570px;background:#fff;color:#111">
  {icon('cart',80,'#3867FF',1.6)}
  <div style="font:700 30px Inter;color:#62666D;margin-top:40px;letter-spacing:.08em">WEBSITE</div>
  <div class="disp" style="font-size:70px;line-height:1;margin-top:12px">Orders</div>
  <div id="ordlist" style="margin-top:50px;display:flex;flex-direction:column;gap:14px">
    <div class="ord" style="display:flex;gap:12px;align-items:center;font:600 28px Inter"><span style="width:30px;height:30px;border-radius:50%;background:#3867FF;display:flex;align-items:center;justify-content:center">{icon('check',18,'#fff',3)}</span>Order #1024</div>
    <div class="ord" style="display:flex;gap:12px;align-items:center;font:600 28px Inter"><span style="width:30px;height:30px;border-radius:50%;background:#3867FF;display:flex;align-items:center;justify-content:center">{icon('check',18,'#fff',3)}</span>Order #1025</div>
    <div class="ord" style="display:flex;gap:12px;align-items:center;font:600 28px Inter"><span style="width:30px;height:30px;border-radius:50%;background:#3867FF;display:flex;align-items:center;justify-content:center">{icon('check',18,'#fff',3)}</span>Order #1026</div>
  </div>
</div>
<div class="abs disp" id="plus" style="left:490px;top:600px;width:100px;height:100px;border-radius:50%;background:#3867FF;color:#fff;font-size:70px;display:flex;align-items:center;justify-content:center;opacity:0">+</div>
""")
js += [
 f'tl.fromTo("#c1",{{opacity:0,x:-120,rotation:-4}},{{opacity:1,x:0,rotation:0,duration:.55,ease:"expo.out"}},{L(6)[0]-0.15});',
 f'tl.fromTo("#reach",{{strokeDasharray:500,strokeDashoffset:500}},{{strokeDashoffset:0,duration:.9,ease:"power2.out"}},{wt(R,"marketing")});',
 f'tl.fromTo("#c2",{{opacity:0,x:120,rotation:4}},{{opacity:1,x:0,rotation:0,duration:.55,ease:"expo.out"}},{L(7)[0]-0.15});',
 f'tl.fromTo("#c2 .ord",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.3,stagger:.18,ease:"expo.out"}},{wt(R,"orders")});',
 f'tl.fromTo("#plus",{{opacity:0,scale:0,rotation:-90}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.5)"}},{L(8)[0]});',
 f'tl.to("#c1",{{x:-14,duration:.3,ease:"power2.out"}},{L(8)[0]});',
 f'tl.to("#c2",{{x:14,duration:.3,ease:"power2.out"}},{L(8)[0]});',
 f'tl.to("#c1,#c2,#plus",{{opacity:0,y:-60,filter:"blur(8px)",duration:.3,ease:"power3.in"}},{s2e-0.32});',
]

# ---------- s3 end card
S('s3', s2e, DUR, f"""
{portal('pv4','v-ok.png',415,300)}
<div class="h disp" id="e1" style="left:0;width:1080px;text-align:center;top:600px;font-size:68px;line-height:1.05">Marketing + Orders<br><span class="blue">= one strong business</span></div>
<div class="abs" id="e2" style="left:160px;top:800px;width:760px;height:110px;border-radius:999px;background:#111;color:#fff;font-family:'Space Grotesk';font-weight:600;font-size:56px;display:flex;align-items:center;justify-content:center;gap:20px">{icon('phonecall',46,'#fff',2.2)}{PHONE}</div>
<img id="e3" src="assets/logo-black.png" class="abs" style="left:370px;top:960px;width:340px" alt="vcreate">
<div class="h disp mute" id="e4" style="left:0;width:1080px;text-align:center;top:1040px;font-size:38px">We Build. You Grow.</div>
""")
js += [
 f'tl.fromTo("#pv4",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{s2e});',
 f'tl.fromTo("#e1",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.25}},{s2e+0.1});',
 f'tl.fromTo("#e2",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{s2e+0.35});',
 f'tl.fromTo("#e3,#e4",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,stagger:.12,ease:"expo.out"}},{s2e+0.6});',
]

cap_h, cap_j = captions(R, 'pill', keywords=('price', 'website', 'marketing', 'orders'), top=1085, height=150, fs=46, maxw=5, maxc=30)
body.append(cap_h); js.append(cap_j)

sfx = [('pop', tprob - 0.1, 0.3), ('whoosh-short', L(1)[0] - 0.45, 0.3), ('click-soft', L(1)[0] + 0.4, 0.5), ('pop', tn, 0.3),
       ('whoosh-short', L(2)[0] - 0.1, 0.25), ('notification', tmsg - 0.1, 0.25), ('whoosh-short', tvere, 0.3),
       ('click', wt(R, 'chusi') + 0.2, 0.4), ('whoosh', L(4)[0] - 0.1, 0.35), ('ping', tpr, 0.25), ('ping', tst, 0.25),
       ('ping', tde, 0.25), ('click', tw + 0.6, 0.4), ('chime', tw + 0.8, 0.3), ('whoosh-short', L(6)[0] - 0.15, 0.3),
       ('whoosh-short', L(7)[0] - 0.15, 0.3), ('pop', L(8)[0], 0.35), ('sparkle', s2e + 0.35, 0.25)]
build(R, 'VCreate · Instagram okkate saripothunda?', '#F3F4F6', css, '\n'.join(body), '\n'.join(js), DUR, sfx=sfx, music_vol=0.11)
