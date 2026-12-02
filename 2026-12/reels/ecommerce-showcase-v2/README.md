# VCreate e-commerce showcase reel, v2 (motion graphics)

1080×1920, 30 fps, 25.0 s, ElevenLabs voice (sped up 8%), music and sound effects. Final: `vcreate-ecommerce-showcase-v2.mp4`. Cover: `cover.png` (₹15,000).

What's new vs v1 (`../ecommerce-showcase`): dark animated background (drifting Electric-Blue glows, dot grid, moving perspective floor grid, particles, vignette);
devices on a 3D tilt that changes direction on every site with a light-sweep flash; kinetic word-by-word headlines; ₹15,000 slot-machine roll with a burst;
self-drawing check marks; a "10 to 15 days" ring; karaoke captions of every spoken line; pulsing WhatsApp end card with glint and rings.

Same six live client stores (recorded with `record.js`), same timing (`timing.json`, from `sync_voice.py`).

Rebuild: `python3 make_audio.py && node render.js <recRoot> <framesDir> 25 3 && ./mix.sh assets/voice/voice-fast.mp3 <framesDir> vcreate-ecommerce-showcase-v2.mp4`
(re-record the sites first with `./record_all.sh <recRoot>` if the frames are gone).
