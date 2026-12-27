# Preah Khan of Kampong Svay: build brief

What holds for the whole mission. Read this first, then the note of the zone you work on,
`rework/<zone>-screen.md`: it says what stands where, from which painting it is cut and in which order
the scripts run. Where they differ, the screen note wins, then this brief, then `../plan.md` (the
story).

Paths: `G` = `apps/web/games/steel-and-dust-2`, `C` = `concepts/stages/preah-khan-kampong-svay`.

## Short history

- **2026-12-21 to 23.** The plan, 216 Krea paintings in two rounds, 13 pictures from ChatGPT. Every zone
  was laid with strip kits; the elephant that walks as a boat, the raft and the flying boss were built.
- **2026-12-24.** The owner did not like scenery that scripts draw. Since then scenery comes from ChatGPT's
  paintings, and one real screen is shown to him before a zone is built from them.
- **2026-12-25.** He approved the middle of the painted wall. Three raiders drawn for this road (runner,
  lancer, stone hauler) were taken out: the raiders are the game's own.
- **2026-12-26 and 27.** The other five zones, the dust, the water and the storm were cut anew from the
  paintings in `../chatgpt/rework/`. Haze, low dust and most small dressing went: the big quiet pictures are
  better without them.
- **2026-12-27.** PixelLab painted anew most small moving things that scripts had still drawn: dust devils,
  dust, falling stone, Krut's feathers, the chest, birds (`../pixellab/orders.md`). The mission joined the
  whole list behind Neak Pean, version 1.44.0.

What was thrown away on the way is in no commit.

## 1. The bar

- Great composition, colour and light on every screen, and a scene that feels alive. Every detail counts.
- Terrain with many heights: raised platforms, drops, overhangs, gaps, tunnels, bridges; scenery in front,
  in the middle and behind. The energy of Metal Slug in designs of our own.
- One great quiet thing on a screen, not many small ones.
- Dry season: dust, rust, honey and sand, dusty teal shade, never lime green.

## 2. Rules that do not bend

- No ladders. No flags, signs, letters or numbers. No bones, no skulls, no blood. No pink or purple,
  no bright emerald (it is the hero's colour), no black areas.
- Nothing holy is hit or stood on. No animal can be hit.
- **A script never draws art.** It cuts, moves, mirrors, reduces colours, clears and packs what was painted;
  alpha is 0 or 255. What scripts still draw is listed in `rework/court-screen.md`, "Still from a script".
- No script draws on or changes an enemy, Krut, a hero, the elephant or the ox.
- Bad art gets another painting or another take, not a hand patch.
- Every picture is flat, straight from the side: no top faces, no angle. Only the two doors are in
  three-quarter view.
- One pixel size: tiles, dress, decks, layers and boats are 1 px = 1 world px. Fighters, doors and loot
  are 2 px = 1 world px. Never scale pixel art by a fraction, never average it.
- Nothing hangs from empty air; nothing is cut off by a picture's edge; no flat black holes; a hole in a
  wall shows what is behind it; stones have whole rounded borders; pieces join with no gap and no overlap.
- Colours painted on the canvas live only in `G/src/art/`. No hex anywhere else in `src/`.
- The pictures, data and recorded runs of other missions stay as they are.

## 3. Names

| What               | Name                                                                                                                                                                                                  |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| theme and backdrop | `preahKhan`; `PREAH_KHAN`; shown name `Preah Khan`                                                                                                                                                    |
| picture folder     | `G/assets/backdrops/preah-khan/`, a folder a zone: `road/`, `baray/`, `wall/`, `gallery/`, `moat/`, `court/`, and `fx/`, `rides/`; small moving things in `G/assets/sprites/fx/`                      |
| spec files         | `G/src/data/missions/specs/23-preah-khan.js` (root), `23-preah-khan-<zone>.js`, `23-preah-khan-<zone>-dress.js` and `-ground.js`, `23-preah-khan-tells.js`; `22-sambor-prei-kuk-kit.js` (its helpers) |
| backdrop files     | `G/src/data/backdrops/preah-khan.js` (root), `preah-khan-<zone>.js`, and of each zone `-scene.js` (far layers), `-air.js` (wind, dust, birds), `-lights.js`, `-pieces.js` (what can be laid)          |
| colours            | `G/src/art/painted-themes/preah-khan.js`                                                                                                                                                              |
| kits               | `pk-laterite`, `pk-road`, `pk-bed`, `pk-wall`, `pk-gallery`, `pk-court` (strip kits, `kits.md`)                                                                                                       |
| raiders            | the game's own: `runner` (sheet `vineman`), `hauler`, `shield` (sheet `bulwark`) and the ones every road has                                                                                          |
| boss               | `krut`, "Krut"                                                                                                                                                                                        |
| boats              | `elephant`, `oxCart`, `ropeRaft`                                                                                                                                                                      |
| doors              | in: `neakPeanDoorOut`; out: `preahKhanDoor`                                                                                                                                                           |
| lake props         | `lakeProps: 'preahKhan'`                                                                                                                                                                              |

It is **mission 25 of the whole list, index 24**, the last one, behind Neak Pean. Players get it as the
**fifth and last** of `RELEASED`: Phnom Da, Sambor Prei Kuk, Beng Mealea, Neak Pean, Preah Khan. The spec
files keep the number 23 in their names. Code and tests find the mission by its theme, never by number.

## 4. Zones

| Zone (const)                              | Screens | Left | Pad | Kit           | Leaves by                         |
| ----------------------------------------- | ------- | ---- | --- | ------------- | --------------------------------- |
| Laterite Road (`LATERITE_ROAD`)           | 3       | 300  | 4   | `pk-laterite` | walks onto the elephant at +72    |
| The Dry Baray (`DRY_BARAY`)               | 4       | 1752 | 8   | `pk-bed`      | walks off onto the landing at +72 |
| The Outer Wall (`OUTER_WALL`)             | 3       | 3588 | 12  | `pk-wall`     | the roof falls (`exit: fall`)     |
| The Fallen Galleries (`FALLEN_GALLERIES`) | 2.5     | 5040 | 0   | `pk-gallery`  | walks down to the quay            |
| The Lily Moat (`LILY_MOAT`)               | 1.5     | 6300 | 4   | `pk-gallery`  | walks off the raft                |
| The Garuda Court (`GARUDA_COURT`)         | boss    | 7176 | 8   | `pk-court`    | Krut, then the rest house's door  |

A screen is 384 x 216 world px. `Left` is the world x where the zone begins; the road ends at 7560. `Pad`
brings an offset onto the 16 px columns: write x as `block * 16 + pad`, through the helpers of
`22-sambor-prei-kuk-kit.js`, which both missions share. Every field of a spec that is this road's own is
explained in `fields.md`.

## 5. How it works

1. **Strip kits.** Ground is laid with Sambor Prei Kuk's strip-kit drawer (`strip: true`, `fill-`,
   `fringe-`, `mat-` pictures, `hollows`). Over it lie painted stones, one picture for a whole stretch.
2. **The elephant** is a boat whose deck stands at rise **+72**, with a walking body under it, dust instead of
   water, ox-carts for raider boats. The bed's top is drawn at about +6, the bull's cradle is 60 over his
   feet, the deck 6 thick. Both banks stand at +72. Each `lake` of a mission is its own convoy.
3. **The raft** is a second lake with no raid: a lake zone may have no wave to fight.
4. **The wind blows left**: negative strength, and its picture turned round.
5. **Krut is a boss with frames of his own**, cut from the Krea and ChatGPT pictures (`krut-sprite.md`): he
   flies, casts a shadow on the ground before he swoops, perches, throws feathers that stick in the paving,
   drops from out of sight, goes into the storm and out of it, and at the end walks to his niche and is stone.
   All he does also works on a road with no perches, no niche and no covers.

## 6. How the art is made

- **Scenery** is cut from `../chatgpt/rework/`: scenes, and sheets of single things on magenta. Each is
  1536 x 864, 384 x 216 game pixels, one game pixel = 4 x 4 picture pixels. The words that asked for them
  are `../chatgpt/rework-1-look.md` to `rework-14-mound-devil-feather.md`.
- A `-own` or `-raw` in a file's name: painted anew after a measurement, or as the painter gave it before its
  squares were made clean. The screen note says which one is read.
- **Small moving things** (dust, devils, stones, feathers, chest, birds) are PixelLab's:
  `../pixellab/<thing>/`, their orders in `../pixellab/orders.md`.
- **Krea's paintings and the first ChatGPT pictures** (`../chatgpt/pk-*.png`): `picks.md` says which are still
  cut from. The Krea pictures are not in the repository but in the ComfyUI output folder,
  `~/ComfyUI-Shared/output/preah-khan-pixel/`, `native/<name>.png` as painted and `clean/<name>.png` with the
  magenta gone (`../scripts/pk_native.py`, `pk_clean.py`). They can be painted again with the words and seeds of
  `../prompts.md`.
- `../scripts/pk_*.py` cut the pictures into the game. `pk_all.py` makes every picture anew, each script after those whose
  pictures it reads, in some ten minutes. For one zone take the order of its screen note ("Run it again"). Order matters:
  a painted picture is often written by several scripts in turn, and the sheet of what can be broken grows from one to the
  next (`pk_breakables.py`, `pk_wall_painted_goods.py`, `pk_breakables_low_wares.py`, last `pk_moat_painted_shards.py`).
- `pkPot`, `pkFlame` and `pkEmber` (`pk_fx_pot.py`, `pk_fx_fire.py`) are worn by missions 1 to 3 too: after a change look at
  those as well.
- Colours are reduced with Pixelize, `pixelize <file> --colours N [--width W] --out <dir>` (the Pixelize
  repository beside this one): 32 colours for backdrops, 16 for sprites, props and doors.
- Python with Pillow and numpy.
- The sun is ahead: light comes from the **right**, a warm rim on right edges, dusty teal shade to the left.
- The palettes are in the paintings and in `../scripts/pk_*_painted*.py`.

## 7. Look at it

`node ../scripts/shoot.mjs` photographs the real game in headless Chrome in a few seconds (its header lists
the modes). Start the dev server first and give its port with `--port`; the mission is `--mission 24`. Look
at every change at full size and at 300 %. A change you have not looked at is not done.

## 8. Checks

Node 22, then the tests that touch your files (`npx vitest run preah-khan krut`), `npx eslint <files>`,
`npx prettier --check <files>`, and at the end `npm run check`.

## 9. Decisions that came later

- The feather is a picture that lies on the paving after the boss, not a charm the hero wears.
- Both lake zones end with one empty wave near the mooring, so that no fight begins as the boat lands.
- The wall's first cover from the wind starts at -800: the bull's deck is still under the hero as that zone
  begins.
- A lone boat waits for every hero, with a ring and a bell on its deck while it waits.
- Dust devils of a zone are the field `dustDevils`; on the bed they do no harm.
- All enemy sheets of the game together may take 96 MB unpacked, what a run holds at once 26: Krut's open wings alone
  take 11.7. A road loads only its own and the next road's.
- The Garuda wall of the court is drawn at play depth, so that he can step into his niche.
- The tour's autopilot stands still in the middle of a deck that sails.
