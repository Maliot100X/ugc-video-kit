import json, re, sys
sys.path.insert(0, '/workspace/ds-h3')
from build_common import *
from segs_a import SEGS
from segs_b import SEGS_B
from condensed import C
SEGS = SEGS + SEGS_B

def retention(s):
    return f"""retention_analysis:
<Subject 1>–<Subject 4> (all frames they appear in): fully_preserved from <Picture 1> — same faces, hair, body proportions, costumes, accessories and prop appearance; no redesign, costume drift, identity blending or duplicates.{' <Subject 5> the Demon: newly designed from text, consistent in every frame.' if s['demon'] else ''}
World: fully_preserved — the same Taisho-era street (WORLD LOCK); only the time of day written for this segment.
Prop states: exactly as the PROP STATE block of this segment, overriding any state shown in <Picture 1>.
<Audio 1>: if supplied, fully_copy, unchanged, 10.000 s.
"""

def build_prompt(s):
    p = header(s['n'], s['title'], s['tod'])
    p += "\n" + subject_defs(s['demon'])
    p += "\n" + reference_roles()
    p += f"\nsummary:\n{s['summary']} One continuous 10.000-second take; pure score, no dialogue.\n"
    p += "\n" + retention(s)
    p += "\nintegrated_multimodal_description:\n"
    p += f"CAST LOCK — {s['cast']}\n\n"
    p += WORLD + f"Time of day for this segment: {s['tod']}.\n\n"
    p += CANON + "\n"
    p += s['props'] + "\n\n"
    p += ACTION_LAW + "\n"
    p += CAMERA_LAW + "\n"
    p += music_head(s['bars']) + "\n"
    p += s['layers'] + "\n\n"
    p += "ACTION CHAINS — LOCAL TIME:\n" + s['chains'] + "\n\n"
    p += "[Shot 1]\n" + s['camera'] + "\n\n"
    p += s['timeline'] + "\n\n"
    p += s['hook'] + "\n\n"
    p += STYLE + "\n"
    p += s['sound'] + "\n\n"
    p += s['music'] + "\n"
    return p

PROMPTS = [build_prompt(s) for s in SEGS]

# ---------------- automated checks ----------------
def checks(i, p, cp):
    r = {}
    low = p.lower()
    r['no_degree_language'] = not re.search(r'degree|°|\bdeg\b', low) and not re.search(r'degree|°', cp.lower())
    # orbit only allowed in negations
    orb = [m.start() for m in re.finditer(r'orbit', low)]
    r['orbit_only_negated'] = all(('no orbit' in low[max(0,o-12):o+6]) or ('not an orbit' in low[max(0,o-12):o+6]) for o in orb)
    ts = [float(x) for x in re.findall(r'(?<![\d.])(\d{1,2}\.\d{3})(?![\d])', p)]
    ts_ok = [t for t in ts if t <= 10.0]
    r['timestamps_within_0_10'] = len(ts) == len(ts_ok)
    r['timestamps_on_beat_grid'] = all(abs((t/0.625) - round(t/0.625)) < 1e-6 for t in ts if t <= 10.0)
    for key in ['subject_definitions:', 'REFERENCE ROLES', 'WORLD LOCK', 'CANON LOCK', 'PROP STATE', 'ACTION LAW', 'CAMERA LAW',
                'MUSIC GRID', 'THREE-LAYER', 'ACTION CHAINS', '[Shot 1]', 'START POSITION', 'PHYSICAL PATH', 'SUBJECT TRIGGER',
                'END POSITION', 'FINAL FRAMING', 'SHARED ACTION × CAMERA TIMELINE', 'END STATE', 'overall_soundscape:', 'non_diegetic_music:', 'STYLE AND NEGATIVES']:
        r['has_'+key] = key in p
    # ten elements per chain
    chains = re.split(r'\nCHAIN [A-G] — ', p)[1:]
    r['chains_count'] = len(chains)
    r['every_chain_has_10_elements'] = all(all(re.search(rf'\n{k} ', c) for k in range(1, 11)) for c in chains)
    r['no_cross_reference'] = not re.search(r'same as above|as above|previous segment|see segment|同上', low)
    r['condensed_len'] = len(cp)
    r['condensed_le_3500'] = len(cp) <= 3500
    r['condensed_has_image0'] = '<IMAGE_0>' in cp
    r['condensed_has_timeline_camera_props_hook'] = all(k in cp for k in ['TIMELINE:', 'CAMERA:', 'PROPS:', 'START', 'PATH:', 'TRIGGER:', 'END:', 'FRAMING:']) and ('EXIT' in cp)
    r['prompt_chars'] = len(p)
    return r

RES = [checks(i, p, C[i]) for i, p in enumerate(PROMPTS)]
json.dump(RES, open('/workspace/ds-h3/selfcheck_auto.json', 'w'), indent=1, ensure_ascii=False)
fail = [(i+1, k) for i, r in enumerate(RES) for k, v in r.items() if v is False]
print('FAILS:', fail)
for i, r in enumerate(RES): print(i+1, r['chains_count'], r['prompt_chars'], r['condensed_len'])

# JSON deliverable
out = []
for s, c in zip(SEGS, C):
    out.append({"segment": s['n'], "title": s['title'], "duration_seconds": 10.0, "aspect_ratio": "16:9",
                "reference": "<IMAGE_0> = cast lineup (left Tanjiro, second Nezuko, third Zenitsu, right Inosuke)",
                "global_window": f"{(s['n']-1)*10:02d}.000-{s['n']*10:02d}.000s", "prompt": c})
json.dump(out, open('/workspace/ds-h3/ds_gen_prompts.json', 'w'), indent=2, ensure_ascii=False)
json.dump(PROMPTS, open('/workspace/ds-h3/_prompts_cache.json', 'w'), ensure_ascii=False)
