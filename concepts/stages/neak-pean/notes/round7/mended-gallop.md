# The Gallop, zone 1, mended for the last time

The board is `mended-gallop.jpg`: before on the left, after on the right, all from the running game.
Paths of pictures are under `apps/web/games/steel-and-dust-2/assets/`.

## The judge's 14 faults

1. His hind hoof over the gap: cured. He stops 12 px further left (`BALAHA.stop` 360); standing, kneeling, rising and as he springs off, every hoof is on the stone. The loose block no longer jumps before his forelegs as he leaves (`clears`).
2. The floating shield: cured. A board or paddle that comes to rest across the end of the thatch or the deck slides off it (`sim/gallop/gear.js`); in the lake it lies half under water, behind the hull (`render/scene/gallop/afloat.js`). One that its living owner will take up again stays whole on his deck. Nothing is drawn on it.
3. The water column before the deck: cured. The whole splash stands behind the hull; only its low foam shows in front, and only well clear of the raft.
4. Canoe and palms in one place: cured. The canoe has open water behind it; the palms come 290 px of the way later, when it is astern.
5. The plastic palms: cured with the new painting `g-palms-2`.
6. The hidden crew of the log raft: cured. It lies further toward the bow and its two men stand nearer its end (`seats`), so they crouch and leap on open water. Its bow keeps out of Balaha's room, which a test checks.
7. GET UNDER three times: cured. The trunk comes once in a ride, with its two raiders and egrets, and its twigs pass before the thatch. No other danger was put in its place: the order was no new thing.
8. The bush island before the temple: cured. It is gone from the layer.
9. The False Naga not seen: cured. It swims higher and stays in the open water under Balaha with its head and red eye clear of the hull; the lake's floor and his mirror fade while it passes, and a few bubbles rise from its jaws.
10. Thanks behind the thatch: cured. They see the raft and throw before the bow, keep still while the roof passes, and bow or wave once more when clear of it.
11. The spray apart from his hooves: cured. Three splashes start under him. The turn keeps its two front views: a pose between them needs a painting.
12. Holes in the eave: cured. The whole eave gives and springs back; no clump moves by itself.
13. Small code marks: the stage's mirror is short strokes that fade within 12 rows, and the crown without a trunk is gone. The level edge of the sky is covered by the Edge's own plate. The wash of light on the left still has faint upright bands: it belongs to the grade all missions share.
14. Carp, pole man, landmarks: cured. Carp leap in the wake only, and not while another raft is by. A raider whose leap ends beside the raft falls head over heels (`sim/gallop/tumbles.js`). The hut and the gate pass once; the bare trees in the water still come again.

## Pictures

- `sprites/lake/np-covers.png`, second frame: plastic palms; two islets cut from `g-palms-2.png` (`np_gallop_palms.py`, `np_gallop_covers.py`), a step quieter for the haze. The banyan in the first frame is the same pixel for pixel
- `sprites/boats/np-raft.png`: jars at the stern, two posts and the basket stood out more than the raiders before them; one step darker (`np_gallop_raft.py`), no pixel moved
- `backdrops/neak-pean/gallop-trees.png`: the bush islet that hid the temple is taken out
- `backdrops/neak-pean/gallop-far.png`: a stray bar of water at the end of an islet is cut off
- `backdrops/neak-pean/gallop-plate.png`, `gallop-shore.png`: the round crown without a trunk is taken out

The old ones lie in `scratchpad/unused/r7-gallop/`. No boss, raider, animal or person was touched, nor what they throw.

## The one review in Pixelize

Five points, none taken. Two asked for a dim, broken mirror under the palms: the game draws that itself, the sheet does not show it. Three asked to redraw the raft's crack, patch and pole: it is a painting the judges want kept.
