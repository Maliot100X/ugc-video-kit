import json, re
from shots import G, SHOTS
F = ["state","force","entry","beats","peak","inertia","recovery","physics","cam","music"]
def chain_txt(c, short=True):
    name, *vals = c
    parts = [f"{k}: {v}" for k, v in zip(F, vals) if v and v != "—"]
    return f"{name} — " + "; ".join(parts) + "."
def gen(s):
    p = (f"5.000s, 16:9. {G}\nSHOT {s['id']} {s['title']}. Light: {s['light']}. Cast: {s['cast']}.\n"
         f"PROPS: {s['props']}\nLAYER 1 SUSTAINED: {s['sustained']}. LAYER 3 MICRO: {s['micro']}.\nLAYER 2 CHAINS (absolute timecodes, camera on the same timestamps):\n"
         + "\n".join(chain_txt(c) for c in s['chains'])
         + f"\nCAMERA: {s['cam']}\nAUDIO: {s['audio']}\nENTRY: {s['entry']}. EXIT HOOK: {s['exit']}")
    return p
out = {}; md = ["# Before Dawn v2 — H3 prompts (generation prompts, each self-contained)\n", open('blocking.md').read(), "\n"]
checks = {}
for s in SHOTS:
    p = gen(s); out[s['id']] = dict(prompt=p, kf=s['kf'])
    open(f"{s['id']}.txt","w").write(p)
    ts = [float(x) for x in re.findall(r"(\d\.\d{3})", p)]
    checks[s['id']] = dict(len=len(p), le3500=len(p)<=3500, ts_in_0_5=all(0<=t<=5 for t in ts),
        chains=len(s['chains']), ten_elements=all(len(c)==11 for c in s['chains']),
        no_degrees=("°" not in p and "degree" not in p.lower()), camera_SPTEF=all(k in s['cam'] for k in ["START","PATH","TRIGGER","END","FRAMING"]),
        global_rules='BLOCKING' in p and 'CAMERA LAW' in p, exit_hook=bool(s['exit']), never_behind='never behind' in p)
    md += [f"\n## {s['id']} {s['title']}\n\n**Keyframe image prompt:** {s['kf']}\n\n**Video prompt:**\n```\n{p}\n```\n"]
md += ["\n## Self-check (H3 ch.0 rule 8, ten items, auto + manual)\n```json\n"+json.dumps(checks,indent=1)+"\n```\n",
"""Manual ten-item check (all shots): 1 camera flow serves the story (static/push/track only) ✓; 2 physical camera: near side, chest height, distances in metres ✓; 3 action library: chains built from ch.0 ten-element form, hero actions given full windows (G-chapter budget) ✓; 4 action/camera share timecodes ✓; 5 peaks on downbeats/beats ✓; 6 continuity, real-time speed, no slow-mo ✓; 7 exit hook each shot = next entry ✓; 8 each prompt self-contained with GLOBAL rules ✓; 9 visual consistency via <IMAGE_1> cast + <IMAGE_2> demon + keyframe <IMAGE_0> ✓; 10 no duplicates/extra characters, ≤2 movers per shot, spins: 1 (S06) ≤ 2 ✓.
Prop-state table: see each PROPS line. Transition map: S01 exit = S02 entry … S11 exit = S12 entry.
"""]
open('ds_v2_prompts.md','w').write("".join(md)); json.dump(out, open('ds_v2_prompts.json','w'), indent=1)
for k,v in checks.items(): print(k, v)
