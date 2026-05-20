#!/usr/bin/env python3
"""Categorize tennis hit samples by spectral character.

For each hit_*.wav in <dir>, compute:
  - RMS energy
  - spectral centroid (brightness)
  - duration of non-silent portion

Then bucket into four categories and write manifest.json:
  - sharp  : bright + short  -> ball hits, racket strings
  - mid    : medium brightness, medium length -> racket lip, frame pings
  - dull   : low brightness, longer -> court ground hits, body / shoe-on-court
  - broad  : long duration with broad spectrum -> crowd swells, wind, ambient

Usage:
  python3 categorize_hits.py <hits_dir> <out_manifest.json>
"""
import sys, os, json, wave
import numpy as np

SR_DEFAULT = 44100

def read_wav_mono(path):
    with wave.open(path, "rb") as w:
        sr = w.getframerate()
        nch = w.getnchannels()
        sw = w.getsampwidth()
        nframes = w.getnframes()
        raw = w.readframes(nframes)
    if sw == 2:
        x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    elif sw == 4:
        x = np.frombuffer(raw, dtype=np.int32).astype(np.float32) / float(1 << 31)
    else:
        raise ValueError(f"unsupported sample width: {sw}")
    if nch > 1:
        x = x.reshape(-1, nch).mean(axis=1)
    return x, sr

def features(x, sr):
    if x.size == 0:
        return {"rms": 0.0, "centroid": 0.0, "dur": 0.0}
    rms = float(np.sqrt(np.mean(x.astype(np.float64) ** 2)))
    # active duration: from first to last sample above 5% of peak
    thresh = 0.05 * float(np.max(np.abs(x))) if x.size else 0.0
    above = np.where(np.abs(x) > thresh)[0]
    if above.size > 1:
        dur = (above[-1] - above[0]) / sr
    else:
        dur = len(x) / sr
    # spectral centroid via FFT magnitude
    n = 1 << int(np.ceil(np.log2(max(64, len(x)))))
    if n > 16384:
        n = 16384
    xpad = np.zeros(n, dtype=np.float32)
    take = min(n, len(x))
    xpad[:take] = x[:take]
    # window to reduce edge artifacts
    win = np.hanning(take).astype(np.float32)
    xpad[:take] *= win
    spec = np.abs(np.fft.rfft(xpad))
    freqs = np.fft.rfftfreq(n, 1.0 / sr)
    denom = float(np.sum(spec)) + 1e-12
    centroid = float(np.sum(freqs * spec) / denom)
    return {"rms": rms, "centroid": centroid, "dur": dur}

def categorize(feats, name=""):
    """Return one of: sharp, mid, dull, broad."""
    # wash_*.wav files are explicitly sustained — force into broad
    if name.startswith("wash_"):
        return "broad"
    c = feats["centroid"]
    r = feats["rms"]
    d = feats["dur"]
    # any sample with long active duration is treated as broad / sustained
    if d >= 0.30:
        return "broad"
    if c < 2400 and r > 0.13:
        return "broad"
    if c >= 4400:
        return "sharp"
    if c >= 2900:
        return "mid"
    return "dull"

def main():
    hits_dir = sys.argv[1]
    out_path = sys.argv[2]
    names = sorted(n for n in os.listdir(hits_dir)
                   if n.endswith(".wav")
                   and (n.startswith("hit_") or n.startswith("wash_")))
    entries = []
    for name in names:
        path = os.path.join(hits_dir, name)
        x, sr = read_wav_mono(path)
        f = features(x, sr)
        cat = categorize(f, name)
        entries.append({
            "name": name,
            "category": cat,
            "rms": round(f["rms"], 5),
            "centroid": round(f["centroid"], 1),
            "dur": round(f["dur"], 4),
        })
    by_cat = {"sharp": [], "mid": [], "dull": [], "broad": []}
    for e in entries:
        by_cat[e["category"]].append(e["name"])
    # rank within each category by RMS descending so default picks are loudest
    rms_lookup = {e["name"]: e["rms"] for e in entries}
    for cat, lst in by_cat.items():
        lst.sort(key=lambda n: -rms_lookup[n])
    out = {
        "samples": entries,
        "by_category": by_cat,
        "categories": ["sharp", "mid", "dull", "broad"],
        "total": len(entries),
    }
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"wrote {out_path}: {len(entries)} samples")
    for cat in ["sharp", "mid", "dull", "broad"]:
        print(f"  {cat:6s} {len(by_cat[cat]):4d}")

if __name__ == "__main__":
    main()
