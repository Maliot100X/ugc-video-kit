#!/workspace/ugc-tools/venvs/varg/bin/python
"""Re-sync lips with LatentSync via the free HF Space fffiloni/LatentSync (ZeroGPU; Apache-2.0 model).
Usage: latentsync_fix.py <video> <audio> <out.mp4> [--space fffiloni/LatentSync] [--token $HF_TOKEN]
Tip: send only the short bad window (e.g. first 3-5 s), then splice it back with ffmpeg. ZeroGPU anonymous quota is small."""
import sys, os, shutil, argparse, time
from gradio_client import Client, handle_file
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--space", default="fffiloni/LatentSync"); ap.add_argument("--token", default=os.environ.get("HF_TOKEN"))
a = ap.parse_args()
t0 = time.time()
kw = {"verbose": False}
if a.token: kw["token"] = a.token
c = Client(a.space, **kw)
res = c.predict(input_video_path=handle_file(a.video), input_audio_path=handle_file(a.audio), api_name="/generate_lip_sync_video")
src = res["video"] if isinstance(res, dict) else res
shutil.copy(src, a.out)
print(f"OK {a.out} ({time.time()-t0:.0f}s)")
