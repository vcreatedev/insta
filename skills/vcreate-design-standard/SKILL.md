---
name: vcreate-design-standard
description: The professional design standard and grading scorecard for every VCreate poster, carousel, reel cover and social image. Use before designing any VCreate visual, and again to grade it (score out of 100, ship or redo). Covers the 1-second rule, hierarchy, type, colour discipline, layout, copy, attention patterns and the squint, thumbnail and grayscale tests. Use when the user says "make it professional", "will this stop the scroll", "grade this design", "review this poster" or asks for a design critique.
---

# VCreate design standard (senior UI/UX grade)

Work like a senior product designer shipping for top-tier brands. A post has about **one second** to earn attention, so it must be clear and crisp at a glance. No fixed fonts or colours are required, but everything must look curated and professional. Only the VCreate logo is fixed (proper image file, clear space, visible).

## The 1-second rule
In one second a stranger must be able to say: **what is this** (headline), **why should I care** (benefit or curiosity), **what next** (one call to action). If any answer needs a second look, the design fails.

## Standards
1. **One message, one focal point.** Three hierarchy levels at most: headline (hero), one supporting element, one CTA. Everything else is removed.
2. **Word budget.** Headline 6 words (8 max). Support line 12 words max. Carousel slide 20 words max. No paragraphs.
3. **Size.** Headline at least 110px on a 1080×1350 canvas (about 8% of height). No text under 28px except a tiny footer. It must still read in a 270px-wide feed thumbnail.
4. **Contrast.** Neutral headline text 7:1 or better. Accent-coloured hero text at 100px or larger needs 4.5:1 minimum, and all other text 4.5:1 minimum (check with `tools/design-check.py --pairs`; darken or brighten the accent until it passes, for example Netflix-style red `#FF4D55` on `#141414` is 5.7:1 but `#E50914` is only 3.8:1). Accent colour on one element only.
5. **Colour discipline (60-30-10).** About 60% neutral base, 30% surface or secondary, 10% accent. Use a curated preset (see vcreate-brand: Apple-style, Netflix-style, Google-style). Never random hues. Hierarchy must survive in grayscale.
6. **Type.** One family (two at most), two weights, tight tracking on big type (-0.03 to -0.045em), line height about 1.0 for headlines and 1.4 for body. Left-aligned. No decorative fonts.
7. **Layout.** 72px margins on a 1080 canvas, an 8px spacing scale, one left edge, at least 35% empty space, group related items by proximity and separate groups by clearly larger gaps. Consistent corner radius.
8. **Copy.** Benefit first, concrete and plain, speak to "you". Verbs on buttons. One CTA. Telugu or English as the audience needs. No prices anywhere (owner rule). No invented stats or claims.
9. **One hero visual.** V, a device mockup, a real photo or a UI moment, not several. Real work over stock. High resolution, never stretched.
10. **One effect.** A soft glow or gradient or blur, not all three. Depth comes from light and space, not decoration.
11. **Craft.** Optical alignment, equal edges, no orphan words, no text over faces, nothing touching the edge by accident, consistent logo position.
12. **Platform.** Mobile first. Reels: a strong first frame in 1.5 seconds, burned-in captions, keep clear of the top 250px and bottom 340px. Carousels: slide 1 is the hook, a clear swipe cue, numbered or progress cue, last slide has the CTA and logo.

## Attention patterns that hold a viewer (use one per piece)
- **Pattern interrupt:** a familiar UI in an unexpected state (for example a search bar with "No results").
- **Curiosity gap:** a headline that opens a question the visual answers.
- **Direct address:** "you" and "your", with a concrete situation.
- **Big number or before/after:** one strong contrast the eye compares instantly.
- **A human reaction:** a face or V with a clear emotion that matches the message.
- **Specific over generic:** "Customers searched for you" beats "Grow your business".

## The four tests (run before grading)
Run `python3 vcreate-mockups/tools/design-check.py sheet.png poster.png` and look at each row:
1. **Thumbnail test (270px wide):** is the headline and CTA still readable?
2. **Squint test (heavy blur):** do you see 3 or 4 clear blocks, with one obvious focal point?
3. **Grayscale test:** does the hierarchy hold without colour?
4. **One-second test:** look for one second, look away, and say what you remember. It should be the message and the CTA.

## Scorecard (100 points)
| Axis | Points |
|---|---|
| Instant clarity (the 1-second test) | 20 |
| Hierarchy and focal point | 15 |
| Typography and legibility | 15 |
| Contrast and colour discipline | 15 |
| Layout, spacing and alignment | 15 |
| Copy and CTA | 10 |
| Craft and polish | 5 |
| Logo and brand compliance | 5 |
**90 and above: ship. 80 to 89: fix the lowest axis and re-check. Below 80: redo the concept, don't polish.** Name the lowest axis and the fix for every grade. Grading your own work is biased, so confirm with a real audience test (post two versions and compare saves, shares, watch time and profile visits).

## Worked example (Dec 2026)
- **v2 "Still no website for your business?" (V + search card): 76/100, redo.** The headline is clear, but the poster has five competing elements (eyebrow, headline, sub line, glass card, CTA, V). The card text (21 to 26px) vanishes in the thumbnail, the headline leaves an orphan line, and there are large dead gaps. Clarity 14, hierarchy 10, type 12, contrast and colour 13, layout 10, copy 8, craft 4, logo 5.
- **v3 "Customers searched for you. / [your business name] / No results." (92/100, ship).** The squint test shows four clear blocks (headline, search, "No results.", CTA). Grayscale keeps the hierarchy. Accent blue is 7.0:1 on black. Pattern interrupt plus direct address. Clarity 19, hierarchy 14, type 14, contrast and colour 14, layout 13, copy 9, craft 4, logo 5. Lowest axis: layout (the bottom 126px is slightly empty).
Files: `vcreate-posters/poster-why-website-v2.png`, `vcreate-posters/poster-v3-no-results.png`.
