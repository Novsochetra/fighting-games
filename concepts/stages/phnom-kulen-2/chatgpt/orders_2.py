"""Zones 2 to 6 and the boss: `python3 orders_2.py` writes request-4.txt to request-9.txt."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASK = (
    'Please paint {count} pictures, one after the other, with your image generation tool, each {size}. Leave them where the '
    'tool puts them: do not squeeze, paste together or repaint anything by script, and read and change nothing else on '
    'this computer. If a limit stops you, stop and say which pictures are done. '
)
LAND = 'landscape 1536x1024'
RULES = (
    'Rules: true 16-bit pixel art with hard square pixels of exactly 4 picture pixels, crisp shapes, few shades with clear '
    'steps; no blur, no gradient, no glow, no loose single pixels. Seen perfectly flat, straight from the side: no top side '
    'visible, no perspective. Light from the left; shade is umber or deep teal-brown, never black, never purple; greens '
    'are dull olive and grey moss, never bright. Old and natural, never plastic: rough old sandstone with small holes, pits, '
    'chips, cracks, broken corners, stains, moss and pale lichen, every stone a different size and shape, no smooth '
    'surface, no shine line along an edge, light in broken patches; wood is weathered grey to straw with cracks and knots. '
    'No letters, no flags, no people, no gods, no faces unless said; nothing may look like a ladder. Where a picture says '
    '"on flat magenta", everything stands free on one flat magenta #FF00FF background: no shadow on the magenta, wide gaps, '
    'nothing cut off unless said, no magenta tint on the edges. '
)


def place(name, mood):
    return (f'They are art for one place of a side-view run and gun game with the richness of Metal Slug, original design '
            f'only: {name}. {mood} {RULES}')


def ground(stone, slabs, inside):
    """block, walk, inside and underside of one zone, as the tile maker needs them"""
    return [
        (f'On flat magenta. GROUND BLOCK, two separate pieces. Material: {stone}. (a) left, 768 wide and 768 tall: one square '
         f'block of ground with a rim of stones all the way round without a break. Upper side: a row of five or six {slabs}, '
         'each a different width, all 88 thick, each with soft uneven rounded top corners and a small dip between it and the '
         'next, their upper side level within 6 pixels. Left, right and lower side: big rough natural stones 50 to 64 deep, '
         'never small bricks, some sticking out, some gone. The middle is one flat very dark umber with nothing in it. (b) '
         'right, 512 wide and 512 tall: a plain flat very dark umber square WITHOUT any rim on its outside, with a square '
         'window of 224 x 224 cut through its centre, magenta showing in it, and a ring of the same stones only round the '
         'window: natural stones 40 deep on its left, right and upper side, two of the thick slabs, 88 thick, on its lower side.'),
        (f'On flat magenta. GROUND WALK. Two long rows of slabs, one above the other, 200 of magenta between them, each from '
         f'the left edge of the picture to its right edge and cut off by both, so that its two ends meet when repeated. Each '
         f'row has 8 to 10 {slabs}, 90 to 280 wide, all about 88 thick, no two alike. The upper side is level within 6 pixels, '
         'with soft worn round corners and small dips; the lower side is a little crooked. Pits, chips, moss in the joints.'),
        (f'GROUND INSIDE, filling the whole picture edge to edge, no magenta: {inside} Big pieces and small pieces of very '
         'different size, 40 to 420 wide, rough and broken with pits and cracks, no find, no jar, no bone, no carving, nothing '
         'one would notice twice. Colour dull and brown-grey, never orange, darker than the walked-on slabs, the same '
         'strength of detail everywhere. Its left edge fits its right edge and its upper edge fits its lower edge.'),
        (f'On flat magenta. GROUND UNDERSIDE. Two long strips, one above the other, each the whole picture wide so that its '
         f'ends meet, wide magenta below each. Each about 150 tall at its solid part: the lower ends of big natural stones of '
         f'very different size ({stone}), never bricks, some far out, some gone; the lower edge very ragged, never a comb. '
         'From the first hang a few thin roots of different length; from the second nothing hangs.'),
    ]


FAR = ('filling the whole picture, no magenta: a pale, soft, flat view, low contrast, at most 16 colours, calm behind a '
       'fight. Left and right edge meet. ')
RIVER = place('THE CARVED RIVER high on a Cambodian sandstone mountain', 'Clear noon, soft blue sky, a shallow turquoise '
              'river runs in low steps over sandstone; main tones wet tan stone, turquoise water, grey-olive trees.'), [
    *ground('wet tan river sandstone in thick rounded layers', 'worn wet tan sandstone slabs',
            'the river bank cut open: water-worn tan-grey sandstone layers and round river stones in packed dark sand.'),
    'FAR SIDE, ' + FAR + 'Upper half clear soft blue noon sky with two flat cream clouds; below it far pale blue-green hills and '
    'two rows of pale airy forest with natural uneven crowns and a few tall thin trees; the lowest third is a pale hazy bank.',
    'On flat magenta. THE NATURAL STONE BRIDGE, the one big thing, 1440 wide and 900 tall: one huge natural sandstone arch '
    'over a river, its back broad and nearly level so that one can run on it, its opening 760 wide and 440 tall and quite '
    'empty, magenta showing through. Two thick uneven legs, layered, pitted and mossy, with roots, small ferns and one '
    'crooked tree on its right shoulder.',
    'On flat magenta. RIVERBED AND CARVINGS, wide gaps, all weathered and half worn away: a long low stretch of river rock '
    '900 wide and 130 tall with many round carved stone knobs in rows, some broken; a big flat river stone with a carved lotus '
    'ring, 420 wide and 150 tall; a low rock step 480 wide and 160 tall with water-worn holes; three round river boulders of '
    'different size; a fallen carved block lying on its side.',
    'On flat magenta. TREES AND WAYS, wide gaps: a big leaning river tree with a pale trunk, roots that grip a rock and airy '
    'grey-olive leaves, 760 wide and 900 tall; an old wooden foot bridge of uneven planks, level, 620 wide and 150 tall, with '
    'posts under it; a thick fallen trunk, upper side level, 560 wide and 170 tall; a bamboo raft 420 wide and 90 tall.',
    'On flat magenta. SMALL THINGS, natural bodies, no cartoon eyes, wide gaps: a kingfisher sitting; the same flying; a grey '
    'heron standing; the same with bent neck; a river turtle; a river otter standing; an otter swimming, only head and back; '
    'two dragonflies; a tuft of river reeds tall; the same low; water plants with small white flowers; a fern on a stone; a '
    'folded fishing net; a clay jar; a bamboo fish trap; one strange torn metal plate, matte dark grey with one thin pale '
    'yellow line, from no machine of this world, half in sand, 200 wide.',
    'On flat magenta. WATER, four separate pieces: a small waterfall over a rock step, 260 wide and 420 tall, white and '
    'turquoise streaks; the same waterfall a moment later; a splash of white foam at its foot, 340 wide and 90 tall; the '
    'same foam a moment later.',
]
CAVE = place('THE CAVE BEHIND THE GREAT FALLS inside a Cambodian sandstone mountain', 'A wet cave; daylight comes blue-teal '
             'through a wall of falling water; main tones slate grey-brown stone with pale teal rims, one thin amber light.'), [
    *ground('wet slate-grey cave rock', 'uneven flat-topped slate-grey rock slabs, worn by water, with pale teal upper edges',
            'solid cave rock cut open: dark slate-grey and brown layers with cracks and small hollows.'),
    'FAR SIDE, ' + FAR + 'The back of a wide cave in quiet middle-dark slate teal, with three tall wide openings of very '
    'different shape; in each opening falls a pale blue-white curtain of water with flat vertical streaks. Rock pillars '
    'between them with soft pale rims. The lowest quarter is almost plain.',
    'On flat magenta. THE GREAT CAVE PILLAR, the one big thing, 1300 wide and 960 tall: three huge stone columns grown '
    'together from floor and roof, natural, rough and wet, with broad ledges at two heights on which one can stand, and a '
    'low tunnel through its foot, 420 wide and 300 tall, quite empty, magenta showing through.',
    'On flat magenta. CAVE PIECES, wide gaps: five hanging dripstones of very different size, the largest 180 wide and 420 '
    'tall; four standing dripstones; a low flat rock table 420 wide and 170 tall; a broken rope bridge 760 wide and 200 tall, '
    'its walk nearly level; a wooden prop frame of two posts and a beam, 420 wide and 420 tall.',
    'On flat magenta. SMALL THINGS, natural bodies, no cartoon eyes, wide gaps: a bat hanging; a bat flying wings up; the same '
    'wings down; a pale cave cricket; a small frog; a white cave fish; a cluster of pale shelf mushrooms; three pale ferns; '
    'hanging roots, two lengths; a clay lamp, unlit; a pile of fallen rocks; an old crate; a coil of rope; a torn seam in the '
    'rock, 300 wide and 120 tall, with matte dark grey alien metal and one thin amber light line in it.',
    'On flat magenta. WATER, four separate pieces: a wide falling curtain of water seen from behind, 420 wide and 900 tall, '
    'pale teal with flat vertical streaks and small gaps; the same curtain a moment later; a pool edge with low foam, 460 '
    'wide and 80 tall; the same a moment later.',
]
FALLS = place('THE GREAT FALLS, a cliff beside a huge waterfall on a Cambodian mountain', 'White spray and pale blue air; main '
              'tones ochre-grey cliff, straw-coloured timber, pale water.'), [
    *ground('ochre-grey cliff sandstone in huge uneven blocks', 'worn ochre-grey sandstone ledges',
            'the cliff cut open: big ochre-grey sandstone blocks with deep cracks and dark earth between them.'),
    'FAR SIDE, portrait view wanted but the picture stays landscape, ' + FAR + 'A wide pale cliff far away in cool blue-grey '
    'with bushes on its ledges, a broad white waterfall falling down its middle third in flat streaks, pale spray below, pale '
    'blue sky above, far misty forest at its foot.',
    'On flat magenta. THE TIMBER STAGE, the one big thing, 1100 wide and 980 tall: a tall crooked scaffold of rough straw-'
    'coloured logs and rope built by raiders against a cliff, with three strong level plank floors at different heights, each '
    'shifted to another side, half-broken bracing, a torn canvas roof, hanging ropes, sacks and a hoist wheel on top. One '
    'sees through it between the floors. No ladder, no stairs.',
    'On flat magenta. CLIFF PIECES, wide gaps: a rock ledge sticking out to the right, 620 wide and 260 tall, level top; the '
    'same kind sticking out to the left, 480 wide and 220 tall; a crooked tree growing sideways from a rock, 520 wide and 420 '
    'tall; a leaning rock needle, 260 wide and 620 tall; two bushes that hang over.',
    'On flat magenta. THINGS OF THE RAIDERS, wide gaps: a hoist platform of planks with four ropes going up to one hook, 420 '
    'wide and 420 tall; a big wooden winch; a stack of crates; two barrels; a sack heap; a hanging lamp, unlit; a cable drum; '
    'a canvas sun-roof on poles, 420 wide and 320 tall; a broken plank walk, 480 wide and 90 tall; a swallow sitting; a '
    'swallow flying wings up; the same wings down; a grey squirrel on a branch; an eagle gliding, 360 wide.',
    'On flat magenta. WATER, four separate pieces: a broad strong waterfall, 480 wide and 940 tall, white and pale blue flat '
    'streaks, ragged sides; the same fall a moment later; a big cloud of spray at its foot, 560 wide and 200 tall, hard pixel '
    'edges; the same a moment later.',
]
ELEPHANT = place('THE TERRACE OF THE STONE ELEPHANT, a forgotten forest shrine on a Cambodian mountain', 'Late afternoon, '
                 'honey light and dusty rose air; main tones mossy grey-brown stone, old pale brick, white blossoms.'), [
    *ground('old laterite and sandstone blocks of very different size, mossy and worn', 'worn mossy grey-brown paving slabs',
            'an old terrace cut open: broken blocks of brown stone and laterite, lying crooked in dark earth with thin roots.'),
    'FAR SIDE, ' + FAR + 'Dusty rose and honey sky with one long flat cloud; far pale rose-brown mountain ridges; two rows of '
    'pale tall forest with natural uneven crowns; the lowest third pale golden haze.',
    'On flat magenta. THE STONE ELEPHANT, the one big thing, 1180 wide and 900 tall: one natural huge boulder carved long ago '
    'into a calm standing elephant seen exactly from the side, facing left, weathered: grey-brown stone with pits, cracks, moss '
    'on its back, lichen, one tusk broken off, trunk down to the ground. It stands on a low rock base. Solid, heavy, dignified.',
    'On flat magenta. RUINS, wide gaps: a broken old brick tower, 520 wide and 860 tall, its doorway dark and quiet, a tree '
    'growing out of its top; a low broken wall 620 wide and 190 tall, upper side level; a fallen lintel block 380 wide and '
    '130 tall; a small carved stone lion, weathered, sitting, seen from the side, 200 wide and 280 tall; a smaller stone frog '
    'boulder 220 wide and 150 tall.',
    'On flat magenta. TREES, wide gaps: a wide old white-blossom tree with few leaves and pale blossoms, crooked trunk, one '
    'nearly level strong bough, 800 wide and 900 tall; a tall thin forest tree 260 wide and 980 tall; a strangler root mass '
    'that hangs over a stone block, 420 wide and 560 tall.',
    'On flat magenta. SMALL THINGS, natural bodies, no cartoon eyes, wide gaps: a muntjac deer standing; the same with its '
    'head down; a peafowl hen; a sleeping brown forest dog; a butterfly wings open; the same wings closed; a stone offering '
    'bowl; an oil lamp of clay; a broken clay roof tile heap; a broom of twigs; white blossoms fallen in a strip, 420 wide and '
    '40 tall; three ferns; dry grass; a low bush; a hanging creeper in two lengths.',
]
CROWN = place('THE OPEN CROWN, the broken top of a Cambodian mountain where something from the stars has lain for ages', 'Dusk, '
              'sky of slate and peach; main tones broken grey-brown stone, matte dark grey alien metal, pale yellow light lines.'), [
    *ground('broken grey-brown mountain stone with pieces of matte dark grey alien metal between', 'broken grey-brown stone '
            'slabs, every third one a matte scratched dark grey alien metal plate',
            'broken mountain stone with thick matte dark grey alien ribs and cables between, dull, no light in them.'),
    'FAR SIDE, ' + FAR + 'Dusk sky in flat bands from slate blue above to dusty peach below, a few small pale stars; the far '
    'broken rim of a crater as calm slate shapes, and behind it small far mountains; the lowest third almost plain.',
    'On flat magenta. THE SLEEPING SHIP, the one big thing, 1440 wide and 760 tall: a huge broken curved alien hull that lies '
    'half sunk in rock, matte dark grey scratched plates, stone dust and moss on it, open ribs at its right end, three thin '
    'pale yellow light lines. Pure science fiction, no letters. A tree root has grown over it.',
    'On flat magenta. ARENA PIECES, wide gaps: a level alien ledge plate 520 wide and 120 tall with rock on both ends; a '
    'second, 380 wide and 110 tall; a broken rib of metal sticking up, 180 wide and 560 tall; a second leaning rib; a heap of '
    'stone with cables; a small alien lamp with a pale yellow light; the same lamp dead; a round closed hatch, 340 wide and '
    '340 tall, seen from the side as part of a rock wall.',
    'On flat magenta. SMALL THINGS, wide gaps: a crow sitting; a crow flying wings up; the same wings down; a small gecko; '
    'dry mountain grass, three tufts; a low wind-bent pine bush; three broken plates of dark grey alien metal; a coil of '
    'alien cable; a small heap of pale stones; an alien crate, closed, matte grey; the same crate broken open.',
]
HUNTER = (
    'They show one and the same character, the end boss of a 2D run and gun game in the class of Metal Slug: THE PRISM HUNTER, '
    'exactly as in the picture boss/prism-hunter.png beside this text file; look at that file '
    'first and keep its design, proportions, plates, colours and pixel size in every picture. A tall, lean, fast science-'
    'fiction alien on two long legs bent backwards, narrow long helmet with three pale yellow lenses, one arm a long folding '
    'beam lance, three loose mirror plates that float beside it, thin fins on the back, a light core in the open chest. Style: '
    'rich 16-bit pixel art, clean clusters, dark outline, about 24 colours, hard edges, no blur. Matte rough scratched plates, no '
    'plastic shine. Seen exactly from the SIDE, facing LEFT. Each picture shows exactly two poses side by side with a wide gap, '
    'both the same size, each about 700 pixels high when standing upright, both feet on the same ground line unless said, on '
    'flat magenta #FF00FF, no shadow, no glow on the magenta, no text, nothing cut off. ')
POSES = [
    'Standing ready, lance low. / The same, breathing in, chest and lance a little higher.',
    'Running, front leg far forward. / Running, legs crossing under the body.',
    'Crouched low before a leap, lance back. / In the air, legs folded, lance pointing down and forward.',
    'Lance pulled back for a thrust. / Lance thrust far forward, body stretched low.',
    'Lance lifted and folding open, the core bright. / Firing: lance level and open, body braced; paint no beam.',
    'Free arm stretched up, the three mirrors rising apart. / Free arm sweeping down, the mirrors gone from its side.',
    'Hit and staggering back, one knee bent. / Kneeling on one knee, head down, lance as a support, core dim and cracked.',
    'Folded asleep: sitting low with knees up, helmet on the chest, lance folded, lights out, stone dust and moss on it. / '
    'Breaking down: fallen forward on both knees, plates coming loose, lights out.',
    'This picture has no figure. Its separate things, wide gaps: one mirror plate upright; the same turned a little; the same '
    'seen edge-on; the same cracked; a short straight piece of pale yellow beam, 300 long and 40 thick, hard pixel edges; a '
    'bright star-shaped beam hit; a ring of pale dust, low and wide; a small dark grey alien dart with a light tip; three '
    'broken body plates; the broken lance.',
]


def write(number, head, pictures, size=LAND):
    text = ASK.format(count=len(pictures), size=size) + head + ' '.join(f'{i}. {words}' for i, words in enumerate(pictures, 1))
    (HERE / f'request-{number}.txt').write_text(text + '\n')
    print(number, len(pictures), len(text))


if __name__ == '__main__':
    for number, (head, pictures) in enumerate((RIVER, CAVE, FALLS, ELEPHANT, CROWN), 4):
        write(number, head, pictures)
    write(9, HUNTER, POSES)
