#!/usr/bin/env python3
"""Per-window SyncNet lip-sync scores for a video.
Usage: syncnet_windows.py <video> [--win 3.0] [--step 1.5] [--work DIR]
Offset = frames (25fps) of audio/video misalignment (0 or +-1 good). Conf: >=5 good, 3-5 weak, <3 bad."""
import sys, os, argparse, subprocess, pickle, glob, logging
HERE = "/workspace/ugc-tools/syncnet_python"
sys.path.insert(0, HERE); os.chdir(HERE)
ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--win", type=float, default=3.0)
ap.add_argument("--step", type=float, default=1.5)
ap.add_argument("--work", default="/workspace/ugc-tools/syncnet_work")
a = ap.parse_args()
video = os.path.abspath(a.video) if os.path.exists(a.video) else os.path.abspath(os.path.join(os.environ["OLDPWD"], a.video))
ref = os.path.splitext(os.path.basename(video))[0]
r = subprocess.run([sys.executable, "run_pipeline.py", "--videofile", video, "--reference", ref, "--data_dir", a.work, "--overwrite"], capture_output=True, text=True)
if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
logging.disable(logging.CRITICAL)
from SyncNetInstance import SyncNetInstance
s = SyncNetInstance(); s.loadParameters("data/syncnet_v2.model")
class O: pass
def opt():
    o = O(); o.tmp_dir = os.path.join(a.work, "wintmp"); o.reference = "w"; o.batch_size = 20; o.vshift = 15; return o
tracks = pickle.load(open(os.path.join(a.work, "pywork", ref, "tracks.pckl"), "rb"))
crops = sorted(glob.glob(os.path.join(a.work, "pycrop", ref, "0*.avi")))
print(f"video={video}\nwindow={a.win}s step={a.step}s (offset frames@25fps; conf >=5 good, 3-5 weak, <3 bad)")
print(f"{'track':>5} {'start':>6} {'end':>6} {'offset':>6} {'conf':>6}  verdict")
tmpw = os.path.join(a.work, "win"); os.makedirs(tmpw, exist_ok=True)
for ti, crop in enumerate(crops):
    f0 = tracks[ti]["track"]["frame"][0] / 25.0
    dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",crop]).decode().strip())
    t = 0.0
    while t < dur - 0.5:
        w = min(a.win, dur - t)
        clip = os.path.join(tmpw, f"t{ti}_{t:.2f}.avi")
        subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{t}","-i",crop,"-t",f"{w}","-c:v","mpeg4","-q:v","2","-r","25","-c:a","pcm_s16le","-ar","16000","-ac","1",clip],check=True)
        try:
            off, conf, _ = s.evaluate(opt(), videofile=clip)
            off, conf = int(off), float(conf)
            v = "GOOD" if conf >= 5 and abs(off) <= 1 else ("WEAK" if conf >= 3 else "BAD")
            print(f"{ti:>5} {f0+t:6.2f} {f0+t+w:6.2f} {off:6d} {conf:6.2f}  {v}", flush=True)
        except Exception as e:
            print(f"{ti:>5} {f0+t:6.2f} {f0+t+w:6.2f}  error: {e}")
        t += a.step
    off, conf, _ = s.evaluate(opt(), videofile=crop)
    print(f"{ti:>5} WHOLE TRACK {f0:.2f}-{f0+dur:.2f}s: offset={int(off)} conf={float(conf):.2f}")
