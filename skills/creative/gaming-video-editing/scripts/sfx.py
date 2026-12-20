"""Synthesize a compact SFX library (whoosh, impact, riser, sub-boom, click, pop)
for gaming edits. Pure numpy + wave, 48 kHz mono 16-bit.

Usage: python sfx.py OUTDIR [--dur ...]
Outputs whoosh.wav impact.wav riser.wav boom.wav pop.wav click.wav
"""
import argparse
import pathlib
import wave

import numpy as np

SR = 48000


def write(path, x):
    x = np.clip(x, -1, 1)
    data = (x * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


def env(n, attack=0.005, decay=6.0):
    t = np.arange(n) / SR
    return np.minimum(t / max(attack, 1e-4), 1.0) * np.exp(-decay * t)


def whoosh(dur=0.45):
    n = int(SR * dur)
    t = np.arange(n) / SR
    noise = np.random.default_rng(7).standard_normal(n)
    # sweep a band-passed noise upward: cheap approximation = moving average of tone-modulated noise
    f = 300 + 2400 * (t / dur) ** 1.6
    phase = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(phase) * 0.35
    x = noise * 0.55 + tone
    # fade in/out
    e = np.minimum(t / 0.12, 1) * np.minimum((dur - t) / 0.2, 1)
    return x * e * 0.7


def impact(dur=0.6):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = 90 * np.exp(-9 * t) + 45
    bass = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 7.5)
    noise = np.random.default_rng(11).standard_normal(n) * env(n, 0.001, 22)
    return (bass * 0.9 + noise * 0.35) * 0.95


def riser(dur=1.6):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = 180 * (t / dur) ** 2 * 8 + 180
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5
    noise = np.random.default_rng(3).standard_normal(n)
    noise *= (t / dur) ** 2 * 0.45
    e = (t / dur) ** 1.4
    return (tone + noise) * e * 0.6


def boom(dur=1.2):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = 70 * np.exp(-3.5 * t) + 32
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 3.2)
    return x * 0.9


def pop(dur=0.16):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = 600 + 700 * np.exp(-60 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 30) * 0.7


def click(dur=0.09):
    n = int(SR * dur)
    t = np.arange(n) / SR
    noise = np.random.default_rng(5).standard_normal(n)
    return noise * env(n, 0.0005, 55) * 0.5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    a = ap.parse_args()
    d = pathlib.Path(a.outdir)
    d.mkdir(parents=True, exist_ok=True)
    for name, fn in [("whoosh", whoosh), ("impact", impact), ("riser", riser),
                     ("boom", boom), ("pop", pop), ("click", click)]:
        write(d / f"{name}.wav", fn())
        print("wrote", d / f"{name}.wav")


if __name__ == "__main__":
    main()
