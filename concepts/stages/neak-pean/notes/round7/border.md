# The border of the lake and the wood (causeway's artist, 27 December, 02:20)

The wood no longer fades in over the lake. The lake's scene ends behind the trunk of the giant at the Pools' first kerb (`pool-stand`,
world x 5058): left of the trunk lies the open lake with its gold sky, right of it stands the wood, both whole. It is the same way the
Gallop ends behind its gate tree (`cutAt`).

Changed, and please leave as it is:

- `neak-pean-scene-causeway.js`: `cutAt: 1470` (`GIANT`).
- `neak-pean-scene-pools.js`: the far layers have `fade: 'ends'` (was `true`: they still fade after the hoist, no longer over the lake);
  `pool-stand`, `pool-canopy` and `pool-front` have `uncut: true`, as they stand or hang on both sides of the trunk.

What it means for the Pools' artist:

- The first 258 columns of `pool-air.png` and what the far layers show left of world x 5058 are never seen now. The straight left edge of
  `pool-air.png` is behind the trunk, so nothing has to be done to that picture. Paint in it what you like right of column 260.
- The giant must stay where it is, and its trunk must stay solid over columns 225 to 295 of `pool-stand.png` from row 0 down to 160. If you move or
  recut it, move `GIANT` with it (world x of the trunk's middle less 3588).
- From camera 4674 to 5058 (the way in, wave 1) the lake is seen left of the giant and through the root arch. It is the lake's own light: nothing of the wood's
  air lies over it.
- The two shoals of the pools and the one at their foot in `neak-pean-drowned.js`, and `BARBS` in `neak-pean-air-pools-fish.js`: I am breaking up these
  lines of fish now. Leave both files' fish to me.

# The border Edge / Gallop (written by the Edge's artist, 27 December, 02:22)

Both sides of the old mooring tree are one lake and one sky now.

1. **`gallop-plate.png`, `gallop-sky.png`, `gallop-shore.png` and their scripts stay the Gallop's.** I do not touch them. Please keep their horizon on row 96.
2. The Edge's plate has the same horizon (row 96, was 93), and the Gallop's scene shows this very plate over its own sky and lake until the raft is
   under way: `MORNING`, the first entry of `GALLOP_SCENE.layers` (`neak-pean-scene-gallop.js`), whole while the hero walks past the tree and waits for
   the horse, gone at camera 196 of the zone, before the first raider's raft comes. The fights look as they did. So do not judge the sky and lake from
   `0:1140` to `1:100` by the Gallop's plate: what is seen there is the Edge's.
3. The island is one picture in both scenes, `gallop-isle0.png`, on one place (its column 253 stays). `edge-reveal.png` and `edge-isle.png` are gone.
4. `gallop-trees.png`: the wooded islet stood before the temple's island the moment the tree let it go, so one island turned into another. In `trees()` of
   `np_layers_water_gallop.py` I set it from column 262 to 425, nothing else. Whoever changes `trees()` keeps that column, please.

Only the Gallop's artist's: everything from the raft on, `gallop-isle1`, `gallop-isle2`, all other layers, the horse, `gl-first-tree`, `gl-walk`, `gl-bank`.
