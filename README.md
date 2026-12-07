# Astral Age Sprint: One Minute of Star Magic

[![Astral Age Sprint](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/ichwann12/astral-age-sprint-one-minute/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/ichwann12/astral-age-sprint-one-minute/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space magic fantasy series,
made for the make.fun bounty
[Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

## The story

Lyra, the Starweaver — a hooded traveller — crosses a chrome bridge over
the stars, wakes a crystal monolith, and calls a constellation into a
starbird. She finds a floating chrome pyramid city, holds a star orb in a
crystal cave, and lets it burst into a galaxy spiral. At dawn she stands on
a cliff edge beneath a rising nebula, the sigil glowing on her cloak — the
journey complete, the stars hers to weave.

## The video

- `video.mp4` — 60 seconds, 1080x1920 vertical, H.264 + AAC, in 8 scenes
  of 7.5 seconds each, with a slow Ken Burns drift inside every scene and
  crossfades between them.
- Every scene still was generated as original art for this entry (1980s
  airbrushed New Age style); the soundtrack is an original ambient
  synth-pad piece synthesized from layered sine tones — no borrowed clips,
  art, music, logos, or characters, and no real people.
- `keyframes.jpg` — the sheet of 8 stills taken from `video.mp4` with the
  exact commands in the bounty rules (one still from the middle of each
  eighth of the video, tiled 4x2).

## How it was made

- `make_video.py` — builds the video: synthesizes the ambient soundtrack
  (`ambient.wav`, four slow pad chords: Am9 – Fmaj7 – Cmaj7 – Gadd9) with
  the Python standard library, then assembles the scenes with ffmpeg
  (zoompan + xfade). Run it with `python3 make_video.py`.
- `scenes/` — the 8 original scene stills used as the video's shots.
- `main.py` — the entry program: copies `keyframes.jpg` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` and prints that path.

## License

MIT — see [LICENSE](LICENSE).
