# Lint, the rides' sounds and the struck props (tidy)

Paths are from `apps/web/games/steel-and-dust/`.

## Lint and format

ESLint and Prettier over the 923 files of `src`, `test` and `dev` that differ from HEAD or are new.
`npm run typecheck` covers the arcade only, not the games, so it was not run.

Mended: `src/sim/fx/update-effects.js` (a blank line after the Hanger's spread). The older reds
(`move-cues.js`, `enemy-sprites.js`, `shot-rules.js`, `thinkEnemy`) were already gone.

Still red, all from our older copy of Neak Pean's unfinished work, and green in the `neak-pean`
tree as it stands, so take theirs and do not mend them here:

- `src/data/gallop-sprites.js` 153 lines (they split it),
- `src/render/draw-world.js` 151 lines (152 without our change),
- `src/render/fx/floaters.js` complexity 12 (they added two helpers),
- `src/render/text/draw-text.js` a blank line,
- Prettier: `src/data/backdrops/neak-pean-air-conduit.js`.

## The rides' sounds

Cues: `src/data/phnom-banan-ride-cues.js` (by `ride.art`; the times come from the exits and from the
pictures' own `show`, so they move with them). Player: `src/sim/stage/ride-cues.js`, one call in
`stepRide`. A tick the hoist is held on by raiders sounds once. The engine's `crumble`, `break`,
`creak` and `heavy` still play under them.

| Ride | Ticks                         | Sound                                                  |
| ---- | ----------------------------- | ------------------------------------------------------ |
| fall | 2, 30                         | `plankGroan`                                           |
| fall | 56, 60, 90, 206               | `plankSplit`, `fallWind`, `fallWings`, `rubbleLanding` |
| up   | 30                            | `hoistStart`                                           |
| up   | every 24th and 7th of the way | `hoistChain`, `hoistCreak` (they slow with the deck)   |
| up   | 0.465 of the way (about 406)  | `weightPass`                                           |
| up   | 400, 500, 590, 722            | `darkWings` (the last as they pour over the rim)       |
| up   | 504, 596, 682, 758, 830       | `greatWing`                                            |
| up   | 780, 960                      | `eveningCalm`, `hoistStop`                             |

Sounds: `src/audio/live/pb-fall-sounds.js`, `pb-hoist-sounds.js`; all of the mission's are gathered
in `phnom-banan-sounds.js`, which `live-sounds.js` spreads once.

## A bug mended in our earlier sounds

The noise buffer is one second long and `noise()` enters it at random without looping, so a `hiss`
longer than 0.2 s could stop early: the bats' rush (2.7 s) could be all but silent. `long-hiss.js`
loops it; `bat-sounds.js`, `bat-mother-sounds.js` and the ride sounds use it for their long layers.
Other roads' long `hiss` sounds have the same fault and were left as they are.

## Struck props

- The hung tub played `timber` (a tree trunk coming down). It now plays `tubCut`
  (`src/data/prop-knocks.js`, one line in `sim/hazards/timber-props.js`); its landing keeps `break`.
- Jars, sacks, crates, baskets, the barricade and the kegs already sounded; a test now holds each.
- Silent, as on every road: a cover with no one behind it.

## Tests

`test/unit/sim/ride-cues.test.js`, `prop-knocks.test.js`, `test/unit/audio/phnom-banan-sounds.test.js`,
`test/integration/sim/phnom-banan-struck.test.js`, one case more in `phnom-banan-rides.test.js`, the
new names in `live-sounds.test.js`. All audio, ride and prop tests passed by file. With the computer
loaded, `audio.test.js` can pass its 5 s limit; with a longer one it is green.

## Weak

- No one has listened. Levels were only measured, in an offline render through the game's chain: the
  loudest 50 ms of each new sound is at most 0.045 against 0.18 for `timber`. The two rides' cues
  alone, without the engine's own sounds, are in the scratchpad: `work/tidy/pbFall-cues.wav` and
  `pbHoist-cues.wav`.
- `fallWings`, `plankGroan` and `hoistChain` are very soft and may be lost under the music on a phone.
- The same render shows one-sample peaks up to 0.9 before the chain on sounds with clicks, the old
  `creak` and `timber` too. Not looked into.
