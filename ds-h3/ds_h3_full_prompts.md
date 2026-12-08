# "Before Dawn" — Demon Slayer Live-Action Short · H3 Prompt Pack (6 × 10.000 s)

**Method:** built strictly with the H3 method in `LoveRain1997/h3-prompt-journal` → `case-studies/2026-10-dance-motion-chain-library/dance-motion-chain-h3.md` Rev.1.11 (Ch.0 usage rules 1–9, Ch.C, Ch.E, Ch.G, Ch.I, Ch.K, plus A23) and the companion cases: `2026-10-camera-movement-discipline-library` (System B), `2026-10-physical-camera-position-library` (System A), `2026-10-advanced-camera-combinations` (NO DEGREE VERSION), `2026-10-classical-wuxia-dance-13-segment`, `2026-10-kanzaki-beach-sword-dance-18-segment` (methodology: prop states, one shot per segment, NO DEGREE LAW), `2026-11-dance-mv-production-skill` (Rev.1.0).

**Format:** 60.000 s total = 6 independent segments × 10.000 s, 16:9 horizontal, photorealistic live-action, one continuous `[Shot 1]` per segment, local time from 00:00.000 in every segment.

**Inputs per segment:** `<Picture 1>` = the cast lineup image (left → right: Tanjiro, Nezuko, Zenitsu, Inosuke). `<Audio 1>` = optional 10.000 s crop of the BGM below (segment N = 00:(N−1)0.000–00:N0.000). If you generate the BGM first, cut it at 10/20/30/40/50 s and feed each crop as that segment's `<Audio 1>`.

**Honesty note (library Ch.0 rule 9 and Production Skill 1.2):** the 96 BPM beat grid is a *designed composition grid*, not onset-measured from a real track. It becomes real only once the BGM is generated to this spec. If a real track is used instead, re-run onset analysis and retime.

**Workflow followed (Production Skill §15 / Kanzaki §Final):** concept → music structure → reference permissions → core actions → action chains and weight → shot size → camera path → prop states → segment function → sound → self-contained prompts → technical self-check → work-level self-check.

---

## 1. Picture reference responsibilities
- `<Picture 1>` locks **only** identity, face, hair, body proportions, costume, accessories and prop **appearance** for the four heroes. The prompts identify each one with two tags (for example "burgundy hair, checkered haori") and never re-describe them (Kanzaki §2.2 "less is more stable").
- `<Picture 1>` does **not** lock pose, on-screen order, background or light. The Taisho street is designed in text and repeated verbatim as WORLD LOCK in every segment (Kanzaki §8 "replaceable scene, one unified space").
- Prop **state** is defined per segment in a PROP STATE block that overrides the picture (Kanzaki §4.2 "don't reset every segment to the reference's initial state").
- The Demon (`<Subject 5>`) is the only text-designed character (segments 3–5).

## 2. BGM prompt (paste into a music generator)
```text
Epic cinematic Japanese period film score titled "Before Dawn", exactly 60.000 seconds, 96 BPM, 4/4 time, no pickup (first downbeat at 0.000 s), 24 bars, mostly D minor and resolving to D major at 50.0 s. Instruments: odaiko and shime-daiko taiko drums, shamisen, koto, shakuhachi, hyoshigi wooden clappers, a temple bell, and a full string orchestra with low brass. Purely instrumental, no vocals, no dialogue.
Structure (bar numbers / seconds):
Bars 1–4 (0.0–10.0) DUSK: solo shakuhachi melody over a gentle koto arpeggio; soft odaiko on the 0.0 and 2.5 downbeats; one sharp shamisen pluck at 3.75 and a low string drone entering; hyoshigi clap at 5.0; koto harmonic at 6.875; taiko and a rising string swell at 7.5.
Bars 5–8 (10.0–20.0) LANTERNS: a tender koto "Nezuko theme" over warm strings, soft shime-daiko on beats 2 and 4; soft taiko at 11.875; koto glissando at 12.5; strings crescendo from 13.75 to a warm peak at 15.0; koto harmonic at 15.625; shime-daiko accent at 17.5; sudden low string tremolo and a sharp shamisen pluck at 19.375.
Bars 9–12 (20.0–30.0) AMBUSH: low strings and brass hit at 20.0, then a driving eighth-note string ostinato; rising whoosh at 21.25; big odaiko hit at 22.5; metallic shamisen slap with a steel ring at 23.75; nervous pizzicato flurry at 25.0; taiko roll from 26.25 into a full-ensemble hit at 27.5; tension drone with heartbeat taiko on every beat, building to 29.375.
Bars 13–16 (30.0–40.0) BATTLE: taiko on every beat, shamisen driving eighth notes, string ostinato, brass; full-ensemble downbeat at 30.0; cymbal and water-swell at 31.875; shamisen stab at 33.125; taiko and brass hit at 35.0; taiko roll from 36.25 into a full-ensemble hit at 37.5; everything cuts out at 39.375 except one high held string note.
Bars 17–20 (40.0–50.0) THUNDERCLAP: near silence, a high sustained string harmonic with soft heartbeat taiko at 40.0, 41.25, 42.5 and 43.75; complete silence from 44.375; a massive taiko, cymbal and brass hit with a thunder crack at 45.0; a descending koto line over mournful strings from 46.25; a crisp click accent at 47.5; a single temple bell strike at 48.125; a soft shakuhachi breath at 49.375.
Bars 21–24 (50.0–60.0) DAWN: soft taiko at 50.0 and a koto arpeggio; shakuhachi lullaby phrase from 51.875; hyoshigi clack at 54.375; a full string swell modulating to D major at 55.0 (sunrise); taiko and full ensemble at 57.5; a final sustained D-major chord struck at 59.375 and ringing out to 60.0. Clean ending, no fade-in, nothing quiet or empty at the start or the end.
```

### Beat grid (96 BPM · beat 0.625 s · bar 2.500 s · phrase 5.000 s · 1 segment = 4 bars = 16 beats)
Local grid used inside every segment: `0.000 D/P · 0.625 · 1.250 · 1.875 · 2.500 D · 3.125 · 3.750 · 4.375 · 5.000 D/P · 5.625 · 6.250 · 6.875 · 7.500 D · 8.125 · 8.750 · 9.375` (D = bar downbeat, P = phrase start). Every action and camera timestamp in the pack sits on this grid (machine-checked).

| Seg | Bars | Global window | Downbeats (global s) | Phrase starts | Key accents (local s → body/camera) |
|---|---|---|---|---|---|
| 1 | 1–4 | 00.000–10.000 | 0.0 / 2.5 / 5.0 / 7.5 | 0.0, 5.0 | 3.750 scent head-snap · 5.000 hilt grip · 6.875 box touch · 9.375 step (camera stop 3.125) |
| 2 | 5–8 | 10.000–20.000 | 10.0 / 12.5 / 15.0 / 17.5 | 10.0, 15.0 | 1.875 box down · 2.500 door · 5.000 full height = camera eye level · 5.625 pat · 9.375 alert |
| 3 | 9–12 | 20.000–30.000 | 20.0 / 22.5 / 25.0 / 27.5 | 20.0, 25.0 | 2.500 demon lands · 3.750 draw · 5.000 Zenitsu · 6.250 Inosuke (occlusion) · 7.500 standoff = camera lock |
| 4 | 13–16 | 30.000–40.000 | 30.0 / 32.5 / 35.0 / 37.5 | 30.0, 35.0 | 1.875 Water Surface Slash · 5.000 kick impact · 7.500 cross slash · 8.125 camera stop · 9.375 Zenitsu sleeps |
| 5 | 17–20 | 40.000–50.000 | 40.0 / 42.5 / 45.0 / 47.5 | 40.0, 45.0 | 4.375 silence · 5.000 Thunderclap and Flash = whip pan · 6.250 head off · 7.500/8.125 sheath clicks · 8.125 bow |
| 6 | 21–24 | 50.000–60.000 | 50.0 / 52.5 / 55.0 / 57.5 | 50.0, 55.0 | 1.250 box down · 4.375 door shut · 5.000 SUNRISE · 7.500 walk-off · 9.375 final chord |

## 3. Whole-film prop-state ledger (Kanzaki §4: appearance rules ≠ state rules)
| Prop | Seg 1 | Seg 2 | Seg 3 | Seg 4 | Seg 5 | Seg 6 |
|---|---|---|---|---|---|---|
| Tanjiro katana | SHEATHED (hand on hilt 05.000) | SHEATHED | SHEATHED → **DRAW 03.750–04.375** → DRAWN, empty sheath | DRAWN all, empty sheath | DRAWN → **sheathed 07.500–08.125** | SHEATHED |
| Wooden box | ON BACK, CLOSED, Nezuko inside | back → ground 01.875 → OPEN 02.500 → Nezuko out → SHUT 06.875 → back 07.500 (empty) | ON BACK, CLOSED, empty | ON BACK, CLOSED, empty | ON BACK, CLOSED, empty | back → ground 01.250 → OPEN 01.875 → Nezuko in 03.750 → SHUT 04.375 → back 05.625 (Nezuko inside) |
| Zenitsu katana | — | — | SHEATHED | SHEATHED (hand to hilt 09.375) | SHEATHED → **draw-cut 05.000** → **re-sheathed 07.500** | SHEATHED |
| Inosuke 2 katanas | — | — | both in hands | both in hands | both lowered | both lowered |
| Nezuko muzzle | (inside box) | ON | ON | ON | ON | ON (inside box from 03.750) |
| Sunlight | setting sun (Nezuko boxed) | none | none | none | none | **sun only at 05.000, after door shut 04.375** |

Exit = entry check: S1 out (sheathed, box on back closed) = S2 in ✔ · S2 out (sheathed, box on back closed empty) = S3 in ✔ · S3 out (DRAWN, box on back) = S4 in ✔ · S4 out (Tanjiro DRAWN, Zenitsu sheathed) = S5 in ✔ · S5 out (both sheathed, box on back) = S6 in ✔

## 4. Segment index
| Seg | Global | Title | Story beat | One main camera behavior | Hero |
|---|---|---|---|---|---|
| 1 | 00.000–10.000 | Scent at Sunset | Tanjiro walks home down the sunset street carrying Nezuko in the box, catches a demon's scent, grips his sword hilt and touches the box to reassure her. | PULL-BACK (reverse follow) → HERO LOCK | — |
| 2 | 10.000–20.000 | Lantern Night: She Wakes | Night has fallen. Tanjiro sets the box down, Nezuko crawls out at child size and grows to full size, he pats her head, re-shoulders the empty box, and they walk on until he senses something on the rooftops. | RISE (low start → body rise → eye level) → HERO LOCK | Nezuko emerges and grows (LINE family, 02.500–05.000) |
| 3 | 20.000–30.000 | Rooftop Ambush | A grey demon crouches on a rooftop and leaps down into the street. Tanjiro shields Nezuko and draws his sword; Zenitsu stumbles in terrified; Inosuke charges out of an alley; all four face the demon in a standoff. | WRAP (walk around the group's right side to a side position) → HERO LOCK | —  (setup; the demon's leap is an AIR chain) |
| 4 | 30.000–40.000 | Water, Kick, Fangs | The demon pounces; Tanjiro meets it with Water Breathing, First Form: Water Surface Slash; Nezuko lands a spinning kick; Inosuke hits it with a dual cross slash; the demon is driven to one knee and Zenitsu, at the edge of the fight, faints asleep on his feet. | TRACK (sideways travel along the street, side position) → HERO LOCK | Water Surface Slash (~51%), Nezuko's spinning kick (the film's only full turn) |
| 5 | 40.000–50.000 | Thunderclap and Flash | Asleep, Zenitsu sinks into his draw stance and unleashes Thunder Breathing, First Form: Thunderclap and Flash — a lightning dash that beheads the demon cleanly. The demon crumbles to ash; Tanjiro sheathes his sword and bows to it with respect. | HERO LOCK with one action-triggered WHIP PAN | Thunderclap and Flash (05.000 = 45 s / 75%) |
| 6 | 50.000–60.000 | Before the Sun | Before sunrise, Nezuko shrinks and climbs back into the box; the door slides shut; only then does the sun rise. Tanjiro shoulders the box and the three swordsmen walk into the sunrise together. | STATIC HERO LOCK (zero movement = the film's ending signal) | Sunrise walk-off (final lock, ~95%) |

Hero distribution (G5 says 2–4 per piece): Nezuko's growth ~15 s (25%) · Water Surface Slash ~32 s (53%) · Thunderclap and Flash 45.0 s (75%) · sunrise walk-off ~57 s (95%). Rotation budget (0.4 / Production Skill 4.7): **one** full body turn in the whole film (Nezuko's kick, Seg 4).

---

## 5. H3 copy-ready prompts (each one is complete; paste it alone with `<Picture 1>` and its optional `<Audio 1>`)

### SEG01 — 10.000s | Global 00.000–10.000 | Bars 1–4 | Scent at Sunset
- **Story:** Tanjiro walks home down the sunset street carrying Nezuko in the box, catches a demon's scent, grips his sword hilt and touches the box to reassure her.
- **Main camera behavior:** PULL-BACK (reverse follow) → HERO LOCK
- **Hero:** —
- **Library sections / chain IDs used:**
- **Ch.0 rules:** 0.1 three-layer structure (sustained = breathing/stride), 0.2 entry/exit-state stitching, 0.4 explicit stillness (05.000–06.250 hold), 0.6 ten-element chains (Chains A–E), 0.7 action×camera 1:1 sync (camera stops on the 03.125 foot-plant), 0.8 ten-item self-check, 0.9 time-window capacity (0.625 s accents / 1.25–2.5 s phrases).
- **Ch.E:** E1#4 frame arrives before the hit (waist-up frame already holds the hilt before 05.000); E1#6 lock the camera and let the subject walk into the lens (09.375 step); E1#10 + E5/E6-appendix physical camera writing, no angle words; E2 "solo pose → Static".
- **Ch.I:** I.0 hidden-camera baseline, I.2 slight-low (lens at chest height below the eyes), I.22 perspective response, I.24 8-element shot structure, I.25 define the conditions, not the effect.
- **Chains (adapted for story acting):** C1 lift-and-sink breath engine (sustained layer); C6 traveling-step chain (steady stride, upper body level); K144 "big pose locked, only face and breath move" (hilt-grip hold); E9#3 contact accent (palm on box).
- **Camera libraries:** System B lexicon PULL-BACK + HERO LOCK, PART 4 five-piece camera block; Advanced Combination 02 shot 4 (reverse follow) + Combination 10 (hero lock; the camera answers, never initiates).
- **Case rules:** Kanzaki: weapon state anchor per segment + NO DEGREE LAW + one [Shot 1] per segment; Wuxia-13: local time from 0.000, self-contained, BEAT GRID block, weapon-state hard lock; Production Skill: 0.3 ten principles, 4.2–4.5, 8.2 tags, 8.6–8.7 self-containment, 9.4 internal structure, 12.1 checklist.

**Copy-ready H3 prompt:**
```text
Create exactly 10.000 seconds of horizontal 16:9 photorealistic live-action cinematic short-film footage. This is Segment 1 of 6 of the Demon Slayer live-action short film "Before Dawn" — "Scent at Sunset". The segment clock starts at 00:00.000 and ends at 00:10.000; every timestamp below is LOCAL to this segment. Time of day in this segment: sunset — a low orange sun at the WESTERN end of the street behind Tanjiro, long shadows stretching east toward the camera; at 00:08.750 the sun sinks behind the rooftops and the light turns blue dusk.

subject_definitions:
<Subject 1> = Tanjiro Kamado — the LEFTMOST figure in <Picture 1> (identification tags only: burgundy hair, green-and-black checkered haori).
<Subject 2> = Nezuko Kamado — SECOND FROM LEFT in <Picture 1> (identification tags only: bamboo muzzle, pink kimono).
<Subject 3> = Zenitsu Agatsuma — THIRD FROM LEFT in <Picture 1> (identification tags only: yellow hair, yellow-orange triangle-pattern haori).
<Subject 4> = Inosuke Hashibira — RIGHTMOST figure in <Picture 1> (identification tags only: boar-head mask, two jagged katanas).
No demon is visible in this segment.
All appearance (face, hair, body proportions, costume, accessories, prop design) comes ONLY from <Picture 1>. The text never redesigns them; it only identifies each subject and states position, action and prop state. Never merge identities, swap costumes, mirror a costume onto another subject, or duplicate a subject.

REFERENCE ROLES:
<Picture 1> = cast-lineup reference (left to right: Tanjiro, Nezuko, Zenitsu, Inosuke). It is the sole authority for identity, face, hairstyle, body proportions, costume, accessories and the APPEARANCE of every prop (Tanjiro's black-bladed katana and its sheath, Tanjiro's wooden carrying box with its small sliding door and shoulder straps, Nezuko's bamboo muzzle, Zenitsu's katana, Inosuke's two jagged katanas). <Picture 1> does NOT define pose, on-screen order, camera placement, background or lighting — those are written below. Prop STATE (sheathed/drawn, on back/on ground, open/closed) is defined only by the PROP STATE block of this segment, which overrides whatever state <Picture 1> shows.
<Audio 1> (if supplied) = the 10.000-second crop of the film score for this segment; it is the final timing authority and is used unchanged. If no audio is supplied, generate exactly the score described in non_diegetic_music.

summary:
Tanjiro walks home down the sunset street carrying Nezuko in the box, catches a demon's scent, grips his sword hilt and touches the box to reassure her. One continuous 10.000-second take; pure score, no dialogue.

retention_analysis:
<Subject 1>–<Subject 4> (all frames they appear in): fully_preserved from <Picture 1> — same faces, hair, body proportions, costumes, accessories and prop appearance; no redesign, costume drift, identity blending or duplicates.
World: fully_preserved — the same Taisho-era street (WORLD LOCK); only the time of day written for this segment.
Prop states: exactly as the PROP STATE block of this segment, overriding any state shown in <Picture 1>.
<Audio 1>: if supplied, fully_copy, unchanged, 10.000 s.

integrated_multimodal_description:
CAST LOCK — Visible in this segment: exactly ONE person — <Subject 1> Tanjiro. Nezuko is hidden inside the closed box and is NOT visible. Zenitsu, Inosuke and the Demon do not appear. No villagers, no crowd.

WORLD LOCK (identical in all six segments):
One continuous Taisho-era (early 1920s) Japanese town street: a straight packed-earth road; two-story dark-timber machiya houses with wooden lattice fronts and grey tiled roofs on both sides; red-and-white paper lanterns hanging from the eaves; one wooden telegraph pole on the right side; narrow alleys between houses. The street runs east–west and its eastern end opens to a low horizon. The geography, buildings and lanterns never change; only the time of day changes between segments. No modern objects, no cars, no electric signs.
Time of day for this segment: sunset — a low orange sun at the WESTERN end of the street behind Tanjiro, long shadows stretching east toward the camera; at 00:08.750 the sun sinks behind the rooftops and the light turns blue dusk.

CANON LOCK (Demon Slayer, kept accurate in every segment):
Nezuko is a demon: direct sunlight would kill her, so she is never in direct sunlight; she travels inside Tanjiro's wooden box by day and changes body size as a smooth physical shrink/grow (child-size to full-size and back). Her bamboo muzzle stays on in every frame; she never holds a weapon; she fights only with kicks. Zenitsu uses Thunder Breathing only while asleep, eyes closed. Tanjiro's Water Breathing is shown as a stylized ribbon of clear flowing water trailing the blade, collapsing into falling droplets. Inosuke fights with two jagged katanas at once. A beheaded demon crumbles into grey ash and embers. No blood, no gore, no exposed flesh wounds anywhere in the film. Tanjiro treats even a defeated demon with compassion.

PROP STATE — SEGMENT 1 (holds from the first frame to the last; nothing changes state):
• Tanjiro's katana: SHEATHED at his left hip for the entire segment. At 00:05.000 his right hand grips the hilt and his left thumb rests on the guard, but the blade NEVER leaves the sheath. One sword, one sheath.
• Wooden box: ON HIS BACK, carried by its shoulder straps, sliding door CLOSED, Nezuko inside (not visible). It never touches the ground in this segment.
• No other props.

ACTION LAW (every chain below is written with ten elements):
State → Force source (support foot, center of mass) → Entry path → Beat-by-beat dynamics → one Technical peak → Inertia carry-through → Recovery order → Body/costume physics → Camera geometry → Music trigger. Each time window holds only what it can physically complete (0.3–0.6 s = one sharp accent; 0.6–1.2 s = one short chain; 1.2–2.5 s = one compound phrase; longer = a staged hero action). Every action reaches a visible completion moment and hands its end state to the next action. Forbidden fillers: looping sways, repeated shrugs, idle standing, slow walking used to reach a pose, repeated identical gestures. Stillness happens only where written, on the written beat.

CAMERA LAW:
PHYSICAL CAMERA BASELINE — the viewpoint comes from one real physical camera operated by an unseen person standing in the real street. The camera, operator, rails, cranes and any equipment are never visible. One continuous take, [Shot 1], for the full 10.000 seconds: no internal cut, no split screen, no digital zoom, no digital rotation, no crop-simulated perspective. Camera position is defined only by real distance, real height, which side of the subjects it stands on, and which body part the lens is aimed at — never by angle numbers. All enlargement comes from real distance changes. The camera moves only when a written subject action triggers it, on the same time-code as that action: camera start = action start, framing peak = action peak, camera settle = action recovery. No orbiting, no random handheld shake, no camera bob on footfalls, no reframing after every accent.

MUSIC GRID:
Score tempo 96 BPM, 4/4. Beat = 0.625 s; bar = 2.500 s; phrase (2 bars) = 5.000 s; each segment = exactly 4 bars = 16 beats = 10.000 s. This segment = bars 1–4 of the 24-bar, 60-second score; its first downbeat lands at 00:00.000 (no pickup). This is a designed composition grid, not a measured song; if <Audio 1> is supplied, its real accents win.
Local beat grid (seconds): 0.000 DOWNBEAT/PHRASE · 0.625 · 1.250 · 1.875 · 2.500 DOWNBEAT · 3.125 · 3.750 · 4.375 · 5.000 DOWNBEAT/PHRASE · 5.625 · 6.250 · 6.875 · 7.500 DOWNBEAT · 8.125 · 8.750 · 9.375 · (10.000 = downbeat of the next segment).

THREE-LAYER STRUCTURE:
• Sustained layer: Tanjiro's steady breathing (chest rises on every downbeat) and an even walking stride that lands one footfall per beat until he stops.
• Chain layer: CHAIN A walk → CHAIN B scent-catch → CHAIN C hilt-grip → CHAIN D box-touch → CHAIN E decisive step.
• Micro-expression layer: eyes narrow on the scent, softening of the face when he touches the box, earrings swinging on the head turns.

ACTION CHAINS — LOCAL TIME:
CHAIN A — Homeward walk (00:00.000–00:02.500)
1 State: already mid-stride in the center of the street walking east toward the camera, left hand holding the left box strap at chest height, right arm swinging loosely.
2 Force: weight rolls heel-to-toe; each push comes from the rear foot; the box's weight keeps his torso slightly forward.
3 Entry: no start-up — the stride is already running at frame 1.
4 Beats: footfalls land on 0.000 (left), 0.625 (right), 1.250 (left), 1.875 (right), 2.500 (left).
5 Peak: the left footfall on the 2.500 downbeat — the box bumps once on his back.
6 Inertia: the box settles a quarter-beat after each footfall; haori hem swings with the stride.
7 Recovery: the stride naturally shortens after 2.500, feeding CHAIN B.
8 Physics: backlit hair edges glow orange; the haori swings heavier than the hair; dust lifts faintly from each footfall.
9 Camera geometry: framed head-to-knee from the front; the camera retreats at his exact walking speed so his size stays constant.
10 Music trigger: shakuhachi melody over koto; soft taiko on the 0.000 and 2.500 downbeats.

CHAIN B — Scent catch (00:02.500–00:04.375)
1 State: walking, left foot landing at 2.500.
2 Force: the right foot brakes as it plants beside the left at 3.125; his weight settles onto both heels.
3 Entry: stride shortens from 2.500; arms stop swinging.
4 Beats: 3.125 feet planted — stop; 3.125–3.750 chin lifts, nostrils flare, chest expands on one long inhale; 3.750 head snaps toward his left (screen right) at a shadowed alley mouth further down the street; 4.375 eyes narrow and lock.
5 Peak: the head snap at 3.750.
6 Inertia: the hanafuda earrings swing out and settle by 4.375; hair follows the head half a beat late.
7 Recovery: torso turns to follow the head so he faces the alley squarely by 4.375.
8 Physics: the box rocks once forward when he brakes and settles back.
9 Camera geometry: the camera stops retreating exactly when his feet plant at 3.125; from here it is locked.
10 Music trigger: at 3.750 a single shamisen pluck; a low string drone enters.

CHAIN C — Hilt grip (00:04.375–00:06.250)
1 State: standing, facing the alley, arms at his sides.
2 Force: weight sinks into slightly bent knees; the left foot slides back half a step to set a ready stance.
3 Entry: 4.375 the knees bend and the right hand starts across the belly.
4 Beats: 4.375 sink; 5.000 the right hand closes on the hilt at the left hip and the left hand releases the strap to rest its thumb on the guard; 5.000–6.250 he holds the ready stance with two visible breaths (5.000 and 5.625) — written stillness, blade stays fully sheathed.
5 Peak: the grip closing on the hilt at 5.000.
6 Inertia: the haori sleeve swings across and settles by 5.625.
7 Recovery: the hold itself; shoulders stay low and relaxed.
8 Physics: the sheath tilts slightly with the grip but the blade never shows.
9 Camera geometry: locked camera; the waist-up frame already contains the hilt before the grip lands (the frame arrives before the hit).
10 Music trigger: wooden hyoshigi clap on the 5.000 phrase downbeat.

CHAIN D — Reassuring touch (00:06.250–00:08.125)
1 State: ready stance, right hand on hilt.
2 Force: weight stays planted; only the left shoulder rotates.
3 Entry: 6.250 the left hand lifts from the guard and travels up and back over his left shoulder.
4 Beats: 6.875 the left palm lands flat on the side of the box (gentle contact); 6.875–7.500 his head turns back over the left shoulder toward the box, the face softens; 7.500 one small nod.
5 Peak: the palm contact at 6.875.
6 Inertia: the box does not move — the touch is soft; his hair slides over the shoulder with the head turn.
7 Recovery: 8.125 the head turns forward again to the alley, the left hand stays on the box.
8 Physics: the palm presses lightly into the wood grain; the strap creases under the arm.
9 Camera geometry: still locked; the head turn shows his profile to the lens.
10 Music trigger: a single koto harmonic at 6.875; taiko + string swell on the 7.500 downbeat.

CHAIN E — Decisive step (00:08.125–00:10.000)
1 State: right hand on hilt, left hand on box, facing the alley.
2 Force: weight shifts onto the left foot to free the right.
3 Entry: 8.125 the gaze locks forward; 8.750 the sun drops behind the rooftops and the light cools to blue.
4 Beats: 9.375 the right foot steps forward toward the alley and toward the lens; 10.000 the weight is arriving on the right foot.
5 Peak: the forward step at 9.375.
6 Inertia: the box rocks forward once; the haori hem swings forward.
7 Recovery: not completed — the step is still loading at 10.000 (transition hook).
8 Physics: his shadow, long and orange, shortens and fades as the sun goes.
9 Camera geometry: locked camera — he steps toward the lens and grows larger through real distance only.
10 Music trigger: rising string swell into the next downbeat.

[Shot 1]
CAMERA — ONE MAIN BEHAVIOR: PULL-BACK (reverse follow) → HERO LOCK
START POSITION: a real camera stands in the center of the road about 3.0 m in front of Tanjiro, lens at about 125 cm above the ground (his chest height), optical axis aimed at his chest and face; the low sun is behind him, so he is backlit and the street recedes behind him toward the sunset.
PHYSICAL PATH: 00:00.000–00:03.125 the operator walks backward along the street at Tanjiro's exact walking speed, keeping the same head-to-knee framing; 00:02.500–00:03.125 the operator decelerates as his stride shortens and stops when his feet plant at 00:03.125, now about 2.0 m from him. From 00:03.125 to 00:10.000: HERO LOCK — no further camera movement of any kind.
SUBJECT TRIGGER: the backward walk is triggered by his walk (00:00.000); the stop is triggered by his feet planting (00:03.125). His forward step at 00:09.375 brings him toward the lens; the camera does NOT move for it.
END POSITION: center of the road, about 2.0 m in front of where he stopped, lens still about 125 cm high, aimed at his face.
FINAL FRAMING: waist-up, his face in the upper third, right hand on the hilt and left hand on the box visible, the dark alley mouth glowing faintly in blue dusk on screen right behind him; NOT a digital zoom, NOT an eye-level crop.

SHARED ACTION × CAMERA TIMELINE (one time-code for body and camera):
00:00.000–00:02.500 — Tanjiro walks toward camera, footfalls on every beat | camera retreats at the same speed. [taiko 0.000, 2.500]
00:02.500–00:03.125 — stride shortens, feet plant at 3.125 | camera decelerates and stops at 3.125.
00:03.125–00:04.375 — inhale, head snaps toward the alley at 3.750, eyes lock at 4.375 | camera locked. [shamisen pluck 3.750]
00:04.375–00:06.250 — knees sink, right hand grips hilt at 5.000, ready stance held with two breaths | camera locked (frame already holds the hilt). [hyoshigi 5.000]
00:06.250–00:08.125 — left palm to box at 6.875, looks back at the box, small nod at 7.500, looks forward at 8.125 | camera locked. [koto harmonic 6.875, swell 7.500]
00:08.125–00:10.000 — sun drops at 8.750, decisive right-foot step toward the alley at 9.375 | camera locked; he grows through real distance.

END STATE / TRANSITION HOOK:
At 00:10.000 Tanjiro stands in blue dusk, weight arriving on his forward right foot, right hand on the sheathed hilt, left palm on the closed box, eyes locked on the alley at screen right. The next segment opens at night on the same street with him in this same stance.

STYLE AND NEGATIVES:
Photorealistic live-action cinema: real actors in real costumes on a real practical set, natural skin texture, real fabric weight, practical lantern and sky light, natural motion blur only on fast motion, 16:9 horizontal. NOT anime, NOT cel-shaded, NOT 3D render, NOT game CG, no plastic skin, no glowing outlines. No on-screen text, subtitles, logos, watermarks, title cards or UI. No dialogue and no lip-sync: only breaths, footsteps, cloth, steel, environment and the score. No extra people, no crowd, no duplicate characters, no extra limbs or fingers, no blade passing through a body, no weapon duplication, no teleporting, no time-of-day jump inside the segment.

overall_soundscape:
Score dominant. Underneath, very low: his footsteps on packed earth, the box creaking on its straps, one audible inhale at 00:03.125–00:03.750, cloth rustle, distant crows. No dialogue, no voices.

non_diegetic_music:
Bars 1–4 of the score "Before Dawn" (96 BPM, D minor). Solo shakuhachi melody over a gentle koto arpeggio; soft odaiko hits on the 0.000 and 2.500 downbeats; at 3.750 one sharp shamisen pluck and a low string drone enters; at 5.000 a wooden hyoshigi clap; at 6.875 a single koto harmonic; at 7.500 taiko plus a rising string swell that crests into the next segment's downbeat. No restart, no fade-out.
```

**Chapter-0 rule 8 pre-generation self-check, Seg 1:**

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Camera-movement design reviewed (move serves story/action) | PASS | Camera block written as START → PATH → TRIGGER → END → FRAMING; the pull-back exists to show him walking home, the lock exists for the acting beats. |
| 2 | Physical camera position (type/position/height/distance/axis/path) | PASS | Real camera 3.0 m → 2.0 m away, lens at 125 cm, aimed at chest and face; backward path; I.0 hidden-camera baseline. |
| 3 | Action library first, not a static pose collection | PASS | C6 stride, C1 breath, K144 locked pose; every beat is a complete chain, not a static pose. |
| 4 | Action ↔ camera share one absolute time-code (1:1) | PASS | Camera move 00.000–03.125 is tied to the walk and the 03.125 plant; all accents shared in the timeline. |
| 5 | Action peaks = framing peaks | PASS | Peaks 03.750 / 05.000 / 06.875 / 09.375 are framed in a frame that is already locked. |
| 6 | Rhythm & continuity (on beat, natural weight shifts, no slow-walk filler) | PASS | Footfalls on the beat; the stop eases out of the stride; no slow walk to a pose. |
| 7 | Transition hook at segment end | PASS | Forward step + eyes on the alley → next segment opens in the same stance. |
| 8 | Segment self-contained (global rules + BGM inside) | PASS | All global blocks repeated (subjects, roles, world, canon, props, action/camera laws, grid, style, sound, music). |
| 9 | Visual consistency (Picture 1 identity, world, props) | PASS | <Picture 1> identity only; the street is locked; one person visible. |
| 10 | Final debug (duplicates, extra characters, pointless camera, repetition, needless stillness) | PASS | Checked: no extra people, no Nezuko visible, no drawn blade, no repeated gestures, stillness only where written (05.000–06.250). |

**Rule 9 window-by-window check (10 items):** window capacity ✔ · action completeness ✔ · kinetic causality (support foot → pelvis → torso → arm) ✔ · one main result per window ✔ · hero budget ✔ · music timing (all timestamps on the 0.625 s grid; marked as a designed grid, not measured) ✔ · synced camera (no camera move after an action ends) ✔ · transition entry ✔ · anti-repetition ✔ · checkable after generation ✔.
**Machine checks:** NO-DEGREE words = none · 'orbit' only in negatives = True · timestamps in 0–10 s = True · timestamps on the beat grid = True · chains = 5, all with 10 elements = True · all global blocks present = True · no "same as above" style cross-references = True · prompt length 16901 chars · condensed version 2455 chars (≤3500 = True).

---

### SEG02 — 10.000s | Global 10.000–20.000 | Bars 5–8 | Lantern Night: She Wakes
- **Story:** Night has fallen. Tanjiro sets the box down, Nezuko crawls out at child size and grows to full size, he pats her head, re-shoulders the empty box, and they walk on until he senses something on the rooftops.
- **Main camera behavior:** RISE (low start → body rise → eye level) → HERO LOCK
- **Hero:** Nezuko emerges and grows (LINE family, 02.500–05.000)
- **Library sections / chain IDs used:**
- **Ch.0:** 0.1, 0.2, 0.6 (Chains A–F, ten elements each), 0.7 (camera rise starts at 03.750 with her rise and peaks at 05.000 with her full height), 0.9 (hero given its own 2.5 s window).
- **Ch.E:** E1#5 + E2 "crouch/rise → pedestal mirror" (when she rises, the camera rises); E3 soft/intimate grammar for the contact beat; E9#3 contact accent (head pat 05.625).
- **Ch.G:** G1 LINE family (weight placement → extension → maximum line → head/eyes → hero lock) used for the growth; G3 technical lock (peak 05.000, inertia 05.000–05.625); G5 Hero placement (~13–15 s of 60 s).
- **Ch.I:** I.4 knee-level start (lens 45 cm), ending at I.1 eye level; I.22 perspective response as they walk away; I.24.
- **Chains:** C1 breath engine; C47 back-walk exit (never looking back); K127 fixed camera, subject recedes and shrinks in frame; E9 contact.
- **Camera libraries:** Advanced Combination 05 LOW FOLLOW → RISE WITH BODY → FACE; System B RISE + HERO LOCK; HEIGHT LAW (height changes only through a real rise).
- **Case rules:** Kanzaki prop-state timeline (box ground/open/shut/back) and appearance-vs-state separation; Wuxia local time; Production Skill 4.8 (rise/growth staged as a complete motion).

**Copy-ready H3 prompt:**
```text
Create exactly 10.000 seconds of horizontal 16:9 photorealistic live-action cinematic short-film footage. This is Segment 2 of 6 of the Demon Slayer live-action short film "Before Dawn" — "Lantern Night: She Wakes". The segment clock starts at 00:00.000 and ends at 00:10.000; every timestamp below is LOCAL to this segment. Time of day in this segment: night — the sun is fully down; warm paper lanterns are lit along the eaves, deep blue sky, moonlight from above.

subject_definitions:
<Subject 1> = Tanjiro Kamado — the LEFTMOST figure in <Picture 1> (identification tags only: burgundy hair, green-and-black checkered haori).
<Subject 2> = Nezuko Kamado — SECOND FROM LEFT in <Picture 1> (identification tags only: bamboo muzzle, pink kimono).
<Subject 3> = Zenitsu Agatsuma — THIRD FROM LEFT in <Picture 1> (identification tags only: yellow hair, yellow-orange triangle-pattern haori).
<Subject 4> = Inosuke Hashibira — RIGHTMOST figure in <Picture 1> (identification tags only: boar-head mask, two jagged katanas).
No demon is visible in this segment.
All appearance (face, hair, body proportions, costume, accessories, prop design) comes ONLY from <Picture 1>. The text never redesigns them; it only identifies each subject and states position, action and prop state. Never merge identities, swap costumes, mirror a costume onto another subject, or duplicate a subject.

REFERENCE ROLES:
<Picture 1> = cast-lineup reference (left to right: Tanjiro, Nezuko, Zenitsu, Inosuke). It is the sole authority for identity, face, hairstyle, body proportions, costume, accessories and the APPEARANCE of every prop (Tanjiro's black-bladed katana and its sheath, Tanjiro's wooden carrying box with its small sliding door and shoulder straps, Nezuko's bamboo muzzle, Zenitsu's katana, Inosuke's two jagged katanas). <Picture 1> does NOT define pose, on-screen order, camera placement, background or lighting — those are written below. Prop STATE (sheathed/drawn, on back/on ground, open/closed) is defined only by the PROP STATE block of this segment, which overrides whatever state <Picture 1> shows.
<Audio 1> (if supplied) = the 10.000-second crop of the film score for this segment; it is the final timing authority and is used unchanged. If no audio is supplied, generate exactly the score described in non_diegetic_music.

summary:
Night has fallen. Tanjiro sets the box down, Nezuko crawls out at child size and grows to full size, he pats her head, re-shoulders the empty box, and they walk on until he senses something on the rooftops. One continuous 10.000-second take; pure score, no dialogue.

retention_analysis:
<Subject 1>–<Subject 4> (all frames they appear in): fully_preserved from <Picture 1> — same faces, hair, body proportions, costumes, accessories and prop appearance; no redesign, costume drift, identity blending or duplicates.
World: fully_preserved — the same Taisho-era street (WORLD LOCK); only the time of day written for this segment.
Prop states: exactly as the PROP STATE block of this segment, overriding any state shown in <Picture 1>.
<Audio 1>: if supplied, fully_copy, unchanged, 10.000 s.

integrated_multimodal_description:
CAST LOCK — Visible in this segment: exactly TWO people — <Subject 1> Tanjiro and <Subject 2> Nezuko. Zenitsu, Inosuke and the Demon do not appear. No villagers, no crowd.

WORLD LOCK (identical in all six segments):
One continuous Taisho-era (early 1920s) Japanese town street: a straight packed-earth road; two-story dark-timber machiya houses with wooden lattice fronts and grey tiled roofs on both sides; red-and-white paper lanterns hanging from the eaves; one wooden telegraph pole on the right side; narrow alleys between houses. The street runs east–west and its eastern end opens to a low horizon. The geography, buildings and lanterns never change; only the time of day changes between segments. No modern objects, no cars, no electric signs.
Time of day for this segment: night — the sun is fully down; warm paper lanterns are lit along the eaves, deep blue sky, moonlight from above.

CANON LOCK (Demon Slayer, kept accurate in every segment):
Nezuko is a demon: direct sunlight would kill her, so she is never in direct sunlight; she travels inside Tanjiro's wooden box by day and changes body size as a smooth physical shrink/grow (child-size to full-size and back). Her bamboo muzzle stays on in every frame; she never holds a weapon; she fights only with kicks. Zenitsu uses Thunder Breathing only while asleep, eyes closed. Tanjiro's Water Breathing is shown as a stylized ribbon of clear flowing water trailing the blade, collapsing into falling droplets. Inosuke fights with two jagged katanas at once. A beheaded demon crumbles into grey ash and embers. No blood, no gore, no exposed flesh wounds anywhere in the film. Tanjiro treats even a defeated demon with compassion.

PROP STATE — SEGMENT 2:
• Tanjiro's katana: SHEATHED at his left hip for the entire segment. At 00:00.000 his right hand rests on the hilt and releases it; the blade never leaves the sheath.
• Wooden box: first frame ON HIS BACK, door CLOSED, Nezuko inside → 00:01.875 set ON THE GROUND, door facing the camera → 00:02.500 sliding door OPEN → Nezuko climbs out (box now empty) → 00:06.875 door slid SHUT → 00:07.500 box back ON HIS BACK, CLOSED and EMPTY until the last frame.
• Nezuko: bamboo muzzle ON in every frame; empty hands.

ACTION LAW (every chain below is written with ten elements):
State → Force source (support foot, center of mass) → Entry path → Beat-by-beat dynamics → one Technical peak → Inertia carry-through → Recovery order → Body/costume physics → Camera geometry → Music trigger. Each time window holds only what it can physically complete (0.3–0.6 s = one sharp accent; 0.6–1.2 s = one short chain; 1.2–2.5 s = one compound phrase; longer = a staged hero action). Every action reaches a visible completion moment and hands its end state to the next action. Forbidden fillers: looping sways, repeated shrugs, idle standing, slow walking used to reach a pose, repeated identical gestures. Stillness happens only where written, on the written beat.

CAMERA LAW:
PHYSICAL CAMERA BASELINE — the viewpoint comes from one real physical camera operated by an unseen person standing in the real street. The camera, operator, rails, cranes and any equipment are never visible. One continuous take, [Shot 1], for the full 10.000 seconds: no internal cut, no split screen, no digital zoom, no digital rotation, no crop-simulated perspective. Camera position is defined only by real distance, real height, which side of the subjects it stands on, and which body part the lens is aimed at — never by angle numbers. All enlargement comes from real distance changes. The camera moves only when a written subject action triggers it, on the same time-code as that action: camera start = action start, framing peak = action peak, camera settle = action recovery. No orbiting, no random handheld shake, no camera bob on footfalls, no reframing after every accent.

MUSIC GRID:
Score tempo 96 BPM, 4/4. Beat = 0.625 s; bar = 2.500 s; phrase (2 bars) = 5.000 s; each segment = exactly 4 bars = 16 beats = 10.000 s. This segment = bars 5–8 of the 24-bar, 60-second score; its first downbeat lands at 00:00.000 (no pickup). This is a designed composition grid, not a measured song; if <Audio 1> is supplied, its real accents win.
Local beat grid (seconds): 0.000 DOWNBEAT/PHRASE · 0.625 · 1.250 · 1.875 · 2.500 DOWNBEAT · 3.125 · 3.750 · 4.375 · 5.000 DOWNBEAT/PHRASE · 5.625 · 6.250 · 6.875 · 7.500 DOWNBEAT · 8.125 · 8.750 · 9.375 · (10.000 = downbeat of the next segment).

THREE-LAYER STRUCTURE:
• Sustained layer: lantern flicker and the warm, calm breathing of both siblings; after 07.500 their matched walking stride, one footfall per beat.
• Chain layer: CHAIN A kneel-and-set-down → CHAIN B door → CHAIN C Nezuko emergence and growth (hero) → CHAIN D head pat → CHAIN E re-shoulder → CHAIN F walk and alert.
• Micro-expression layer: Nezuko's slow blink and head-tilt into the pat; Tanjiro's gentle smile; his head snap at the end.

ACTION CHAINS — LOCAL TIME:
CHAIN A — Kneel and set the box down (00:00.000–00:01.875)
1 State: standing in the night street in a ready stance, right hand on the sheathed hilt, left hand on the box.
2 Force: weight shifts onto the left foot; the right knee lowers to the ground.
3 Entry: 0.000 the right hand releases the hilt; the right foot steps back.
4 Beats: 0.625 the right knee touches the earth; 1.250 both shoulders roll forward and the straps slide off; 1.875 the box base lands on the road in front of him, its sliding door facing the camera.
5 Peak: the box landing at 1.875.
6 Inertia: the box rocks once and settles; the haori pools around his knee.
7 Recovery: his hands stay on the box top, steadying it.
8 Physics: straps fall slack on the ground; dust puffs under the box base.
9 Camera geometry: the low camera sees him tower above the box at first, then come down to its level.
10 Music trigger: soft taiko on 1.875.

CHAIN B — Slide the door (00:01.875–00:02.500)
1 State: kneeling behind-left of the box, hands on its top.
2 Force: right arm only; the body stays still.
3 Entry: right hand moves to the small sliding door.
4 Beats: 1.875–2.500 one smooth sideways slide.
5 Peak: door fully open at 2.500.
6 Inertia: the door stops with a soft wooden knock.
7 Recovery: his hand withdraws to his knee.
8 Physics: dark interior of the box visible.
9 Camera geometry: the open doorway is in the center of the low frame.
10 Music trigger: koto glissando landing on the 2.500 downbeat.

CHAIN C — Nezuko emerges and grows — HERO ACTION (00:02.500–00:05.000)
1 State: Nezuko at child size, curled inside the box.
2 Force: her hands push on the door frame; then her legs push from a crouch on the ground.
3 Entry: 2.500 a small hand grips the edge of the doorway.
4 Beats: 3.125 she crawls out head first and sets both feet on the road in a small crouch facing the camera; 3.750 preload — knees deeply bent, hands near the ground; 3.750–4.375 she starts rising and her whole body smoothly grows larger as she rises (one continuous growth, no flash, no cut); 4.375–5.000 the torso unfolds to full height, the long hair lengthens and falls down her back; at the same time Tanjiro rises from his kneel beside her.
5 Peak: 5.000 — she stands fully upright at full size, chin lifting, pink eyes opening toward Tanjiro.
6 Inertia: her hair and haori keep falling and settle by 5.625; the kimono sleeves swing once.
7 Recovery: she rocks onto her heels and stands still, hands loose at her sides.
8 Physics: the costume grows with her as one continuous object; the muzzle stays fixed; hair weight is real.
9 Camera geometry: the camera rises with her, its height matching her eye level as her body grows.
10 Music trigger: string crescendo from 3.750 peaking exactly on the 5.000 phrase downbeat.

CHAIN D — Head pat (00:05.000–00:06.250)
1 State: both standing face to face in profile to the lens, Tanjiro on screen left, Nezuko on screen right.
2 Force: Tanjiro's right shoulder lifts the arm; his feet stay planted.
3 Entry: 5.000 his right hand rises.
4 Beats: 5.625 his palm lands softly on top of her head; she tilts her head into the palm and slowly blinks; 6.250 the hand lifts away.
5 Peak: the soft contact at 5.625.
6 Inertia: her hair compresses under the palm and springs back as he lifts.
7 Recovery: his arm lowers to his side.
8 Physics: real hair compression, no bounce or spring effect.
9 Camera geometry: locked at her eye level; both faces readable.
10 Music trigger: one koto harmonic plus warm strings at 5.625.

CHAIN E — Re-shoulder the empty box (00:06.250–00:07.500)
1 State: Tanjiro standing beside Nezuko; the open, empty box on the road behind her.
2 Force: he bends at the hips and knees toward the box.
3 Entry: 6.250 one step past her to the box.
4 Beats: 6.875 his right hand slides the door shut with a click; 6.875–7.500 he lifts the box by its straps and swings it onto his back; 7.500 the straps settle on his shoulders.
5 Peak: straps landing on the shoulders at 7.500.
6 Inertia: the box bounces once against his back.
7 Recovery: he straightens and turns toward Nezuko.
8 Physics: the empty box is visibly lighter — the swing is quick.
9 Camera geometry: locked.
10 Music trigger: shime-daiko on the 7.500 downbeat.

CHAIN F — Walk and alert (00:07.500–00:10.000)
1 State: both standing, facing the camera.
2 Force: both pivot on the balls of their feet.
3 Entry: 7.500 they turn together away from the camera.
4 Beats: they walk side by side down the lantern street, Nezuko on Tanjiro's right holding his sleeve; footfalls on 8.125, 8.750, 9.375; at 9.375 Tanjiro's head snaps up toward the rooftops on the right side of the street; Nezuko's head follows half a beat later.
5 Peak: the head snap at 9.375.
6 Inertia: their momentum carries one more half step.
7 Recovery: both stop mid-stride at 10.000.
8 Physics: lantern light slides across their backs as they pass under the eaves.
9 Camera geometry: the camera does not follow; they recede through real distance (never looking back at the lens).
10 Music trigger: at 9.375 a sudden low string tremolo and one sharp shamisen pluck.

[Shot 1]
CAMERA — ONE MAIN BEHAVIOR: RISE (low start → body rise → eye level) → HERO LOCK
START POSITION: a real camera about 1.6 m in front of the spot where the box will land, lens about 45 cm above the road (box-door height, near Tanjiro's knee height), optical axis aimed horizontally at the box doorway; at 00:00.000 standing Tanjiro towers above the low lens with the lanterns and night sky above him; the road is close to the lens as a strong lower plane.
PHYSICAL PATH: 00:00.000–00:03.750 the camera holds this low position. 00:03.750–00:05.000 the operator physically raises the camera straight up from about 45 cm to about 150 cm, re-aiming the lens to keep Nezuko's face in the upper-middle of the frame as she grows. 00:05.000–00:10.000 HERO LOCK at about 150 cm.
SUBJECT TRIGGER: the rise starts exactly when Nezuko starts rising and growing (00:03.750) and reaches eye level exactly when she reaches full height (00:05.000). The walk-away at 00:07.500 does NOT move the camera.
END POSITION: same floor spot, about 1.6 m from the box's former position, lens about 150 cm high, aimed down the street.
FINAL FRAMING: the siblings' backs in a medium-wide frame walking away under the lanterns, both heads tilted up toward the roofline on screen right; NOT a crane shot, NOT a digital tilt.

SHARED ACTION × CAMERA TIMELINE:
00:00.000–00:01.875 — Tanjiro releases hilt, kneels (knee down 0.625), sets box down at 1.875 | camera low and still. [taiko 1.875]
00:01.875–00:02.500 — door slides open | camera low and still. [koto glissando 2.500]
00:02.500–00:03.750 — Nezuko's hand appears, she crawls out and crouches small at 3.125 | camera low and still.
00:03.750–00:05.000 — HERO: she rises and grows to full size; Tanjiro rises with her | camera rises with her body, eye level at 5.000. [string crescendo peak 5.000]
00:05.000–00:06.250 — head pat lands 5.625 | camera locked. [koto harmonic 5.625]
00:06.250–00:07.500 — door shut 6.875, box swung onto back 7.500 | camera locked. [shime-daiko 7.500]
00:07.500–00:10.000 — they turn and walk away; head snap toward right rooftops at 9.375 | camera locked, they recede. [tremolo + shamisen 9.375]

END STATE / TRANSITION HOOK:
At 00:10.000 both have stopped mid-stride under the lanterns, heads tilted up toward a rooftop on the right side of the street; Tanjiro's sheathed sword at his hip, the closed empty box on his back, Nezuko at full size at his right. The next segment opens on what they are looking at.

STYLE AND NEGATIVES:
Photorealistic live-action cinema: real actors in real costumes on a real practical set, natural skin texture, real fabric weight, practical lantern and sky light, natural motion blur only on fast motion, 16:9 horizontal. NOT anime, NOT cel-shaded, NOT 3D render, NOT game CG, no plastic skin, no glowing outlines. No on-screen text, subtitles, logos, watermarks, title cards or UI. No dialogue and no lip-sync: only breaths, footsteps, cloth, steel, environment and the score. No extra people, no crowd, no duplicate characters, no extra limbs or fingers, no blade passing through a body, no weapon duplication, no teleporting, no time-of-day jump inside the segment.

overall_soundscape:
Score dominant. Underneath, low: the box base touching earth, the wooden door sliding and clicking, soft cloth rustle during the growth, Nezuko's muffled hum through the muzzle at 00:05.625, footsteps, lantern paper creaking in a light wind. No dialogue.

non_diegetic_music:
Bars 5–8 of "Before Dawn" (96 BPM, D minor turning warm). Koto plays the gentle "Nezuko theme" over warm strings; soft shime-daiko on beats 2 and 4; soft taiko at 1.875; koto glissando landing on 2.500; strings crescendo from 3.750 to a warm peak on the 5.000 phrase downbeat; one koto harmonic at 5.625; shime-daiko accent on 7.500; at 9.375 the warmth cuts to a low string tremolo with one sharp shamisen pluck. No restart, no fade-out.
```

**Chapter-0 rule 8 pre-generation self-check, Seg 2:**

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Camera-movement design reviewed (move serves story/action) | PASS | RISE is the single main move, motivated by the growth; then a lock. |
| 2 | Physical camera position (type/position/height/distance/axis/path) | PASS | Lens 45 cm → 150 cm, 1.6 m away; the height change is a real vertical rise. |
| 3 | Action library first, not a static pose collection | PASS | C1, C47, K127 + LINE hero; every action is a chain with a completion moment. |
| 4 | Action ↔ camera share one absolute time-code (1:1) | PASS | Rise 03.750–05.000 = her rise and growth 03.750–05.000; pat 05.625 is a shared accent. |
| 5 | Action peaks = framing peaks | PASS | Full-height peak 05.000 = camera reaches eye level 05.000. |
| 6 | Rhythm & continuity (on beat, natural weight shifts, no slow-walk filler) | PASS | Kneel → door → growth → pat → re-shoulder → walk, each window 0.625–2.5 s; no filler. |
| 7 | Transition hook at segment end | PASS | Head snap to the right rooftop at 09.375 → next segment opens on the rooftop demon. |
| 8 | Segment self-contained (global rules + BGM inside) | PASS | All global blocks repeated. |
| 9 | Visual consistency (Picture 1 identity, world, props) | PASS | Only two characters; the box state changes are explicit; the muzzle stays on. |
| 10 | Final debug (duplicates, extra characters, pointless camera, repetition, needless stillness) | PASS | No duplicate Nezuko, no flash or morph cut, the growth is one continuous process, no idle standing. |

**Rule 9 window-by-window check (10 items):** window capacity ✔ · action completeness ✔ · kinetic causality (support foot → pelvis → torso → arm) ✔ · one main result per window ✔ · hero budget ✔ · music timing (all timestamps on the 0.625 s grid; marked as a designed grid, not measured) ✔ · synced camera (no camera move after an action ends) ✔ · transition entry ✔ · anti-repetition ✔ · checkable after generation ✔.
**Machine checks:** NO-DEGREE words = none · 'orbit' only in negatives = True · timestamps in 0–10 s = True · timestamps on the beat grid = True · chains = 6, all with 10 elements = True · all global blocks present = True · no "same as above" style cross-references = True · prompt length 17134 chars · condensed version 2577 chars (≤3500 = True).

---

### SEG03 — 10.000s | Global 20.000–30.000 | Bars 9–12 | Rooftop Ambush
- **Story:** A grey demon crouches on a rooftop and leaps down into the street. Tanjiro shields Nezuko and draws his sword; Zenitsu stumbles in terrified; Inosuke charges out of an alley; all four face the demon in a standoff.
- **Main camera behavior:** WRAP (walk around the group's right side to a side position) → HERO LOCK
- **Hero:** —  (setup; the demon's leap is an AIR chain)
- **Library sections / chain IDs used:**
- **Ch.0:** 0.1, 0.2, 0.6 (Chains A–G), 0.7 (the wrap starts on Tanjiro's 02.500 step and stops on Inosuke's 07.500 point), 0.9 (draw fitted in one 0.625 s accent window).
- **Ch.E:** E1#3 camera starts on the release (the step after the landing), E1#8 the frame opens up as the group spreads out; E1#10 physical heights; E6#2 occlusion → reveal (Inosuke passing the lens).
- **Ch.G:** G1 AIR family for the demon's leap (preparation → takeoff → air shape → apex → landing → absorption).
- **Ch.I:** I.13/I.17 rear start behind the siblings, I.11 true side position at the end, I.0, I.23 authenticity lock, I.24.
- **Chains:** C49 rooftop-leap chain (crouch-load, push off the eave, apex, landing with knees absorbing); K6 crouch-and-load predatory crouch (demon on the roof); K145 stamp-to-stop (Inosuke's skid); K144 arm-point command (Inosuke's blades pointing); K146 landing into a wide stance.
- **Camera libraries:** System B WRAP / OCCLUSION / REVEAL / HERO LOCK; SIDE-CHANGE LAW; Advanced Combinations 01 (side travel → shoulder pass) and 06 (arm occlusion → reveal).
- **Case rules:** Kanzaki: a single scheduled draw window, then the EMPTY sheath only, never two blades; Wuxia weapon lock; Production Skill 3.12 (multi-person blocking) and 6.2 (segment-to-segment hooks).

**Copy-ready H3 prompt:**
```text
Create exactly 10.000 seconds of horizontal 16:9 photorealistic live-action cinematic short-film footage. This is Segment 3 of 6 of the Demon Slayer live-action short film "Before Dawn" — "Rooftop Ambush". The segment clock starts at 00:00.000 and ends at 00:10.000; every timestamp below is LOCAL to this segment. Time of day in this segment: night — lanterns lit, moonlight from above and behind the rooftops.

subject_definitions:
<Subject 1> = Tanjiro Kamado — the LEFTMOST figure in <Picture 1> (identification tags only: burgundy hair, green-and-black checkered haori).
<Subject 2> = Nezuko Kamado — SECOND FROM LEFT in <Picture 1> (identification tags only: bamboo muzzle, pink kimono).
<Subject 3> = Zenitsu Agatsuma — THIRD FROM LEFT in <Picture 1> (identification tags only: yellow hair, yellow-orange triangle-pattern haori).
<Subject 4> = Inosuke Hashibira — RIGHTMOST figure in <Picture 1> (identification tags only: boar-head mask, two jagged katanas).
<Subject 5> = the Demon — NOT in <Picture 1>; the only newly designed character: a gaunt, grey-skinned humanoid demon with glowing red eyes, long black claws and a torn dark kimono. It appears only in segments 3, 4 and 5.
All appearance (face, hair, body proportions, costume, accessories, prop design) comes ONLY from <Picture 1>. The text never redesigns them; it only identifies each subject and states position, action and prop state. Never merge identities, swap costumes, mirror a costume onto another subject, or duplicate a subject.

REFERENCE ROLES:
<Picture 1> = cast-lineup reference (left to right: Tanjiro, Nezuko, Zenitsu, Inosuke). It is the sole authority for identity, face, hairstyle, body proportions, costume, accessories and the APPEARANCE of every prop (Tanjiro's black-bladed katana and its sheath, Tanjiro's wooden carrying box with its small sliding door and shoulder straps, Nezuko's bamboo muzzle, Zenitsu's katana, Inosuke's two jagged katanas). <Picture 1> does NOT define pose, on-screen order, camera placement, background or lighting — those are written below. Prop STATE (sheathed/drawn, on back/on ground, open/closed) is defined only by the PROP STATE block of this segment, which overrides whatever state <Picture 1> shows.
<Audio 1> (if supplied) = the 10.000-second crop of the film score for this segment; it is the final timing authority and is used unchanged. If no audio is supplied, generate exactly the score described in non_diegetic_music.

summary:
A grey demon crouches on a rooftop and leaps down into the street. Tanjiro shields Nezuko and draws his sword; Zenitsu stumbles in terrified; Inosuke charges out of an alley; all four face the demon in a standoff. One continuous 10.000-second take; pure score, no dialogue.

retention_analysis:
<Subject 1>–<Subject 4> (all frames they appear in): fully_preserved from <Picture 1> — same faces, hair, body proportions, costumes, accessories and prop appearance; no redesign, costume drift, identity blending or duplicates. <Subject 5> the Demon: newly designed from text, consistent in every frame.
World: fully_preserved — the same Taisho-era street (WORLD LOCK); only the time of day written for this segment.
Prop states: exactly as the PROP STATE block of this segment, overriding any state shown in <Picture 1>.
<Audio 1>: if supplied, fully_copy, unchanged, 10.000 s.

integrated_multimodal_description:
CAST LOCK — Visible in this segment: exactly FIVE characters — <Subject 1> Tanjiro, <Subject 2> Nezuko, <Subject 3> Zenitsu (enters at 00:05.000), <Subject 4> Inosuke (enters at 00:06.250), <Subject 5> the Demon. No one else.

WORLD LOCK (identical in all six segments):
One continuous Taisho-era (early 1920s) Japanese town street: a straight packed-earth road; two-story dark-timber machiya houses with wooden lattice fronts and grey tiled roofs on both sides; red-and-white paper lanterns hanging from the eaves; one wooden telegraph pole on the right side; narrow alleys between houses. The street runs east–west and its eastern end opens to a low horizon. The geography, buildings and lanterns never change; only the time of day changes between segments. No modern objects, no cars, no electric signs.
Time of day for this segment: night — lanterns lit, moonlight from above and behind the rooftops.

CANON LOCK (Demon Slayer, kept accurate in every segment):
Nezuko is a demon: direct sunlight would kill her, so she is never in direct sunlight; she travels inside Tanjiro's wooden box by day and changes body size as a smooth physical shrink/grow (child-size to full-size and back). Her bamboo muzzle stays on in every frame; she never holds a weapon; she fights only with kicks. Zenitsu uses Thunder Breathing only while asleep, eyes closed. Tanjiro's Water Breathing is shown as a stylized ribbon of clear flowing water trailing the blade, collapsing into falling droplets. Inosuke fights with two jagged katanas at once. A beheaded demon crumbles into grey ash and embers. No blood, no gore, no exposed flesh wounds anywhere in the film. Tanjiro treats even a defeated demon with compassion.

PROP STATE — SEGMENT 3:
• Tanjiro's katana: first frame SHEATHED at his left hip → DRAWN ONCE in one continuous motion during 00:03.750–00:04.375 → from 00:04.375 the single black blade is in his hands and ONLY the EMPTY sheath remains at his left hip until the last frame. Never sheathed again in this segment; never two blades.
• Wooden box: ON TANJIRO'S BACK, door CLOSED, EMPTY, for the whole segment.
• Zenitsu's katana: SHEATHED at his left hip for the whole segment.
• Inosuke's two jagged katanas: one in EACH hand from his first frame to the last.
• Nezuko: muzzle ON, empty hands. Demon: no weapon, only claws.

ACTION LAW (every chain below is written with ten elements):
State → Force source (support foot, center of mass) → Entry path → Beat-by-beat dynamics → one Technical peak → Inertia carry-through → Recovery order → Body/costume physics → Camera geometry → Music trigger. Each time window holds only what it can physically complete (0.3–0.6 s = one sharp accent; 0.6–1.2 s = one short chain; 1.2–2.5 s = one compound phrase; longer = a staged hero action). Every action reaches a visible completion moment and hands its end state to the next action. Forbidden fillers: looping sways, repeated shrugs, idle standing, slow walking used to reach a pose, repeated identical gestures. Stillness happens only where written, on the written beat.

CAMERA LAW:
PHYSICAL CAMERA BASELINE — the viewpoint comes from one real physical camera operated by an unseen person standing in the real street. The camera, operator, rails, cranes and any equipment are never visible. One continuous take, [Shot 1], for the full 10.000 seconds: no internal cut, no split screen, no digital zoom, no digital rotation, no crop-simulated perspective. Camera position is defined only by real distance, real height, which side of the subjects it stands on, and which body part the lens is aimed at — never by angle numbers. All enlargement comes from real distance changes. The camera moves only when a written subject action triggers it, on the same time-code as that action: camera start = action start, framing peak = action peak, camera settle = action recovery. No orbiting, no random handheld shake, no camera bob on footfalls, no reframing after every accent.

MUSIC GRID:
Score tempo 96 BPM, 4/4. Beat = 0.625 s; bar = 2.500 s; phrase (2 bars) = 5.000 s; each segment = exactly 4 bars = 16 beats = 10.000 s. This segment = bars 9–12 of the 24-bar, 60-second score; its first downbeat lands at 00:00.000 (no pickup). This is a designed composition grid, not a measured song; if <Audio 1> is supplied, its real accents win.
Local beat grid (seconds): 0.000 DOWNBEAT/PHRASE · 0.625 · 1.250 · 1.875 · 2.500 DOWNBEAT · 3.125 · 3.750 · 4.375 · 5.000 DOWNBEAT/PHRASE · 5.625 · 6.250 · 6.875 · 7.500 DOWNBEAT · 8.125 · 8.750 · 9.375 · (10.000 = downbeat of the next segment).

THREE-LAYER STRUCTURE:
• Sustained layer: the demon's slow predatory breathing; from 07.500 Tanjiro's Total Concentration breathing — chest expanding on 7.500 and 8.750 with visible breath vapor.
• Chain layer: CHAIN A rooftop crouch → CHAIN B leap and landing → CHAIN C shield → CHAIN D draw → CHAIN E Zenitsu stumble → CHAIN F Inosuke charge → CHAIN G standoff.
• Micro-expression layer: demon's red eyes flaring; Nezuko's eyes sharpening; Zenitsu's chattering teeth; Inosuke's mask thrusting forward.

ACTION CHAINS — LOCAL TIME:
CHAIN A — Rooftop crouch (00:00.000–00:01.250)
1 State: the Demon crouches on the tiled roof edge of a two-story house on the right side of the street ahead of the siblings, palms and claws on the tiles, head low.
2 Force: weight on the balls of both feet and both clawed hands.
3 Entry: already crouched at frame 1.
4 Beats: 0.625 its head lifts and the red eyes catch the light; 1.250 claws scrape the tiles and its weight sinks into the haunches (load).
5 Peak: the eyes lifting at 0.625.
6 Inertia: tile dust trickles down from the scrape.
7 Recovery: the load at 1.250 becomes the takeoff.
8 Physics: the torn kimono hangs still in the windless crouch.
9 Camera geometry: the demon sits in the upper right of the frame above the siblings' silhouettes.
10 Music trigger: low strings/brass hit on 0.000; ostinato begins.

CHAIN B — Leap and landing (00:01.250–00:02.500)
1 State: loaded crouch on the roof edge.
2 Force: both legs extend explosively off the roof edge.
3 Entry: 1.250 takeoff out over the street.
4 Beats: 1.250 takeoff; 1.875 apex in mid-air with limbs spread and claws forward; 2.500 lands on the road about 5 m ahead of the siblings in a three-point crouch (both feet and one clawed hand), knees absorbing.
5 Peak: the landing at 2.500.
6 Inertia: a ring of dust bursts outward along the road; the kimono rags fall a beat after the body.
7 Recovery: it stays low in the crouch, head lifting toward them.
8 Physics: real weight — the road surface cracks slightly under the hand.
9 Camera geometry: the lens re-aims downward from the roof edge to the road with the fall; the camera has not traveled yet.
10 Music trigger: rising whoosh 1.250; big odaiko hit on the 2.500 downbeat.

CHAIN C — Shield (00:02.500–00:03.750)
1 State: Tanjiro and Nezuko standing side by side, Nezuko on his right.
2 Force: Tanjiro drives off his right foot.
3 Entry: 2.500 his left foot steps diagonally forward and across in front of Nezuko.
4 Beats: 3.125 his left forearm sweeps back and touches Nezuko's forearm, guiding her behind his left shoulder; she drops into a low crouch behind him, eyes sharpening; 3.750 his weight settles over the front foot.
5 Peak: the forearm contact at 3.125.
6 Inertia: his haori swings forward and back.
7 Recovery: his right hand travels to the hilt at 3.750.
8 Physics: the box on his back swings with the step.
9 Camera geometry: the step triggers the camera's walk around the right side.
10 Music trigger: string ostinato in eighth notes.

CHAIN D — Draw (00:03.750–00:04.375)
1 State: front-weighted stance, right hand on hilt, left hand on the sheath.
2 Force: the right shoulder pulls forward while the left hand pulls the sheath back.
3 Entry: 3.750 the draw begins.
4 Beats: one continuous draw in a single 0.625 s window.
5 Peak: 4.375 — the black blade fully out, both hands on the hilt, blade in a middle guard pointed at the demon.
6 Inertia: the blade tip settles with a tiny wobble by 5.000.
7 Recovery: the left hand leaves the empty sheath and joins the grip.
8 Physics: one blade; the empty sheath stays at his left hip.
9 Camera geometry: the draw is fully visible in profile as the camera moves around.
10 Music trigger: metallic shamisen slap with a steel ring on 3.750.

CHAIN E — Zenitsu stumbles in (00:05.000–00:06.250)
1 State: Zenitsu running in from the left edge of the street, off balance.
2 Force: his toe catches a stone; momentum throws his torso forward.
3 Entry: 5.000 he enters the frame mid-trip.
4 Beats: 5.000 arms windmill; 5.625 he catches himself on both feet a step behind Nezuko's left; 6.250 hands clutched to his chest, knees knocking, terrified face.
5 Peak: the catch at 5.625.
6 Inertia: his haori flaps forward and settles.
7 Recovery: he stays in a cowering, trembling stance; his sword stays sheathed.
8 Physics: real stumble weight, sandals sliding in the dirt.
9 Camera geometry: he enters on the far side of the group from the moving camera.
10 Music trigger: a nervous pizzicato flurry on 5.000.

CHAIN F — Inosuke charges (00:06.250–00:07.500)
1 State: Inosuke sprinting low out of a narrow alley on the right side of the street, both jagged katanas swept back.
2 Force: driving off his rear foot in a low forward-leaning sprint.
3 Entry: 6.250 he bursts from the alley, passing close in front of the camera.
4 Beats: 6.250 burst; 6.875 he skids to a stop at Tanjiro's right with a dust spray; 7.500 both blades snap forward to point at the demon, his masked head thrust forward.
5 Peak: the blades pointing at 7.500.
6 Inertia: the dust spray drifts past his legs.
7 Recovery: he sinks into a wide crouch.
8 Physics: bare-skin torso catching lantern light, the boar mask fur ruffling from the sprint.
9 Camera geometry: his body briefly blocks the lens as he passes (physical occlusion), then reveals the group.
10 Music trigger: taiko roll from 6.250 into the 7.500 downbeat full-ensemble hit.

CHAIN G — Standoff (00:07.500–00:10.000)
1 State: four heroes in a ragged line facing the demon; the Demon crouched opposite.
2 Force: Tanjiro's weight low and centered; the demon's weight on the front foot.
3 Entry: 7.500 Tanjiro sinks into a low stance, blade held level at waist height.
4 Beats: 7.500 and 8.750 Tanjiro's deep breaths (visible vapor); 8.125 the demon rises from its crouch and spreads its claws with a hiss; 9.375 the demon's weight rocks back into its rear foot (pounce preload) and Tanjiro's rear heel lifts at the same instant.
5 Peak: the mirrored loading at 9.375.
6 Inertia: lantern sway behind them.
7 Recovery: none — the tension is held into the cut.
8 Physics: breath vapor in the cold air; the demon's claws flex.
9 Camera geometry: HERO LOCK in true side profile.
10 Music trigger: after the 7.500 hit, a tension drone with heartbeat taiko on every beat, crescending to 9.375.

[Shot 1]
CAMERA — ONE MAIN BEHAVIOR: WRAP (walk around the right side of the group to a side profile) → HERO LOCK
START POSITION: a real camera about 1.5 m directly behind Tanjiro and Nezuko, between their shoulders, lens about 110 cm above the road, optical axis aimed up the street toward the right-hand roof edge; their backs and the box are dark foreground shapes and the crouching demon sits in the upper right of the frame.
PHYSICAL PATH: 00:00.000–00:02.500 the operator stands still; the lens follows the demon's fall from the roof edge down to the road (re-aim only, no travel). 00:02.500–00:07.500 the operator walks a readable curve around the RIGHT side of the group, staying about 3 m from Tanjiro, keeping the lens aimed at his blade and face; while passing the alley mouth at 00:06.250 Inosuke's body passes close to the lens and briefly blocks it; the operator keeps walking and the group is revealed again. 00:07.500–00:10.000 HERO LOCK.
SUBJECT TRIGGER: the walk starts with Tanjiro's shielding step (00:02.500), carries through his draw (00:03.750–00:04.375), and stops when Inosuke's blades point (00:07.500).
END POSITION: on the right side of the street, about 4 m from the line between heroes and demon, lens about 110 cm high, aimed across the street — a true side position.
FINAL FRAMING: wide full-body side profile: the four heroes on the left half of the frame (Tanjiro in front with blade level), the Demon on the right third, lanterns between them; NOT a digital pan, NOT an orbit.

SHARED ACTION × CAMERA TIMELINE:
00:00.000–00:01.250 — demon on roof, eyes at 0.625, load at 1.250 | camera still behind the siblings. [low hit 0.000]
00:01.250–00:02.500 — leap, apex 1.875, landing 2.500 | lens re-aims down with the fall. [odaiko 2.500]
00:02.500–00:03.750 — Tanjiro's shielding step, forearm contact 3.125 | operator starts walking around the right side.
00:03.750–00:04.375 — the draw, blade out at 4.375 | operator continues the curve. [shamisen slap 3.750]
00:05.000–00:06.250 — Zenitsu stumbles in, catches himself 5.625 | operator continues. [pizzicato 5.000]
00:06.250–00:07.500 — Inosuke bursts out (lens occluded), skids 6.875, blades point 7.500 | operator completes the curve and stops at 7.500. [taiko roll → hit 7.500]
00:07.500–00:10.000 — standoff, breaths 7.500/8.750, demon rises 8.125, mirrored load 9.375 | HERO LOCK. [heartbeat taiko]

END STATE / TRANSITION HOOK:
At 00:10.000, in side profile, the Demon (screen right) is rocked back on its rear foot about to pounce; Tanjiro (screen left, front) is in a low stance with the drawn blade level at his waist and his rear heel lifted; Nezuko crouched behind his left shoulder, Inosuke wide on his right, Zenitsu cowering at the back. The next segment opens with Tanjiro launching from this stance.

STYLE AND NEGATIVES:
Photorealistic live-action cinema: real actors in real costumes on a real practical set, natural skin texture, real fabric weight, practical lantern and sky light, natural motion blur only on fast motion, 16:9 horizontal. NOT anime, NOT cel-shaded, NOT 3D render, NOT game CG, no plastic skin, no glowing outlines. No on-screen text, subtitles, logos, watermarks, title cards or UI. No dialogue and no lip-sync: only breaths, footsteps, cloth, steel, environment and the score. No extra people, no crowd, no duplicate characters, no extra limbs or fingers, no blade passing through a body, no weapon duplication, no teleporting, no time-of-day jump inside the segment.

overall_soundscape:
Score dominant. Underneath: tile scrape, the demon's landing thud and hiss, the steel ring of the draw at 00:03.750, Zenitsu's whimper (no words), Inosuke's skid in the dirt, breath sounds. No dialogue, no shouted attack names.

non_diegetic_music:
Bars 9–12 of "Before Dawn" (96 BPM, D minor). Low strings and brass hit on 0.000, then a driving eighth-note string ostinato; rising whoosh at 1.250; big odaiko hit on 2.500; metallic shamisen slap with steel ring at 3.750; nervous pizzicato flurry at 5.000; taiko roll from 6.250 into a full-ensemble hit on the 7.500 downbeat; then a tension drone with heartbeat taiko on every beat crescending to 9.375. No restart, no fade-out.
```

**Chapter-0 rule 8 pre-generation self-check, Seg 3:**

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Camera-movement design reviewed (move serves story/action) | PASS | WRAP motivated by the shielding step; it ends in the classic side-profile standoff. |
| 2 | Physical camera position (type/position/height/distance/axis/path) | PASS | 1.5 m behind the siblings at 110 cm → right side of the street, 4 m away; the side change is a readable walk around the right side. |
| 3 | Action library first, not a static pose collection | PASS | C49, K6, K145, K144, K146; complete chains A–G. |
| 4 | Action ↔ camera share one absolute time-code (1:1) | PASS | Wrap 02.500–07.500 is tied to the step, the draw and Inosuke's point; occlusion at 06.250 = Inosuke's pass. |
| 5 | Action peaks = framing peaks | PASS | Landing 02.500, draw 04.375 and point 07.500 coincide with framing beats. |
| 6 | Rhythm & continuity (on beat, natural weight shifts, no slow-walk filler) | PASS | Entrances are staggered one per window (5.000 Zenitsu, 6.250 Inosuke); no overlapping hero actions. |
| 7 | Transition hook at segment end | PASS | Mirrored pounce load at 09.375 → next segment opens with the clash. |
| 8 | Segment self-contained (global rules + BGM inside) | PASS | All global blocks repeated. |
| 9 | Visual consistency (Picture 1 identity, world, props) | PASS | Exactly five characters; Zenitsu sheathed; Inosuke two blades; one Tanjiro blade + empty sheath after 04.375. |
| 10 | Final debug (duplicates, extra characters, pointless camera, repetition, needless stillness) | PASS | No extra demons or villagers; the draw happens once; no blade passes through a body; no camera orbit. |

**Rule 9 window-by-window check (10 items):** window capacity ✔ · action completeness ✔ · kinetic causality (support foot → pelvis → torso → arm) ✔ · one main result per window ✔ · hero budget ✔ · music timing (all timestamps on the 0.625 s grid; marked as a designed grid, not measured) ✔ · synced camera (no camera move after an action ends) ✔ · transition entry ✔ · anti-repetition ✔ · checkable after generation ✔.
**Machine checks:** NO-DEGREE words = none · 'orbit' only in negatives = True · timestamps in 0–10 s = True · timestamps on the beat grid = True · chains = 7, all with 10 elements = True · all global blocks present = True · no "same as above" style cross-references = True · prompt length 18468 chars · condensed version 2821 chars (≤3500 = True).

---

### SEG04 — 10.000s | Global 30.000–40.000 | Bars 13–16 | Water, Kick, Fangs
- **Story:** The demon pounces; Tanjiro meets it with Water Breathing, First Form: Water Surface Slash; Nezuko lands a spinning kick; Inosuke hits it with a dual cross slash; the demon is driven to one knee and Zenitsu, at the edge of the fight, faints asleep on his feet.
- **Main camera behavior:** TRACK (sideways travel along the street, side position) → HERO LOCK
- **Hero:** Water Surface Slash (~51%), Nezuko's spinning kick (the film's only full turn)
- **Library sections / chain IDs used:**
- **Ch.0:** 0.4 rotation budget (one full turn in the whole film), 0.6 (Chains A–F), 0.7 (the track starts with the 00.625 launch, speeds up with the 05.000 kick knockback, stops when Inosuke lands at 08.125), 0.9 (hero slash given 2.5 s in stages: launch / coil / slash / land / droplets).
- **Ch.E:** E1#9 + E2 "group moves sideways → parallel truck at the same speed"; E6#3 particle continuity (water droplets, sparks, dust); E7#6 drop and push on heavy accents (handled by subject size, no extra move).
- **Ch.G:** G1 TURN (axis prep → weight transfer → initiation → rotation → exit → open shape) for the kick; G1 LINE/ACCENT for the slash; G3 technical lock timing; G0 grade A/B (no flips); G5 2–4 heroes across the film.
- **Ch.I:** I.3 waist-level camera, I.11 true side, I.22, I.24.
- **Chains (fight adaptation of martial / opera chains):** K148 deflect → hoist → sweeping kick with a waist turn, the weapon drawing an upright circle (structure for the clash and kick); B2 punch + opposite-side kick (kick mechanics); K146 leap with arms spread → wide-stance landing (Inosuke); C7 single-foot turn with the hair whipping late (Nezuko's hair and haori inertia).
- **Camera libraries:** System B TRACK + HERO LOCK; anti-catalogue (no orbit, no camera move on every beat).
- **Case rules:** Kanzaki: in sword sequences, footwork, weight, torso, shoulder, wrist and recovery form one chain (not just blade swings); the sword state is DRAWN from the first frame; Production Skill 4.7 rotation integrity.

**Copy-ready H3 prompt:**
```text
Create exactly 10.000 seconds of horizontal 16:9 photorealistic live-action cinematic short-film footage. This is Segment 4 of 6 of the Demon Slayer live-action short film "Before Dawn" — "Water, Kick, Fangs". The segment clock starts at 00:00.000 and ends at 00:10.000; every timestamp below is LOCAL to this segment. Time of day in this segment: night — lanterns lit, moonlight; same street.

subject_definitions:
<Subject 1> = Tanjiro Kamado — the LEFTMOST figure in <Picture 1> (identification tags only: burgundy hair, green-and-black checkered haori).
<Subject 2> = Nezuko Kamado — SECOND FROM LEFT in <Picture 1> (identification tags only: bamboo muzzle, pink kimono).
<Subject 3> = Zenitsu Agatsuma — THIRD FROM LEFT in <Picture 1> (identification tags only: yellow hair, yellow-orange triangle-pattern haori).
<Subject 4> = Inosuke Hashibira — RIGHTMOST figure in <Picture 1> (identification tags only: boar-head mask, two jagged katanas).
<Subject 5> = the Demon — NOT in <Picture 1>; the only newly designed character: a gaunt, grey-skinned humanoid demon with glowing red eyes, long black claws and a torn dark kimono. It appears only in segments 3, 4 and 5.
All appearance (face, hair, body proportions, costume, accessories, prop design) comes ONLY from <Picture 1>. The text never redesigns them; it only identifies each subject and states position, action and prop state. Never merge identities, swap costumes, mirror a costume onto another subject, or duplicate a subject.

REFERENCE ROLES:
<Picture 1> = cast-lineup reference (left to right: Tanjiro, Nezuko, Zenitsu, Inosuke). It is the sole authority for identity, face, hairstyle, body proportions, costume, accessories and the APPEARANCE of every prop (Tanjiro's black-bladed katana and its sheath, Tanjiro's wooden carrying box with its small sliding door and shoulder straps, Nezuko's bamboo muzzle, Zenitsu's katana, Inosuke's two jagged katanas). <Picture 1> does NOT define pose, on-screen order, camera placement, background or lighting — those are written below. Prop STATE (sheathed/drawn, on back/on ground, open/closed) is defined only by the PROP STATE block of this segment, which overrides whatever state <Picture 1> shows.
<Audio 1> (if supplied) = the 10.000-second crop of the film score for this segment; it is the final timing authority and is used unchanged. If no audio is supplied, generate exactly the score described in non_diegetic_music.

summary:
The demon pounces; Tanjiro meets it with Water Breathing, First Form: Water Surface Slash; Nezuko lands a spinning kick; Inosuke hits it with a dual cross slash; the demon is driven to one knee and Zenitsu, at the edge of the fight, faints asleep on his feet. One continuous 10.000-second take; pure score, no dialogue.

retention_analysis:
<Subject 1>–<Subject 4> (all frames they appear in): fully_preserved from <Picture 1> — same faces, hair, body proportions, costumes, accessories and prop appearance; no redesign, costume drift, identity blending or duplicates. <Subject 5> the Demon: newly designed from text, consistent in every frame.
World: fully_preserved — the same Taisho-era street (WORLD LOCK); only the time of day written for this segment.
Prop states: exactly as the PROP STATE block of this segment, overriding any state shown in <Picture 1>.
<Audio 1>: if supplied, fully_copy, unchanged, 10.000 s.

integrated_multimodal_description:
CAST LOCK — Visible in this segment: exactly FIVE characters — <Subject 1> Tanjiro, <Subject 2> Nezuko, <Subject 4> Inosuke, <Subject 5> the Demon, and <Subject 3> Zenitsu (steps back into frame at 00:08.125). No one else.

WORLD LOCK (identical in all six segments):
One continuous Taisho-era (early 1920s) Japanese town street: a straight packed-earth road; two-story dark-timber machiya houses with wooden lattice fronts and grey tiled roofs on both sides; red-and-white paper lanterns hanging from the eaves; one wooden telegraph pole on the right side; narrow alleys between houses. The street runs east–west and its eastern end opens to a low horizon. The geography, buildings and lanterns never change; only the time of day changes between segments. No modern objects, no cars, no electric signs.
Time of day for this segment: night — lanterns lit, moonlight; same street.

CANON LOCK (Demon Slayer, kept accurate in every segment):
Nezuko is a demon: direct sunlight would kill her, so she is never in direct sunlight; she travels inside Tanjiro's wooden box by day and changes body size as a smooth physical shrink/grow (child-size to full-size and back). Her bamboo muzzle stays on in every frame; she never holds a weapon; she fights only with kicks. Zenitsu uses Thunder Breathing only while asleep, eyes closed. Tanjiro's Water Breathing is shown as a stylized ribbon of clear flowing water trailing the blade, collapsing into falling droplets. Inosuke fights with two jagged katanas at once. A beheaded demon crumbles into grey ash and embers. No blood, no gore, no exposed flesh wounds anywhere in the film. Tanjiro treats even a defeated demon with compassion.

PROP STATE — SEGMENT 4 (no state changes):
• Tanjiro's katana: DRAWN — the single black blade is in his hands from the first frame to the last; ONLY the EMPTY sheath at his left hip. No drawing, no sheathing.
• Wooden box: ON TANJIRO'S BACK, door CLOSED, EMPTY, the whole segment.
• Zenitsu's katana: SHEATHED at his left hip; at 00:09.375 his right hand drifts onto the hilt but does not draw.
• Inosuke's two jagged katanas: one in EACH hand the whole segment.
• Nezuko: muzzle ON, empty hands (kicks only). Demon: claws only.

ACTION LAW (every chain below is written with ten elements):
State → Force source (support foot, center of mass) → Entry path → Beat-by-beat dynamics → one Technical peak → Inertia carry-through → Recovery order → Body/costume physics → Camera geometry → Music trigger. Each time window holds only what it can physically complete (0.3–0.6 s = one sharp accent; 0.6–1.2 s = one short chain; 1.2–2.5 s = one compound phrase; longer = a staged hero action). Every action reaches a visible completion moment and hands its end state to the next action. Forbidden fillers: looping sways, repeated shrugs, idle standing, slow walking used to reach a pose, repeated identical gestures. Stillness happens only where written, on the written beat.

CAMERA LAW:
PHYSICAL CAMERA BASELINE — the viewpoint comes from one real physical camera operated by an unseen person standing in the real street. The camera, operator, rails, cranes and any equipment are never visible. One continuous take, [Shot 1], for the full 10.000 seconds: no internal cut, no split screen, no digital zoom, no digital rotation, no crop-simulated perspective. Camera position is defined only by real distance, real height, which side of the subjects it stands on, and which body part the lens is aimed at — never by angle numbers. All enlargement comes from real distance changes. The camera moves only when a written subject action triggers it, on the same time-code as that action: camera start = action start, framing peak = action peak, camera settle = action recovery. No orbiting, no random handheld shake, no camera bob on footfalls, no reframing after every accent.

MUSIC GRID:
Score tempo 96 BPM, 4/4. Beat = 0.625 s; bar = 2.500 s; phrase (2 bars) = 5.000 s; each segment = exactly 4 bars = 16 beats = 10.000 s. This segment = bars 13–16 of the 24-bar, 60-second score; its first downbeat lands at 00:00.000 (no pickup). This is a designed composition grid, not a measured song; if <Audio 1> is supplied, its real accents win.
Local beat grid (seconds): 0.000 DOWNBEAT/PHRASE · 0.625 · 1.250 · 1.875 · 2.500 DOWNBEAT · 3.125 · 3.750 · 4.375 · 5.000 DOWNBEAT/PHRASE · 5.625 · 6.250 · 6.875 · 7.500 DOWNBEAT · 8.125 · 8.750 · 9.375 · (10.000 = downbeat of the next segment).

THREE-LAYER STRUCTURE:
• Sustained layer: Tanjiro's Total Concentration breathing (sharp inhale before each strike); the street's lantern sway; dust in the air thickening with each impact.
• Chain layer: CHAIN A pounce → CHAIN B Water Surface Slash (hero) → CHAIN C claw counter and duck → CHAIN D Nezuko spinning kick → CHAIN E Inosuke leap and dual cross slash → CHAIN F reset and Zenitsu falls asleep.
• Micro-expression layer: Tanjiro's focused eyes; Nezuko's fierce pink eyes; Inosuke's mask snapping; Zenitsu's eyes rolling shut.

ACTION CHAINS — LOCAL TIME:
CHAIN A — Demon pounce (00:00.000–00:00.625)
1 State: the Demon rocked back on its rear foot at screen right.
2 Force: the rear leg drives it forward.
3 Entry: 0.000 it launches low toward screen left.
4 Beats: one lunge across 0.625 s, claws reaching forward.
5 Peak: claws fully extended at 0.625.
6 Inertia: the kimono rags stream behind it.
7 Recovery: none — it runs into CHAIN B.
8 Physics: feet tear the earth.
9 Camera geometry: side view; the lunge crosses the frame from right to left.
10 Music trigger: full-ensemble downbeat 0.000.

CHAIN B — Water Breathing, First Form: Water Surface Slash — HERO ACTION (00:00.625–00:03.125)
1 State: Tanjiro in a low stance at screen left, blade level at the waist, rear heel lifted.
2 Force: the rear (right) foot drives off; the hips lead, the shoulders follow, the arms deliver the blade last.
3 Entry: 0.625 he launches low toward screen right to meet the demon.
4 Beats: 0.625 launch; 1.250 preload — blade drawn back past his right hip, torso coiled; 1.875 the slash — one flat horizontal cut from his right to his left at the demon's chest height, a ribbon of clear flowing water curling along the blade path; the demon blocks with crossed claws and is blasted backward; 2.500 he lands past the impact point on the right foot, blade extended level; 2.500–3.125 the water ribbon collapses into falling droplets.
5 Peak: the slash at 1.875 (water ribbon fully formed).
6 Inertia: the haori and box swing through after the hips stop; droplets keep falling until 3.125.
7 Recovery: knees absorb at 2.500, the blade returns to a middle guard by 3.125.
8 Physics: water ribbon behaves like real water — weight, splash, droplets catching lantern light; no blood, the claws spark.
9 Camera geometry: the camera starts tracking toward screen right with his launch and the demon's knockback.
10 Music trigger: taiko on every beat; cymbal and water-swell sound on 1.875.

CHAIN C — Claw counter and duck (00:03.125–00:03.750)
1 State: the Demon recovered at screen right; Tanjiro in middle guard.
2 Force: the Demon swings from the shoulder; Tanjiro bends his knees.
3 Entry: 3.125 a wide claw swipe at head height.
4 Beats: the swipe passes over Tanjiro as he ducks under it.
5 Peak: the duck at 3.750, claws passing just above his hair.
6 Inertia: his hair blown by the swipe.
7 Recovery: he stays low, opening space for Nezuko.
8 Physics: real air displacement on hair and haori.
9 Camera geometry: the tracking slows as they trade blows in place.
10 Music trigger: shamisen stab on 3.125.

CHAIN D — Nezuko's spinning kick (00:03.750–00:05.625) — the film's only full body rotation
1 State: Nezuko running in from screen left behind the ducking Tanjiro.
2 Force: her left foot plants as the rotation axis; arms pull in tight to speed the turn.
3 Entry: 3.750 she runs in; 4.375 the left foot plants and the turn begins.
4 Beats: 4.375 plant and rotation start; 4.375–5.000 one single full turn on the left foot with the right leg extending outward as it comes around; 5.000 her right shin strikes the side of the demon's head; 5.000–5.625 the demon is thrown backward toward screen right; 5.625 she lands on the right foot and absorbs into a low crouch.
5 Peak: the shin impact on the 5.000 phrase downbeat.
6 Inertia: her long hair and black haori whip around half a beat after the body and settle at 5.625.
7 Recovery: right foot lands, knees bend, crouch held.
8 Physics: the kimono sleeves flare and fall; the muzzle stays fixed.
9 Camera geometry: the camera tracks with the demon's knockback to screen right.
10 Music trigger: big taiko plus brass hit on 5.000.

CHAIN E — Inosuke leap and dual cross slash (00:05.625–00:08.125)
1 State: Inosuke in a wide crouch behind Nezuko, both blades low.
2 Force: both legs drive up from the crouch.
3 Entry: 5.625 he sprints two steps; 6.250 takeoff.
4 Beats: 6.250 takeoff; 6.875 apex with both jagged blades raised overhead in an X; 7.500 he lands in front of the demon and both blades rip down and outward in a crossing slash (Beast Breathing, Second Fang: Slice); 7.500–8.125 the demon is slammed down onto one knee, sparks bursting off its claws.
5 Peak: the cross slash at 7.500.
6 Inertia: the mask fur and his hair whip forward; the blades end wide at his sides.
7 Recovery: he lands in a wide crouch, blades spread, by 8.125.
8 Physics: landing dust, sparks, no blood.
9 Camera geometry: the track comes to a stop exactly as he lands.
10 Music trigger: taiko roll from 6.250; full-ensemble hit on the 7.500 downbeat.

CHAIN F — Reset and Zenitsu falls asleep (00:08.125–00:10.000)
1 State: the Demon on one knee at screen right; Tanjiro, Nezuko and Inosuke spread in a line on the left.
2 Force: Zenitsu's trembling legs.
3 Entry: 8.125 Zenitsu steps into the left foreground from the left edge of the frame.
4 Beats: 8.750 he stops, shaking; 9.375 his eyes roll shut, his chin drops to his chest and his body sways once — he has fainted asleep on his feet; his right hand drifts onto the hilt of his sheathed sword.
5 Peak: the chin drop at 9.375.
6 Inertia: his haori settles after the sway.
7 Recovery: he steadies, standing, asleep.
8 Physics: real limp weight in the head and arms.
9 Camera geometry: HERO LOCK in the side position.
10 Music trigger: at 9.375 the whole ensemble cuts out, leaving one high held string note.

[Shot 1]
CAMERA — ONE MAIN BEHAVIOR: TRACK (lateral travel along the street, side position) → HERO LOCK
START POSITION: a real camera on the right side of the street about 4 m from the fighting line, lens about 95 cm above the road (waist height of the fighters), optical axis horizontal across the street; the road is visible as a lower plane, the fighters rise above the optical axis; heroes at screen left, the Demon at screen right.
PHYSICAL PATH: 00:00.625–00:08.125 the operator walks sideways along the street toward screen right (east), staying about 4 m from the fighters and keeping the same full-body framing, travelling about 3 m in total; the walk slows during the duck (00:03.125–00:03.750) and speeds up with the kick knockback (00:05.000–00:05.625). 00:08.125–00:10.000 HERO LOCK.
SUBJECT TRIGGER: the track starts with Tanjiro's launch (00:00.625), follows the demon's knockback after the slash (00:01.875) and the kick (00:05.000), and stops when Inosuke lands his cross slash (00:08.125). The camera never circles the fighters.
END POSITION: right side of the street, about 3 m further east than the start, still about 4 m from the fighters, lens about 95 cm high.
FINAL FRAMING: wide side profile — Zenitsu asleep in the left foreground, Tanjiro, Nezuko and Inosuke in the middle, the Demon on one knee at screen right; NOT a digital pan, NOT an orbit.

SHARED ACTION × CAMERA TIMELINE:
00:00.000–00:00.625 — demon pounces | camera still. [ensemble downbeat 0.000]
00:00.625–00:03.125 — HERO: Water Surface Slash, preload 1.250, slash 1.875, landing 2.500, droplets fall | camera starts tracking right at 0.625 with the launch and knockback. [cymbal + water swell 1.875]
00:03.125–00:03.750 — claw swipe, Tanjiro ducks | track slows. [shamisen stab 3.125]
00:03.750–00:05.625 — Nezuko runs in, plants 4.375, one full turn, shin impact 5.000, lands 5.625 | track speeds with the knockback. [taiko + brass 5.000]
00:05.625–00:08.125 — Inosuke sprint, takeoff 6.250, apex 6.875, cross slash 7.500, demon to one knee | track decelerates and stops at 8.125. [roll → hit 7.500]
00:08.125–00:10.000 — Zenitsu steps in 8.125, stops 8.750, falls asleep standing 9.375 | HERO LOCK. [ensemble cuts out 9.375]

END STATE / TRANSITION HOOK:
At 00:10.000 Zenitsu stands asleep in the left foreground, eyes closed, chin dropped, right hand on his sheathed hilt; the Demon kneels on one knee at screen right starting to rise; the others hold their positions. The next segment opens on Zenitsu asleep.

STYLE AND NEGATIVES:
Photorealistic live-action cinema: real actors in real costumes on a real practical set, natural skin texture, real fabric weight, practical lantern and sky light, natural motion blur only on fast motion, 16:9 horizontal. NOT anime, NOT cel-shaded, NOT 3D render, NOT game CG, no plastic skin, no glowing outlines. No on-screen text, subtitles, logos, watermarks, title cards or UI. No dialogue and no lip-sync: only breaths, footsteps, cloth, steel, environment and the score. No extra people, no crowd, no duplicate characters, no extra limbs or fingers, no blade passing through a body, no weapon duplication, no teleporting, no time-of-day jump inside the segment.

overall_soundscape:
Score dominant. Underneath: the demon's snarl, the water rush and splash of the slash, claws sparking against steel, the dull thud of the kick, Inosuke's blades scraping, landing impacts, and silence at 00:09.375 except the held note and Zenitsu's soft snore-breath. No dialogue, no shouted attack names.

non_diegetic_music:
Bars 13–16 of "Before Dawn" (96 BPM, D minor, full battle). Taiko on every beat, shamisen driving eighth notes, string ostinato, brass; full-ensemble downbeat at 0.000; cymbal plus water-swell sound at 1.875; shamisen stab at 3.125; taiko and brass hit on the 5.000 phrase downbeat; taiko roll from 6.250 into a full-ensemble hit on 7.500; at 9.375 everything cuts out abruptly except one high held string note. No restart, no fade-out.
```

**Chapter-0 rule 8 pre-generation self-check, Seg 4:**

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Camera-movement design reviewed (move serves story/action) | PASS | TRACK motivated by the demon's knockback path; lock at the end. |
| 2 | Physical camera position (type/position/height/distance/axis/path) | PASS | Right side of the street, 4 m away, lens at 95 cm, travelling sideways about 3 m; aimed across the street. |
| 3 | Action library first, not a static pose collection | PASS | K148, B2, K146, C7 + TURN/LINE heroes; complete chains A–F. |
| 4 | Action ↔ camera share one absolute time-code (1:1) | PASS | Track start 00.625 = launch; speed-ups at 01.875 and 05.000 = knockbacks; stop 08.125 = Inosuke's landing. |
| 5 | Action peaks = framing peaks | PASS | Slash 01.875, kick 05.000 and cross slash 07.500 land as framing peaks while the camera is travelling or settling. |
| 6 | Rhythm & continuity (on beat, natural weight shifts, no slow-walk filler) | PASS | Pounce → slash → duck → kick → leap → slash → reset; hero windows 2.5 s / 1.875 s / 2.5 s; one full turn in the whole film. |
| 7 | Transition hook at segment end | PASS | Zenitsu falls asleep at 09.375 with his hand on the hilt → next segment's sleeping draw stance. |
| 8 | Segment self-contained (global rules + BGM inside) | PASS | All global blocks repeated. |
| 9 | Visual consistency (Picture 1 identity, world, props) | PASS | Tanjiro DRAWN for the whole segment, box closed and empty, Zenitsu sheathed, Inosuke two blades. |
| 10 | Final debug (duplicates, extra characters, pointless camera, repetition, needless stillness) | PASS | No gore (claws spark, no blood); no second turn; no camera orbit; no beat-by-beat camera bob. |

**Rule 9 window-by-window check (10 items):** window capacity ✔ · action completeness ✔ · kinetic causality (support foot → pelvis → torso → arm) ✔ · one main result per window ✔ · hero budget ✔ · music timing (all timestamps on the 0.625 s grid; marked as a designed grid, not measured) ✔ · synced camera (no camera move after an action ends) ✔ · transition entry ✔ · anti-repetition ✔ · checkable after generation ✔.
**Machine checks:** NO-DEGREE words = none · 'orbit' only in negatives = True · timestamps in 0–10 s = True · timestamps on the beat grid = True · chains = 6, all with 10 elements = True · all global blocks present = True · no "same as above" style cross-references = True · prompt length 17735 chars · condensed version 2829 chars (≤3500 = True).

---

### SEG05 — 10.000s | Global 40.000–50.000 | Bars 17–20 | Thunderclap and Flash
- **Story:** Asleep, Zenitsu sinks into his draw stance and unleashes Thunder Breathing, First Form: Thunderclap and Flash — a lightning dash that beheads the demon cleanly. The demon crumbles to ash; Tanjiro sheathes his sword and bows to it with respect.
- **Main camera behavior:** HERO LOCK with one action-triggered WHIP PAN
- **Hero:** Thunderclap and Flash (05.000 = 45 s / 75%)
- **Library sections / chain IDs used:**
- **Ch.0:** 0.4 written stillness (01.250–03.750 and one beat of silence from 04.375), 0.6 (Chains A–F), 0.7 (the whip pan runs exactly from the dash start at 05.000 to the landing at 05.625), 0.9 (hero apex in a single 0.625 s accent window with a 3.75 s preload before it).
- **Ch.E:** E1#6 lock the camera and let the action reach the lens; E1#7 one decisive whip pan that lands on the new subject; E6#3 particles (ash); E4#4 still-then-explosive contrast.
- **Ch.G:** G1 ACCENT/SIGNATURE (groove → build → accent → sudden shape → lock → release); G3 dime-stop style lock (follow-through crouch); G5 placement at 75%.
- **Ch.I:** I.4 knee-level camera, I.0, I.23, I.24.
- **Chains:** K6 crouch-and-freeze (low predatory crouch, stillness written explicitly) for the sleeping draw stance; C1 breath engine; A23 bow chain (bow → hold → rise; written without angle numbers) for Tanjiro's respectful bow.
- **Camera libraries:** System B WHIP PAN ("one fast physical pan caused by a performer action, immediately followed by stabilization") + HERO LOCK; Advanced Combination 10 (hero lock → performer triggers camera).
- **Case rules:** Kanzaki: a scheduled re-sheath in the timeline (Zenitsu 07.500, Tanjiro 08.125) so the next segment starts SHEATHED; Production Skill 6.4 (cutting the climax).

**Copy-ready H3 prompt:**
```text
Create exactly 10.000 seconds of horizontal 16:9 photorealistic live-action cinematic short-film footage. This is Segment 5 of 6 of the Demon Slayer live-action short film "Before Dawn" — "Thunderclap and Flash". The segment clock starts at 00:00.000 and ends at 00:10.000; every timestamp below is LOCAL to this segment. Time of day in this segment: late night — lanterns lit, moonlight; the far eastern end of the street is still dark.

subject_definitions:
<Subject 1> = Tanjiro Kamado — the LEFTMOST figure in <Picture 1> (identification tags only: burgundy hair, green-and-black checkered haori).
<Subject 2> = Nezuko Kamado — SECOND FROM LEFT in <Picture 1> (identification tags only: bamboo muzzle, pink kimono).
<Subject 3> = Zenitsu Agatsuma — THIRD FROM LEFT in <Picture 1> (identification tags only: yellow hair, yellow-orange triangle-pattern haori).
<Subject 4> = Inosuke Hashibira — RIGHTMOST figure in <Picture 1> (identification tags only: boar-head mask, two jagged katanas).
<Subject 5> = the Demon — NOT in <Picture 1>; the only newly designed character: a gaunt, grey-skinned humanoid demon with glowing red eyes, long black claws and a torn dark kimono. It appears only in segments 3, 4 and 5.
All appearance (face, hair, body proportions, costume, accessories, prop design) comes ONLY from <Picture 1>. The text never redesigns them; it only identifies each subject and states position, action and prop state. Never merge identities, swap costumes, mirror a costume onto another subject, or duplicate a subject.

REFERENCE ROLES:
<Picture 1> = cast-lineup reference (left to right: Tanjiro, Nezuko, Zenitsu, Inosuke). It is the sole authority for identity, face, hairstyle, body proportions, costume, accessories and the APPEARANCE of every prop (Tanjiro's black-bladed katana and its sheath, Tanjiro's wooden carrying box with its small sliding door and shoulder straps, Nezuko's bamboo muzzle, Zenitsu's katana, Inosuke's two jagged katanas). <Picture 1> does NOT define pose, on-screen order, camera placement, background or lighting — those are written below. Prop STATE (sheathed/drawn, on back/on ground, open/closed) is defined only by the PROP STATE block of this segment, which overrides whatever state <Picture 1> shows.
<Audio 1> (if supplied) = the 10.000-second crop of the film score for this segment; it is the final timing authority and is used unchanged. If no audio is supplied, generate exactly the score described in non_diegetic_music.

summary:
Asleep, Zenitsu sinks into his draw stance and unleashes Thunder Breathing, First Form: Thunderclap and Flash — a lightning dash that beheads the demon cleanly. The demon crumbles to ash; Tanjiro sheathes his sword and bows to it with respect. One continuous 10.000-second take; pure score, no dialogue.

retention_analysis:
<Subject 1>–<Subject 4> (all frames they appear in): fully_preserved from <Picture 1> — same faces, hair, body proportions, costumes, accessories and prop appearance; no redesign, costume drift, identity blending or duplicates. <Subject 5> the Demon: newly designed from text, consistent in every frame.
World: fully_preserved — the same Taisho-era street (WORLD LOCK); only the time of day written for this segment.
Prop states: exactly as the PROP STATE block of this segment, overriding any state shown in <Picture 1>.
<Audio 1>: if supplied, fully_copy, unchanged, 10.000 s.

integrated_multimodal_description:
CAST LOCK — Visible in this segment: exactly FIVE characters — <Subject 3> Zenitsu, <Subject 5> the Demon (until it turns to ash), <Subject 1> Tanjiro, <Subject 2> Nezuko and <Subject 4> Inosuke (the last two in the background). No one else.

WORLD LOCK (identical in all six segments):
One continuous Taisho-era (early 1920s) Japanese town street: a straight packed-earth road; two-story dark-timber machiya houses with wooden lattice fronts and grey tiled roofs on both sides; red-and-white paper lanterns hanging from the eaves; one wooden telegraph pole on the right side; narrow alleys between houses. The street runs east–west and its eastern end opens to a low horizon. The geography, buildings and lanterns never change; only the time of day changes between segments. No modern objects, no cars, no electric signs.
Time of day for this segment: late night — lanterns lit, moonlight; the far eastern end of the street is still dark.

CANON LOCK (Demon Slayer, kept accurate in every segment):
Nezuko is a demon: direct sunlight would kill her, so she is never in direct sunlight; she travels inside Tanjiro's wooden box by day and changes body size as a smooth physical shrink/grow (child-size to full-size and back). Her bamboo muzzle stays on in every frame; she never holds a weapon; she fights only with kicks. Zenitsu uses Thunder Breathing only while asleep, eyes closed. Tanjiro's Water Breathing is shown as a stylized ribbon of clear flowing water trailing the blade, collapsing into falling droplets. Inosuke fights with two jagged katanas at once. A beheaded demon crumbles into grey ash and embers. No blood, no gore, no exposed flesh wounds anywhere in the film. Tanjiro treats even a defeated demon with compassion.

PROP STATE — SEGMENT 5:
• Zenitsu's katana: first frame SHEATHED at his left hip, right hand on the hilt → drawn and cut in one motion at 00:05.000 → blade extended in follow-through until 00:06.875 → slid back into the sheath 00:06.875–00:07.500, guard meeting the sheath mouth with a click at 00:07.500 → SHEATHED until the last frame.
• Tanjiro's katana: first frame DRAWN in his hands, EMPTY sheath at his left hip → slid back into the sheath 00:07.500–00:08.125 → SHEATHED until the last frame.
• Wooden box: ON TANJIRO'S BACK, door CLOSED, EMPTY, the whole segment.
• Inosuke's two jagged katanas: one in EACH hand, lowered, the whole segment.
• Nezuko: muzzle ON, empty hands.

ACTION LAW (every chain below is written with ten elements):
State → Force source (support foot, center of mass) → Entry path → Beat-by-beat dynamics → one Technical peak → Inertia carry-through → Recovery order → Body/costume physics → Camera geometry → Music trigger. Each time window holds only what it can physically complete (0.3–0.6 s = one sharp accent; 0.6–1.2 s = one short chain; 1.2–2.5 s = one compound phrase; longer = a staged hero action). Every action reaches a visible completion moment and hands its end state to the next action. Forbidden fillers: looping sways, repeated shrugs, idle standing, slow walking used to reach a pose, repeated identical gestures. Stillness happens only where written, on the written beat.

CAMERA LAW:
PHYSICAL CAMERA BASELINE — the viewpoint comes from one real physical camera operated by an unseen person standing in the real street. The camera, operator, rails, cranes and any equipment are never visible. One continuous take, [Shot 1], for the full 10.000 seconds: no internal cut, no split screen, no digital zoom, no digital rotation, no crop-simulated perspective. Camera position is defined only by real distance, real height, which side of the subjects it stands on, and which body part the lens is aimed at — never by angle numbers. All enlargement comes from real distance changes. The camera moves only when a written subject action triggers it, on the same time-code as that action: camera start = action start, framing peak = action peak, camera settle = action recovery. No orbiting, no random handheld shake, no camera bob on footfalls, no reframing after every accent.

MUSIC GRID:
Score tempo 96 BPM, 4/4. Beat = 0.625 s; bar = 2.500 s; phrase (2 bars) = 5.000 s; each segment = exactly 4 bars = 16 beats = 10.000 s. This segment = bars 17–20 of the 24-bar, 60-second score; its first downbeat lands at 00:00.000 (no pickup). This is a designed composition grid, not a measured song; if <Audio 1> is supplied, its real accents win.
Local beat grid (seconds): 0.000 DOWNBEAT/PHRASE · 0.625 · 1.250 · 1.875 · 2.500 DOWNBEAT · 3.125 · 3.750 · 4.375 · 5.000 DOWNBEAT/PHRASE · 5.625 · 6.250 · 6.875 · 7.500 DOWNBEAT · 8.125 · 8.750 · 9.375 · (10.000 = downbeat of the next segment).

THREE-LAYER STRUCTURE:
• Sustained layer: Zenitsu's slow sleeping breath (shoulders rise on 1.250 and 2.500), faint yellow static crackling around his feet; after the strike, falling ash.
• Chain layer: CHAIN A sleep stance → CHAIN B preload → CHAIN C Thunderclap and Flash (hero) → CHAIN D beheading and ash → CHAIN E re-sheath → CHAIN F Tanjiro sheathes and bows.
• Micro-expression layer: Zenitsu's peaceful sleeping face; the demon's eyes widening, then softening; Tanjiro's sorrowful, respectful face.

ACTION CHAINS — LOCAL TIME:
CHAIN A — Sleeping draw stance (00:00.000–00:03.750)
1 State: Zenitsu standing asleep, eyes closed, chin down, right hand on his sheathed hilt.
2 Force: weight drops into both legs; the left hand takes the sheath.
3 Entry: 0.000 his head lifts slightly, still asleep.
4 Beats: 0.625 his left foot slides back; he sinks into a deep crouched draw stance — knees deeply bent, torso pitched forward, right hand on the hilt, left thumb on the guard; 1.250 the stance is locked; 1.250–3.750 written stillness — only two slow breaths (1.250, 2.500) and small yellow static arcs flickering around his feet; his hair lifts faintly.
5 Peak: stance locked at 1.250.
6 Inertia: his haori settles fully by 1.875.
7 Recovery: the stillness is the preparation.
8 Physics: static arcs are small and close to the ground.
9 Camera geometry: low locked camera in front of him; he looks heavy and grounded.
10 Music trigger: high sustained string harmonic, soft heartbeat taiko on 0.000, 1.250, 2.500.

CHAIN B — Preload (00:03.750–00:05.000)
1 State: locked crouched draw stance.
2 Force: all weight shifts into the right leg; the rear heel lifts.
3 Entry: 3.750 a sharp inhale through the teeth.
4 Beats: 3.750 weight transfer; 4.375–5.000 total silence and stillness for one beat.
5 Peak: the rear heel lifting at 4.375.
6 Inertia: none — compressed stillness.
7 Recovery: none — it explodes into CHAIN C.
8 Physics: the static arcs brighten.
9 Camera geometry: still locked; his line of travel passes just beside the lens.
10 Music trigger: one beat of silence from 4.375.

CHAIN C — Thunder Breathing, First Form: Thunderclap and Flash — HERO ACTION (00:05.000–00:05.625)
1 State: loaded, weight in the right leg.
2 Force: the right foot drives into the ground so hard the earth cracks and dust erupts.
3 Entry: 5.000 launch.
4 Beats: in one straight line he becomes a streak of yellow lightning that passes right beside the camera, draws and cuts through the demon's neck in a single motion; by 5.625 he is crouched past the demon in follow-through, the blade extended level, eyes still closed.
5 Peak: the lightning streak at 5.000.
6 Inertia: a lightning trail and scorched line on the road fading by 6.250; his haori snaps forward.
7 Recovery: he holds the follow-through crouch.
8 Physics: the streak is bright and brief; real dust and wind follow it.
9 Camera geometry: the camera whips around to follow the streak and stabilizes at 5.625.
10 Music trigger: massive taiko, cymbal, brass and a thunder crack on the 5.000 phrase downbeat.

CHAIN D — Beheading and ash (00:05.625–00:07.500)
1 State: the Demon standing frozen.
2 Force: gravity only.
3 Entry: 5.625 a thin clean line appears at its neck.
4 Beats: 5.625–6.250 the head slides cleanly off the neck line and drops (no blood, no gore); 6.250–7.500 the head and body crumble from the edges inward into grey ash and dim embers that drift upward in the night air.
5 Peak: the head separating at 6.250.
6 Inertia: the ash keeps drifting for the rest of the segment.
7 Recovery: the body is gone by 7.500; only drifting ash remains.
8 Physics: real ash-like particles, soft and grey, slowly rising.
9 Camera geometry: locked after the whip pan.
10 Music trigger: descending koto line with mournful strings from 6.250.

CHAIN E — Zenitsu re-sheaths (00:06.875–00:07.500)
1 State: follow-through crouch, blade extended.
2 Force: wrist and elbow only.
3 Entry: 6.875 the blade turns and travels back to the sheath mouth.
4 Beats: one slow, smooth slide into the sheath.
5 Peak: the guard clicks against the sheath mouth at 7.500.
6 Inertia: his shoulders drop, still asleep.
7 Recovery: he straightens slightly, eyes closed.
8 Physics: one blade, one sheath.
9 Camera geometry: locked.
10 Music trigger: a crisp click accent on 7.500.

CHAIN F — Tanjiro sheathes and bows (00:07.500–00:10.000)
1 State: Tanjiro standing beside the drifting ash, blade drawn and lowered.
2 Force: the left hand guides the sheath; then the hips hinge.
3 Entry: 7.500 the blade returns to his sheath; click at 8.125.
4 Beats: 8.125 arms at his sides, the upper body hinges forward from the hips into a deep respectful bow toward the drifting ash, head below the shoulders; 8.750 the bow is held for one beat; 9.375 he rises; 9.375–10.000 as he rises his head turns toward the eastern end of the street, where the sky is just beginning to pale.
5 Peak: the deepest point of the bow at 8.750.
6 Inertia: the box on his back tilts with the bow and settles as he rises.
7 Recovery: upright by 10.000, gaze east.
8 Physics: ash drifts past his face.
9 Camera geometry: locked; the bow happens in the frame without camera response.
10 Music trigger: a single temple bell (bonsho) strike at 8.125; soft shakuhachi breath at 9.375.

[Shot 1]
CAMERA — ONE MAIN BEHAVIOR: HERO LOCK with one action-triggered WHIP PAN
START POSITION: a real camera standing on the road about 2.0 m in front of Zenitsu and slightly to his right, lens about 50 cm above the ground (his knee height), optical axis aimed up at his face and torso; the road surface is close to the lens in the foreground; his line of travel toward the demon passes just beside the right edge of the lens; the Demon is behind the camera, out of frame.
PHYSICAL PATH: 00:00.000–00:05.000 HERO LOCK — no movement (the lightning dash comes to the lens; the camera does not move for it). 00:05.000–00:05.625 one fast physical pan: the operator pivots in place to follow the lightning streak, turning the lens from Zenitsu's former spot to the demon's position, then stabilizes. 00:05.625–00:10.000 HERO LOCK at the new heading, same spot, same height.
SUBJECT TRIGGER: the whip pan is triggered only by the lightning dash at 00:05.000 and ends when Zenitsu lands in follow-through at 00:05.625. Nothing else moves the camera.
END POSITION: the same spot on the road, lens about 50 cm high, now aimed at the demon's former position and down the street toward the east.
FINAL FRAMING: low medium-wide — drifting ash in the center, Zenitsu re-sheathed and asleep in the left foreground, Tanjiro rising from his bow on the right, Nezuko and Inosuke behind, a thin strip of paling sky at the far end of the street; NOT a digital rotation, NOT a cut.

SHARED ACTION × CAMERA TIMELINE:
00:00.000–00:01.250 — Zenitsu asleep sinks into the crouched draw stance, locked at 1.250 | low camera locked. [heartbeat taiko 0.000, 1.250]
00:01.250–00:03.750 — written stillness, two breaths, static arcs | camera locked. [heartbeat 2.500]
00:03.750–00:05.000 — inhale and weight transfer, one beat of silence from 4.375 | camera locked.
00:05.000–00:05.625 — HERO: Thunderclap and Flash, lightning streak past the lens, cut through the neck | one fast physical whip pan following the streak, stabilizing at 5.625. [thunder hit 5.000]
00:05.625–00:07.500 — head separates 6.250, demon crumbles to ash; Zenitsu re-sheaths, click 7.500 | camera locked. [koto + strings 6.250, click 7.500]
00:07.500–00:08.125 — Tanjiro sheathes, click 8.125 | camera locked.
00:08.125–00:10.000 — deep bow, held 8.750, rises 9.375, looks east | camera locked. [temple bell 8.125, shakuhachi 9.375]

END STATE / TRANSITION HOOK:
At 00:10.000 Tanjiro is upright after his bow, sword sheathed, closed empty box on his back, head turned toward the paling eastern sky; ash still drifts; Zenitsu stands asleep with his sword sheathed. The next segment opens on that paling sky and the race against sunrise.

STYLE AND NEGATIVES:
Photorealistic live-action cinema: real actors in real costumes on a real practical set, natural skin texture, real fabric weight, practical lantern and sky light, natural motion blur only on fast motion, 16:9 horizontal. NOT anime, NOT cel-shaded, NOT 3D render, NOT game CG, no plastic skin, no glowing outlines. No on-screen text, subtitles, logos, watermarks, title cards or UI. No dialogue and no lip-sync: only breaths, footsteps, cloth, steel, environment and the score. No extra people, no crowd, no duplicate characters, no extra limbs or fingers, no blade passing through a body, no weapon duplication, no teleporting, no time-of-day jump inside the segment.

overall_soundscape:
Score dominant. Underneath: Zenitsu's soft sleeping breath, static crackle, the thunder-crack of the dash, a single clean steel whisper, the soft rustle of ash, two sheath clicks (00:07.500, 00:08.125), Tanjiro's quiet exhale during the bow. No dialogue.

non_diegetic_music:
Bars 17–20 of "Before Dawn" (96 BPM, D minor). 0.000–4.375 near silence: one high sustained string harmonic with soft heartbeat taiko on 0.000, 1.250, 2.500 and 3.750; total silence from 4.375; at 5.000 a massive taiko, cymbal and brass hit with a thunder crack; from 6.250 a descending koto line over mournful strings; a crisp click accent at 7.500; a single temple bell strike at 8.125; a soft shakuhachi breath at 9.375 rising into the next segment. No restart, no fade-out.
```

**Chapter-0 rule 8 pre-generation self-check, Seg 5:**

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Camera-movement design reviewed (move serves story/action) | PASS | Lock + one whip pan, triggered only by the dash. |
| 2 | Physical camera position (type/position/height/distance/axis/path) | PASS | Lens 50 cm high, 2.0 m from Zenitsu; the pan is a physical pivot on the spot. |
| 3 | Action library first, not a static pose collection | PASS | K6, C1, A23 + ACCENT hero; complete chains A–F. |
| 4 | Action ↔ camera share one absolute time-code (1:1) | PASS | Whip pan 05.000–05.625 = dash start to landing; clicks 07.500 and 08.125 and the bell at 08.125 are shared. |
| 5 | Action peaks = framing peaks | PASS | The lightning streak passes the lens exactly at 05.000; the head separates at 06.250 inside a locked frame. |
| 6 | Rhythm & continuity (on beat, natural weight shifts, no slow-walk filler) | PASS | Long written stillness → one-beat silence → explosion; the bow fits 1.25 s. |
| 7 | Transition hook at segment end | PASS | Tanjiro looks at the paling east at 09.375–10.000 → next segment, pre-dawn. |
| 8 | Segment self-contained (global rules + BGM inside) | PASS | All global blocks repeated. |
| 9 | Visual consistency (Picture 1 identity, world, props) | PASS | Five characters; both swords re-sheathed by 08.125; no blood. |
| 10 | Final debug (duplicates, extra characters, pointless camera, repetition, needless stillness) | PASS | No gore detail, no second strike, no repeated whip pan, stillness only where written. |

**Rule 9 window-by-window check (10 items):** window capacity ✔ · action completeness ✔ · kinetic causality (support foot → pelvis → torso → arm) ✔ · one main result per window ✔ · hero budget ✔ · music timing (all timestamps on the 0.625 s grid; marked as a designed grid, not measured) ✔ · synced camera (no camera move after an action ends) ✔ · transition entry ✔ · anti-repetition ✔ · checkable after generation ✔.
**Machine checks:** NO-DEGREE words = none · 'orbit' only in negatives = True · timestamps in 0–10 s = True · timestamps on the beat grid = True · chains = 6, all with 10 elements = True · all global blocks present = True · no "same as above" style cross-references = True · prompt length 17531 chars · condensed version 2789 chars (≤3500 = True).

---

### SEG06 — 10.000s | Global 50.000–60.000 | Bars 21–24 | Before the Sun
- **Story:** Before sunrise, Nezuko shrinks and climbs back into the box; the door slides shut; only then does the sun rise. Tanjiro shoulders the box and the three swordsmen walk into the sunrise together.
- **Main camera behavior:** STATIC HERO LOCK (zero movement = the film's ending signal)
- **Hero:** Sunrise walk-off (final lock, ~95%)
- **Library sections / chain IDs used:**
- **Ch.0:** 0.6 (Chains A–F), 0.7 (camera block written as MOVEMENT none / TRIGGER none permitted so the camera doesn't drift), 0.9.
- **Ch.E:** E1#11 a static camera on the wide closing shot means the piece is over; E4#4 still bookends; E6#11 back-walk exit; E3 a long final take with no cut.
- **Ch.G:** G5 final Hero placed near 90–100%.
- **Ch.I:** I.4/I.16 low lens near the road, I.13/I.14 rear view, I.22 perspective response (they shrink into the sunrise through real distance), I.24.
- **Chains:** C47 back-walk (never looking back); K127 fixed camera, subject recedes from knee-up to full-body distance; C1 breath.
- **Camera libraries:** System B PART 4 zero-motion block; HERO LOCK; anti-catalogue.
- **Case rules:** Kanzaki prop-state timeline (box on the ground → open → Nezuko in → shut → on his back) plus the canon rule that the sun appears only AFTER the door shuts; Production Skill 6.5 (ending design).

**Copy-ready H3 prompt:**
```text
Create exactly 10.000 seconds of horizontal 16:9 photorealistic live-action cinematic short-film footage. This is Segment 6 of 6 of the Demon Slayer live-action short film "Before Dawn" — "Before the Sun". The segment clock starts at 00:00.000 and ends at 00:10.000; every timestamp below is LOCAL to this segment. Time of day in this segment: pre-dawn turning to sunrise — deep blue sky with a pale band at the eastern end of the street; NO direct sun until 00:05.000, when the first rim of the sun rises at the eastern horizon and golden light floods down the street.

subject_definitions:
<Subject 1> = Tanjiro Kamado — the LEFTMOST figure in <Picture 1> (identification tags only: burgundy hair, green-and-black checkered haori).
<Subject 2> = Nezuko Kamado — SECOND FROM LEFT in <Picture 1> (identification tags only: bamboo muzzle, pink kimono).
<Subject 3> = Zenitsu Agatsuma — THIRD FROM LEFT in <Picture 1> (identification tags only: yellow hair, yellow-orange triangle-pattern haori).
<Subject 4> = Inosuke Hashibira — RIGHTMOST figure in <Picture 1> (identification tags only: boar-head mask, two jagged katanas).
No demon is visible in this segment.
All appearance (face, hair, body proportions, costume, accessories, prop design) comes ONLY from <Picture 1>. The text never redesigns them; it only identifies each subject and states position, action and prop state. Never merge identities, swap costumes, mirror a costume onto another subject, or duplicate a subject.

REFERENCE ROLES:
<Picture 1> = cast-lineup reference (left to right: Tanjiro, Nezuko, Zenitsu, Inosuke). It is the sole authority for identity, face, hairstyle, body proportions, costume, accessories and the APPEARANCE of every prop (Tanjiro's black-bladed katana and its sheath, Tanjiro's wooden carrying box with its small sliding door and shoulder straps, Nezuko's bamboo muzzle, Zenitsu's katana, Inosuke's two jagged katanas). <Picture 1> does NOT define pose, on-screen order, camera placement, background or lighting — those are written below. Prop STATE (sheathed/drawn, on back/on ground, open/closed) is defined only by the PROP STATE block of this segment, which overrides whatever state <Picture 1> shows.
<Audio 1> (if supplied) = the 10.000-second crop of the film score for this segment; it is the final timing authority and is used unchanged. If no audio is supplied, generate exactly the score described in non_diegetic_music.

summary:
Before sunrise, Nezuko shrinks and climbs back into the box; the door slides shut; only then does the sun rise. Tanjiro shoulders the box and the three swordsmen walk into the sunrise together. One continuous 10.000-second take; pure score, no dialogue.

retention_analysis:
<Subject 1>–<Subject 4> (all frames they appear in): fully_preserved from <Picture 1> — same faces, hair, body proportions, costumes, accessories and prop appearance; no redesign, costume drift, identity blending or duplicates.
World: fully_preserved — the same Taisho-era street (WORLD LOCK); only the time of day written for this segment.
Prop states: exactly as the PROP STATE block of this segment, overriding any state shown in <Picture 1>.
<Audio 1>: if supplied, fully_copy, unchanged, 10.000 s.

integrated_multimodal_description:
CAST LOCK — Visible in this segment: exactly FOUR people — <Subject 1> Tanjiro, <Subject 2> Nezuko (until she is inside the box at 00:03.750), <Subject 3> Zenitsu and <Subject 4> Inosuke. No demon, no villagers.

WORLD LOCK (identical in all six segments):
One continuous Taisho-era (early 1920s) Japanese town street: a straight packed-earth road; two-story dark-timber machiya houses with wooden lattice fronts and grey tiled roofs on both sides; red-and-white paper lanterns hanging from the eaves; one wooden telegraph pole on the right side; narrow alleys between houses. The street runs east–west and its eastern end opens to a low horizon. The geography, buildings and lanterns never change; only the time of day changes between segments. No modern objects, no cars, no electric signs.
Time of day for this segment: pre-dawn turning to sunrise — deep blue sky with a pale band at the eastern end of the street; NO direct sun until 00:05.000, when the first rim of the sun rises at the eastern horizon and golden light floods down the street.

CANON LOCK (Demon Slayer, kept accurate in every segment):
Nezuko is a demon: direct sunlight would kill her, so she is never in direct sunlight; she travels inside Tanjiro's wooden box by day and changes body size as a smooth physical shrink/grow (child-size to full-size and back). Her bamboo muzzle stays on in every frame; she never holds a weapon; she fights only with kicks. Zenitsu uses Thunder Breathing only while asleep, eyes closed. Tanjiro's Water Breathing is shown as a stylized ribbon of clear flowing water trailing the blade, collapsing into falling droplets. Inosuke fights with two jagged katanas at once. A beheaded demon crumbles into grey ash and embers. No blood, no gore, no exposed flesh wounds anywhere in the film. Tanjiro treats even a defeated demon with compassion.

PROP STATE — SEGMENT 6:
• Tanjiro's katana: SHEATHED at his left hip the whole segment.
• Wooden box: first frame ON HIS BACK, door CLOSED, EMPTY → 00:01.250 set ON THE GROUND with the sliding door facing the camera (west, away from the sunrise) → 00:01.875 door OPEN → Nezuko inside at 00:03.750 → 00:04.375 door slid SHUT → 00:05.625 back ON HIS BACK, CLOSED, Nezuko INSIDE until the last frame.
• Zenitsu's katana: SHEATHED at his left hip the whole segment.
• Inosuke's two jagged katanas: one in EACH hand, lowered, the whole segment.
• Nezuko: muzzle ON; she is never in direct sunlight — the sun only appears after the door is shut.

ACTION LAW (every chain below is written with ten elements):
State → Force source (support foot, center of mass) → Entry path → Beat-by-beat dynamics → one Technical peak → Inertia carry-through → Recovery order → Body/costume physics → Camera geometry → Music trigger. Each time window holds only what it can physically complete (0.3–0.6 s = one sharp accent; 0.6–1.2 s = one short chain; 1.2–2.5 s = one compound phrase; longer = a staged hero action). Every action reaches a visible completion moment and hands its end state to the next action. Forbidden fillers: looping sways, repeated shrugs, idle standing, slow walking used to reach a pose, repeated identical gestures. Stillness happens only where written, on the written beat.

CAMERA LAW:
PHYSICAL CAMERA BASELINE — the viewpoint comes from one real physical camera operated by an unseen person standing in the real street. The camera, operator, rails, cranes and any equipment are never visible. One continuous take, [Shot 1], for the full 10.000 seconds: no internal cut, no split screen, no digital zoom, no digital rotation, no crop-simulated perspective. Camera position is defined only by real distance, real height, which side of the subjects it stands on, and which body part the lens is aimed at — never by angle numbers. All enlargement comes from real distance changes. The camera moves only when a written subject action triggers it, on the same time-code as that action: camera start = action start, framing peak = action peak, camera settle = action recovery. No orbiting, no random handheld shake, no camera bob on footfalls, no reframing after every accent.

MUSIC GRID:
Score tempo 96 BPM, 4/4. Beat = 0.625 s; bar = 2.500 s; phrase (2 bars) = 5.000 s; each segment = exactly 4 bars = 16 beats = 10.000 s. This segment = bars 21–24 of the 24-bar, 60-second score; its first downbeat lands at 00:00.000 (no pickup). This is a designed composition grid, not a measured song; if <Audio 1> is supplied, its real accents win.
Local beat grid (seconds): 0.000 DOWNBEAT/PHRASE · 0.625 · 1.250 · 1.875 · 2.500 DOWNBEAT · 3.125 · 3.750 · 4.375 · 5.000 DOWNBEAT/PHRASE · 5.625 · 6.250 · 6.875 · 7.500 DOWNBEAT · 8.125 · 8.750 · 9.375 · (10.000 = downbeat of the next segment).

THREE-LAYER STRUCTURE:
• Sustained layer: the sky brightening steadily from deep blue to gold; after 07.500 the three walking in step, one footfall per beat.
• Chain layer: CHAIN A kneel and set down → CHAIN B door open → CHAIN C Nezuko shrinks and climbs in → CHAIN D door shut and sunrise → CHAIN E shoulder the box → CHAIN F walk into the sunrise.
• Micro-expression layer: Nezuko's small nod and drowsy eyes; Tanjiro's tender smile; Zenitsu rubbing his eyes awake; Inosuke's mask tilting.

ACTION CHAINS — LOCAL TIME:
CHAIN A — Kneel and set down (00:00.000–00:01.250)
1 State: Tanjiro standing, facing east toward the paling sky, the closed empty box on his back; Nezuko at his left; Zenitsu and Inosuke a few steps behind.
2 Force: weight onto the left foot, right knee lowering.
3 Entry: 0.000 he steps back with the right foot.
4 Beats: 0.625 right knee touches the road; 1.250 the box base lands on the road, door facing the camera.
5 Peak: box landing at 1.250.
6 Inertia: the box rocks once.
7 Recovery: his hands stay on the box top.
8 Physics: straps fall slack.
9 Camera geometry: the box lands in the near center of the low frame.
10 Music trigger: soft taiko on 0.000; koto begins.

CHAIN B — Door open (00:01.250–00:01.875)
1 State: kneeling beside the box.
2 Force: right arm only.
3 Entry: right hand to the door.
4 Beats: one smooth sideways slide.
5 Peak: door open at 1.875.
6 Inertia: soft wooden knock.
7 Recovery: hand withdraws.
8 Physics: dark interior visible.
9 Camera geometry: the open doorway faces the lens.
10 Music trigger: koto arpeggio.

CHAIN C — Nezuko shrinks and climbs in (00:01.875–00:03.750)
1 State: Nezuko standing at full size beside the box at screen left.
2 Force: knees bend; her body lowers toward the doorway.
3 Entry: 1.875 she looks at Tanjiro and gives a small nod.
4 Beats: 2.500 she crouches toward the doorway and her whole body smoothly shrinks to child size as she lowers (one continuous shrink, no flash); 3.125 she crawls into the box head first; 3.750 her feet disappear inside.
5 Peak: entering the doorway at 3.125.
6 Inertia: the hem of her haori slides in last.
7 Recovery: she is inside by 3.750.
8 Physics: the costume shrinks with her as one object; the muzzle stays on.
9 Camera geometry: she enters toward the lens side of the box; the camera stays still.
10 Music trigger: shakuhachi lullaby phrase from 1.875.

CHAIN D — Door shut, then sunrise (00:03.750–00:05.000)
1 State: Tanjiro kneeling beside the open box with Nezuko inside.
2 Force: right arm slides the door; then his palm rests on the box.
3 Entry: 3.750 his hand moves to the door.
4 Beats: 4.375 the door slides shut with a wooden clack; 5.000 his palm rests flat on the box top — and at that exact moment the first rim of the sun breaks the eastern horizon at the end of the street and golden light floods toward the camera.
5 Peak: the sun rim at 5.000 (only after the door is shut).
6 Inertia: light spreads down the rooftops and across the road over the next beat.
7 Recovery: he lifts his palm at 5.000 to take the straps.
8 Physics: real dawn light — long shadows thrown toward the camera, warm edge light on hair and fabric.
9 Camera geometry: the sun appears at the vanishing point of the street in the static frame.
10 Music trigger: hyoshigi clack at 4.375; full string swell begins in D major at 5.000.

CHAIN E — Shoulder the box (00:05.000–00:06.250)
1 State: kneeling, hands on the straps.
2 Force: legs drive up; the back takes the box's weight.
3 Entry: 5.000 he slips the straps over his shoulders.
4 Beats: 5.625 the straps settle (box on back); 6.250 he stands fully upright.
5 Peak: standing upright at 6.250.
6 Inertia: the box settles a quarter-beat after he stands.
7 Recovery: he squares his shoulders toward the sunrise.
8 Physics: the box is heavier now (Nezuko inside) — he leans forward slightly.
9 Camera geometry: the box rises out of the near frame as he stands; the camera stays still.
10 Music trigger: strings rising.

CHAIN F — Walk into the sunrise (00:06.250–00:10.000)
1 State: Tanjiro standing, the box on his back; Zenitsu and Inosuke behind him.
2 Force: rear-foot push, an even stride.
3 Entry: 6.250 Zenitsu (rubbing his eyes, now awake) steps up on Tanjiro's left and Inosuke (blades lowered) on his right; 6.875 they are shoulder to shoulder.
4 Beats: 7.500 all three step off together toward the sunrise, away from the camera, never looking back; footfalls on 8.125, 8.750, 9.375; at 8.750 Tanjiro lifts his left hand to touch the box strap.
5 Peak: stepping off together on the 7.500 downbeat.
6 Inertia: haori hems and Inosuke's hair swing with the stride.
7 Recovery: the walk continues naturally to the last frame — no freeze.
8 Physics: silhouettes with gold rim light, long shadows reaching back to the lens, ash and dust motes glinting in the sun.
9 Camera geometry: static — they shrink into the sunrise through real distance.
10 Music trigger: taiko plus full ensemble on 7.500; final major chord on 9.375 ringing to 10.000.

[Shot 1]
CAMERA — ONE MAIN BEHAVIOR: STATIC HERO LOCK (zero movement is the film's ending signal)
START POSITION: a real camera standing on the road about 1.5 m behind the spot where the box will land (west of it), lens about 45 cm above the ground (box-door height), optical axis horizontal and aimed east along the center of the street toward the horizon; the road surface is close to the lens; Tanjiro is seen from behind and slightly to one side as he kneels; the street's vanishing point (where the sun will rise) is at the center of the frame.
PHYSICAL PATH: none. MOVEMENT: none. TRIGGER: none permitted. The camera does not move, pan, tilt or rise for any action — the kneel, the door, the shrink, the sunrise, the standing and the walk-away all happen inside this fixed frame.
SUBJECT TRIGGER: not applicable — all change in scale comes from the subjects walking away through real distance.
END POSITION: identical to the start position.
FINAL FRAMING: the three silhouettes small at the center of the street walking into the sunburst at the vanishing point, the box on Tanjiro's back, long shadows reaching back to the lens; NOT a crane-up, NOT a digital zoom.

SHARED ACTION × CAMERA TIMELINE:
00:00.000–00:01.250 — Tanjiro kneels, box down at 1.250 | static. [taiko 0.000]
00:01.250–00:01.875 — door open | static.
00:01.875–00:03.750 — Nezuko nods, shrinks at 2.500, crawls in at 3.125, inside at 3.750 | static. [shakuhachi lullaby]
00:03.750–00:05.000 — door shut 4.375, palm on box, SUN RISES at 5.000 | static. [hyoshigi 4.375, D-major swell 5.000]
00:05.000–00:06.250 — box onto back 5.625, stands 6.250 | static.
00:06.250–00:07.500 — Zenitsu and Inosuke step in beside him | static.
00:07.500–00:10.000 — the three walk into the sunrise, strap touch 8.750 | static. [ensemble 7.500, final chord 9.375]

END STATE / FILM ENDING:
At 00:10.000 the three walk on into the sunrise, small in the center of the frame, the closed box (Nezuko safe inside) on Tanjiro's back; the camera has never moved. This is the end of the film: the final chord rings out over the last frame.

STYLE AND NEGATIVES:
Photorealistic live-action cinema: real actors in real costumes on a real practical set, natural skin texture, real fabric weight, practical lantern and sky light, natural motion blur only on fast motion, 16:9 horizontal. NOT anime, NOT cel-shaded, NOT 3D render, NOT game CG, no plastic skin, no glowing outlines. No on-screen text, subtitles, logos, watermarks, title cards or UI. No dialogue and no lip-sync: only breaths, footsteps, cloth, steel, environment and the score. No extra people, no crowd, no duplicate characters, no extra limbs or fingers, no blade passing through a body, no weapon duplication, no teleporting, no time-of-day jump inside the segment.

overall_soundscape:
Score dominant. Underneath: the box landing, the door sliding open and the wooden clack of it shutting (00:04.375), soft cloth sounds during the shrink, early birdsong starting at 00:05.000, three sets of footsteps in step, Inosuke's blades clinking softly. No dialogue.

non_diegetic_music:
Bars 21–24 of "Before Dawn" (96 BPM, moving from D minor to D major). Soft taiko on 0.000 and a koto arpeggio; a shakuhachi lullaby phrase from 1.875; a hyoshigi clack at 4.375; at 5.000 a full string swell in D major as the sun rises; taiko plus full ensemble on 7.500; a final sustained D-major chord struck on 9.375 and ringing to 10.000. The score ends here.
```

**Chapter-0 rule 8 pre-generation self-check, Seg 6:**

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Camera-movement design reviewed (move serves story/action) | PASS | Static by design (E1#11 ending signal); written MOVEMENT none / TRIGGER none permitted. |
| 2 | Physical camera position (type/position/height/distance/axis/path) | PASS | Lens 45 cm high, 1.5 m behind the box spot, aimed east along the street centre; all scale change comes from real distance. |
| 3 | Action library first, not a static pose collection | PASS | C47, K127, C1; complete chains A–F. |
| 4 | Action ↔ camera share one absolute time-code (1:1) | PASS | Camera has zero motion, so every body accent (1.250, 4.375, 5.000, 6.250, 7.500) plays inside the fixed frame; nothing lags. |
| 5 | Action peaks = framing peaks | PASS | Sunrise peak 05.000 at the street's vanishing point = the frame's centre. |
| 6 | Rhythm & continuity (on beat, natural weight shifts, no slow-walk filler) | PASS | Kneel → door → shrink → shut → sun → stand → join → walk; no filler, the walk continues to the last frame. |
| 7 | Transition hook at segment end | PASS | Film ending: final chord on 09.375, the walk into the sunrise. |
| 8 | Segment self-contained (global rules + BGM inside) | PASS | All global blocks repeated. |
| 9 | Visual consistency (Picture 1 identity, world, props) | PASS | Four characters; the sun appears only after the door is shut (canon); swords sheathed. |
| 10 | Final debug (duplicates, extra characters, pointless camera, repetition, needless stillness) | PASS | No Nezuko in sunlight, no freeze-frame, no crane-up, no extra people. |

**Rule 9 window-by-window check (10 items):** window capacity ✔ · action completeness ✔ · kinetic causality (support foot → pelvis → torso → arm) ✔ · one main result per window ✔ · hero budget ✔ · music timing (all timestamps on the 0.625 s grid; marked as a designed grid, not measured) ✔ · synced camera (no camera move after an action ends) ✔ · transition entry ✔ · anti-repetition ✔ · checkable after generation ✔.
**Machine checks:** NO-DEGREE words = none · 'orbit' only in negatives = True · timestamps in 0–10 s = True · timestamps on the beat grid = True · chains = 6, all with 10 elements = True · all global blocks present = True · no "same as above" style cross-references = True · prompt length 16459 chars · condensed version 2532 chars (≤3500 = True).

---

## 6. Segment-to-segment transition map (exit state = entry state)
| Cut | Exit state (segment N, 10.000) | Entry state (segment N+1, 00.000) | Hook type |
|---|---|---|---|
| 1→2 | Tanjiro's weight arriving on the forward foot, hand on hilt, palm on box, eyes on the alley, blue dusk | same stance, now night with the lanterns lit; he releases the hilt and kneels | gaze + time-jump match on a held stance |
| 2→3 | both stopped, heads up toward a right-side rooftop | demon crouched on that rooftop, siblings seen from behind looking up | eyeline match |
| 3→4 | side profile: demon loading to pounce, Tanjiro low with the blade level, rear heel lifted | demon pounces; Tanjiro launches from that stance | action continuation (load → release), same side position |
| 4→5 | Zenitsu asleep on his feet, hand on hilt; demon on one knee | Zenitsu asleep sinks into his draw stance | subject hand-off by sound (music cutout → held note) |
| 5→6 | Tanjiro rising from the bow, looking at the paling east | Tanjiro facing the paling east, kneels to set the box down | gaze → sky continuity |
| 6 end | three walk into the sunrise, static camera | — | film ending (E1#11 static stop) |

## 7. Condensed generator versions
`/workspace/ds-h3/ds_gen_prompts.json` is an array of 6 objects `{segment, title, duration_seconds, aspect_ratio, reference, global_window, prompt}`. Each `prompt` is English, ≤3500 characters, refers to the cast lineup as `<IMAGE_0>`, and keeps the timestamped action-chain timeline, the physical camera block (START → PATH → TRIGGER → END → FRAMING), prop states and the exit hook.

## 8. Known limits
- The full H3 prompts are long (about 16.5–18.5k characters) because every segment repeats all global rules, which library rule 8.8 requires. If an H3 front-end truncates, the condensed JSON versions keep the essentials.
- The grid has not been onset-verified (no audio exists yet), see the honesty note above.
- The shrink and grow effect, the water ribbon and the lightning streak are VFX-type moves (G0 grade B/S). They are staged with full preparation and recovery windows, but generators may only approximate them.
