# Garuda Skies

A pixel jet dogfight. Pick one of five aircraft and one of three worlds, then fight bots offline or
other people online. Most hits when the clock ends wins, or the first to ten.

Plain JavaScript and WebGL 2, native ES modules, run as they are written on the dev server; the
arcade's build joins them into one bundle and a worker (`apps/web/arcade/build-steps/bundle-game.js`).
Open it from the arcade home page, or go straight to `games/garuda-skies/` on the dev server
(`npm run dev` at the repo root).

## How it plays

- Three ways to fly: **Dogfight** (one to five bots, three skills), **Online** (a quick match, or a
  private room joined by a code, up to eight pilots with bots in the empty seats) and **Free
  flight**.
- The jet cannot crash: it pulls up by itself before land and water. Until the player first steers it
  flies lazy S-turns.
- The gun fires by itself when the nose is on a rival in reach; the small ring ahead of a rival is
  where to put the nose. Missiles need a lock and come back one by one. A barrel roll at the last
  moment throws a missile off.
- Three views, one after the other: from behind, from the cockpit, and from above with north up. In
  the view from above the jet flies to the pointer; in the other two the pointer's distance from the
  middle turns, climbs and dives.
- A phone flies held upright or sideways, and may be turned in the middle of a flight. A finger
  dragged over the open sky looks round: the view circles the jet, turns the pilot's head in the
  cockpit, and pulls the land along from above. Let go, and it comes back by itself.

| Action      | Mouse       | Keyboard         | Gamepad    | Touch        |
| ----------- | ----------- | ---------------- | ---------- | ------------ |
| Steer       | move        | arrows or WASD   | left stick | stick        |
| Afterburner | hold left   | Shift            | LT or RT   | Boost        |
| Barrel roll | click left  | Q, E             | A, B or LB | Roll         |
| Missile     | right click | F, Ctrl or Enter | X or RB    | Fire         |
| Change view |             | Space or V       | Y          | View         |
| Look round  |             |                  |            | drag the sky |
| Pause       |             | Esc or P         | Start      | Pause        |

## The look

The world is drawn about 340 pixels tall and scaled up in whole steps, so every pixel is a square.
Each world has a palette of 80 colours (`src/art/palettes/`); every pixel is put on one of its two
nearest by a 4x4 Bayer pattern, and nothing is smoothed. When frames stay slow the pacer
(`src/app/pacer.js`) first drops the reflections, then draws with bigger pixels.

A world is made on the player's own device from its recipe (`src/worldgen/recipes/<id>/`) in about
four seconds, by workers. Nothing of it is downloaded but a small picture for the map screen.

## Working on it

- `dev/lab/?world=angkor` on the dev server builds one world; `lab.look({ x, y, z, heading, pitch })`
  in the console draws it from any place, and `jet: { id, heading, pitch, bank, flame, at }` puts an
  aircraft in the picture.
- Online play on one computer needs the live service: `LIVE_GAMES=garuda-skies npm run live` beside
  `npm run dev` (its voice variables may hold any text for this), and two windows.
- How it is put together: "Game: Garuda Skies" in `docs/architecture.md`.
