"""The Prism Hunter's painted effects: `python3 orders_3.py` writes request-11.txt and on."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASK = (
    'Please paint ONE picture with your image generation tool, {size}. It comes whole from the image tool: paste together '
    'and repaint nothing by script, and change no other file on this computer.\n\n'
    'First LOOK at these two pictures:\n'
    f'{HERE}/boss/hunter-6-call.png (the boss: an alien hunter with plates like pale old stone; he calls this attack)\n'
    f'{HERE.parent}/shown/game-6-crown.png (the game: see how the stone floor is seen flat from the side, and the size of things)\n\n'
)
RULES = (
    'RULES. Flat magenta #FF00FF background. True 16-bit pixel art like the best effects of Metal Slug: one drawn pixel is a '
    'square of exactly 4 picture pixels, hard edges, big clear shapes first and small detail second, clean clusters, no blur, '
    'no soft glow, no see-through parts, no smooth gradient, no loose single pixels, no text. Seen perfectly flat, straight '
    'from the side: no ring, no circle and no oval lying on the floor. Nothing geometric, nothing mirrored, nothing evenly '
    'spaced, no star shape: every piece has its own size, lean and broken edge, as if an artist drew each by hand.\n'
    'THE CRYSTAL is the light of the boss turned to glass: thick, heavy, sharp, chipped. Lit side cream-white #fffdf0 and pale '
    'yellow #fcf7b0, body gold #fbc840 and #ec9a2c, deep inside amber #c0661f and rust #7c3a18, outline dark brown #3a1710; its '
    'shaded facets mirror the dusk sky in dull lilac #b9a6c8 and #7d6f9c. Only these colours, and for stones of the floor '
    'the greys #8f8a86 #5f5c5e #3a383c. Few big facets with clear flat steps, not many small ones. Pictures of one row are at '
    'the same scale with clear magenta between them; nothing touches the edge of the picture or its neighbour.\n\n'
)
LAND = 'landscape 1536x1024'
KEEP = (f'Look at one more picture first and keep to its glass, its colours and its way of drawing: {HERE}/boss/fx-towers.png.\n\n')
ORDERS = [
    (LAND, 'FOUR DIFFERENT CRYSTAL TOWERS side by side, fully grown, that have just broken up out of a stone floor. Each about 300 '
     'picture pixels wide at its foot and standing on the same line near the bottom of the picture. They grow UP and end in '
     'sharp points. 1: 900 high, one huge blade with two smaller ones at its foot, leaning a little to the right. 2: 760 high, '
     'a twin: two tall blades that cross low down. 3: 860 high, slim and straight with a broken-off tip and one short thick '
     'blade to its left. 4: 640 high, broad and squat, five blades fanned unevenly to the left. At the foot of each lie a few '
     'torn-up grey stones of the floor, pushed up and tilted. The lowest 40 picture pixels are ragged, as they go on into the '
     'ground.'),
    (LAND, 'TWO ROWS.\n\nROW 1, upper third, THE WARNING: the floor splits open where a crystal will come. Six pictures over time, '
     'left to right, each about 220 wide and at most 260 high, all on one line. 1: a thin crooked crack of gold light between two '
     'grey stones. 2: the crack is wider, a few crumbs jump. 3: three small crystal tips poke out, as high as a hand. 4: the tips '
     'are twice as high, the stones tilt up. 5: the same with cream-white light bursting up out of the crack in torn tongues. 6: '
     'the brightest, tips nearly white, light tongues highest.\n\nROW 2, lower two thirds, THE CRYSTAL BREAKS OUT: the burst at '
     'the foot of a crystal tower, without the tower. Five pictures over time, each about 290 wide and up to 560 high, all on '
     'one line. 1: a hot cream-white burst, a low torn crown of light. 2: grey stones and glass splinters fly up and out, light '
     'at the bottom. 3: the stones at their highest, turning, brown-grey dust curls at the foot. 4: stones fall, the dust rolls '
     'out to both sides. 5: last torn dust and a few crumbs.'),
    (LAND, 'ONE CRYSTAL TOWER BREAKS, five pictures over time, left to right, each about 290 wide, all standing on one line near the '
     'bottom. 1: the tower whole, 760 high, a big blade with two smaller ones, covered with white cracks, the cracks shining. 2: '
     'it bursts: the blade has come apart into eight or nine big sharp pieces, still nearly in the shape of the tower, '
     'cream-white light between them. 3: the pieces fly apart and turn, smaller ones among them, the foot still stands. 4: the '
     'pieces fall, only low stumps stand. 5: a few splinters on the ground and some last glints.'),
    (LAND, 'A FAN OF CRYSTAL THAT OPENS BEHIND THE BOSS\'S BACK, without the boss. Two pictures side by side, each about 720 wide and '
     '940 high, same scale and same middle point, which lies a little below the middle of each. 1, left: half open: seven '
     'crystal blades start to slide out from the middle point, short and close together, mostly up and to the sides. 2, right: '
     'wide open: eleven long crystal blades spread out uneven like the frill of a great lizard, the longest up and to the upper '
     'left and upper right, short ones to the lower sides, nothing straight down. Each blade is thick glass, widest in the '
     'middle of its length, chipped, of its own length and lean, some broken, some behind others, with dark gaps between them. '
     'In the middle, where they meet, burns a small torn cream-white heart of light. Not a star, not a flower, not a sun, not '
     'bird wings.'),
    (LAND, f'Look at one more picture first, and keep to it exactly: {HERE}/boss/fx-towers.png. Its FIRST tower, the huge blade that '
     'leans to the right, now BREAKS: same shape, same colours, same facets, same few grey stones at its foot, no roots, no '
     'mound. Five pictures over time, left to right, each about 290 wide, all standing on one line near the bottom, all at the '
     'same scale. 1: the tower whole, about 800 high, white cracks run over its facets. 2: it bursts: the blade has come apart '
     'into nine or ten big sharp pieces, still nearly in the shape of the tower, with torn cream-white light between them. 3: '
     'the pieces fly apart and turn, each a clean sharp facet of glass, smaller splinters among them; low broken stumps stand. '
     '4: the pieces fall, the lowest third is full of splinters, the stumps are smaller. 5: a few splinters lie between the '
     'stones, two or three last ones in the air.'),
    (LAND, KEEP + 'SIX LONG STRIPS of light, one above the other, each running through the WHOLE width of the picture and cut off by '
     'its left and right edge, with clear magenta between them. The light runs to the RIGHT. Its course is level, but it is alive: '
     'torn edges, sharp slivers of glass light that peel off and point to the right, swellings of different size. Strips 1, 2 and '
     '3: the great beam, about 150 high, the same beam at three moments: a broad heart of cream-white, then pale yellow, then gold '
     'with a thin torn edge of amber and dark brown; slivers of crystal ride in it. Strip 4: the beam goes out: only half as '
     'high, broken into long torn pieces with gaps. Strip 5: a thin calm thread, about 12 high, gold with a dark brown edge, a '
     'little crooked like a hair crack in glass, with small bright knots at uneven distances. Strip 6: the same thread much '
     'brighter, cream-white, about 20 high, with small splinters. No arrows, no beads, nothing evenly spaced.'),
    (LAND, KEEP + 'TWO ROWS.\n\nROW 1, upper half, THE BEAM LEAVES THE POINT OF HIS LANCE. Five pictures over time, left to right, each '
     'about 290 wide and up to 440 high. The point of the lance is at the left middle of each, the light goes to the RIGHT (do not '
     'paint the lance). 1: a small hard cream-white flash. 2: the largest: a torn burst, long uneven blades of light to the right, '
     'short ones back to the left. 3: it opens, glass splinters fly to the right. 4: a smaller torn burst as it goes on burning. 5: '
     'the same, other tongues.\n\nROW 2, lower half. Pictures 1 to 3: THE LIGHT BREAKS ON A MIRROR: a torn burst of cream-white and '
     'gold slivers to all sides, uneven, about 300 wide, three moments of the same burning. Pictures 4 and 5: THE LIGHT HITS THE '
     'STONE FLOOR: it splashes up from one line at the bottom to both sides, about 420 wide and 260 high, stones of the floor '
     'tilt and glow at the edge, splinters jump; two moments.'),
    (LAND, KEEP + 'TWO ROWS.\n\nROW 1, upper half, HE GATHERS LIGHT. Six pictures over time, left to right, each about 240 wide and '
     'high: 1: a few thin slivers of light fly in to one middle point. 2: more and longer ones, a small shard of crystal grows in the '
     'middle. 3: the shard is larger, slivers curve round it. 4: a cluster of three sharp shards, hot. 5: the cluster as large as a '
     'head, cream-white, slivers all round. 6: just before the shot: all light is pulled into one small, hard, very bright '
     'splinter.\n\nROW 2, lower half, HIS LANCE GOES INTO THE FLOOR. Five pictures over time, each about 300 wide and up to 440 '
     'high, all standing on one line: 1: a cream-white flash low over the floor. 2: small crystals and grey stones burst up to '
     'both sides, highest in the middle. 3: at their highest, dust at the foot. 4: stones and splinters fall. 5: last dust.'),
    (LAND, KEEP + 'HE LANDS FROM A GREAT LEAP. Four pictures over time, two above and two below, each about 740 wide and up to 470 high, '
     'each standing on its own level line; the point where he lands is in the middle of each (do not paint him). 1: a low wide '
     'flash of cream-white light, the stones of the floor crack upwards. 2: crystals shoot up slanting away to the left and to the '
     'right, low near the middle and higher further out like a crater, grey stones fly. 3: the crystals break, stones and '
     'splinters high in the air, dust rolls out to both sides. 4: dust and last crumbs, low and wide.'),
    (LAND, KEEP + 'A LOW WAVE OF CRYSTAL RUNS ALONG THE FLOOR TO THE RIGHT, away from him. Six pictures of the same running wave, three '
     'above and three below, each about 470 wide and 330 high, each standing on a level line. At the right front a crest of sharp '
     'crystals, leaning to the right, cream-white at its edge; behind it ever smaller broken crystals, grey stones thrown up and '
     'a low trail of brown-grey dust. In each picture other crystals stand in the crest, as they come up in front and break '
     'behind: 1 a tall one in front, 2 it breaks as two new ones come, 3 three middling ones, 4 a tall one behind and a small one '
     'in front, 5 a broad one, 6 two thin ones.'),
    (LAND, KEEP + 'TWO ROWS.\n\nROW 1, upper half, A MIRROR BREAKS. Six pictures over time, left to right, each about 240 wide and up to '
     '400 high. The mirror is a tall six-sided plate of pale old stone and glass, as the three that float beside the boss. 1: the '
     'plate, cracked, light in the cracks. 2: it bursts in cream-white light. 3: five or six big sharp pieces of plate and glass fly '
     'apart. 4: they turn and fall, smaller splinters. 5: few splinters. 6: last glints.\n\nROW 2, lower half, A SIGN ROUND A MIRROR '
     'THAT CAN BE STRUCK, without the mirror: four pictures of the same, each about 330 wide and 400 high with an EMPTY middle of 180 '
     'by 260: thin sharp slivers of pale light stand round the empty middle, pointing in to it, of different length; in 1 they '
     'are far out and dim, in 2 nearer, in 3 near and cream-white, in 4 they break off.'),
    (LAND, KEEP + f'Look at one more picture first: {HERE}/boss/fx-fan.png. Its right half is a fan of crystal behind his back. NOW IT BREAKS '
     'APART, two pictures side by side, same scale, same middle point a little below the middle of each. 1, left: every blade is '
     'cracked through and has jumped a little outward in two or three pieces, cream-white light between the pieces. 2, right: the '
     'pieces have flown far out to all sides and turn, small splinters between them, the middle is empty.'),
    (LAND, KEEP + 'LIGHT LEAKS OUT OF HIS OPEN CHEST and goes up, without him. Four pictures of one endless burning, side by side, each '
     'about 360 wide and 900 high. From a torn bright place low in the middle, uneven tongues and thin slivers of glass light go up '
     'to both sides and straight up, broad and cream-white at the bottom, gold, then amber and thin at the top, where they break '
     'into small splinters. In each picture the tongues have another shape, as in a fire. Much clear magenta between the tongues, '
     'so that one still sees what stands before it.'),
    (LAND, KEEP + 'HIS LANCE GOES THROUGH THE AIR TO THE RIGHT, without the lance. Four pictures over time, one above the other, each about '
     '1400 wide and up to 220 high. The point of the lance is near the right end. 1: a hard cream-white spear of light, thin at '
     'the left end, widest near the point, with a torn burst at the point. 2: the largest: torn slivers of glass light along it, the '
     'burst at the point opens. 3: it breaks up from the left, long pieces. 4: only some long thin slivers.'),
]

if __name__ == '__main__':
    for i, (size, words) in enumerate(ORDERS):
        (HERE / f'request-{11 + i}.txt').write_text(ASK.format(size=size) + RULES + words + '\n')
