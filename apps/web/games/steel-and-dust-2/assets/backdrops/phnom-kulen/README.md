# Phnom Kulen backdrops

Mission 14, the holy mountain from the morning mist to dusk, in six zones: `trail`, `river`, `cave`,
`falls`, `elephant` and `crown`. Every picture is a plain cut of a painting by ChatGPT, put on the
game's pixels by Pixelize; no script draws, scales or recolours one. `concepts/stages/phnom-kulen-2/chatgpt/README.md`
says where the paintings are; the cut pieces are in `art/` beside that folder, and the layout of each zone in
`scene/`. This writes one zone's pictures here:

```sh
python3 concepts/stages/phnom-kulen-2/scripts/pk_to_game.py crown
```

| File | What it is |
| --- | --- |
| `pk2-<zone>-far.png` | the zone's far side (`plate`), filling the screen behind everything |
| `pk2-<zone>-*.png` | what stands beside the fight (layers at parallax 1) or half way off in the mist, the haze, the spray or the dusk (at 0.3); `-turned` is the same picture turned round |
| `kit-`, `mat-`, `corner-`, `fringe-`, `fill-pk2-<zone>.png` | the zone's tile kit: blocks, the stone inside them, their round corners, what grows on their edges and the dark underneath (`phnom-kulen-tiles.js`) |
| `dress/pk2-<zone>-*.png` | small things set on the ground (`dress`) |
| `fx/pk2-<zone>-*.png` | animals, falling water and foam, frame by frame (`phnom-kulen-air-*.js`) |

What is walked on is either a block or a painted thing: its decks have no picture of their own
(`bare`), and stand on the picture's own rows (`src/data/missions/specs/14-phnom-kulen-*.js`).
`concepts/stages/phnom-kulen-2/in-the-game.md` says how a zone goes in.
