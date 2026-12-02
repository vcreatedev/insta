---
name: vcreate-brand
description: VCreate's brand book (vcreate® digital studio) — identity, voice, colours, typography, logo, services, packages, what's included, Instagram strategy, messaging, client journey and roadmap. Use whenever creating anything for or about VCreate (Instagram posts and captions, website copy, proposals, quotations, decks, documents, emails, ads, videos/films, designs, UI), whenever the user asks a question about VCreate's brand or offer ("what's our bio?", "what colours do we use?"), or when making a film with lemo-opuscar for VCreate (apply this brand on top of the chosen style).
---

# VCreate brand

> **NO PRICING, ANYWHERE (owner rule, Dec 2026).** Never put prices, "fixed price", "starting price", quotes, discounts or payment splits (50/30/20) in any post, poster, carousel, reel, mockup, caption, website copy, deck or reply. Talk about value, timelines and what is included instead, and send price questions to DM or WhatsApp without quoting a figure. If the user explicitly asks for a quotation or proposal that contains prices, confirm once before including them. The brand book file still contains prices as internal reference; don't copy them into content.


Source: the **VCreate Brand Book v1.0** (Nov 2026), https://claude.ai/artifact/C8mqzFCv47mhPL2XkKD6jy

- Full brand book content (every section, every figure): `references/brand-book.md`. Read it for questions about the brand, and before writing offers, prices, quotations, roadmap or audience content. Never put prices or quote numbers in content (see the no-pricing rule above), and never make up new figures.
- Logos: `assets/logo-black.png` (for light backgrounds), `assets/logo-white.png` (for dark backgrounds), `assets/monogram-v.png` (the v icon for favicons, avatars and small spaces).
- Ready CSS tokens and components (the deck's own stylesheet): `assets/brand-tokens.css`.

## Creating content: the essentials

**Name.** Write "VCreate" in text. The logo is the lowercase wordmark "vcreate®"; never retype it as text, always use the image files.
**Tagline.** *Digital Experiences. Built for Growth.*
**Core line.** We don't just build websites. We build digital experiences that help businesses grow.
**Contact.** vcreateofficial.com · Instagram @vcreatewebsites · hellovcreate@gmail.com · +91 63636 04062 (WhatsApp)

### Voice
Clear, confident, modern, helpful. Personality traits: modern, professional, creative, approachable, ambitious, trustworthy, technology-driven.
- Professional without sounding corporate.
- Creative without being complicated.
- Affordable without looking cheap.
- Confident without making unrealistic promises.

Speak to small and medium businesses in plain language and focus on the business result (credibility, customers, selling online). Telugu and English are both on-brand for the home market (Andhra Pradesh and Telangana). Use one clear call to action per piece.

### Colour: a minimal palette with one accent
| Name | Hex | Use |
|---|---|---|
| Deep Black | `#111111` | backgrounds, headings |
| Pure White | `#FFFFFF` | contrast |
| Soft Grey | `#F3F4F6` | surfaces |
| Charcoal | `#292929` | body text |
| Electric Blue | `#3867FF` | accent only |

Use blue sparingly: one highlight, link or call to action per layout. Supporting tones from the deck: paper `#FAFAF8`, soft blue `#8EA6FF` (the accent on dark backgrounds), muted text `#62666D` / `#A3A8B0` on dark, lines `#E3E5E9`.

**Before designing any visual, follow the `vcreate-design-standard` skill (the 1-second rule, hierarchy, type, contrast, and the 100-point grading scorecard).**

### Social posts, reels, posters and mockups: premium style, not random colour
Updated Dec 2026 (owner decision). No fixed brand colour is required, but colours must **never look random**. Copy the *marketing approach* of premium brands (Apple, Netflix, Google): a curated palette, one disciplined accent, huge type, lots of space and one hero visual. Do not copy their logos, product shots, slogans or brand marks, and don't pass the piece off as theirs.
**The fixed rule is the logo:** image files only (`logo-black.png`, `logo-white.png`, `monogram-v.png`), white on dark and black on light, clear space at least the height of the "v", never retyped, stretched, rotated, outlined or recoloured.

**Choose one style preset per post (or per campaign), then stick to it:**
| Preset | Palette (hex) | How to use it |
|---|---|---|
| **Apple-style, dark** | bg `#000000`, card `#1D1D1F`, text `#F5F5F7`, muted `#86868B`, accent `#2997FF` | Product-launch feel: one huge headline, one hero visual, lots of black space, accent only for one word or link |
| **Apple-style, light** | bg `#F5F5F7`, card `#FFFFFF`, text `#1D1D1F`, muted `#6E6E73`, accent `#0071E3` | Clean, calm, trust and education posts; tight sans headlines, soft shadows |
| **Netflix-style** | bg `#141414`, card `#1F1F1F`, text `#FFFFFF`, muted `#B3B3B3`, accent `#E50914` | Cinematic: big title cards, strong imagery, red only for the key word, CTA or number; teasers and "coming soon" |
| **Google-style, light** | bg `#FFFFFF`, card `#F8F9FA`, text `#202124`, muted `#5F6368`, accent `#1A73E8` | Friendly and simple: white space, clear steps, helpful tone, how-to carousels. Playful multi-colour (blue `#4285F4`, red `#EA4335`, yellow `#FBBC04`, green `#34A853`) only in small shapes or icons, never as big random blocks |
Presets can be extended by the owner. A client post may use the client's colours. Never mix presets in one piece.

**The premium marketing approach (what makes them work):**
1. **Restraint:** one neutral base plus one accent (or a strict small set). The accent marks the single most important word, number or button.
2. **Huge, tight, confident type** with short sentences. One idea per post or slide.
3. **One hero visual** (device, screen, V, a real photo), given lots of empty space. No clutter.
4. **Depth by light, not by more colour:** a soft glow or gradient behind the hero, subtle cards, thin borders.
5. **A consistent system:** same grid, margins, logo position, type and end card across every post, so the feed looks like one product.
6. **Benefit-first, plain copy** and one clear call to action.
7. **Cinematic motion for reels:** a strong first frame, slow push-ins, clean cuts and a logo end card.

Rendering: `vcreate-mockups/render.js <post.html> <out.png> <preset>` re-renders any mockup in a preset (`apple-dark`, `apple-light`, `netflix`, `google-light`). Check contrast and legibility on a phone, and keep the logo clearly visible on the chosen background.

What attracts (test, don't assume): compare saves, shares, watch time and profile visits over a few weeks per preset and keep the winners.

**One visual per post: V or a needed image, never both.** Use the **v-character** skill for feeling-led posts (hooks, pain points, tips, wins, thank-yous, CTAs). Use a relevant needed image (client website screenshot, mockup, before/after, photo) for proof-led posts such as website showcases and process. Carousel structure: a strong cover, numbered inner slides with one visual each, and a last slide with the logo, tagline, one call to action and vcreateofficial.com.

### VCreate website palette (reference only; posts use the style presets above)
Updated Dec 2026. These are the colours of the live site vcreateofficial.com. They are a reference for the website itself and an optional starting point, but **no brand colour is required for posts, reels, posters or mockups**: use one of the style presets above.
| Name | Hex | Use |
|---|---|---|
| Ink | `#0A0A0A` | page background (cards `#0F0F0F` with a thin dark border) |
| Cream | `#F3F1EB` | headlines and main text on dark |
| Orange | `#FF6A3D` | the accent: one highlighted word (with an underline), buttons, eyebrow labels, key numbers |
| Muted | `#61615F` / `#9A9A95` | body and small text |
| WhatsApp green | `#25D366` | the WhatsApp button only |
Style cues from the site: big, tight, heavy grotesk headlines with one orange word; small uppercase monospace-style eyebrow labels with wide letter spacing; a green "booking" dot; pill buttons (orange filled, and dark outline); dark rounded cards; floating browser-window mockups of client sites; stat cards (price, days, live sites, reply time).
Electric Blue `#3867FF` (brand book v1.0) and the orange above are both optional. Documents, decks and proposals may still use the brand-book palette.
Site facts that may be reused (they are on the live site): average delivery 7 days, a full year of support, 19 live websites, 2 hrs average reply on WhatsApp, based in Hyderabad and serving India, the UK and the Philippines. Never quote prices. Keep the numbers in sync with the site and don't change them.

### Typography
- **Space Grotesk** for display and headings (600 weight, tight tracking of -0.02em).
- **Inter** for body text and interfaces.
- **Archivo Black** for the logo only, never for text.

All are free on Google Fonts.

### Logo
- Keep clear space around it at least the height of the "v".
- Black on light backgrounds, white on dark. The blue ® is an accent only.
- Use the v monogram for favicons and small spaces.
- Don't retype, stretch, rotate, outline or recolour it.

### Design principles
Premium, minimal, technology-led: minimal layouts, strong typography, consistent spacing, high-quality imagery, clear visual hierarchy, subtle animations, mobile-first always, and no decoration for its own sake. Apply the same identity everywhere: website, Instagram, proposals, presentations, documents and campaigns.

## By format

- **Instagram (@vcreatewebsites):** follow the "Social posts, reels and posters" rules above (flexible colour, fixed logo and fonts, V or a needed image), and use the five content pillars (Website showcases, Education, Creative, Trust and credibility, Conversion) in `references/brand-book.md` §15. The bio and introductions are in §16.
- **Proposals:** use the packages (§8, without prices), what's included (§9) and the client journey (§17). No prices or payment splits unless the user explicitly asks for a quotation and confirms.
- **Website copy:** hero line "Digital Experiences That Move Your Business Forward.", plus services (§7) and the client journey (§17).
- **Films with lemo-opuscar:** keep the chosen style's technique, but keep the chosen style's colours (no brand colour is required, per the social rules above), Space Grotesk and Inter for any on-screen type, and an end card with the logo image (`logo-white.png` on dark) plus the tagline and vcreateofficial.com.
- **Decks and documents:** follow `assets/brand-tokens.css` (eyebrow labels in blue small caps, 72px Space Grotesk headings, white cards with 20px radius, a short blue rule).

If something isn't covered in the brand book (a new service, a client name), ask the user or leave a clear `[placeholder]`. Never invent it.
