# Reels batch 01 (5 reels from the ElevenLabs audio)

All reels are 1080×1920, 30 fps, H.264 + AAC, mixed to about −14 LUFS for Instagram.

**Update (7 Dec):** reels 34, 21 and 00 were re-rendered in the VCreate dark theme (Deep Black `#111111`, Charcoal lines, Electric Blue accent; no white panels) and sped up 1.2× (voice via pitch-preserving `atempo`, all animation and captions retimed). Build with `REEL_SPEED=1.2 python3 r34.py` (and r21, r00). Reels 01 and 24 were already posted and are unchanged.

| Audio file | Planner reel | Video | Look and story |
|---|---|---|---|
| 1.mp3 | 00 · Complete E-commerce ₹15,000 | `reel-00-ecommerce-15000.mp4` | Dark commercial with kinetic type. Templates get stamped and fall away, a custom store draws itself, the ₹15,000 price counts up, a CMS admin edits the live banner, feature tiles tick on each word, then a 10–15 day bar and "LIVE". |
| 2.mp3 | 01 · Instagram Okkate Saripothunda? | `reel-01-instagram-okkate.mp4` | Light chat drama on one phone. The customer likes a post and DMs "Price entha?", the clock runs with no reply, and they buy from another page. The same phone then turns into a product page with price, stock and delivery, and the reel ends on "Marketing + Orders" cards. |
| 3.mp3 | 34 · Real estate website | `reel-34-real-estate.mp4` | Architect's line drawings on paper. A building draws itself, then five property details, then 8 messy files snap into one property page. A line-drawn family watches it, a site visit gets booked, and V presents to the sales team. |
| 4.mp3 | 24 · Customers are comparing | `reel-24-customers-compare.mp4` | White editorial search story. A query is typed and 4 results appear; one with a website expands (services, work, reviews) while the rest show only a number. A balance scale tips, a grid shows many customers comparing, and offline quality mirrors online. |
| 5.mp3 | 21 · Business automation | `reel-21-business-automation.mp4` | Dark data theme. Five people edit one sheet at once, file copies multiply, and three questions stack up into a tangle. Everything resolves into a central dashboard, then a process → problem → solution flow, and V holds the number on his board. |

Each reel has its own caption style: pop, chat pill, underline, marker or terminal.

## Notes
- Captions follow the words actually spoken. The audio for 5.mp3 (Reel 21) differs from the planner script, so its captions follow the recording, and so does its Instagram caption.
- 2.mp3 (Reel 01) doesn't have the spoken "Budget lo website…" closing line (it was recorded before that change). Its end card still shows the number.
- Website screens are labelled as samples ("Sample results", "Sample layout", "sample" dashboard). None of these five reels is a client showcase, so they use no real client screens.
- Music is original (generated in `source/_build/synth.py`), so there's no licence or Content ID risk. Sound effects are from the Pixabay licence (free for commercial use).
- Prices and timelines (₹15,000, 10–15 days) come from the brand book.

## Editing
`source/<reel>/` is a HyperFrames project. To preview or edit it:

```bash
cd source/reel-00-ecommerce-15000
npx hyperframes preview
```

To render it again:

```bash
npx hyperframes render -o reel.mp4 -q delivery
```
