# Shared blocks for the Demon Slayer "Before Dawn" H3 pack (repeated verbatim inside every segment)

GRID = ("Local beat grid (seconds): 0.000 DOWNBEAT/PHRASE · 0.625 · 1.250 · 1.875 · 2.500 DOWNBEAT · 3.125 · 3.750 · 4.375 · "
        "5.000 DOWNBEAT/PHRASE · 5.625 · 6.250 · 6.875 · 7.500 DOWNBEAT · 8.125 · 8.750 · 9.375 · (10.000 = downbeat of the next segment).")

def subject_defs(demon_present):
    s = """subject_definitions:
<Subject 1> = Tanjiro Kamado — the LEFTMOST figure in <Picture 1> (identification tags only: burgundy hair, green-and-black checkered haori).
<Subject 2> = Nezuko Kamado — SECOND FROM LEFT in <Picture 1> (identification tags only: bamboo muzzle, pink kimono).
<Subject 3> = Zenitsu Agatsuma — THIRD FROM LEFT in <Picture 1> (identification tags only: yellow hair, yellow-orange triangle-pattern haori).
<Subject 4> = Inosuke Hashibira — RIGHTMOST figure in <Picture 1> (identification tags only: boar-head mask, two jagged katanas).
"""
    if demon_present:
        s += "<Subject 5> = the Demon — NOT in <Picture 1>; the only newly designed character: a gaunt, grey-skinned humanoid demon with glowing red eyes, long black claws and a torn dark kimono. It appears only in segments 3, 4 and 5.\n"
    else:
        s += "No demon is visible in this segment.\n"
    s += """All appearance (face, hair, body proportions, costume, accessories, prop design) comes ONLY from <Picture 1>. The text never redesigns them; it only identifies each subject and states position, action and prop state. Never merge identities, swap costumes, mirror a costume onto another subject, or duplicate a subject.
"""
    return s

def reference_roles():
    return """REFERENCE ROLES:
<Picture 1> = cast-lineup reference (left to right: Tanjiro, Nezuko, Zenitsu, Inosuke). It is the sole authority for identity, face, hairstyle, body proportions, costume, accessories and the APPEARANCE of every prop (Tanjiro's black-bladed katana and its sheath, Tanjiro's wooden carrying box with its small sliding door and shoulder straps, Nezuko's bamboo muzzle, Zenitsu's katana, Inosuke's two jagged katanas). <Picture 1> does NOT define pose, on-screen order, camera placement, background or lighting — those are written below. Prop STATE (sheathed/drawn, on back/on ground, open/closed) is defined only by the PROP STATE block of this segment, which overrides whatever state <Picture 1> shows.
<Audio 1> (if supplied) = the 10.000-second crop of the film score for this segment; it is the final timing authority and is used unchanged. If no audio is supplied, generate exactly the score described in non_diegetic_music.
"""

WORLD = """WORLD LOCK (identical in all six segments):
One continuous Taisho-era (early 1920s) Japanese town street: a straight packed-earth road; two-story dark-timber machiya houses with wooden lattice fronts and grey tiled roofs on both sides; red-and-white paper lanterns hanging from the eaves; one wooden telegraph pole on the right side; narrow alleys between houses. The street runs east–west and its eastern end opens to a low horizon. The geography, buildings and lanterns never change; only the time of day changes between segments. No modern objects, no cars, no electric signs.
"""

CANON = """CANON LOCK (Demon Slayer, kept accurate in every segment):
Nezuko is a demon: direct sunlight would kill her, so she is never in direct sunlight; she travels inside Tanjiro's wooden box by day and changes body size as a smooth physical shrink/grow (child-size to full-size and back). Her bamboo muzzle stays on in every frame; she never holds a weapon; she fights only with kicks. Zenitsu uses Thunder Breathing only while asleep, eyes closed. Tanjiro's Water Breathing is shown as a stylized ribbon of clear flowing water trailing the blade, collapsing into falling droplets. Inosuke fights with two jagged katanas at once. A beheaded demon crumbles into grey ash and embers. No blood, no gore, no exposed flesh wounds anywhere in the film. Tanjiro treats even a defeated demon with compassion.
"""

ACTION_LAW = """ACTION LAW (every chain below is written with ten elements):
State → Force source (support foot, center of mass) → Entry path → Beat-by-beat dynamics → one Technical peak → Inertia carry-through → Recovery order → Body/costume physics → Camera geometry → Music trigger. Each time window holds only what it can physically complete (0.3–0.6 s = one sharp accent; 0.6–1.2 s = one short chain; 1.2–2.5 s = one compound phrase; longer = a staged hero action). Every action reaches a visible completion moment and hands its end state to the next action. Forbidden fillers: looping sways, repeated shrugs, idle standing, slow walking used to reach a pose, repeated identical gestures. Stillness happens only where written, on the written beat.
"""

CAMERA_LAW = """CAMERA LAW:
PHYSICAL CAMERA BASELINE — the viewpoint comes from one real physical camera operated by an unseen person standing in the real street. The camera, operator, rails, cranes and any equipment are never visible. One continuous take, [Shot 1], for the full 10.000 seconds: no internal cut, no split screen, no digital zoom, no digital rotation, no crop-simulated perspective. Camera position is defined only by real distance, real height, which side of the subjects it stands on, and which body part the lens is aimed at — never by angle numbers. All enlargement comes from real distance changes. The camera moves only when a written subject action triggers it, on the same time-code as that action: camera start = action start, framing peak = action peak, camera settle = action recovery. No orbiting, no random handheld shake, no camera bob on footfalls, no reframing after every accent.
"""

STYLE = """STYLE AND NEGATIVES:
Photorealistic live-action cinema: real actors in real costumes on a real practical set, natural skin texture, real fabric weight, practical lantern and sky light, natural motion blur only on fast motion, 16:9 horizontal. NOT anime, NOT cel-shaded, NOT 3D render, NOT game CG, no plastic skin, no glowing outlines. No on-screen text, subtitles, logos, watermarks, title cards or UI. No dialogue and no lip-sync: only breaths, footsteps, cloth, steel, environment and the score. No extra people, no crowd, no duplicate characters, no extra limbs or fingers, no blade passing through a body, no weapon duplication, no teleporting, no time-of-day jump inside the segment.
"""

def music_head(bars):
    return f"""MUSIC GRID:
Score tempo 96 BPM, 4/4. Beat = 0.625 s; bar = 2.500 s; phrase (2 bars) = 5.000 s; each segment = exactly 4 bars = 16 beats = 10.000 s. This segment = bars {bars} of the 24-bar, 60-second score; its first downbeat lands at 00:00.000 (no pickup). This is a designed composition grid, not a measured song; if <Audio 1> is supplied, its real accents win.
{GRID}
"""

def header(n, title, tod):
    return f"""Create exactly 10.000 seconds of horizontal 16:9 photorealistic live-action cinematic short-film footage. This is Segment {n} of 6 of the Demon Slayer live-action short film "Before Dawn" — "{title}". The segment clock starts at 00:00.000 and ends at 00:10.000; every timestamp below is LOCAL to this segment. Time of day in this segment: {tod}.
"""
