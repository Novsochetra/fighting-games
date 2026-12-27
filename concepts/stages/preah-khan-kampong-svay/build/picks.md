# Preah Khan: the Krea paintings, and what is cut from them

216 pictures were painted with Krea from `prompts.md`, in two rounds. They are in no commit: they lie outside the repository, in the output folder of
ComfyUI (`~/ComfyUI-Shared/output/preah-khan-kampong-svay/<name>_00001_.png`, the second round in `round-2/`, its names with `-r2`). The seeds in `prompts.md`
paint them again. `scripts/pk_native.py` puts a painting on its own pixels and clears the magenta, `scripts/pk_clean.py` takes the pink off the edges;
the scripts below read what those two write.

Most of what one sees on this road is not from them: the grounds, walls, skies and buildings are cut from ChatGPT's paintings
(`chatgpt/prompts.md`, `build/rework/`), and much of what moves is PixelLab's (`pixellab/orders.md`).

## What scripts still cut from

| Krea painting                                                              | What is cut from it                                                                                                                   | Script                                  |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| `pk-boss-b`, `pk-boss-fly-b`                                               | all of Krut's sheet, body and wings (`krut-sprite.md`)                                                                                | `pk_krut.py`                            |
| `pk-road-mid`                                                              | the white tree over the spirit house and its red leaves; the cloth round it is drawn                                                  | `pk_road_grown.py`, `pk_road_sway.py`   |
| `pk-life-small`, `pk-life-birds`                                           | the squirrel, the doves, the myna                                                                                                     | `pk_road_life.py`, `pk_shared_signs.py` |
| `pk-fx-flame`                                                              | the flames of a broken fire pot                                                                                                       | `pk_fx_fire.py`                         |
| `pk-fx-water`                                                              | the crown of a stone's splash                                                                                                         | `pk_fx_splash.py`                       |
| `pk-breakables-crates-r2`, `pk-breakables-jars-r2`, `pk-dress-looters-r2b` | the first thirty cells of `sprites/lake/pk-breakables.png`; the road shows only the painted cells after them, and two heaps of shards | `pk_breakables.py`                      |

And of ChatGPT's first pictures (`chatgpt/pk-*.png`):

| Picture                                                 | What is cut from it                               | Script                                                                    |
| ------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------- |
| `pk-ground-road`, `-bed`, `-gallery`, `-wall`, `-court` | the ground tiles (`kits.md`)                      | `pk_kit_road.py`, `pk_bed_kit.py`, `pk_gallery_kit.py`, `pk_court_kit.py` |
| `pk-elephant`                                           | the elephant and his deck (`boats-art.md`)        | `pk_boats_bull.py`                                                        |
| `pk-ox-cart`                                            | both ox carts, whole and broken, and the loose ox | `pk_boats_cart.py`, `pk_boats_wreck.py`                                   |
| `pk-works`                                              | the ropes of the bridge that falls                | `pk_shared_bridge.py`                                                     |
| `pk-gallery-pieces`                                     | the glazed jars that can be broken                | `pk_wall_painted_goods.py`                                                |

## What was chosen with care, and why

- A take that shows the top of a thing was left out: this road is seen straight from the side. Doors are the exception, as in the other missions.
- Krut: `-b` of each. The takes `pk-boss-parts`, `pk-boss-swoop` and `pk-boss-fly` are not used.
- The raiders `pk-runner`, `pk-lancer` and `pk-hauler` were painted and are not used: the road's raiders wear sheets the game has (`brief.md`).
- `pk-card` and `pk-card-boss` (the elephant over the lake, and Krut) are not used: the game shows no such cards.
