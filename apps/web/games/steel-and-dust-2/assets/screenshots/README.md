# Screenshots

Frames of the game itself, for the arcade's home page: `game.json` names one as its `screenshot`,
which the home page shows on the game's card, its library tile and its details sheet.

| File           | Size     | What it shows                                                                                           |
| -------------- | -------- | ------------------------------------------------------------------------------------------------------- |
| `phnom-da.png` | 1408×792 | Bokator in the cave of Phnom Da, by the water, a raider at each side, between the campfire and the altar |

A frame is the game's own drawing, 768×432, without its score bars (`renderFrame` draws none in the
`clear` mode). A hero is only a few dozen of those pixels tall, too small to know on a phone-sized
card, so the screenshot is a 704×396 part of the frame around the fight, doubled with
nearest-neighbour scaling so every pixel stays square. The map tour (`dev/tour/`) is the quick way to
a place: pick the mission, then the zone.
