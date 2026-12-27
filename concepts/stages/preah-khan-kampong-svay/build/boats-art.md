# Boat art: measured shapes and sizes

Elephant and carts are cut from the ChatGPT pictures `chatgpt/pk-elephant.png` and `pk-ox-cart.png` by `scripts/pk_boats.py` and its
helpers `pk_boats_*.py`, which print their numbers again. Raft and posts are cut from the painted sheet of the moat
(section 4). Look at `sheets/boats-*.gif` and `sheets/boats-*.png`.

- "px" = a pixel of the sheet, "w" = a world px. Elephant and cart are at **density 2**; raft and posts at density 1.
- Sheets are strips of **one row**, frames of one size, no half-clear pixel. All of them face right, light from the right.
- Every place is in the frame's own px. `deckLeft`, `topY`: where the deck's left end meets the walk line; negative means outside the
  frame. Both are even at density 2, so nothing lies on half a world px.

## 1. The numbers

They live in `src/data/preah-khan-boats.js`, whose head explains each field; `test/unit/data/preah-khan-boats.test.js` holds the sheets
to them (frames, whole world px, soles on the bed, planted feet that do not slide). A sheet drawn anew at another size: copy what the
script prints into that file.

## 2. The elephant

Three pictures over each other, back to front: body, head, deck, and the jet of water behind the deck. So the trunk goes up while he walks.

| File                 | Frame     | Frames | Order                                                                                                                                                                                                                                                                                           |
| -------------------- | --------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `elephant.png`       | 196 x 118 | 28     | 0-19 one walk cycle, by the way gone; 20-27 standing, only the tail swings, by the clock (11 ticks each)                                                                                                                                                                                        |
| `elephant-head.png`  | 136 x 120 | 38     | 0-19 slow nod, trunk swings once, ear flaps once (frames 4-9): with the walk, or by the clock standing (9 ticks); 20-27 the trunk goes up (4 ticks each), hold 27, then back down the same way; 28-31 down to the water, 32-37 from there to his mouth (6 ticks each; `pk_boats_bull_drink.py`) |
| `elephant-deck.png`  | 212 x 57  | 8      | still but for the brass bell on its post                                                                                                                                                                                                                                                        |
| `elephant-spray.png` | 128 x 184 | 18     | once, 5 ticks each: a jet painted by PixelLab for as long as the trunk is held up (0-7); it lets go (8), comes down (9-10), is torn into rags (11) and drops (12), the splash stands alone from 13, and the pool is flat again at 17                                                            |

- **Stride: 40 w a full cycle, 2 w a frame.** A foot on the ground goes back exactly 4 px a frame (measured on every frame), so it
  holds the ground. At 0.6 w a tick a cycle lasts 67 ticks: slow and heavy. In the pool at 0.4, 100 ticks.
- Walk line to soles: **132 px = 66 w**. The sole row is the last row of `elephant.png` (117). Deck +72 puts his soles at +6.
- Gait: hind near 0, fore near 5, hind far 10, fore far 15; each foot is 14 frames down and 6 in the air. The body sinks 1 px twice a
  cycle, **the deck never does**: it is drawn over the cradle and hides it.
- Anchors, world px from the deck's left end and the walk line (down is positive): eye `[94, 22]`; end of the lifted trunk
  (head frame 27) `[121, 8]`; hanging trunk's end about `[97, 58]`; bell of the deck `[19, -11]`; his own bell `[80, 46]`.
- Jet (`pk_pixellab_spray.py`, painted by PixelLab, `pixellab/spray`): nozzle at `[5, 68]` of its frame, the pool on row 176. It comes down 44 w ahead
  of the trunk's end. Once the trunk has let go no water goes up again, and its splash only grows until most of it is down (`elephant-jet-climbs-back.test.js`).
- 40 colours for the three together.

**The deck** is 208 px of plank in four lengths, whole ends, 12 px thick, on a dark frame 5 px deep (8.5 w in all). Rail along the back from 18 to 91 w, 7 w high; the bell's post at 11 w, 18 w high. No rail at either end: raiders step on there.
It casts its shadow on the cradle, his back and the crown of his head (painted into the bull's sheets).

## 3. The ox-cart

- `ox-cart.png`: 24 frames of 230 x 158. 0-15 one trot cycle = **48 w**, 3 w a frame; 16-23 the ox stands, nods and swings his tail (9 ticks
  each). Hoofs on the ground go back exactly 6 px a frame (measured). He sinks 2 px as each pair of feet takes him, the pole hinging at
  the cart, his head a frame late. The wheel (30 px round its middle) turns 11.25 degrees a frame; twelve spokes and six rim joints come
  round exactly at the end of the trot.
- Deck: **row 14, 152 px = 76 w wide**, its left end at column 12; 144 px = **72 w** over the wheel's foot (last row). As painted it was 52 w
  high; one more storey of its own posts, braces and beam makes it tall. Its deck 6 w over the bull's puts its wheels on his ground line.
- The team reaches 33 w past the deck's right end. Low rail at the deck's left third, at the back.
- `ox-cart-wreck.png`: 7 frames of 230 x 172, the deck's place at `[12, 28]`, 5 ticks each, once; the last one stays. The nose drops, both floors slide
  off ahead, the tail falls back. Frame 0 has its wheel 1 w from where the cart's stood, so nothing jumps; it comes to rest 9 w further on. The same way
  round from either side: the bull's push from behind sends it over forward.
- A cart in chase is drawn before the elephant, its ox whole at his heels; behind him his rump hid the ox's face. Once it goes over it lies in the far lane again, and the freed ox passes the elephant on his far side, 4 w higher (`farSideFirst` in `render/scene/boat-pictures.js`).
- `ox-free.png`: 16 frames of 120 x 80, the ox alone with his yoke and a snapped end of the pole. He starts on the step he had before the cart, 2.4 w a tick,
  and is clear of the timber before it lands.
- `ox-cart-wreck-over.png`: a second way to lie (`pk_boats_wreck_off.py`): the near wheel comes off and leans against the tail, the box drops on its belly, the jars roll out and one breaks; the two take turns.
- `ox-cart-sacks.png`, its two wrecks and `ox-free-brown.png`: the same frames with sacks and baskets and a brown ox (`pk_boats_load.py`, `pk_boats_wares.py`, `pk_boats_brown.py`).
- 32 colours each, the wreck and the free ox on one palette.

## 4. The rope raft and its posts (`assets/sprites/lake/`), density 1

The raft is cut from `chatgpt/rework/moat-parts.png` (`scripts/pk_moat_painted_raft.py`), the posts from `moat-landing-parts-own.png`
(`pk_moat_painted_posts.py`). Their frames are as large as those of the raft before, so the numbers of the game held.

- `rope-raft-swing.png`: 8 frames of 116 x 45, only the bell swings. Walk row 29, deck 96 from column 10; the bundles stand out 9 more on each side;
  keel row 44 (15 under the deck).
- Rope guides: left post `[16, 15]`, right post `[99, 10]`; `ropeAt` holds both.
- `pk-ferry-post-near.png` 33 x 55, foot on the last row, rope leaves at `[28, 18]` (a loose end hangs at its left).
- `pk-ferry-post-far.png` six frames of 36 x 73, foot on the last row, the rope ends under the spool at `[20, 32]`: the spool and its crank go round once in the six.
