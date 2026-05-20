#!/usr/bin/env python3
"""Tennis hit transient detector.

Reads a mono WAV, isolates high-frequency impact energy (ball/racket hits),
peak-picks above a noise threshold, and writes short windows around each peak
as individual WAV samples.

Usage:
  python3 detect_hits.py <input.wav> <out_dir> [--max N]
"""
import sys
import os
import argparse
import wave
import numpy as np
from scipy.signal import butter, filtfilt, find_peaks

SR_TARGET = 44100
WINDOW_MS = 200          # length of each extracted hit (was 260, less crowd tail)
PRE_MS = 35              # pad before the peak to keep the attack (was 25)
MIN_GAP_MS = 160         # minimum spacing between hits
HP_DET_HZ = 2200         # high-pass for transient detection
HP_OUT_HZ = 90           # high-pass on the SAVED sample to kill rumble
ENV_SMOOTH_MS = 4        # envelope smoothing window
NORM_RMS = 0.16          # target RMS for normalization (perceived loudness)
NORM_PEAK_MAX = 0.95     # but never exceed this peak
SHARPNESS_MIN = 1.6      # min ratio of (first 20ms energy) / (next 100ms energy)
                         # filters out sustained / talking / chimes

def read_wav_mono(path):
    with wave.open(path, "rb") as w:
        sr = w.getframerate()
        nch = w.getnchannels()
        sw = w.getsampwidth()
        nframes = w.getnframes()
        raw = w.readframes(nframes)
    if sw == 2:
        x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    elif sw == 3:
        b = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3)
        i32 = (b[:, 0].astype(np.int32)
               | (b[:, 1].astype(np.int32) << 8)
               | (b[:, 2].astype(np.int32) << 16))
        i32 = np.where(i32 & 0x800000, i32 - 0x1000000, i32)
        x = i32.astype(np.float32) / float(1 << 23)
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
    ap.add_argument("--max", type=int, default=64,
                    help="max hits to emit (default 64)")
    ap.add_argument("--thresh", type=float, default=0.18,
                    help="peak threshold, fraction of max envelope (default 0.18)")
    args = ap.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    x, sr = read_wav_mono(args.infile)
    print(f"loaded {args.infile}: {len(x)/sr:.1f}s @ {sr}Hz")

    # high-pass to isolate sharp impacts (for detection only)
    nyq = sr / 2.0
    b, a = butter(4, HP_DET_HZ / nyq, btype="high")
    xhp = filtfilt(b, a, x)
    # gentle high-pass on the FULL signal (for saved output) to kill rumble
    b_out, a_out = butter(2, HP_OUT_HZ / nyq, btype="high")
    x_out_full = filtfilt(b_out, a_out, x).astype(np.float32)

    # envelope (abs + box smooth)
    env = np.abs(xhp)
    win = max(1, int(sr * ENV_SMOOTH_MS / 1000.0))
    kernel = np.ones(win, dtype=np.float32) / win
    env = np.convolve(env, kernel, mode="same")

    env_max = float(env.max()) if env.size else 0.0
    if env_max == 0.0:
        print("envelope is silent; nothing to do")
        return
    height = args.thresh * env_max
    distance = int(sr * MIN_GAP_MS / 1000.0)
    peaks, props = find_peaks(env, height=height, distance=distance)
    print(f"found {len(peaks)} candidate peaks "
          f"(thresh={args.thresh}, gap={MIN_GAP_MS}ms)")

    # rank by envelope height, keep the loudest N
    heights = props["peak_heights"]
    order = np.argsort(heights)[::-1][:args.max]
    chosen = sorted(peaks[order])

    win_n = int(sr * WINDOW_MS / 1000.0)
    pre_n = int(sr * PRE_MS / 1000.0)
    attack_n = int(sr * 0.020)   # 20ms attack window
    decay_n  = int(sr * 0.100)   # 100ms decay window after attack
    written = 0
    skipped_sharp = 0
    for i, p in enumerate(chosen):
        start = max(0, p - pre_n)
        end = min(len(x_out_full), start + win_n)
        seg = x_out_full[start:end].copy()
        if seg.size < int(0.05 * sr):
            continue
        # sharpness gate: peak-aligned attack energy vs the next decay window.
        # filters out sustained sounds (talking, scoring chimes, crowd, wind).
        peak_rel = pre_n
        att_start = max(0, peak_rel - 2)
        att_end   = min(len(seg), att_start + attack_n)
        dec_end   = min(len(seg), att_end + decay_n)
        att = seg[att_start:att_end]
        dec = seg[att_end:dec_end]
        if att.size < 32 or dec.size < 32:
            continue
        att_e = float(np.sqrt(np.mean(att.astype(np.float64) ** 2))) + 1e-9
        dec_e = float(np.sqrt(np.mean(dec.astype(np.float64) ** 2))) + 1e-9
        sharpness = att_e / dec_e
        if sharpness < SHARPNESS_MIN:
            skipped_sharp += 1
            continue
        # short fade in/out to prevent clicks
        fade = max(8, int(0.004 * sr))
        seg[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
        seg[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        # RMS-normalize to consistent perceived loudness, ceiling-cap peak
        rms = float(np.sqrt(np.mean(seg.astype(np.float64) ** 2)))
        if rms > 1e-6:
            seg = seg * (NORM_RMS / rms)
        peak = float(np.max(np.abs(seg))) or 1.0
        if peak > NORM_PEAK_MAX:
            seg = seg * (NORM_PEAK_MAX / peak)
        t_s = start / sr
        name = f"hit_{written:03d}_t{t_s:07.2f}s.wav"
        write_wav_mono(os.path.join(args.outdir, name), seg, sr)
        written += 1
    print(f"wrote {written} samples to {args.outdir} "
          f"(skipped {skipped_sharp} below sharpness {SHARPNESS_MIN})")

if __name__ == "__main__":
    main()
