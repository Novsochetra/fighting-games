# breakables, hiding obstacles, effects, life, loot, mocks, the hoist, raiders, the boss, the end door
from bs_common import BLACK, KEYTAIL, LIGHT, SHADE, STONE, group, job

SHEET = 'pixel art sheet of separate game sprites, straight side view, '
STATES = 'the same width and the same flat foot line in all three, no flames painted, no glow, '
FRAGILE = 'breakables, 2 states (16:9, magenta)'

group('Breakables and hazards')

job(
    'bs-breakables-crates', 'w', True,
    SHEET + 'two rows: top row a roped raider plank crate, a canvas supply bundle tied with rope, and a '
    'bigger plank crate packed with straw for hauling a stone carving; bottom row the same crate smashed '
    'into splintered planks, the same bundle burst open with rice spilled, and the same big crate broken '
    'open with one carved stone lotus block of ' + STONE + ' left standing whole in the straw; weathered '
    'wood, tan canvas and rope, ' + LIGHT['all'] + ', no flames painted, no glow, ' + KEYTAIL,
    use=FRAGILE, par='1.0', size='crate 40 × 40 s, bundle 48 × 40 s, carving crate 56 × 52 s',
    cut='`key 0.12`, `pieces`',
    shows='a crate, a supply bundle and a carving crate, whole and smashed; the carving itself stays whole',
    risk='low',
)

job(
    'bs-breakables-jars', 'w', True,
    SHEET + 'two rows: top row a tall clay water jar, a round clay oil jar with a wax-sealed lid, and a '
    'raider iron fire basket on three legs full of orange coals; bottom row the same water jar in shards '
    'with a small puddle, the same oil jar broken with a dark pool of spilled oil, and the same fire '
    'basket knocked over with coals and ash spilled; red-brown clay, rusty iron and orange coals, '
    + LIGHT['all'] + ', no flames painted, no glow painted around them, ' + KEYTAIL,
    use=FRAGILE + '; the spilled oil burns for a moment (`bs-fx-firewall`)', par='1.0',
    size='water jar 28 × 48 s, oil jar 36 × 36 s, fire basket 36 × 44 s', cut='`key 0.12`, `pieces`',
    shows='a water jar, an oil jar and a fire basket, whole and broken', risk='low',
)

job(
    'bs-barricade-break', 'w', True,
    SHEET + 'the same raider siege mantlet in three states from left to right: whole, a wall of thick '
    'upright planks braced with timber on two small solid plank wheels, with iron bands, two narrow arrow '
    'slits and rice sacks at its foot; damaged, the same mantlet leaning with planks snapped, a wheel off '
    'and sacks burst; broken, a low heap of planks, a wheel, iron bands and spilled rice; weathered timber '
    'and rusty iron, ' + LIGHT['all'] + ', ' + STATES + KEYTAIL,
    use='breakable cover in the Gate Wall\'s court and the siege yard, 3 states (16:9, magenta)', par='1.0',
    size='96 × 64 s each (48 × 32 w)', cut='`key 0.24`, `pieces`',
    shows='a wheeled plank mantlet: whole, damaged, a low heap', risk='medium',
)

job(
    'bs-siege-cart-break', 'w', True,
    SHEET + 'the same heavy raider siege cart in three states from left to right: whole, a four-wheeled '
    'timber wagon with solid plank sides as tall as a man\'s chest and a steep plank roof covered with '
    'ox-hides, four solid plank wheels, an iron-capped log ram sticking out of its right end and crates '
    'lashed on its back; damaged, the same cart with its roof stove in, one wheel broken and the ram '
    'hanging down; wrecked, a low charred heap of planks, wheels, hide and the log; a solid mass with no '
    'gaps to see through in the first state, weathered timber, tan hide and rusty iron, ' + LIGHT['burn']
    + ', ' + STATES + KEYTAIL,
    use='the siege yard\'s big obstacle, 3 states: a Lurker hides behind it and leaps out; then it can be '
    'smashed (16:9, magenta)', par='1.0', size='whole 124 × 92 s (62 × 46 w)', cut='`key 0.3`, `pieces`',
    shows='a roofed ram cart: whole, stove in, a charred heap', risk='medium (three states can drift)',
)

job(
    'bs-hoist-load', 'w', True,
    SHEET + 'the same raider block crane in three states from left to right: loaded, a tall timber post '
    'with a braced jib arm, an iron pulley and a hand winch at its foot, and one carved stone block with a '
    'lotus rosette hanging high on a heavy chain; dropped, the same crane with the chain run out and the '
    'same block standing whole on the ground under the arm; broken, the same crane with its jib arm '
    'snapped and lying across the whole block; the block of ' + STONE + ', weathered timber and rusty '
    'iron, ' + LIGHT['burn'] + ', ' + STATES + 'no nets, ' + KEYTAIL,
    use='hazard in the siege yard, 3 states: a blow to the winch drops the block on whoever stands under '
    'it (16:9, magenta)', par='1.0', size='post 80 × 150 s (40 × 75 w), block 40 × 40 s',
    cut='`key 0.24`, `pieces`', shows='a block crane with a hanging carving: loaded, dropped, broken; the '
    'carving stays whole', risk='medium',
)

group(
    'Hiding obstacles',
    'Each at least 36 w tall and 30 w wide: a raider crouches behind it and leaps out (`hideIn`).',
)

HIDE = (
    'pixel art sheet of 3 separate big game obstacle sprites, straight side view, standing far apart on one '
    'flat foot line with wide gaps of flat magenta between them, each one a solid mass as tall as a standing '
    'man\'s chest and wider than a man is tall, big enough for a man to crouch hidden behind it, solid '
    'shapes with no holes and no gaps to see through: '
)
HIDE_USE = '; a Lurker waits behind each and leaps out; never broken (16:9, magenta)'

job(
    'bs-hide-stone', 'w', True,
    HIDE + 'a toppled kneeling stone guardian statue lying on its side on its broken plinth, a big rounded '
    'body with a simple round lion-like head worn smooth; a fallen stone pediment standing on its long '
    'edge and leaning against two blocks, a big triangular gable slab with corners that curl up like flames '
    'and a face of deep leaf scroll carving; a neat stack of six big carved stone blocks, three courses of '
    'two, roped and wedged on timber skids for hauling, with lotus rosettes and leaf scrolls on their '
    'faces; all of ' + STONE + ', ' + SHADE + ', ' + LIGHT['all'] + ', no fine faces, no figures in the '
    'carving, ' + KEYTAIL,
    use='the toppled guardian (Gate Wall, and cover in the court), the fallen pediment (Gate Wall\'s court, '
    'and cover in the court), the block stack (Burning Galleries)' + HIDE_USE, par='1.0',
    size='statue 88 × 76 s, pediment 116 × 84 s, block stack 76 × 88 s',
    cut='`purekey`, `key 0.3`, `pieces`; tint the stack 15 % toward soot for the galleries',
    shows='a toppled guardian statue, a fallen flame-cornered pediment, a roped stack of carved blocks',
    risk='high (three big pieces in the stone colour the key may cut)',
    twin='three big pieces of rose-red stone on magenta, and two of them cover in the boss fight',
)

job(
    'bs-hide-field', 'w', True,
    HIDE + 'an overturned ox-cart lying on its side, its plank bed standing up like a wall, one big solid '
    'plank wheel in the air, a broken shaft and spilled rice sacks; a wooden moat boat hauled out of the '
    'water and turned on its side against two short posts, its curved plank hull facing us like a wall, '
    'with a coil of rope and a pole; a tall round rice straw stack built round a pole with a wooden rake '
    'leaning on it; weathered wood, tan sacking and gold straw, ' + LIGHT['moat'] + ', no animals, '
    + KEYTAIL,
    use='the overturned ox-cart and the straw stack (the dike), the beached boat (the far causeway)'
    + HIDE_USE, par='1.0', size='ox-cart 112 × 76 s, boat 132 × 74 s, straw stack 84 × 96 s',
    cut='`key 0.3`, `pieces`', shows='an overturned ox-cart, a boat on its side, a rice straw stack',
    risk='medium',
)

job(
    'bs-hide-camp', 'w', True,
    HIDE + 'a wide low stone offering shrine, a square shrine house with a flame-cornered gable and a '
    'closed carved door standing on a wide stepped stone pedestal, with marigold garlands and candle '
    'stubs on its steps; a stack of big plank crates packed for hauling, two crates wide and two '
    'high, roped, with straw sticking out and a carved stone lotus block showing between the planks of '
    'one; a giant round-bellied stone urn as wide as it is tall, with a stone lid and one carved band of '
    'lotus petals, on a low plinth; the stone ' + STONE + ', ' + SHADE + ', ' + LIGHT['terrace'] + ', no flames painted, no fine '
    'faces, no figures in the carving, ' + KEYTAIL,
    use='the offering shrine and the giant urn (Library Terraces), the crate stack (the library court and '
    'the hoist\'s foot)' + HIDE_USE, par='1.0', size='shrine 68 × 100 s, crate stack 88 × 88 s, urn 72 × 84 s',
    cut='`purekey`, `key 0.3`, `pieces`', shows='an offering shrine on a pedestal, a stack of carving '
    'crates, a giant stone urn', risk='medium (rose stone on magenta)',
)

group('Effects (keyed)')

FX = 'pixel art sheet of separate small game effect sprites, side view, '
FXTAIL = 'hard pixel edges, no people, no text, no pink, no purple, dark outlines'

job(
    'bs-fx-debris', 'w', True,
    'pixel art sheet of separate small game debris sprites for things breaking, side view, two rows: wood '
    'splinters, a broken plank with a nail, a frayed rope end, three chips of ' + STONE + ', the '
    'corner of a carved block of the same stone, three curved clay shards, a torn scrap of canvas, a '
    'charred plank end, a spray of white rice grains, a bent iron band, two broken chain links, a clay fire '
    'pot shard with a smouldering rope wick and no flame; warm browns, tan, fired-clay red and rust with '
    'warm red-gold light from the right on each, no text, no pink, no purple, clear readable details, dark '
    'outlines',
    use='bits that fly when a thing breaks (16:9, magenta)', par='1.0', size='6–20 s each',
    cut='`key 0.06`, `pieces`', shows='splinters, plank, rope end, rose stone chips, clay shards, canvas, a '
    'charred end, rice, iron band, chain links, a pot shard', risk='low',
)

job(
    'bs-fx-falling', 'w', True,
    'pixel art sheet of separate game effect sprites of things that fall in a burning ruin, side view, each '
    'whole and complete: a long charred roof beam with dull red glowing cracks and no flames, lying level; '
    'the same kind of beam broken in two pieces; a corbelled roof stone with a curved edge; a cluster of '
    'three clay roof tiles; a square stone block; a low wide puff of tan dust; a tall puff of tan dust; a '
    'flat oval dark shadow as it lies on the ground; charred brown-grey wood, fired-clay red stone and tan '
    'dust with hot orange firelight from the lower right on each, no flames painted, ' + FXTAIL,
    use='what falls from the gallery roof and down the hoist shaft, with its warnings (16:9, magenta)',
    par='1.0', size='beam 96 × 16 s, roof stone 40 × 28 s, block 32 s, puffs 32–64 s',
    cut='`key 0.12`, `pieces`; `bs-fx-flame-small` rides on the beam as it falls',
    shows='a charred beam whole and broken, a roof stone, tiles, a block, two dust puffs, a ground shadow',
    risk='low',
)

job(
    'bs-fx-dust', 'w', True,
    FX + 'dust and ash: a small footstep puff, a low wide landing burst, a long low rolling cloud of rubble '
    'dust, a sudden burst of dust, pebbles and straw thrown up as someone leaps out from behind cover, a '
    'small puff with stone chips, a rising column of pale dust from a fallen block, a cloud of grey ash '
    'with a few dull red sparks in it, a long low skid streak; tan and warm grey-brown with warm red-gold '
    'light from the right on their right sides, ' + FXTAIL,
    use='dust of landings, rubble, the hoist, and the burst when a hidden raider leaps out (16:9, magenta)',
    par='1.0', size='puffs 16–48 s, rolling cloud 96 × 32 s, ambush burst 64 × 48 s',
    cut='`key 0.14`, `pieces`', shows='footstep puff, landing burst, rubble cloud, the ambush burst, chip '
    'puff, dust column, ash cloud, skid streak', risk='low',
)

job(
    'bs-fx-fire-arrows', 'w', True,
    'pixel art sheet of separate game projectile sprites, side view, each whole and complete: a fire arrow '
    'flying level to the right with a rag-wrapped head; the same arrow pointing steeply down to the right; '
    'the same arrow stuck in the ground at an angle; a round clay fire pot with a rope wick; the same pot '
    'tilted as it flies; a burst of clay shards and dark oil drops; a long heavy ballista bolt with an iron '
    'head flying level to the right; the same bolt stuck in the ground at an angle; a small dark pool of '
    'spilled oil as it lies on the ground; brown wood, red-brown clay and rusty iron with warm red-gold '
    'light from the right on each, no flames painted, no glow, no trails, ' + FXTAIL,
    use='what the raiders shoot and throw: fire arrows from the walls, fire pots, the siege throne\'s bolts '
    '(16:9, magenta)', par='1.0', size='arrow 32 × 6 s, pot 14 × 14 s, bolt 64 × 8 s, oil pool 40 × 8 s',
    cut='`key 0.1`, `pieces`; the flame on each head is `bs-fx-flame-small`',
    shows='a fire arrow level, diving and stuck; a fire pot still and flying; shards; a ballista bolt '
    'flying and stuck; an oil pool', risk='low',
)

job(
    'bs-fx-boss', 'w', True,
    'pixel art sheet of separate game effect sprites for a warlord boss, side view: a wide crescent slash '
    'arc of a great axe in cream and gold, a full ring of gold and orange streaks as a weapon whirled on a '
    'chain leaves, three curved shock lines of a struck war drum spreading to the right, a low wide burst '
    'of tan dust and stone chips from a heavy landing, a long low trail of wheel dust behind a rolling '
    'wagon, a row of dark scorch marks as they lie on a floor, a flat oval dark shadow as it lies on the '
    'ground, a wide flat dark shadow shaped like a wagon as it lies on the ground, the streaks brightest '
    'at their right ends as lit by a low sun on the right, no person, no wagon, no weapon, ' + FXTAIL,
    use='the Ash King\'s effects, each drawn over or beside his body in code, never painted on it (16:9, '
    'magenta)', par='1.0',
    size='slash arc 120 × 96 s, whirl ring 140 × 140 s, drum waves 80 × 96, landing dust 128 × 40, wheel '
    'dust 120 × 32, shadows 120 × 16', cut='`key 0.2`, `pieces`',
    shows='an axe arc, a chain whirl ring, drum shock lines, landing dust, wheel dust, scorch marks, an '
    'oval shadow, a wagon-shaped shadow', risk='medium',
)

job(
    'bs-fx-petals-ash', 'w', True,
    FX + 'small light things that drift on the air, many of each: grey ash flakes of four sizes, curled '
    'burnt leaf scraps with a dull red edge, orange marigold petals, whole white frangipani flowers with '
    'gold centres and single white petals, dry gold leaves, thin strips of sugar palm leaf, a small pale '
    'brown feather, two loose clusters of ash and leaves; each with warm red-gold light from the right, '
    'no glow, ' + FXTAIL,
    use='what the air carries: ash over the Burning Galleries, petals on the Terraces and at the end '
    '(16:9, magenta)', par='0.6–1.3', size='4–12 s each, clusters 32 s',
    cut='`purekey`, `key 0.06`, `pieces`; check the white petals for a pink fringe',
    shows='ash flakes, burnt leaf scraps, marigold petals, white frangipani, gold leaves, palm strips, a '
    'feather', risk='medium (white and grey on magenta)',
)

job(
    'bs-fx-water', 'w', True,
    FX + 'still moat water disturbed: a tall splash crown, a small splash, three ripple rings seen from the '
    'side as flat ovals of different widths, a low pale teal wake line as a boat leaves, an arc of flying drops, a '
    'ring of bubbles, a short gush of water pouring off an edge; deep teal and blue-green water with '
    'red-gold highlights of dawn light from the right, no white, ' + FXTAIL,
    use='splashes, ripples and wakes on the moat (16:9, magenta)', par='1.0',
    size='splash 48 × 64 s, ripples 24–64 × 8 s, wake 64 × 12 s', cut='`purekey`, `key 0.12`, `pieces`',
    shows='a tall and a small splash, three ripple rings, a wake line, drops, bubbles, a gush off an edge',
    risk='medium',
)

group('Fire, light and mist (on black, additive)')

FRAMES = (
    'pixel art sprite sheet on a flat solid pure black #000000 background, 4 frames in one row, evenly '
    'spaced, not touching, '
)
ONBLACK = 'pixel art sheet of separate game light effect sprites ' + BLACK + ': '
GLOWTAIL = 'only light and no objects, orange, amber and gold only, no pink, no purple, no text, no outlines'

job(
    'bs-fx-flame-small', 'u', False,
    FRAMES + 'the same small torch flame in every frame, each frame a different flicker shape: frame 1 '
    'upright, frame 2 leaning to the left, frame 3 tall and split in two tongues, frame 4 low and wide '
    'with two sparks, every flame leaning a little to the left as the air drifts from the right, a gold '
    'core, an orange body and a red-orange tip with hard pixel edges, the light of each brightest at its '
    'core, same size cells, flat bottom on one line, only flame, no torch, no bowl, no smoke, no pink, no '
    'purple, no text, no outlines',
    use='additive: the flame of every torch, fire niche, lamp, fire arrow and fire pot, a four-frame '
    'flicker (21:9, black)', par='1.0', size='4 cells of 16 × 24 s', cut='scale 0.06, no key, cut in '
    'fourths', shows='the same small flame in four flicker shapes, leaning left', risk='low (it passed on '
    'Preah Vihear)',
)

job(
    'bs-fx-flame-big', 'u', False,
    FRAMES + 'the same big blaze in every frame, a fire as wide as a cart and as tall as a man, each frame '
    'a different shape of the blaze: frame 1 three tall tongues, frame 2 the tongues leaning to the left, '
    'frame 3 one tall tongue and two low ones with loose sparks above, frame 4 low and wide with a rolling '
    'top, a white-gold core, gold and orange bodies and red-orange tips with hard pixel edges, the light '
    'brightest at the base, same size cells, flat bottom on one line, only flame, no wood, no smoke, no '
    'pink, no purple, no text, no outlines',
    use='additive: the big fires of the Burning Galleries, the fire baskets of the court, the siege throne '
    'burning (21:9, black)', par='0.45–1.0', size='4 cells of 96 × 96 s', cut='scale 0.25, no key, cut in '
    'fourths', shows='the same big blaze in four shapes, leaning left', risk='medium',
)

job(
    'bs-fx-firewall', 'u', False,
    'pixel art game effect strip on a flat solid pure black #000000 background, one long low wall of flames '
    'that runs level across the full width from the left edge to the right edge along the bottom of the '
    'picture: a ragged row of flame tongues of different heights leaning a little to the left, the tallest '
    'reaching a third of the height of the picture, white-gold cores, orange bodies and red-orange tips '
    'with a few loose sparks above, hard pixel edges, the light brightest along the base, a flat bottom on '
    'one line, the same all along so its left end matches its right end and it tiles sideways with a '
    'seamless edge, only flame, the upper two thirds of the picture pure black, no smoke, no objects, no '
    'ground, no pink, no purple, no text, no outlines',
    use='additive: fire along the gallery roof and under the hanging decks, burning oil on the ground, the '
    'Ash King\'s fire lines (21:9, black)', par='1.0', size='504 × about 60 w, cut to a 128 w repeat',
    cut='scale 0.3214, no key, `overlap` the ends; two rows of it offset give a flicker',
    shows='a low ragged row of flames across the full width that tiles', risk='medium',
)

job(
    'bs-fx-embers', 'w', False,
    'pixel art sheet of separate game spark effect sprites on a flat solid pure black #000000 background, '
    'evenly spaced, not touching: a tall rising stream of orange sparks that thins toward the top, a wide '
    'loose drift of sparks, a tight round burst of sparks, a swirl of sparks, a wide curtain of slowly '
    'falling embers, single sparks in three sizes, a spark with a short tail, a low flat oval bed of '
    'glowing embers, each spark a hard bright pixel cluster with a gold core and an orange edge, the '
    'streams brighter on their right sides as lit from the right, only sparks, no smoke, no objects, no '
    'pink, no purple, no text, no outlines',
    use='additive: sparks rising from every fire, embers falling in the galleries and the court; more of '
    'them zone by zone (16:9, black)', par='0.6–1.3', size='stream 32 × 120 s, drift 96 × 64 s, burst 48 s, '
    'curtain 128 × 96 s, sparks 2–6 s', cut='scale 0.25, no key, `pieces` by brightness',
    shows='a rising spark stream, a drift, a burst, a swirl, a falling curtain, single sparks, an ember bed',
    risk='low',
)

job(
    'bs-fx-glow', 'w', False,
    ONBLACK + 'a round halo of orange torch glow brightest in its centre, a bigger softer halo of amber, a '
    'wide flat oval pool of orange firelight as it lies on a floor, a tall narrow wavering streak of gold '
    'as a torch is reflected in still water, a square patch of orange glow crossed by four upright dark '
    'bars as fire shows through a stone window, a low wide dome of red-orange glow as a fire behind a wall, '
    'a wide soft billow of ember-orange as smoke is lit from below, a small candle halo, each glow a little '
    'brighter on its right side as lit from the right, ' + GLOWTAIL,
    use='additive at 0.3–0.6: halos on every flame, firelight on floors, torch reflections on the moat, '
    'fire behind the gallery\'s windows, lit smoke (16:9, black)', par='as the thing it lights',
    size='halos 32 and 64 w, floor pool 96 × 16 w, reflection 8 × 48 w, window 16 × 16 w, dome 120 × 50 w, '
    'billow 120 × 60 w', cut='scale 0.28, no key, `pieces` by brightness',
    shows='two halos, a floor pool, a water reflection, a barred window glow, a glow dome, a lit smoke '
    'billow, a candle halo', risk='medium',
)

job(
    'bs-fx-light', 'w', False,
    ONBLACK + 'a very long wide shaft of gold dawn sunlight slanting gently down from the upper right to '
    'the lower left, almost level, a second narrower shaft at the same slant, a big filled round disc of '
    'white-gold glow that is brightest in its centre, a wide low half-disc of gold glow as it sits on a '
    'horizon, a small sharp four-point sparkle, a long thin level streak of gold light as it lies along '
    'the top of a stone edge, a flat oval patch of warm gold light as it falls on the ground through a '
    'doorway, each lit from the right, ' + GLOWTAIL,
    use='additive at 0.25–0.4: low shafts through the gate doorways and between the towers, the sun\'s '
    'halo, rim streaks on stone (16:9, black)', par='0.3–0.45 for shafts',
    size='shafts 200 × 60–90 w, disc 64 w, half-disc 120 × 40 w, sparkle 8 w, streak 60 × 4 w, patch '
    '60 × 14 w', cut='scale 0.28, no key, `pieces` by brightness',
    shows='two long low shafts from the upper right, a glow disc, a horizon half-disc, a sparkle, a rim '
    'streak, a doorway patch', risk='low (it passed on Preah Vihear)',
)

job(
    'bs-fx-mist', 'u', False,
    'pixel art game effect strip on a flat solid pure black #000000 background, one long low bank of '
    'morning mist as it lies on still water, running level across the full width from the left edge to the '
    'right edge along the bottom of the picture: soft rolling puffs with a ragged top drawn in a few '
    'dithered bands that fade into the black, pale teal-white with a warm red-gold tint on the right side '
    'of every puff as lit by the first dawn light from the right, three thin wisps lifting off its top, '
    'the same all along so its left end matches its right end and it tiles sideways, the upper half of the '
    'picture pure black, only mist, no water, no objects, no pink, no purple, no text, no outlines',
    use='additive at 0.3–0.5: mist on the moat before sunrise, thinning as the causeway is crossed; a thin '
    'band of it over the rice below the terrace (21:9, black)', par='0.2 behind, 1.1 in front of the water',
    size='504 × about 70 w, tiles after `overlap`', cut='scale 0.3214, no key',
    shows='a low bank of pale mist with a ragged top and a red-gold tint on the right, on black',
    risk='medium (Kulen\'s mist came as a flat band)',
)

job(
    'bs-fx-boss-light', 'w', False,
    ONBLACK + 'a full ring of fire as a burning weapon whirled on a chain leaves, a tall pillar of flame '
    'that is wide at its base, a long level lance of orange light with a white-gold core pointing to the '
    'right, a wide crescent arc of gold fire, a round burst of fire with a white-gold core and ragged '
    'orange edges, a thin ring of sparks spreading outward, a low line of small flames as a burning trail '
    'on a floor, a hot round glow disc, each a little brighter on its right side as lit from the right, '
    + GLOWTAIL,
    use='additive: the glow under the Ash King\'s keyed effects (the censer whirl, the fire pillar, the '
    'bolt\'s trail, the axe\'s arc, the fire pots\' bursts) (16:9, black)', par='1.0',
    size='ring 140 w, pillar 48 × 160 w, lance 200 × 24 w, arc 120 × 96 w, burst 96 w, trail 120 × 16 w',
    cut='scale 0.3, no key, `pieces` by brightness',
    shows='a fire ring, a flame pillar, a light lance, a fire arc, a fire burst, a spark ring, a burning '
    'trail, a hot glow disc', risk='medium',
)

job(
    'bs-fx-sunrise', 'w', False,
    ONBLACK + 'a wide fan of seven long rays of sunlight spreading up and to the left from one point at '
    'the lower right, a huge soft round bloom of white-gold, a row of three small six-sided glints on a '
    'diagonal line, a long level sweep of pale gold light, a tall soft veil of drifting gold dust motes, a '
    'large and a small four-point sparkle, a rising column of pale gold light, all of it lit from the '
    'lower right where the sun stands, only light and no objects, white-gold and pale gold only, no pink, '
    'no purple, no text, no outlines',
    use='additive: the moment the Ash King falls and the sun clears the towers: rays between the towers, '
    'the bloom on the sun, light sweeping the court (16:9, black)', par='0.03–1.0',
    size='ray fan 300 × 200 w, bloom 120 w, glints 8–16 w, sweep 300 × 30 w, veil 100 × 160 w',
    cut='scale 0.3, no key, `pieces` by brightness',
    shows='a fan of seven rays from the lower right, a sun bloom, three glints, a level sweep, a veil of '
    'gold motes, two sparkles, a light column', risk='medium',
)

group('Life')

job(
    'bs-life-kingfisher', 'u', True,
    'pixel art sprite sheet, 4 frames in one row, the same small kingfisher in every frame, straight side '
    'view facing right, a small bird with a bright teal-blue back and wings, an orange breast, a white '
    'throat and a long red-orange bill: frame 1 perched upright on the top of a short wooden post, frame 2 '
    'diving head first with wings folded back, frame 3 flying with wings raised, frame 4 flying with wings '
    'down and a small silver fish in its bill, same size in every frame, warm red-gold dawn light from the '
    'right on its head and wing edges, no text, no pink, no purple, dark outlines',
    use='life of the moat: it sits on a post, dives when the hero comes near and flies off with a fish '
    '(21:9, magenta)', par='1.0', size='4 cells, the bird about 10 w long',
    cut='`key 0.05`, cut in fourths', shows='the same teal and orange kingfisher: perched, diving, wings '
    'up, wings down with a fish', risk='low',
)

job(
    'bs-life-moat', 'w', True,
    'pixel art sheet of separate small game animal sprites of a temple moat, side view, two rows: a '
    'green-brown frog sitting; the same frog in mid leap with its legs stretched; a small turtle resting '
    'on a floating log; a silver-grey carp leaping in an arc; a carp\'s back fin cutting the surface with '
    'one ripple; three dragonflies with red-orange bodies in different wing poses; a pond heron in brown '
    'and cream standing on one leg; the same heron taking off with its wings open; a water buffalo calf '
    'standing; each with warm red-gold dawn light from the right, no bright emerald green, no text, no '
    'pink, no purple, clear readable details, dark outlines',
    use='life of the moat and the dike: frogs leap in as the hero passes, carp jump, a heron lifts off '
    '(16:9, magenta)', par='1.0–1.2', size='frog 6 s, turtle and log 24 s, carp 14 s, dragonflies 5 s, '
    'heron 22 s tall, calf 30 s', cut='`key 0.07`, `pieces`',
    shows='a frog sitting and leaping, a turtle on a log, a carp leaping, a fin, dragonflies, a pond heron '
    'standing and taking off, a buffalo calf', risk='medium (tiny things come too big)',
)

job(
    'bs-life-lotus', 'w', True,
    'pixel art sheet of separate game sprites of white water lotus plants, straight side view, two rows, '
    'each cut off flat at the water line at its bottom: top row the same white lotus flower on a stem in '
    'three states from left to right, a closed pointed bud, half open, and fully open with a gold centre; '
    'bottom row a flat round lotus leaf lying on the water, two leaves with one curled up at its rim, a '
    'tall leaf on a stem like a bowl, a brown seed pod on a stem, a clump of three leaves and two closed '
    'buds, a tuft of water reeds; pure white and cream petals with gold centres, dark olive and blue-green '
    'leaves, each with warm red-gold dawn light from the right and teal-blue shade on the left, no bright '
    'emerald green, no text, no pink, no purple, clear readable details, dark outlines',
    use='the moat\'s lotus: closed at first light, half open at the Gate Wall, open in the ending; leaves '
    'bob as a body falls in (16:9, magenta)', par='1.0', size='flowers 12 × 20 s, leaves 16–28 s wide, '
    'clump 48 × 32 s', cut='`purekey`, `key 0.09`, `pieces`',
    shows='one white lotus closed, half open and open; leaves flat, curled and standing; a seed pod; a '
    'clump; reeds', risk='high (Krea paints lotus pink, and the key cuts it)',
)

job(
    'bs-life-birds', 'w', True,
    'pixel art sheet of separate small game animal sprites, side view, three rows: top row eight small '
    'pale brown and cream doves flying to the right, each in a different wing pose, and one loose flock of '
    'five; middle row four small dark brown bats in different wing poses and two orange and gold '
    'butterflies with wings open and closed; bottom row a blue-grey tokay gecko with orange spots clinging '
    'flat to a wall, the same gecko with its head turned, and a small grey squirrel running; each with '
    'warm gold light from the right, no text, no pink, no purple, clear readable details, dark outlines',
    use='life of the walls and the terrace: bats leave the gate at first light, a gecko on the wall, '
    'butterflies at the frangipani, and doves come back over the towers when the Ash King falls (16:9, '
    'magenta)', par='0.3–1.0', size='doves 8–10 w, flock 40 w, bats 8 w, butterflies 4 w, gecko 12 w',
    cut='`key 0.08`, `pieces`', shows='eight doves and a flock, four bats, two butterflies, a gecko in '
    'two poses, a squirrel', risk='medium',
)

group('Loot and pickups')

job(
    'bs-loot', 'w', True,
    'pixel art sheet of separate small game item icons in two rows, simple bold shapes, thick dark '
    'outline, warm gold light from the right on each: top row a green coconut with a straw, a bunch of '
    'yellow bananas, a block of brown palm sugar wrapped in a palm leaf, a sugar palm fruit cut open, '
    'sticky rice in a bamboo tube, a clay cup of palm juice, a ripe gold mango, a rice cake in a banana '
    'leaf; bottom row a small bronze bell, a brass oil lamp, a string of white jasmine, a small lotus '
    'bud carved of ' + STONE + ', a bronze bowl, a tied leather coin pouch, a gold ring with an orange '
    'stone, a small bronze amulet shaped like a flame; no text, no pink, no purple',
    use='loot: health and rations (top row), treasure (bottom row); the stone lotus bud is a carving to '
    'bring back (16:9, magenta)', par='1.0', size='16 × 16 s frames, as `loot/apple.png`',
    cut='`key 0.064`, `pieces`; expect to tidy each by hand',
    shows='coconut (health), bananas, palm sugar (ration), palm fruit, bamboo rice, palm juice, mango, rice '
    'cake; bell, lamp, jasmine, the stone lotus bud, bowl, pouch, ring, flame amulet', risk='medium',
)

group('Zone mocks (composition targets, not game assets)')

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, '
    'flat with no perspective, the ground is built from square stone block tiles with clear walkable top '
    'lines at many different heights, never one flat floor, the play plane reads as a clear silhouette '
    'against a bright sky, '
)
HERO = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth '
    'of the picture tall, '
)
MOCKTAIL = (
    'no health bars, no score, no interface, no signs, no ladders, no flags, no banners, no symbols, no '
    'letters, no text, no pink, no purple, no black areas'
)
MOCK_USE = 'composition target for the {}, built as its zone map says (16:9, no key)'
MOCK_CUT = 'scale 0.28, no key; never cut pieces from it'

job(
    'bs-mock-moat', 'w', False,
    MOCK + 'the last minutes before sunrise at the moat of an ancient Khmer temple citadel: at the lower '
    'left an earth dike with ripe gold rice and an overturned ox-cart, low steps up onto a causeway of '
    'rust-red laterite blocks lined with short square stone posts with lotus-bud tops and burning torches, '
    'the causeway broken in the middle over still teal water with round lotus leaves, two stone piers '
    'standing in the water, a plank deck hanging on two chains, a plank bridge and a flat raider pole boat '
    'on the water, then the causeway again rising by steps to a gate pavilion of ' + STONE + ' with a tall '
    'pediment whose corners curl up like flames at the upper right, tall sugar palms against a deep '
    'teal-blue sky with an ember-red and gold band along the horizon on the right, torch reflections and a '
    'low mist on the water, the first red-gold light from the right with deep teal-blue shadows to the '
    'left, the causeway and the light both lead the eye to the right, ' + HERO + 'standing on the dike, '
    + MOCKTAIL,
    use=MOCK_USE.format('Moat Causeway'), par='no', size='a look only: 384 × 216 w', cut=MOCK_CUT,
    shows='the dike and the ox-cart, the causeway and its posts, the broken span with piers, a hanging '
    'deck, a bridge and a boat, the outer gate at the upper right, the hero small on the left',
    risk='high (a whole scene)',
)

job(
    'bs-mock-wall', 'w', False,
    MOCK + 'a red dawn on the wall of an ancient Khmer temple citadel: at the lower left a paved way with '
    'short stone posts and a toppled stone guardian statue, four big block steps up onto the flat top of a '
    'high enclosure wall of rust-red laterite with a coping of ' + STONE + ', under the wall top a '
    'shadowed hollow with a stone arch and one lit fire niche, a breach in the wall with a plank deck '
    'hanging on two chains over it and fallen blocks as steps inside it, a small floating block ledge '
    'above the wall, then steps down into a sunk court before a great gate pavilion with a towering triple '
    'pediment with flame-shaped corners at the right, two columns of smoke rising behind it, a huge '
    'crimson-orange and gold sky and the rice plain small below at the left edge, low red-gold dawn light '
    'from the right with long teal-blue shadows to the left, ' + HERO + 'standing on the wall top, '
    + MOCKTAIL,
    use=MOCK_USE.format('Gate Wall'), par='no', size='a look only', cut=MOCK_CUT,
    shows='the paved way and the toppled guardian, block steps onto the wall-walk, the hollow under it, '
    'the breach with a hanging deck, the sunk court and the great gate, the hero small on the wall',
    risk='high',
)

job(
    'bs-mock-burn', 'w', False,
    MOCK.replace('against a bright sky', 'against a glowing sky') + 'inside a burning temple yard at dawn: '
    'on the left a gallery of square stone pillars with part of its stone roof and a burning beam falling, '
    'a terrace of rubble blocks up onto the surviving gallery roof with fire glowing through the stone '
    'windows under it, two plank decks hanging on chains over a gap with fire on the ground below, a '
    'raider timber scaffold tower, then an open yard with a heavy roofed siege cart, stacked crates of '
    'looted stone carvings and a block crane with a carved block hanging on its chain, and at the far '
    'right a timber hoist platform on four chains against a high carved terrace wall of ' + STONE + ', '
    'sparks rising everywhere, a low ceiling of umber-brown and ember-orange smoke with gaps of red-gold '
    'sky, hot orange firelight from the lower right with deep teal-blue shadows to the left, ' + HERO
    + 'standing on the gallery roof, ' + MOCKTAIL,
    use=MOCK_USE.format('Burning Galleries'), par='no', size='a look only', cut=MOCK_CUT,
    shows='the pillared gallery, the rubble terrace onto its roof, hanging decks over fire, the scaffold '
    'tower, the siege yard, the hoist against the terrace wall, the hero small on the roof',
    risk='high',
)

job(
    'bs-mock-court', 'w', False,
    MOCK + 'sunrise in the inner court of an ancient Khmer temple citadel: three small richly carved '
    'sanctuary towers of ' + STONE + ' standing close together on a low platform behind, the white-gold '
    'sun rising between two of them, a wide paved court in front, at the left a piece of broken gallery '
    'roof standing on two pillars, a fallen pediment block and a toppled guardian statue as cover on the '
    'court, two floating stone lintel ledges at different heights, iron fire baskets burning and sparks '
    'in the air, right of the middle a heavy raider war wagon with a tall raider king standing on it in a '
    'dark bronze helm with a crest of flame shapes, and at the far right a low stair up to a small '
    'sanctuary hall with an open doorway, blazing gold-white sunrise light from the right with a hot gold '
    'rim on every right edge and deep teal-blue shadows to the left, ' + HERO + 'standing on the left '
    'facing the war wagon, ' + MOCKTAIL,
    use=MOCK_USE.format('Sanctuary Court'), par='no', size='a look only', cut=MOCK_CUT,
    shows='the three towers and the rising sun, the gallery stub, the fallen pediment and the toppled '
    'guardian, two lintel ledges, the siege throne and the Ash King, the end door at the right, the hero '
    'small on the left', risk='high (and a sunrise drifts to pink)',
)

group('The block hoist (the ride up to the sanctuary terrace)')

job(
    'bs-shaft-wall', 'p', False,
    'pixel art side-scrolling game background, straight front view, flat with no perspective, the great '
    'retaining wall of an ancient Khmer temple terrace that fills the whole picture from edge to edge and '
    'from the bottom to the top, seen face-on: courses of big blocks of ' + STONE + ' with bands of carved '
    'moulding running level across at even spacing, a band of lotus petals, a band of leaf scrolls and a '
    'plain rounded moulding, with plain courses between them, two small false windows of turned stone '
    'balusters, one round stone drain spout, tufts of dry gold grass and a small fern in the joints, the '
    'lowest third of the wall streaked with soot and lit hot orange from below, the upper two thirds clean '
    'and lit by bright warm gold sunrise light from the right with teal-blue shade in the joints and under '
    'every moulding, mid-bright with no black areas, no figures, no faces, no doors, no sky, no ground, no '
    'characters, no flames, no smoke, no flags, no pink, no purple, no text',
    use='the hoist ride\'s shaft: the terrace wall that scrolls down behind the lift; its foot is the '
    'siege yard\'s end wall (9:16, no key)', par='1.0 upward', size='384 × 684 w',
    cut='scale 0.5, no key; `bs-tile-terrace-fill` goes on above it',
    shows='the terrace wall face-on: courses and carved bands, two baluster windows, a drain spout; sooty '
    'and fire-lit at the bottom, clean and gold at the top',
    risk='medium (a no-key plate: check its red is not pink)',
)

job(
    'bs-shaft-frame', 'p', True,
    'pixel art tileset piece for a side-scrolling platform game, straight side view, flat with no '
    'perspective, 2 separate tall narrow strips side by side with a very wide gap of flat magenta between '
    'them, each running from the top edge of the picture to the bottom edge: the left side frame and the '
    'right side frame of a raider timber hoist tower, each a pair of heavy squared upright posts joined by '
    'level cross beams and with one big X of two diagonal braces in every bay, lashed with rope and pinned '
    'with iron, every bay square and as tall as a standing fighter so it reads as a scaffold and not as a '
    'ladder, every bay the same so each strip tiles up and down with a seamless edge and is cut flat '
    'through the posts at the top and at the bottom, the left frame has a straight wooden guide rail down '
    'its right side and the right frame has one down its left side, the gaps inside each frame are flat '
    'magenta, grey-brown timber and tan rope, ' + LIGHT['all'] + ', no landings, no rungs, no hanging '
    'ropes, no nets, no platform, no wall, ' + KEYTAIL,
    use='the hoist\'s two side frames as tiles, in front of `bs-shaft-wall`; the near posts are drawn '
    'after the fighters (9:16, magenta)', par='1.0 upward (near posts 1.15)',
    size='each frame 40 w wide, cut to one bay (32 w) to repeat; the shaft between them 120 w',
    cut='`purekey`, `key 0.5`, `pieces`, `tile` each up-down',
    shows='two braced timber frames, a guide rail on each inner side, every bay the same; a scaffold, not '
    'a ladder', risk='high (a tall keyed strip that must tile)',
    twin='a tall keyed strip that must tile upward and must not read as a ladder',
)

job(
    'bs-lift', 's', True,
    'pixel art game sprite, straight side view at eye level, one raider block hoist platform hanging in the '
    'air, whole and complete: a wide flat level deck of thick planks on two heavy beams with iron corner '
    'plates, along the back a single low timber kerb, at each end of the deck a short iron post, from the '
    'four corners four heavy iron chains with wide links rising to one big iron ring and hook above the '
    'middle, two timber skids and a coil of chain on the deck, one unlit iron lantern hanging on an end '
    'post, the deck is five times as wide as the kerb is tall so a fighter can stand and fight on it, the '
    'open space between the chains and above the deck is flat magenta, weathered grey-brown timber and '
    'rusty iron, ' + LIGHT['all'] + ', solid shapes with no nets, nothing touching the edges of the '
    'picture, no cargo, no stone block on it, no glow, no ground, no shadow, ' + KEYTAIL,
    use='the block hoist, body only, idle: the hero rides and fights on its deck (1:1, magenta)',
    par='1.0', size='about 220 × 190 s (deck 104 w wide, kerb 6 w, chains meet 84 w up)',
    cut='`purekey`, `key 0.21`; the chain goes on up in code (`bs-lift-gears`)',
    shows='one wide plank deck on four chains to one ring, a low back kerb, a lantern; nothing on it, no '
    'glow', risk='high (the mission\'s device: the deck may come too short to fight on)',
    twin='the mission\'s device; a deck may come too short, or with cargo or a rider on it',
)

job(
    'bs-lift-gears', 'w', True,
    'pixel art sheet of separate game machine part sprites, straight flat side view, each whole, flat and '
    'centred with a wide gap of flat magenta round it: a great wooden treadwheel seen exactly face-on as a '
    'perfect circle, a wide rim with eight thick spokes and tread boards round it; a medium iron cog wheel; '
    'a small iron cog wheel; an iron pulley wheel in a bracket; a wooden drum wound with heavy chain; a '
    'counterweight, one square stone block in an iron chain sling with a ring on top; a short straight '
    'length of heavy chain that is the same from top to bottom so it tiles up and down; a big iron hook on '
    'a ring; weathered timber and rusty iron, ' + LIGHT['all'] + ', no glow, ' + KEYTAIL,
    use='the hoist\'s wheels as their own sprites, turned in code while the lift runs; the counterweight '
    'comes down past the hero as he goes up (16:9, magenta)', par='1.0',
    size='treadwheel 48 w, cogs 22 and 12 w, pulley 16 w, drum 24 × 16 w, counterweight 20 × 28 w, chain '
    '4 w wide to a 16 w repeat', cut='`purekey`, `key 0.12`, `pieces`; round each wheel by hand if it is '
    'off', shows='a treadwheel, two cog wheels, a pulley, a chain drum, a stone counterweight, a chain run '
    'that tiles, a hook', risk='medium (a wheel must be round to turn)',
)

group('Raiders (reference pictures)')

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view '
    'facing right, '
)
BODY = (
    'warm red-gold rim light from the right and cool teal-blue shade on his left side, body only, whole and '
    'complete, nothing touching the edges of the picture, no flames, no glow, no smoke, no dust, no wind '
    'lines, no symbols, no text, no pink, no purple, no black areas, no ground, no shadow'
)

job(
    'bs-lurker', 's', True,
    RAIDER + 'crouching low on bent legs ready to spring, a lean wiry raider with sun-browned skin and '
    'sharp watchful eyes, a soot-grey hood and short shoulder cape, a faded red checkered krama scarf over '
    'his nose and mouth, a dark brown padded vest, bare forearms wrapped in cloth strips, grey-brown '
    'trousers tied tight at the shin, bare feet, a curved rice sickle with a wooden handle in each hand '
    'held low and back, ' + BODY,
    use='`lurker` concept and key pose: the raider who waits behind an obstacle and leaps out (1:1, '
    'magenta); `assassin` stands in until his frames exist', par='1.0', size='body 50 s tall crouched',
    cut='`purekey`, `key 0.07`, `match`',
    shows='a lean hooded raider crouched to spring, a krama over his face, a rice sickle in each hand; '
    'body only', risk='low',
)

job(
    'bs-firepot', 's', True,
    RAIDER + 'standing with his right arm drawn back to throw a round clay fire pot with a rope wick, a '
    'stocky raider with sun-browned skin and a soot-smeared face, a leather skull cap, a faded red '
    'checkered krama scarf round his neck, a scorched leather apron over a rust-brown tunic, thick leather '
    'gloves, a wide belt hung with four more clay pots in rope slings, a coil of slow match at his hip, '
    'dark grey trousers and cloth-wrapped feet, the wick only smouldering and not burning, ' + BODY,
    use='`firepot` concept and key pose: the Fire-pot Thrower lobs pots that leave a burning patch (1:1, '
    'magenta); `bomber` stands in', par='1.0', size='body 57 s tall', cut='`purekey`, `key 0.07`, `match`',
    shows='a stocky raider in a scorched apron winding up to throw a clay fire pot, more pots on his belt; '
    'no flame painted', risk='low',
)

job(
    'bs-mantlet', 's', True,
    RAIDER + 'standing braced behind a tall plank shield, a big heavy raider with sun-browned skin, a '
    'bronze cap with cheek guards, a faded red checkered krama scarf, a padded rust-brown coat with leather '
    'shoulder plates, dark grey trousers and leather shin guards, in his left hand a tall rectangular '
    'shield of thick upright planks with iron bands and an iron spike on top, as tall as his shoulder, '
    'plain with nothing painted on it, in his right hand a short heavy spear held level over the shield, '
    + BODY,
    use='`mantlet` concept and key pose: the Mantlet Guard walks behind his plank shield and must be hit '
    'from behind or from above (1:1, magenta); `shield` stands in', par='1.0', size='body 60 s tall',
    cut='`purekey`, `key 0.07`, `match`',
    shows='a heavy raider braced behind a plain plank shield as tall as his shoulder, a short spear over '
    'it', risk='low',
)

job(
    'bs-breaker', 's', True,
    RAIDER + 'standing with a long stone mason\'s sledgehammer resting on his right shoulder, a huge '
    'broad raider with sun-browned skin, a shaved head and a short beard, stone dust on his arms, a faded '
    'red checkered krama scarf tied round his waist, a thick leather apron over a bare chest, leather '
    'wrist guards, an iron crowbar and two chisels in his belt, grey-brown trousers and heavy sandals, the '
    'hammer head a square iron block, ' + BODY,
    use='`breaker` concept and key pose: the Stone Breaker, the looter who pries the carvings loose; a '
    'slow overhead smash that cracks the ground (1:1, magenta); `brute` stands in', par='1.0',
    size='body 64 s tall, wide', cut='`purekey`, `key 0.07`, `match`',
    shows='a huge raider in a leather apron with a mason\'s sledgehammer on his shoulder, crowbar and '
    'chisels in his belt', risk='low',
)

group('Boss: the Ash King (reference pictures)')

job(
    'bs-boss', 's', True,
    'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side three-quarter '
    'view facing right, standing idle pose, one clean figure whole and complete, a very tall broad raider '
    'king with sun-browned skin and a short grey-streaked beard, a helm of dark bronze with a crest of five '
    'flame-shaped bronze tongues and a bronze guard over his nose and cheeks, a cuirass of dark bronze '
    'scales edged with rust-red lacquer over a charcoal-grey padded coat, wide bronze shoulder plates, a '
    'short charcoal-grey mantle with an ember-orange lining hanging straight down his back to the knee, a '
    'wide leather war belt with a tiger-striped hide sash, bronze arm guards and shin guards, heavy '
    'sandals, in his right hand a long-handled war axe resting on his shoulder, a wide curved steel blade '
    'set in a hooked wooden haft bound with bronze rings, in his left hand a heavy chain with a round '
    'bronze fire basket hanging from it unlit, calm and proud with his feet apart, strong hot gold rim '
    'light from the right and cool teal-blue shade on his left side, the dark bronze clearly brown-gold '
    'and not black, no flames, no glow, no smoke, no sparks, no dust, no flying cloth trails, no banner or '
    'flag on his back, no symbols, no letters, no text, nothing touching the edges of the picture, no '
    'pink, no purple, no black areas, no ground, no shadow',
    use='boss concept, idle: the reference the animation tool works from (1:1, magenta); a boss in the '
    'game stands in until his frames exist', par='1.0',
    size='in a 256 × 160 s frame: body 104 s tall with the crest, feet at (128, 156)',
    cut='`purekey`, `key 0.15`, `match` 48 colours',
    shows='the Ash King standing: flame-crested bronze helm, bronze scale cuirass, short grey mantle, the '
    'long war axe on his shoulder, the fire basket on its chain unlit; body only, no effects',
    risk='high (the finale\'s boss; dark armour may come black)',
    twin='the reference every boss frame is drawn from',
)

job(
    'bs-boss-throne', 'w', True,
    'pixel art game boss vehicle sprite, straight side view facing right, one heavy raider war wagon, '
    'whole and complete: a long low timber wagon on four big solid plank wheels with bronze hub caps, its '
    'right end a high slanted plank shield plated with dark bronze studs, behind the shield a great '
    'crossbow as long as a man mounted on a post and pointing to the right, in the middle a raised plank '
    'platform with a heavy carved wooden chair, at the left end a rack of round clay fire pots and a big '
    'war drum, an iron fire basket on a pole at each end, unlit, tiger-striped hides over the sides, the '
    'top of the platform one straight level line a fighter can stand on, weathered dark timber, bronze and '
    'rusty iron, ' + LIGHT['court'] + ', the timber clearly brown and not black, nothing touching the '
    'edges of the picture, no animals pulling it, no flames, no glow, no smoke, no cloth trails, no '
    'ground, no shadow, ' + KEYTAIL,
    use='the siege throne, body only: the Ash King fights from it in phase one; it rolls, shoots bolts and '
    'throws fire pots (16:9, magenta)', par='1.0', size='about 300 × 200 s (150 × 100 w), its deck 64 w up',
    cut='`purekey`, `key 0.26`; the wheels are cut off and turned in code if they come round',
    shows='a four-wheeled war wagon: a studded front shield, a great crossbow, the king\'s chair on a '
    'raised deck, fire pots and a war drum at the back; nobody on it',
    risk='high (an odd machine: it may come as a cart with animals or a rider)',
    twin='the finale\'s machine; it may come with a rider, with animals, or too small to stand on',
)

job(
    'bs-boss-throne-break', 'w', True,
    'pixel art sheet of 2 separate game sprites, straight side view facing right, the same heavy raider '
    'war wagon in two states from left to right, both on the same flat foot line: damaged, a long low '
    'timber wagon on four solid plank wheels with its high studded front shield cracked in two, its great '
    'crossbow snapped, one wheel broken and its raised platform tilting; wrecked, the same wagon as a low '
    'charred heap of beams, planks, wheels, bronze studs and broken clay pots with a few dull red embers; '
    'dark timber, bronze and rusty iron, ' + LIGHT['court'] + ', the timber clearly brown and not black, '
    'no flames painted, no glow, no smoke, ' + KEYTAIL,
    use='the siege throne at half health and beaten: phase two starts when it burns (16:9, magenta)',
    par='1.0', size='damaged about 300 × 190 s, wreck 280 × 90 s',
    cut='`purekey`, `key 0.26`, `pieces`; `bs-fx-flame-big` burns on both',
    shows='the same wagon damaged (shield cracked, crossbow snapped, a wheel gone) and as a charred heap',
    risk='medium (it must match `bs-boss-throne`)',
)

job(
    'bs-boss-weapons', 'w', True,
    'pixel art sheet of separate game prop sprites, side view, each whole and complete: a long-handled war '
    'axe, a wide curved steel blade set in a hooked wooden haft bound with bronze rings, lying level; a '
    'round bronze fire basket on a heavy chain with a grip ring, unlit; a dark bronze helm with a crest of '
    'five flame-shaped tongues; three round clay fire pots with rope wicks; a great crossbow on a short '
    'post; a big war drum with two padded sticks; a short charcoal-grey mantle with an ember-orange '
    'lining lying folded; a broken half of a studded plank shield; dark bronze, steel, clay and timber '
    'with warm gold light from the right on each, the bronze clearly brown-gold and not black, no flames, '
    'no glow, no symbols, no letters, no text, no pink, no purple, clear readable details, dark outlines',
    use='the Ash King\'s things as their own sprites: what he whirls and throws, and what he drops when '
    'beaten (16:9, magenta)', par='1.0',
    size='axe 150 × 40 s, censer and chain 30 × 90 s, helm 36 × 44 s, pots 14 s, crossbow 110 × 50 s',
    cut='`key 0.14`, `pieces`', shows='the long war axe, the fire basket on its chain, the flame-crested '
    'helm, fire pots, the great crossbow, the war drum, the mantle, a broken shield half', risk='medium',
)

group(
    'The end door (the final exit)',
    'The flat ground line sentence is in every one, word for word. Three seeds square and one wide.',
)

DOOR = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, '
    'drawn in three-quarter view from the front left, read from left to right: on the far left a short '
    'flight of five worn stone steps rising from the ground to a low porch, then the left side wall of a '
    'small ancient Khmer temple sanctuary hall of ' + STONE + ', covered in fine deep carving of leaf '
    'scrolls and lotus petals, with a tall triangular pediment whose corners curl up like flames above the '
    'doorway and a stepped stone roof ending in a lotus bud finial, the whole roof shown; that left side '
    'wall faces the steps and holds the only entrance, one tall open doorway between two round carved '
    'colonettes seen at an angle, its door frame drawn in perspective and its inside deep warm brown '
    'shadow with one tiny gold oil lamp flame far inside, not pure black, so someone climbing the steps '
    'from the left walks straight into it; the front wall turns away to the right and has no door, only '
    'one false window of turned stone balusters, bright warm gold sunrise light from the upper right on '
    'the roof and the front wall, the left side wall in soft warm reflected light and clearly readable, '
    'its shaded parts dark brick-brown and deep teal, no figures and no faces in the carving, no statues, '
    'no plants, no vines, no banners, the steps and the building stand together on one flat level ground '
    'line along the very bottom, nothing under them, no roots, no rocks, no leaf piles, no slope, the '
    'bottom edge is a straight horizontal line, the whole building small in the middle of the picture '
    'with wide empty space above its roof and on both sides, nothing touching the edges of the picture, '
    'standing on nothing, no ground and no ledge under it, no flags, no text, no pink, no purple'
)
DOOR_TABLE = {
    'use': 'the mission\'s END building, the final exit after the Ash King: side-view door, steps on the '
    'left, the only doorway in the left side wall (magenta)',
    'par': '1.0',
    'size': 'as `doors/angkor-wat.png`; steps and wall foot on one row',
    'cut': '`purekey`, key, crop to the paint; the bottom row must be one straight line: check it against '
    '`doors/pine-ridge.png` before it is used',
    'shows': 'a small rose-red sanctuary hall in three-quarter view from the front left: five steps on the '
    'left, the doorway in the left wall under a flame-cornered pediment, the front wall with no door, one '
    'flat ground line under all of it',
    'risk': 'high (the user\'s rule: a flat ground line; and rose stone on magenta)',
}

for name, ratio in (('bs-door-end', 's'), ('bs-door-end-b', 's'), ('bs-door-end-c', 's'), ('bs-door-end-wide', 'w')):
    job(name, ratio, True, DOOR, **DOOR_TABLE)
