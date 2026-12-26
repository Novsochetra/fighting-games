# The ground the hero walks on and the plants before it, polished by hand

Paths are under the game's `assets/backdrops/neak-pean/`. Before and after: `polish-ground.jpg`. The repairs are kept in
`../../touch/`.

## The ground

- `kit-np-dyke.png`, `mat-np-dyke.png`, `fill-np-dyke.png`: the bare laterite walk between the jetty and the turf bank (world 1443 to 1598) was one flat band of equal, soft blocks. Every block has its own length, worn corners and chips, dark deep joints of different width, pits, moss in the lowest ones, and tufts where the turf begins; one red-brown ramp.
- `dress/gl-bank.png`: its left end stood as a cut beside the walk. The turf now thins out over the last block, no straight end.
- `kit-np-causeway.png`: each step of a stair was the same cracked slab, cut on a lit ruler line, with a half-clear shade lying on air. Two pairs of chipped stone ends, the lower slab runs in under the upper with a joint and a shade, nothing lies on air; 260 colours became 204.
- `fill-np-causeway.png`: 1358 soft colours, white fragments, and one very long stone under the stair. 193 firm colours, a joint and a crack in the long stone, the fragments toned; the drowned part goes down in nine steps instead of a smooth ramp.
- `mat-np-causeway.png`: the same group of three streaks came back every few stones. Broken shoulders, chips and cracks, each at another place; 372 colours became 271. The bright lip that shone as two yellow lines between the stones of the raft's landing (world 3185 to 3263) has the tone of those stones.
- `fringe-np-causeway.png`: only firm colours, 36 became 24.
- `mat-np-pools.png`: a bright gold rim, ruled, 70 px long, in the emptied lion pool (world 5488 to 5558). Dull joined stones with two mossy joints.

## The plants

- `pool-front.png`: black outlines, muddled ferns, flat pads. Outlines in deep jade, a dark rib in every frond, veins in the pads.
- `dress/pl-lily-pads.png`: three blobs. Each pad has its notch or middle line and side veins.
- `dress/pl-lily-bloom.png`: the flower was a yellow square with holes. Petals with points, a warm heart, pads with a middle line.
- `dress/pl-fern.png`: a star of loose crumbs with one red pixel. Whole fronds with a rib and a pointed end.
- `dress/pl-fern-wide.png`: crumbs with orange tips. Whole fronds with ribs and leaflets, the orange gone.
- `dress/reeds-mid-{0..2}.png`: two heads had run together into a brown butterfly, a square lay in the water. Four single heads on their stems, a leaf with a point; the sway is as it was.
- `dress/pl-moss.png`, `dress/pl-moss-long.png`: smooth cushions. Ragged tufts.
- `dress/is-front-lotus-{0..3}.png`, `dress/is-front-reeds-{0..3}.png`: violet black outlines in deep jade, one palette for all poses, the green a little calmer. The straight end of the left leaves lies outside the screen.
- `dress/pl-lotus-deep.png`: only its black outline in deep jade; the plant was good.
- `cw-front.png`: black outlines in deep jade, 40 colours became 27.
- `dress/pale-lotus-{a,b}-{0..5}.png`: red black outlines in the jade of the lily pads.

## Seen and left

- `mat-np-dyke.png` still counts 177 colours: outside the bare walk it lies under the painted dyke (`dress/ed-dyke-*`) and is not seen.
- Good as they are: `edge-front.png`, `dress/np-weed-*`, `dress/cw-lotus-*`, `dress/pool-lotus-*`, `dress/ed-hide-*`, `dress/pale-lily-pads*.png`.
- `kit-`, `mat-`, `fill-np-drain.png` and the `np-isle` ones: only small corners of them show, and those sit well in the paintings over them. `np-edge-back.png` is worn by no zone; there is no kit `np-edge`.
- `pool-canopy.png` waits for the order `pools-canopy` (Priority 2). Its shade is black: `np_jade_ink.inked()` and `settled()` cure that, tried and good.

## Seams

Looked at three side by side with `tiled` in Pixelize: the tops of `np-pools` and `np-isle`, the walls of `np-pools` and `np-isle`, `np-drain-back`. The joint from the
last column to the first was laid bare and looked at for all five kits.

- Kits: no seam that shows. The wall of `np-causeway` is cut straight at its first column (world 3584); it lies under water there, on a joint. The two root tufts of `np-pools`' wall come back every 384 px; none was seen in the whole zone, shot from end to end.
- Skies and far bands: each is one long picture and never comes round. Only the Gallop's `trees`, `mid` and `near` come round, and nothing stands on their joints.
- Water strips, for the water artist: measured the joint of every `flood`, `clear`, `lake-floor`, `caustics` and `glints` strip, laid out the ten with the largest numbers or areas: no seam to be seen. The wrap of `fx/*clear-meets-*` is one step of a pixel in the line, which reads as a wave.
