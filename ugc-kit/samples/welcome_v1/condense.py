G = """Vertical 9:16 photoreal front-camera phone selfie, candid, real skin, soft window light from screen-RIGHT. Not studio, not glossy.
IDENTITY LOCK: the first frame is the constant persona. Keep her face identical the whole clip: 23-year-old woman, long wavy dark-brunette hair past the chest, hazel eyes, straight dark brows, soft full lips, light natural makeup. OUTFIT LOCK: cream cropped hoodie with hood and two white drawstrings, white high-waist pants. ROOM LOCK: white bed behind her screen-LEFT, white wall with hanging green plant upper-LEFT, window with sheer curtain and potted plant screen-RIGHT.
Her RIGHT arm (screen-LEFT foreground) holds the phone at arm's length the whole time and never gestures. All gestures use her LEFT hand (screen-RIGHT).
Exactly one person; no duplicates, no extra people, no phone visible. ONE continuous shot, no cuts, no zoom, no transitions. Real-time 1x speed, no slow motion, no frozen frames. Natural hands with exactly five fingers each.
No on-screen text, captions, logos or watermark.
LIPSYNC: her lips and jaw articulate every syllable of each written line exactly while spoken; lips close naturally in pauses. Face and mouth never obstructed.
VOICE: her own natural young female voice, American English, like telling a friend about something she just found; relaxed, a little excited, short pauses between sentences, no announcer voice. Quiet bedroom room tone, no music."""

CAM = """CAMERA: START: front phone held in her right hand at arm's length (~0.6 m), lens at her eye height aimed at her face, chest-up, face centre-right, her right arm entering from bottom-left. PATH: only tiny natural handheld sway from her hand. TRIGGER: none permitted (no push-in, pan, tilt, orbit, zoom). END: same position and distance. FRAMING: chest-up front selfie, window on the right."""

S1 = """SEGMENT 1 (0-10 s). First frame: she holds the phone with her right arm extended, soft closed-lip smile into the lens, left hand out of frame.
SPOKEN: 0.3-2.1 <d>[English] Hey, come here for a sec.</d> | 2.6-3.9 <d>[English] Welcome to my page.</d> | 4.4-8.3 <d>[English] It's all girls' clothing, cute everyday pieces I'd actually wear.</d> | 8.3-10.0 silent, closed-lip smile.
SUSTAINED: calm breathing, hair sways slightly with head moves. MICRO: one blink ~2.3, one ~8.6; brows lift on "Hey".
MOTION CHAINS (left hand only; camera on same timestamps):
0.0-2.5 WELCOME WAVE: state: left hand below frame; entry: left hand rises beside her right cheek (screen-RIGHT of face); beats: 0.3 open palm toward lens on "Hey", 0.8 one small wrist wave, 1.3 second small wave; peak 0.8 open palm; recovery: hand lowers to rest flat on her upper chest by 2.5.
2.5-4.5 HEAD TILT: state: left hand on chest; entry: neck relaxes; 2.6 head tilts gently to her left; peak 3.2 tilted head, warm smile; recovery: head upright by 4.5.
4.5-8.5 HAIR TUCK: entry: left hand goes up along her left cheek to her hair, never crossing her mouth; 6.0 she tucks one strand behind her left ear once (peak); recovery: hand slides back to rest on her upper chest by 8.0.
8.5-10.0 SETTLE: breath out, one blink, holds still smiling into the lens.
EXIT HOOK: upright head, soft closed-lip smile, LEFT hand resting flat on her upper chest, right arm holding phone."""

S2 = """SEGMENT 2 (0-10 s). First frame = last frame of Segment 1: upright head, soft closed-lip smile into the lens, LEFT hand resting flat on her upper chest, right arm holding phone.
SPOKEN: 0.3-2.6 <d>[English] This cream hoodie is so soft,</d> | 2.9-4.6 <d>[English] I basically live in it.</d> | 5.2-6.6 <d>[English] So follow along, okay?</d> | 7.0-8.8 <d>[English] I'll post new drops soon.</d> | 8.8-10.0 silent, warm closed-lip smile.
SUSTAINED: calm breathing, slight hair sway. MICRO: blink ~4.9; small laugh-smile on "live in it"; brows lift on "okay?".
MOTION CHAINS (left hand only; camera on same timestamps):
0.0-3.0 FABRIC TOUCH: entry: thumb and index of left hand pinch the hoodie fabric at her upper chest; 1.0 fabric lifted slightly, quick glance down at it, eyes back to lens (peak); recovery: fingers release by 3.0, palm stays on chest.
3.0-5.0 HAND ON HEART: left palm presses flat on the hoodie over her heart, small head tilt; peak 3.8 tilt with laugh-smile; head upright by 5.0.
5.0-7.0 OPEN-PALM INVITE: left hand lifts off chest, turns palm-up toward the lens at chest height below her chin; peak 6.0 open palm-up, brows lift on "okay?"; hand stays up.
7.0-10.0 LEAN-IN + SMALL WAVE: she leans her upper body and face a little closer to the phone; peak 8.0 closest point, smiling, left hand gives two small finger waves; she eases back slightly by 9.5 and holds a warm smile to 10.0. The closer look comes from her moving, not the camera."""

for n, s in (("seg1", S1), ("seg2", S2)):
    t = "\n\n".join([G, CAM, s])
    open(f"{n}_gen.txt", "w").write(t)
    print(n, len(t))
