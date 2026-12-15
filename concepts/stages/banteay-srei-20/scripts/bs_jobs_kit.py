# the terrain tile kit of each zone, the pieces every zone shares, and the small dressing
from bs_common import BLOCKS, EDGE, GREEN, KEYTAIL, LATERITE, LIGHT, SHADE, STONE, TILE, group, job

SCALE = '`purekey`, scale so one block is 16 w, '

KITS = {
    'moat': {
        'zone': 'Moat Causeway',
        'body': 'big ' + LATERITE + ' blocks of an ancient Khmer causeway with fine teal-blue joints, damp '
        'brown stains and small tufts of olive moss',
        'lip': 'a worn laterite kerb edge with a small rounded lip that hangs a few pixels over the front, '
        'with short dry gold grass, a few fallen palm leaf strips and small pebbles on it',
        'lipshort': 'a worn laterite kerb with dry grass, palm leaf strips and pebbles',
        'hang': 'broken laterite chunks, long dry roots, trailing water weed, beards of olive moss and a '
        'few hanging drops of water',
        'inside': 'an ancient Khmer laterite causeway',
        'marks': 'small round pits in every block and a few olive moss spots',
    },
    'wall': {
        'zone': 'Gate Wall',
        'body': 'big ' + LATERITE + ' blocks of an ancient Khmer enclosure wall with fine teal-blue joints '
        'and pale grey lichen',
        'lip': 'a coping course of ' + STONE + ', with a small moulded lip that hangs a few pixels over the '
        'front, with windblown dust, a few dry leaves and small tufts of dry gold grass on it',
        'lipshort': 'a rose-red sandstone coping with dust, dry leaves and grass',
    },
    'burn': {
        'zone': 'Burning Galleries',
        'body': 'big soot-streaked blocks of ' + STONE + ', cracked by fire, with fine teal-blue joints and '
        'grey ash in the joints',
        'lip': 'a scorched paving slab edge with a small chipped lip that hangs a few pixels over the '
        'front, with grey ash, charred splinters and a few small dull red embers on it',
        'lipshort': 'a scorched slab edge with ash, charred splinters and embers',
        'hang': 'cracked scorched stone chunks, charred timber beam ends, bent iron brackets, strings of '
        'soot and grey ash, dry and burnt with no water and no moss',
    },
    'terrace': {
        'zone': 'Library Terraces and Sanctuary Court',
        'body': 'big smooth blocks of ' + STONE + ', of an ancient Khmer temple terrace, with fine '
        'teal-blue joints and a little pale lichen',
        'lip': 'a rounded torus moulding that hangs a few pixels over the front with one carved band of '
        'plain lotus petals right under it, with a few orange marigold petals and small tufts of dry gold '
        'grass on it',
        'lipshort': 'a torus moulding over a lotus-petal band, with marigold petals and grass',
        'hang': 'crumbling stone teeth and short broken stone drips of different lengths, dry hanging '
        'roots, tufts of dry gold moss and pale lichen and a few loose stones, dry with no water and no '
        'green moss',
        'inside': 'an ancient Khmer temple terrace',
        'marks': 'pale lichen spots and a few fine cracks',
    },
}
BAND = 'a level band: the lip ({}), two courses under it, a flat cut bottom, ends that match'


def top(zone, twin=None):
    kit = KITS[zone]
    job(
        f'bs-tile-{zone}-top', 'u', True,
        TILE + 'one long top-edge terrain strip that runs perfectly level across the full width from the '
        'left edge to the right edge of the picture, as a band across the middle of the picture with flat '
        'magenta above it and below it: the walkable top line is one straight level line, on it '
        + kit['lip'] + ', and under the lip two courses of ' + kit['body'] + ', ' + BLOCKS + ', ' + SHADE
        + ', the band is cut off straight and flat along its bottom so more tiles can go under it, the '
        'same all along so its left end matches its right end and it tiles sideways with a seamless edge, '
        + LIGHT[zone] + ', nothing standing on it, no plants taller than the grass, no figures, no faces, '
        + KEYTAIL,
        use='the walkable surface with its lip, laid along every level run (21:9, magenta)', par='tiles '
        'left-right', size='16 w a block: a band about 40 w tall, cut to a 128 w repeat',
        cut=SCALE + 'crop the band, `tile`', shows=BAND.format(kit['lipshort']),
        risk='high (a keyed top strip may come in perspective)' if twin else 'medium', twin=twin,
    )


def caps(zone):
    kit = KITS[zone]
    hanging = 'dry roots and a tuft of dry gold grass'
    job(
        f'bs-tile-{zone}-caps', 'w', True,
        TILE + '2 separate end cap pieces of a raised terrain mass standing apart with a wide gap of flat '
        'magenta between them: on the left a left end cap whose outer side is its left side, on the right '
        'a right end cap whose outer side is its right side, each three blocks wide and four blocks tall '
        'with a straight level walkable top line and on it ' + kit['lip'] + ', each made of ' + kit['body']
        + ', ' + BLOCKS + ', ' + SHADE + ', the outer side of each is a broken ragged edge: blocks missing '
        'in steps, a small overhang at the top, ' + hanging + ' hanging from it and two loose stones about '
        'to fall, the inner side and the bottom of each are cut off perfectly straight and flat so it '
        'joins the next tile, the left cap\'s outer face is in teal-blue shade and the right cap\'s outer '
        'face is bright, ' + LIGHT[zone] + ', flat magenta open air beyond each outer side, no figures, no '
        'faces, ' + KEYTAIL,
        use='the two ends of any raised ground: a broken edge (16:9, magenta)', par='no (joins the top '
        'strip and the fill on its inner side)', size='each 48 × 64 w',
        cut=SCALE + '`pieces`; cut the inner side on a joint',
        shows='a left cap (outer face in shade) and a right cap (outer face lit), each with the zone\'s '
        'lip and a broken stepped edge', risk='medium',
    )


def fill(zone):
    kit = KITS[zone]
    job(
        f'bs-tile-{zone}-fill', 's', False,
        'pixel art seamless tileset texture for a side-scrolling platform game, the inside of '
        + kit['inside'] + ' seen straight on, close-up: ' + kit['body'] + ' in a regular grid, every stone '
        'block the same size and square, eight blocks across and eight rows, each row shifted by half a '
        'block, a few blocks chipped at a corner, ' + kit['marks'] + ', fine teal-blue joints that are not '
        'black, ' + EDGE[zone] + ' on the right edge of every block and cool teal-blue on the left edges, '
        'mid-bright all over with no dark areas, flat and even all over so it tiles up and down and '
        'sideways with seamless edges, no carvings, no figures, no faces, no doors, no windows, no '
        'mouldings, no sky, no characters, no pink, no purple, no black, no text',
        use='the inside of raised ground, under the top strip and between the caps (1:1, no key)',
        par='tiles both ways', size='64 × 64 w or 128 × 128 w',
        cut='no key; if it comes as a 2 × 2 repeat crop one unit; scale so one block is 16 w, `tile` both '
        'ways', shows='a regular grid of equal square blocks, even and mid-bright',
        risk='medium (a no-key tile: check its red is not pink before it is tinted)',
    )


def under(zone):
    kit = KITS[zone]
    job(
        f'bs-tile-{zone}-under', 'w', True,
        TILE + 'one big chunky underside strip drawn large, only about ten big blocks across, of an '
        'overhanging terrain mass that runs level across the full width from the left edge to the right '
        'edge of the picture, as a thick band across the top third of the picture with the hanging things '
        'reaching down to about two thirds of the picture and flat magenta below them: its top is cut off '
        'perfectly straight and flat so it joins the next tile because it hangs under other tiles, one '
        'course of ' + kit['body'] + ', ' + BLOCKS + ', and below that a ragged broken underside hanging '
        'down at uneven lengths: ' + kit['hang'] + ', the same all along so its left end matches its right '
        'end and it tiles sideways with a seamless edge, ' + LIGHT[zone] + ', the light catching the right '
        'side of every hanging piece, the underside itself in teal-blue shade, ' + SHADE + ', no vines, '
        'no figures, no faces, ' + KEYTAIL,
        use='the underside of every overhang, floating mass and hollow\'s roof (16:9, magenta; drawn '
        'large, as the fix round of the last two missions asked)', par='tiles left-right',
        size='a band about 36 w tall (16 w of blocks, up to 20 w hanging), cut to a 128 w repeat',
        cut=SCALE + 'crop, `tile`', shows='a flat cut top, one course, then chunks and roots hanging at '
        'uneven lengths', risk='medium',
    )


def steps(zone, pieces, shows):
    kit = KITS[zone]
    job(
        f'bs-tile-{zone}-steps', 'w', True,
        TILE + '4 separate step pieces standing apart on one foot line with gaps of flat magenta between '
        'them: ' + pieces + ', each step one block tall and two blocks deep with a straight level walkable '
        'top and on it ' + kit['lip'] + ', made of ' + kit['body'] + ', ' + BLOCKS + ', ' + SHADE + ', '
        'solid masonry underneath down to one flat foot line, the two sides and the bottom of each piece '
        'cut off perfectly straight and flat so it joins the next tile, ' + LIGHT[zone] + ', risers that '
        'look left are in teal-blue shade and risers that look right are lit bright, no figures, no '
        'faces, ' + KEYTAIL,
        use='jumped steps: one block (16 w) a step, up and down (a mirrored step-up would be lit from the '
        'wrong side) (16:9, magenta)', par='no', size='32 and 64 w wide, 16 w a step',
        cut=SCALE + '`pieces`', shows=shows, risk='medium',
    )


def ledges(zone, what, shows, twin=None):
    kit = KITS[zone]
    job(
        f'bs-tile-{zone}-ledges', 'w', True,
        TILE + '3 separate ' + what + ' standing apart with wide gaps of flat magenta, not touching: one '
        'block wide, two blocks wide and three blocks wide, each with a straight level walkable top line '
        'and on it ' + kit['lip'] + ', each made of ' + kit['body'] + ', ' + BLOCKS + ', ' + SHADE + ', '
        + LIGHT[zone] + ', flat magenta all around each piece, no figures, no faces, ' + KEYTAIL,
        use='platforms 1, 2 and 3 blocks wide (16:9, magenta)', par='no',
        size='16, 32 and 48 w wide (32, 64, 96 s)', cut=SCALE + '`pieces`; the top row of each is the deck',
        shows=shows, risk='high (the reference\'s signature piece)' if twin else 'medium', twin=twin,
    )


def face(zone):
    kit = KITS[zone]
    job(
        f'bs-tile-{zone}-face', 'w', True,
        TILE + '3 separate tall narrow vertical strips side by side with wide gaps of flat magenta between '
        'them, all the same height and each as tall as the picture allows without touching its edges: a '
        'wall end that looks left, its left side the outer face in teal-blue shade and its right side cut '
        'straight; a wall end that looks right, its right side the outer face lit bright and its left side '
        'cut straight; a free-standing square pier two blocks wide with both sides as outer faces; each '
        'made of ' + kit['body'] + ', ' + BLOCKS + ', ' + SHADE + ', each strip the same from top to '
        'bottom so it tiles up and down with a seamless edge and is cut off flat at its top and at its '
        'bottom, ' + LIGHT[zone] + ', no figures, no faces, ' + KEYTAIL,
        use='the vertical face of tall raised ground, drops and piers (16:9, magenta)', par='tiles up-down',
        size='each 16–32 w wide, cut to a 64 w repeat', cut=SCALE + '`pieces`, `tile` each up-down',
        shows='three strips that tile upward: a face that looks left (shade), one that looks right (lit), '
        'a free-standing pier', risk='high (tall strips that must tile)',
    )


def dress(zone, things, shows):
    job(
        f'bs-tile-{zone}-dress', 'w', True,
        'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of '
        + things + '; ' + LIGHT[zone] + ', ' + GREEN + ', no flames painted, no glow, no faces, ' + KEYTAIL,
        use='small things set on the tiles of the ' + KITS[zone]['zone'] + ' (16:9, magenta)', par='no',
        size='6–30 w each', cut='`purekey`, `key 0.1`, `pieces`', shows=shows, risk='low',
    )


ROWS = ', straight side view, two rows, each on its own flat foot line: '
UP_DOWN = (
    'a single step up that rises to the right, a terrace of two steps up that rises to the right, a single '
    'step down that falls to the right, a terrace of two steps down that falls to the right'
)
FLOATING = (
    'floating platform pieces, each a chunk of masonry one course thick floating free in the air with a full '
    'ragged underside hanging below it ({}) and its two ends broken and rounded,'
)

group(
    'Tile kit: Moat Causeway',
    'One block is 16 w. Laterite, first light. The Gate Wall borrows this kit\'s fill, underside and faces.',
)
top('moat')
caps('moat')
fill('moat')
under('moat')
steps('moat', UP_DOWN, 'a step up, two steps up, a step down, two steps down; laterite with the kerb lip')
ledges(
    'moat',
    'free-standing causeway pier pieces, each a broken piece of the causeway three blocks tall standing '
    'alone as it would in water, both its sides ragged and its bottom cut off perfectly straight and flat,',
    'three piers of the broken causeway, 1, 2 and 3 blocks wide and 3 tall, flat cut bottoms (they stand '
    'in the moat)',
)
face('moat')
dress(
    'moat',
    'a temple causeway through rice fields' + ROWS + 'a tuft of ripe gold rice; a clump of short reeds; two '
    'round lotus leaves with one closed white bud on a stem; a clay water jar with a coconut-shell dipper; '
    'a coil of rope on a wooden mooring peg; a small pile of river pebbles; a fallen sugar palm leaf; a '
    'short bamboo torch stake stuck in the ground, unlit; a row of three small candles with orange '
    'marigolds; a bundle of cut rice sheaves; a bunch of dry roots coming out of the ground; a small '
    'mossy laterite block',
    'rice tuft, reeds, lotus leaves and bud, water jar, mooring peg, pebbles, palm leaf, torch stake, '
    'candles and marigolds, rice sheaves, roots, a mossy block',
)

group('Tile kit: Gate Wall', 'Laterite under a rose-red coping, red dawn.')
top('wall')
caps('wall')
steps('wall', UP_DOWN, 'a step up, two steps up, a step down, two steps down; laterite under the coping')
ledges(
    'wall', FLOATING.format('broken laterite chunks, dry roots and tufts of dry gold grass'),
    'three floating pieces, 1, 2 and 3 blocks wide, each with the coping lip and a full hanging underside',
)
dress(
    'wall',
    'an old temple enclosure wall' + ROWS + 'a tuft of dry gold grass; a small dry fern growing from a '
    'joint; a fallen stone lotus bud; two loose laterite blocks; a small heap of dry leaves; three small '
    'clay oil lamps on a stone, unlit; a nest of sticks with two pale eggs; a raider rope coil with an iron '
    'hook; a small pile of pebbles; a raider water skin and a bowl; a bunch of dry roots that hangs down '
    'from an edge; a thin dry creeper strand that hangs down from an edge',
    'grass, a fern, a stone bud, loose blocks, leaves, oil lamps, a nest, rope and hook, pebbles, a water '
    'skin, and two pieces that hang from an edge',
)

group(
    'Tile kit: Burning Galleries',
    'Scorched rose-red stone in firelight. Its fill and faces are the terrace kit\'s, sooted 15 % in code.',
)
top('burn')
caps('burn')
under('burn')
steps(
    'burn',
    'a rubble step up that rises to the right, a rubble terrace of two steps up that rises to the right, a '
    'rubble step down that falls to the right, a heap of fallen blocks as two rough steps down to the '
    'right, each built of tumbled blocks, a fallen pillar drum and broken roof stones with flat tops',
    'four rubble pieces: a step up, two steps up, a step down, two rough steps down; tumbled blocks with '
    'flat tops',
)
ledges(
    'burn',
    'floating platform pieces, each a fallen slab of corbelled gallery roof one course thick floating free '
    'in the air with a full ragged underside hanging below it (cracked scorched stone, a charred beam end '
    'and strings of soot) and its two ends broken,',
    'three scorched roof slabs, 1, 2 and 3 blocks wide, with charred undersides',
)
dress(
    'burn',
    'a burnt temple gallery' + ROWS + 'a heap of grey ash; a charred beam end; a pile of broken clay roof '
    'tiles; a scorched cracked clay pot; a low heap of dull red coals with no flame; the burnt corner of a '
    'crate; a spilled oil jar with a dark stain; a scatter of stone chips; a bent iron bracket; a fallen '
    'scorched pillar drum; a dark scorch mark as it lies on a floor; a charred beam piece that hangs down '
    'from an edge',
    'ash, charred beams, broken tiles, a scorched pot, coals, a burnt crate, an oil spill, chips, a bent '
    'bracket, a pillar drum, a scorch mark, a hanging beam',
)

group('Tile kit: Library Terraces and Sanctuary Court', 'Clean carved rose-red stone, gold sunrise.')
top('terrace', 'the most used strip of the last two zones, in the stone colour the key may cut; a keyed top strip may also come in perspective')
caps('terrace')
fill('terrace')
under('terrace')
steps(
    'terrace', UP_DOWN,
    'a step up, two steps up, a step down, two steps down; every tread with the torus and lotus-petal lip',
)
ledges(
    'terrace', FLOATING.format(KITS['terrace']['hang']),
    'three floating pieces, 1, 2 and 3 blocks wide, each with the moulded lip and a full hanging underside',
)
face('terrace')
dress(
    'terrace',
    'a temple terrace that people still care for' + ROWS + 'a tuft of dry gold grass in a joint; a small '
    'fern; a stone lotus bud finial standing upright; a low square stone step block; a small potted lotus '
    'with round leaves in a clay bowl; a fallen cluster of white frangipani flowers; a scatter of orange '
    'marigold petals; a clay oil lamp, unlit; a small pile of pebbles; a broom of palm ribs leaning on a '
    'stone; a bunch of dry roots that hangs down from an edge; a small tuft of dry moss that hangs down '
    'from an edge',
    'grass, a fern, a lotus finial, a step block, a potted lotus, frangipani flowers, marigold petals, an '
    'oil lamp, pebbles, a palm-rib broom, two hanging pieces',
)

group('Tile kit: pieces every zone shares')

job(
    'bs-tile-blocks-carved', 'w', True,
    TILE + '8 separate single stone blocks in two rows of four with gaps of flat magenta between them, '
    'every stone block exactly the same size and square: a plain block with chipped corners; a block '
    'cracked through; a block carved with one round lotus rosette; a block carved with a band of leaf '
    'scrolls; a block carved with a row of plain lotus petals; a block carved with one flame-shaped leaf; a '
    'block with a small window of three turned stone balusters; a block with pale lichen and a tuft of dry '
    'grass growing from its top joint; all of ' + STONE + ', ' + SHADE + ', ' + LIGHT['all'] + ', no '
    'figures, no faces, ' + KEYTAIL,
    use='block variants dropped into the fill and the faces so no wall repeats (16:9, magenta)',
    par='no (each is one tile)', size='16 × 16 w each', cut=SCALE + '`pieces`',
    shows='eight equal blocks: chipped, cracked, lotus rosette, leaf scroll, lotus petals, flame leaf, '
    'baluster window, lichen and grass', risk='medium (a carving may grow a face)',
)

job(
    'bs-tile-rubble', 'w', True,
    'pixel art sheet of separate game set dressing sprites of broken temple stone, straight side view, two '
    'rows, each on its own flat foot line: a block broken in two; a block with one corner gone; two fallen '
    'blocks leaning on each other; a low heap of rubble; a scatter of small stones; a fallen triangular '
    'gable piece with a flame-shaped corner and leaf scroll carving, half buried; a toppled round carved '
    'colonette broken in two; a fallen stone lotus bud finial; a fallen piece of lintel carved with lotus '
    'rosettes; a fallen roof stone with a curved edge; all of ' + STONE + ', ' + SHADE + ', '
    + LIGHT['all'] + ', no figures, no faces, ' + KEYTAIL,
    use='broken blocks, rubble and fallen carvings on and beside the tiles; never broken further (16:9, '
    'magenta)', par='no', size='blocks 16 w, heaps 24–48 w wide, carvings 20–40 w',
    cut='`purekey`, `key 0.14`, `pieces`',
    shows='broken blocks, rubble heaps, loose stones, a fallen flame gable piece, a colonette, a finial, a '
    'lintel piece, a roof stone', risk='medium',
)

job(
    'bs-tile-arches', 'w', True,
    TILE + '4 separate stone support pieces that stand under a temple wall or terrace, standing apart on '
    'one foot line with gaps of flat magenta: a stepped corbel arch two blocks wide and three blocks tall '
    'whose opening is flat magenta; a square pillar one block wide and three blocks tall with a moulded '
    'base and a simple capital; a short broken pillar stump one block tall with a flat top; a long stone '
    'lintel beam three blocks long resting on two short piers with the opening under it flat magenta; all '
    'of ' + STONE + ', ' + BLOCKS + ', the top of each piece flat and level so tiles sit on it and a '
    'fighter can stand on it, ' + SHADE + ', ' + LIGHT['all'] + ', plain with no figures and no faces, '
    + KEYTAIL,
    use='pillars and arches under the wall-walk and the gallery roof; the stump and the lintel are '
    'platforms (16:9, magenta)', par='no',
    size='arch 32 × 48 w, pillar 16 × 48 w, stump 16 × 16 w, lintel 48 × 32 w', cut=SCALE + '`pieces`',
    shows='a corbel arch, a pillar with base and capital, a flat-topped stump, a lintel on two piers; '
    'openings clear', risk='medium',
)

job(
    'bs-tile-backwall', 's', False,
    'pixel art seamless tileset texture for a side-scrolling platform game, the back wall inside a hollow '
    'under an ancient stone wall seen straight on, close-up: laterite and sandstone blocks in a regular '
    'grid, every stone block the same size and square, each row shifted by half a block, the whole wall in '
    'deep cool teal-blue shade with a faint warm orange bounce of firelight from the right on the right '
    'edge of every block, soft low contrast, darker than a sunlit wall but clearly teal-blue and not black, '
    'a few dry roots hanging and pale lichen spots, flat and even all over so it tiles up and down and '
    'sideways with seamless edges, no carvings, no figures, no faces, no doors, no windows, no water, no '
    'crystals, no characters, no pink, no purple, no black, no text',
    use='the shaded back wall of the hollow under the wall-walk and of the gallery under its roof, so a '
    'hollow reads as depth and the hero still shows against it (1:1, no key)', par='tiles both ways',
    size='64 × 64 w', cut='no key; scale so one block is 16 w, `tile`; lift it toward `#2f5f6a` if the '
    'hero sinks into it', shows='the block grid in teal-blue shade with a faint orange edge on the right '
    'of each block; not black', risk='medium',
)

job(
    'bs-tile-bridge', 'u', True,
    'pixel art game platform sprite, straight side view at eye level like a side-scrolling platform game, '
    'one long raider plank bridge seen exactly edge-on as a perfectly level horizontal strip across the '
    'full width from the left edge to the right edge, a single row of thick plank ends side by side on two '
    'thick ropes, short thick rope hangers going up at even spacing to one thick level hand rope above, a '
    'few planks cracked, only the front edge of the bridge is visible and its top surface is not visible, '
    'it repeats evenly so it tiles sideways with a seamless edge, thick single ropes with no netting, warm '
    'brown wood and tan rope with warm red-gold dawn light from the right on the top edge and the right '
    'side of every plank end, flat magenta above and below the bridge, no posts, no ladders, no people, no '
    'flags, no text, no pink, no purple, dark outlines',
    use='the plank bridge over the moat\'s broken span, a tile (21:9, magenta)', par='tiles left-right',
    size='504 × about 22 w, cut to a 64 w repeat', cut='`purekey`, `key 0.3214`, `tile`',
    shows='plank ends on two ropes with hangers to a hand rope, level, the same all along, no posts',
    risk='medium (the wording that passed on Preah Vihear)',
)

job(
    'bs-tile-bridge-ends', 'w', True,
    'pixel art sheet of 3 separate game sprites, straight side view at eye level: a left bridge anchor, two '
    'thick timber posts lashed with rope on a stone footing with three planks of a plank bridge starting '
    'from them to the right and cut off straight; a right bridge anchor, the same turned the other way '
    'with three planks coming in from the left; a broken half bridge hanging straight down from one post, '
    'planks dangling on two ropes; warm brown wood and tan rope, ' + LIGHT['moat'] + ', thick single ropes '
    'with no netting, flat magenta between the timbers, ' + KEYTAIL,
    use='the bridge\'s two anchors and its broken half (16:9, magenta)', par='no (they join the bridge '
    'tile)', size='anchors 40 × 44 w, broken half 24 × 56 w', cut='`purekey`, `key 0.16`, `pieces`',
    shows='a left anchor and a right anchor with three planks each, and a half bridge hanging from one '
    'post', risk='medium',
)

job(
    'bs-tile-hanging', 'w', True,
    TILE + '3 separate hanging platform pieces standing apart with wide gaps of flat magenta, not '
    'touching: one block wide, two blocks wide and three blocks wide, each a flat level deck of thick '
    'timber planks on two beams seen edge-on, hung from two heavy iron chains that go straight up from its '
    'ends and each end in an iron ring at the top of the piece, the widest one with an unlit iron lantern '
    'hanging under it and the middle one with a coil of rope, thick single chains with wide links, solid '
    'shapes with no nets, weathered grey-brown timber and rusty iron, ' + LIGHT['all'] + ', ' + KEYTAIL,
    use='raider decks on chains, 1, 2 and 3 blocks wide, over the moat\'s span, the wall\'s breach and the '
    'gallery gap; they swing a little (16:9, magenta)', par='no (the chain goes on up in code)',
    size='decks 16, 32 and 48 w wide, chains 48 w tall',
    cut='`purekey`, scale so the narrow deck is 16 w, `pieces`; repeat two chain links upward',
    shows='three timber decks on two chains each, with rings at the chain tops; a lantern under one',
    risk='medium',
)

job(
    'bs-tile-braziers', 'w', True,
    'pixel art sheet of separate game sprites of fire holders that sit on stone terrain tiles, straight '
    'side view, two rows: top row a stone block the same size as a wall block with a square niche in it '
    'holding a small iron fire bowl, unlit, then the same niche block with a small orange flame burning in '
    'the bowl, then an iron bracket arm with a hanging iron fire basket, unlit, then the same bracket with '
    'a small flame; bottom row a tall raider torch, a bamboo pole in a stone foot with a rag-wrapped head, '
    'unlit, then the same torch with a small flame, then a bronze fire bowl on a short stone pedestal, '
    'unlit, then a stone shelf with a row of three small clay oil lamps lit; the stone ' + STONE + ', '
    + SHADE + ', rusty iron and bronze, ' + LIGHT['all'] + ', small hard-edged flames only and no glow '
    'painted around them, ' + KEYTAIL,
    use='wall fire niches, bracket baskets, standing torches and fire bowls: the fires of every zone '
    '(16:9, magenta)', par='no',
    size='niche block 16 × 16 w, bracket 14 × 20 w, torch 8 × 40 w, pedestal bowl 16 × 24 w',
    cut='`purekey`, `key 0.12`, `pieces`; the lit flame is replaced by `bs-fx-flame-small` in code',
    shows='a niche block, a bracket basket and a standing torch, each unlit and lit; a pedestal bowl; a '
    'shelf of oil lamps; no glow', risk='medium',
)

job(
    'bs-tile-stairs-run', 'u', True,
    TILE + 'one long stone stair flight that rises from the lower left to the upper right: ten low even '
    'steps, each step twice as deep as it is tall, with a level landing two steps long at the bottom left '
    'and a level landing two steps long at the top right, every tread a worn slab of ' + STONE + ' with a '
    'small rounded lip, solid masonry of equal square blocks underneath down to one flat foot line, the '
    'left end, the right end and the bottom cut off perfectly straight and flat, ' + SHADE + ', '
    + LIGHT['all'] + ', the risers look left and are in teal-blue shade, a few dry leaves on the treads, '
    'flat magenta above the steps, no rail, no balustrade, no statues, no figures, no faces, ' + KEYTAIL,
    use='the walked stair runs (steps of 8 w): onto the causeway, up to both gates, down to the inner '
    'gate, up to the end door (21:9, magenta)', par='its middle steps repeat along the diagonal',
    size='about 224 × 96 w (ten steps of 16 × 8 w and two landings)',
    cut='`purekey`, scale so one step is 16 w deep and 8 w tall, cut one two-step unit from the middle to '
    'repeat; a run down to the right is drawn from the same treads with lit risers',
    shows='a flight of ten low even steps up to the right with a landing at each end, solid underneath',
    risk='high (ten even steps are easy to miscount; any two clean steps are the repeat)',
)

group('Small dressing: the stories on the tiles')

job(
    'bs-dress-offerings', 'w', True,
    'pixel art sheet of separate small game set dressing sprites of a temple that people still visit, '
    'straight side view, two rows, each on its own flat foot line: a small stone altar block with burning '
    'incense sticks and orange marigold garlands; a brass tray of offerings with yellow bananas, a coconut '
    'and white lotus buds; a clay pot of incense sticks; a row of five small candles stuck on a stone, lit '
    'with tiny hard-edged flames; a folded saffron cloth with a brass bowl on it; a bunch of green bananas '
    'and two coconuts; a small bronze bell on a wooden stand; a garland of white jasmine on a stone lotus '
    'bud; a clay bowl of water with floating petals; a paper lantern shaped like a lotus, unlit; brass, '
    'marigold orange, saffron and ' + STONE + ', ' + LIGHT['terrace'] + ', no smoke, no glow, no figures, '
    'no faces, ' + KEYTAIL,
    use='the temple\'s story on the tiles at the quiet beats of every zone; never broken, never stood on '
    '(16:9, magenta)', par='no', size='8–30 w each', cut='`purekey`, `key 0.11`, `pieces`',
    shows='an incense altar, an offering tray, an incense pot, candles, saffron cloth and a bowl, fruit, a '
    'bell, a jasmine garland, a petal bowl, a lotus lantern', risk='low',
)

job(
    'bs-dress-raiders', 'w', True,
    'pixel art sheet of separate small game set dressing sprites of raiders who are looting an old temple, '
    'straight side view, two rows, each on its own flat foot line: a carved stone block half wrapped in '
    'straw and rope on a timber skid; a stone mason\'s kit of two hammers, three chisels and a crowbar on a '
    'cloth; a small hand windlass with a chain; a cold cooking fire with a black pot on three stones; a '
    'heap of rope, chain and iron hooks; a lashed supply cache of sacks and a barrel under canvas; a pair '
    'of timber levers and log rollers; a lookout seat of two crates with a horn hanging on it; a row of '
    'three clay fire pots with rope wicks, unlit; a bedroll and a water gourd; weathered wood, rope, canvas '
    'and rusty iron, the stone ' + STONE + ', ' + LIGHT['all'] + ', no flames painted, no glow, no hide on '
    'a frame, no blank boards, ' + KEYTAIL,
    use='the raiders\' story on the tiles: what they are prying loose and hauling off, where they watch '
    'from (16:9, magenta)', par='no', size='12–40 w each', cut='`purekey`, `key 0.12`, `pieces`',
    shows='a carving packed for hauling, mason\'s tools, a windlass, a cold fire, rope and hooks, a supply '
    'cache, levers and rollers, a lookout seat, fire pots, a bedroll', risk='low',
)
