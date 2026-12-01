# VCreate swing reel ("Your shop is open")

1080×1920, 30 fps, 21 s, audio at -14 LUFS. Final file: `vcreate-swing-reel.mp4`. Cover: `cover.png`.

## Reference pattern (what we copied: structure only)

| Time | Reference | VCreate version |
|---|---|---|
| 0–5 s | A pendulum ball on a string swings across the frame once a second. Each swing wipes in a new two-line bold headline, and a tick sounds at each turn | Blue ball. Lines: YOUR SHOP IS OPEN → NO WEBSITE. NO **TRUST.** → ONLY ON INSTAGRAM? → OR ONLY ON WHATSAPP? → WE FIX **THAT.** |
| 5–6 s | A dark panel chases the ball in from the right (whoosh, thud) | Same |
| 6–8 s | The ball becomes a lamp. Its light cone sweeps and reveals the headline, then floods the screen with a "hit" | WE BUILD WEBSITES *that grow.* |
| 9.4–16.5 s | "how it *works*": a 3-step timeline. The ball travels down it while chips type themselves (key clicks), each step ends with a chime, and a progress bar runs to "done" | Tell us *your idea* (✓ discovery call booked) · We design *your site* · Go live *on time* (yourbusiness.com → ✓ live) |
| 16.5–21 s | Blur-out, the wordmark wipes in, the ball drops (squash and bounce), then the CTA pill and a small caption | Logo image, tagline, the ball lands above the logo, DM us *"WEBSITE"*, vcreateofficial.com, V pointing at the viewer |

Typography: Space Grotesk 600 for the bold headlines, Inter italic in Electric Blue `#3867FF` for the accent words, JetBrains Mono for labels and chips.

## Rebuild

```bash
node snap.js /tmp/snaps 0 6.5 13 20                      # spot-check frames
node render.js /tmp/frames 21 30 4                       # render 630 frames
python3 make_audio.py                                    # synthesised SFX + music bed -> audio.wav
ffmpeg -framerate 30 -i /tmp/frames/%04d.jpg -i audio.wav \
  -af "acompressor=threshold=-20dB:ratio=3:attack=4:release=90:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=9" \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest vcreate-swing-reel.mp4
```
All copy lives at the top of the script in `index.html` (`BEATS`, the act-2 text, `C1`/`C2`). All timing lives in `TL`, and `make_audio.py` uses the same times.

## Caption

Shop open undi, kani website undha? 👀
Instagram, WhatsApp only unte customers ki trust raadu. We build websites that help your business grow: idea → design → live, no surprises.

DM us "WEBSITE" to get started 💬
🌐 vcreateofficial.com

#vcreate #websitedesign #smallbusiness #businesswebsite #webdesign #hyderabad #andhrapradesh #telangana #digitalgrowth #onlinebusiness

First comment: Packages start at ₹5,000 (Landing Page). DM "WEBSITE" and we'll suggest the right one.
