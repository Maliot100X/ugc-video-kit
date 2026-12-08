# Planning notes (ids allowed here only; never in the prompt body)

Route: AGENT_START_HERE -> intent-router: not dance MV / drama / motion transfer -> UGC design task on the dance-knowledge path (H3_ECOSYSTEM_GUIDE Pipeline A). Engine = Grok Imagine (no ComfyUI/Tela). Mode per h3-multimodal-prompt §1 = **I2VA** for both segments (one first-frame reference each).
Structural parameters locked: viewpoint objective (propped phone, not selfie arm); one person on screen; ≤15 s per segment (14 + 14); renders with Imagine.
Base template: J8 V7 (:2154) structure (anchor -> description -> PHYSICAL CAMERA BASELINE -> CAMERA LAW -> POSE/GESTURE timeline -> sound), with camera swapped from arm-length selfie to a propped phone (I.0 hide + I.1 eye/chest level, E5 camera = physical object). J9 V8 (:2186) = short-presenting / CTA beat logic (point/present then fold, warm hold to end). J10 V9 (:2207) = "highlight frame = eyes returning to lens" rule used in the micro layer. E10 (:848) = pose/camera locked, one outfit state per shot, swap only across the cut.
Case studies: 017 (one state = one generation, hard cut is the design), 018 (the change trigger must be a physical event: CONTACT = CUT -> here COVER = CUT), 010 (two-state camera: hard lock vs burst; we use hard lock only), 012 (fashion A/B: music-driven light; not used beyond contrast idea), 033 (bedroom editorial, cut points driven by hand/head motives; positive guard rails), 009 (cos swap = only the skin changes, everything else locked).

## Ten elements (state -> force -> entry -> per-beat dynamics -> peak -> inertia -> recovery -> body/costume physics -> camera geometry -> trigger)
| Chain | Window | 1 state | 2 force | 3 entry | 4 dynamics | 5 peak | 6 inertia | 7 recovery | 8 physics | 9 camera | 10 trigger |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K139 | S1 0.0-2.6 | standing, items held still | neck/face | from first frame | head sway on phrase, slow blink | eyes back to lens on "watch" | hair sway | head upright | hair delayed half a beat | locked | spoken phrase |
| K185 | S1 2.6-5.4 | hanger at shoulder | left wrist flick + shoulder | item swings in first | dress swings out, right hand opens | dress at widest swing + head tilt | satin ripples once | dress hangs straight | bias satin sways and settles with weight | locked | "look how it moves" |
| K166 | S1 5.4-8.8 | step distance | step + shoulders push forward | from present pose | dress rises chest -> lower frame | cowl/sheen fill lower frame, smile blooms | small sway at stop | step back to spot by 8.8 | I.22 perspective enlargement | locked (I.22) | "so soft" |
| K169 | S1 6.6-8.4 | dress near lens | thumb+index pinch | right hand reaches strap | slide along strap, release | eyes rise to lens first | strap springs back | fingers open | thin strap moves, dress stays | locked | "straps adjust" |
| K242 | S1 8.8-11.8 | dress lowered | wrist release, then arm sweep | glove unfolds downward | hangs, sways once, swept up | glove beside cheek turned to lens | glove fingers swing | glove held still | glove falls full length with gravity | locked | "past the elbow" |
| K280+K266 | S1 11.8-14.0 | grin | both arms push hanger forward | dress raised straight to lens | satin approaches, blurs | lens fully covered (dark frame) 13.4 | satin presses flat | holds dark to end | fabric blur, correct finger contact | locked; occluder = carrier | "give me one sec" |
| K349 | S2 0.0-2.0 | hands on hips | shoulders release | from first frame | arms fall open, palms forward | full look shown | arms settle | rest at sides | dress unchanged | locked | "same girl" |
| K170 | S2 2.0-4.6 | arms at sides | palms press sides | hands to waist sides | slide waist -> hips, elbows flare | hands at hips | satin highlight travels down | hands rest | satin smooths under palms, hem length fixed | locked | "satin just falls" |
| K320 | S2 4.6-9.0 | facing lens | weight shift + hip rotation | turn begins from hips | back shown, look over shoulder | back + look-back smile | hair whips around, hem swings | turn back, hem settles | hair/hem delayed inertia | locked | "the back, look" (only rotation; long window, research #1) |
| K248 | S2 9.0-11.4 | facing lens | finger flexors pinch | gloved hand rises to strand | slide down, sweep behind ear (outside path) | gaze flicks to lens as palm leaves cheek | wave springs back | hand lowers | glove fingers visible, five fingers | locked | "going-out me" |
| K195+K74 | S2 11.4-14.0 | hand lowered | hand to chest, torso lean | from tuck | lean, line, wink | wink -> toothy smile | none | held still to end (one closing event) | hair slips off shoulder | locked (I.22 small) | "comment satin" |

## Exit/entry docking
SEG01 exit = black satin pressed over the lens (dark frame). SEG02 entry = REFERENCE RESET from persona_in_outfit.jpg (standing, gloved hands on hips). Join = reveal (motion-scene-continuity); carrier = darkness of the satin; cut on the darkest frame.

## Chapter 0 rule 8 self-check (ten items)
1 camera workflow reviewed: locked propped phone serves the try-on, no decorative moves - PASS
2 physical camera: phone on dresser, chest height, lens level, straight at her, framing written in body terms, no numbers - PASS
3 library actions used: 13 numbered chains, no invented chain words (gaps: none claimed) - PASS
4 action and camera share absolute timecodes (camera locked = TRIGGER none on the same timeline) - PASS
5 peaks aligned with framing (dress fills lower frame at peak; lens covered at 13.4) - PASS
6 rhythm/continuity: each beat ends in the next beat's start state; no slow repositioning walks - PASS
7 transition hooks: SEG01 ends on covered lens; SEG02 ends on held smile (final) - PASS
8 each segment self-contained (rules, camera, sound, no-text all repeated) - PASS
9 visual consistency: <Picture 1> carries identity/outfit/room; outfit locked per segment - PASS
10 final debug: one person, no duplicate, no extra moves, stillness written at the end - PASS
Rule 9 time windows: largest load = S1 5.4-8.8 (step + lift + pinch, 3.4 s, compound phrase OK); S2 turn given 4.4 s with nothing else.
