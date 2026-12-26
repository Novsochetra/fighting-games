# The Universe

A universe you start yourself. Press the button and the big bang makes gas, the gas makes the first
stars, and galaxies gather all around. The view falls into one of them, where a giant star explodes
and planets form from its dust. Each planet has a climate, weather, plants and animals that
evolve over billions of years. Fly down in the ship, walk among the animals, then travel on to other
stars and galaxies. Neither space nor time has an end.

Plain JavaScript and Three.js on WebGL 2. The worlds and all that lives on them are made by code. Open it from the
arcade home page, or go straight to `games/the-universe/` on the dev server (`npm run dev` at the
repo root).

## How it plays

| Action          | On foot        | With the jetpack | In the water | In the ship    |
| --------------- | -------------- | ---------------- | ------------ | -------------- |
| Move            | WASD, or click | WASD             | WASD         | WASD           |
| Turn the view   | drag, Q or R   | drag, Q or R     | drag, Q or R | drag, Q or R   |
| Up              | Space, a jump  | E or Space       | E or Space   | E, the nose up |
| Down            |                | X                | X            | X, nose down   |
| Go faster       | Shift          | Shift            | Shift        | Shift          |
| Jetpack on, off | F, or Space 2x | F                | F            |                |
| Light           | L              | L                | L            |                |
| Go there itself | click a spot   |                  |              | Enter          |

- The arrows turn the view too, up and down as well. The view goes all the way round the astronaut
  and the ship, and does not steer the ship: it stays where it was left until the ship is turned.
- Press **C**, or the camera button, for photo mode: the world holds still while you look round it.
  Pick a shape, a size up to 8K and a lens, then save, share or copy the picture. Zooming out moves
  the camera back, so a planet stays round.
- Press **K** for every key. The keys of the moment are also at the edge of the screen.
- Space is one view, and the ship flies in all of it. Zoom out from the ship to see the stars round it,
  then the galaxy, then the universe; zoom in to come back to the ship. **Close**, **Stars**,
  **Galaxy** and **Universe** jump to a distance, and the further off you are, the faster you fly.
- Press **G** to hide the ship or to show it again.
- In the ship an orange frame marks the star or planet ahead, and **Enter** flies there. A list shows
  the nearest stars, or the planets here, and the keys 1 to 8 fly to a star in it.
- Point at a planet, a star or a galaxy: a frame shows what it is. Click it: a panel tells about it,
  and its button takes you there. Click it twice to go at once. On a phone the panel is a sheet.
- A message about an event has a **View** button, which takes you to it.
- The ribbon at the bottom is time: drag it to travel, scroll on it to zoom, click a mark to jump.
- Ridges run over the land and join into long roads with cliffs beside them, and a trail runs along
  each. Under many places where they meet lies a cave: a label shows the way in. Walk in by a mouth,
  or drop through a hole in the roof. Caves glow with mushrooms or crystals, or hold ice or lava, as
  their world does. While time runs the land moves, so the caves close; they open when it stops.
- On a phone, a stick and round keys move the astronaut and the ship, and two fingers zoom. Time
  folds to a small bar on the ground and in the ship; its arrow opens the ribbon.
- Some stars shine alone, with no planets: dead stars, small stars, and red and blue giants that end
  as black holes. On the map a ring marks a star with planets.
- Galaxies live too. Each gathers from gas, settles into arms, swallows small ones, and may crash into
  another and end round and red. Pick **Galaxy**, and the ribbon shows its life.
- **Customize** changes the planet, the weather, life and the laws of nature, and makes new species.
  A change in the past replays history from there, and can be undone.
- One seed always gives the same history. Nothing is kept once the page is closed.

## Where things are

- `src/sim/`: the simulation, which knows nothing of the screen and runs in a worker
  (`sim/worker.js`): climate, weather, life, star systems and galaxies.
- `src/land/`: what is laid over the plain land of the simulation, for the eye and the feet only.
  `land/ridge/` makes the network of ridges. `land/cave/` makes a cave in a worker (`worker.js`): a
  plan of rooms, tunnels and ways in (`plan.js`), a field that tells air from rock (`field.js`), the
  skin between them (`nets.js`), the light in it (`light-grid.js`) and what grows there
  (`scatter.js`). `space.js` keeps bodies and the camera out of the rock. The land and the holes are
  drawn by the shader twins of the same shapes, `ridge-shader.js` and `hole-shader.js`.
  `land/patch/` keeps the drawn land: the graphics chip works out each patch once (`patch-shader.js`)
  and reads it back in every frame, until the land moves, as a phone cannot work it out 60 times a
  second.
- `src/view/`: everything drawn: planets, space, plants, animals, the astronaut, the ship, the map.
  `view/suit/` sculpts the astronaut and `view/craft/` the ship, part by part, each as one mesh made
  once while the game loads, with the tools of `view/sculpt/`.
- `src/motion/`: how the astronaut flies, swims and dives, in plain functions. `motion/landing/` is the
  way down of the ship: where it lands (`find-site.js`), its glide over the hills
  (`glide-path.js`), how it points (`attitude.js`) and the camera that never leaves it
  (`landing-camera.js`).
- `src/input/`: the keys, the shortcuts and the touch pad.
- `src/photo/`: photo mode. `take-picture.js` draws the still world once more on a big film, and a
  worker (`worker.js`) makes the file of it, so the game does not stop.
- `src/hud/`: the parts of the screen: the key guide, the gauge, the names that decode. In
  `hud/inspect/`: the frame round what you point at, and the panel about it.
- `src/ui.js`, `src/tape.js`: the panels and the ribbon of time.
- `src/sound/`: what is heard when. `mix.js` picks the song and the sounds of the place, `cues.js`
  the short sounds, `engine.js` how the ship's engine follows its flames, and `player.js` plays them
  with Howler (`packages/howler/`).
- `src/vendor/`: Three.js 0.169 as it ships, with its licence.
- `assets/fonts/`: Launch Plate, the one font of the game, drawn for it: `launch-plate.woff2` for
  titles and buttons, `launch-plate-text.woff2`, a thinner cut, for text.

## Sound

The four songs of the places in `assets/sound/` are written in [Strudel](https://strudel.cc/), then recorded to
files. Their code is in `concepts/the-universe/music/`: paste one in Strudel to hear and change it.
Strudel itself is not in the game, as its licence (AGPL-3.0) would then cover the game too.
The short sounds and the loops are made by code, for this game.

The ship has a file of its own, `ship.mp3`: four loops that follow its power, its speed and its lift,
and a sound for each thing it does. How it is made is in `concepts/the-universe/ship/`.

The Begin journey is told by a narrator. Each scene of it (`src/data/dawn-captions.js`) has a line of
the voice in `narrator.mp3` and music in `scenes.mp3`, which `src/sound/teller.js` starts together. The
voice is made by a computer and is nobody's; how it and the music are made is in
`concepts/the-universe/story/`.

The first code came in whole from a page of its own, so it is let off the size and style rules of
`eslint.config.js` until it is split up. The rules that catch mistakes hold, and new code follows
them all.
