# The small animals, drawn again

Hand-drawn a letter a pixel after `chatgpt/small-life`, `cave-life` and `macaque` (the macaques are
simplified from the painted poses, one head on every body). Outlined, hard edges, at most ten
colours a picture, one picture pixel to a world pixel, all facing right.

## Build

    cd concepts/stages/phnom-banan/scripts
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_life.py

Saves only the animals. Art: `pb_life_{water,kingfisher,myna,egret,cave,bats,monkey,tools}.py`.
`pb_air.py`, `pb_dress_day.py` and `pb_dress_cave.py` draw the same ones; `pb_dress_day.py` now runs
`life` after the covers and ordered pieces so these are the ones kept. `pb_life.py` does not write
the dress tables: a changed frame count is edited in the table by hand (done below).

## Sizes (world pixels)

- dress: frog 11x7 (4), cv-frog 11x7 (6, brown), crab 11x9 (2), dragonfly 11x11 (4, was 2),
  fish-leap 34x23 (14), tokay-gecko 12x16 (4), cv-gecko 12x16 (6), cv-fish 13x7 (4, cream),
  cv-cricket 16x10 (4, new), kingfisher 13x11 (4), kingfisher-dive 11x11 (2), myna 14x11 (3),
  myna-flight 17x16 (8), egret 30x26 (4), egret-flying 31x22 (4, was 2), cv-bat-one 17x11 to
  cv-bat-bunch 46x18 (8), bat-cluster 25x13 (3), bat-burst 60x48 (8).
- macaques: sit 20x22, banana 21x22, walk 27x21, crouch 23x21, groom 33x22, leap 35x18.
- fx: kingfisher-fly (6 beats, was 2), kingfisher-far sit, dive and fly (new, for far planes),
  egret-fly (4), egret-mid (4, new), egret-stand-far (3, new), egret-far (3), bat (6, was 4),
  leap (4, replaces leap-up, level, down).

## Lists changed

`air-birds` (far kingfisher and `egretFar`, perch and ground heights), `air-river-far` (uses both),
`air-small` (6 bat beats, 4 dragonfly frames), `air-water` (leaper uses `air-leap-*`),
`air-monkeys` (leap height by one row), `dress-river` (dragonfly, egret-flying), `dress-cave`
(cv-cricket).

## For the composers

- `cv-cricket` and `crab` are placed nowhere; place them where wanted (cricket sinks 1).
- The leaping fish did not show in the game at the river (x 1052, 1124) or bridge (552, 632) spots
  tried: a leaper is hidden where the road stands over it. Move them to open water.
- The bridge's standing egret (x 958) is half off the screen at the zone's end; about x 930 fits it.

## Weak

- Not seen in the game: crab, cricket, blind fish, standing far egret, the leaping fish, the myna
  taking off from a cover, the bat burst from a cover.
- At 7 to 13 pixels the far kingfisher, frog and fish carry their shape by colour more than line.
- The macaques share one face; grooming is a single reaching arm.
