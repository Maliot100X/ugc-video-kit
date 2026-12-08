# LESSONS — UGC clothing videos (H3 method + Imagine)

## welcome_v1 (2026-12-07) — 20 s welcome sample, persona = Option A brunette

### Worked
- Full H3 build before generating: global locks (identity/outfit/room), three layers, ten-element gesture chains, beat grid, physical selfie camera as START>PATH>TRIGGER>END>FRAMING with "TRIGGER: none permitted", exit/entry hooks, self-check (samples/welcome_v1/prompts.md).
- Image-to-video from persona/ref.jpg keeps the face identical from frame 1 (first frame = ref exactly).
- Segment 2 started from the ffmpeg-extracted LAST FRAME of segment 1: the junction is seamless (same pose, hand on chest, framing). Always chain segments this way.
- Imagine generates the spoken lines itself with audio: Whisper confirmed every scripted line word for word in both segments. Exact line text + timestamps in the prompt works.
- Writing "her RIGHT arm holds the phone and never gestures; all gestures use her LEFT hand" kept the selfie arm stable and gestures on one hand.
- QC stack: 2 fps contact sheets + dense strips + face/mouth crops + side-by-side with ref + scene detection for cuts + Whisper transcript + silencedetect.

### Failed / flaws
- Segment 2 take 1: Imagine burned in SUBTITLE TEXT of the spoken lines. Likely trigger: the library dialogue tags <d>[English] ...</d> plus writing the lines. Fix that worked in take 2: removed the <d> tags and added "ABSOLUTELY NO TEXT OF ANY KIND IN THE IMAGE: no subtitles, no captions... The spoken words exist only as audio."
- Segment 2 take 1 end gesture became a peace sign. Fix: "never a peace sign, never a raised index finger".
- Segment 1: hair-tuck path crossed the front of the face and covered one eye ~0.3 s. Next time write the path explicitly: "hand goes around the outside of the hair on the screen-right side, never in front of the face".
- Segment 2: "fabric pinch" became holding the drawstring; eyes lowered for ~2 s; planned lean-in barely visible. Next time: "pinches the hoodie fabric at the chest, keeps eyes on the lens".
- ~2.1 s silent pause at the segment join (seg1 speech ends 8.19 s, seg2 starts ~10.33 s). Next time put speech closer to the segment end/start, or trim the silent tail in post if the motion allows.

### Tool facts
- GenerateVideo image-to-video 1080p 9:16 -> 1088x1920, 24 fps, with AAC audio. Max 15 s per clip.
- Whisper (openai-whisper via `uvx --from openai-whisper whisper`, model small.en) works on CPU for transcription + word timestamps -> caption timing.
- Captions: ffmpeg `ass=` with Montserrat bold white + black outline, lower-middle over the torso, never over the face.

## outfit_change_v1 (2026-12-07): 28 s try-on, hoodie -> black satin slip dress + satin opera gloves

### Worked
- Propped-phone camera (phone on a dresser at chest height, TRIGGER none) instead of arm-length selfie when both hands are needed (props, change, turn, fit check). Detail comes from her stepping toward the lens (I.22).
- Change = one outfit per generation (case 017 / E10) + K280/K266 cover cut: SEG01 ends with the dress pressed over the lens (fully black at 13.59 s), hard cut on the first black frame into SEG02, which starts from the persona-in-outfit still. Clean, no morph, speech gap 0.71 s.
- Build start frames with GenerateImage from persona ref + product refs (dress, gloves) first; check face crops side by side before animating (identity held).
- Quoted lines with timestamps, no <d> tags, plus the no-text clause: Imagine spoke all 10 lines word for word, no burned-in text.
- Research (research_sources.md): describe only motion, phrase positively, pin framing, give a turn its own long window with nothing after it, one closing event. The turn landed cleanly with hair and hem inertia.
- Validator: run mode=ugc AND a mode=dance copy next to task/choreography.json so the ledger / zero-repeat gate actually runs (project file must sit in the parent of task/).

### Failed / fixes
- SEG01 take 1: with props in both hands, Imagine moved both hands to the hanger and left the gloves FLOATING at the frame edge for ~3 s. Fix (take 2 worked): name which hand holds which prop for every beat ("only her left hand holds the hanger"; "her right hand never lets go of the gloves"; "the gloves are always held in her right hand, never floating").
- Small specific beats lose to big familiar ones: "let one glove unfold to full length" and "pinch and slide the strap" were skipped. Next time give each its own window with no other action, or show elbow length after the change.
- A speechless turn leaves a 2.7 s quiet gap; add a short line during or right after the turn.
- Whisper can return a zero-length word ("Look."): give caption cards a minimum duration.

## lace_set_v1 (2026-12-08): lace bralette + boyshort set (in progress)
- GenerateImage refused the persona-wearing-the-set still twice (content policy), even with a long open cardigan. Intimate apparel try-on stills are not reliably generatable; plan a product-in-hand version or get the user's decision before scripting a worn segment.
- Subagents cannot read the user's attachments; the parent must copy product photos into refs/.
- TikTok Shop share links resolve to a Security Check page for curl/Firecrawl; the og:image in the redirect URL is fetchable at full size (origin-jpeg).
- RESULT plan A: 4 wearing-still refusals → product-in-hand video. 28.94 s, SEG01 t2 + SEG02 t2 chained, no cut.
- Worked: "0.0-0.8 Silence, lips closed" → speech onset 0.62 s and opening SyncNet GOOD (8.11). Hanger "never above her chin / never in front of her face" fixed the face occlusion. "Facing the lens, shoulders square, one short step straight back" stopped the turn-away.
- Failed: longer lines in SEG02 t3 broke the opening lip sync (0-6 s BAD); short lines in 3 s windows leave ~2 s pauses (overall 104 wpm). Next: ≤2.5 s windows per short line.
- Imagine ignored "the set is never pressed against her body": she held the bralette up to herself (reads natural, keep or accept).

## lace_set_v2 (2026-12-08): worn version
- RULE: for lingerie, use a user-made try-on still; Imagine animated it (3 worn takes, none refused).
- "Never shows her back or rear, pivots partway on planted feet" fixed the back-view turn (t1 failed).
- Seedance light/coherence/arc layers (t3) raised identity 0.615→0.643 but lip sync got worse; one variable at a time.
- Face size after the cut drives identity: wider worn framing = ~0.60.
