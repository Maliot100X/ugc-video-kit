#!/workspace/ugc-tools/venvs/varg/bin/python
"""Face identity check every 0.5 s (QC only - InsightFace buffalo_l weights are NON-COMMERCIAL research weights).
Usage: check_identity.py <video> <ref.jpg> [--step 0.5] [--gate 0.60]
Prints cosine similarity (ArcFace) of the largest face in each sampled frame vs the ref face.
Gate: >= gate PASS; 0.28..gate DRIFT (same-ish person, check by eye); < 0.28 FAIL (different person); no face = NOFACE."""
import sys, argparse, cv2, numpy as np, logging, os, contextlib, io
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("ref")
ap.add_argument("--step", type=float, default=0.5); ap.add_argument("--gate", type=float, default=0.60)
a = ap.parse_args()
with contextlib.redirect_stdout(io.StringIO()):
    from insightface.app import FaceAnalysis
    app = FaceAnalysis(name="buffalo_l", providers=["CPUExecutionProvider"], allowed_modules=["detection", "recognition"])
    app.prepare(ctx_id=-1, det_size=(640, 640))
def emb(img):
    f = app.get(img)
    if not f: return None, 0
    f = max(f, key=lambda x: (x.bbox[2]-x.bbox[0])*(x.bbox[3]-x.bbox[1]))
    return f.normed_embedding, int(f.bbox[2]-f.bbox[0])
r, _ = emb(cv2.imread(a.ref))
if r is None: sys.exit("no face in ref")
cap = cv2.VideoCapture(a.video); fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
dur = n / fps; t = 0.0; sims = []; bad = []
print(f"video={a.video} ref={a.ref} step={a.step}s gate={a.gate}\n  time   sim  face_px  verdict")
while t < dur:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * fps))); ok, fr = cap.read()
    if not ok: break
    e, px = emb(fr)
    if e is None: print(f"{t:6.2f}     -        -  NOFACE")
    else:
        s = float(np.dot(e, r)); sims.append(s)
        v = "PASS" if s >= a.gate else ("DRIFT" if s >= 0.28 else "FAIL")
        if v != "PASS": bad.append(t)
        print(f"{t:6.2f} {s:5.3f} {px:8d}  {v}")
    t = round(t + a.step, 3)
if sims:
    print(f"SUMMARY frames_with_face={len(sims)} mean={np.mean(sims):.3f} min={np.min(sims):.3f} median={np.median(sims):.3f} non_pass_at={bad}")
