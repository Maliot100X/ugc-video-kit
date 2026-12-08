# FREE AI UGC KIT — CLAWCADE (TikTok girls' clothing promos)
Uses: H3 library /workspace/h3-prompt-journal (dance-motion-chain-h3.md Rev.1.14: chapter 0 rules, motion chains, chapter I/E camera, self-check) + Grok Imagine (GenerateImage / GenerateVideo).
Constant face: persona/ref.jpg (same image for every job, never change face).

## 1. IMAGE PROMPT
Candid selfie photo of a [age]-year-old [woman/man], [hair], casual [hoodie/tee], sitting in a [bedroom/kitchen/car]. Soft window light, phone held at arm's length, slightly imperfect framing, real skin texture, looking into the camera. Vertical 9:16. Not studio, not glossy.

## 2. SCRIPT PROMPT
Write a 20 second UGC script for [product] aimed at [audience]. Structure: hook in the first 2 seconds, the problem, what I tried, the result, a soft call to action. Use casual spoken language with contractions, no ad-speak, max 55 words. Give me 3 different hooks to choose from.

## 3. VOICE DIRECTION
Talk like you're telling a friend about something you just found. Relaxed, a little excited, short pauses, no announcer voice.

## 4. MOTION PROMPT
The person in the image talks to the camera, small natural head movements, blinks, lifts the product toward the lens at the end. Slight handheld phone shake. No camera cuts. Keep the face identical to the reference.

## Pipeline
1. Persona image (constant) -> 2. script (3 hooks) -> 3. H3-structured motion prompt (beat grid, motion chain, physical camera = selfie arm-length handheld, self-check) -> 4. Imagine image-to-video / reference-to-video with persona/ref.png -> 5. frame-check with ffmpeg contact sheet -> 6. captions/stitch.
CONSTANT PERSONA: persona/ref.jpg (Option A brunette, 23, long wavy brunette hair, hazel eyes). Use as reference for EVERY image/video. Never change face.

## Mandatory H3 sources (read before writing ANY UGC prompt; no freehand prompts)
Library folder: /workspace/h3-prompt-journal/case-studies/2026-10-dance-motion-chain-library/ (Rev.1.14)
1. /workspace/ugc-kit/H3_CHAIN_INDEX.md: every motion chain K1-K518 in English, with source file:line (K1-K324 in dance-motion-chain-h3.md; K325-K518 in reports/BATCH5_单文件版_D002-D015.md).
2. /workspace/ugc-kit/H3_UGC_SHORTLIST.md: UGC-fit chains by target move (wave, head tilt, blink, hair tuck, lean in, fabric pinch, show outfit, product to lens, turn to show fit, mirror selfie, step back), hero actions, micro-expression layer, camera positions (I.0/I.1/I.18/I.15/I.22), camera movements (E5/E9/E10), and the base template.
3. Base template: **J8 V7 "grey cardigan indoor, fixed selfie gesture chain" (15.5 s, one take)**, dance-motion-chain-h3.md line 2154. Supporting: J9 V8 (:2186), J10 V9 (:2207), H13 (:1127), H04 (:992).
4. Always apply chapter 0 rules (three layers, ten chain elements, exit=entry, time-window capacity, ten-item self-check) + H0 finished-prompt rules (opening anchor, identity delegation to <Picture 1>, written end state) + chapter I physical camera + chapter E camera discipline (NO DEGREE LAW).
5. /workspace/ugc-kit/H3_ECOSYSTEM_GUIDE.md: skillpack skills/tools, what runs here, step-by-step UGC pipeline and multi-character drama pipeline (blocking map + six iron rules). Run /workspace/h3-ecosystem/H3-AutoVideo-Skillpack/tools/validate_prompts.py on the project.json before generating.
6. Chain ids (K.., A.., J..) are for planning notes only; never write them into the H3 prompt text. Read each chosen chain's full original entry before use.
