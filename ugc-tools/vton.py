#!/workspace/ugc-tools/venvs/varg/bin/python
"""Virtual try-on still: dress the persona in a product garment via the free HF Space yisol/IDM-VTON (ZeroGPU).
Usage: vton.py <person_image> <garment_image> <out.png> [--desc "black satin slip dress"] [--steps 30] [--seed 42]
LICENSE FLAG: IDM-VTON code and weights are CC BY-NC-SA 4.0 (NON-COMMERCIAL). Use only for internal tests/QC stills,
not for sold or posted product content unless the user accepts that. Output is 768x1024 (not 9:16)."""
import sys, os, shutil, argparse, time
from gradio_client import Client, handle_file
ap = argparse.ArgumentParser(); ap.add_argument("person"); ap.add_argument("garment"); ap.add_argument("out")
ap.add_argument("--desc", default="a dress"); ap.add_argument("--steps", type=int, default=30); ap.add_argument("--seed", type=int, default=42)
ap.add_argument("--space", default="yisol/IDM-VTON")
a = ap.parse_args(); t0 = time.time()
c = Client(a.space, verbose=False, token=os.environ.get("HF_TOKEN"))
res = c.predict(dict={"background": handle_file(a.person), "layers": [], "composite": None},
                garm_img=handle_file(a.garment), garment_des=a.desc, is_checked=True, is_checked_crop=False,
                denoise_steps=a.steps, seed=a.seed, api_name="/tryon")
out, mask = res if isinstance(res, (list, tuple)) else (res, None)
shutil.copy(out, a.out)
if mask:
    m = os.path.splitext(a.out)[0] + "_mask.png"; shutil.copy(mask, m)
print(f"OK {a.out} ({time.time()-t0:.0f}s)")
