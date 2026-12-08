import json, sys
sys.path.insert(0, '/workspace/ds-h3')
exec(open('/workspace/ds-h3/build.py').read())

CITES = {
1: dict(camera="PULL-BACK (reverse follow) → HERO LOCK", hero="—",
 lib="""- **Ch.0 rules:** 0.1 three-layer structure (sustained = breathing/stride), 0.2 entry/exit-state stitching, 0.4 explicit stillness (05.000–06.250 hold), 0.6 ten-element chains (Chains A–E), 0.7 action×camera 1:1 sync (camera stops on the 03.125 foot-plant), 0.8 ten-item self-check, 0.9 time-window capacity (0.625 s accents / 1.25–2.5 s phrases).
- **Ch.E:** E1#4 frame arrives before the hit (waist-up frame already holds the hilt before 05.000); E1#6 lock the camera and let the subject walk into the lens (09.375 step); E1#10 + E5/E6-appendix physical camera writing, no angle words; E2 "solo pose → Static".
- **Ch.I:** I.0 hidden-camera baseline, I.2 slight-low (lens at chest height below the eyes), I.22 perspective response, I.24 8-element shot structure, I.25 define the conditions, not the effect.
- **Chains (adapted for story acting):** C1 lift-and-sink breath engine (sustained layer); C6 traveling-step chain (steady stride, upper body level); K144 "big pose locked, only face and breath move" (hilt-grip hold); E9#3 contact accent (palm on box).
- **Camera libraries:** System B lexicon PULL-BACK + HERO LOCK, PART 4 five-piece camera block; Advanced Combination 02 shot 4 (reverse follow) + Combination 10 (hero lock; the camera answers, never initiates).
- **Case rules:** Kanzaki: weapon state anchor per segment + NO DEGREE LAW + one [Shot 1] per segment; Wuxia-13: local time from 0.000, self-contained, BEAT GRID block, weapon-state hard lock; Production Skill: 0.3 ten principles, 4.2–4.5, 8.2 tags, 8.6–8.7 self-containment, 9.4 internal structure, 12.1 checklist."""),
2: dict(camera="RISE (low start → body rise → eye level) → HERO LOCK", hero="Nezuko emerges and grows (LINE family, 02.500–05.000)",
 lib="""- **Ch.0:** 0.1, 0.2, 0.6 (Chains A–F, ten elements each), 0.7 (camera rise starts at 03.750 with her rise and peaks at 05.000 with her full height), 0.9 (hero given its own 2.5 s window).
- **Ch.E:** E1#5 + E2 "crouch/rise → pedestal mirror" (when she rises, the camera rises); E3 soft/intimate grammar for the contact beat; E9#3 contact accent (head pat 05.625).
- **Ch.G:** G1 LINE family (weight placement → extension → maximum line → head/eyes → hero lock) used for the growth; G3 technical lock (peak 05.000, inertia 05.000–05.625); G5 Hero placement (~13–15 s of 60 s).
- **Ch.I:** I.4 knee-level start (lens 45 cm), ending at I.1 eye level; I.22 perspective response as they walk away; I.24.
- **Chains:** C1 breath engine; C47 back-walk exit (never looking back); K127 fixed camera, subject recedes and shrinks in frame; E9 contact.
- **Camera libraries:** Advanced Combination 05 LOW FOLLOW → RISE WITH BODY → FACE; System B RISE + HERO LOCK; HEIGHT LAW (height changes only through a real rise).
- **Case rules:** Kanzaki prop-state timeline (box ground/open/shut/back) and appearance-vs-state separation; Wuxia local time; Production Skill 4.8 (rise/growth staged as a complete motion)."""),
3: dict(camera="WRAP (walk around the group's right side to a side position) → HERO LOCK", hero="—  (setup; the demon's leap is an AIR chain)",
 lib="""- **Ch.0:** 0.1, 0.2, 0.6 (Chains A–G), 0.7 (the wrap starts on Tanjiro's 02.500 step and stops on Inosuke's 07.500 point), 0.9 (draw fitted in one 0.625 s accent window).
- **Ch.E:** E1#3 camera starts on the release (the step after the landing), E1#8 the frame opens up as the group spreads out; E1#10 physical heights; E6#2 occlusion → reveal (Inosuke passing the lens).
- **Ch.G:** G1 AIR family for the demon's leap (preparation → takeoff → air shape → apex → landing → absorption).
- **Ch.I:** I.13/I.17 rear start behind the siblings, I.11 true side position at the end, I.0, I.23 authenticity lock, I.24.
- **Chains:** C49 rooftop-leap chain (crouch-load, push off the eave, apex, landing with knees absorbing); K6 crouch-and-load predatory crouch (demon on the roof); K145 stamp-to-stop (Inosuke's skid); K144 arm-point command (Inosuke's blades pointing); K146 landing into a wide stance.
- **Camera libraries:** System B WRAP / OCCLUSION / REVEAL / HERO LOCK; SIDE-CHANGE LAW; Advanced Combinations 01 (side travel → shoulder pass) and 06 (arm occlusion → reveal).
- **Case rules:** Kanzaki: a single scheduled draw window, then the EMPTY sheath only, never two blades; Wuxia weapon lock; Production Skill 3.12 (multi-person blocking) and 6.2 (segment-to-segment hooks)."""),
4: dict(camera="TRACK (sideways travel along the street, side position) → HERO LOCK", hero="Water Surface Slash (~51%), Nezuko's spinning kick (the film's only full turn)",
 lib="""- **Ch.0:** 0.4 rotation budget (one full turn in the whole film), 0.6 (Chains A–F), 0.7 (the track starts with the 00.625 launch, speeds up with the 05.000 kick knockback, stops when Inosuke lands at 08.125), 0.9 (hero slash given 2.5 s in stages: launch / coil / slash / land / droplets).
- **Ch.E:** E1#9 + E2 "group moves sideways → parallel truck at the same speed"; E6#3 particle continuity (water droplets, sparks, dust); E7#6 drop and push on heavy accents (handled by subject size, no extra move).
- **Ch.G:** G1 TURN (axis prep → weight transfer → initiation → rotation → exit → open shape) for the kick; G1 LINE/ACCENT for the slash; G3 technical lock timing; G0 grade A/B (no flips); G5 2–4 heroes across the film.
- **Ch.I:** I.3 waist-level camera, I.11 true side, I.22, I.24.
- **Chains (fight adaptation of martial / opera chains):** K148 deflect → hoist → sweeping kick with a waist turn, the weapon drawing an upright circle (structure for the clash and kick); B2 punch + opposite-side kick (kick mechanics); K146 leap with arms spread → wide-stance landing (Inosuke); C7 single-foot turn with the hair whipping late (Nezuko's hair and haori inertia).
- **Camera libraries:** System B TRACK + HERO LOCK; anti-catalogue (no orbit, no camera move on every beat).
- **Case rules:** Kanzaki: in sword sequences, footwork, weight, torso, shoulder, wrist and recovery form one chain (not just blade swings); the sword state is DRAWN from the first frame; Production Skill 4.7 rotation integrity."""),
5: dict(camera="HERO LOCK with one action-triggered WHIP PAN", hero="Thunderclap and Flash (05.000 = 45 s / 75%)",
 lib="""- **Ch.0:** 0.4 written stillness (01.250–03.750 and one beat of silence from 04.375), 0.6 (Chains A–F), 0.7 (the whip pan runs exactly from the dash start at 05.000 to the landing at 05.625), 0.9 (hero apex in a single 0.625 s accent window with a 3.75 s preload before it).
- **Ch.E:** E1#6 lock the camera and let the action reach the lens; E1#7 one decisive whip pan that lands on the new subject; E6#3 particles (ash); E4#4 still-then-explosive contrast.
- **Ch.G:** G1 ACCENT/SIGNATURE (groove → build → accent → sudden shape → lock → release); G3 dime-stop style lock (follow-through crouch); G5 placement at 75%.
- **Ch.I:** I.4 knee-level camera, I.0, I.23, I.24.
- **Chains:** K6 crouch-and-freeze (low predatory crouch, stillness written explicitly) for the sleeping draw stance; C1 breath engine; A23 bow chain (bow → hold → rise; written without angle numbers) for Tanjiro's respectful bow.
- **Camera libraries:** System B WHIP PAN ("one fast physical pan caused by a performer action, immediately followed by stabilization") + HERO LOCK; Advanced Combination 10 (hero lock → performer triggers camera).
- **Case rules:** Kanzaki: a scheduled re-sheath in the timeline (Zenitsu 07.500, Tanjiro 08.125) so the next segment starts SHEATHED; Production Skill 6.4 (cutting the climax)."""),
6: dict(camera="STATIC HERO LOCK (zero movement = the film's ending signal)", hero="Sunrise walk-off (final lock, ~95%)",
 lib="""- **Ch.0:** 0.6 (Chains A–F), 0.7 (camera block written as MOVEMENT none / TRIGGER none permitted so the camera doesn't drift), 0.9.
- **Ch.E:** E1#11 a static camera on the wide closing shot means the piece is over; E4#4 still bookends; E6#11 back-walk exit; E3 a long final take with no cut.
- **Ch.G:** G5 final Hero placed near 90–100%.
- **Ch.I:** I.4/I.16 low lens near the road, I.13/I.14 rear view, I.22 perspective response (they shrink into the sunrise through real distance), I.24.
- **Chains:** C47 back-walk (never looking back); K127 fixed camera, subject recedes from knee-up to full-body distance; C1 breath.
- **Camera libraries:** System B PART 4 zero-motion block; HERO LOCK; anti-catalogue.
- **Case rules:** Kanzaki prop-state timeline (box on the ground → open → Nezuko in → shut → on his back) plus the canon rule that the sun appears only AFTER the door shuts; Production Skill 6.5 (ending design)."""),
}

CHECK_EVID = {
1: ["Camera block written as START → PATH → TRIGGER → END → FRAMING; the pull-back exists to show him walking home, the lock exists for the acting beats.",
    "Real camera 3.0 m → 2.0 m away, lens at 125 cm, aimed at chest and face; backward path; I.0 hidden-camera baseline.",
    "C6 stride, C1 breath, K144 locked pose; every beat is a complete chain, not a static pose.",
    "Camera move 00.000–03.125 is tied to the walk and the 03.125 plant; all accents shared in the timeline.",
    "Peaks 03.750 / 05.000 / 06.875 / 09.375 are framed in a frame that is already locked.",
    "Footfalls on the beat; the stop eases out of the stride; no slow walk to a pose.",
    "Forward step + eyes on the alley → next segment opens in the same stance.",
    "All global blocks repeated (subjects, roles, world, canon, props, action/camera laws, grid, style, sound, music).",
    "<Picture 1> identity only; the street is locked; one person visible.",
    "Checked: no extra people, no Nezuko visible, no drawn blade, no repeated gestures, stillness only where written (05.000–06.250)."],
2: ["RISE is the single main move, motivated by the growth; then a lock.",
    "Lens 45 cm → 150 cm, 1.6 m away; the height change is a real vertical rise.",
    "C1, C47, K127 + LINE hero; every action is a chain with a completion moment.",
    "Rise 03.750–05.000 = her rise and growth 03.750–05.000; pat 05.625 is a shared accent.",
    "Full-height peak 05.000 = camera reaches eye level 05.000.",
    "Kneel → door → growth → pat → re-shoulder → walk, each window 0.625–2.5 s; no filler.",
    "Head snap to the right rooftop at 09.375 → next segment opens on the rooftop demon.",
    "All global blocks repeated.",
    "Only two characters; the box state changes are explicit; the muzzle stays on.",
    "No duplicate Nezuko, no flash or morph cut, the growth is one continuous process, no idle standing."],
3: ["WRAP motivated by the shielding step; it ends in the classic side-profile standoff.",
    "1.5 m behind the siblings at 110 cm → right side of the street, 4 m away; the side change is a readable walk around the right side.",
    "C49, K6, K145, K144, K146; complete chains A–G.",
    "Wrap 02.500–07.500 is tied to the step, the draw and Inosuke's point; occlusion at 06.250 = Inosuke's pass.",
    "Landing 02.500, draw 04.375 and point 07.500 coincide with framing beats.",
    "Entrances are staggered one per window (5.000 Zenitsu, 6.250 Inosuke); no overlapping hero actions.",
    "Mirrored pounce load at 09.375 → next segment opens with the clash.",
    "All global blocks repeated.",
    "Exactly five characters; Zenitsu sheathed; Inosuke two blades; one Tanjiro blade + empty sheath after 04.375.",
    "No extra demons or villagers; the draw happens once; no blade passes through a body; no camera orbit."],
4: ["TRACK motivated by the demon's knockback path; lock at the end.",
    "Right side of the street, 4 m away, lens at 95 cm, travelling sideways about 3 m; aimed across the street.",
    "K148, B2, K146, C7 + TURN/LINE heroes; complete chains A–F.",
    "Track start 00.625 = launch; speed-ups at 01.875 and 05.000 = knockbacks; stop 08.125 = Inosuke's landing.",
    "Slash 01.875, kick 05.000 and cross slash 07.500 land as framing peaks while the camera is travelling or settling.",
    "Pounce → slash → duck → kick → leap → slash → reset; hero windows 2.5 s / 1.875 s / 2.5 s; one full turn in the whole film.",
    "Zenitsu falls asleep at 09.375 with his hand on the hilt → next segment's sleeping draw stance.",
    "All global blocks repeated.",
    "Tanjiro DRAWN for the whole segment, box closed and empty, Zenitsu sheathed, Inosuke two blades.",
    "No gore (claws spark, no blood); no second turn; no camera orbit; no beat-by-beat camera bob."],
5: ["Lock + one whip pan, triggered only by the dash.",
    "Lens 50 cm high, 2.0 m from Zenitsu; the pan is a physical pivot on the spot.",
    "K6, C1, A23 + ACCENT hero; complete chains A–F.",
    "Whip pan 05.000–05.625 = dash start to landing; clicks 07.500 and 08.125 and the bell at 08.125 are shared.",
    "The lightning streak passes the lens exactly at 05.000; the head separates at 06.250 inside a locked frame.",
    "Long written stillness → one-beat silence → explosion; the bow fits 1.25 s.",
    "Tanjiro looks at the paling east at 09.375–10.000 → next segment, pre-dawn.",
    "All global blocks repeated.",
    "Five characters; both swords re-sheathed by 08.125; no blood.",
    "No gore detail, no second strike, no repeated whip pan, stillness only where written."],
6: ["Static by design (E1#11 ending signal); written MOVEMENT none / TRIGGER none permitted.",
    "Lens 45 cm high, 1.5 m behind the box spot, aimed east along the street centre; all scale change comes from real distance.",
    "C47, K127, C1; complete chains A–F.",
    "Camera has zero motion, so every body accent (1.250, 4.375, 5.000, 6.250, 7.500) plays inside the fixed frame; nothing lags.",
    "Sunrise peak 05.000 at the street's vanishing point = the frame's centre.",
    "Kneel → door → shrink → shut → sun → stand → join → walk; no filler, the walk continues to the last frame.",
    "Film ending: final chord on 09.375, the walk into the sunrise.",
    "All global blocks repeated.",
    "Four characters; the sun appears only after the door is shut (canon); swords sheathed.",
    "No Nezuko in sunlight, no freeze-frame, no crane-up, no extra people."],
}
ITEMS = ["1 Camera-movement design reviewed (move serves story/action)", "2 Physical camera position (type/position/height/distance/axis/path)",
         "3 Action library first, not a static pose collection", "4 Action ↔ camera share one absolute time-code (1:1)", "5 Action peaks = framing peaks",
         "6 Rhythm & continuity (on beat, natural weight shifts, no slow-walk filler)", "7 Transition hook at segment end", "8 Segment self-contained (global rules + BGM inside)",
         "9 Visual consistency (Picture 1 identity, world, props)", "10 Final debug (duplicates, extra characters, pointless camera, repetition, needless stillness)"]

BGM = """Epic cinematic Japanese period film score titled "Before Dawn", exactly 60.000 seconds, 96 BPM, 4/4 time, no pickup (first downbeat at 0.000 s), 24 bars, mostly D minor and resolving to D major at 50.0 s. Instruments: odaiko and shime-daiko taiko drums, shamisen, koto, shakuhachi, hyoshigi wooden clappers, a temple bell, and a full string orchestra with low brass. Purely instrumental, no vocals, no dialogue.
Structure (bar numbers / seconds):
Bars 1–4 (0.0–10.0) DUSK: solo shakuhachi melody over a gentle koto arpeggio; soft odaiko on the 0.0 and 2.5 downbeats; one sharp shamisen pluck at 3.75 and a low string drone entering; hyoshigi clap at 5.0; koto harmonic at 6.875; taiko and a rising string swell at 7.5.
Bars 5–8 (10.0–20.0) LANTERNS: a tender koto "Nezuko theme" over warm strings, soft shime-daiko on beats 2 and 4; soft taiko at 11.875; koto glissando at 12.5; strings crescendo from 13.75 to a warm peak at 15.0; koto harmonic at 15.625; shime-daiko accent at 17.5; sudden low string tremolo and a sharp shamisen pluck at 19.375.
Bars 9–12 (20.0–30.0) AMBUSH: low strings and brass hit at 20.0, then a driving eighth-note string ostinato; rising whoosh at 21.25; big odaiko hit at 22.5; metallic shamisen slap with a steel ring at 23.75; nervous pizzicato flurry at 25.0; taiko roll from 26.25 into a full-ensemble hit at 27.5; tension drone with heartbeat taiko on every beat, building to 29.375.
Bars 13–16 (30.0–40.0) BATTLE: taiko on every beat, shamisen driving eighth notes, string ostinato, brass; full-ensemble downbeat at 30.0; cymbal and water-swell at 31.875; shamisen stab at 33.125; taiko and brass hit at 35.0; taiko roll from 36.25 into a full-ensemble hit at 37.5; everything cuts out at 39.375 except one high held string note.
Bars 17–20 (40.0–50.0) THUNDERCLAP: near silence, a high sustained string harmonic with soft heartbeat taiko at 40.0, 41.25, 42.5 and 43.75; complete silence from 44.375; a massive taiko, cymbal and brass hit with a thunder crack at 45.0; a descending koto line over mournful strings from 46.25; a crisp click accent at 47.5; a single temple bell strike at 48.125; a soft shakuhachi breath at 49.375.
Bars 21–24 (50.0–60.0) DAWN: soft taiko at 50.0 and a koto arpeggio; shakuhachi lullaby phrase from 51.875; hyoshigi clack at 54.375; a full string swell modulating to D major at 55.0 (sunrise); taiko and full ensemble at 57.5; a final sustained D-major chord struck at 59.375 and ringing out to 60.0. Clean ending, no fade-in, nothing quiet or empty at the start or the end."""

def grid_table():
    rows = ["| Seg | Bars | Global window | Downbeats (global s) | Phrase starts | Key accents (local s → body/camera) |", "|---|---|---|---|---|---|"]
    acc = {1:"3.750 scent head-snap · 5.000 hilt grip · 6.875 box touch · 9.375 step (camera stop 3.125)",
           2:"1.875 box down · 2.500 door · 5.000 full height = camera eye level · 5.625 pat · 9.375 alert",
           3:"2.500 demon lands · 3.750 draw · 5.000 Zenitsu · 6.250 Inosuke (occlusion) · 7.500 standoff = camera lock",
           4:"1.875 Water Surface Slash · 5.000 kick impact · 7.500 cross slash · 8.125 camera stop · 9.375 Zenitsu sleeps",
           5:"4.375 silence · 5.000 Thunderclap and Flash = whip pan · 6.250 head off · 7.500/8.125 sheath clicks · 8.125 bow",
           6:"1.250 box down · 4.375 door shut · 5.000 SUNRISE · 7.500 walk-off · 9.375 final chord"}
    for n in range(1,7):
        g=(n-1)*10
        rows.append(f"| {n} | {(n-1)*4+1}–{n*4} | {g:02d}.000–{g+10:02d}.000 | {g}.0 / {g+2.5} / {g+5}.0 / {g+7.5} | {g}.0, {g+5}.0 | {acc[n]} |")
    return "\n".join(rows)

LEDGER = """| Prop | Seg 1 | Seg 2 | Seg 3 | Seg 4 | Seg 5 | Seg 6 |
|---|---|---|---|---|---|---|
| Tanjiro katana | SHEATHED (hand on hilt 05.000) | SHEATHED | SHEATHED → **DRAW 03.750–04.375** → DRAWN, empty sheath | DRAWN all, empty sheath | DRAWN → **sheathed 07.500–08.125** | SHEATHED |
| Wooden box | ON BACK, CLOSED, Nezuko inside | back → ground 01.875 → OPEN 02.500 → Nezuko out → SHUT 06.875 → back 07.500 (empty) | ON BACK, CLOSED, empty | ON BACK, CLOSED, empty | ON BACK, CLOSED, empty | back → ground 01.250 → OPEN 01.875 → Nezuko in 03.750 → SHUT 04.375 → back 05.625 (Nezuko inside) |
| Zenitsu katana | — | — | SHEATHED | SHEATHED (hand to hilt 09.375) | SHEATHED → **draw-cut 05.000** → **re-sheathed 07.500** | SHEATHED |
| Inosuke 2 katanas | — | — | both in hands | both in hands | both lowered | both lowered |
| Nezuko muzzle | (inside box) | ON | ON | ON | ON | ON (inside box from 03.750) |
| Sunlight | setting sun (Nezuko boxed) | none | none | none | none | **sun only at 05.000, after door shut 04.375** |

Exit = entry check: S1 out (sheathed, box on back closed) = S2 in ✔ · S2 out (sheathed, box on back closed empty) = S3 in ✔ · S3 out (DRAWN, box on back) = S4 in ✔ · S4 out (Tanjiro DRAWN, Zenitsu sheathed) = S5 in ✔ · S5 out (both sheathed, box on back) = S6 in ✔"""

TRANS = """| Cut | Exit state (segment N, 10.000) | Entry state (segment N+1, 00.000) | Hook type |
|---|---|---|---|
| 1→2 | Tanjiro's weight arriving on the forward foot, hand on hilt, palm on box, eyes on the alley, blue dusk | same stance, now night with the lanterns lit; he releases the hilt and kneels | gaze + time-jump match on a held stance |
| 2→3 | both stopped, heads up toward a right-side rooftop | demon crouched on that rooftop, siblings seen from behind looking up | eyeline match |
| 3→4 | side profile: demon loading to pounce, Tanjiro low with the blade level, rear heel lifted | demon pounces; Tanjiro launches from that stance | action continuation (load → release), same side position |
| 4→5 | Zenitsu asleep on his feet, hand on hilt; demon on one knee | Zenitsu asleep sinks into his draw stance | subject hand-off by sound (music cutout → held note) |
| 5→6 | Tanjiro rising from the bow, looking at the paling east | Tanjiro facing the paling east, kneels to set the box down | gaze → sky continuity |
| 6 end | three walk into the sunrise, static camera | — | film ending (E1#11 static stop) |"""

md = []
md.append("""# "Before Dawn" — Demon Slayer Live-Action Short · H3 Prompt Pack (6 × 10.000 s)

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
""" + BGM + """
```

### Beat grid (96 BPM · beat 0.625 s · bar 2.500 s · phrase 5.000 s · 1 segment = 4 bars = 16 beats)
Local grid used inside every segment: `0.000 D/P · 0.625 · 1.250 · 1.875 · 2.500 D · 3.125 · 3.750 · 4.375 · 5.000 D/P · 5.625 · 6.250 · 6.875 · 7.500 D · 8.125 · 8.750 · 9.375` (D = bar downbeat, P = phrase start). Every action and camera timestamp in the pack sits on this grid (machine-checked).

""" + grid_table() + """

## 3. Whole-film prop-state ledger (Kanzaki §4: appearance rules ≠ state rules)
""" + LEDGER + """

## 4. Segment index
| Seg | Global | Title | Story beat | One main camera behavior | Hero |
|---|---|---|---|---|---|""")
for s in SEGS:
    c = CITES[s['n']]
    md.append(f"| {s['n']} | {(s['n']-1)*10:02d}.000–{s['n']*10:02d}.000 | {s['title']} | {s['summary']} | {c['camera']} | {c['hero']} |")
md.append("""
Hero distribution (G5 says 2–4 per piece): Nezuko's growth ~15 s (25%) · Water Surface Slash ~32 s (53%) · Thunderclap and Flash 45.0 s (75%) · sunrise walk-off ~57 s (95%). Rotation budget (0.4 / Production Skill 4.7): **one** full body turn in the whole film (Nezuko's kick, Seg 4).

---

## 5. H3 copy-ready prompts (each one is complete; paste it alone with `<Picture 1>` and its optional `<Audio 1>`)
""")
for s, p, r in zip(SEGS, PROMPTS, RES):
    n = s['n']; c = CITES[n]
    md.append(f"""### SEG{n:02d} — 10.000s | Global {(n-1)*10:02d}.000–{n*10:02d}.000 | Bars {s['bars']} | {s['title']}
- **Story:** {s['summary']}
- **Main camera behavior:** {c['camera']}
- **Hero:** {c['hero']}
- **Library sections / chain IDs used:**
{c['lib']}

**Copy-ready H3 prompt:**
```text
{p.strip()}
```

**Chapter-0 rule 8 pre-generation self-check, Seg {n}:**

| # | Item | Result | Evidence |
|---|---|---|---|""")
    for it, ev in zip(ITEMS, CHECK_EVID[n]):
        md.append(f"| {it.split(' ',1)[0]} | {it.split(' ',1)[1]} | PASS | {ev} |")
    md.append(f"""
**Rule 9 window-by-window check (10 items):** window capacity ✔ · action completeness ✔ · kinetic causality (support foot → pelvis → torso → arm) ✔ · one main result per window ✔ · hero budget ✔ · music timing (all timestamps on the 0.625 s grid; marked as a designed grid, not measured) ✔ · synced camera (no camera move after an action ends) ✔ · transition entry ✔ · anti-repetition ✔ · checkable after generation ✔.
**Machine checks:** NO-DEGREE words = {'none' if r['no_degree_language'] else 'FOUND'} · 'orbit' only in negatives = {r['orbit_only_negated']} · timestamps in 0–10 s = {r['timestamps_within_0_10']} · timestamps on the beat grid = {r['timestamps_on_beat_grid']} · chains = {r['chains_count']}, all with 10 elements = {r['every_chain_has_10_elements']} · all global blocks present = {all(v for k,v in r.items() if k.startswith('has_'))} · no "same as above" style cross-references = {r['no_cross_reference']} · prompt length {r['prompt_chars']} chars · condensed version {r['condensed_len']} chars (≤3500 = {r['condensed_le_3500']}).

---
""")
md.append("""## 6. Segment-to-segment transition map (exit state = entry state)
""" + TRANS + """

## 7. Condensed generator versions
`/workspace/ds-h3/ds_gen_prompts.json` is an array of 6 objects `{segment, title, duration_seconds, aspect_ratio, reference, global_window, prompt}`. Each `prompt` is English, ≤3500 characters, refers to the cast lineup as `<IMAGE_0>`, and keeps the timestamped action-chain timeline, the physical camera block (START → PATH → TRIGGER → END → FRAMING), prop states and the exit hook.

## 8. Known limits
- The full H3 prompts are long (about 16.5–18.5k characters) because every segment repeats all global rules, which library rule 8.8 requires. If an H3 front-end truncates, the condensed JSON versions keep the essentials.
- The grid has not been onset-verified (no audio exists yet), see the honesty note above.
- The shrink and grow effect, the water ribbon and the lightning streak are VFX-type moves (G0 grade B/S). They are staged with full preparation and recovery windows, but generators may only approximate them.
""")
open('/workspace/ds-h3/ds_h3_full_prompts.md','w').write("\n".join(md))
print('MD written', sum(len(x) for x in md))
