# QC: outfit_change_v1 (2026-12-07)

Final: outfit_change_v1.mp4 (captions) / outfit_change_v1_nocaptions.mp4. 27.69 s, 1088x1920, 24 fps, AAC 48 kHz, -13.9 LUFS integrated, true peak -5.5 dBFS.
Sheet: outfit_change_v1_sheet.jpg (2 fps). Per-segment sheets and frames every 0.5 s: qc/seg1_take1*, qc/seg1_take2*, qc/seg2_take1*.

## Takes
| Segment | Take | Verdict | Why |
|---|---|---|---|
| SEG01 | 1 (prompts/seg1_gen.txt) | REJECTED | Prop physics: from ~5.8 s to ~8.6 s both hands went to the hanger and the folded gloves floated alone at the left frame edge, then were "re-grabbed" (qc/s1_gloves_check.jpg). Strap pinch did not happen. |
| SEG01 | 2 (prompts/seg1_gen_take2.txt) | ACCEPTED | Gloves stay in her right hand all clip (qc/s1t2_mid_check.jpg, s1t2_end_check.jpg). Dress swing, step-in to lens with strap touch, glove swept up to cheek, dress pressed over lens: fully black from 13.59 s. |
| SEG02 | 1 (prompts/seg2_gen.txt) | ACCEPTED | Arms open, hands slide down the satin, in-place back turn with hair inertia and look back (open back + straps), gloved hair tuck, hand to chest + lean, wink into smile. Gloves stay above the elbows. |

## Whisper (small.en) vs script
SEG01 take 2: all 5 lines word for word ("It's so soft and the straps adjust" = script minus comma). SEG02: all 5 lines word for word ("going out" = "going-out"). Final mix re-transcribed: all 10 lines present in order.

## Checks
- Scene detection (>0.3): 0 cuts inside either segment; the only cut is the planned hard cut on black at 13.625 s.
- Join: SEG01 last word ends 12.92 s, cut at 13.625 s (first fully black frame +1), SEG02 first word at 0.0 s -> speech gap 0.71 s (< 0.8 target).
- Identity: qc/identity_refs.png (ref vs seg1 start vs persona-in-outfit) and qc/identity_video.png (ref vs 3 times in SEG01 and 4 times in SEG02): same face, eyes, brows, lips, hair. In the SEG02 wide framing the face is smaller, so the freckles read softer.
- Hands: five fingers in checked frames (hanger grip, strap touch, glove sweep, gloved hands on hips / waist / hair / chest). No fused fingers seen at 0.5 s sampling.
- Outfit: hoodie never changes in SEG01; dress + gloves never change in SEG02; no morph (the change exists only across the cut). Hem stays mid-calf, gloves above the elbow.
- Camera: locked propped-phone view in both, no drift or cut; SEG02 last 2.5 s she leans in so the framing ends at the knees (her movement, I.22).
- Text: no burned-in text in any frame of the accepted takes. Captions are added in post only (outfit_change_v1_captions.ass), placed at waist/hip height, never over the face (qc/captions_check.jpg).
- Loudness: seg1 -11.4 / seg2 -10.6 LUFS before mix (0.8 LU apart), final -13.9 LUFS.

## Honest flaws (remaining)
1. The glove "unfold to full elbow length" beat came out weak: she sweeps the folded gloves up to her cheek but never lets one hang full length, so their elbow length only shows after the change.
2. The strap "pinch and slide" is only a light touch at the strap while she holds the hanger; not a clear pinch.
3. 2.7 s with no speech during the back turn in SEG02 (6.0-8.7 s seg time). It's covered by motion (the turn + look back) but slower than the rest.
4. The room is a slightly wider view after the change (she stands one step back): the bed fills more of the background. It reads as the same room, but it isn't pixel-identical.
5. The voice comes from two separate generations; both read as the same young female voice, but the timbre is not guaranteed identical (no voice clone).
6. The cut is an honest edit cut on a black frame (real TikTok cover transition), not an in-camera change.
