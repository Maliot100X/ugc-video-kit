# QC: lace_set_v1 (2026-12-08, Europe/Skopje)
Version made: PLAN A (product-in-hand, hoodie, no outfit change). Reason: GenerateImage refused the persona-wearing-the-set still 4 times under its content policy (2 earlier + 2 honest catalog-style attempts: mid-thigh with open shirt; waist-up 3/4). Worn version not possible with this generator.
Final: lace_set_v1.mp4 — 28.94 s, 1088x1920, 24 fps, AAC 48 kHz, NO captions, no text. Sheet: lace_set_v1_sheet.jpg (2 fps). Per-take sheets + frames every 0.5 s: qc/<take>_sheet.jpg, qc/<take>/f_*.jpg.
Structure: SEG01 take 2 (0–13.875 s, trimmed 0.17 s of held tail) + SEG02 take 2 (13.875–28.94 s) chained from SEG01's last frame (no cut, no transition).

## Takes
| Segment | Take | Verdict | Why |
|---|---|---|---|
| SEG01 | 1 | REJECTED | speech from 0.0 s; opening SyncNet 0–3 s BAD (conf 1.78, offset 11); hanger passed in front of her face 4–5.5 s (identity 0.55–0.59) |
| SEG01 | 2 | ACCEPTED | silent 0.62 s, hanger kept below chin; all SyncNet windows GOOD (0–3 s conf 8.11); identity mean 0.707 |
| SEG02 | 1 | REJECTED | set pressed to chest, boyshorts disappeared then reappeared; turned away with hair over face ~9.5–10.5 s; identity dips 0.56 |
| SEG02 | 2 | ACCEPTED | faces lens all clip, shorts stay clipped & visible; opening 0–3 s GOOD (6.83); 2 WEAK windows (offset ≤1); identity mean 0.677 |
| SEG02 | 3 | REJECTED | denser speech (pauses ≤1 s) but opening 0–6 s SyncNet BAD (conf 0.8–2.0, offset ±15) |

## Numbers (final file)
- SyncNet (3 s windows, step 1.5): 16 GOOD, 3 WEAK (12–15 s conf 4.34 / 21–24 s 3.86 / 24–27 s 3.87; all offset 0/-1 = in sync, low confidence over pauses), 0 BAD. Whole track offset 0, conf 7.85. Opening 0–3 s GOOD 7.98; SEG02 opening (13.5–16.5 s) GOOD 6.57. LatentSync NOT used (no BAD window, credits saved).
- Per segment (raw takes): SEG01 t2 whole 9.16, 0–3 s 8.11; SEG02 t2 whole 6.71, 0–3 s 6.83.
- Identity (InsightFace vs persona/ref.jpg, every 0.5 s): final mean 0.692, median 0.700, min 0.587; 58/58 frames have a face; below 0.60 only at single frames 4.0, 7.5, 27.0 s (none sustained, none < 0.55). SEG01 t2 0.707, SEG02 t2 0.677. Start still 0.947, chain still 0.735.
- Whisper small.en: all 11 lines present in order ("Stretchy, see?" heard as "stretchy see"). 47 words.
- Pace (voice_check): articulation 152 wpm (target 150 OK); overall 104 wpm because of pauses (8 pauses, 8.6 s total, longest 2.18 s at 21.2–23.3 s and 2.08 s at 24.6–26.7 s) → FAIL on overall pace.
- First word at 0.62 s. Join gap at 13.875 s: silence 13.87–14.21 = 0.34 s (< 0.4 target).
- Loudness: -13.9 LUFS integrated (two-pass loudnorm, TP -1.5).
- Scene detection (>0.3): 0 cuts in the final file.
- Voice: same generator voice both segments; median F0 209 Hz vs 219 Hz (close, not identical).
- Text: no burned-in text seen on any sheet frame.

## Honest flaws
1. Not the worn try-on the user wanted: content policy refused every wearing still.
2. Two ~2.1 s talk pauses in SEG02 (during the stretch/step-back and before the CTA) → slower than real-time talk; overall 104 wpm.
3. In SEG02 she holds the bralette up against her hoodie (natural "hold it up to me" move) instead of away from her body as prompted.
4. SEG01 end / SEG02 start: hanger hook touches her lower lip for ~0.5 s around the join.
5. Step back at ~23–24 s is a big perspective change (close-up → knees); continuous, but quick.
6. Bed lay from plan A dropped (locked camera, bed is behind her → would need a back-turn); details shown in hand instead.
7. Product facts unverified (page blocked); lines only say what the images show (lace, scalloped edges, stretch, adjustable straps).
