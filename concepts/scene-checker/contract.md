# How a game and the scene checker talk: a scan folder, version 1

The game's connector writes a folder. The checker reads it and writes `marks.json` into it. Neither loads the other's code.
All places are in world pixels: one game pixel, x to the right, y down, from the scene's top left corner. A zone may have a space of its own (a ride, id `ride-0`): then all its places are from that zone's own top left corner, and it says `ownSpace: true`.

## `scan.json`, written by the connector

- `version`: 1
- `game`, `scene` (a mission), `view` (`side` or `top`), `takenAt`, `commit` (or null)
- `tile`: size of a ground block in pixels, or null
- `zones`: `[{ id, name, left, right, top, bottom, ownSpace }]`; `ownSpace` may be left out when false
- `shots`: `[{ file, zone, x, y, width, height, kind, finer }]`. `file` is a PNG at 1 game pixel to 1 picture pixel, never enlarged. x and y are the world place of its top left corner.
  - `finer` (optional): how many game pixels of the shot hold something drawn finer than one game pixel, which a 1 to 1 picture cannot show
  - `full`: what the player sees, without the screen's own signs (score, life)
  - `plain`: the same without the hero, enemies, light, weather and other effects
  - `ground`: only the ground, everything else transparent
- optional, better checks when given (an item of `ground`, `water` or `things` inside a zone with `ownSpace` must carry `zone`, that zone's id):
  - `ground`: `[{ x, y, width, height, material }]`, the solid blocks
  - `walk`: `[[[x, y], ...], ...]`, a list of lines the hero walks on, each a list of points; those of a zone with `ownSpace` go in that zone's own `walk` instead
  - `water`: `[{ x, y, width, height }]`
  - `things`: `[{ id, name, picture, x, y, width, height, layer, stands, holds }]`; `layer` is `far`, `behind`, `middle` or `front`; `stands` is `ground`, `wall`, `hangs`, `water`, `air` or null when not known; `holds` (optional) is the id of the thing, or the word `ground`, that it must touch (a root: its tree), or null when not known. The connector gives it only from what the game's data says, never from a guess
  - `pictures`: `[{ name, file, painting, pixelized }]`, where each picture came from; null when not known

Only `version`, `game`, `scene`, `zones` and `shots` are needed. Without the rest the checker does what the pictures allow and says what it could not check.

## `marks.json`, written by the checker

`{ version: 1, checked: [names], notChecked: [{ name, why }], marks: [...] }`, each mark:
`{ id, zone, x, y, width, height, fault, words, foundBy, sure, thing, state }`

- `fault`: a short name such as `gap`, `floating`, `slant-cut`, `plastic`, `repeat`, `pixel-size`, `colours`, `mess`, `odd`
- `words`: one short plain sentence for the user
- `foundBy`: `code`, `eyes` or `user`; `sure`: `high` or `low`; `thing`: an id from `things`, or null
- `state`: `open`, `fixed`, or `fine` (the user says it is no fault; the checker must remember it and not mark it again)

A user's circle is a mark with `foundBy: "user"`. It also goes into the book of bad examples.

A change to this file must be agreed by both sessions; tell the session that started you.
