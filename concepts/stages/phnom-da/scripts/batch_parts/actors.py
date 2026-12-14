from .common import (
    BODY, DRY, GREEN, L_ALL, L_CAVE, L_FIELDS, L_FOOT, L_SUMMIT, L_TERRACE, L_VILLAGE, LEAF, NOS, PLATE,
    R1, R9, R16, R21, RED, WATER, far_layer, job,
)

OPEN_DECK = 'the deck is five times as wide as the rail is tall so a fighter can stand and fight on it'

RIDES = ('The ferry and the hoist: the two rides', [
    job('pd-canal-far', R21, True,
        far_layer(
            'the far bank of a wide old canal in a flooded plain seen from a boat as the rain comes: one long low straight levee of earth faced with old laterite blocks, a row of tall sugar palms along it, and behind it the thatch and tile roofs of a Khmer stilt village with seven houses on tall posts, a plank landing stage with a small thatch shelter, the shapes of three moored boats under the houses, and behind the village at the right one steep rocky hill with one ancient temple tower on its top, everything in three depths of slate blue-grey and grey-green, the farthest palest',
            L_FIELDS, 'only one hill and only one tower, '),
        'far strip of the canal crossing, `once`: the village on the far bank comes nearer as the ferry crosses (21:9, magenta)', '0.2', '504 × about 110 w, its foot on row 176',
        '`key 0.3214`, haze 0.4 toward `#a8b4b8`; the three biggest roofs get a `pd-fx-light` window patch when the rain front arrives',
        'the canal\'s far levee with a row of sugar palms, the stilt village\'s roofs behind it, a landing stage, and the hill with its tower at the right',
        'medium'),
    job('pd-canal-banks', R16, True,
        f'pixel art sheet of 2 separate large game set piece sprites, straight side view, standing apart with a wide gap of flat magenta between them, each whole and complete on its own flat foot line and {DRY}: on the left the near landing of a rope ferry on an earth levee, a short stage of thick planks on four stout posts level with the levee\'s top, one tall heavy timber rope post with a thick rope wound three times round it and cut off short on the right side, a wooden slit gong hanging from a bamboo frame, two rice sacks and an unlit tin lantern on a hook; on the right the far landing of the same ferry at a stilt village, a longer plank stage on six tall posts with a small roof of grey-brown thatch on four poles over its end, the same kind of rope post with the rope cut off short on the left side, a lit clay oil lamp under the roof, a coil of rope and two big clay jars; weathered silver-brown timber, grey-brown thatch and dark tan rope lit by {L_ALL}, the lit lamp shows a bright amber flame and no halo painted round it, flat magenta between the posts, no boat in either, no rope drawn between them, {NOS}',
        'set pieces, `once` each: the ferry\'s landing on the levee at the end of the Drowned Fields, and its landing at the start of the Stilt Village (16:9, magenta)', '1.0', 'near stage about 70 × 60 w; far stage about 110 × 80 w with its roof',
        '`key 0.2`, `pieces`; the rope is a line in code from post to post through the ferry\'s own post',
        'the ferry\'s two landings: a short stage with a rope post and a slit gong; a longer stage under a thatch roof with a lit lamp; no ferry in them',
        'medium'),
    job('pd-ferry', R16, True,
        f'pixel art game sprite, straight side view at eye level, one village rope ferry, whole and complete, cut off flat along its waterline at the bottom: a very wide flat level deck of thick wet planks laid across two long low dugout hulls of dark wood, one hull under each end of the deck, with short upswept ends, along the back of the deck a single low bamboo rail on four short posts, in the middle of the back edge one tall stout timber rope post with a wooden pulley block at its top and a short level piece of thick rope passing through the block and cut off at both ends, an unlit tin storm lantern hanging from the post, a long bamboo punt pole lying along the back rail and a coil of rope at one end, {OPEN_DECK}, the open space between the rail, the post and the deck is flat magenta, weathered grey-brown planks, dark wet hulls and golden-tan bamboo lit by {L_ALL}, solid shapes with no mesh, no cabin, no roof, no walls, no cargo, no oars, no sail, no ferryman, {BODY}, clear readable details, dark outlines',
        'the rope ferry, body only, idle: the heroes ride and fight on its deck while it is hauled across the canal (16:9, magenta)', '1.0', 'about 124 × 64 w (deck 112 w wide, rail 8 w, rope post 44 w up); a boat sprite is drawn one pixel to one world pixel',
        '`purekey`, `key 0.1`; the rope goes on to both banks as a line in code',
        'one wide plank deck on two dugout hulls, a low back rail, a tall rope post with a pulley and a short rope, an unlit lantern, a punt pole; nobody and nothing else on it',
        'high (the mission\'s first device; a ferry may come with a cabin, a roof or a ferryman)', 'a ferry wants to be a roofed boat with people; it must be an open deck to fight on'),
    job('pd-raider-boats', R16, True,
        f'pixel art sheet of 2 separate game boat sprites, straight side view at eye level, one above the other with a wide gap of flat magenta, each whole and complete with its prow to the right and cut off flat along its waterline at the bottom: a long narrow river raider longboat of dark tarred planks with a high upswept carved prow shaped like a plain curled leaf, a level deck of boards from stem to stern, a short mast stump with a rolled grey tarp tied to it, four round bossed hide shields hung along its side and a broad steering oar at the stern; and a small flat-bottomed punt of grey planks with a level deck, a low upswept bow and one bamboo punt pole lying in it; weathered wood, hide and tan rope lit by {L_ALL}, each deck one straight level walkable line, the prow plain with no face and no eyes painted on it, no crew, no sail, no flag, no engine, {BODY}, clear readable details, dark outlines',
        'the raiders\' boats: the longboat that comes alongside the ferry with a wave on board, and the punt the Pole Raiders arrive on; also moored under the houses and hauled up in the cave (16:9, magenta)', '1.0', 'longboat about 150 × 40 w with a level deck 110 w long; punt about 80 × 20 w',
        '`purekey`, `key 0.11`, `pieces`; mirrored when a boat comes from the right',
        'a raider longboat with a leaf-curl prow, shields along its side and a level deck; a small punt with a pole; nobody on them',
        'medium (a prow can come with a face or eyes)'),
    job('pd-shaft-quarry', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, the wall of an old shaft seen from inside the shaft, stone to all four edges of the picture, no sky and no building anywhere, the wall tells four things from the bottom to the top: at the bottom a band of solid natural water-worn grey-brown rock wall down to the bottom edge, with cream flowstone running down it and one shallow hollow in the rock face, not an opening and not a cave mouth; above it a tall band of an ancient well lining of big dark rust-brown laterite blocks in level courses with one squared side opening showing a short gallery in warm shadowed umber with a small lit clay lamp in it; above that red earth and broken rock held by a thick curtain of pale tree roots with ferns; at the top a band of brick wall up to the top edge of the picture, two courses of laterite blocks and above them level courses of thin old burnt orange-brown brick with one plain sandstone drain spout, the brick filling the top corners, a thick old rope and a row of timber wall brackets running straight up the right side of the whole wall, wet all over with dark streaks, {L_CAVE}, {RED}, mid-bright all over with no dark areas, no lift, no cage, no ladder, no water at the bottom, no sky, no statues, no figures, no faces, {GREEN}, {PLATE}',
        'the hoist ride\'s shaft: the hill passes behind the hoist, from the cave to the temple\'s foundations (9:16, no key)', '1.0 upward', '384 × 684 w',
        'scale 0.5, no key; the cave kit\'s fill cells go on below it and the terrace kit\'s fill cells above; the gallery\'s lamp gets a `pd-fx-light` disc; `pd-fx-runoff` threads run down it',
        'a shaft wall in four bands from the bottom up: cave rock, an ancient laterite well lining with one lit side gallery, red earth held by roots, the brick and laterite foundation of a terrace',
        'high (four bands stacked in one tall picture)', 'the ride\'s whole story; the bands can come out of order, black, or as plain brick from top to bottom'),
    job('pd-hoist', R1, True,
        f'pixel art game sprite, straight side view at eye level, one raider cargo hoist platform hanging in the air, whole and complete: a wide flat level deck of thick planks on two heavy squared timber beams, along the back of the deck a single low rail of one thick bamboo pole on three short posts, at each end of the deck one tall upright squared timber post, the tops of the two posts joined by one straight timber cross-head beam, in the middle of the beam a big wooden pulley block with two short thick ropes going up from it and cut off, a wooden slit gong hanging on the left post and an unlit tin storm lantern hanging on the right post, an iron hook and a coil of rope on the deck, {OPEN_DECK}, the open space between the posts, the beam and the rail is flat magenta, weathered grey-brown timber with pegged and rope-lashed joints, tan rope and golden-tan bamboo lit by {L_ALL}, solid shapes with no mesh, no cage, no roof, no walls, no cargo, no rungs, {BODY}, clear readable details, dark outlines',
        'the raiders\' hoist, body only, idle: the heroes ride and fight on its deck from the Cave up to the Brick Terraces (1:1, magenta)', '1.0', 'about 210 × 190 s (deck 100 w wide, rail 8 w, beam 84 w up)',
        '`purekey`, `key 0.2`; the ropes go on up in code',
        'one wide plank deck on two beams with a low bamboo back rail, two end posts under a cross-head beam with a pulley block, a slit gong and an unlit lantern; no cage',
        'high (a hoist wants to be a cage or a basket)', 'a lift wants to be a closed cage; it must be an open deck'),
    job('pd-tile-hoist-rails', R9, True,
        f'pixel art tileset piece for a side-scrolling platform game, straight side view, flat with no perspective, 2 separate tall narrow strips side by side with a very wide gap of flat magenta between them, each running from the top edge of the picture to the bottom edge: the left guide post and the right guide post of a raider cargo hoist, each a heavy squared timber post held to a narrow strip of rust-brown laterite wall by one timber bracket and a rope lashing in every bay, every bay as tall as a standing fighter and every bay the same so each strip tiles up and down with a seamless edge and is cut flat at the top and at the bottom, the left post has its smooth running face on its right side and the right post has it on its left side, weathered grey-brown timber, tan rope and laterite lit by {L_CAVE}, {RED}, no rungs, no steps, no landings, no ropes hanging free, no platform, no mesh, {NOS}',
        'the hoist\'s two guide posts: they scroll down past the deck in front of `pd-shaft-quarry` (9:16, magenta)', '1.0 upward; the near post 1.15', '2 strips of about 20 × 684 w, 110 w apart',
        '`purekey`, `key 0.5`, `pieces`; each tiles upward',
        'two squared timber guide posts on strips of laterite, a bracket and a lashing in every bay, no rungs',
        'medium (it must not read as a ladder)'),
    job('pd-hoist-gear', R16, True,
        f'pixel art sheet of separate game sprites of timber hoist machinery, straight side view, two rows, each whole: a timber head frame of four thick posts holding two big wooden sheave wheels side by side; a wooden windlass, a thick rope drum on two posts with four long capstan bars through it and a wooden ratchet; a counterweight, a solid plank box full of stones on a short thick rope; three wooden pulley wheels of three sizes seen exactly face-on as flat round discs with a groove and a hub hole; one big spoked wooden capstan wheel seen exactly face-on with eight spokes and eight handles; a wooden pulley block with an iron hook; weathered grey-brown timber, tan rope and a little rusty iron lit by {L_ALL}, solid shapes, no mesh, {NOS}',
        'the turning parts of the hoist and the ferry, each its own sprite to turn in code: the head frame, the windlass, the counterweight, the pulley wheels, the capstan wheel (16:9, magenta)', '1.0', 'head frame 80 × 50 w, windlass 60 × 40 w, counterweight 20 × 30 w, pulleys 8, 12 and 18 w, capstan wheel 34 w, block 12 × 16 w',
        '`key 0.2`, `pieces`',
        'a head frame with two sheave wheels, a windlass with capstan bars, a box counterweight, three pulley wheels face-on, a capstan wheel face-on, a pulley block with a hook',
        'medium'),
    job('pd-hoist-stations', R16, True,
        f'pixel art sheet of 2 separate large game set piece sprites, seen exactly from the side at eye level with no top surfaces visible, standing apart with a wide gap of flat magenta between them, each whole and complete with a wide margin of magenta on every side: on the left the foot of a raider cargo hoist in a cave, a low loading stage that is one thin slab of thick planks seen edge-on, its top not visible, on a low rock one step high, two heavy timber posts with a wooden windlass between them, two bamboo poles with unlit resin torches, a stack of three plain roped crates and a clay jar; on the right the head of the same hoist on a temple terrace, two short kerb blocks of dark rust-brown laterite in profile with the shaft only a gap of flat magenta between them, over the gap a head frame of two thick timber posts with a cross beam and a big wooden sheave wheel under a small roof of patched grey tarp, a timber gangway only two planks long on its right side ending well inside the picture, and a stack of roped carved stone blocks; weathered grey-brown timber, tan rope and {RED}, lit by {L_ALL}, no hoist platform in either, no ropes drawn between them, {LEAF}, {NOS}',
        'set pieces, `once` each: where the Cave ends and the ride begins, and where it ends on the Brick Terraces (16:9, magenta)', '1.0', 'each about 240 × 180 s (120 × 90 w), the lower stage 8 w over the cave floor',
        '`key 0.2`, `pieces`; the ropes are lines in code',
        'the hoist\'s foot in the cave (a plank stage seen edge-on, a windlass, torches, crates) and its head on the terrace (two laterite kerbs in profile with the shaft a gap between them, under a timber head frame with a tarp roof, a short gangway); no platform in them',
        'medium'),
])

DOOR_TEXT = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'grey-buff sandstone steps rising from the ground to a low plinth of laterite blocks, then the left side wall '
    'of {tower}, the whole roof shown; that left side wall faces the steps and holds the only entrance, one tall '
    'narrow open doorway in a plain grey-buff sandstone frame with two slim round colonettes and a lintel carved '
    'with leaf scrolls, seen at an angle, its door frame drawn in perspective and its inside a deep warm dark brown '
    'that is almost black, so someone climbing the steps from the left walks straight into it; the front wall '
    'turns away to the right and has no door, only one shallow brick false door, closed and solid, between two '
    'flat brick pilasters, a small clay oil lamp on the plinth beside the doorway lit warm amber, pale grey lichen '
    'and olive moss on the walls and small bushes and grass growing on the ledges of the roof, the steps and the '
    'building stand together on one flat level ground line along the very bottom, nothing under them, no roots, '
    'no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line, ' + L_SUMMIT + ', ' + RED +
    ', the whole building in the middle of the picture with empty space above its roof and on both sides, nothing '
    'touching the edges of the picture, no ground and no ledge under it, no plants at its foot, no statues, no '
    'figures, no faces, no people, no flags, no signs, no letters, no text, no fog, no mist, no glow, no light '
    'rays, no water, no pink, no purple'
)
TOWER_TALL = (
    'an ancient pre-Angkorian Khmer temple tower, one tall square tower three times as tall as it is wide, its '
    'lower walls big dark rust-brown laterite blocks and its upper walls and its stepped roof of four shrinking '
    'tiers thin old burnt orange-brown brick, with a moulded brick cornice under every tier and a rounded '
    'lotus-bud top stone'
)
TOWER_LOW = (
    'a small ancient pre-Angkorian Khmer brick tower shrine, one square cell as tall as it is wide on a course of '
    'dark rust-brown laterite blocks, its walls thin old burnt orange-brown brick under a stepped brick roof of '
    'three shrinking tiers with a rounded lotus-bud top stone'
)
DOOR_USE = (
    'the END door of Phnom Da: the tower\'s own doorway at the right end of the court, which the heroes walk '
    'into after the boss; Sambor Prei Kuk starts on it turned round, as one of its brick towers'
)
DOOR_SHOW = (
    'steps on the left up to a laterite plinth, the left side wall with the only doorway in a sandstone frame '
    '(warm dark inside), a lit clay lamp beside it, the front wall turning away with a closed false door, the '
    'stepped brick roof whole; ONE flat ground line under steps and building'
)

DOOR = ('The end door', [
    job('pd-door-end', R9, True, DOOR_TEXT.format(tower=TOWER_TALL),
        DOOR_USE + ' (9:16, magenta)', '1.0', 'about 190 × 340 s (95 × 170 w): the tower stands nearly as tall as the screen',
        '`purekey`, `key 0.25`; check the bottom row is one straight line; the lamp\'s glow is `pd-fx-light`; look at the lit brick edges for pink',
        DOOR_SHOW,
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles, and a Khmer tower wants carved faces'),
    job('pd-door-end-low', R1, True, DOOR_TEXT.format(tower=TOWER_LOW),
        DOOR_USE + ', as a smaller tower shrine of the usual door size (1:1, magenta)', '1.0', 'about 170 × 190 s, as `pine-ridge.png`',
        '`purekey`, `key 0.2`; use it if neither tall picture passes, or if the next mission wants a door of the usual size',
        DOOR_SHOW + '; the tower a small square shrine with a three-tier roof',
        'high'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'soft cool grey rim light from the upper left and grey-green shade on his right side'

RAIDERS = ('Raiders (reference pictures)', [
    job('pd-diver', R1, True,
        f'{RAIDER}, crouched low ready pose with a short barbed fish spear held low in his right hand and a long hollow reed stalk held in his left hand, a lean river raider with sun-browned skin, his bare chest and arms smeared with pale grey river clay, a short dark wrap tied at the waist, a faded red and cream checkered krama tied tight round his head, a strand of water weed over one shoulder, a small dried gourd and a coil of cord at his belt, cloth wraps on his forearms, bare feet, {RAIDER_LIGHT}, {BODY}',
        '`diver` concept and stance: the Reed Diver waits under the flood breathing through a reed and bursts up beside a deck or a dike with a fish spear (stand-in: `assassin` with `burrowIn`) (1:1, magenta)', '1.0', 'body 56 s tall',
        '`purekey`, `key 0.07`, `match`',
        'a lean clay-smeared raider crouched with a short fish spear and a breathing reed, a krama round his head, a gourd at his belt; body only, no water',
        'medium (grey clay skin on magenta)'),
    job('pd-poler', R1, True,
        f'{RAIDER}, standing ready pose holding a long bamboo punt pole twice his own height slanting forward in both hands, its tip shod with iron and a small hook, a tall wiry river raider with sun-browned skin, a wide conical straw rain hat, a short palm-leaf rain cape over a rust-brown sleeveless jacket, a faded red and cream checkered krama sash at his waist, dark trousers rolled to the knee, bare feet, a coil of rope over his left shoulder and a short knife at his belt, {RAIDER_LIGHT}, the cape hanging still, {BODY}',
        '`poler` concept and stance: the Pole Raider jabs from far off with a punt pole and vaults on it over gaps, covers and the hero (stand-in: `vulture`) (1:1, magenta)', '1.0', 'body 58 s tall, pole 116 s long',
        '`purekey`, `key 0.075`, `match`',
        'a tall raider in a straw rain hat and a palm-leaf cape with a long iron-tipped bamboo punt pole held slanting; body only',
        'low'),
    job('pd-oarsman', R1, True,
        f'{RAIDER}, standing guard pose braced behind a huge broad steering oar that he holds upright in front of him like a shield with both hands, its wide flat blade as tall as his chest and bound with two bronze bands, a huge broad heavy river raider with sun-browned skin and a shaved head, a faded red and cream checkered krama tied round his brow, a sleeveless padded brown vest, a long hide apron, thick cloth wraps on his forearms, dark trousers rolled to the knee and bare feet, a coil of thick rope across his chest and a wooden mallet at his belt, {RAIDER_LIGHT}, no symbols on the oar, {BODY}',
        '`oarsman` concept and stance: the Oar Brute guards behind a steering oar\'s blade, then sweeps with it and knocks fighters into the flood (stand-in: `shield`) (1:1, magenta)', '1.0', 'body 62 s tall, wide; oar 84 s long',
        '`key 0.07`, `match`',
        'a huge raider behind the broad blade of a steering oar held as a shield, a rope across his chest, a mallet at his belt; body only',
        'low'),
])

BOSS_LOOK = (
    'a giant Khmer temple door guardian demon, a Yeak, with skin of dark green-brown bronze with pale blue-green '
    'verdigris in its folds, a huge heavy body with broad shoulders, a deep chest and thick arms, a fierce broad '
    'face with round staring eyes, heavy curled brows, a wide flat nose and two short upturned tusks at the corners '
    'of his closed mouth, a tall pointed tiered crown of worn dull gold, big round ear ornaments, a wide jewelled '
    'collar, crossed chest bands, arm bands and bracelets of worn dull gold, a short armoured kilt of overlapping '
    'dull gold plates over a dark red-brown waist cloth with a long sash end hanging in front, and bare feet with '
    'gold anklets'
)
CLUB = (
    'a great heavy club as long as he is tall, a thick shaft of dark ironwood swelling to a faceted head bound '
    'with three bronze bands and ending in a rounded lotus-bud tip'
)
BOSS_LIGHT = 'strong warm gold rim light from the left and cool slate-blue shade on his right side'

BOSS = ('Boss: the Yeak of the hill (reference pictures)', [
    job('pd-boss', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body from crown to feet, side three-quarter view facing right, standing idle pose, one clean figure whole and complete, {BOSS_LOOK}, standing calm and heavy with his feet apart, his right hand resting on the top of {CLUB}, which stands upright on the ground beside him, and his left fist on his hip, {BOSS_LIGHT}, the sash hanging still, no flying cloth trails, no flames, no aura, no halo, no extra arms, no weapon but the club, {BODY}',
        'boss concept, idle: the reference the animation tool works from; he is drawn sunk to the waist in code (stand-in body: `colossus`) (1:1, magenta)', '1.0', 'in a 256 × 200 s frame: body 150 s tall to the crown\'s tip, feet at (128, 196); the flood cuts him 44 s above his feet',
        '`purekey`, `key 0.2`, `match` 48 colours; check his red-brown waist cloth is not keyed',
        'the Yeak standing: bronze-green skin, a tusked guardian\'s face, a tall tiered crown, dull gold collar, bands and kilt, one hand on a great lotus-tipped club; whole to the feet, no water',
        'high', 'the reference every boss frame is drawn from; a guardian can come with extra arms, flames or a halo'),
    job('pd-boss-slam', R16, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, small in the frame, the whole figure filling only the middle 70 percent of the picture\'s height, a wide band of flat magenta above the crown and below the feet, full body from crown to feet, side view facing right, a slam pose: his club slanting down at 45 degrees from his two hands to its head at the level of his feet, just in front of his front foot, {BOSS_LOOK}, leaning far forward on a bent front leg with both hands on {CLUB}, the club pointing down and not level, his shoulders hunched and his sash swung back, {BOSS_LIGHT}, no slash arc, no motion lines, no shock wave, no flames, no aura, no halo, no extra arms, {BODY}',
        'boss reference, the club slam: how the body and the club look in a wide pose, for the slam and the sweep (16:9, magenta)', '1.0', 'about 250 × 140 s in a 256 × 200 s frame',
        '`purekey`, `key 0.19`, `match` 48 colours',
        'the same Yeak leaning forward, the club slanting down from both hands to its head at his front foot; whole to the feet with magenta above and below, no arc, no water',
        'medium'),
    job('pd-boss-weapons', R16, True,
        f'pixel art sheet of separate game sprites, the things of a Khmer temple guardian giant, each whole and lying level or standing: {CLUB}, lying level with its head to the right; the same club standing upright on its lotus-bud tip; a tall pointed tiered crown of worn dull gold; a wide jewelled collar of worn dull gold; a pair of dull gold arm bands; one big squared rust-brown laterite block with moss as a thing to throw; dark ironwood, bronze and worn dull gold lit by {L_SUMMIT}, {RED}, no symbols, {NOS}',
        'the Yeak\'s things as their own sprites: the club (swung and stood in code), his crown and gold, and the block he tears up and throws (16:9, magenta)', '1.0', 'club 150 × 26 s, crown 30 × 44 s, collar 44 × 20 s, arm bands 16 × 12 s, block 32 × 32 s',
        '`key 0.15`, `pieces`',
        'the lotus-tipped club lying and standing, the tiered crown, the collar, a pair of arm bands, a laterite block',
        'medium'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles with clear walkable top lines at many '
    'different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, silty ochre-brown flood water, rice-green leaves, rust-red laterite, burnt orange '
    'brick and grey timber with small warm amber lights, no health bars, no score, no interface, no signs, no '
    'ladders, no flags, no banners, no symbols, no letters, no text, no pink, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('pd-mock-fields', R16, False,
        f'{MOCK}, drowned rice fields at the height of the monsoon under a low pewter sky: narrow dikes of wet grey-brown clay with grass and young rice on their lips standing just out of brown flood water, a low dike at the left with a rice-straw hay rick on it, a breach in the dike with a half-sunk ox-cart as a stepping stone, earth steps up to a higher road dike with a stranded wooden boat, a bamboo watch platform on tall posts, an ancient small brick and laterite sluice with a flat stone lintel to walk over and a dark culvert to wade under, a higher levee at the right with a tarped stack of rice sacks, and at the far right a flat rope ferry waiting at a plank stage on a wide canal, tall sugar palms standing in the water, a pond heron on the hay rick, ducks on the water, far off at the right a small rocky hill with one ancient temple tower on its top, {WATER} between every dike, {L_FIELDS}, the dikes step upward to the right, {MOCK_END.format(where="standing on the low dike beside the hay rick")}',
        'look target for the Drowned Fields (16:9, no key)', '—', 'one screen', 'not cut',
        'dikes at three heights in the flood, the breach with the cart, the watch platform, the old sluice over its culvert, the levee and the ferry at the right, the hill and tower far off',
        'medium'),
    job('pd-mock-canal', R16, False,
        f'{MOCK}, a wide old canal in a flooded plain as the monsoon rain arrives: in the middle of the picture a flat rope ferry, a wide plank deck on two dugout hulls with a low back rail and a tall rope post, riding on {WATER}, a thick rope running level from its post to both edges of the picture, a raider longboat with shields along its side coming alongside from the right with two raiders in straw rain hats holding long bamboo poles, a drifting log and a piece of thatch roof in the water, the first slanted rain streaks and splash rings on the canal, on the far bank a levee with a row of sugar palms and the roofs of a stilt village with warm amber lamps, a rocky hill with a temple tower behind it, heavy slate rain cloud, {L_FIELDS}, {MOCK_END.format(where="standing on the ferry deck")}',
        'look target for the canal crossing (16:9, no key)', '—', 'one screen', 'not cut',
        'the rope ferry in mid canal on brown water, its rope to both banks, a raider longboat alongside, drift in the water, the first rain, the village and the hill on the far bank',
        'medium'),
    job('pd-mock-village', R16, False,
        f'{MOCK}, a Khmer stilt village in a monsoon flood in heavy rain: wooden plank decks on round posts at three heights joined by short plank stairs, a low landing stage at the left, a market deck with a cluster of huge clay water jars and a fish-drying rack, a gap between two decks with two stubs of a broken plank walkway and a moored flat boat below it, a higher veranda deck with an upturned boat on trestles and a high granary deck on tall posts above it that fighters walk under, a flooded yard crossed on a floating bamboo raft, the highest deck at the right with a huge water jar hanging in a rope sling from a roof beam and the head of a long rope bridge leading off to the right, behind the decks three big stilt houses with steep thatch and tile roofs and warm amber hearth light in a doorway and a window, a dripping thatch eave fringe along the top edge of the picture, a dog on a roof, {WATER} under every deck with rain rings on it, slanted rain, {L_VILLAGE}, {MOCK_END.format(where="standing on the market deck beside the jars")}',
        'look target for the Stilt Village (16:9, no key)', '—', 'one screen', 'not cut',
        'decks at three heights on posts over the flood, the broken walkway and the boat under it, the granary deck overhead, the raft, the hanging jar, the rope bridge\'s head, three houses with hearth light behind, an eave fringe along the top, rain',
        'medium'),
    job('pd-mock-foot', R16, False,
        f'{MOCK}, an old laterite quarry cut into the foot of a small rocky hill in a monsoon storm: at the left the end of a long rope bridge landing on a low red bank with a small spirit house, big square quarry benches of wet dark rust-brown laterite stepping up to the right, each a block or two higher than the last, chisel grooves on every cut face, thin threads of rain run-off falling down the faces, a stack of cut blocks roped on a timber sledge, a gully cut by a rushing brown torrent with a fallen tree trunk lying level across it as a bridge, a jutting shelf of cut laterite with roots hanging under it, a raider lifting frame of three poles, a walked flight of worn cut steps up to a walled quarry yard at the right with a tarped handcart of crates, a campfire and a square timber cover set in the floor, a strangler fig on boulders above, high above at the upper right the top of the hill with an ancient brick and laterite temple tower, behind at the left the roofs of a drowned village standing in the flood, slanted rain, {L_FOOT}, {MOCK_END.format(where="standing on the first quarry bench")}',
        'look target for the Laterite Cut (16:9, no key)', '—', 'one screen', 'not cut',
        'the rope bridge\'s landing, quarry benches stepping up, run-off threads, the trunk over the torrent, a cut shelf, the walled yard with its plank cover, the tower high above, the drowned village behind',
        'medium'),
    job('pd-mock-cave', R16, False,
        f'a close view of the inside of one long cave chamber, lit warm grey-brown rock filling the picture to all four edges, a rock ceiling along the whole top edge with blunt stalactites, the back wall behind every floor lit mid-brown, no outside, no sky, no hill outline, no grey or white background, no unlit rock masses, pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat with no perspective, the floors built from square block tiles with clear walkable top lines at different heights: three narrow cracks in the ceiling each letting down a thin thread of falling water, a heap of broken planks and rubble at the left under a hole in the ceiling with a wide fall of brown water pouring through it, a low rock floor with a mass of stalagmites, a flooded sump of still brown water with a low natural rock arch across it, rock steps up to a higher floor with a small hand-cut square shrine cell in the back wall holding a plain pedestal with lit candles and no statue, a low passage where the ceiling comes down, steps up again to a high floor at the far right with an open timber hoist deck on two ropes between two guide posts, raider crates, a canoe hauled up on rocks, resin torches burning warm orange on the walls, wavering water light on the ceiling, bats, cream flowstone, lit warm and mid-bright by the torches, {MOCK_END.format(where="standing on the low floor beside the stalagmites")}',
        'look target for the Cave (16:9, no key)', '—', 'one screen', 'not cut',
        'the inside of the cave only, lit rock to every edge under a ceiling along the whole top: water threads through three cracks, water pouring in at the left, floors at three heights, the sump under a rock arch, the shrine cell with candles, the hoist at the right; no outside, no sky',
        'medium'),
    job('pd-mock-terraces', R16, False,
        f'{MOCK}, the terraces of an ancient Khmer hill temple as a monsoon storm ends: retaining walls of dark rust-brown laterite blocks below and thin old burnt orange-brown brick above, floors of worn sandstone paving with grass in the joints, a low terrace at the left with the timber head frame of a hoist over a shaft mouth, a straight walked stair of sandstone treads with rain water running down it up to a second terrace, a fallen sandstone lintel lying on two brick stumps as a floating platform, a collapsed section of the wall crossed by a bamboo scaffold stage with a brick drain tunnel mouth below it, a second stair up to a higher terrace with a brick false door in the wall behind and a tarped raider loot heap, a third terrace at the upper right closed by a raider palisade gate of thick bamboo stakes, bamboo scaffold stages climbing a last wall beyond it, frangipani trees with cream-yellow flowers, a plain pedestal with candles, far below at the left a wide sheet of flood water to the horizon with tiny roofs and palm tops, storm clouds tearing open with a pale gold rift at the left and the last thin rain, at the upper right the foot of a tall brick and laterite tower, {L_TERRACE}, {MOCK_END.format(where="standing on the second terrace")}',
        'look target for the Brick Terraces (16:9, no key)', '—', 'one screen', 'not cut',
        'three terraces of laterite and brick joined by stairs with run-off, the hoist\'s head, a lintel platform, the collapsed section under a scaffold with a drain below, the palisade gate, the scaffold up the last wall, the flood far below, the clouds tearing',
        'medium'),
    job('pd-mock-summit', R16, False,
        f'{MOCK}, in the middle of the picture a giant Khmer guardian demon standing waist-deep in the flood, filling half the picture\'s height, with dark bronze-green skin, a tusked face, a tall tiered gold crown, gold collar and arm bands, raising a great lotus-tipped club in both hands, water streaming off him; round him the flooded court in front of an ancient Khmer temple tower on a hill top in low gold light at the end of a storm: a long raised causeway of wet laterite paving with a rounded sandstone kerb of lotus petals running level across the picture just above {WATER}, the demon in the water beside it, a raised stair head one block high at the left end, two fallen laterite blocks on the causeway as cover, at the right end a plinth and five steps up to a tall square tower of laterite below and old brick above with a stepped roof and one tall dark doorway in a sandstone frame, beside the door a small stone guardian statue with a club on a lotus pedestal and a second pedestal standing empty, frangipani trees and boulders behind, a wrecked raider camp, all round the hill top a level flood to the horizon with palm tops and a path of gold light on it, slate-blue storm cloud above and a band of clear gold sky low at the left with long shafts of gold light, {L_SUMMIT}, {MOCK_END.format(where="standing on the causeway at the left facing him")}',
        'look target for the Tower\'s Court (16:9, no key)', '—', 'one screen', 'not cut',
        'the causeway just above the flood, the stair head, two cover blocks, the tower and its door at the right with one guardian statue and one empty pedestal, the Yeak waist-deep beside the causeway with his club raised, gold light under storm cloud',
        'medium'),
])
