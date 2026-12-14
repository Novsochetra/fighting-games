from .common import (
    GREEN, L_SUMMIT, LEAF, NOS, R16, R21, RED, STONE, ZONES,
    dress, far_layer, front_layer, job, near_layer, tile_caps, tile_steps, tile_top,
)

SUMMIT_ZONE = ZONES['summit']
# the towers are painted with their real character and named in no prompt
TOWER = (
    'an ancient Khmer sandstone temple tower of the eleventh century, a square tower on a moulded base with one '
    'tall narrow doorway in a plain frame under a lintel carved with leaf scrolls, a stepped roof of four '
    'shrinking tiers and a rounded lotus-bud top stone'
)
AMBER = 'amber, gold, grey-buff, slate-blue and blue-teal only, no red, no orange-pink, no violet'

SUMMIT = ('The Five Towers (boss arena, 1 screen)', [
    job('pb-summit-far', R21, True,
        far_layer(
            'a wide river plain seen from a hill top in the evening, far below: one level horizon with low blue hills, flat fields in soft bands of blue-green and dusty gold, lines of tiny sugar palms, small dark tree islands with three tiny warm amber window lights, and one pale winding river that catches the light as a thin bright gold line, everything in three depths of blue-teal and slate-blue with a thin amber edge on the left side of each shape, the farthest palest',
            L_SUMMIT, f'{AMBER}, no temples, no towers, '),
        'far strip of the boss arena: the plain below at evening (21:9, magenta)', '0.08', '504 × about 70 w, its foot on row 190',
        '`key 0.3214`, haze 0.3 toward `#5c8088`; `pb-fx-glints` lies on its river',
        'the plain far below at evening: blue-teal fields, palms, tree islands with three tiny lit windows, the river as one thin gold line, far hills',
        'medium (evening colours drift to violet)'),
    job('pb-towers', R21, True,
        f'pixel art side-scrolling game background layer, straight side view, five ancient Khmer sandstone temple towers on a hill top standing in one row with clear gaps of flat magenta sky between them, every one whole and complete inside the picture and standing on one long low laterite platform that runs across the picture: in the middle the tallest tower, on each side of it one tower three quarters as tall, and at each end one tower half as tall, each {TOWER}, each a little different, one leaning slightly, one with a small tree growing from its roof, one with its top stone gone, the doorways showing warm shadowed grey-brown and not black, grass and small bushes on every ledge, a frangipani tree between two of them, {STONE}, {RED}, lit by {L_SUMMIT}, {AMBER}, {LEAF}, {GREEN}, no people, no animals, no bats, no flags, no signs, no fog, no mist, no smoke, no glow, no pink, no purple, no black areas, no text, nothing touching the top or the sides of the picture, flat solid magenta background, the platform cut off flat on one line at the bottom',
        'the five towers, `once`: the landmark of the whole mission, behind the boss fight (21:9, magenta)', '0.3', 'about 440 × 180 w: the middle tower 170 w tall, the end towers 90 w',
        '`key 0.3214`; haze 0.1 toward `#5c8088`; the stream\'s middle band passes between the towers and the fight',
        'five sandstone towers in a row on one laterite platform, the middle one tallest, each with one doorway, a stepped roof and a lotus-bud top; amber rims on their left edges',
        'high (five towers, whole, with no faces)', 'the place itself; towers want to come with carved faces, and five can come as three or seven'),
    job('pb-summit-near', R21, True,
        near_layer(
            f'the top of a long stone stairway arriving on a hill top, the last three steps between two rearing seven-headed naga finials of {STONE} seen from behind; an old frangipani tree with bare twisted grey branches and a few cream-yellow flowers; a fallen sandstone pediment block lying on the ground, carved with leaf scrolls, with grass growing over it; an open wooden pavilion with a tiled roof on four posts over a big bronze bell hanging from its beam; a small wooden Khmer spirit house on a post with lit candles and an orange marigold garland; a broken sandstone door frame standing by itself, two jambs and a lintel carved with leaf scrolls, with flat magenta through it',
            'weathered sandstone, old timber, bronze and dry leaves', L_SUMMIT) + f', {AMBER}, {LEAF}',
        'near layer of the boss arena (21:9, magenta)', '0.45', 'on a 520 w strip: stair head 60 w tall, frangipani 100, pediment 30, bell pavilion 70, spirit house 34, door frame 80',
        '`key 0.3214`, `pieces`, `place … 520 187 \'#5c8088\' 0.15 48`',
        'six hill-top pieces: the stair\'s head between two naga finials, a frangipani, a fallen pediment block, a bell pavilion, a spirit house with candles, a standing door frame',
        'medium (the naga finials and the lintels must come with no figures)'),
    job('pb-summit-props', R16, True,
        f'pixel art sheet of 3 separate game obstacle sprites on the paving of an ancient Khmer temple platform, straight side view, in one row standing apart, each on its own flat foot line, each a solid block of stone as tall as a standing man\'s chest: a fallen piece of a sandstone tower cornice lying on its side, a long moulded block with a plain row of lotus petals along one edge; a square sandstone pedestal with a moulded base and a flat empty top with a square socket; a stack of two big squared laterite blocks with grass in the joint; {STONE}, {RED}, lit by {L_SUMMIT}, {LEAF}, nothing standing on the pedestal, {GREEN}, {NOS}',
        'the boss arena\'s cover: the hero shelters behind the cornice block and the laterite stack from the wing gust; the pedestal is dressing (16:9, magenta)', '1.0', 'cornice block 80 × 64 s (40 × 32 w), pedestal 48 × 64 s, laterite stack 56 × 72 s',
        '`key 0.18`, `pieces`',
        'a fallen cornice block with lotus petals, a plain empty pedestal, a stack of two laterite blocks',
        'low'),
    job('pb-braziers', R16, True,
        f'pixel art sheet of separate game sprites, straight side view, the same stone fire bowl in three states from left to right, each on the same flat foot line: cold, a wide shallow bowl of grey-buff sandstone on a short thick eight-sided pillar with a moulded base, with grey ash and three charred sticks in it; low, the same bowl with a bed of small red-orange embers and one small flame; burning, the same bowl heaped with split wood and burning with a tall bright amber and gold flame; and beside them a neat stack of split firewood tied with a cord; {STONE} with soot on the bowl\'s rim, lit by {L_SUMMIT}, the flames bright with no halo painted round them and no smoke, the same bowl and pillar in all three, plain with no carving but one row of lotus petals under the rim, {NOS}',
        'the three fire bowls of the boss arena, 3 states: the rounds of light the bat stream parts round; a wing gust blows one low, a blow relights it (16:9, magenta)', '1.0', 'bowl on its pillar 24 × 28 w; the flame is `pb-fx-flame`',
        '`key 0.15`, `pieces`; the halo is `pb-fx-light`\'s fire disc, cut out of the dark in code',
        'a sandstone fire bowl on a short pillar: cold with ash, low with embers, burning high; a stack of firewood',
        'medium (states must stay the same bowl)'),
    job('pb-summit-front', R21, True,
        front_layer(
            'the top of a fallen sandstone column drum with grass on it, a low frangipani branch with a few cream-yellow flowers, a rounded lotus-bud top stone fallen from a tower lying on its side, a clump of dry grass, the corner of a laterite step',
            'deep blue-teal and slate', 'a thin bright amber rim of light', 'the last low amber light from the left'),
        'foreground front layer of the boss arena (21:9, magenta)', '1.15', 'pieces 20–50 w tall, all below row 160',
        '`key 0.3214`, `pieces`, gaps of 200 w or more',
        'a column drum, a frangipani branch, a fallen lotus-bud top stone, dry grass, a step\'s corner; dark blue-teal with an amber rim on the left',
        'medium'),
    job('pb-tile-summit-top', R21, True, tile_top('summit', f'{RED}, '),
        'top strip of the summit\'s tile kit: the towers\' platform (21:9, magenta)', '1.0', '504 × about 40 w; the walk line is its first full row',
        '`key 0.3214`, crop the band, `tile`',
        'the level edge of a temple platform: worn sandstone paving with dry grass in the joints over a plinth edge of lotus petals, over courses of pitted laterite with amber on their left edges',
        'medium (must tile; laterite on magenta)'),
    job('pb-tile-summit-caps', R16, True,
        tile_caps('summit', 'the stepped corner of a temple platform: three plain moulded courses stepping outward to the foot, the corner stones worn round, a tuft of dry grass in each step') + f', {RED}',
        'left and right end caps: the platform\'s two ends, and the sides of the door\'s plinth (16:9, magenta)', '1.0', 'each 48 × 64 w',
        '`key 0.25`, `pieces`',
        'two platform end caps with a stepped moulded corner',
        'low'),
    job('pb-tile-summit-steps', R16, True,
        tile_steps('summit', 'a single plinth step one block tall, a flight of two walked steps each half a block tall and one block deep, and a flight of four such walked steps') + f', {RED}',
        'the platform\'s steps: the block up to the door\'s plinth and the walked flights off the hoist\'s head (16:9, magenta)', '1.0', '16 × 16, 32 × 16 and 64 × 32 w',
        '`key 0.25`, `pieces`',
        'three step pieces rising to the right: one block, two walked steps, four walked steps; sandstone treads on laterite',
        'low'),
    job('pb-tile-summit-dress', R16, True,
        dress('the paving of an ancient Khmer temple platform on a hill top at evening',
              'a heap of fallen cream-yellow frangipani flowers, a tin of sand with burnt incense sticks, a row of five candle stubs on a stone, lit, a small sandstone block carved with a leaf scroll, a clay oil lamp on a stone, lit, a tuft of dry grass in a paving joint, a fallen rounded roof stone, a pot of orange marigolds, a bundle of firewood tied with a cord, a bronze bowl of water, a folded straw mat, a small fern in a crack',
              L_SUMMIT, f'the lit ones show small bright flames and no halo painted round them, {LEAF}, '),
        'small things set on the platform\'s tiles (16:9, magenta)', '1.0', '6–20 w each',
        '`key 0.1`, `pieces`',
        'twelve small hill-top things: frangipani flowers, an incense tin, lit candle stubs, a carved block, a lit oil lamp, grass, a roof stone, marigolds, firewood, a bronze bowl, a mat, a fern',
        'low'),
])
