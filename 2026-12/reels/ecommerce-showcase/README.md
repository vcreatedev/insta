# VCreate e-commerce showcase reel

1080×1920, 30 fps, 25.0 s, with your ElevenLabs voice (sped up 8% to fit 25 s, same pitch), music and sound effects.
Final file: `vcreate-ecommerce-showcase.mp4`. Cover: `cover.png` (the ₹15,000 moment).

## What plays
Real scroll-through recordings of six live client stores, desktop in a browser window plus the phone view, about 3.7 s each:
mayurigoldcovering.in → noonioils.com → mireajewels.in → nutirafoods.com → aarvipremiumsarees.com → vsnvastraa.com.
Cards and V change on each spoken line: Budget lo e-commerce? Completely custom design → ₹15,000 count-up, full store with online payments →
Custom CMS admin, change every corner yourself → ✓ Online payments · SEO · Mobile friendly · Free deployment · 1 year service + maintenance →
Go live in 10 to 15 days → end card: WhatsApp +91 63636 04062, "Budget lo website kosam chustunnara?", domain about ₹600 a year, vcreateofficial.com, V pointing at you.

## Rebuild (or re-sync to a new voice)
```bash
./record_all.sh /tmp/rec                         # re-record the six sites (sites.txt), desktop + mobile
ffmpeg -i assets/voice/voice.mp3 -af atempo=1.08 assets/voice/voice-fast.mp3
python3 sync_voice.py assets/voice/voice-fast.mp3 timing.json   # finds the 6 lines, writes timing.json
python3 make_audio.py                            # music + effects on the same timing -> bed.wav
node render.js /tmp/rec /tmp/frames 25.0 3       # frames
./mix.sh assets/voice/voice-fast.mp3 /tmp/frames vcreate-ecommerce-showcase.mp4
```
`record.js` records one site (`node record.js <url> <outDir> desktop|mobile`). `sync_voice.py` expects the 6-line script in `2026-12/voice/ecommerce-promo-voice.txt`; if the script changes, update `WORDS` (words per line).
