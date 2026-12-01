# VCreate Tenglish swing reel (v2)

1080×1920, 30 fps, 26 s, -14 LUFS. Final file: `vcreate-tenglish-reel.mp4`. Cover: `cover.png`.
v2 of `../website-swing-reel/`: the same reference pattern, now in Tenglish, with V reacting on every beat and a new offer beat.

## Script (beats, on-screen text, V, motion, sound)

| Time | On-screen text | V | Motion | Sound |
|---|---|---|---|---|
| 0–1 | MEE SHOP / OPEN. | v-happy | Pendulum ball swinging; hook visible from frame 0 | swish |
| 1–2 | WEBSITE / **EKKADA?** | v-surprised (pop and tilt on the cut) | The ball's swing wipes the new line in | tick, pop |
| 2–3 | INSTAGRAM / MATRAME? | v-confused | wipe, opposite direction | tick, pop |
| 3–4 | CUSTOMERS KI / TRUST RAADU. | v-worried | wipe | tick, pop |
| 4–5 | MANAM FIX / **CHEDDAM.** | v-smirk | wipe | tick, pop |
| 5–6 | (none) | covered by the dark | A dark panel chases the ball; the string retracts into the ball | whoosh, thud |
| 6–8 | MEE BUSINESS NI / GROW CHESE / *website.* | (none) | The ball becomes a lamp; its light cone sweeps to reveal the text, then floods the screen | rising hum, boom |
| 8.3–9.8 | (same) | v-excited, popping up from below | spring pop, bob | pop, boing |
| 9.8–16.9 | ela *chestam?* · 01 Idea *cheppandi* (✓ discovery call booked) · 02 Design *chuddam* ("Mee brand lo design. Mee review tho final.") · 03 Website *live!* (yourbusiness.com → ✓ live) | (none) | The ball rides down a timeline; chips type themselves; done steps grey out; a progress bar fills | key clicks, chimes, progress ticks |
| 17–20.9 | price *entha?* · PACKAGE Business Website **₹7,000** · 5–7 days · 5–8 pages · Free for 1 year: hosting + maintenance | v-pose-presenting, sliding in from the left | The card slides in, the ball arcs over and lands on it (squash, bounce, the card dips), the price counts up | whooshes, thud, counter ticks, chime |
| 21.2–26 | vcreate logo · Digital Experiences. Built for Growth. · DM cheyyandi *"WEBSITE"* · vcreateofficial.com | v-pose-pointing-you | The logo wipes in, the ball drops onto it (squash and bounce, ground shadow), the CTA pill pops, V slides up | thud, pop, sparkle |

All facts come from the brand book: Business Website ₹7,000, 5 to 7 days, 5 to 8 pages (§8); 1 year of hosting and maintenance included free (§9); the steps are from the client journey (§17). The only accent colour is Electric Blue. All text sits inside the 168–1330 px safe zone, and V's face is never under text.

## Caption

Mee shop open undi… kani website ekkada? 👀
Instagram matrame unte customers ki trust raadu. Mee business ni grow chese website, manam build cheddam.

✅ Business Website: ₹7,000
⏱️ 5–7 days · 5–8 pages
🎁 1 year hosting + maintenance free

DM cheyyandi "WEBSITE" 💬
🌐 vcreateofficial.com

#vcreate #websitedesign #smallbusiness #businesswebsite #webdesign #hyderabad #vijayawada #andhrapradesh #telangana #telugubusiness #digitalgrowth

**First comment:** Only extra is your domain (about ₹600 a year), and we handle the setup. Payment: 50% at kickoff, 30% after preview, 20% at launch.

**Cover text:** MEE SHOP OPEN. WEBSITE EKKADA? (`cover.png`, with V surprised)

## Rebuild

```bash
node snap.js /tmp/snaps 0 8.6 18.3 23.5       # spot-check frames
node render.js /tmp/frames 26 30 4            # 780 frames
python3 make_audio.py                         # SFX + music bed -> audio.wav
ffmpeg -framerate 30 -i /tmp/frames/%04d.jpg -i audio.wav \
  -af "acompressor=threshold=-20dB:ratio=3:attack=4:release=90:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=9" \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest vcreate-tenglish-reel.mp4
```
Copy (`BEATS`, `V_A`, `C1`, `C2`, `PRICE`) and timing (`TL`) are at the top of the script in `index.html`. `make_audio.py` uses the same times.
