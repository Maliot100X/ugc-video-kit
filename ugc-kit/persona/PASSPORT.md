# PERSONA PASSPORT v1 — "Lina" (Option A brunette)

Source face: /workspace/ugc-kit/persona/ref.jpg (Image 1 / first frame in EVERY image and video job — the image is the
picture half of identity, this passport is the text half).
Method: vargHQ character-passport skill (/workspace/ugc-tools/varg/skills/character-passport, references/passport.md):
fixed order, only what a camera sees, sides for every mark, no value words, no brands, no real names, < 900 chars,
pasted WORD FOR WORD via scripts/prompt.py — never paraphrased. Any change = new version (v2) + new ref check.
"Lina" is an internal working name only (not said on camera, not a real person).

The clothes line below is the BASE outfit (cream hoodie). For product videos, keep the body/face/hair lines unchanged and
describe the product outfit in the shot line (or a separate prop/garment passport), never by editing this block.

```passport
Lina, a 23-year-old Mediterranean-looking content creator, about 165 cm, slim with soft natural curves, relaxed upright posture, weight shifted onto her right leg, shoulders loose. Soft oval face with full cheeks, hazel-green almond eyes with light natural lashes, medium-thick dark brown brows with a gentle arch, a straight nose with a slightly rounded tip, full lips in a natural rosy-nude shade, a closed-mouth half-smile that lifts her left cheek slightly more. Light olive skin with visible pores, faint freckles across the nose and upper cheeks, minimal makeup. Very long dark brown hair to mid-chest, center part, loose natural waves with fine flyaways at the crown, falling over both shoulders in front. Cream cotton cropped hoodie with matching cream drawstrings, slightly pilled at the cuffs, showing a strip of bare midriff; cream sweatpants. Short natural nails, no rings.
```

```voice
Pace about 150 words per minute in short bursts, a quick half-breath pause before the key word. Mid-pitch, warm, a little breathy, slight vocal fry at line ends. Neutral American English, young and casual. Verbal habit: starts lines with "Okay," or "Like,". Default emotion: amused, confident, talking to a friend, not selling.
```

## Signature detail (check on every still, readable at phone size)
Hazel-green eyes + faint nose freckles + very long center-parted dark waves over both shoulders.

## Six expressions (cause + physical tells; use in the shot line, never adjectives)
1. Listening/rest: lips closed, corners slightly up, eyes soft on the lens, slow blink.
2. Real laugh (at her own hoodie joke): eyes narrow, cheeks rise, head tips back 5 cm, short exhale through the nose.
3. Impressed by the fabric: brows lift, lips part, chin dips, eyes drop to the fabric then back to the lens.
4. Teasing the viewer ("watch"): one brow up, half-smile on the left, small head tilt to her right.
5. Surprised by her own reflection in the new outfit: quick inhale, eyes widen, hand flat on her sternum.
6. Confident payoff: chin up 2 cm, steady gaze into the lens, closed-mouth smile, slow nod.

## How to use
- Build: /workspace/ugc-tools/venvs/varg/bin/python /workspace/ugc-tools/varg/skills/character-passport/scripts/prompt.py build --shot "<H3 shot line>" --cast /workspace/ugc-kit/persona/PASSPORT.md --video
- Check before ANY generation batch: .../prompt.py check <prompt files> --cast /workspace/ugc-kit/persona/PASSPORT.md
- Voice pace check on a TTS/clip audio: .../scripts/voice_check.py take.wav --text "<line>" --target-wpm 150
- Identity: /workspace/ugc-tools/venvs/varg/bin/python .../scripts/face_check.py --ref ref=/workspace/ugc-kit/persona/ref.jpg <stills>
  (InsightFace buffalo_l: non-commercial research weights → QC only; threshold cos >= 0.28 same person.)
- NO TEXT rule still applies: passport text describes her; never ask Imagine to render text.
