# From Nothing

A universe you start yourself. Press the button and the big bang makes gas, the gas makes the first
stars, and galaxies gather all around. The view falls into one of them, where a giant star explodes
and planets form from its dust. Each planet has a climate, weather, plants and animals that
evolve over billions of years. Fly down in the ship, walk among the animals, then travel on to other
stars and galaxies. Neither space nor time has an end.

Plain JavaScript and Three.js on WebGL 2. Everything on screen is made by code. Open it from the
arcade home page, or go straight to `games/from-nothing/` on the dev server (`npm run dev` at the
repo root).

## How it plays

| Action           | On the ground         | In the ship            |
| ---------------- | --------------------- | ---------------------- |
| Move             | WASD, or click a spot | W, S                   |
| Turn             | drag                  | drag, or A and D       |
| Go faster        | Shift                 | Shift                  |
| Jetpack          | F                     |                        |
| Fly on autopilot |                       | click a planet or star |
| Take off         | T                     |                        |
| Star map         | M                     | M                      |

- The ribbon at the bottom is time: drag it to travel, scroll on it to zoom, click a mark to jump.
- Galaxies live too. Each gathers from gas, settles into arms, swallows small ones, and may crash into
  another and end round and red. Open the star map, pick **Galaxy**, and the ribbon shows its life.
- **Customize** changes the planet, the weather, life and the laws of nature, and makes new species.
  A change in the past replays history from there, and can be undone.
- One seed always gives the same history. Nothing is kept once the page is closed.

## Where things are

- `src/sim/`: the simulation, which knows nothing of the screen and runs in a worker
  (`sim/worker.js`): climate, weather, life, star systems and galaxies.
- `src/view/`: everything drawn: planets, space, plants, animals, the astronaut, the ship, the map.
- `src/ui.js`, `src/tape.js`: the panels and the ribbon of time.
- `src/vendor/three/`: Three.js 0.169, as it ships, with its licence.

The code came in whole from a page of its own, so it is let off the size and style rules of
`eslint.config.js` and `stylelint.config.js` until it is split up. The rules that catch mistakes hold.
