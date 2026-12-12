#!/usr/bin/env python3
"""gen_sfx.py - offline SFX pack for meme/fun-mode edits (numpy only, no downloads).

  python gen_sfx.py outdir [--sr 48000]

Writes: whoosh.wav, boom.wav, pop.wav, ding.wav, riser.wav, scratch.wav,
        shutter.wav, tik.wav   (48 kHz mono 16-bit, peak-normalised to -1 dBFS)

Every file is short (0.15-2.0 s) and mono so it can be placed with -itsoffset or
adelay in a mix. Licensing: generated here, no third-party audio.
"""
import argparse, os, sys
import numpy as np

def norm(x, peak=0.89):
    m = np.max(np.abs(x)) or 1.0
    return (x / m) * peak

def fade(x, sr, a=0.005, r=0.02):
    n = len(x)
    ai, ri = min(int(a * sr), n // 2), min(int(r * sr), n // 2)
    if ai:
        x[:ai] *= np.linspace(0, 1, ai)
    if ri:
        x[-ri:] *= np.linspace(1, 0, ri)
    return x

def whoosh(sr, dur=0.55):
    n = int(dur * sr); t = np.arange(n) / sr
    noise = np.random.default_rng(7).standard_normal(n)
    # sweeping band emphasis via one-pole highpass whose cutoff sweeps down
    x = np.zeros(n); prev = 0.0; env = np.ones(n)
    for i in range(n):
        p = i / n
        a = 0.02 + 0.35 * (1 - p) ** 2          # cutoff falls, noise opens up
        prev = prev + a * (noise[i] - prev)
        x[i] = noise[i] - prev                  # highpassed sweep
        env[i] = np.sin(np.pi * p) ** 1.6       # hump-shaped amplitude
    return fade(norm(x * env), sr, 0.01, 0.05)

def boom(sr, dur=1.1):
    n = int(dur * sr); t = np.arange(n) / sr
    f = 120 * np.exp(-t * 2.2) + 34             # pitch drops fast -> "vine boom" thump
    ph = 2 * np.pi * np.cumsum(f) / sr
    body = np.sin(ph) * np.exp(-t * 3.0)
    click = np.random.default_rng(3).standard_normal(n) * np.exp(-t * 40) * 0.25
    return fade(norm(body + click), sr, 0.002, 0.15)

def pop(sr, dur=0.18):
    n = int(dur * sr); t = np.arange(n) / sr
    f = 900 * np.exp(-t * 18) + 180
    ph = 2 * np.pi * np.cumsum(f) / sr
    return fade(norm(np.sin(ph) * np.exp(-t * 22)), sr, 0.001, 0.02)

def ding(sr, dur=1.4):
    n = int(dur * sr); t = np.arange(n) / sr
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d)
            for f, a, d in [(1318.5, 1.0, 3.0), (1975.5, 0.5, 4.0), (2637.0, 0.25, 5.5)])
    return fade(norm(x), sr, 0.001, 0.2)

def riser(sr, dur=1.6):
    n = int(dur * sr); t = np.arange(n) / sr
    noise = np.random.default_rng(11).standard_normal(n)
    x = np.zeros(n); prev = 0.0
    for i in range(n):
        p = i / n
        prev = prev + (0.01 + 0.5 * p ** 2) * (noise[i] - prev)
        x[i] = prev
    x *= t / t[-1] ** 1.0                        # rising amplitude
    tone = np.sin(2 * np.pi * (300 * (2 ** (t / dur * 1.5))) * t) * (t / dur) * 0.4
    return fade(norm(x * 0.9 + tone), sr, 0.01, 0.05)

def scratch(sr, dur=0.7):
    n = int(dur * sr); t = np.arange(n) / sr
    rng = np.random.default_rng(5)
    noise = rng.standard_normal(n)
    # amplitude chopped by a fast, irregular gate -> vinyl scratch texture
    gate = np.clip(np.sin(2 * np.pi * (9 + 6 * np.sin(2 * np.pi * 3.1 * t)) * t) * 4, 0, 1)
    x = np.zeros(n); prev = 0.0
    for i in range(n):
        a = 0.25 + 0.25 * np.sin(2 * np.pi * 7 * t[i])
        prev = prev + a * (noise[i] - prev)
        x[i] = noise[i] - prev
    return fade(norm(x * gate), sr, 0.005, 0.05)

def shutter(sr, dur=0.22):
    n = int(dur * sr); t = np.arange(n) / sr
    rng = np.random.default_rng(9)
    noise = rng.standard_normal(n)
    click = noise * (np.exp(-t * 90) + 0.7 * np.exp(-((t - 0.075) ** 2) / 0.00012) * (t > 0.04))
    return fade(norm(click), sr, 0.0005, 0.02)

def tik(sr, dur=0.08):
    n = int(dur * sr); t = np.arange(n) / sr
    return fade(norm(np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 120)), sr, 0.0005, 0.01)

def wav(path, x, sr):
    import wave
    d = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(d.tobytes())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir"); ap.add_argument("--sr", type=int, default=48000)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    bank = {"whoosh": whoosh, "boom": boom, "pop": pop, "ding": ding,
            "riser": riser, "scratch": scratch, "shutter": shutter, "tik": tik}
    for name, fn in bank.items():
        x = fn(a.sr)
        p = os.path.join(a.outdir, f"{name}.wav")
        wav(p, x, a.sr)
        print(f"{name:8s} {len(x)/a.sr:4.2f}s  peak {20*np.log10(np.max(np.abs(x))):5.1f} dBFS  rms {20*np.log10(np.sqrt(np.mean(x**2))):5.1f} dBFS  {p}")

if __name__ == "__main__":
    main()
