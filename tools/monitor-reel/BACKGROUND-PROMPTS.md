# Monitor reel backgrounds: prompts

Generated with GPT Image (`gpt-image-2.5-sunburst`, 1024x1536, quality high).
The screen is solid chroma green so `composite.py` can find it, map the website onto it
and recolour the baked green light spill with the website's live colour.

## C: straight-on, 16:9 desktop (`bg-monitor-C-straight-16x9.png`)

> Ultra-photorealistic vertical 9:16 photograph of a premium desk setup at night, full-frame camera, 50mm lens, f/2.8, straight-on at eye level with the screen. Hero subject: a large 34-inch slightly curved desktop monitor with standard 16:9 proportions (a tall screen, like a normal desktop display, NOT ultrawide), thin dark-graphite aluminium bezel with visible panel thickness and a gentle curve so it looks three-dimensional. The monitor fills about 92% of the frame width, centred in the upper-middle of the image, on a sleek matte black metal stand. The SCREEN is a perfectly flat, evenly lit, solid pure chroma green (#00FF00) with crisp straight edges: no reflections, no gradient, no UI, no text, no glare, so it can be keyed and replaced. Soft screen light spills onto the desk and wall. Below: a dark walnut desk with a charcoal felt desk mat, a minimal low-profile black keyboard, a black wireless mouse, a small matte black speaker on the right, a small potted plant and a warm glowing table lamp on the far left. Background: dark textured concrete wall, soft volumetric haze, faint warm bokeh lights on shelves behind, deep shadows. Realistic materials: brushed metal, wood grain, felt texture, micro-imperfections. Cinematic colour grade, deep blacks, high dynamic range, sharp focus on the monitor. Leave the top 18% of the frame as dark empty wall for a caption and the bottom 15% as dark foreground. No logos, no brand names, no text, no people.

## D: three-quarter angle, 16:9 desktop, strongest 3D (`bg-monitor-D-angled-16x9.png`)

> Ultra-photorealistic vertical 9:16 cinematic photograph of a large 32-inch desktop monitor with standard 16:9 proportions (a tall screen like a normal desktop display, NOT ultrawide) on a desk at night, seen from a three-quarter angle about 20 degrees to the left of centre and slightly above, giving strong 3D depth: the right side of the screen is closer to the camera and a little taller, the left side recedes; the thin graphite bezel, the panel thickness on the right edge and a glimpse of the back housing are visible. The monitor fills about 88% of the frame width in the upper-middle of the image, on a matte black stand. The SCREEN is a perfectly flat, evenly lit, solid pure chroma green (#00FF00) with crisp straight edges: no reflections, no UI, no text, no glare, for compositing. Its light spills softly onto the desk and wall. Desk: dark oak with a black felt desk mat, a slim black keyboard and a black mouse angled with the scene, a small black speaker, a ceramic mug, a small succulent. Background: dark charcoal wall, soft volumetric haze, a warm practical lamp glow far left, deep moody shadows. Realistic materials and imperfections, shallow depth of field on the foreground, cinematic grade, deep blacks. Leave dark empty space at the top 18% and bottom 15% of the frame. No logos, no brand names, no text, no people.

## Variations
- Swap the room: "minimal white studio desk, daylight" or "neon cyberpunk room".
- Other angle: "three-quarter angle about 20 degrees to the right of centre".
- Keep these lines every time: solid chroma green screen, crisp straight edges, no reflections/UI/text, no logos, empty space top and bottom.
- Record the site at the screen's shape: C about 1440x700, D 1440x810 (`record.js` viewport).
