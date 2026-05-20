#!/usr/bin/env python3
"""Sustained-wash extractor — opposite of detect_hits.py.

Scans a WAV for windows where energy is high AND there is NO sharp transient
inside the window (excluding moments dominated by ball/racket hits). Saves
those windows as long sustained samples for crowd / ambient / wash tracks.

Usage:
  python3 detect_wash.py <input.wav> <out_dir> [--max N]
"""
import os, sys, argparse, wave
import numpy as np
from scipy.signal import butter, filtfilt

SR_TARGET     = 44100
WASH_MS       = 1200          # length of each saved wash sample
HP_HZ         = 80            # gentle HP to remove rumble
TRANSIENT_HZ  = 2200          # filter for transient detection
SHARP_MAX     = 2.0           # window REJECTED if any 20ms slice exceeds this
NORM_RMS      = 0.14
NORM_PEAK_MAX = 0.92
MIN_GAP_S     = 1.0           # spacing between saved windows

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

def write_wav_mono(path, x, sr):
    x = np.clip(x, -1.0, 1.0)
    x_i16 = (x * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(x_i16.tobytes())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("infile")
    ap.add_argument("outdir")
    ap.add_argument("--max", type=int, default=40)
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)

    x, sr = read_wav_mono(args.infile)
    print(f"loaded {args.infile}: {len(x)/sr:.1f}s @ {sr}Hz")
    nyq = sr / 2.0
    b_hp, a_hp = butter(2, HP_HZ / nyq, btype="high")
    x_clean = filtfilt(b_hp, a_hp, x).astype(np.float32)

    b_tr, a_tr = butter(4, TRANSIENT_HZ / nyq, btype="high")
    x_tran = filtfilt(b_tr, a_tr, x).astype(np.float32)

    win_n  = int(sr * WASH_MS / 1000.0)
    slice_n = int(sr * 0.020)          # 20ms slices for transient detection
    hop_n  = int(sr * 0.500)           # scan every 500ms
    gap_n  = int(sr * MIN_GAP_S)

    candidates = []  # (rms, start)
    for s in range(0, len(x_clean) - win_n, hop_n):
        seg = x_clean[s:s + win_n]
        rms = float(np.sqrt(np.mean(seg.astype(np.float64) ** 2)))
        if rms < 0.018:
            continue
        # transient ratio: highest 20ms slice energy / median slice energy
        tr_seg = x_tran[s:s + win_n]
        slices = tr_seg[: (len(tr_seg) // slice_n) * slice_n].reshape(-1, slice_n)
        slice_e = np.sqrt(np.mean(slices.astype(np.float64) ** 2, axis=1)) + 1e-9
        ratio = float(np.max(slice_e) / np.median(slice_e))
        if ratio > SHARP_MAX:
            continue  # contains a sharp hit, skip
        candidates.append((rms, s))
    # rank by RMS descending, keep loudest N with min spacing
    candidates.sort(key=lambda x: -x[0])
    chosen = []
    for rms, s in candidates:
        if all(abs(s - cs) >= gap_n for _, cs in chosen):
            chosen.append((rms, s))
        if len(chosen) >= args.max:
            break
    print(f"selected {len(chosen)} wash windows from {len(candidates)} candidates")

    fade = max(64, int(sr * 0.020))    # 20ms in/out fades
    written = 0
    for i, (rms, s) in enumerate(sorted(chosen, key=lambda x: x[1])):
        seg = x_clean[s:s + win_n].copy()
        seg[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
        seg[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        rms_now = float(np.sqrt(np.mean(seg.astype(np.float64) ** 2)))
        if rms_now > 1e-6:
            seg = seg * (NORM_RMS / rms_now)
        peak = float(np.max(np.abs(seg))) or 1.0
        if peak > NORM_PEAK_MAX:
            seg = seg * (NORM_PEAK_MAX / peak)
        t_s = s / sr
        name = f"wash_{written:03d}_t{t_s:07.2f}s.wav"
        write_wav_mono(os.path.join(args.outdir, name), seg, sr)
        written += 1
    print(f"wrote {written} wash samples to {args.outdir}")

if __name__ == "__main__":
    main()
