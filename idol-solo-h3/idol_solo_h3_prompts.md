# Cute Idol-Style Solo Dance — MiniMax H3 Prompt Pack (Rev.1)

9:16 vertical · 30.000s · 3 self-contained segments of 10.000s · 128 BPM · no source audio · library: `h3-prompt-journal` / `dance-motion-chain-h3.md` Rev.1.11 (MIT)

## Inputs needed

1. **Picture 1** — one still of the single dancer. This is the **identity reference only** (face, body, hair, outfit, and the one location if the photo shows it). It is not a pose, choreography, or opening-frame reference. Hands in the final video stay empty. A clear full-body photo in the intended location is best, so the background can lock.
2. **BGM (optional but preferred)** — generate one original 30.000s track from the BGM prompt below, then slice it into three exact 10.000s files (0–10 / 10–20 / 20–30). If you attach a slice, that file is the sole music for that segment. If you attach nothing, H3 should generate music from the in-prompt BGM text. Either way, all motion is driven by this BGM.

## How to use

1. Generate the 30.000s BGM first, on the same 128 BPM grid as the dance.
2. In MiniMax H3, set **9:16**, **10 seconds**, and upload the **same Picture 1** for every segment.
3. Copy **one** segment code block per generation. Do not paste two segments together. Each prompt is self-contained.
4. If your workflow accepts audio, attach the matching 10s BGM slice to that job.
5. Edit the three clips in order. Match the written exit hook of segment N to the entry state of segment N+1 (same body direction, same unfinished movement). The hooks are written for a hard match-on-action cut.

Director notes (do not paste into H3): continuous groove is library chain **A1**. Segment 1 chains: **A13 → A2 → A3 → A6**. Segment 2 chains: **A7 → A9** (the only spin in the piece) **→ A14** (hero). Segment 3 chains: **A21 → A11 → A23**. One hero only, from chapter G, family ACCENT/SIGNATURE, template HERO-08 (idol / K-pop): Overhead Heart Signature Shape with Hero Lock, realized through A14. Spin budget used: 1 of 2.

---

## BGM prompt (generate this 30.000s track first)

```text
Create one original 30.000-second cute idol-pop instrumental with light vocal chops, 128 BPM, 4/4, bright J-pop / K-pop idol style. Do not imitate or interpolate any existing commercial song.

TEMPO AND GRID
- Tempo: 128 BPM, locked and metronomic from 0.000 to 30.000.
- Beat = 0.46875s (written 0.469s). Bar of 4 beats = 1.875s. Phrase of 8 beats = 3.750s.
- Exactly 16 bars. No ritardando, no half-time drop, no tempo drift.
- First downbeat at 0.000. Final button held through 30.000. No long fade-out.

INSTRUMENTATION
- Tight electronic kick on every beat, slightly stronger on 1 and 3, giving a bouncy idol pulse rather than a heavy club four-on-the-floor.
- Snappy snare layered with bright handclaps on beats 2 and 4.
- Closed hi-hats in eighths during intro and verse; open to light sixteenths in the chorus.
- Bouncy, rounded synth bass that stays melodic and supportive, never growling.
- Sparkling bells / glockenspiel ostinato as the cute top-line sparkle.
- Bright major-key synth stabs and plucky synth-guitar offbeats.
- Occasional short tom fills into section downbeats.
- Cute chopped vocal ad-libs used as percussion only: short "hey", "ah", "uh-huh" chops, no intelligible verse lyrics, no rap, no ballad singing.
- A short white-noise or synth riser into the chorus downbeat at 15.000, plus a small clap-stack.
- Forbidden: dark pads, sad strings, trap 808 slides, heavy EDM drops, distorted bass, horror bells, sexy-dark atmosphere.

MOOD
Sweet, bouncy, cheerful, smile-forward kawaii idol. High, clear, and friendly. Never sultry, never aggressive, never melancholic.

FORM AND ACCENT POSITIONS
- Bars 1–2 | 0.000–3.750 INTRO. Bar 1 is sparkle-and-claps only (bells, filtered claps, no full kick). Kick and bass enter on the bar 2 downbeat at 1.875. Phrase-end hit at 3.750.
- Bars 3–6 | 3.750–11.250 VERSE. Full cute bounce groove at mid energy, hooky major-key lead synth, vocal chops used sparingly. Accents at 5.625, 7.500, 9.375. Phrase close at 11.250.
- Bars 7–8 | 11.250–15.000 PRE-CHORUS. Filter opens, hats get busier, a snare/tom roll climbs through 14.000–15.000. Accents at 11.250 and 13.125. Biggest lift of the track lands on 15.000.
- Bars 9–12 | 15.000–22.500 CHORUS. Highest energy: doubled claps, open hats, widest synth hook, more frequent vocal chops. The biggest downbeat of the track is 15.000. Further accents at 16.875, 18.750, and 20.625. Phrase close at 22.500.
- Bars 13–16 | 22.500–30.000 TAG / ENDING. The chorus hook repeats one more time, slightly tighter and shorter in the arrangement. Accents at 22.500 and 26.250. Last full bar downbeat at 28.125. Final freeze-button from 29.062–30.000: one short held hit, then silence or a tiny sparkle tail, no long fade.

The dance in the video is driven by this BGM. Every kick, clap, section downbeat, and written accent above is a possible body or camera peak.
```

---

## Beat grid (128 BPM)

Authority: beat = 0.46875s (written 0.469s), bar = 1.875s, 8-beat phrase = 3.750s. Segment clocks are local and restart at 00:00.000. Global time is for editing and BGM slicing only.

| Local beat | Local time | Seg 1 global | Seg 2 global | Seg 3 global |
|---:|---:|---:|---:|---:|
| 0 | 00:00.000 | 00:00.000 | 00:10.000 | 00:20.000 |
| 1 | 00:00.469 | 00:00.469 | 00:10.469 | 00:20.469 |
| 2 | 00:00.938 | 00:00.938 | 00:10.938 | 00:20.938 |
| 3 | 00:01.406 | 00:01.406 | 00:11.406 | 00:21.406 |
| 4 | 00:01.875 | 00:01.875 | 00:11.875 | 00:21.875 |
| 5 | 00:02.344 | 00:02.344 | 00:12.344 | 00:22.344 |
| 6 | 00:02.813 | 00:02.813 | 00:12.813 | 00:22.813 |
| 7 | 00:03.281 | 00:03.281 | 00:13.281 | 00:23.281 |
| 8 | 00:03.750 | 00:03.750 | 00:13.750 | 00:23.750 |
| 9 | 00:04.219 | 00:04.219 | 00:14.219 | 00:24.219 |
| 10 | 00:04.688 | 00:04.688 | 00:14.688 | 00:24.688 |
| 11 | 00:05.156 | 00:05.156 | 00:15.156 | 00:25.156 |
| 12 | 00:05.625 | 00:05.625 | 00:15.625 | 00:25.625 |
| 13 | 00:06.094 | 00:06.094 | 00:16.094 | 00:26.094 |
| 14 | 00:06.563 | 00:06.563 | 00:16.563 | 00:26.563 |
| 15 | 00:07.031 | 00:07.031 | 00:17.031 | 00:27.031 |
| 16 | 00:07.500 | 00:07.500 | 00:17.500 | 00:27.500 |
| 17 | 00:07.969 | 00:07.969 | 00:17.969 | 00:27.969 |
| 18 | 00:08.438 | 00:08.438 | 00:18.438 | 00:28.438 |
| 19 | 00:08.906 | 00:08.906 | 00:18.906 | 00:28.906 |
| 20 | 00:09.375 | 00:09.375 | 00:19.375 | 00:29.375 |
| 21 | 00:09.844 | 00:09.844 | 00:19.844 | 00:29.844 |
| end | 00:10.000 | 00:10.000 | 00:20.000 | 00:30.000 |

Bar downbeats inside each local clock: 0.000, 1.875, 3.750, 5.625, 7.500, 9.375. Phrase closes: 3.750, 7.500, and the segment hook from 9.375–10.000.

---

## Segment 1 — 10.000s | Global 00:00.000–00:10.000 | Cute opening

- **BGM slice:** intro 0.000–3.750, then verse through 10.000.
- **Chains:** A13 sleeve-open (2 beats) → A2 cat-paw shrugs (4 beats) → 2-beat hold → A3 alternating fist pumps (4 beats) → A6 V-toes phrase close (4 beats). Continuous groove: A1.
- **Camera:** waist-height real camera. One main move: a short arc from front-right into dead-front, slightly closing distance, arriving before the V-jump peak.
- **Exit hook:** after the together-footed landing, she reopens into the A1 bounce, weight loading onto the left leg, right side preparing to extend (A7 entry).

**Paste-ready H3 prompt:**

```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

Create exactly 10.000 seconds of 9:16 vertical cute idol-style solo dance footage. The segment clock starts at 00:00.000 and ends at 00:10.000. This is one continuous take with no cuts, no split screen, and no freeze-frame other than the stillness explicitly written below.

SUBJECT DEFINITIONS:
There is exactly one dancer, <Subject 1>. No second person, no duplicate, no clone, no audience, no background figure, no reflected extra face. Both of her hands stay empty for the entire segment. She holds no microphone, lightstick, phone, or any other object.

REFERENCE ROLES:
<Picture 1> is the sole visual authority for identity, face, body, hair, outfit, and the single location. Use it only to preserve those traits. Never re-describe her appearance, clothing, or the place in this prompt.
<Picture 1> is NOT a pose reference, NOT a body-position reference, NOT a choreography reference, and NOT an opening-frame reference. Do not copy the head angle, hand position, arm position, body orientation, stance, or static composition of <Picture 1>.
Begin directly with the first choreographed movement specified below.

GLOBAL CONTINUITY AND VISUAL LOCK:
Keep <Subject 1>'s identity, outfit, hair, and the one location locked to <Picture 1> with no drift, no wardrobe change, and no location change. If <Picture 1> clearly shows a place, that place is the only set. If it shows mainly the character, keep one plain, softly lit, uncluttered indoor performance floor and a simple backdrop, and do not change that space. No added scenery, no signage, no extra furniture entering the frame. Photorealistic live-action. No on-screen text, subtitles, logos, or captions.

MUSIC AND PERFORMANCE RULES:
All dance motion in this segment is driven by the BGM described below, at a locked 128 BPM. Beat = 0.469s. Bar = 1.875s. Phrase = 3.750s. Local downbeats: 00:00.000, 00:01.875, 00:03.750, 00:05.625, 00:07.500, 00:09.375.
This BGM slice is the first 10.000 seconds of a 30.000-second cute J-pop / K-pop idol track: bars 1–2 intro (sparkle and claps, kick entering at 00:01.875, phrase hit at 00:03.750) and then verse bounce through 00:10.000, with verse accents at 00:05.625, 00:07.500 and 00:09.375.
If an audio file of this exact 10.000-second slice is supplied, use that file unchanged as the sole music and do not regenerate or replace it. If no audio file is supplied, generate this BGM slice as described and drive every body accent to it.
No dialogue, no spoken words, no deliberate singing lip-sync. The mouth may smile, breathe, and shape tiny ad-lib reactions only.
Cute-idol grammar: compact readable gestures, mostly inside shoulder width except the written extension in the closing V. The head is the smallest drum — small tilts and glances live on the off-beats and must never overpower the arms. No casual walking. No spins in this segment.

THREE LAYERS, RUNNING TOGETHER:
1) SUSTAINED GROOVE, the entire 10.000s: she stands with feet apart, knees softly bent and slightly knocking inward in a pigeon-toe bounce, a continuous small knee bounce on every beat, weight on the balls of both feet. This bounce never stops except during the one written stillness window. It is the engine under every chain.
2) ACTION CHAINS, beat by beat, as timed below.
3) OFF-BEAT MICRO-EXPRESSION: tiny head tilts, blinks, and finger twitches on the ands between downbeats; eyes mostly find the lens, with brief glances that chase a leading hand, then return.

PHYSICAL CAMERA BASELINE:
The recording viewpoint comes from a real physical camera occupying a physically plausible position in the shared environment. The camera itself remains completely outside the visible frame. No recording equipment, support, or apparatus is visible. The viewpoint must come from the camera's actual physical position, height, orientation, distance, and optical perspective, not from cropping, rotating, warping, or digitally transforming a normal-perspective image.

[Shot 1] A 10.000-second 9:16 cute idol solo, one continuous take, matching the visual world of <Picture 1> but not its static pose.

CAMERA PHYSICAL PLACEMENT, HEIGHT, DISTANCE, AXIS:
The camera stands on the performance floor in front of her, at approximately her waist height — physically below her shoulders and face, not at eye level. The lens points moderately upward toward her torso and face. The floor is visible as the lower spatial plane. She therefore appears naturally a little taller than in an eye-level view. Starting position: diagonally in front of her and slightly to her right, closer to her front than to her side, so the right side of her face and body is slightly more prominent. Starting distance: a true full-body framing with clear headroom above raised arms and space below her feet, slightly wider than a tight full body, so a small jump will not clip.

ONE MAIN CAMERA MOVE (and only one):
From 00:00.000 to 00:00.938 the camera holds that starting full-body placement while she opens her arms, so the full span is readable.
The main move begins at 00:00.938, on the release of the opening arm sweep, not on its preparation. The camera travels a short smooth arc from her front-right toward a dead-front position while slightly closing the distance. The move is one continuous path. It does not whip, roll, or change height.
The dead-front full-body framing arrives by 00:06.563, at least one and a half seconds before the V-and-tiptoe peak, and then the camera holds that arrived frame through the jump, the landing, and the exit hook. After 00:06.563 there is no further camera move. All enlargement comes from real spatial approach during the arc, not from a digital zoom.

DIRECTING CONCEPT:
A sweet, bouncy idol opening: unfold, cat-paws, a still cute hold, energetic little punches, then a phrase-end V jump that faces the lens.

ACTION AND CAMERA TIMELINE — LOCAL TIME:

00:00.000–00:00.938 — OPENING SLEEVE-UNFOLD (2 beats)
Action state: she is already in motion, not copied from <Picture 1>. Feet are already opening into the pigeon-toe bounce, weight shared on the balls of both feet.
Force source and entry: both forefeet press into the floor to start the bounce; the arms travel from a low crossing in front of her body.
Beat-by-beat: at 00:00.000 her arms finish crossing low in front; at 00:00.469–00:00.938 they sweep open to both sides like unfolding sleeves as she rises onto her toes.
Technical peak at 00:00.938: both arms reach a clear side-open line and the rise is complete. Inertia: hair and any loose fabric or sleeves trail the arm sweep and settle a beat late. Recovery: she lowers from the toes back into the knee bounce, arms still wide, then begins to soften them.
Camera geometry: the starting full-body waist-height view must show the complete arm span; the camera is still planted. The camera and the arm-open peak share 00:00.938; the camera starts its arc on that same release.
Music trigger: opening motion rides the intro pulse; the open-arm peak lands on beat 2 at 00:00.938.

00:00.938–00:01.875 — GROOVE LINK INTO PAWS
On the release of the open-arm peak, the camera begins its arc-and-close. Her arms float down from the side-open line to relaxed sides while the pigeon-toe bounce continues. Weight stays centered on both forefeet. This lowering is the entry path for the next chain, not a reset to a neutral stand. Off-beat micro-expression: a small left head tilt on the and of 00:01.406, eyes back to the lens.

00:01.875–00:03.750 — CAT-PAW SHOULDER SHRUGS (4 beats)
Action state: open pigeon-toe stance, bounce continuing, arms arriving from her sides.
Force source: both forefeet and a light upward spring in the knees send the bounce; the shoulders supply the shrugs.
Entry path: elbows lift out to shoulder height and both hands become loose fists beside her face, fingers spread in a cat-paw, palms facing the camera, still inside shoulder width.
Beat-by-beat: 00:01.875 paws arrive beside the face; 00:02.344 a quick shrugging accent of both shoulders on the half-beat; 00:02.813 the shoulders shrug again; 00:03.281–00:03.750 the knees tremble one extra inward knock and her chin tucks slightly.
Technical peak: the cat-paw shape is clearly readable beside her face, with the second shrug at 00:02.813 as the main accent. Inertia: fingers and hair shimmer after each shrug. Recovery: the paws stay beside the face as the bounce settles smaller, preparing the hold.
Camera: still arcing toward front; keep face, paws, and knees in frame. Body peaks at 00:02.344 and 00:02.813 are also the camera's composition accents — face and paws stay centered as the arc continues.
Music trigger: this chain sits on the intro-to-verse handoff; the phrase-end hit at 00:03.750 is reserved for the hold, not for another shrug.

00:03.750–00:04.688 — WRITTEN STILLNESS (2 beats)
At 00:03.750 she holds one beat of stillness: cat-paws stay beside her face, knees almost quiet, smile toward the lens. The hold continues through 00:04.219 with only one off-beat micro-expression — a tiny head tilt and a blink — then at 00:04.454–00:04.688 the paws travel down and the hands gather into small fists at her chest. This gather is the entry path for the punches. Do not invent extra arm waves during the hold. Camera is still mid-arc.

00:04.688–00:06.563 — ALTERNATING CHEST-LEVEL FIST PUMPS (4 beats)
Action state: fists gathered at her chest, bounce resuming, weight centered.
Force source: the bounce from both knees and a sharp little push from the core send each punch; the arms never fling from the shoulders alone.
Entry path: from the gathered fists at chest height, one punch at a time goes straight forward at chest level, then retracts.
Beat-by-beat: 00:04.688 left fist pumps forward on the beat, 00:04.922 right fist on the half-beat; 00:05.156 left, 00:05.391 right; 00:05.625 both fists gather back at her chest with two bouncy inward knee knocks through 00:06.094; 00:06.094–00:06.563 a second half-beat pair, left then right, then both fists return to the chest.
Technical peak at 00:05.625: the gather and the two knee knocks land on the verse accent. Inertia: each punch leaves a short rebound in the elbow and a tiny fabric bounce. Recovery order: punching arm retracts before the next arm fires; after the last pair, both fists settle at the chest, then open.
Camera: the arc is finishing; by 00:06.563 the dead-front full-body frame has arrived and stops. The 00:05.625 gather is readable in the still-moving frame; after 00:06.563 the camera is planted.
Music trigger: punches ride the verse bounce; the main gather lands on the 00:05.625 accent.

00:06.563–00:07.500 — GROOVE LINK INTO THE V
Camera is now planted in the arrived dead-front full-body frame and stays there. Fists open and both arms drop to her sides. The pigeon-toe bounce continues. Weight stays even. This is the entry path for the phrase-end V, not a casual stand and wait. Off-beat: a bright blink and a small chin lift toward the lens.

00:07.500–00:09.375 — V-ARMS, TIPTOES, SMALL JUMP (4 beats)
Action state: arms at her sides, bounce going, weight even on both forefeet, camera already holding the full-body frame that can contain raised arms and a small jump.
Force source: both legs press into a rise, then a compact vertical spring from the balls of the feet.
Entry path: both arms draw an arc from her sides upward and outward while she rises onto her toes.
Beat-by-beat: 00:07.500–00:08.438 the arms rise into a high diagonal V and she arrives on tiptoes; 00:08.438–00:08.906 a small jump, both feet clearly leave the floor, the V still open; 00:08.906–00:09.375 she lands with feet together, knees absorbing, arms floating down.
Technical peak at 00:08.438: the V and the tiptoe height are complete, already inside the arrived frame; the jump apex follows immediately. Inertia: hair and any hem or sleeves lift with the jump and fall after the landing. Recovery order: feet land and knees bend first, then arms continue their delayed float down, then the bounce returns in a smaller size.
Camera geometry: the planted full-body frame, arrived at 00:06.563, already contains the V and the jump. No extra push, no pull, no height change. The body peak at 00:08.438 and the landing at 00:08.906 happen inside that already-set composition.
Music trigger: the chain starts on the 00:07.500 verse accent; the V-and-tiptoe peak is on 00:08.438; the landing closes toward 00:09.375.

00:09.375–00:10.000 — EXIT HOOK (do not fade, do not freeze dead)
From the together-footed landing, she opens her stance again into the pigeon-toe bounce, arms relaxed at her sides. Weight begins to load onto her left leg, and the right side of her body prepares to extend. The movement is still in progress at 00:10.000. Gaze stays on the lens. The clip cuts hard at 00:10.000, with no fade-out, leaving this unfinished opening of stance as the editorial hook for the next segment.

END STATE / EDITORIAL HOOK:
Facing the camera, feet reopening from a together landing into a bouncing open stance, arms at her sides, weight loading onto the left leg, right side preloading to extend, motion still going at the cut.

overall_soundscape:
If an audio file is supplied, use it unchanged and add no extra sound. If no audio file is supplied: a quiet indoor performance-space tone under the music, with soft foot thuds on the bounce and the landing, and light fabric or hair movement on the arm sweeps and the jump. No applause, no crowd, no dialogue.

non_diegetic_music:
All dance motion is driven by this BGM. 128 BPM cute J-pop / K-pop idol track, first 10.000 seconds only: sparkle-and-clap intro, kick entering at 00:01.875, phrase hit at 00:03.750, then a mid-energy verse with accents at 00:05.625, 00:07.500 and 00:09.375. Bright bells, bouncy bass, claps on 2 and 4, cute vocal chops, cheerful major-key lead. If an audio file of this slice is supplied, it is the sole music source — do not restart, remix, retime, extend, replace, or add music. If none is supplied, generate exactly this 10.000-second slice and cut it off hard at 00:10.000 with no fade.
```

---

## Segment 2 — 10.000s | Global 00:10.000–00:20.000 | Extension, spin, hero heart

- **BGM slice:** verse tail into pre-chorus (local 00:01.250–00:05.000, global 11.250–15.000), then chorus from local 00:05.000 (global 15.000) through 00:10.000.
- **Chains:** A7 side-point hip pop (2 beats) → A9 in-place full spin (2 beats, only spin in the piece) → A14 overhead heart 8-beat signature (hero). Continuous groove: A1.
- **Hero:** G ACCENT/SIGNATURE, HERO-08 idol/K-pop — Overhead Heart Signature Shape with Hero Lock, written with a second-level lock window on 00:06.875.
- **Camera:** waist-height, starts dead-front full-body. One main move: a short retreat during the spin, then a slow push-in on the landing, arriving before the hero lock.
- **Entry:** matches Segment 1 exit — open bounce, arms at sides, weight on the left leg, right side ready to extend.
- **Exit hook:** palms together at her chest after the two small hops, bounce still going.

**Paste-ready H3 prompt:**

```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

Create exactly 10.000 seconds of 9:16 vertical cute idol-style solo dance footage. The segment clock starts at 00:00.000 and ends at 00:10.000. This is one continuous take with no cuts, no split screen, and no freeze-frame other than the stillness explicitly written below.

SUBJECT DEFINITIONS:
There is exactly one dancer, <Subject 1>. No second person, no duplicate, no clone, no audience, no background figure, no reflected extra face. Both of her hands stay empty for the entire segment. She holds no microphone, lightstick, phone, or any other object.

REFERENCE ROLES:
<Picture 1> is the sole visual authority for identity, face, body, hair, outfit, and the single location. Use it only to preserve those traits. Never re-describe her appearance, clothing, or the place in this prompt.
<Picture 1> is NOT a pose reference, NOT a body-position reference, NOT a choreography reference, and NOT an opening-frame reference. Do not copy the head angle, hand position, arm position, body orientation, stance, or static composition of <Picture 1>.
Begin directly with the first choreographed movement specified below.

GLOBAL CONTINUITY AND VISUAL LOCK:
Keep <Subject 1>'s identity, outfit, hair, and the one location locked to <Picture 1> with no drift, no wardrobe change, and no location change. If <Picture 1> clearly shows a place, that place is the only set. If it shows mainly the character, keep one plain, softly lit, uncluttered indoor performance floor and a simple backdrop, and do not change that space. No added scenery, no signage, no extra furniture entering the frame. Photorealistic live-action. No on-screen text, subtitles, logos, or captions.

MUSIC AND PERFORMANCE RULES:
All dance motion in this segment is driven by the BGM described below, at a locked 128 BPM. Beat = 0.469s. Bar = 1.875s. Phrase = 3.750s. Local downbeats: 00:00.000, 00:01.875, 00:03.750, 00:05.625, 00:07.500, 00:09.375.
This BGM slice is 10.000–20.000 of a 30.000-second cute J-pop / K-pop idol track. Local 00:00.000–00:01.250 finishes the verse. Local 00:01.250–00:05.000 is the pre-chorus: filters open, hats get busier, a snare/tom roll climbs into 00:05.000. Local 00:05.000 is the biggest chorus downbeat of the whole track. The chorus then runs through 00:10.000 with accents at 00:06.875 and 00:08.750.
If an audio file of this exact 10.000-second slice is supplied, use that file unchanged as the sole music and do not regenerate or replace it. If no audio file is supplied, generate this BGM slice as described and drive every body accent to it.
No dialogue, no spoken words, no deliberate singing lip-sync. The mouth may smile, breathe, and shape tiny ad-lib reactions only.
Cute-idol grammar: compact readable gestures, mostly inside shoulder width except the written side-point extension, the spin flare, and the overhead heart. The head is the smallest drum — small tilts and glances live on the off-beats. No casual walking. This segment contains exactly one spin, the written in-place full turn. No second turn, no extra revolution, no continuous spinning.

THREE LAYERS, RUNNING TOGETHER:
1) SUSTAINED GROOVE, the entire 10.000s except the written hero lock and the brief axis of the spin: she stands with feet apart, knees softly bent and slightly knocking inward in a pigeon-toe bounce, a continuous small knee bounce on every beat, weight on the balls of both feet. After the spin lands, the bounce returns immediately under the hero phrase.
2) ACTION CHAINS, beat by beat, as timed below, including one hero signature.
3) OFF-BEAT MICRO-EXPRESSION: tiny head tilts, blinks, and finger twitches on the ands; eyes mostly find the lens, except during the spin when the head spots and then returns to the lens on the landing.

PHYSICAL CAMERA BASELINE:
The recording viewpoint comes from a real physical camera occupying a physically plausible position in the shared environment. The camera itself remains completely outside the visible frame. No recording equipment, support, or apparatus is visible. The viewpoint must come from the camera's actual physical position, height, orientation, distance, and optical perspective, not from cropping, rotating, warping, or digitally transforming a normal-perspective image.

[Shot 1] A 10.000-second 9:16 cute idol solo, one continuous take, matching the visual world of <Picture 1> but not its static pose.

CAMERA PHYSICAL PLACEMENT, HEIGHT, DISTANCE, AXIS:
The camera stands on the performance floor in front of her, at approximately her waist height — physically below her shoulders and face, not at eye level. The lens points moderately upward toward her torso and face. The floor is visible as the lower spatial plane. Opening placement: dead-front, a true full-body distance with room around her for a side arm extension and for fabric or hair to flare during a single spin.

ONE MAIN CAMERA MOVE (and only one):
From 00:00.000 to 00:02.813 the camera stays planted in that dead-front full-body position and lets the side-point travel inside the frame.
The main move is one continuous back-then-forward path. It begins at 00:02.813, on the release into the spin, not on a later accent. The camera physically steps a short distance backward and slightly to her right, keeping her centered, so the turning body and any flared hair or fabric stay inside the frame. The widest, most retreated frame is at the spin's completion at 00:03.750.
From 00:03.750, on the landing release of the spin, the same camera begins a slow smooth push-in, closing real distance on the performance floor. The tighter framing — head to mid-thigh, with clear space above her raised hands — arrives by 00:05.000, at least one and a half seconds before the overhead-heart lock, and then the camera holds that arrived frame through the hero, the hops, and the exit hook. After 00:05.000 there is no further camera move. All enlargement comes from real spatial approach, not from a digital zoom.

DIRECTING CONCEPT:
A verse-end side point, one clean in-place spin on the pre-chorus lift, then the chorus hero: an overhead heart that locks to the lens and releases into palms at her chest.

ACTION AND CAMERA TIMELINE — LOCAL TIME:

00:00.000–00:00.938 — SIDE POINT AND HIP POP (2 beats)
Action state / entry (must match the previous segment's exit hook): she is already facing the camera in an open pigeon-toe bounce, arms relaxed at her sides, weight loaded on her left leg, right side preloaded to extend. Do not restart from a neutral still pose and do not copy <Picture 1>.
Force source: the left forefoot is the supporting base; the right hip pops because the weight is already on the left.
Entry path: the right arm travels from her side out to a full side reach; the left hand comes to her left hip.
Beat-by-beat: 00:00.000–00:00.469 the right arm extends sideways to its full reach with an index-finger point, the right hip pops out, left hand on hip; 00:00.469–00:00.938 she snaps back to center, arm retracting, hip returning, bounce still going.
Technical peak at 00:00.469: the side point and hip pop are fully extended. Inertia: the pointing hand and any sleeve rebound slightly as she snaps in. Recovery order: hip returns first, then the pointing arm folds back, left hand leaves the hip, weight becomes even again.
Camera geometry: planted dead-front full-body, no move yet, so the full side reach stays inside the frame. The body peak at 00:00.469 is the composition peak of this planted frame.
Music trigger: this is the last stretch of the verse, landing just before the pre-chorus at 00:01.250.

00:00.938–00:01.875 — RECOVERY INTO CENTER
Weight is even again. Both arms finish returning to her sides. The pigeon-toe bounce continues. She looks into the lens with a small off-beat head tilt. This is a short complete recovery, not a new dance sentence.

00:01.875–00:02.813 — SPIN PREPARATION (2 beats)
Action state: facing the camera, bounce going, arms at her sides.
Force source and entry: weight transfers fully onto the ball of the left foot; the right foot draws in; both knees make a compact plié to preload the turn; the torso coils slightly; the arms gather close to help the rotation; the head prepares to spot the lens. This preload is part of the spin, not empty waiting, and not a second dance chain.
Technical goal of this window: a stable left-foot axis is established by 00:02.813, ready to rotate. Camera is still planted. Music trigger: pre-chorus energy is already rising.

00:02.813–00:03.750 — IN-PLACE FULL SPIN (2 beats, the only spin)
Action state: left-foot axis already built, right foot free, body coiled, facing the camera at the start of the turn.
Force source: a push from the left forefoot and a coordinated arm send create one continuous rotation around a vertical axis through the supporting leg. One full turn only, in place, not traveling, not a second revolution.
Entry path: the free foot draws in, the head spots, the turn initiates at 00:02.813.
Beat-by-beat: 00:02.813–00:03.281 she turns on the ball of the left foot, hair and any loose fabric flaring outward; 00:03.281–00:03.750 she completes the turn and lands exactly facing the camera, arms opening on the landing.
Technical peak at 00:03.750: she is precisely front-on again, on the beat, arms opening, rotation finished. Inertia: hair and fabric continue to fly and then fall after she has already stopped turning. Recovery order: supporting foot steadies first, free foot places down, knees absorb, arms finish their opening, then the delayed hair and fabric settle.
Camera: the main move has already started at 00:02.813; the camera's short backward-and-aside step keeps her centered; the widest frame coincides with the 00:03.750 completion. Body peak and camera response share 00:03.750.
Music trigger: the spin lives in the late pre-chorus, just after the 00:03.125 area of the rising roll, and completes at 00:03.750.

00:03.750–00:05.000 — LANDING RECOVERY INTO THE CHORUS
The spin is already finished. She is facing the camera, arms open, bounce returning, hair and fabric finishing their delayed settle. Arms then float down to her sides. Weight evens on both forefeet. This 1.250-second window completes the recovery and leaves a clear entry for the hero: standing front, bounce going, arms free at her sides. Do not start another turn. Do not fill the time with repeated arm waves.
Camera: from 00:03.750 the same camera pushes in slowly and arrives, by 00:05.000, at a head-to-mid-thigh framing with space above the head for an overhead heart, then plants.
Music trigger: the biggest chorus downbeat of the track is 00:05.000 — the camera has arrived, and the hero phrase starts on that downbeat, not during the recovery.

00:05.000–00:08.750 — HERO ACTION: OVERHEAD HEART SIGNATURE WITH HERO LOCK (8 beats)
This is the single hero of the piece: a signature gesture, not a second spin and not a jump trick. Family: accent / signature. Path: arms travel up, form the heart, lock, then release to the chest.

00:05.000–00:05.938 — Preparation / Initiation.
Action state: front-facing bounce, arms at her sides, camera already planted in the arrived mid-thigh frame.
Force source: both forefeet and the continuing knee bounce send a light upward lift through the torso; the arms rise from the shoulders, not from a flung wrist.
Entry path: both arms travel from her sides in a wide upward arc.
Beat-by-beat: 00:05.000–00:05.938 the arms rise together. Off-beat micro-expression: eyes follow the hands, then return toward the lens.

00:05.938–00:06.875 — Signature peak, arriving at the lock.
The hands meet above her head and form a clear heart shape with both thumbs and index fingers. Technical peak and music accent at 00:06.875: the heart is complete, arms long, face visible under the shape, smile to the lens. Camera is already in the arrived frame; the heart fits inside the headroom. Body peak and camera composition peak share 00:06.875.

00:06.875–00:07.813 — Hero Lock.
She holds the overhead heart for one full beat of stillness on 00:06.875, gaze locked to the lens, knees almost quiet. Through 00:07.500–00:07.813 the heart stays formed while her hips make only a gentle side sway on the beats and the bounce returns very small. Hair and any sleeves have a tiny leftover shimmer, then settle. Do not break the heart shape early. Do not add a turn.

00:07.813–00:08.750 — Release.
Palms come together and travel down to her chest. At the chest she makes two small hops with the knees knocking inward, landing softly each time. Technical close at 00:08.750: palms together at her chest, hops completed, bounce still alive. Inertia: the hops send a short bounce through hair and hem after each landing. Recovery order: feet land and knees absorb, palms stay together at the chest, bounce continues.
Music trigger: the release completes on the 00:08.750 chorus accent.
Camera remains planted in the arrived head-to-mid-thigh frame for the entire hero and release. No extra push.

00:08.750–00:10.000 — EXIT HOOK
Palms stay together at her chest. The pigeon-toe bounce continues, smaller after the hops. She stays front-on, eyes on the lens, with only off-beat micro-expression — a slight head tilt and a held smile. The movement is still the chest-gathered bounce at 00:10.000. The clip cuts hard at 00:10.000, with no fade-out, leaving this unfinished gathered bounce as the editorial hook for the next segment.

END STATE / EDITORIAL HOOK:
Facing the camera, palms together at her chest, a small pigeon-toe bounce still going, weight even, gaze on the lens, motion not fully stopped at the cut.

overall_soundscape:
If an audio file is supplied, use it unchanged and add no extra sound. If no audio file is supplied: a quiet indoor performance-space tone under the music, with soft foot sounds on the bounce, a light spin-and-landing sound at 00:03.750, and fabric or hair movement on the flare and the hops. No applause, no crowd, no dialogue.

non_diegetic_music:
All dance motion is driven by this BGM. 128 BPM cute J-pop / K-pop idol track, the 10.000–20.000 slice: verse tail, pre-chorus build into the biggest chorus downbeat at local 00:05.000, then full chorus with accents at 00:06.875 and 00:08.750. Doubled claps, open hats, widest synth hook, more frequent cute vocal chops. If an audio file of this slice is supplied, it is the sole music source — do not restart, remix, retime, extend, replace, or add music. If none is supplied, generate exactly this 10.000-second slice and cut it off hard at 00:10.000 with no fade.
```

---

## Segment 3 — 10.000s | Global 00:20.000–00:30.000 | Breath, poke, bow close

- **BGM slice:** chorus tail through local 00:02.500 (global 22.500), then tag / ending to 00:10.000, with the final button at 00:09.062–00:10.000.
- **Chains:** A21 behind-back crossed-foot statue (8 beats) → A11 hip-and-poke to camera (4 beats) → A23 ninety-degree bow ending (8 beats, freeze through the cut). Continuous groove: A1, then a written end freeze.
- **Camera:** waist-height, starts in a closer head-to-mid-thigh frame to match Segment 2's exit. One main move: a slow pull-back to a stable full-body, arriving before the pokes, then a static hold through the bow (termination signal).
- **Entry:** matches Segment 2 exit — palms together at her chest, small bounce still going, facing the lens.

**Paste-ready H3 prompt:**

```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

Create exactly 10.000 seconds of 9:16 vertical cute idol-style solo dance footage. The segment clock starts at 00:00.000 and ends at 00:10.000. This is one continuous take with no cuts, no split screen, and no freeze-frame other than the stillness explicitly written below.

SUBJECT DEFINITIONS:
There is exactly one dancer, <Subject 1>. No second person, no duplicate, no clone, no audience, no background figure, no reflected extra face. Both of her hands stay empty for the entire segment. She holds no microphone, lightstick, phone, or any other object.

REFERENCE ROLES:
<Picture 1> is the sole visual authority for identity, face, body, hair, outfit, and the single location. Use it only to preserve those traits. Never re-describe her appearance, clothing, or the place in this prompt.
<Picture 1> is NOT a pose reference, NOT a body-position reference, NOT a choreography reference, and NOT an opening-frame reference. Do not copy the head angle, hand position, arm position, body orientation, stance, or static composition of <Picture 1>.
Begin directly with the first choreographed movement specified below.

GLOBAL CONTINUITY AND VISUAL LOCK:
Keep <Subject 1>'s identity, outfit, hair, and the one location locked to <Picture 1> with no drift, no wardrobe change, and no location change. If <Picture 1> clearly shows a place, that place is the only set. If it shows mainly the character, keep one plain, softly lit, uncluttered indoor performance floor and a simple backdrop, and do not change that space. No added scenery, no signage, no extra furniture entering the frame. Photorealistic live-action. No on-screen text, subtitles, logos, or captions.

MUSIC AND PERFORMANCE RULES:
All dance motion in this segment is driven by the BGM described below, at a locked 128 BPM. Beat = 0.469s. Bar = 1.875s. Phrase = 3.750s. Local downbeats: 00:00.000, 00:01.875, 00:03.750, 00:05.625, 00:07.500, 00:09.375.
This BGM slice is 20.000–30.000 of a 30.000-second cute J-pop / K-pop idol track. Local 00:00.000–00:02.500 finishes the chorus and lands the tag downbeat at 00:02.500. The tag / ending then runs to 00:10.000, with accents at 00:02.500 and 00:06.250, the last full bar downbeat at 00:08.125, and a final freeze-button from 00:09.062 to 00:10.000. No long fade.
If an audio file of this exact 10.000-second slice is supplied, use that file unchanged as the sole music and do not regenerate or replace it. If no audio file is supplied, generate this BGM slice as described and drive every body accent to it.
No dialogue, no spoken words, no deliberate singing lip-sync. The mouth may smile, breathe, and shape tiny ad-lib reactions only.
Cute-idol grammar: compact readable gestures, mostly inside shoulder width except the written bow-arm opening. The head is the smallest drum — during the statue, only the two written head tilts are allowed. No casual walking. No spins in this segment.

THREE LAYERS, RUNNING TOGETHER:
1) SUSTAINED GROOVE: from 00:00.000 until the final end-pose freeze, she keeps a small pigeon-toe knee bounce on every beat, feet apart unless a chain explicitly changes the feet, weight on the balls of the feet. During the written statue and the bow holds, the bounce reduces to almost still, then returns when the chain releases it. From 00:08.438 to 00:10.000 the bounce is gone and the end pose is frozen.
2) ACTION CHAINS, beat by beat, as timed below.
3) OFF-BEAT MICRO-EXPRESSION: tiny tilts, blinks, and a wink timed to the second camera poke. During the statue, micro-expression is limited to the two written head tilts. During the final freeze, only a held smile and a still gaze.

PHYSICAL CAMERA BASELINE:
The recording viewpoint comes from a real physical camera occupying a physically plausible position in the shared environment. The camera itself remains completely outside the visible frame. No recording equipment, support, or apparatus is visible. The viewpoint must come from the camera's actual physical position, height, orientation, distance, and optical perspective, not from cropping, rotating, warping, or digitally transforming a normal-perspective image.

[Shot 1] A 10.000-second 9:16 cute idol solo, one continuous take, matching the visual world of <Picture 1> but not its static pose.

CAMERA PHYSICAL PLACEMENT, HEIGHT, DISTANCE, AXIS:
The camera stands on the performance floor in front of her, at approximately her waist height — physically below her shoulders and face, not at eye level. The lens points moderately upward toward her torso and face. The floor is visible as the lower spatial plane. Opening placement: dead-front, a closer head-to-mid-thigh framing that can match an incoming chest-gathered pose, with her feet near the lower edge or just out at the first frame.

ONE MAIN CAMERA MOVE (and only one):
The main move begins at 00:00.000, as her hands start sliding behind her back. The camera physically pulls straight back on the performance floor, increasing real distance, revealing her feet as soon as possible and opening to a stable full-body frame. Her crossed-foot statue must be fully readable, including the feet, by 00:00.938. The full-body framing arrives and plants by 00:03.750, before the first poke toward the lens, and then the camera stays completely static through the pokes, the bow, the rise, and the frozen ending. After 00:03.750 there is no further camera move. The static camera at the end is the termination signal. All change in size comes from the real pull-back, not from a digital zoom.

DIRECTING CONCEPT:
A cute breath and statue, two playful pokes at the lens, then a deep bow and a held ending on the final button.

ACTION AND CAMERA TIMELINE — LOCAL TIME:

00:00.000–00:03.750 — HANDS BEHIND THE BACK, CROSSED-FOOT STATUE (8 beats)
Action state / entry (must match the previous segment's exit hook): she is already facing the camera, palms together at her chest, a small pigeon-toe bounce still going, weight even. Do not restart from a neutral still pose and do not copy <Picture 1>.
Force source: both forefeet support the bounce; as the right heel crosses, weight stays mostly on the left foot.
Entry path: the joined palms slide apart only enough to travel around her waist and clasp behind her back.
Beat-by-beat: 00:00.000–00:00.469 the hands glide from the chest to a clasp behind her back; 00:00.469–00:00.938 the right heel lifts and crosses a half-step in front of the left foot, toe pointed; 00:00.938–00:02.813 a four-beat statue hold — the body is still, the bounce almost quiet, and the only motion is two small head tilts, one at 00:01.406 and one at 00:02.344; 00:02.813–00:03.281 the right foot pops back to an open stance with a bounce accent; 00:03.281–00:03.750 the hands return to her sides.
Technical peak: the crossed-foot statue is clearly readable, especially through the still window that begins at 00:00.938. Inertia: after the pop back at 00:02.813, the free foot and any hem rebound once. Recovery order: the crossing foot returns and the stance opens first, then the hands come forward to her sides, then the bounce is fully back.
Camera: the pull-back is already in progress at 00:00.000; feet are clearly in frame by 00:00.938 so the statue can be read; the full-body frame arrives and plants at 00:03.750. Body stillness and the opening of the shot happen together during 00:00.938–00:02.813; the plant at 00:03.750 coincides with the hands finishing at her sides.
Music trigger: this breath phrase covers the last of the chorus and the tag downbeat at 00:02.500, which falls inside the statue hold.

00:03.750–00:05.625 — HAND ON HIP, TWO POKES TO THE LENS (4 beats)
Action state: open stance, hands just arrived at her sides, bounce going, camera already planted in full body.
Force source: weight settles slightly onto the left leg so the right hand can leave the side; the poking arm is a compact, shoulder-width motion, not a long lunge.
Entry path: the left hand comes to her left hip; the right arm lifts and the index finger aims at the camera.
Beat-by-beat: 00:03.750 the left hand arrives on the hip; 00:04.219 the right index finger pokes once toward the camera; 00:04.688 a second poke, her head tilting with wink timing; 00:05.156–00:05.625 the poking hand retracts, the left hand staying on the hip.
Technical peak at 00:04.688: the second poke and the wink land together, aimed at the planted lens. Inertia: the finger and wrist rebound slightly after each poke. Recovery order: the poking arm retracts first; the hip hand stays as the exit state of this chain.
Camera geometry: the camera is already planted. It does not push, dodge, or follow the finger. The choreography comes toward the lens. Body peaks at 00:04.219 and 00:04.688 are the composition peaks of this static full-body frame.
Music trigger: early tag groove, between the 00:02.500 tag downbeat and the 00:06.250 accent.

00:05.625–00:09.375 — OPEN ARMS, DEEP BOW, RISE, END POSE (8 beats)
Action state: left hand still on her hip, right hand just retracted, open stance, bounce going.
Force source: both feet take even weight; the bow folds from the hips with a controlled spine, not a collapse; the rise presses back up through both legs.
Entry path: the hip hand releases and both arms open halfway out to her sides.
Beat-by-beat: 00:05.625–00:06.094 both arms open halfway to the sides; 00:06.094–00:06.563 the upper body folds forward into a deep bow, head lowering; 00:06.563–00:07.500 she holds the bow in one written stillness — two beats, no extra arm motion, only the smallest leftover sway in hair or fabric; 00:07.500–00:07.969 she rises back to standing; 00:07.969–00:08.438 the hands fold together in front of her abdomen; 00:08.438–00:09.375 she stands still in the end pose, bounce gone, smile held, eyes on the lens.
Technical peak at 00:06.563: the deep bow is complete, coinciding with the approach to the 00:06.250 tag accent and the start of the hold. Inertia: hair and any loose fabric fall forward on the bow and return late on the rise. Recovery order: legs straighten first, head follows, hands fold at the abdomen last, then everything freezes.
Camera: remains fully static and full-body, so the bow, the rise, and the feet all stay readable. Body peak at 00:06.563 and the later freeze at 00:08.438 happen inside the already-planted frame. The static camera is the ending signal.
Music trigger: bow initiation at 00:05.625, hold across 00:06.250–00:07.500, rise toward the last bar, end pose in place before the final button.

00:09.375–00:10.000 — FROZEN ENDING ON THE FINAL BUTTON
The end pose already begun at 00:08.438 holds frozen through 00:10.000: standing, facing the camera, hands folded in front of her abdomen, a held smile, no bounce, no new gesture. The BGM's final button lands at 00:09.062 and carries to the cut. The clip cuts off hard at 00:10.000, with no fade-out, on this frozen close.

END STATE / EDITORIAL HOOK:
This is the close of the piece. She is standing still, front-on, hands folded at her abdomen, smile held, gaze on the lens, frozen at the cut. No unfinished movement is required after this segment.

overall_soundscape:
If an audio file is supplied, use it unchanged and add no extra sound. If no audio file is supplied: a quiet indoor performance-space tone under the music, with soft foot sounds on the bounce and the stance pop, and light fabric or hair movement on the bow and the rise. No applause, no crowd, no dialogue. Near 00:10.000 the music buttons off; do not add a clap-out or fade.

non_diegetic_music:
All dance motion is driven by this BGM. 128 BPM cute J-pop / K-pop idol track, the 20.000–30.000 slice: chorus tail into the tag at local 00:02.500, tag accents at 00:02.500 and 00:06.250, last bar downbeat at 00:08.125, final freeze-button 00:09.062–00:10.000. Tighter hook repeat, then a short held hit, no long fade. If an audio file of this slice is supplied, it is the sole music source — do not restart, remix, retime, extend, replace, or add music. If none is supplied, generate exactly this 10.000-second slice and cut it off hard at 00:10.000 with no fade.
```

---

## Pre-generation self-check (library chapter 0, all 10 items)

Checked against the three paste-ready prompts above before delivery. Any item that had failed would have been rewritten first; all ten pass.

1. **Camera flow — PASS.** Each segment has one main camera move that serves the dance, not a decorative tour. Segment 1: short arc into dead-front, started on the release of the opening arm sweep, arriving before the V-jump. Segment 2: retreat to clear the spin, then push-in on the landing, arriving before the hero lock. Segment 3: pull-back to full body so the statue feet, the pokes, and the bow all read, then a static hold as the termination signal. Cuts, if any, are editorial between segments, on hooks, not mid-action inside a job.

2. **Physical camera — PASS.** Every segment states a real physical camera, waist height, in front of her, lens pointing moderately upward, floor as the lower plane, hidden from the image, with placement, height, distance, optical axis, spatial result, movement path, and a lock. No degree language. No “low-angle shot” as a named effect. No crop or digital zoom.

3. **Action library — PASS.** All featured chains are from chapter A, with A1 as the sustained groove in every segment. Sequence: A13, A2, A3, A6, A7, A9, A14, A21, A11, A23. The one hero is from chapter G (ACCENT/SIGNATURE, HERO-08), realized through A14, not an invented trick. This is a dance, not a set of static poses.

4. **Action and camera share one timecode — PASS.** Local clocks start at 00:00.000 in every segment. Each onset used as a body peak is also written as a camera response time (plant, arrival, or composition peak). Camera blocks name the same timestamps as the chains.

5. **Action peaks — PASS.** Written and synced: 00:00.938 arm-open (Seg 1), 00:02.813 shrug, 00:03.750 hold, 00:05.625 punch gather, 00:08.438 V-and-tiptoes; 00:00.469 side-point, 00:03.750 spin completion, 00:06.875 heart lock, 00:08.750 hero release (Seg 2); 00:00.938 statue readable, 00:04.688 second poke and wink, 00:06.563 bow completion, 00:08.438 end freeze (Seg 3).

6. **Rhythm and continuity — PASS.** 128 BPM grid, beat 0.469s, bar 1.875s. Weight transfers are named (both forefeet, left-leg support for A7 and the spin axis, left support for the crossed-foot statue). Adjacent chains use exit state as the next entry. No casual walking to change position. Stillness is written on specific downbeats (Seg 1 at 00:03.750, Seg 2 hero lock at 00:06.875, Seg 3 statue and bow holds, plus the final freeze).

7. **Transition hooks — PASS.** Seg 1 ends mid-motion: stance reopening, weight loading onto the left leg, right side preloading to extend. Seg 2 starts from that same preload and ends with palms together at the chest, bounce still going. Seg 3 starts from that gathered bounce. Seg 3 is the close, so it ends in a written frozen bow-rise pose instead of an unfinished hook.

8. **Each segment is self-contained — PASS.** Identity rules, Picture 1 grant/deny, single dancer, empty hands, one location, 9:16, 10.000s, local clock, three layers, physical camera, BGM description, and the instruction that motion is driven by this BGM are repeated inside every prompt. There is no “see rules below” block that a single pasted segment would lose.

9. **Visual consistency — PASS.** Picture 1 is the only visual authority for identity, outfit, hair, and location. Appearance is never re-described. Pose inheritance from Picture 1 is denied. Background drift, wardrobe changes, and extra people are forbidden in every segment.

10. **Final error check — PASS.** One dancer only. Hands empty. One location. No meaningless extra camera moves. Chains are not the same gesture repeated the same way. Stillness is deliberate and timed. One spin only (A9 in Segment 2). One hero only (A14 in Segment 2). Ten chain elements are written into each chain (state, force source, entry path, beat-by-beat change, technical peak, inertia, recovery order, body/costume physics, camera geometry, music trigger). Time-window capacity was checked before packing the phrases:

- 2-beat windows (0.938s) hold one short complete chain: A13, A7, A9, or a recovery/prep, not a compound list.
- 4-beat windows (1.875s) hold one clear compound phrase: A2, A3, A6, A11.
- 8-beat windows (3.750s) hold A14, A21, or A23, including their holds.
- The spin has a 2-beat axis prep, a 2-beat rotation, and a 1.250s landing recovery, so it is not crammed into a half-second.
- The hero lock is a still shape, not a second technical trick inside the same short window.

**Spin budget:** 1 of 2 used (A9 once). **Hero count:** 1, in Segment 2, on the chorus. **Density:** idol pacing of 2–3 chains plus a written hold per 8-beat area, not a half-beat list of unrelated moves.

