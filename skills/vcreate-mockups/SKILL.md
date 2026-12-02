---
name: vcreate-mockups
description: Create the supporting images for VCreate content (device mockups of client websites, result views, simple diagrams, icons and flat illustrations, step/checklist graphics, business scenes, testimonial and trust cards, package and offer cards, contact blocks) at the best quality, using HTML for anything with text or real screens and /chat-image (AI image generation) only for scenes, icons and blank-screen devices. Use whenever a VCreate post, carousel, reel or poster needs an extra image besides V, or when the user says "mockup", "device frame", "need an image for this post", "business scene" or "/vcreate-mockups".
---

# /vcreate-mockups: VCreate supporting images

> **No pricing anywhere:** no prices, "fixed price", quotes, discounts or payment splits on any image.

One visual per post: **V (v-character) or a needed image, never both.** This skill makes the "needed image". Load **vcreate-brand** for colours, fonts, logo and prices, and **chat-image** for the generation tool. Posters themselves are laid out with **vcreate-poster**.

Grade every finished image with **vcreate-design-standard** (ship at 90+).

## Golden rules
1. **Text, logos, prices and real screens are never AI-generated.** Build them in HTML or Figma (Space Grotesk and Inter, the official logo files, exact prices from `vcreate-brand/references/brand-book.md`). AI makes only scenes, icons, illustrations and blank-screen devices.
2. **Real work only.** No prices anywhere (owner rule), no invented clients, results, reviews or stats. Use the client's real, approved material or a clear `[placeholder]`.
3. **Consent first.** Get permission before showing a client name, review, photo, message or screenshot. Note the approval in the file name or a `README` beside the output.
4. **One image, one idea,** understood in one second without the caption.
5. **Premium style presets, never random colour:** follow the style presets in vcreate-brand (Apple-style dark or light, Netflix-style, Google-style light): a curated palette, one accent, huge type, lots of space, one hero visual. Copy their marketing approach, never their logos or brand marks. Only the VCreate logo is fixed. Render any mockup in a preset with `node vcreate-mockups/render.js <post.html> <out.png> <preset>` (icons recolour automatically via `library/icons-<preset>/`). No pale ghost icons.

## Which method for which image
| Image | Method | Quality notes |
|---|---|---|
| Device mockup (laptop, phone, tablet) | **Hybrid:** generate or build a blank-screen device, then place the real screenshot in HTML | Real screenshot at 2x, rounded to the device screen, never stretched |
| Result views (Google Business listing, WhatsApp order button, order form) | **HTML/CSS recreation of a real approved example, or the real screenshot** | Never fabricate a listing or a number |
| Simple diagrams (search → website → WhatsApp/order) | **HTML/SVG** | Large nodes, 3 to 5 steps, one accent |
| Icons / flat illustrations | **chat-image**, flat style, transparent background | One concept per image, bold shapes, strong colour; or draw simple icons as SVG |
| Checklists / step graphics (enquiry, plan, design, build, launch) | **HTML/SVG** | Numbered, one line per step, progress cue |
| Business scenes (restaurant, salon, clinic, shop, gym) | Real client photo or licensed image first; else **chat-image** scene with **no text or signage** | Mark generated scenes as illustrative, never as the client's real place |
| Product / menu shots | **Client supplies**; we only crop, colour-correct and frame | Never generate a client's product or menu |
| Testimonial cards | **HTML** with real, consented name, text and photo | Quote exactly as given |
| Team / behind-the-scenes | Real photos or screen recordings | |
| Package / service cards | **HTML** with the package name, timeline and what is included. **No prices.** | Copy timelines and inclusions exactly |
| Offer / festival banners | **HTML**, one CTA | No claims beyond the brand book |
| Contact blocks | **HTML**: QR code, WhatsApp +91 63636 04062, vcreateofficial.com | Test the QR code scans |

## Workflow
1. **Brief:** post topic, pillar, format (1080×1350 post, 1080×1920 story/reel cover, 1080×1080), which image type from the table, and what real material exists (screenshots, photos, approvals). Ask only for what's missing.
2. **Plan the image** in one line: the idea, the method, the colour, the safe area for text.
3. **Build or generate** (see below).
4. **Composite** in HTML at 1080 wide with `deviceScaleFactor: 2` for crisp export, add the official logo (white on dark, black on light) in a corner.
5. **QA checklist** (all must pass): text spelt exactly; no AI-drawn text or logo; screens are real; sharp at 100% zoom; readable at phone size; contrast OK; proper logo with clear space; consent noted; one dominant colour.
6. **Deliver:** PNG paths (and the HTML source). Output goes in `./vcreate-mockups/<post-name>/` with `source.html`, `final.png`, and the raw generations in `raw/`. Don't post anywhere unless asked.

## Using /chat-image for the best quality
Use the connected image tool (`generate_image` / `edit_image`; load it with ToolSearch "chat-image", "vcreate-image" or "gpt image" if it is deferred). If no such tool is connected, say so in one line and use HTML/SVG or ask the user for the real image. Never invent an image URL.
- **Settings:** `quality: high`, the larger model option for final art, size `1024x1536` (portrait), `1536x1024` (landscape) or `1024x1024`; `background: transparent` for cut-outs (icons, devices).
- **Always generate 2 or 3 variations, pick the best,** and regenerate once with a fixed prompt if a check fails. Use `edit_image` to fix a small flaw while keeping the rest identical.
- **Prompt skeleton:** subject and composition, style (clean, modern, soft studio light, high detail, sharp focus), palette hexes, camera/angle, background, then the negatives: "no text, no letters, no logos, no watermark, no brand marks, blank screen". Leave clear empty space where the HTML will add text.
- **Blank-screen device prompt:** "Photoreal [laptop/phone/tablet], front-on, perfectly flat blank white screen with sharp rectangular edges, soft studio lighting, subtle shadow, plain light-grey background, no text, no logos, no reflections on the screen." Then place the real screenshot over the screen area in HTML (measure the screen corners; use CSS `clip-path` or a perspective transform if angled). Prefer front-on or a gentle angle, as that keeps the screenshot sharp and easy to fit.
- **Flat icon/illustration prompt:** "Flat vector style [concept] icon, bold simple shapes, single strong colour [hex, default #FF6A3D] on transparent background, centred, thick clean edges, no text, no gradients that look faded."
- **Business scene prompt:** "Photoreal [restaurant/salon/clinic/shop/gym] interior, warm natural light, shallow depth of field, empty area on the left for text, no people's faces in focus, no signage, no text or logos." Treat as illustrative.
- V is never generated here. If V is needed, use the official v-character files.

## Production plan (build order)
1. **Foundations:** a shared HTML base (1080×1350, fonts, tokens, logo), plus a reusable device-frame set (laptop, phone, tablet) with a screenshot slot.
2. **Highest value first:** device mockups for website showcases and before/after pairs.
3. **Education set:** the search → website → WhatsApp diagram, the 5-step client journey graphic, 6 to 8 flat icons.
4. **Trust and conversion set:** testimonial card, package cards (timelines and inclusions, no prices), offer/festival banner, contact block with QR.
5. **Scene library:** a few illustrative business scenes per industry, with the leftover space for text.
6. **Review each batch** against the QA checklist before it goes into a carousel; keep approved assets in `vcreate-mockups/library/` with their consent notes.
