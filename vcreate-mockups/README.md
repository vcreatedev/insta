# VCreate mockup library

Generated with chat-image (gpt-image-2.5, high quality), cleaned (glow halos removed, device screens punched out to transparent).

- `library/devices/`: `laptop-blank.png`, `tablet-blank.png`, `phone-blank.png` plus `screen-rects.json` (screen position in pixels). Put the real, approved screenshot **behind** the frame at that rectangle (see `demo/mockup-demo.html`).
- `library/icons/`: flat icons in Electric Blue on transparent: search, website, chat, location, checklist, growth (`-dark` has a white arrow for dark backgrounds, `-light` an ink arrow for light backgrounds).
- `raw/`: original unprocessed generations.
- `demo/`: a working laptop + phone mockup with clearly labelled **placeholder** screens. Replace the screens with real client screenshots (consent first).

Rules: no AI-drawn text, logos or prices; real work only; consent before showing client material.

## Ready-made mockups (`posts/`, 1080×1350, website palette, rendered at 2x)
01 website showcase (laptop + phone) · 02 result views · 03 search → website → WhatsApp diagram · 04 seven-step client journey · 05 six packages (timelines and best-for, no prices) · 06 what every package includes · 07 testimonial card · 08 offer/festival banner · 09 contact block with QR.
Edit the `.html` and re-render. Anything in `[square brackets]` is a placeholder and must be replaced with real, approved content (01 phone screen, 02, 07, 08). The laptop screen in 01 is VCreate's own site.

## Colour is free (no brand colour required)
Only the logo is fixed. Re-render any post in any colours:
`node vcreate-mockups/render.js vcreate-mockups/posts/05-packages.html out.png <bg> <card> <line> <accent>`
Examples are in `posts/themes/` (midnight/yellow, forest/green, plum/pink). The orange icon PNGs and the placeholder phone screen stay orange unless recoloured (recolour the PNGs or regenerate with the new hex).

## Premium style presets (current rule)
`node vcreate-mockups/render.js <post.html> <out.png> <preset>` with preset = `apple-dark`, `apple-light`, `netflix`, `google-light`. Samples in `posts/presets/`. Icons recolour from `library/icons-<preset>/`.

**No pricing anywhere:** no prices, fixed-price wording, quotes, discounts or payment splits on any image.
