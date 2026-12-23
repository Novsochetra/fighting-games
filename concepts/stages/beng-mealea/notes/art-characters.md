# Beng Mealea art review: the three new raiders and the Ap

Reviewed 2026-12-22. Paintings in `$P = ~/ComfyUI-Shared/output/beng-mealea/`.
**No asset of this group has a round-2 take** (`~/ComfyUI-Shared/output/round-2/beng-mealea/` holds
none of `bm-vaulter|sawyer|thornman|boss*|card-boss`), so every pick is the round-1 file
`$P/<name>_00001_.png`. Each was opened at full size, zoomed, keyed and scaled to game size, and
set beside the game's own raiders (`cutter`, `scavenger`, `bulwark`, `assassin`, `vineman`).

Units as in `prompts.md` "Sizes": **s** = sprite pixel (half a world pixel). Coordinates `(x, y)`
are source pixels of the painting unless marked s.

Tools:

- `purekey.py`, `match.py`: **not in this worktree**. They are untracked files of the main
  checkout: `~/Documents/workspace/personal/fighting-games/concepts/stages/phnom-kulen/scripts/`
  (copy them in or call them by that path).
- `tools/painting_layers.py key <in> <out> <scale>` (in the worktree). Caution for the boss: its
  `warm_spill` turns leftover magenta at edges **warm red-orange**; on the Ap that leaves red specks
  at the hair's edge (seen in the trial at the right of her chin and at the lash's hair tips). The
  Ap must have "no red anywhere": key her with `purekey.py` + a plain alpha threshold, or recolour
  every warm pixel of her sheet into her hair ramp afterwards.
- Trial script and previews (scratch, may vanish):
  `/private/tmp/claude-501/s/435537941025/scratchpad/understand/cm/clean_chars.py`,
  `.../understand/cm/cmp-mint.png` (raiders before and after the mint clean, game size x4),
  `.../understand/cm/cmp-lift.png` (boss before and after lifting the black),
  `.../understand/cmp-raiders-x4.png` (old raiders beside the new, game size),
  `.../understand/cmp-boss-x3.png` (all Ap takes keyed at matched head size).

## Summary table

| asset                            | takes looked at           | pick                                                         | why                                                                                                                                                                                                                                                                                                                                                                              | problems in the pick                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | how to cut/key                                                                                                                                                                                                                                                                                                                                                                                             | needs new art?                                                                                                                                     |
| -------------------------------- | ------------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bm-vaulter` (Pole Vaulter)      | r1 only                   | `bm-vaulter_00001_`                                          | Right man: lean, red check krama headband, sleeveless indigo jacket, tan wrap trousers tied at the knee, forearm and shin wraps, rope coil over the shoulder, bare feet, plain bamboo pole, faces right. At game size he sits beside the old raiders in the same detail and outline. Crouched both-hands-on-the-upright-pole stance = his idle and the first frame of his vault. | 1) **Bright mint rim (hero emerald)** down every right-hand edge: the pole's right side x 735-748 its whole length, the hands x 700-730 y 380-600, the jacket's right edge, trousers and shins x 590-660 y 600-980; colours (80,208,144)-(96,208,160) against the hero's (24,246,147)/(36,217,98). 2) **Pole too short**: 967 px tall (y 18-985) = 71 s at his scale, the plan wants twice his height, ~112-116 s. 3) The "billhook" at his belt (x 240-400, y 575-690) is a grey hatchet/hammer head; acceptable, or repaint as a small curved blade. 4) 1232 colours after keying (fold to 32 or fewer).                                                                                                                                                                                                                                                                                                                                                   | Fill magenta, demint (below), `purekey.py`, `painting_layers.py key … 0.073` (body 56 s from hair top y 235 to soles y 1000; whole picture 75 × 75 s, figure 37 × 73 s with the pole), `match.py` 32 colours, 1 px dark outline. Feet at x ≈ 560 (rear) and 640 (front) in the painting.                                                                                                                   | **Yes, frames.** The painting is good enough as the reference (after the demint and a longer pole). Every move needs drawing: see "Raider frames". |
| `bm-sawyer` (Sawyer)             | r1 only                   | `bm-sawyer_00001_`                                           | Stocky, red check krama as headband and round the neck, sleeveless rust shirt, long leather apron, dark trousers tied at the shin, rope sandals, straw hat on his back, grey mallet and wedges at the belt, steel saw with big teeth and a wooden end handle; faces right; reads well at game size.                                                                              | 1) **Mint patch**: half the apron bib is flat mint (x 560-640, y 240-560), plus rims on the forearms (x 640-720, y 340-430) and the front trouser leg (x 540-575, y 760-930): (112,208,144). 2) The saw is **short and tilted** 20 degrees up, not "long, two-handled, level": blade x 690-990, y 300-500, wooden handle-stick back to x 480; ~31 s long at his scale against the planned 80 s. For a 128 × 80 frame a short saw is better; keep it. 3) No painting shows him **kneeling**, his whole job. 4) 1194 colours (fold).                                                                                                                                                                                                                                                                                                                                                                                                                           | Fill magenta, demint, `purekey.py`, `key … 0.06` (58 s from hair top y 40 to soles y 1000; whole 61 × 61 s, figure 54 × 58 s), `match.py` 32 colours. The saw tip ends ~37 s ahead of his feet: inside a REGULAR frame (feet x 64).                                                                                                                                                                        | **Yes, frames**, and the kneeling saw pose (new art). Good enough as the reference for body and costume.                                           |
| `bm-thornman` (Thorn Bearer)     | r1 only                   | `bm-thornman_00001_`                                         | Huge braced raider behind a solid hurdle (no see-through lattice, the prompt's risk avoided), padded tan hood and vest, padded white sleeves, red check krama skirt-sash, dark trousers, sandals, club at the belt; faces right; reads well at game size.                                                                                                                        | 1) **No thorns**: the "hurdle" is a sheaf of straight bamboo/reed stalks with frayed straw-like tops (y 25-150) and only 4-5 twig spikes on the right (x 900-930 at y 210, 430, 720); it reads as a bundle of reeds or a broom, not thorns. `bm-thorn-fence` has no thorns either, so at least the two match. 2) **Mint**: the right third of the hurdle is mint canes (x 800-900, y 60-1000) and the hood's right edge (x 545-600, y 120-300): (64,176,128), the largest mint area of the three. 3) **Purple drop shadow** under the feet ("no shadow" was asked): (55,26,60) at y 965-995, x 150-850; it **survives the key** as a 2-row band (33,16,38) at rows 66-67 of the 0.068 sprite. 4) Lavender flecks at the hurdle's top right (x 855-895, y 55-60, ~(98,82,120)). 5) The hurdle is taller than he is (top y 25 against his hood top y 85), not shoulder-high; fine for a shield, trim if it hides his face in the walk. 6) 2599 colours (fold). | Paint the shadow band to magenta, recolour the lavender to cane olive, demint, `purekey.py`, `key … 0.068` (62 s hood top to soles; whole 70 × 70 s, figure 59 × 66 s), `match.py` 32 colours. Cut the hurdle as its own piece too (x 600-935, y 20-1000 → ~23 × 67 s) for his frames and for the fence he leaves.                                                                                         | **Yes, frames**; thorns added by hand on the hurdle (or re-roll, prompt below). The body is good enough as the reference.                          |
| `bm-boss` (the Ap, idle)         | `bm-boss` and `bm-boss-b` | **`bm-boss_00001_` (seed 23150)**                            | THE one design (see "The Ap: one design"). Calm, eerie, best drawn; the finest pixel grid (~8 px), so at head 44 s each painted pixel is under 1 s and nothing goes blocky; three-quarter face turned right, long straight hair, as the lash, the swoop and the card also give her.                                                                                              | 1) **A neck**: pale jade skin below the chin on the left, x 495-575, y 585-670 (keyed: about s 46-53, 54-62). 2) **Black**: the hair's deepest shade is near-black navy (0,0,24)-(0,24,48); 21% of her pixels have no channel over 40; a black mass under the chin x 500-720, y 600-770. 3) Hair is **slate-navy** (24,48,72), not blue-green. 4) The hair **does not close under the chin into one tail**: below y 740 it splits into 6-7 thin strands with magenta gaps (gaps at x 495-528, 599-608, 655-672 on row 740) and ends at y 919: 72 s below the crown, the plan wants the tail to reach frame row 120 (~58 s more). 5) Thin 1-px strand tips at the left (x 144-330, y 680-830) break into dots at 0.093.                                                                                                                                                                                                                                       | Paint the neck as hair, join the strands under the chin, `purekey.py`, `key` (no warm spill) at **0.093** (crown y 144 to chin y ~625 = 44 s; picture 95 × 95 s, figure 55 × 72 s), lift the black (below), fold to ≤ 48 colours, 1 px dark teal outline. In the 256 × 160 frame put the face centre (keyed ~(56, 46)) at (128, 50): offset (+72, +4); crown lands on row 17, chin on 62, hair ends on 89. | **Yes**: the hanging tail, the face states and all frames (see below). The head itself is the reference.                                           |
| `bm-boss-b`                      | (with `bm-boss`)          | not picked                                                   | —                                                                                                                                                                                                                                                                                                                                                                                | Coarse 16 px grid; a long pale **neck wedge** down to y 730 (x 470-560); 29% near-black (16% under 28: true black); face half hidden by the fringe, eyes plain slits; more masklike. Its hair has the greener highlights (24,72,72), (96,168,168): borrow those as the target ramp for `bm-boss`'s hair.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | —                                                                                                                                                                                                                                                                                                                                                                                                          | no                                                                                                                                                 |
| `bm-boss-lash`                   | r1 only                   | `bm-boss-lash_00001_` (as the lash strike frame and pose)    | Same design as `bm-boss`: pale profile, closed lips, eye open (alert), long straight hair, the left curtain hanging and the rest whipped out level to the right. No neck under the jaw.                                                                                                                                                                                          | 1) **45% of her pixels near-black** (0,0,24) and (0,48,48): the whipped hair is a black slab (x 560-1270, y 160-540). 2) Pale highlight streaks in the whipped hair (rows ~170, 215, 260, x 900-1250) read as **motion lines**: tone them to the hair's highlight teal. 3) Coarser grid (~16 px in the streaks). 4) Matched to the idle head the lash is only ~125 s wide, the plan's lash is ~230 s: the reach comes from the crescent of `bm-fx-ap-moves`, or stretch the hair in code.                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | `purekey.py`, `key` at **0.107** so the head matches idle (crown y 60 to chin y 470 = 44 s; picture 146 × 82 s, figure 124 × 71 s), lift the black, fold into the idle's palette.                                                                                                                                                                                                                          | no new painting; frames are built from it                                                                                                          |
| `bm-boss-swoop`                  | r1 only                   | keep as **pose reference only**                              | Same design (profile, long hair streaming back in one tail, nothing below the chin, no neck).                                                                                                                                                                                                                                                                                    | **Tiny**: the whole figure is 365 × 160 px (x 491-856, y 306-466), about 45 × 20 painted pixels; at head 44 s it would be scaled up 3 ×, blocky. 27% near-black.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | not cut                                                                                                                                                                                                                                                                                                                                                                                                    | **Yes**: the swoop drawn at the idle's density (ChatGPT, below).                                                                                   |
| `bm-boss-parts`                  | r1 only                   | keep **only the bead** (and the lock silhouettes as a guide) | The bead is right: a small round warm gold bead with a dark outline, x 1127-1207, y 527-607 → **8 s at 0.1**.                                                                                                                                                                                                                                                                    | **A different character**: four front faces with a short round bob, chibi, 1 px black outline, the hair cut at the chin; they cannot turn into the three-quarter idle or the profile lash. The **caught-in-thorns face fails**: the "canes" are folded dark hair like a turban, no thorn shows, and the eyes are the same calm closed lines, not shut tight. 52% near-black (24% true black). Locks (x 135-248 / 448-575 / 767-903, y 399-735) are smooth dark teal tapers; useful shapes, wrong density (at 16 × 80 s each painted pixel would be ~3 s). Keying at 0.17 leaves a dark red pixel on top of each face (warm spill).                                                                                                                                                                                                                                                                                                                           | bead: crop x 1120-1215, y 520-615, `purekey.py`, scale 0.1, keep its 6-8 colours.                                                                                                                                                                                                                                                                                                                          | faces: **yes** (hand edits of the idle head, below)                                                                                                |
| `bm-card-boss` (summary picture) | r1 only                   | `bm-card-boss_00001_` (optional, with edits)                 | Eerie and clean, no gore; thorn bamboo thickets with small thorns, fireflies, tumbled block heaps, giant trees, blue-hour sky; her hair closes under her chin into one tail, the silhouette the plan asks for.                                                                                                                                                                   | **Too dark**: mean luminance 0.19, 44% of pixels under 0.12 (rocks lower left and right x 0-300 and 1000-1368, y 520-768, the forest behind her). A flat **white wedge** cut by the left edge (x 0-175, y 95-200, a moon too big). No ribbon of light, no pale light on the stones. Her hair frames the face like a **hood and falls like a robe**: she reads as a hooded figure. Her face is **front-on**: it does not match the three-quarter sprite. Hair green (32-48,112-128,80-96) is sea-green, not emerald: fine. Same findings in `notes/art-backdrops.md`.                                                                                                                                                                                                                                                                                                                                                                                         | crop `(180, 50, 1368, 718)` (drops the wedge, keeps 16:9), gamma ~0.7, then `plate <src> summary.png 0 668 384 64`.                                                                                                                                                                                                                                                                                        | optional: redo with ChatGPT from the cleaned sprite so the card matches her (prompt below)                                                         |

## The Ap: one design

The paintings disagree: `bm-boss`, `bm-boss-b`, `bm-boss-lash`, `bm-boss-swoop` and the card give
her a long, straight, loose curtain of hair and a face turned right (three-quarter or profile);
`bm-boss-parts` gives her a front face with a round chin-length bob.

**Pick: the three-quarter head of `bm-boss_00001_` (seed 23150), long straight hair, the tail
added under the chin.** Why:

1. Four of the five paintings of her (and the card) already have long loose hair; only `parts` has
   the bob. The plan says "very long blue-green hair"; a bob is not that.
2. Her moves are side-on: the swoop is a profile diving right, the lash a profile whipping right.
   A three-quarter head turns into those in two frames; a front-on face cannot. `prompts.md` also
   says the boss stays "a little turned on purpose".
3. `bm-boss` is the best drawn and the calmest: heavy-lidded, half-closed eyes, closed lips, no
   teeth, no red, no jewellery, no crown. It reads "ghost of a woman", not "monster", and not cute
   (`parts` reads chibi).
4. Its grid (~8 px) keyed at 0.093 gives head 44 s with under 1 s a painted pixel: no blocky
   pixels. `boss-b` is twice as coarse and has the longer neck.
5. `bm-boss-lash` is the same woman in profile and can be folded into her palette directly.

What must change on `bm-boss` to meet the plan ("a calm pale jade-white face with half-closed
eyes, very long blue-green hair that closes under her chin into one hanging tail, and nothing below
it; no crown, no jewellery, no body, no neck, no red"):

- **Neck out**: paint x 495-575, y 585-670 as hair (her darkest hair shade), so no skin shows
  below the chin.
- **Tail in**: close the two sides of the hair under the chin (x 500-700, y 640-760) and hang one
  tapering tail from there to frame row ~120 (about 16 s wide at the chin, 2-3 s at the tip,
  58 s long). Draw it by hand in her own ramp, using the silhouettes of the `parts` locks (the
  straight one for idle, the wave for drift, the curl for the end of a swoop) as guides; or cut it
  as three locks hung from one point and swayed in code, as `prompts.md` "Left to code" plans. The
  thin left strand ends can stay as they are, a little lifted ("ends lifting to the left").
- **Black out, blue-green in**: her darkest hair shades (max channel < 40, the (0,0,24),
  (0,24,48), (24,48,72) family) move toward deep blue-green; keep a 1 px darker outline only. The
  trial in `cm/cmp-lift.png` lifts too far (it flattens her silhouette): lift less and re-outline.
  Target ramp, from shade to light, hue ~185-195 degrees, never emerald:
  `#0b1c24` (outline only), `#14323c`, `#1d4650`, `#2b5e66`, `#41807f`, `#6aa6a0` (paler strands),
  face `#d8f0f0` / `#bcdcda` / `#90c0c0` (keep the painting's own face colours).
- **No warm spill**: see "Tools" above.

Sketch of the lift (numpy, on the RGB painting before keying; `mag` is the magenta mask):

```python
v = a.max(-1)
dark = (v < 70) & ~mag
t = (v[dark] / 70.0)[:, None]
lo, hi = np.array([20, 50, 60.0]), np.array([43, 94, 102.0])  # #14323c .. #2b5e66
a[dark] = (lo + (hi - lo) * t).astype(np.uint8)
# then key, scale, fold to <= 48 colours, and lay a 1 px #0b1c24 outline round the opaque shape
```

**What she needs** (her sheet: `BIG_BOSS` 256 × 160 s, feet (128, 156), face centre (128, 50);
the rows the engine needs are `idle 4, walk 8, attack 9, hurt 4, ko 9, slam 9, charge 8`, then
one row per move of her own; ids as in `notes/code-enemies-boss.md` §5):

| Row (frames)           | What each frame shows                                                                                                                                                                                        | Made from                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------- |
| `idle` 4               | the calm face (half-closed eyes); the head bobs 0, 1, 2, 1 s (or bob in code); the tail tip sways ±2 s, the left strand ends lift ±1 s                                                                       | the cleaned `bm-boss` + tail                                                                 |
| `walk` 8               | drifting: as idle, the head tipped 5-8 degrees forward, the tail trailing back 10-20 degrees, a ripple down it                                                                                               | the idle head, tail bent on bones                                                            |
| `charge` 8             | **the swoop**: head 30-45 degrees nose-down, eyes wide, all the hair stretched straight back to the left in one tail 2-3 heads long, a wave running back along it frame to frame                             | ChatGPT pose (from `bm-boss` + `bm-boss-swoop` as references), shrunk to head 44 s           |
| `attack` 9 (strike 4)  | a close head-toss: 0 stance, 1-2 head turns back, hair gathers, 3-4 tosses forward, hair flicks low ahead, 5-8 settles                                                                                       | idle head turned + hair bent                                                                 |
| `slam` 9 (strike 5)    | **the hair lash**: 0 stance, 1-2 eyes open, hair lifts and spreads (the warning), 3-4 head turns to profile, 5-6 hair whipped out level ahead (= `bm-boss-lash`), 7-8 hair falls, head back to three-quarter | `bm-boss-lash` at 0.107 + the idle head                                                      |
| `hurt` 4               | 0 flinch, head tips back 10 degrees, eyes squeezed, 1 hold, 2-3 hair settles                                                                                                                                 | idle head + the stunned eyes                                                                 |
| `ko` 9                 | 0 stance, 1-2 eyes shut, head tips back, 3-4 face goes unlit, 5-6 head small and faint, 7-8 only the **warm bead** (8 s, gold)                                                                               | face states + the `parts` bead; the shrink can be code                                       |
| `apWisps` 8 (strike 3) | 0 calm, 1-2 the **alert face** (eyes snap wide, pale aqua irises), 3-4 the **wisps face** (the same, lips parted to a small dark oval, no teeth), 5-7 back to calm                                           | hand-edited eyes and mouth on the idle head                                                  |
| `lightsOut` 8          | 0 calm, 1-3 eyes close and the face dims to the **unlit face** (all blue-jade shade, eyes closed), 4-7 the unlit head fading (alpha in code); the kindle plays it backwards where she comes back             | the idle head tinted: face toward `#607878`/`#4a6464`, hair one step darker; no new painting |
| `apCaught` 4 (loop)    | the **stunned face**: eyes shut tight (creased lids, brows pinched), two thorny canes crossing over her hair and forehead; a shudder of ±1 s, hair ends trembling                                            | hand edit + two canes cut from `bm-thorn-fence` (state 1) with pale thorns added             |
| `falseLights` 12       | 0-3 calm to eyes closed, 4-7 a loop of the unlit head drifting, 8-11 eyes open (alert), relit                                                                                                                | face states, no new painting                                                                 |
| (stone fall)           | eyes wide, hair lifted and spread, held                                                                                                                                                                      | `slam` 1-2 held, or a `stoneLift` row of 4                                                   |
| loose parts            | the tail as 3 locks (straight, wave, curl) in her ramp if the tail sways in code; the warm bead 8 s                                                                                                          | hand drawn; `parts` bead                                                                     |

Face states in short: **calm** (as painted), **alert** (eyes wide), **wisps** (alert, lips
parted), **unlit** (tint), **stunned** (eyes shut tight + thorn canes), **hurt** (eyes squeezed);
each eye is about 5 × 2 s at head 44 s, so each state is a few dozen pixels changed on one head.

How to make her frames (cheapest first):

1. **One head, many faces, by hand**: cut the cleaned idle head once; make the face states as
   small hand edits (PixelLab `pixelart_workbench`, free, or the Pixel Studio MCP). The unlit face
   is a tint in code.
2. **A puppet for the hair** (as Sambor Prei Kuk did its lions: cut into parts, bent on bones,
   `concepts/stages/sambor-prei-kuk/scripts/sp_lions*.py` in the read-only sibling
   `dreamy-khayyam-9f7b41`): the left curtain, the right curtain and the tail as parts swung a few
   degrees, the head tilted. That gives `idle`, `walk`, `attack`, `hurt`, `ko`, `lightsOut`,
   `apCaught`, `falseLights` with no new painting.
3. **ChatGPT for the two big poses** (as Phnom Da's Yeak and the Scorpion Queen were done): one
   picture of 6 poses from the cleaned idle as the reference: swoop (two), lash wind-up (hair
   lifted and spread), lash strike, hurt, stunned. Shrink each so the head is 44 s, fold into her
   palette, 1 px outline. Check every pose for a neck, a body, shoulders or red: throw it out if
   any shows.
4. PixelLab `animate_image_pixminimax` on the idle frame could give the idle sway; it tends to grow
   a neck or shoulders on a floating head, so check every frame. Not for the swoop or the lash.

Sheet rules to meet (`assets/sprites/enemies/README.md`): fewer than 100 colours on the sheet, fewer
than 0.3 of its pixels alone (`boss-art-pixel-art.test.js`), nothing cut at a frame's edge
(`boss-frames-cut-off.test.js`), every frame of a strip on the same anchor.

## Raider frames

Engine strips (`src/data/enemies/enemy-sprites.js`, README): `idle 4` (breathing loop), `walk 8`,
`attack 9` (0 the stance, wind-up to the strike frame, hold, recover), `hurt 4` (recoil and
recover), `ko 9` (0 stands, 1-4 fly backward, 5-8 land and lie still), plus own strips. REGULAR
frame 128 × 80 s, feet (64, 76). Sprites folded to 32 colours or fewer (Phnom Da used 16).

Three ways the sibling missions made new raiders (all in read-only sibling worktrees, uncommitted):

- **ChatGPT poses** (Phnom Da, `vigilant-bardeen-a18cf5/concepts/stages/phnom-da/`): the Krea
  painting (`chatgpt/ref-poler.png`, the same kind of picture as ours) given to ChatGPT, which
  painted **two pictures of six poses each** on magenta: `walk` = step1, step2, step3, step4,
  stance, hit; `fight` = drawn, strike, after, high, thrown, lying (`chatgpt/poler-walk.png`,
  `chatgpt/poler-fight.png`). `scripts/pd_raiders.py` (+ `pd_raider_cut.py`, `pd_raider_frames.py`,
  `pd_raider_inks.py`, `pd_raider_tables.py`, `pd_raider_tidy.py`) shrinks each pose, inks it in 16
  colours, outlines it and lays the strips out, moving by whole pixels between poses.
- **Drawn over an old raider's frames** (Preah Khan, `preah-khan-kampong-svay-ac5eb2/concepts/stages/preah-khan-kampong-svay/scripts/pk_people*.py`):
  every strip, cell and strike frame stays the stand-in's; the Stone Hauler is the **Bulwark**
  with the plate turned to skin, leather and cloth and the shield replaced by a roped stone block
  (`pk_people_hauler.py`). Contact sheets in `../sheets/people-*.png`.
- **Cut-out parts over another raider's legs** (Sambor Prei Kuk, `sp_raiders.py`).
- (Older: Phnom Kulen's raiders, each strip a PixMiniMax animation of the stance; README "Phnom
  Kulen's raiders".)

### Pole Vaulter (`vaulter`, stand-in `assassin`)

Reference: the painting is good enough after the demint and with the **pole lengthened to ~2 ×
his height** (tell ChatGPT, or extend it by hand before giving it). Note Phnom Da's `poler` (Pole
Raider, conical hat, straw cape) already vaults on a bamboo pole: the Vaulter must stay visibly
different (black hair, red krama headband, indigo vest, rope coil), and his moves can copy the
poler's strip layout so the same code path works (`lungeMove: 'poleVault'`, `airStrip: 'hop'`,
see `notes/code-enemies-boss.md`).

Frame: like the poler's, 176 × 128 s, feet (80, 96); taller (176 × 160, feet (80, 152)) if the
pole stands its full 116 s in the vault.

| Strip                   | Frames                                                                                                                                                                         |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `idle` 4                | the painted crouch, pole upright, butt on the ground; a 1 s breath                                                                                                             |
| `walk` 8                | a quick run, the pole carried slanting forward in both hands                                                                                                                   |
| `attack` 9 (strike 4-5) | 0 stance, 1-2 draws the pole back level at the hip, 3 lunges, 4-5 the jab at full reach (~60 s ahead), 6-8 back to the crouch                                                  |
| `hurt` 4                | 0 the pole jolts, he doubles, 1-3 recovers                                                                                                                                     |
| `ko` 9                  | 0 stance, 1-4 flies back, the pole spinning out of his hands, 5-8 lies with the pole beside him                                                                                |
| `vault` 10              | 0-1 plants the pole ahead, 2-3 springs up it, 4-5 over the top, body level over the pole, 6 lets go and drops, 7 lands crouched, 8-9 rises; "vaults away" plays it backing off |
| `hop` 2                 | up (knees tucked, pole held level), down                                                                                                                                       |

### Sawyer (`sawyer`, stand-in `scrapper` = `scavenger.png`)

Reference: good enough (after the demint); the saw may stay short. Frame: REGULAR 128 × 80, feet
(64, 76).

| Strip                 | Frames                                                                                                                                                                                                            |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `idle` 4              | the painted stance, saw held ahead; breath                                                                                                                                                                        |
| `walk` 8              | steps, saw carried at the hip, hat bouncing on his back                                                                                                                                                           |
| `attack` 9 (strike 4) | 0 stance, 1-3 the saw raised over his right shoulder, 4 hacked down and forward, 5-8 recover                                                                                                                      |
| `hurt` 4              | recoil, the saw dips                                                                                                                                                                                              |
| `ko` 9                | flies back, the saw dropped; lies                                                                                                                                                                                 |
| `saw` 8 (loop 2-5)    | **new pose, no painting**: 0-1 kneels on one knee at a post (post on his right, drawn by the span), 2-5 saws level at knee height, the blade pushed and drawn ±6 s, shoulders rocking, sawdust in code, 6-7 rises |

### Thorn Bearer (`thornman`, stand-in `shield` = `bulwark.png`)

Reference: good enough for the body; the hurdle needs thorns. Best made as Preah Khan made its
Stone Hauler: **drawn over the Bulwark's frames** (same strips, same strike frame 5, same block
from the front): plate to skin, padded tan hood and vest, white padded sleeves, red check sash,
dark trousers; the shield replaced by the hurdle cut from this painting (~23 × 67 s at 0.068),
set where the shield is in each frame. Frame: REGULAR 128 × 80, feet (64, 76).

| Strip                 | Frames                                                                                                                                                                                                   |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `idle` 4              | braced behind the hurdle (the painted pose)                                                                                                                                                              |
| `walk` 8              | plods behind the hurdle held before him                                                                                                                                                                  |
| `attack` 9 (strike 5) | 0 stance, 1-3 sets his feet and leans back, 4-5 the **shove**: the hurdle thrust ~10 s forward, 6-8 back                                                                                                 |
| `hurt` 4              | the hurdle shakes, he rocks back                                                                                                                                                                         |
| `ko` 9                | 0 stance, 1-4 flies back **without the hurdle**, 5-8 lies; the hurdle stays where he stood as a low thorn fence (the game draws it from `bm-thorn-fence`'s half or low state, or the hurdle tipped over) |

## Missing from the whole group

1. **Every animation frame** of the three raiders: one stance each, nothing else.
2. The Vaulter's **pole at full length** (~116 s) and his **vault** and **hop** poses.
3. The Sawyer **kneeling and sawing** at a post: no painting shows it.
4. **Thorns**: no picture of this group (nor `bm-thorn-fence`) has a cane with thorns; the hurdle,
   the canes over the stunned face and the court's thickets all need them.
5. The hurdle **alone** as a piece (for the fence he leaves): cut from the painting, or use
   `bm-thorn-fence`'s low state.
6. The Ap's **hanging tail** under the chin at sprite density (only the card shows it).
7. The Ap's **face states in the chosen design**: alert, wisps, unlit, stunned eyes-shut with
   thorn canes, hurt. `parts` has them only in the wrong design, and its thorn face fails.
8. The **swoop at game density** (the painting is a 45-pixel thumbnail).
9. A **summary picture that matches** the sprite (the card's Ap is front-on and hooded).

## Prompt ideas for new art

- Vaulter frames (ChatGPT, after the demint, `bm-vaulter` as reference, as Phnom Da): "the same
  raider from the picture, pixel art, side view facing right, six poses in one row on flat pure
  magenta, same size and colours in each: four running steps carrying the bamboo pole slanted
  forward, his ready crouch, recoiling from a hit" and a second picture: "drawing the pole back
  level, jabbing it far ahead, planting the pole and springing up it, level over the top of the
  pole, landing crouched, lying on his back with the pole beside him; the pole twice his height,
  plain bamboo, no green rim light, no shadow".
- Sawyer frames (ChatGPT, `bm-sawyer` as reference): the walk picture as above with the saw at his
  hip; the fight picture "raising the saw over his shoulder, hacking it down, kneeling on one knee
  sawing level at a wooden post at knee height (pushed, drawn back), thrown backward, lying".
- Thorn hurdle with thorns (local Krea or ChatGPT): "a man-high hurdle of cut bamboo canes lashed
  on a frame, every cane bristling with long pale hooked thorns pointing outward, a solid mass with
  no holes, straw-yellow and olive canes, side view, flat with no perspective, on flat magenta, no
  green rim, no shadow".
- The Ap's big poses (ChatGPT, the cleaned `bm-boss` idle as reference, `bm-boss-swoop` and
  `bm-boss-lash` as pose references): "the same floating head of a woman and her long straight
  blue-green hair, nothing below the chin, no neck, no body, pixel art, on flat pure magenta, six
  poses in one row: diving to the lower right with her head tilted nose-down and all her hair
  stretched straight back in one tail; the same dive a moment later; hair lifted and spread wide
  round her head, eyes wide; her head in profile with all her hair whipped out level ahead;
  flinching back with eyes squeezed shut; eyes shut tight with two thorny canes across her hair;
  no glow, no motion lines, no red, no shadow".
- Summary picture (optional, ChatGPT, the finished sprite as reference): the card's own prompt
  (`scripts/batch1.json` `bm-card-boss`) with "her face turned three-quarters to the right as in
  the reference, her hair falling straight and closing under her chin into one tail, mid-bright,
  no white moon at the edge, warm firefly light on the stones".

## Mint rim: the clean used for the trial

The raider prompts said "jade-green shade on his right side"; Krea made it a bright mint line
(hue 0.36-0.52, saturation > 0.4, value > 0.55) on every right-hand edge. The trial gave each such
pixel its nearest non-mint, non-magenta neighbours' median colour, 22% darker; the edges then read
as plain shade (`cm/cmp-mint.png`):

```python
mint = hue_in(0.36, 0.52) & (sat > 0.4) & (val > 0.55)
for y, x in zip(*np.nonzero(mint)):
    for r in range(1, 40):
        box, keep = a[y-r:y+r+1, x-r:x+r], ~mint[y-r:y+r+1, x-r:x+r] & ~magenta(box)
        if keep.any():
            out[y, x] = np.median(box[keep], 0) * 0.78
            break
```

Run it on the painting before keying and before giving it to ChatGPT as a reference, and tell
ChatGPT "no green rim light", or every pose comes back with the hero's colour on it.
