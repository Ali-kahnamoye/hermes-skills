# Music for beat-synced edits

## Licensing comes first

Trending audio on Instagram/TikTok is licensed. Baking it into an export gets the post muted or reach-limited, and business accounts often cannot select those tracks at all. The professional pattern:

1. Export the reel with an original or royalty-free track (or with no audio at all).
2. Also export a `_mute` version.
3. Tell the user which trend to attach in-app, and that the cut points sit on a regular beat grid so it still matches.

Trending rankings move weekly; read them fresh (`virlo.ai/data/trending-songs-on-instagram`, `newengen.com/insights/instagram-trends`) instead of recalling names.

## Why compose rather than source

If you compose the track, the BPM is exact and the beat grid is known to the sample, so every cut lands on a beat instead of being snapped by a detector. It also sidesteps licensing entirely. The trade-off: **you cannot hear the result.** Spectral balance and loudness are measurable; musicality is not. Tell the user the tracks are synthesized and offer to swap them, rather than asserting they sound good.

## Loudness / level targets

- Peak-normalise to about **-1 dBFS**, then measure integrated loudness with `ffmpeg -i track.wav -af ebur128=peak=true -f null -` (parse the `I:` line) and apply a **static** gain to about **-14 LUFS**. Static gain, not `loudnorm` single-pass: loudnorm pumps on short material.
- Crest factor 9-13 dB reads as a modern but not brick-walled mix.

## Spectral balance (measurable proxy for "does it sound produced")

Band **power** ratios over 20-120 / 120-500 / 500-2k / 2k-8k / 8k-18k Hz that sit in the right zone: roughly `0.34 / 0.22 / 0.20 / 0.15 / 0.09`. A raw synth mix typically measures ~0.9 in the first band (peak-normalising every drum hit makes the low end enormous) — rebalance with 2-3 iterations of per-band gain in the FFT domain.

Band window (this is the part that silently does nothing if inverted):

```python
w = 1/(1 + (lo/f)**4) * 1/(1 + (f/hi)**4)     # unity INSIDE [lo,hi]
curve *= (10**(gain_db/20))**w
```

An inverted window (`(f/lo)**4` in front) yields coefficients near zero everywhere; the mix then measures byte-identically before and after, which is the tell.

## Minimal voice recipes (additive, aliasing-free by construction)

Build each note as a sum of `k = 1..K` sines with `K = min(fc/f0, nyquist/f0)`, per-harmonic decay envelopes, then place at `beat*spb`. No filters needed for the tonal parts.

- **kick**: sine sweep `f = f1 + (f0-f1)*exp(-42t)` (f0~150, f1~46), `exp(-7t)` body, plus a 6 ms high-passed noise click; `tanh` for drive.
- **808 / sub**: same sweep with optional glide, `tanh(2.2x)`.
- **hat**: noise, high-pass ~11 kHz, `exp(-26t)` open / `exp(-62t)` closed.
- **clap**: 4 noise bursts at 0/9/19/31 ms, band-pass ~0.9-5.2 kHz, `exp(-9t)`.
- **pad**: 3 detuned voices (+-0.4%) of `1/k**1.5` harmonics under a low cutoff, slow attack, long release.
- **pluck / stab**: `1/k` or `1/k**1.15` harmonics with fast per-harmonic decay.
- **bell / marimba**: 4-6 inharmonic partials with staggered decays — cheap "expensive" texture for a reveal.
- **riser**: noise through a band-pass whose centre sweeps up, `(t/dur)**2.2` fade-in, one block per band step.
- **impact**: 44 Hz sine `exp(-4t)` plus low-passed noise `exp(-12t)`.

## Two bugs that cost real time

- **`np.roll` for stereo widening wraps the tail into sample 0** — a click on every note. Use a zero-pad shift: `np.concatenate([np.zeros(d), x[:-d]])`.
- **Sidechain and reverb must run after the balance pass**, or the rebalance undoes the intended ducking; apply `sidechain` to the *music beds only*, before summing in the reverb return.

## Stereo / glue

Convolve with a synthetic IR (decaying noise, low-passed, slight pre-delay, a few early-reflection taps) rather than a plate algorithm; normalise the IR to unit energy so `mix` behaves. Finish with a soft limiter (`tanh(x*1.05)*0.98`, then scale), a 20 ms fade-in, and a 0.9 s fade-out timed to end exactly at the beat count so the video and audio end together.
