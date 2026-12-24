# The story of the beginning

The sound of From Nothing's Begin journey: a narrator over music and the sounds of space, one piece
for each scene, so the voice, the music and the picture stay together at any pace.

- `lines.json`: what the narrator says, the same words as in `src/data/dawn-captions.js`.
- `narrate.py`: says them, with a voice made from a description by Qwen3-TTS VoiceDesign (Apache-2.0).
  It is nobody's real voice.
- `cut.py`: cleans the take and cuts it into lines.
- `instruments.py`: the strings, choir, glass, piano and blasts, all made by code.
- `desk.py`: puts the sounds of a scene together, in one big hall.
- `scenes.py`: what plays in each scene, and when.
- `mix.py`: turns the music down under the voice and writes the game's `scenes.mp3`, `narrator.mp3`
  and `before-stars.mp3`.

To make them again, with `ffmpeg` and Python 3.12 (`mlx-audio`, `numpy`, `scipy`, `soundfile`), in a
copy of this folder:

    python narrate.py && python cut.py && python mix.py <the game's assets/sound folder>

`spans.json` then holds where each scene starts and how long it is, for `STORY_SPANS_MS` in
`src/data/sounds.js`. Another take has other pauses: set `STARTS` in `cut.py` to them.
