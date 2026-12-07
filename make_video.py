#!/usr/bin/env python3
"""Build Astral Age Sprint: One Minute of Star Magic (video.mp4).

Reads the 8 AI-generated scene stills in scenes/, applies a slow Ken Burns
zoom to each, crossfades between scenes (8 x 7.5 s = 60 s total), and mixes
in an original ambient synth-pad soundtrack synthesized here with the
standard library only (no borrowed music). Runs ffmpeg for the assembly.
"""

import glob
import math
import os
import struct
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES_DIR = os.path.join(HERE, "scenes")
WAV_PATH = os.path.join(HERE, "ambient.wav")
OUT_PATH = os.path.join(HERE, "video.mp4")

SCENE_LEN = 8.375      # seconds per scene clip (incl. 1 s crossfade overlap)
FADE = 1.0             # crossfade duration in seconds
TOTAL = 8 * SCENE_LEN - 7 * FADE   # 60.0 s
FPS = 30
W, H = 1080, 1920
SR = 44100

# Four slow pad chords, 15 s each: Am9 - Fmaj7 - Cmaj7 - Gadd9.
CHORDS = [
    [110.00, 130.81, 164.81, 246.94, 329.63],
    [87.31, 110.00, 130.81, 164.81, 220.00],
    [130.81, 164.81, 196.00, 246.94, 329.63],
    [98.00, 123.47, 146.83, 220.00, 329.63],
]
CHORD_LEN = 15.0
XFADE = 3.0


def chord_sample(freqs, t):
    """One stereo-ish mono sample of a chord at time t (seconds)."""
    v = 0.0
    for f in freqs:
        # Two detuned oscillators per note plus a soft octave shimmer.
        vib = 1.0 + 0.0015 * math.sin(2.0 * math.pi * 0.11 * t)
        v += 0.55 * math.sin(2.0 * math.pi * f * vib * t)
        v += 0.35 * math.sin(2.0 * math.pi * f * 1.0023 * vib * t + 0.7)
        v += 0.10 * math.sin(2.0 * math.pi * f * 2.0 * t)
    return v / (len(freqs) * 1.0)


def make_wav():
    n = int(TOTAL * SR)
    frames = bytearray()
    for i in range(n):
        t = i / SR
        # Chord index and crossfade weight between neighbouring chords.
        pos = t / CHORD_LEN
        idx = min(int(pos), len(CHORDS) - 1)
        frac = pos - int(pos)
        # Smooth 3 s crossfade at each chord boundary.
        w = 0.0
        if frac < XFADE / CHORD_LEN:
            w = 0.5 - 0.5 * math.cos(math.pi * frac / (XFADE / CHORD_LEN))
            prev = CHORDS[idx - 1] if idx > 0 else CHORDS[idx]
            s = (1.0 - w) * chord_sample(prev, t) + w * chord_sample(CHORDS[idx], t)
        else:
            s = chord_sample(CHORDS[idx], t)
        # Slow breathing swell + master fade in/out.
        swell = 0.75 + 0.25 * math.sin(2.0 * math.pi * t / 24.0)
        env = min(1.0, t / 2.0) * min(1.0, max(0.0, (TOTAL - t) / 4.0))
        # Gentle stereo width: right channel slightly delayed in phase.
        left = s * swell * env * 0.30
        right = s * swell * env * 0.30 * 0.97
        frames += struct.pack(
            "<hh",
            max(-32767, min(32767, int(left * 32767))),
            max(-32767, min(32767, int(right * 32767))),
        )
    with wave.open(WAV_PATH, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(bytes(frames))
    print("wrote", WAV_PATH, os.path.getsize(WAV_PATH), "bytes")


def build_video():
    scenes = sorted(glob.glob(os.path.join(SCENES_DIR, "*.webp")))
    assert len(scenes) == 8, f"expected 8 scenes, found {len(scenes)}: {scenes}"
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for path in scenes:
        cmd += ["-framerate", str(FPS), "-loop", "1", "-t", str(SCENE_LEN), "-i", path]
    cmd += ["-i", WAV_PATH]
    filters = []
    for i in range(8):
        filters.append(
            f"[{i}:v]scale=2160:3840,"
            f"zoompan=z='min(1+0.00045*on,1.11)':x='iw/2-(iw/zoom/2)':"
            f"y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
            f"format=yuv420p,setpts=PTS-STARTPTS[v{i}]"
        )
    cur = "v0"
    for k in range(1, 8):
        off = (k) * (SCENE_LEN - FADE)
        filters.append(
            f"[{cur}][v{k}]xfade=transition=fade:duration={FADE}:"
            f"offset={off:.3f}[x{k}]"
        )
        cur = f"x{k}"
    filters.append(f"[{cur}]format=yuv420p[vout]")
    cmd += [
        "-filter_complex", ";".join(filters),
        "-map", "[vout]", "-map", "8:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "128k",
        "-t", str(TOTAL), "-movflags", "+faststart",
        OUT_PATH,
    ]
    print("running ffmpeg ...")
    subprocess.run(cmd, check=True)
    print("wrote", OUT_PATH, os.path.getsize(OUT_PATH), "bytes")


if __name__ == "__main__":
    make_wav()
    build_video()
    print("done:", OUT_PATH)
