from .common import (
    BAT, DRY, L_RIVER, NOS, NOS_END, PLATE, R16, R21, blocks_job, far_layer, front_layer, job, joins,
    loose_dress, mid_layer, near_layer,
)

SKY = 'pixel art, wide side-scrolling game background, fine detailed pixel art'
SKY_END = 'no sun disc, no moon, no buildings, no towns, no roads, no big trees in front, no dark foreground, ' + PLATE
CARD_END = 'cinematic low camera, no flags, no banners, no signs, no pink, no purple, no text, no letters, no logo'
HILL = (
    'one steep rocky limestone hill covered in dry forest with five small ancient stone temple towers standing '
    'close together on its top, the middle tower the tallest, and one thin pale straight line of a long stone '
    'stairway climbing its side from the foot to the top'
)

WHOLE = ('Whole mission', [
    job('pb-sky-river', R21, False,
        f'{SKY}, the sky over a wide river valley of rice country in the dry season on a clear afternoon: a high clear pale blue sky a little deeper toward the top, small bright cream-white fair-weather clouds in three loose level rows with flat blue-grey bases, a soft warm cream haze along the level horizon, warm clear afternoon sunlight from the upper left with soft blue-grey shade on the right sides and undersides of the clouds, the lowest quarter of the image is soft pale cream haze with little detail, no hills, no storm cloud, {SKY_END}',
        'back plate of the Riverbank and the Sangker Bridge (21:9, no key)', '0.03', '504 × 216 w',
        '`plate <src> back-river.png 0 672 504 48`; never repeats at 0.03',
        'a clear dry-season afternoon sky with rows of small fair-weather clouds and a cream haze at the horizon, the lowest quarter pale and plain',
        'low'),
    job('pb-sky-gold', R21, False,
        f'{SKY}, the sky of a late dry-season afternoon seen from a hillside over a river plain: clear pale blue-green above, warming to pale gold and cream-yellow toward the level horizon at the left where the light comes from, long thin level streaks of cloud lit gold on their left ends and soft blue-grey on their right ends, far below along the horizon a pale line of plain with tiny sugar palm tops, low rich late-afternoon gold sunlight from the left, the lowest quarter of the image is soft pale gold haze with little detail, gold, cream, pale blue-green and blue-grey only, no red, no orange-pink, {SKY_END}',
        'back plate of the Naga Stair and the cliff path (21:9, no key)', '0.03', '504 × 216 w',
        '`plate <src> back-gold.png 0 672 504 48`; fold any pink toward `#e0b458`',
        'a late-afternoon sky, pale blue-green above and pale gold low at the left, thin level cloud streaks lit gold on their left ends, the lowest quarter pale gold',
        'medium (a gold sky drifts to orange-pink)'),
    job('pb-sky-dusk', R21, False,
        f'{SKY}, the evening sky just after the sun has gone under the horizon, seen from a hill top over a wide plain: along the left half of the level horizon a low band of clear amber and pale gold, above it pale cream-yellow fading upward through pale blue-green to a deep clear blue-teal at the top, three long thin level bars of cloud with their undersides lit amber from the left and their tops slate-blue, two small pale stars high at the right, far below a wide level plain to the horizon with tiny sugar palm tops and one pale winding gleam of a river, the last low amber light of evening from the left, mid-bright and not dark, the lowest quarter of the image is soft pale amber-grey haze with little detail, amber, gold, cream, blue-green, blue-teal and slate-blue only, no red, no orange-pink, no violet, {SKY_END}',
        'the boss arena\'s plate; swapped in behind the head frame at the top of the hoist ride (21:9, no key)', '0.03', '504 × 216 w',
        '`plate <src> back-dusk.png 0 672 504 48`; the horizon near row 128; fold any pink toward `#e0a848` and any violet toward `#2c5870`',
        'an evening sky with a low amber band at the left under deep blue-teal, three cloud bars lit amber from below, two pale stars, the plain and the river\'s gleam far below, the lowest quarter pale',
        'high (an evening sky drifts to pink, red and violet, and to black)', 'the boss\'s whole look and the end of the mission\'s day; a sunset wants to be red and violet'),
    job('pb-card', R16, False,
        f'pixel art key art for a game mission card, a steep limestone hill rising over a river valley of dry-season rice country in late afternoon gold light: on the hill top five ancient Khmer sandstone temple towers standing close together, the middle one the tallest, each with a rounded lotus-bud top, a very long straight stairway of rust-brown laterite steps climbing the hill between two stone balustrades shaped like long serpent bodies, in a pale cliff half way up the hill a tall cave mouth with a bamboo walkway pinned to the rock leading to it and a long thin ribbon of tiny bats streaming out of it across the sky, at the foot of the hill a slow green-brown river crossed by a long bamboo bridge on tall poles, tall sugar palms, gold stubble fields and a bamboo water wheel, low rich gold sunlight from the left and long blue-green shadows, in the lower left corner a lone Khmer warrior with two blades seen from behind, small, standing on the river bank and looking up at the hill, {CARD_END}',
        'mission card (16:9, no key)', '—', 'like the other cards', '`plate <src> card.png 0 768 384 64`',
        'the whole mission in one picture: the river and the bamboo bridge, the long naga stair, the cave mouth with its walkway and the bats\' ribbon, the five towers on the hill top, the hero small in the corner',
        'low'),
    job('pb-card-boss', R16, False,
        f'pixel art key art for a game mission summary picture, on the stone platform in front of five ancient Khmer sandstone temple towers on a hill top in the evening, a giant bat spirit three times as tall as a man hangs in the air with her great wings spread wide, {BAT}, a ruff of pale ochre fur round her neck, tall pointed ears, two round amber eyes, a collar of small bronze bells and an orange marigold garland, behind her a river of thousands of small bats streaming across the sky from right to left, three stone fire bowls burning warm amber on the platform, the last low amber light of evening from the left on the towers under a deep blue-teal sky, amber, gold, slate-brown and blue-teal only, {CARD_END}',
        'mission summary picture (16:9, no key)', '—', '384 × 216 w', '`plate <src> summary.png 0 768 384 64`',
        'the Bat Mother with her wings spread before the five towers, the stream of bats behind her, three fire bowls burning, amber light from the left under blue-teal',
        'low'),
])

PALM = 'tall sugar palms with thin straight trunks and round heads of stiff fan leaves'

BANK = ('The Riverbank (3 screens)', [
    job('pb-river-far', R21, True,
        far_layer(
            f'the far side of a wide river valley in the dry season seen from the near bank: a long level line of low river bank with reeds, behind it flat gold stubble fields and squares of green rice, lines and loose groups of {PALM}, a few low islands of trees with tiny thatched roofs, two far hay ricks, and at the far right end {HILL}, everything in three depths of pale gold-green and blue-grey, the farthest palest',
            L_RIVER, 'only one hill, '),
        'far strip of the Riverbank, `once` (21:9, magenta)', '0.12', '504 × about 110 w, its foot on row 170',
        '`key 0.3214`, haze 0.35 toward `#c8d0b8`; the hill sits over the zone\'s last screen',
        'a level valley of stubble fields and sugar palms beyond the river, and at the right the hill with five towers on its top and the stair\'s pale line up its side: where the road is going',
        'medium (the hill, its five towers and the stair line must come once and small)'),
    job('pb-river-mid', R21, True,
        mid_layer(f'a group of five {PALM} of different heights with two bamboo sap tubes hanging under one crown; a big round clump of tall feathery bamboo; a thatched wooden Khmer stilt house on tall posts with a steep roof, closed plank shutters and a plank stair; a tall cone-shaped rice-straw hay rick built round a pole; a huge old rain tree with a wide flat crown and a small wooden spirit house on a post under it',
                  'weathered timber, pale straw, thatch and dusty leaves', L_RIVER),
        'middle layer (21:9, magenta)', '0.25', 'palms 150 w tall, bamboo 110, house 80, hay rick 60, rain tree 130',
        '`key 0.3214`, `pieces` into 5, `place` over 760 w with gaps, haze 0.3 toward `#c8d0b8`; the river\'s back sheet lies behind their feet',
        'five pieces standing apart: sugar palms with sap tubes, a bamboo clump, a stilt house, a hay rick, a rain tree with a spirit house',
        'low'),
    job('pb-river-near', R21, True,
        near_layer(
            'a fisherman\'s lean-to, a small thatch roof on four bamboo posts over a plank bench with two solid lidded fish baskets; a row of three tall sugar palms with rough ringed trunks; a wooden Khmer ox-cart with two very tall spoked wheels, a long curved upswept pole and no oxen, loaded with long bamboo poles; a bamboo drying rack of thick poles with six split fish hung on it in a row; a small wooden Khmer spirit house on a post with lit incense sticks and an orange marigold garland; a long dugout canoe pulled up on two logs with a paddle and a bamboo punt pole',
            'weathered grey-brown wood, golden-tan bamboo, pale straw and dusty leaves', L_RIVER),
        'near layer (21:9, magenta)', '0.45', 'on a 900 w strip: lean-to 60 w tall, palms 120, ox-cart 40, drying rack 36, spirit house 34, canoe 16',
        '`key 0.3214`, `pieces`, `place … 900 187 \'#c8d0b8\' 0.2 48`',
        'six river-side pieces: a fisherman\'s lean-to, three sugar palms, an ox-cart of bamboo poles, a fish-drying rack, a spirit house with incense, a canoe on logs',
        'low'),
    job('pb-waterwheel', R16, True,
        f'pixel art sheet of 2 separate large game set piece sprites of a Khmer bamboo river water wheel, straight side view, standing apart with a wide gap of flat magenta between them, each whole and complete inside the picture and {DRY}: on the left the wheel alone seen exactly face-on as a flat round disc, a hub of thick wood, twelve thick straight bamboo spokes with wide gaps of flat magenta between them, a rim of two bamboo hoops and twelve short bamboo water tubes tied slanting round the rim; on the right its frame seen from the side, two tall A-frames of thick bamboo poles with a wooden axle beam across their tops and a long split-bamboo water trough running off level to the right on three forked posts; golden-tan and grey bamboo and dark rope lit by {L_RIVER}, thick poles with wide gaps and no fine lattice, no water, {NOS}',
        'the river\'s landmark, `once`, behind wave 2 of the Riverbank: the wheel turns in code in front of its frame (16:9, magenta)', '0.45', 'wheel 96 w across; frame 110 × 100 w, trough 80 w long',
        '`key 0.2`, `pieces`; the wheel is turned about its hub in code; `pb-fx-water` drops fall from its tubes',
        'a twelve-spoke bamboo water wheel face-on by itself, and its A-frame stand with an axle and a long trough from the side',
        'medium (spokes can come as a fine lattice; the wheel must come round and whole)'),
    job('pb-river-front', R21, True,
        front_layer(
            'five separate pieces and nothing else, the last one well clear of the right edge of the picture: a tall clump of river reeds with brown seed heads; a spray of elephant grass with pale plumes; the long low curved bow of a wooden dugout canoe seen exactly from the side, a long wooden shape pointing to the left with a coiled rope in it; three big round lotus leaves on stalks with one closed cream-yellow bud; a leaning bamboo mooring pole with a knot of rope',
            'deep olive and slate-green', 'a thin warm gold rim of light', 'warm clear afternoon sunlight from the upper left'),
        'foreground front layer (21:9, magenta)', '1.3', 'pieces 30–66 w tall, all below row 150',
        '`key 0.3214`, `pieces`, gaps of 200 w or more',
        'reeds, elephant grass, a canoe\'s bow, lotus leaves with a cream-yellow bud, a mooring pole; dark with a gold rim on the left',
        'medium'),
    blocks_job(
        'bank',
        'the Riverbank\'s whole ground in one painting: the sand bar, the creek mouth\'s two sides, the middle bank, the high bank and the bridge\'s head (16:9, magenta)',
        'six pieces of one river bank: a rounded square block of banded ochre clay in a rim of clods and cobbles, a square frame of it round a hole, a bar, a small block, a strip of dry grass on trodden sand, a strip of clay teeth and roots',
        'the first zone\'s whole ground; a river bank wants to come as a rounded slope or as a scene with water'),
    job('pb-trunk-bridge', R16, True,
        f'pixel art game set piece sprite, straight side view at eye level, one single dead fallen sugar palm trunk and nothing else, no standing tree: a long straight rough ringed grey-brown palm trunk lying perfectly horizontal as a foot bridge, its top one straight level walkable line from end to end worn pale by feet, its left end a torn root ball of dry earth and roots with no leaves on it, its right end the broken crown with three dead fan leaves hanging down limp, dry tan and grey-brown and not green, two short forked props of driftwood under it near its ends, the space under the trunk between the props flat magenta, whole and complete inside the picture with a wide margin of flat magenta on every side, lit by {L_RIVER}, {DRY}, no green leaves, no palm crown standing up, {NOS}',
        'the crossing of the creek mouth in the Riverbank: walked over at +16 w, the creek waded under it (16:9, magenta)', '1.0', 'about 84 × 30 w: the trunk 10 w thick, its top 64 w long between the root ball and the crown',
        '`key 0.2`; a platform one block over the sand bar',
        'a fallen sugar palm trunk lying level on two forked props, a root ball at the left end and a dry crown at the right, open under it',
        'medium (a trunk can come slanting or curved)'),
    job('pb-tile-bank-dress', R16, True,
        loose_dress('small things fishermen leave by a river in the dry season',
              'a heap of river mussel shells, a solid lidded fish basket with a carrying pole, a clay cooking pot on three stones with cold ash, a bundle of cut reeds tied with straw, a short bamboo mooring stake with a rope knot, a clump of dry gold-green grass, a wooden paddle standing upright, a turtle shell lying empty, a small heap of driftwood, a row of three clay fishing weights on a cord, a low termite mound with grass on it, a clump of small river reeds',
              'bank', 'the basket a solid shape with no see-through weaving, '),
        'small things set on the bank\'s tiles so no run looks bare (16:9, magenta)', '1.0', '8–24 w each',
        '`key 0.1`, `pieces`',
        'twelve small river-bank things: shells, a fish basket, a cooking pot, reeds, a mooring stake, grass, a paddle, a turtle shell, driftwood, fishing weights, a termite mound, small reeds',
        'low'),
])

BAMBOO = 'golden-tan and weathered grey bamboo and dark tan rope'

BRIDGE = ('The Sangker Bridge (2 screens, walked and fought on)', [
    job('pb-bridge-far', R21, True,
        far_layer(
            f'against a flat solid magenta sky with no clouds, a long strip of far land seen from the side in the afternoon: a long low bank of ochre clay with reeds and a row of {PALM}, a few thatched stilt houses under mango trees, and rising behind them at the right the foot and the lower half of a steep limestone hill covered in dry forest with pale grey cliffs, a long straight stone stairway climbing it between two stone rails from a small stone gate at its foot and running out of the top of the picture, the hill\'s top is not in the picture, everything in three depths of gold-green and blue-grey, the farthest palest',
            L_RIVER, 'only one hill and one stairway, no towers, no river, no water, no clouds, no haze, '),
        'far strip of the bridge crossing, `once`: the hill\'s foot and the stair come nearer as the bridge is walked (21:9, magenta)', '0.2', '504 × about 150 w, its foot on row 176',
        '`key 0.3214`, haze 0.3 toward `#c8d0b8`',
        'the far bank with palms and stilt houses, and the hill\'s lower half rising out of the picture with the long stair climbing it from a small gate',
        'medium'),
    blocks_job(
        'bridge',
        'the bamboo bridge\'s whole ground in one painting: every span, the fishermen\'s stage, the low span, the legs that go down into the river and the piers (16:9, magenta)',
        'six pieces of one bamboo bridge: a closed square bay of upright poles in a rim of lashed pole bundles, an open bay of the same bundles and pole pairs round a hole, a level span, a small block of pole ends, a strip of crosswise split-bamboo slats, a strip of pole ends with baskets, gourds and a lantern hanging',
        'a new kind of ground for the game and not a solid one; bamboo wants to come as a lattice, a ladder or a solid wall, and the open bay must come open'),
    job('pb-bridge-stage', R16, True,
        f'pixel art game set piece sprite, straight side view at eye level, the back of a fishermen\'s stage on a bamboo river bridge, whole and complete inside the picture, standing on one flat foot line: a long lean-to roof of grey-brown palm thatch on five thick bamboo posts, open at the front, under it a plank bench, three big solid lidded fish baskets, a rack of four long bamboo fishing poles standing upright, a row of split fish drying on one pole, a clay water jar and an unlit tin lantern hanging from the roof pole, at its right end a short bamboo look-out post with one cross perch near its top, {BAMBOO}, grey-brown thatch and clay lit by {L_RIVER}, {joins("bridge", "it stands on")}, flat magenta between the posts, solid baskets with no see-through weaving, no nets, no people, no water, {NOS_END}',
        'set piece, `once`: stands along the back edge of the fishermen\'s stage behind wave 1 of the bridge (16:9, magenta)', '1.0, behind the fighters', 'about 200 × 60 w; the look-out post 70 w tall',
        '`key 0.2`; the look-out\'s perch is a platform two blocks over the deck',
        'a long thatch lean-to on bamboo posts with fish baskets, fishing poles, drying fish, a jar and a lantern, and a look-out post at its right end',
        'medium'),
    job('pb-bridge-heads', R16, True,
        f'pixel art sheet of 2 separate large game set piece sprites of the two ends of a bamboo river bridge, each seen exactly from the side at eye level as a flat edge-on profile, the floor not visible and drawn only as one thin level line, standing apart with a wide gap of flat magenta between them, each whole and complete on its own flat foot line and {DRY}: on the left a raider toll bar, one long heavy bamboo pole lying level across the way on a forked post with a big stone tied to its short end, and behind it the bridge\'s near head, a tall gate frame of two thick bamboo posts and a cross pole with a bundle of dry palm leaves tied to its top, a clay jar and a pile of three plain sacks; on the right the bridge\'s far head, a short ramp of split bamboo seen edge-on as one thin sloping line between two posts, with an unlit tin lantern on one post and a small wooden spirit house on the other; {BAMBOO} lit by {L_RIVER}, {joins("bridge", "they join")}, flat magenta between the posts, plain sacks with no labels and no letters, no cloth on the frame, {NOS_END}',
        'set pieces, `once` each: where the bridge leaves the Riverbank and where it lands at the stair\'s foot (16:9, magenta)', '1.0', 'near head about 60 × 70 w; far head about 70 × 50 w',
        '`key 0.2`, `pieces`',
        'the bridge\'s near head with a bamboo gate frame and a raider toll bar; its far head with a short ramp, a lantern and a spirit house',
        'low'),
    # "long thin" and "small in the frame" painted each state as one thin pole, and "hanging from their
    # outer ends" left the halves lying level
    job('pb-bridge-span-break', R16, True,
        f'pixel art sheet of 3 separate game sprites of a bamboo bridge deck span, each seen exactly from the side at eye level as a flat edge-on profile, three different objects in one row from left to right, each about a third of the picture\'s width with gaps of flat magenta between them and a wide margin of flat magenta above and below, nothing under any of them, no ground strip: left, a whole bridge span, a short thick deck span only three times as wide as it is tall, lying level, a row of round split-bamboo slat ends along its top over a bundle of three thick lashed bamboo poles under them; middle, a sagging bridge span, the same short thick span bent down in a shallow V with a crack at its middle and three slats sprung loose; right, a broken bridge span, the same span snapped in two at its middle, its two halves hanging straight down side by side, each half as tall as the span is wide, with four loose slats falling between them; {BAMBOO} lit by {L_RIVER}, {joins("bridge")}, no upright poles, no posts, no frames, no water, {NOS_END}',
        'the span that gives way on the bridge: it sags when stood on and drops a moment later, 3 states (16:9, magenta)', '1.0', '32 × 12 w whole; 32 × 40 w broken',
        '`key 0.2`, `pieces`; the engine\'s `crumble` with these three pictures',
        'one short thick two-block span of bamboo deck, slat ends over three lashed poles: whole, sagging in a V, and broken with its two halves hanging straight down',
        'medium (three states can come as three different things)'),
    job('pb-boats', R16, True,
        f'pixel art sheet of 3 separate game boat sprites, each seen exactly from the side at eye level as a flat edge-on profile, the decks and the insides of the hulls not visible, one above the other with wide gaps of flat magenta, each whole and complete with its bow to the right and cut off flat along its waterline at the bottom with no water painted: a broad flat-bottomed river sand barge, a long low hull of grey planks with a straight level top edge from end to end and a low heap of pale sand showing above it at the stern; a long narrow dugout canoe, a low curved wooden hull with one paddle and a solid lidded fish basket showing above its edge; a small bamboo raft seen edge-on, one thin flat level bar of thick bamboo with three rope lashings and the round end of a cross pole at each end; weathered grey-brown wood and golden-tan bamboo lit by {L_RIVER}, the top of each one straight level walkable line, plain bows with no face and no eyes painted on them, no crew, no sail, no flag, no engine, {NOS}',
        'what floats under the bridge: the moored sand barge that is a step down to the loot and back up, a canoe, and the raft that crosses the pulled-down span (16:9, magenta)', '1.0', 'barge about 56 × 14 w with a level deck 48 w long; canoe 44 × 8 w; raft 32 × 6 w',
        '`purekey`, `key 0.12`, `pieces`; each bobs 1 w on the river\'s level in code',
        'a flat sand barge with a level deck, a dugout canoe, a small bamboo raft; nobody on them, cut at the waterline',
        'medium (a bow can come with eyes painted on it)'),
    job('pb-tile-bridge-dress', R16, True,
        loose_dress('small things fishermen leave on a Khmer river bridge',
              'a solid lidded fish basket, a coil of thick rope, a short stack of spare split-bamboo slats, a clay water jar with a coconut-shell dipper, a bundle of three bamboo fishing poles lying level, a wooden mallet and four bamboo pegs, a split fish drying on a slat, a small clay charcoal stove, an unlit tin lantern standing, a pair of sandals, a heap of rice husks, a bamboo mooring cleat with a rope end',
              'bridge', 'the basket a solid shape with no see-through weaving, '),
        'small things set on the bridge\'s deck (16:9, magenta)', '1.0', '6–20 w each',
        '`key 0.1`, `pieces`',
        'twelve small bridge things: a fish basket, rope, spare slats, a water jar, fishing poles, a mallet and pegs, a drying fish, a stove, a lantern, sandals, husks, a cleat',
        'low'),
])
