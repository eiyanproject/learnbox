#!/usr/bin/env python3
"""Makes the Listen player's background loop: a quiet, original lo-fi beat.

Nothing is sampled: every sound is synthesised here (electric-piano chords,
bass, kick, snare, swung hats, vinyl crackle), so the loop has no licence
beyond this repository's. The output is committed; re-run only to change it.

    python3 scripts/make-lofi-bed.py out.wav [--seed N]

Then encode it quiet - the bed sits 18 dB under the voice's -16 LUFS - with
a fixed gain, so the loop's own dynamics are kept:

    I=$(ffmpeg -nostats -i out.wav -af ebur128 -f null - 2>&1 | awk '/^ +I:/{v=$2} END{print v}')
    ffmpeg -i out.wav -af "volume=$(python3 -c "print(-34-($I))")dB" \
        -c:a libopus -b:a 48k web/public/listen/lofi-bed.opus

Needs numpy only. The loop is filtered in the frequency domain over its own
length, which treats it as periodic, so it repeats without a click.
"""
import argparse
import wave

import numpy as np

SR = 48000
BPM = 74
BEAT = 60 / BPM
BARS = 16
LOOP = int(round(BARS * 4 * BEAT * SR))

# Dm9 - G13 - Cmaj9 - Am9, a bar each, as MIDI notes.
CHORDS = [
    [50, 57, 60, 64, 65],  # D  A  C  E  F
    [43, 53, 57, 59, 64],  # G  F  A  B  E
    [48, 55, 59, 62, 64],  # C  G  B  D  E
    [45, 55, 59, 60, 64],  # A  G  B  C  E
]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def place(out, sound, t, gain=1.0):
    """Adds sound at time t (seconds), wrapping past the end of the loop."""
    i = int(t * SR) % LOOP
    n = len(sound)
    end = min(n, LOOP - i)
    out[i:i + end] += gain * sound[:end]
    if end < n:
        out[:n - end] += gain * sound[end:]


def band(x, lo, hi):
    """Keeps lo..hi Hz of x, by FFT (circular, which suits short one-shots too)."""
    f = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), 1 / SR)
    f[(freqs < lo) | (freqs > hi)] = 0
    return np.fft.irfft(f, len(x))


def eq(x, points):
    """Smooth EQ by FFT over the whole loop (circular, so the loop stays
    seamless). points are (Hz, dB), interpolated on a log-frequency scale."""
    f = np.fft.rfft(x)
    freqs = np.maximum(np.fft.rfftfreq(len(x), 1 / SR), 1.0)
    hzs, dbs = zip(*points)
    gain_db = np.interp(np.log10(freqs), np.log10(hzs), dbs)
    return np.fft.irfft(f * 10 ** (gain_db / 20), len(x))


def rhodes(m, dur, rng):
    t = np.arange(int(dur * SR)) / SR
    f = hz(m) * (1 + rng.uniform(-0.0015, 0.0015))
    env = np.exp(-t / 1.6) * (1 - np.exp(-t / 0.008))
    tone = (np.sin(2 * np.pi * f * t)
            + 0.25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.6)
            + 0.08 * np.sin(2 * np.pi * 4.01 * f * t) * np.exp(-t / 0.08))
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.2 * t)
    return tone * env * trem


def kick():
    t = np.arange(int(0.35 * SR)) / SR
    f = 48 + 70 * np.exp(-t / 0.04)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)


def snare(rng):
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    noise = band(rng.standard_normal(n), 1200, 5000) * np.exp(-t / 0.07)
    body = 0.5 * np.sin(2 * np.pi * 185 * t) * np.exp(-t / 0.05)
    return 0.6 * noise + body


def hat(rng, open_=False):
    n = int((0.12 if open_ else 0.035) * SR)
    t = np.arange(n) / SR
    return band(rng.standard_normal(n), 6000, 14000) * np.exp(-t / (0.04 if open_ else 0.012))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)

    keys = np.zeros(LOOP)
    bass = np.zeros(LOOP)
    drums = np.zeros(LOOP)
    swing = 0.62  # where the off-beat 8th lands, as a fraction of the beat

    for bar in range(BARS):
        chord = CHORDS[bar % 4]
        t0 = bar * 4 * BEAT
        # Chord on 1, a softer re-strike on the "and" of 2, slightly strummed.
        for when, vel in ((0.0, 1.0), (1 + swing, 0.55)):
            for k, m in enumerate(chord[1:]):
                place(keys, rhodes(m, 3.2, rng), t0 + when * BEAT + k * 0.012, vel * rng.uniform(0.8, 1.0))
        root = chord[0] - 12 if chord[0] >= 48 else chord[0]
        for when in (0.0, 2 + swing):
            t = np.arange(int(1.2 * SR)) / SR
            body = np.sin(2 * np.pi * hz(root) * t) + 0.35 * np.sin(2 * np.pi * 2 * hz(root) * t)
            place(bass, body * np.exp(-t / 0.55) * (1 - np.exp(-t / 0.01)), t0 + when * BEAT)
        # Drums: kick 1 and the "and" of 3, snare 2 and 4, swung 8th hats.
        place(drums, kick(), t0, 1.0)
        place(drums, kick(), t0 + (2 + swing) * BEAT, 0.7)
        if bar % 4 == 3:
            place(drums, kick(), t0 + (3 + swing) * BEAT, 0.45)
        place(drums, snare(rng), t0 + 1 * BEAT + 0.01, 0.4)
        place(drums, snare(rng), t0 + 3 * BEAT + 0.01, 0.4)
        for beat in range(4):
            place(drums, hat(rng), t0 + beat * BEAT, rng.uniform(0.18, 0.26))
            open_ = beat == 3 and bar % 2 == 1
            place(drums, hat(rng, open_), t0 + (beat + swing) * BEAT, rng.uniform(0.10, 0.16))

    # Vinyl: soft hiss and sparse crackle.
    hiss = band(rng.standard_normal(LOOP), 800, 7000) * 0.002
    crackle = np.zeros(LOOP)
    for i in rng.integers(0, LOOP, size=BARS * 40):
        crackle[i] = rng.uniform(-1, 1) * rng.uniform(0.01, 0.035)
    crackle = band(crackle, 1500, 9000)

    mix = 0.22 * keys + 0.55 * bass + 0.6 * drums + hiss + crackle
    # Warm, not muffled: a low shelf for the bottom, a dip in the busy mids,
    # an open top that rolls off gently above 7 kHz, nothing below 30 Hz.
    mix = eq(mix, [(20, -30), (30, -6), (45, 4), (120, 4), (300, 0), (700, -2),
                   (1200, -4), (2500, -1.5), (5000, 0), (7000, -1), (12000, -10), (24000, -24)])
    # Headroom instead of saturation: peaks are normalised, never clipped.
    mix /= np.max(np.abs(mix)) + 1e-9
    stereo = np.stack([mix, np.roll(mix, int(0.011 * SR))], axis=1)  # a touch of width

    pcm = (stereo * 0.9 * 32767).astype("<i2")
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"{a.out}: {LOOP / SR:.1f} s loop, {BARS} bars at {BPM} BPM")


if __name__ == "__main__":
    main()
