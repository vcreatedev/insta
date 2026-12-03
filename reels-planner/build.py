#!/usr/bin/env python3
"""Builds data.json, index.html and the plain-text exports from src/scripts.txt + src/captions.txt."""
import re, json, importlib.util, pathlib, math
ROOT = pathlib.Path(__file__).parent
SK = next(pathlib.Path("/root/.claude/skills/synced").glob("*/content-write/scripts/check_voice.py"))
spec = importlib.util.spec_from_file_location("cv", SK); cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)

PHONE_W = "+91 63636 04062"
SERIES = [  # (key, name, first, last)
 ("S0", "Existing reel", 0, 0), ("S1", "Business problems and website education", 1, 23),
 ("S2", "Customer psychology and growth", 24, 33), ("S3", "Industry-specific solutions", 34, 38),
 ("S4", "Custom software and automation", 39, 43), ("S5", "Website development awareness", 44, 48),
 ("S6", "Inside Vee Create", 49, 63), ("S7", "Live website showcases", 64, 74),
 ("S8", "Upcoming project showcases", 75, 86)]
def series_of(i):
    for k, n, a, b in SERIES:
        if a <= i <= b: return k, n
SITES = {64:"https://askusinteriors.com",65:"https://bhavyasreetravels.in",66:"https://ssliveevents.shop",67:"https://ffh.co.in",
 68:"https://leadsspire.com",69:"https://rkvhousekeeping.com",70:"https://nutirafoods.com",71:"https://trikatoyco.com",
 72:"https://eiracollections.com",74:"https://emailmarketingrevolutionsummit.com",86:"https://aahvanam.in"}
TITLES = {72:"Eira Collections",73:"Test Automation Innovation Summit",75:"VSN Vastraa",76:"Royal Queen Accessories",77:"Chill Zone Ice Creams",
 78:"Great Andhra Pradesh Handloom Gala",79:"SRC Jewellery",80:"Kravingo",81:"Kauzika by Sneha",82:"Dig Interiors",83:"Aadith Services",
 84:"Axsyntra",85:"Sky Is The Limit",86:"Aahvanam"}
CATS = {72:"Fashion and Retail",75:"Saree E-commerce",76:"Accessories E-commerce",77:"Food and Product Catalogue",78:"Fashion and Cultural Event",
 79:"Jewellery",80:"Food Business",81:"Fashion Brand",82:"Interior Design",83:"Service-Based Business",84:"Business Website",85:"Business Showcase",
 86:"Vee Create's own digital wedding invitation product"}
CTA = {"W": f"Mee business ki ilanti website kavali ante, mammalni contact avvandi. WhatsApp: {PHONE_W} 💬",
       "F": "Ilanti business and technology content kosam Vee Create ni follow avvandi. 👉 @vcreatewebsites",
       "S": "Useful ani anipisthe save cheskondi, mee business friend ki share cheyyandi. 🔖"}
BRAND_TAGS = ["#VeeCreate", "#WeBuildYouGrow", "#vcreatewebsites"]
SPELL = [(r"\bNext\.js\b", "Next J S"), (r"\bTailwind CSS\b", "Tailwind C S S"), (r"\b5 MB\b", "five M B"), (r"\bCMS\b", "C M S"), (r"\bSEO\b", "S E O")]
PRON = {"Vee Create":"Vee Create (VCreate, written as spoken)", "Next J S":"Next.js = Next J S", "Tailwind C S S":"Tailwind CSS = Tailwind C S S",
 "Framer Motion":"Framer Motion = as written", "C M S":"CMS = C M S", "S E O":"SEO = S E O", "Kondapalli":"Kondapalli = Kon-da-pal-li",
 "Bhavyasree":"Bhavyasree = Bhav-ya-sree", "LeadsSpire":"LeadsSpire = Leads Spire", "Nutira":"Nutira = Nu-ti-ra", "Crownara":"Crownara = Crown-ara",
 "Manila":"Manila = Ma-ni-la", "Swift Dzire":"Swift Dzire = Swift Dezire", "Tempo Traveller":"Tempo Traveller = as written"}

def parse(path):
    out, cur = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"): continue
        m = re.match(r"@@ (\d+)(?: \| (.*))?", line)
        if m: cur = int(m.group(1)); out[cur] = {"title": m.group(2), "lines": []}; continue
        if cur is not None: out[cur]["lines"].append(line)
    return out
scripts, caps = parse(ROOT/"src/scripts.txt"), parse(ROOT/"src/captions.txt")

def split_long(line):
    if len(line.split()) <= cv.MAX_WORDS: return [line]
    parts = re.split(r"(?<=[,.?!…])\s+", line)
    out, buf = [], ""
    for p in parts:
        if buf and len((buf+" "+p).split()) > cv.MAX_WORDS - 2: out.append(buf); buf = p
        else: buf = (buf+" "+p).strip()
    if buf: out.append(buf)
    res = []
    for o in out:
        w = o.split()
        while len(w) > cv.MAX_WORDS:  # hard split near the middle
            k = len(w)//2; res.append(" ".join(w[:k])); w = w[k:]
        res.append(" ".join(w))
    return res

def voice_for(raw):
    paras, cur = [], []
    for l in raw + [""]:
        if l.strip(): 
            for piece in re.split(r"(?<=[.?!])\s+(?=[A-Z])", l.strip()):
                cur += split_long(piece)
        elif cur: paras.append(cur); cur = []
    def sp(x):
        for a, b in SPELL: x = re.sub(a, b, x)
        return cv.fix_line(x)
    paras = [[y for x in p for y in split_long(sp(x))] for p in paras]
    return paras

def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def ssml(paras):
    body = []
    for p in paras:
        body.append(' <break time="0.4s" />\n'.join(esc(x) for x in p))
    return "<speak>\n" + '\n<break time="0.8s" />\n'.join(body) + "\n</speak>"

reels, issues = [], []
for i in range(87):
    c = caps[i]; k, sn = series_of(i)
    d = {r.split(":",1)[0].strip(): r.split(":",1)[1].strip() for r in c["lines"] if ":" in r}
    title = (scripts.get(i) or {}).get("title") or c["title"] or TITLES.get(i, f"Video {i:02d}")
    r = {"id": i, "num": f"{i:02d}", "title": title, "series": k, "seriesName": sn, "format": d["fmt"], "visual": d["vis"],
         "site": SITES.get(i, ""), "category": CATS.get(i, ""), "pending": i not in scripts, "draftCaption": d["hook"].startswith("DRAFT")}
    tags = d["tags"].split(); extra = [] if i in (73, 74) else ["#TeluguBusiness"]
    allt, seen = [], set()
    for t in tags + extra + BRAND_TAGS:
        if t.lower() not in seen: seen.add(t.lower()); allt.append(t)
    body = "\n".join(x.strip() for x in d["body"].split(" / "))
    r["hook"], r["keywords"], r["hashtags"] = d["hook"], [x.strip() for x in d["kw"].split(",")], allt
    r["caption"] = f'{d["hook"]}\n\n{body}\n\n{CTA[d["cta"]]}\n\nVee Create. We Build. You Grow.\n\n' + " ".join(allt)
    if i in scripts:
        paras = voice_for(scripts[i]["lines"]); flat = [x for p in paras for x in p]
        for x in flat:
            pr = cv.problems(x)
            if pr: issues.append((i, x, pr))
        words = sum(len(x.split()) for x in flat); secs = round(words/cv.WPS + 0.4*len(flat) + 0.4*len(paras))
        txt = " ".join(flat)
        r["voice"] = "\n\n".join("\n".join(p) for p in paras); r["ssml"] = ssml(paras); r["subs"] = [x for x in re.sub(r"\s*\n\s*", "\n", "\n".join(scripts[i]["lines"])).split("\n") if x.strip()]
        r["pron"] = [v for k2, v in PRON.items() if re.search(re.escape(k2), txt)]
        r["seconds"] = secs; r["words"] = words
    else:
        r["voice"] = r["ssml"] = ""; r["subs"] = []; r["pron"] = []; r["seconds"] = 0; r["words"] = 0
    reels.append(r)

# one mixed posting order for the main reels (00-63); website showcases (64-86) are a separate set
MAIN=[r for r in reels if r["id"]<64]; SHOW=[r for r in reels if r["id"]>=64]
for r in MAIN: r["set"]="main"
for r in SHOW: r["set"]="showcase"
queues={}
for r in MAIN:
    if r["id"]!=0: queues.setdefault(r["series"],[]).append(r)
total={k:len(v) for k,v in queues.items()}; taken={k:0 for k in queues}
order=[reels[0]]; prev=reels[0]
while any(queues.values()):
    cands=[k for k in queues if queues[k]]
    def score(k):
        nxt=queues[k][0]
        return (k==prev["series"], nxt["format"]==prev["format"], taken[k]/total[k])
    k=min(cands,key=score); order.append(queues[k].pop(0)); taken[k]+=1; prev=order[-1]
for pos,r in enumerate(order,1): r["order"]=pos
for pos,r in enumerate(SHOW,1): r["order"]=pos

data = {"generated": "2026-12-03", "phone": PHONE_W, "series": [{"key":k,"name":n,"first":a,"last":b} for k,n,a,b in SERIES], "reels": reels}
(ROOT/"data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
tpl = (ROOT/"src/template.html").read_text(encoding="utf-8")
(ROOT/"index.html").write_text(tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")).replace("__BRIEF__", json.dumps((ROOT/"src/brief.html").read_text(encoding="utf-8")).replace("</", "<\\/")), encoding="utf-8")

with open(ROOT/"captions.md", "w", encoding="utf-8") as f:
    f.write("# Vee Create reels: captions, hashtags, keywords\n\nCopy-ready. Reels marked DRAFT need the live site inspected before posting.\n")
    for r in reels:
        f.write(f"\n---\n\n## {r['num']} {r['title']}{' (DRAFT)' if r['draftCaption'] else ''}\n\n```\n{r['caption']}\n```\n\n**Keywords:** {', '.join(r['keywords'])}\n")
with open(ROOT/"elevenlabs-scripts.md", "w", encoding="utf-8") as f:
    f.write("# ElevenLabs text-to-speech scripts\n\nPaste only the `[VOICE_SCRIPT]` block into ElevenLabs (Eleven v3 or Multilingual v2, same Indian male voice for V every time). "
            "Settings: stability mid, similarity high, style low, speaker boost on. `[SSML]` is for models that support `<break>` tags. Durations are estimates, not generated audio.\n")
    for r in reels:
        if not r["voice"]: f.write(f"\n---\n\n## {r['num']} {r['title']}\n\nSCRIPT PENDING: inspect the website, then write the script.\n"); continue
        f.write(f"\n---\n\n## {r['num']} {r['title']}\n\n[VOICE_SCRIPT]\n```\n{r['voice']}\n```\n\n[SSML]\n```\n{r['ssml']}\n```\n\n[CAPTIONS]\n```\n" + "\n".join(r["subs"]) +
                f"\n```\n\n[PRONUNCIATION]\n" + "\n".join(f"- {p}" for p in (r["pron"] or ["none"])) +
                f"\n\n[DELIVERY]\nvoice: warm, friendly, young male (V) · pace: calm, about 2.4 words/sec · language: Telugu + English / Indian English · length: about {r['seconds']} seconds\n")
print("reels", len(reels), "scripted", sum(1 for r in reels if r["voice"]), "voice issues", len(issues))
for x in issues: print(x)
print("durations", min(r["seconds"] for r in reels if r["seconds"]), max(r["seconds"] for r in reels))
