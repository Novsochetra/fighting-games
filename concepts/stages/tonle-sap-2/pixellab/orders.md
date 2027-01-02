# PixelLab: the Pressure King's warnings

The user's rule: an effect lies flat from the side like the game. A ring seen from above was thrown away.

So the floor was not painted new. Cuts of the game's own screen, without him and the hero, were sent to `edit_image` with
"keep every stone, its shape and its place exactly as it is, perfectly flat from the side". Each painting lies on the
game's pixels, and `../scripts/ts_king_heat.py` keeps only what the heat changed.

| picture in `boss-signs/`           | tool and seed                                        | words, in short                                                                      |
| ---------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `dock-cold`, `ledge-*-cold`        | the game's own screen                                |                                                                                      |
| `dock-cracked`                     | `edit_image`, 11, then 31 for the blocks at the ends | the beam has split and is red hot from inside; jagged cracks, short drips            |
| `dock-warm`                        | `edit_image` on the cracked one, 32                  | between the cracks the stone has turned to dull dark ember red                       |
| `dock-hot`                         | `edit_image`, 12                                     | the stone glows like iron in a forge, orange along its upper edge                    |
| `ledge-*-cracked`, `-hot`, `-warm` | `edit_image`, both ledges in one call, 41, 42, 43    | the same, for the ledge with moss on it                                              |
| `streak-*`                         | `create_image_pro_from_style`, 22                    | one hot streak flying level, a pointed head, a torn tail                             |
| `burst-*`                          | `create_image_pro_from_style`, 21                    | a burst out of a split floor: looks like a camp fire, only its small stones are used |
