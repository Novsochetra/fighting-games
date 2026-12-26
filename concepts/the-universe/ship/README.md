# The sound of the ship

A thrust engine made of fire: rumble, torn hot gas, hiss and the crackle of shocks. It has no notes in
it, as the first one, made of slowed cymbals and drum rolls, sounded like a Khmer orchestra.

- `fire.py`: makes four long recordings of raw fire, `fire-0.wav` to `fire-3.wav` (rumble, gas, hiss,
  crackle). Strudel's own noise is one loop of two seconds, and copies of it on top of each other buzz.
- `*.strudel`: shape that fire in [Strudel](https://strudel.cc/). Load the four files there as the
  sample `fire`. `bassdrum1` and `oceandrum` are real recordings, from VCSL (CC0).
  - loops: `idle` (the engine at rest), `burn` (thrust), `rush` (boost and top speed), `hover` (the
    lift jets),
  - short sounds: `wake` (the player boards), `surge` (the throttle opens), `leap` (top speed),
    `liftOff`, `touchDown`, `warp` (the jump between stars).
- `cut.py`: cuts the recordings of them, five cycles of a loop and three of a short sound, as
  `out/<name>.wav`, into the game's one file, and prints where each one starts, for
  `SHIP_LOOP_SPANS_MS` and `SHIP_CUE_SPANS_MS` in `src/data/sounds.js`:

      python fire.py <folder of the samples>
      python cut.py <the game's assets/sound folder>/ship.mp3

They need `ffmpeg` and Python 3 with `numpy` and `scipy`.
