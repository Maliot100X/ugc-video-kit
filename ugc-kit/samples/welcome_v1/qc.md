# QC log — UGC welcome sample v1 (persona: Option A brunette)

Method: ffmpeg frames every 0.5 s (2 fps contact sheets) + dense frame strips (every 3-6 frames) around gestures, face/mouth crops for identity and lip movement, first-frame vs ref.jpg side-by-side, junction strips, ffmpeg scene detection (threshold 0.2) for cuts, Whisper small.en transcription for the spoken lines, silencedetect for speech timing, EBU R128 loudness.

Native clip format: 1088x1920, 24 fps, 10.04 s each, AAC stereo 48 kHz (Imagine image-to-video at 1080p gives 1088 wide).

## Segment 1 — take 1 (image-to-video from persona/ref.jpg) — PASS (minor flaw)
| Check | Result |
|---|---|
| First frame = ref | Identical framing, face, outfit, room (qc/seg1_first_vs_ref.jpg) |
| Face identity vs ref | Same girl throughout: long wavy brunette hair, hazel eyes, brows, nose, lips match |
| Speech (Whisper) | "Hey, come here for a sec, welcome to my page. It's all girls' clothing, cute everyday pieces I'd actually wear." = script, word for word |
| Hook timing | "Hey" starts ~0.31 s, hook ends ~1.9 s -> hook inside first 2 s |
| Wave | Left hand (screen-right) rises beside her cheek, open palm, small waves ~0.5-1.8 s, lowers to chest ~2.0-2.5 s. 5 fingers, natural |
| Head tilt | Small tilt on "Welcome to my page" ~3-4.5 s |
| Hair tuck | Happens ~6.3-7.8 s, BUT the hand travels up across the front of her face and covers one eye for ~0.3 s before reaching the ear (qc/s1_tuck_zoom.jpg). Mouth stays free. Minor flaw |
| Exit state | Last frame: upright, closed-lip smile, left hand flat on upper chest (qc/seg1_take1_last.png) = planned exit hook |
| Camera | Fixed selfie, only tiny handheld sway; no cuts (scene detect 0), no zoom |
| Text | None burned in |
| Verdict | PASS. Regenerations used: 0 |

## Segment 2 — take 1 (image-to-video from seg1 last frame) — FAIL
| Check | Result |
|---|---|
| Junction | First frame = seg1 last frame, seamless |
| Speech | Correct, all 4 lines |
| Burned-in subtitles | FAIL: the model rendered white subtitle text of the spoken lines across the lower-middle of the frame for the whole clip (qc/s2_text_crop.jpg) |
| End gesture | Unplanned peace-sign / two-finger gesture ~7.3 s instead of a small open-palm wave |
| Verdict | FAIL -> regenerate |

## Segment 2 — take 2 (same start frame; prompt fixed: stronger "ABSOLUTELY NO TEXT" line, <d> dialogue tags removed, "never a peace sign") — PASS (minor flaws)
| Check | Result |
|---|---|
| Junction | First frame identical to seg1 last frame (qc/junction_seg1last_vs_seg2t2first.jpg) |
| Face identity | Consistent with ref and seg1 |
| Speech (Whisper) | "This cream hoodie is so soft, I basically live in it. So follow along, okay? I'll post new drops soon." = script |
| Text | None burned in (checked every 0.5 s, lower and mid crops) |
| Fabric touch | Left hand moves to the hoodie drawstring and holds it ~1.5-2.5 s (drawstring, not a fabric pinch); eyes lowered while she looks down at it ~0.5-2.5 s |
| Hand on heart | Palm on chest ~3-5 s |
| Open-palm invite | Palm-up toward lens ~5.5-7 s |
| End gesture | Open-palm wave toward lens ~7.2-7.8 s, 5 fingers, then lowers |
| Lean-in | Very subtle, barely visible |
| Camera | Fixed selfie; no cuts (scene detect 0) |
| Verdict | PASS. Regenerations used: 1 (of max 3) |

## Final stitched film
- welcome_v1.mp4 (captioned) and welcome_v1_nocaptions.mp4: 20.08 s, 1088x1920, 24 fps, 482 frames (241 + 241, no frames lost/duplicated).
- Junction at 10.04 s: visually continuous (qc/junction_dense.jpg); audio is silent across the join (seg1 speech ends 8.19 s, seg2 speech starts ~10.33 s) -> ~2.1 s pause at the join, slightly long but reads as a natural breath between sentences.
- Transcript of final: "Hey, come here for a sec / Welcome to my page. It's all girls clothing cute everyday pieces. I'd actually wear / This cream hoodie is so soft. I basically live in it / So follow along. Okay, I'll post new drops soon".
- Loudness normalized to -13.7 LUFS, peak -4.8 dBFS.
- Captions: TikTok style, Montserrat bold white with black outline, lower-middle (over torso, never over the face), timed from Whisper word timestamps (welcome_v1_captions.ass).
