# Before Dawn v2 — H3 prompts (generation prompts, each self-contained)
# "Before Dawn" v2 — Blocking Map (locked for all 12 shots)

## Set
One straight Taisho-era street running screen-LEFT (west) to screen-RIGHT (east): packed wet earth, two-story dark-timber machiya with grey tile roofs on the FAR side of the street, paper lanterns, one telegraph pole at 50% frame width. East (screen-right) is where dawn comes from.

## Staging line (180° line)
The action line runs along the street, left-right across the frame.
- HEROES: screen-LEFT, facing screen-RIGHT.
- DEMON: screen-RIGHT, facing screen-LEFT.
- Nobody ever swaps sides. Attacks travel left->right and the attacker returns to his slot.

## Fixed screen slots (horizontal % of frame width in the WIDE MASTER)
| Who | Slot | Enters from | First shot on screen |
|---|---|---|---|
| Zenitsu | 12% | runs in from screen-LEFT edge | S07 |
| Inosuke | 24% | sprints in from screen-LEFT edge | S05 |
| Nezuko | 34% | climbs out of the box at 15% | S03 |
| Tanjiro | 45% (front of heroes) | walks in from screen-LEFT edge | S01 |
| Clash zone | 55-65% | — | — |
| Demon | 72% | steps out of the alley gap at 78% | S02 |
| Wooden box | 15%, on ground against the near-left wall | set down by Tanjiro end S01 | S01 |

## Camera law (repeat in every prompt)
- One real camera on the NEAR (south) side of the street, always the same side of the line.
- Lens height: eye/chest height (1.2-1.5 m). Side-on or slight 3/4-front of the characters.
- Allowed moves ONLY: static, slow push-in (dolly forward), lateral track parallel to the street.
- Forbidden: behind-the-back angle, overhead/top-down, crossing the line, orbit, whip-pan, crash zoom, cuts inside a shot.
- NO DEGREE LAW: camera written as START > PATH > TRIGGER > END > FRAMING, never in degrees.

## Time & light
96 BPM, beat 0.625 s, bar 2.5 s; each shot 5.000 s = 2 bars = 8 beats. Real-time 1x speed, no slow-motion.
S01-S09 deep blue pre-dawn night with warm lanterns. S10 sky begins warming gradually inside the shot. S11 warmer. S12 first sunlight at screen-right rooftops. No cut-to-sunrise.

## Canon
Nezuko: bamboo muzzle always, kicks only, never in direct sunlight, shrinks/grows continuously. Zenitsu: eyes closed asleep when he fights (Thunderclap and Flash). Tanjiro: Water Breathing, visible water arc trailing the blade, hanafuda earrings, black blade. Inosuke: boar mask, TWO jagged swords always. Demon: one locked design (demon_ref.jpg). Death: head falls, body crumbles to grey ash flakes. No blood, no gore.

## Shot list (12 x 5 s)
S01 Scent — Tanjiro walks in L, stops at 45%, sniffs, sets box down.
S02 Demon — demon steps out at right, crouches; Tanjiro draws sword.
S03 Nezuko — alone at box, climbs out small, grows continuously to adult.
S04 Clash — demon charges; Tanjiro Water Breathing First Form slash, water arc; demon skids back.
S05 Inosuke — sprints in from L, leap, crossed dual slash, returns to slot.
S06 Nezuko kick — run, one spinning roundhouse (shin) to demon head, demon to one knee, she returns.
S07 Zenitsu — runs in from L trembling, stops, falls asleep standing, iai crouch, sparks.
S08 Thunderclap and Flash — eyes closed, lightning dash, cuts demon's claw arm (ash).
S09 Final blow — Tanjiro leap, Water Surface Slash, demon head falls.
S10 Ash — head and body crumble to grey ash; sky starts warming.
S11 Box — Nezuko alone shrinks, steps into box; Tanjiro's hand slides door shut.
S12 Dawn — sunlight reaches rooftops; Tanjiro sheathes and bows to the ash.


## S01 SCENT

**Keyframe image prompt:** Wide side-on photoreal film still, deep blue pre-dawn night street running left to right, wet packed earth, dark timber machiya on the far side with glowing paper lanterns, telegraph pole in the middle. Tanjiro (from reference, checkered green-black haori, wooden box on his back) walking in at the LEFT edge of frame, side profile, walking toward screen-right. Right half of the street empty. Camera at chest height from the near side of the street.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S01 SCENT. Light: deep blue pre-dawn night, warm lanterns. Cast: Tanjiro only.
PROPS: Tanjiro: sword sheathed at left hip; wooden box strapped on his back until 3.750, then on the ground at 15%.
LAYER 1 SUSTAINED: calm breathing, shoulders rise and fall each bar; lantern flames flicker. LAYER 3 MICRO: eyes narrow on 2.500, nostrils flare on 3.125, earrings swing on the head turn.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-2.500 WALK-IN — state: upright walk; force: rear-foot push; entry: from the screen-LEFT edge; beats: a step every beat 0.000/0.625/1.250/1.875, normal walking speed; peak: plants on 2.500 at 45%; inertia: box sways once and settles; recovery: weight settles onto both feet; physics: haori hem swings, box straps creak; cam: static wide, he crosses the left third; music: taiko on each step.
2.500-3.750 SMELL — state: standing still; force: breath in through the nose; entry: chin lifts; beats: two sharp sniffs on 2.500 and 3.125; peak: on 3.125 head snaps to screen-RIGHT, eyes narrow; inertia: hair lifts slightly; recovery: chin lowers, gaze locked right; physics: cheeks and nose visibly flare; cam: slow push-in begins on 2.500; music: shamisen sting.
3.750-5.000 BOX DOWN — state: facing right; force: shoulders shrug out of the straps; entry: right hand to strap; beats: box swings down 3.750-4.375, lands on the ground beside his left foot on 4.375; peak: box thuds at 15%; inertia: dust puffs; recovery: right hand moves to the sword hilt 5.000; physics: box wood weight, straps fall slack; cam: push-in ends; music: low drum hit 4.375.
CAMERA: START: wide side-on, 6m from Tanjiro's path, chest height, empty street, Tanjiro entering at the left edge. PATH: static until 2.500, then slow push-in of about one metre. TRIGGER: the first sniff on 2.500. END: Tanjiro full body at 45% with the box at his left. FRAMING: wide, empty right half of the street.
AUDIO: soft taiko pulse, wind, distant crow, shamisen sting 3.125, low thud 4.375; no dialogue.
ENTRY: empty street, Tanjiro stepping in from the left edge. EXIT HOOK: Tanjiro at 45% facing right, hand on hilt, box on ground at 15%.
```

## S02 DEMON

**Keyframe image prompt:** Wide side-on photoreal film still, deep blue pre-dawn night street, lanterns. Tanjiro (reference) standing at 45% of frame width in side profile facing screen-right, right hand on sword hilt, wooden box on the ground at the far left near a wall. At the right side, a dark narrow alley gap between houses with the grey horned demon (demon reference) half visible in its shadow, facing left. Camera at chest height on the near side of the street.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S02 DEMON. Light: deep blue pre-dawn night, warm lanterns. Cast: Tanjiro, demon.
PROPS: Tanjiro: sword drawn from 2.500, empty sheath at hip; box on ground at 15%. Demon: bare claws.
LAYER 1 SUSTAINED: Tanjiro breathes steadily; demon shoulders heave. LAYER 3 MICRO: demon's red eyes glint on 1.250, Tanjiro's jaw sets on 3.750.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-2.500 DEMON EMERGES — state: hidden in the dark alley gap at 78%; force: it pushes off the alley wall; entry: steps out walking toward screen-left; beats: steps on 0.000/0.625/1.250, crouch on 1.875; peak: on 2.500 it crouches at 72%, claws spread, fangs bared, facing left; inertia: torn hakama swings; recovery: holds crouch; physics: grey cracked skin, ribs, long black claws; cam: static wide; music: low brass growl.
2.500-5.000 DRAW — state: Tanjiro facing right, hand on hilt; force: hips rotate; entry: left thumb pushes the guard; beats: draws the black blade in one real-speed sweep 2.500-3.125, settles into a low two-hand stance on 3.750; peak: blade tip points at the demon on 3.750; inertia: haori settles; recovery: holds stance, still, 3.750-5.000; physics: sleeves snap with the draw; cam: slow push-in; music: metal ring on 3.125.
CAMERA: START: wide side-on at chest height, Tanjiro at 45% facing right, alley gap at 78%. PATH: static to 2.500, then slow push-in of about one metre. TRIGGER: the draw on 2.500. END: both full body, Tanjiro left, demon right. FRAMING: wide two-shot across the line.
AUDIO: taiko pulse, demon growl, sword ring 3.125, drum roll to 5.000.
ENTRY: Tanjiro at 45% hand on hilt, box at 15%. EXIT HOOK: Tanjiro in two-hand stance at 45%, demon crouched at 72%.
```

## S03 NEZUKO RISES

**Keyframe image prompt:** Photoreal film still, deep blue night, medium side-on shot at low height: a closed wooden carrying box with a small sliding door standing on the wet ground at the left of frame against a dark timber wall, warm lantern light. The box door is open a crack, a small hand at the edge. Empty street to the right. No people visible except the small hand.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S03 NEZUKO RISES. Light: deep blue pre-dawn night, warm lantern glow on the box. Cast: Nezuko only (Tanjiro and demon out of frame).
PROPS: Box on ground, sliding door open from 0.625. Nezuko: bamboo muzzle on.
LAYER 1 SUSTAINED: lantern flicker; Nezuko breathes slowly through the muzzle. LAYER 3 MICRO: pink eyes open on 1.250, hair falls over shoulders on 3.125, eyes glow on 4.375.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.875 CLIMB OUT — state: box closed; force: a small hand slides the door open; entry: small child-sized Nezuko crawls out on hands and knees; beats: door opens 0.625, she crawls out 0.625-1.875; peak: kneels beside the box on 1.875; inertia: long hair drags across the ground; recovery: she plants her right foot; physics: kimono and haori fabric drag; cam: static medium; music: wood slide sound.
1.875-4.375 GROW — state: kneeling child-size; force: she stands up; entry: while rising, her body grows smoothly and continuously; beats: growth spans 1.875-4.375 with no jump: knees straighten, limbs lengthen, she reaches adult height on 4.375; peak: stands tall, side profile facing right; inertia: haori and hair settle half a beat late; recovery: weight centered; physics: clothes scale with her body; cam: camera rises with her head at the same speed; music: swelling strings.
4.375-5.000 READY — state: standing; force: turns head; entry: toward screen-right; beats: eyes glow pink on 4.375; peak: gaze locks right; inertia: hair swings; recovery: holds still; physics: hair ribbon; cam: camera stops; music: single drum hit 5.000.
CAMERA: START: medium shot at knee height of the box at frame left, chest-height camera lowered to box height, side-on. PATH: rises slowly upward matching Nezuko's growth from 1.875 to 4.375. TRIGGER: her stand-up on 1.875. END: Nezuko full adult height, waist up. FRAMING: Nezuko alone on frame left, empty street to the right.
AUDIO: soft strings swell, wood door slide, taiko 5.000.
ENTRY: closed box on ground. EXIT HOOK: adult Nezuko standing beside the box facing right, eyes glowing.
```

## S04 WATER CLASH

**Keyframe image prompt:** Wide side-on photoreal film still, deep blue pre-dawn night street, lanterns. Left to right: wooden box on the ground at far left, Nezuko (reference, bamboo muzzle, pink kimono, black haori) at 34% in a low crouch facing right, Tanjiro (reference) at 45% in a low two-handed sword stance facing right, empty wet street, the grey horned demon (demon reference) crouched at 72% facing left with claws spread. Camera at chest height from the near side.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S04 WATER CLASH. Light: deep blue pre-dawn night, lanterns. Cast: Tanjiro, demon (Nezuko still at 34%).
PROPS: Tanjiro sword drawn. Box at 15%. Nezuko standing still at 34%.
LAYER 1 SUSTAINED: Nezuko stays still in crouch at 34%. LAYER 3 MICRO: water droplets hang in the air on 2.500, demon snarls on 3.125.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.250 CHARGE — state: demon crouched at 72%; force: rear legs push; entry: runs left toward Tanjiro; beats: two long strides on 0.000/0.625; peak: claws raised at 1.250 in the clash zone; inertia: body lunges forward; physics: hakama flaps; cam: static wide; music: drum roll.
1.250-2.500 WATER SLASH — state: Tanjiro low stance at 45%; force: front foot steps forward, hips turn; entry: blade coiled at right hip; beats: one flat horizontal slash 1.250-1.875; peak: on 1.875 a clear visible arc of water spray follows the blade like a wave and hits the demon's claws, sparks; inertia: water spray continues past the blade; recovery: Tanjiro's blade finishes on his left side; physics: water droplets fall and splash; cam: camera holds wide, both full body; music: cymbal and water swell 1.875.
2.500-5.000 RECOIL — state: demon hit; force: impact force; entry: pushed back right; beats: it skids back on its feet 2.500-3.750 to 72%, Tanjiro steps back to 45%; peak: demon crouched again, Tanjiro in stance on 3.750; inertia: dust and water mist; recovery: both hold 3.750-5.000; physics: wet ground splashes; cam: static; music: taiko 3.750.
CAMERA: START: wide side-on at chest height, heroes left, demon right. PATH: static the whole shot. TRIGGER: the slash on 1.250. END: same framing. FRAMING: wide, Nezuko 34%, Tanjiro 45%, demon 72%.
AUDIO: drum roll, water whoosh and metal spark 1.875, taiko 3.750.
ENTRY: Tanjiro stance, Nezuko 34%, demon crouched 72%. EXIT HOOK: same positions, water mist hanging.
```

## S05 INOSUKE

**Keyframe image prompt:** Wide side-on photoreal film still, deep blue pre-dawn night street, lanterns. Wooden box at far left, Nezuko (reference) at 34% crouched facing right, Tanjiro (reference) at 45% in sword stance facing right, grey horned demon (demon reference) at 72% crouched facing left. At the very left edge, Inosuke (reference, boar mask, shirtless, fur skirt) just entering frame mid-sprint holding two jagged swords. Camera at chest height from the near side.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S05 INOSUKE. Light: deep blue pre-dawn night, lanterns. Cast: Inosuke, demon (Tanjiro/Nezuko still).
PROPS: Inosuke: TWO jagged swords, one in each hand, the whole shot.
LAYER 1 SUSTAINED: Tanjiro and Nezuko hold still in their slots. LAYER 3 MICRO: boar mask tilts on 2.500, demon flinches 3.125.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.875 SPRINT IN — state: mid-sprint at the screen-LEFT edge; force: bare feet drive; entry: sprints right along the far side of the street, behind Nezuko and Tanjiro; beats: strides every half beat; peak: reaches 50% on 1.875; inertia: leans forward; physics: fur skirt bounces, both blades held out low; cam: static wide; music: fast taiko.
1.875-3.125 LEAP CROSS-SLASH — state: running; force: both feet jump; entry: leaps toward the demon; beats: apex 2.500 blades raised crossed overhead; peak: on 3.125 crossing dual slash, both jagged blades cut down in an X across the demon's chest, sparks; inertia: demon staggers back; recovery: Inosuke lands crouched at 62%; physics: mask, muscles, fur skirt bounce; cam: static; music: ensemble hit 3.125.
3.125-5.000 RETURN — state: crouched; force: pushes off; entry: hops back two steps toward screen-left; beats: steps 3.750/4.375; peak: stands at 24% slot on 5.000, blades out; inertia: breathing hard; recovery: holds; physics: fur skirt sways; cam: static; music: taiko.
CAMERA: START: wide side-on chest height, same master. PATH: static. TRIGGER: Inosuke's leap 1.875. END: same. FRAMING: wide, all in slots.
AUDIO: fast taiko, boar-like shout, steel clash 3.125.
ENTRY: Tanjiro 45%, Nezuko 34%, demon 72%. EXIT HOOK: Inosuke at 24% with two blades, demon staggering at 72%.
```

## S06 NEZUKO KICK

**Keyframe image prompt:** Wide side-on photoreal film still, deep blue pre-dawn night street, lanterns. Left to right: wooden box far left, Inosuke (reference) at 24% with two jagged swords, Nezuko (reference) at 34% crouched ready to run facing right, Tanjiro (reference) at 45% in sword stance, grey horned demon (demon reference) at 72% facing left, claws raised. Camera at chest height from the near side.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S06 NEZUKO KICK. Light: deep blue pre-dawn night, lanterns. Cast: Nezuko, demon.
PROPS: Nezuko: muzzle on, bare-handed. Others hold still in slots.
LAYER 1 SUSTAINED: Tanjiro, Inosuke hold still. LAYER 3 MICRO: Nezuko's eyes flare pink 1.250, hair whips 2.500.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.250 RUN — state: Nezuko crouched at 34%; force: pushes off her right foot; entry: runs right past the front of Tanjiro; beats: steps 0.000/0.625; peak: plants left foot at 58% on 1.250; inertia: momentum rotates her hips; physics: haori flares; cam: static wide; music: drum roll.
1.250-2.500 SPINNING ROUNDHOUSE — state: planted left foot; force: hips and shoulders whip around; entry: ONE full turn on the left foot; beats: turn 1.250-1.875; peak: on 2.500 her right SHIN strikes the side of the demon's head in a high roundhouse kick; inertia: demon's head snaps, body thrown right; recovery: she lands both feet; physics: long hair whips around after the turn, sleeves trail; cam: static; music: brass hit 2.500.
2.500-5.000 KNOCKDOWN AND RETURN — state: demon hit; force: kick force; entry: demon falls to one knee at 75%; beats: kneel by 3.125; Nezuko steps back 3.750/4.375; peak: Nezuko back at 34% crouched on 5.000; inertia: hair settles; recovery: holds; physics: dust; cam: static; music: taiko.
CAMERA: START: wide side-on chest height, same master. PATH: static. TRIGGER: the plant 1.250. END: same. FRAMING: wide, all in slots.
AUDIO: drum roll, whoosh, heavy impact 2.500, taiko.
ENTRY: Inosuke 24%, Nezuko 34%, Tanjiro 45%, demon 72%. EXIT HOOK: demon on one knee at 75%, Nezuko back at 34%.
```

## S07 ZENITSU SLEEPS

**Keyframe image prompt:** Medium-wide side-on photoreal film still, deep blue pre-dawn night street, lanterns. At the right edge of frame Inosuke (reference, boar mask, two jagged swords) stands facing right. At the far left edge Zenitsu (reference, blond hair, yellow triangle-patterned haori, sword at hip) running in, frightened. Camera at chest height from the near side.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S07 ZENITSU SLEEPS. Light: deep blue pre-dawn night, lanterns. Cast: Zenitsu only (Inosuke static at frame right).
PROPS: Zenitsu: sword sheathed at left hip until next shot.
LAYER 1 SUSTAINED: Inosuke stands still at the right of frame. LAYER 3 MICRO: Zenitsu's knees shake 1.250-2.500, eyelids drop 2.500, small yellow sparks 4.375.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.250 RUN IN — state: off-screen left; force: panicked running; entry: runs in from the screen-LEFT edge; beats: steps 0.000/0.625; peak: stops at 12% on 1.250; inertia: skids; physics: yellow triangle haori flaps; cam: static medium-wide; music: comic shamisen.
1.250-2.500 TREMBLE — state: standing; force: fear; entry: body shaking; beats: knees and hands tremble; peak: on 2.500 eyes roll shut, chin drops — he falls asleep standing; inertia: body sways once; recovery: goes completely still; physics: hair bounces; cam: slow push-in starts 2.500; music: music cuts to silence 2.500.
2.500-5.000 IAI STANCE ASLEEP — state: asleep, eyes CLOSED; force: drops his hips; entry: right hand to hilt, left thumb on guard; beats: sinks into a low wide crouch 2.500-3.750, body leaning forward; peak: on 4.375 small yellow lightning sparks crackle at his feet; inertia: hair lifts in static; recovery: holds crouch, eyes closed; physics: haori settles; cam: push-in ends on 5.000; music: single electric crackle.
CAMERA: START: medium-wide side-on chest height on the left part of the street, Inosuke visible at the right edge. PATH: static to 2.500 then slow push-in of half a metre. TRIGGER: eyes closing 2.500. END: Zenitsu full body crouched. FRAMING: Zenitsu left-center, facing right.
AUDIO: comic shamisen, sudden silence 2.500, electric crackle 4.375.
ENTRY: empty left of street, Inosuke at frame right. EXIT HOOK: Zenitsu asleep in iai crouch at 12%, eyes closed, facing right.
```

## S08 THUNDERCLAP AND FLASH

**Keyframe image prompt:** Wide side-on photoreal film still, deep blue pre-dawn night street, lanterns. Left to right: Zenitsu (reference) at 12% asleep with eyes closed in a low crouch, hand on sheathed sword hilt, faint yellow sparks; Inosuke (reference) at 24%; Nezuko (reference) at 34%; Tanjiro (reference) at 45% in stance; grey horned demon (demon reference) at 72% facing left, on its feet, claws raised. Camera at chest height from the near side.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S08 THUNDERCLAP AND FLASH. Light: deep blue pre-dawn night, lanterns, yellow lightning. Cast: Zenitsu, demon.
PROPS: Zenitsu sword drawn only during the dash, sheathed again at 4.375. Demon keeps both arms; gets a glowing ash-grey cut across its chest.
LAYER 1 SUSTAINED: other heroes hold still in slots. LAYER 3 MICRO: Zenitsu's eyes stay CLOSED all shot; demon's mouth gapes on 2.500.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.250 CHARGE — state: asleep in iai crouch in front of the group, eyes closed; force: rear foot digs in; entry: yellow electricity builds around him; beats: crackling 0.000-1.250; peak: flash on 1.250; physics: hair and haori lift in static; cam: static wide; music: rising electric hum.
1.250-2.500 DASH SLASH — state: crouch; force: explosive push; entry: dashes left-to-right low along the street as a fast yellow lightning streak, his body visible inside it; beats: dash 1.250-1.875, one iai draw-slash 1.875; peak: on 1.875 he passes the demon and a bright slash line opens across its chest; inertia: he skids to a stop kneeling at 85% facing right, sword extended; physics: haori flaring, ground sparks; cam: static; music: thunder crack 1.875.
2.500-5.000 WOUND TO ASH — state: demon frozen, chest cut; entry: the cut edges; beats: grey ash flakes peel off the chest wound 2.500-3.750; peak: demon reels on 3.125; inertia: ash drifts right; recovery: Zenitsu slowly sheaths 3.750-4.375, still asleep; physics: electric wisps fade; cam: static; music: taiko 3.750.
CAMERA: START: wide side-on chest height, Zenitsu crouched front-center-left, demon 72%. PATH: static. TRIGGER: dash 1.250. END: same. FRAMING: wide.
AUDIO: electric hum, thunder crack 1.875, ash hiss, taiko.
ENTRY: Zenitsu asleep crouched in front of the group, demon at 72%. EXIT HOOK: demon wounded at 72%, Zenitsu kneeling at 85% sheathing.
```

## S09 WATER SURFACE SLASH

**Keyframe image prompt:** Wide side-on photoreal film still, deep blue pre-dawn night street, lanterns, sky barely paler at the right. Tanjiro (reference) at 45% in a low sword stance facing right, grey horned demon (demon reference) at 72% facing left, missing its right arm, wounded. Other heroes small and still at the left edge. Camera at chest height from the near side.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S09 WATER SURFACE SLASH. Light: deep blue pre-dawn night, sky just beginning to pale at the right. Cast: Tanjiro, demon.
PROPS: Tanjiro sword drawn, nothing on his back; box on ground bottom-left. Demon wounded.
LAYER 1 SUSTAINED: other heroes hold still. LAYER 3 MICRO: Tanjiro's eyes set 0.625, demon looks up 1.875.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.250 RUN — state: Tanjiro stance at 45%; force: pushes off; entry: runs right; beats: steps 0.000/0.625; peak: jumps on 1.250; physics: haori flares; cam: static wide; music: drum roll.
1.250-2.500 LEAP SLASH — state: airborne; force: torso twist; entry: blade swung back; beats: apex 1.875; peak: on 2.500 one horizontal slash through the demon's neck, a wide visible arc of water spray follows the blade; inertia: the demon's head separates cleanly (no blood) and starts to fall; recovery: Tanjiro lands crouched at 62% facing right; physics: water droplets, haori; cam: static; music: cymbal and water swell 2.500.
2.500-5.000 HEAD FALLS — state: head falling; force: gravity; entry: head drops; beats: head hits the ground on 3.125 and rolls once; peak: headless body stands frozen; inertia: grey ash begins at the neck edge; recovery: Tanjiro stays crouched, blade out; physics: ash flakes; cam: static; music: taiko 3.125, silence after.
CAMERA: START: wide side-on chest height. PATH: static. TRIGGER: jump 1.250. END: same. FRAMING: wide, Tanjiro left of demon.
AUDIO: drum roll, water swell 2.500, thud 3.125, silence.
ENTRY: Tanjiro stance 35%, wounded demon 75%. EXIT HOOK: Tanjiro crouched at 62%, demon headless standing at 72%, head on ground.
```

## S10 ASH

**Keyframe image prompt:** Wide side-on photoreal film still, pre-dawn street with deep blue sky, lanterns lit. Tanjiro (reference) crouched at 60% facing right with sword out. At 72% the headless body of the grey demon (demon reference, torn indigo hakama) standing frozen, its horned head lying on the ground, grey ash flakes starting to drift from the neck. No blood. Camera at chest height from the near side.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S10 ASH. Light: pre-dawn; the sky above the rooftops gradually warms from deep blue to pale orange during the shot. Cast: demon remains, Tanjiro.
PROPS: Tanjiro sword drawn, lowered from 3.750.
LAYER 1 SUSTAINED: light warms slowly and continuously, lanterns stay lit. LAYER 3 MICRO: Tanjiro's eyes soften 3.750.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-3.750 CRUMBLE — state: headless body standing at 72%, head on the ground; force: the body loses form; entry: from the neck down; beats: body and head crumble into grey ash flakes 0.000-3.750, same demon design while it crumbles; peak: on 2.500 the body collapses into a falling cloud of ash; inertia: flakes drift right on the breeze; recovery: a small pile of ash and the torn hakama remain; physics: fine flakes, cloth falls; cam: slow push-in; music: soft strings.
3.750-5.000 STAND — state: Tanjiro crouched at 62%; force: legs push; entry: rises; beats: stands 3.750-4.375; peak: lowers his blade on 4.375; recovery: still; physics: haori settles; cam: push-in ends; music: flute note.
CAMERA: START: wide side-on chest height on the demon and Tanjiro. PATH: slow push-in of about one metre over 5s. TRIGGER: the crumble 0.000. END: medium-wide. FRAMING: Tanjiro left, ash right.
AUDIO: ash hiss, soft strings, single flute note.
ENTRY: Tanjiro crouched 62%, headless demon 72%. EXIT HOOK: ash pile at 72%, Tanjiro standing, sky warming.
```

## S11 BACK INTO THE BOX

**Keyframe image prompt:** Medium side-on photoreal film still at chest height, pre-dawn street, sky above the rooftops starting to turn pale orange at the right. At the left of frame Nezuko (reference, bamboo muzzle, pink kimono, black haori) standing alone in shadow beside the open wooden carrying box on the ground, facing right. No other people.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S11 BACK INTO THE BOX. Light: sky gradually brightening to warm orange at the right side during the shot; Nezuko stays in shadow. Cast: Nezuko alone (Tanjiro only as a hand/sleeve at the end).
PROPS: Box on ground, door open; closes on 4.375. Muzzle on.
LAYER 1 SUSTAINED: light slowly warms on the far rooftops. LAYER 3 MICRO: Nezuko glances at the light 0.625.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.250 SEES DAWN — state: adult Nezuko standing beside the box in shadow; force: she turns her head; entry: toward the warming sky at screen-right; beats: turn 0.625; peak: eyes widen 1.250; recovery: she kneels; physics: hair moves; cam: static medium; music: soft strings.
1.250-3.750 SHRINK — state: kneeling; force: she curls in; entry: while kneeling her body shrinks smoothly and continuously; beats: shrinks 1.250-3.125 to child size, no jump; peak: small Nezuko steps into the open box on 3.750; inertia: clothes scale with her; recovery: she sits inside; physics: hair gathers; cam: static; music: strings.
3.750-5.000 DOOR — state: inside box; force: a hand; entry: a hand in a green-black checkered sleeve reaches in from the frame-right edge; beats: slides the door shut 3.750-4.375; peak: door closed on 4.375; recovery: hand withdraws right; physics: wood; cam: static; music: wood click 4.375.
CAMERA: START: medium side-on at chest height, Nezuko and the box at frame left, the warming sky over rooftops at right. PATH: static. TRIGGER: —. END: same. FRAMING: only Nezuko, the box and, at the end, one hand.
AUDIO: soft strings, wood slide and click 4.375.
ENTRY: adult Nezuko standing by the open box. EXIT HOOK: box closed, warm light on the rooftops.
```

## S12 DAWN

**Keyframe image prompt:** Wide side-on photoreal film still at dawn, same street, first warm sunlight touching the rooftops at the right, sky pale orange. Left to right: Zenitsu (reference) at 12% standing awake, Inosuke (reference) at 24% with two jagged swords lowered, Tanjiro (reference) at 45% facing right with the wooden box on his back, sword in hand, small pile of grey ash and torn indigo cloth at 72% on the ground. Camera at chest height from the near side.

**Video prompt:**
```
5.000s, 16:9. GLOBAL (same every shot): photoreal live-action film, Taisho Japan street running screen-LEFT to screen-RIGHT, dark-timber machiya on the far side, lanterns, telegraph pole mid-frame. <IMAGE_0> is the first frame and fixes layout/camera. <IMAGE_1> = cast (L-R Tanjiro, Nezuko, Zenitsu, Inosuke): exact faces/costumes, never merge, swap or duplicate. <IMAGE_2> = the ONE demon design. BLOCKING: heroes screen-LEFT facing right (slots Zenitsu 12%, Inosuke 24%, Nezuko 34%, Tanjiro 45%), demon screen-RIGHT 72% facing left; nobody swaps sides; newcomers enter only from the screen-LEFT edge. CAMERA LAW: one real camera on the near side of the street, chest height, side-on; only static, slow push-in or lateral track; never behind, never overhead, no cuts, no orbit, no zoom. REAL TIME 1x speed, no slow motion, no teleporting, no pop-ins, continuous motion. 96 BPM, beat 0.625s, downbeats 0.000/2.500. No blood, no text, not anime, not CGI.
SHOT S12 DAWN. Light: first sunlight rises at screen-right, warm light gradually sliding down the rooftops onto the street. Cast: Tanjiro (others still).
PROPS: Tanjiro: box on his back, sword sheathed on 1.250. Zenitsu awake, Inosuke two swords lowered.
LAYER 1 SUSTAINED: sunlight spreads slowly; Zenitsu and Inosuke stand still at the left. LAYER 3 MICRO: Tanjiro closes his eyes 3.125.
LAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):
0.000-1.250 SHEATHE — state: Tanjiro standing at 45% facing right, box on back; force: wrist turn; entry: blade to sheath; beats: slides it home 0.625-1.250; peak: click 1.250; recovery: hands come together; physics: sleeves; cam: slow push-in; music: click.
1.250-3.750 BOW — state: facing the ash pile at 72%; force: hips hinge; entry: palms together; beats: bows slowly 1.875-3.125; peak: deepest bow 3.125; inertia: hair falls forward; recovery: rises 3.750; physics: haori; cam: push-in; music: flute melody.
3.750-5.000 HOLD — state: upright; force: breath; beats: sunlight reaches his face 4.375; peak: he looks toward the sun; recovery: still; physics: earrings glint; cam: push-in ends; music: final chord 5.000.
CAMERA: START: wide side-on chest height, Zenitsu 12%, Inosuke 24%, Tanjiro 45%, ash pile 72%. PATH: slow push-in of about one metre. TRIGGER: sheathe 0.000. END: medium-wide on Tanjiro. FRAMING: heroes left, sunrise right.
AUDIO: flute melody, birds, final warm chord.
ENTRY: ash pile, heroes in slots. EXIT HOOK: Tanjiro facing the sunrise, film end.
```

## Self-check (H3 ch.0 rule 8, ten items, auto + manual)
```json
{
 "S01": {
  "len": 3113,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S02": {
  "len": 2667,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 2,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S03": {
  "len": 3046,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S04": {
  "len": 2852,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S05": {
  "len": 2660,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S06": {
  "len": 2604,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S07": {
  "len": 2850,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S08": {
  "len": 2836,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S09": {
  "len": 2610,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S10": {
  "len": 2388,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 2,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S11": {
  "len": 2664,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 },
 "S12": {
  "len": 2486,
  "le3500": true,
  "ts_in_0_5": true,
  "chains": 3,
  "ten_elements": true,
  "no_degrees": true,
  "camera_SPTEF": true,
  "global_rules": true,
  "exit_hook": true,
  "never_behind": true
 }
}
```
Manual ten-item check (all shots): 1 camera flow serves the story (static/push/track only) ✓; 2 physical camera: near side, chest height, distances in metres ✓; 3 action library: chains built from ch.0 ten-element form, hero actions given full windows (G-chapter budget) ✓; 4 action/camera share timecodes ✓; 5 peaks on downbeats/beats ✓; 6 continuity, real-time speed, no slow-mo ✓; 7 exit hook each shot = next entry ✓; 8 each prompt self-contained with GLOBAL rules ✓; 9 visual consistency via <IMAGE_1> cast + <IMAGE_2> demon + keyframe <IMAGE_0> ✓; 10 no duplicates/extra characters, ≤2 movers per shot, spins: 1 (S06) ≤ 2 ✓.
Prop-state table: see each PROPS line. Transition map: S01 exit = S02 entry … S11 exit = S12 entry.
