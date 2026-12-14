from .common import (
    BAT, BODY, GREEN, L_ALL, L_DEEP, L_RIVER, L_SHRINE, L_STAIR, L_SUMMIT, L_SUMMIT_SHEET, LIME, NOS, PLATE, POOL, R1,
    R9, R16, RED, RIVER, STONE, job,
)

OPEN_DECK = 'the deck is five times as wide as the rail is tall so a fighter can stand and fight on it'

RIDES = ('The hoist: the ride up the chimney', [
    job('pb-shaft-chimney', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, the wall of a natural chimney that goes up through a limestone hill from its deepest cave to its top, the wall fills the whole picture from edge to edge and tells four things from the bottom to the top: at the bottom dark grey-brown cave rock with long pale ochre guano streaks and heavy blunt stalactites over a hollow; above it a tall band of pale cream-grey limestone with cream flowstone curtains and one small hand-cut square cell in the rock showing warm shadowed umber with a single lit clay lamp on its sill and nothing else in it; above that red earth and broken rock held by a thick curtain of pale tree roots with ferns; at the top the foundation of a temple platform, four level courses of big dark rust-brown laterite blocks with one plain sandstone drain spout, a thick old rope and a row of timber wall brackets running straight up the right side of the whole wall, {L_DEEP}, {RED}, mid-bright all over with no dark areas, no lift, no cage, no ladder, no water, no sky, no statues, no figures, no faces, {GREEN}, {PLATE}',
        'the hoist ride\'s shaft: the hill passes behind the hoist, from the Deep to the towers\' foundation (9:16, no key)', '1.0 upward', '384 × 684 w',
        'scale 0.5, no key; the Deep kit\'s fill cells go on below it and the summit kit\'s fill cells above; the cell\'s lamp gets a `pb-fx-light` disc',
        'a chimney wall in four bands from the bottom up: dark guano-streaked rock, pale limestone with one small lit cell, red earth held by roots, the laterite foundation of a platform',
        'high (four bands stacked in one tall picture)', 'the ride\'s whole story; the bands can come out of order, black, or as plain rock from top to bottom'),
    job('pb-hoist', R1, True,
        f'pixel art game sprite, straight side view at eye level, one raider cargo hoist platform hanging in the air, whole and complete: a wide flat level deck of thick planks on two heavy squared timber beams, along the back of the deck a single low rail of one thick bamboo pole on three short posts, at each end of the deck one tall upright squared timber post, the tops of the two posts joined by one straight timber cross-head beam, in the middle of the beam a big wooden pulley block with two short thick ropes going up from it and cut off, a tin storm lantern hanging unlit on the left post and a small bronze bell hanging on the right post, a coil of rope and two plain full sacks on the deck, {OPEN_DECK}, the open space between the posts, the beam and the rail is flat magenta, weathered grey-brown timber with pegged and rope-lashed joints, pale ochre guano dust on the planks, tan rope and golden-tan bamboo lit by {L_ALL}, solid shapes with no mesh, no cage, no roof, no walls, no rungs, {BODY}, clear readable details, dark outlines',
        'the diggers\' hoist, body only, idle: the heroes ride and fight on its deck from the Deep up to the towers (1:1, magenta)', '1.0', 'about 210 × 190 s (deck 100 w wide, rail 8 w, beam 84 w up)',
        '`purekey`, `key 0.2`; the ropes go on up in code; its lantern is lit by `pb-fx-flame` and a `pb-fx-light` disc that the dark is cut round',
        'one wide plank deck on two beams with a low bamboo back rail, two end posts under a cross-head beam with a pulley block, a lantern and a bell; no cage',
        'high (a hoist wants to be a cage or a basket)', 'a lift wants to be a closed cage; it must be an open deck to fight on'),
    job('pb-counterweight', R1, True,
        f'pixel art game sprite, straight side view at eye level, the counterweight of a raider cargo hoist hanging in the air, whole and complete: a big heavy crib of squared timbers pegged at the corners, as wide as it is tall, filled to the top with rounded pale limestone boulders, bound with three thick rope bands, hanging level from two thick ropes that go straight up from its two top corners and are cut off, with one wooden guide shoe on its left side, weathered grey-brown timber, {LIME} and tan rope lit by {L_DEEP}, the timbers close together with no gaps to see through, no mesh, no cage, no chains, {BODY}, clear readable details, dark outlines',
        'the hoist\'s counterweight: it comes down past the deck half way up the ride, on the far side of the shaft (1:1, magenta)', '1.0, passing downward', 'about 80 × 90 s (40 × 45 w); its ropes go on up in code',
        '`purekey`, `key 0.09`',
        'a timber crib full of limestone boulders, rope-bound, hanging from two ropes',
        'low'),
    job('pb-tile-hoist-rails', R9, True,
        f'pixel art tileset piece for a side-scrolling platform game, straight side view, flat with no perspective, 2 separate tall narrow strips side by side with a very wide gap of flat magenta between them, each running from the top edge of the picture to the bottom edge: the left guide post and the right guide post of a raider cargo hoist, each a heavy squared timber post held to a narrow strip of pale limestone wall by one timber bracket and a rope lashing in every bay, every bay as tall as a standing fighter and every bay the same so each strip tiles up and down with a seamless edge and is cut flat at the top and at the bottom, the left post has its smooth running face on its right side and the right post has it on its left side, weathered grey-brown timber, tan rope and {LIME} lit by {L_DEEP}, no rungs, no steps, no landings, no ropes hanging free, no platform, no mesh, {NOS}',
        'the hoist\'s two guide posts: they scroll down past the deck in front of `pb-shaft-chimney` (9:16, magenta)', '1.0 upward; the near post 1.15', '2 strips of about 20 × 684 w, 110 w apart',
        '`purekey`, `key 0.5`, `pieces`; each tiles upward',
        'two squared timber guide posts on strips of limestone, a bracket and a lashing in every bay, no rungs',
        'medium (it must not read as a ladder)'),
    job('pb-hoist-gear', R16, True,
        f'pixel art sheet of exactly eight different game sprites of timber hoist machinery, each drawn only once, straight side view, two rows, each whole and small in the frame with a wide margin of flat magenta on all four sides: top row a timber head frame of four thick posts holding two big wooden sheave wheels side by side; a wooden windlass, a thick rope drum on two posts with four long capstan bars through it and a wooden ratchet; a wooden brake lever, one long timber pole standing on a short post with a pivot pin and a rope tied to its top; bottom row three wooden pulley wheels of three sizes, each a flat solid round disc seen straight on with a groove round its rim and a round hub hole in its centre, like a cart wheel with no spokes; one big wooden capstan wheel seen straight on, a solid round disc of planks with eight short straight handle pegs sticking out round its edge, no spokes and no ship\'s wheel; a wooden pulley block with an iron hook; weathered grey-brown timber, tan rope and a little rusty iron lit by {L_ALL}, solid shapes, no mesh, no copies, {NOS}',
        'the turning parts of the hoist, each its own sprite to turn in code: the head frame, the windlass, the pulley wheels, the capstan wheel, the brake lever that starts the ride (16:9, magenta)', '1.0', 'head frame 80 × 50 w, windlass 60 × 40 w, pulleys 8, 12 and 18 w, capstan wheel 34 w, block 12 × 16 w, lever 16 × 30 w',
        '`key 0.2`, `pieces`',
        'a head frame with two sheave wheels, a windlass with capstan bars, a brake lever, three solid pulley wheels face-on, a plank capstan wheel face-on with handle pegs, a pulley block with a hook',
        'medium'),
    job('pb-hoist-stations', R16, True,
        f'pixel art sheet of 2 separate large game set piece sprites, each seen exactly from the side at eye level as a flat profile, the top of each stage only one thin level line and nothing seen from above, standing apart with a wide gap of flat magenta between them, each whole and complete on its own flat foot line: on the left the foot of a raider cargo hoist, two tall bamboo poles standing upright with unlit resin torches bound to their tops, between them a low loading stage of thick planks one step high, two heavy timber posts with a wooden windlass between them, a stack of six plain full sacks and a wooden tub; on the right the head of the same hoist, a low kerb of dark rust-brown laterite blocks seen from the side as one low wall, over it a head frame of four thick timber posts with a cross beam and a big wooden sheave wheel under a small roof of patched grey tarp, a timber gangway running off level to the right and a heap of full sacks; weathered grey-brown timber, tan rope and {RED}, lit by {L_ALL}, no hoist platform in either, no ropes drawn between them, plain sacks with no labels and no letters, {NOS}',
        'set pieces, `once` each: where the Deep ends and the ride begins, and where it ends at the left end of the towers\' platform (16:9, magenta)', '1.0', 'each about 240 × 180 s (120 × 90 w), the lower stage 8 w over the cave floor',
        '`key 0.2`, `pieces`; the ropes are lines in code; the head is tinted to the evening',
        'the hoist\'s foot in the cave (a plank stage, a windlass, torches, sacks) and its head on the hill top (a laterite-kerbed shaft mouth under a timber head frame with a tarp roof); no platform in them',
        'medium'),
])

DOOR_TEXT = (
    'pixel art side-scrolling game prop on a flat solid magenta background, a building seen from the side for a '
    'side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'grey-buff sandstone steps rising from the ground to a low plinth of laterite blocks, then the left side wall '
    'of {building}, the whole roof shown; that left side wall faces the steps and holds the only entrance, one tall '
    'narrow open doorway in a plain sandstone frame with two slim round colonettes and a lintel carved with leaf '
    'scrolls, seen at an angle, its door frame drawn in perspective and its inside a deep warm dark brown that is '
    'almost black, so someone climbing the steps from the left walks straight into it; the front wall turns away '
    'to the right and has no door, only {front}, a small clay oil lamp on the plinth beside the doorway lit warm '
    'amber, pale grey lichen and dry moss on the walls and small bushes and grass growing on the ledges of the '
    'roof, the steps and the building stand together on one flat level foot line with flat magenta below it, nothing '
    'under them, no roots, no rocks, no leaf piles, no slope, their foot is one straight horizontal line, '
    + L_SUMMIT_SHEET + ', ' + STONE + ', ' + RED + ', the whole building in the middle of the picture with wide flat '
    'magenta above its roof, on both sides and below its foot, nothing touching the edges of the picture, no sky, '
    'no ground strip, no border, no ground and no ledge under it, '
    'no plants at its foot, no statues, no figures, no faces, no people, no flags, no signs, no letters, no text, '
    'no fog, no mist, no glow, no light rays, no water, no pink, no purple'
)
GATE_TOWER = (
    'a small ancient Khmer sandstone gate tower of a temple enclosure, one square tower twice as tall as it is '
    'wide on a moulded base, with a moulded cornice, a stepped roof of three shrinking tiers and a rounded '
    'lotus-bud top stone'
)
FALSE_DOOR = 'one shallow sandstone false door, closed and solid, between two flat pilasters'
RELIEF_WALL = (
    'one shallow sandstone false door, closed and solid, and beyond it a short length of low sandstone enclosure '
    'wall running off to the right under a rounded coping, its face carved in low relief with three level bands '
    'of leaf scrolls and lotus petals, ending in a clean broken edge'
)
DOOR_USE = (
    'the END door of Phnom Banan: the gate tower at the right end of the towers\' platform, which the heroes '
    'walk into after the boss; Banteay Chhmar starts on it turned round, as a gate of its own enclosure'
)
DOOR_SHOW = (
    'steps on the left up to a laterite plinth, the left side wall with the only doorway in a sandstone frame '
    '(warm dark inside), a lit clay lamp beside it, the front wall turning away with a closed false door, the '
    'stepped sandstone roof whole with its lotus-bud top; ONE flat ground line under steps and building'
)

DOOR = ('The end door', [
    job('pb-door-end', R1, True, DOOR_TEXT.format(building=GATE_TOWER, front=FALSE_DOOR),
        DOOR_USE + ' (1:1, magenta)', '1.0', 'about 170 × 220 s (85 × 110 w)',
        '`purekey`, `key 0.22`; check the bottom row is one straight line; the lamp\'s glow is `pb-fx-light`; look at the lit laterite edges for pink',
        DOOR_SHOW,
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles, and a Khmer tower wants carved faces'),
    job('pb-door-end-wall', R16, True, DOOR_TEXT.format(building=GATE_TOWER, front=RELIEF_WALL),
        DOOR_USE + ', with a length of carved enclosure wall running off to its right, which turned round leads the eye into Banteay Chhmar\'s long carved walls (16:9, magenta)', '1.0', 'about 300 × 220 s: the gate 170 s wide, the wall 130 s',
        '`purekey`, `key 0.22`; the wall is cut off and left out if the next mission wants the gate alone',
        DOOR_SHOW + '; and a short low wall to the right carved with bands of leaf scrolls, no figures',
        'high (a carved wall wants figures and faces on it)'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'soft warm rim light from the upper left and grey-green shade on his right side'

RAIDERS = ('Raiders (reference pictures)', [
    job('pb-hanger', R1, True,
        f'{RAIDER}, crouched low ready pose with a short hooked digging pick in each hand held out to the sides, a lean wiry raider with sun-browned skin, his arms and bare chest dusted with pale ochre dust, a cloth scarf tied over his nose and mouth, a faded red and cream checkered krama tied tight round his head, a short dark wrap tied at the waist, a coil of rope with an iron hook across his chest, cloth wraps on his forearms and knees, bare feet, {RAIDER_LIGHT}, {BODY}',
        '`hanger` concept and stance: the Roof Hanger waits on the cave roof, in a palm crown or under the bridge on his rope, drops beside the hero with two hooked picks and swings back up (stand-in: `assassin` with `dropIn`) (1:1, magenta)', '1.0', 'body 56 s tall',
        '`purekey`, `key 0.07`, `match`',
        'a lean dust-covered raider crouched with a hooked pick in each hand, a scarf over his face, a rope and hook across his chest; body only',
        'low'),
    job('pb-smoker', R1, True,
        f'{RAIDER}, seen exactly in side profile facing right with his left shoulder toward the viewer and his face in profile, a ready pose stepping forward: his near arm swings a round clay smoke pot on a short rope forward in front of him, his far arm holds a broad stiff palm-leaf fan raised behind his head, not a front view, the arms not spread to both sides, a stocky raider with sun-browned skin, a wide conical straw hat, a cloth scarf tied over his nose and mouth, a long leather apron over a rust-brown sleeveless jacket, a faded red and cream checkered krama sash at his waist with two more clay pots hanging from it, dark trousers rolled to the knee and bare feet, {RAIDER_LIGHT}, the pot unlit with green leaves showing in it, {BODY}',
        '`smoker` concept and stance: the Smoke Carrier throws smoke pots that leave a low cloud for three seconds in which nobody is seen (stand-in: `bomber`) (1:1, magenta)', '1.0', 'body 58 s tall',
        '`purekey`, `key 0.075`, `match`',
        'a stocky raider in a straw hat and face scarf swinging a clay smoke pot on a rope, a palm-leaf fan in his other hand, two pots at his belt; body only, no smoke',
        'low'),
    job('pb-gongman', R1, True,
        f'{RAIDER}, standing guard pose braced behind a big round bronze gong that he holds upright in front of him by its rope loop like a shield with his left hand, the gong as wide as his chest with one plain raised boss in its centre and two plain rings, and a short padded wooden beater raised in his right hand, a huge broad heavy raider with sun-browned skin and a shaved head, a faded red and cream checkered krama tied round his brow, wads of cloth stuffed in his ears, a sleeveless padded brown vest, a long hide apron, thick cloth wraps on his forearms, dark trousers rolled to the knee and bare feet, {RAIDER_LIGHT}, no symbols and no letters on the gong, {BODY}',
        '`gongman` concept and stance: the Gong Bearer guards behind his gong, and when he beats it the bats burst from the roof and a flurry crosses the fight (stand-in: `shield`) (1:1, magenta)', '1.0', 'body 62 s tall, wide; gong 40 s across',
        '`key 0.07`, `match`',
        'a huge raider behind a plain round bronze gong held as a shield, a padded beater raised, cloth in his ears; body only',
        'low'),
])

BOSS_LOOK = (
    'a giant bat spirit of a Khmer temple hill, a great mother bat three times as tall as a man, with a deep '
    'chest and a body of dark slate-brown fur, a thick ruff of pale ochre fur round her neck and shoulders, a '
    'broad calm fox-like face with a short dark muzzle and a closed mouth, two tall pointed ears, two big round '
    'amber eyes, long arms that are her wings with one curved claw at each wrist, wing skin of warm umber with '
    'darker ribs, solid and not see-through and never pink, short legs with strong clawed feet, round her neck a '
    'collar of seven small bronze temple bells on a cord and one orange marigold garland, and a plain bronze ring '
    'on each ankle'
)
BOSS_LIGHT = 'a thin warm amber rim light from the left and deep blue-teal shade on her right side'
BOSS_END = 'no fangs showing, no wounds, no flames, no aura, no halo, no crown, no weapon, no extra limbs'

BOSS = ('Boss: the Bat Mother (reference pictures)', [
    job('pb-boss', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body from ear tips to feet, side three-quarter view facing right, standing idle pose, one clean figure whole and complete, {BOSS_LOOK}, standing upright and calm on her two feet with her wings folded round her like a long cloak, the wing claws meeting at her chest and her head raised and turned a little toward us, {BOSS_LIGHT}, {BOSS_END}, {BODY}',
        'boss concept, idle: the reference the animation tool works from; how she stands when she lands and when the fight ends (stand-in body: `djinn`) (1:1, magenta)', '1.0', 'in a 256 × 200 s frame: body 150 s tall to the ear tips, feet at (128, 196)',
        '`purekey`, `key 0.2`, `match` 48 colours; check her ears, her muzzle and her wing skin are not keyed',
        'the Bat Mother standing with her wings folded like a cloak: slate-brown fur, an ochre ruff, amber eyes, a collar of bronze bells and a marigold garland, bronze ankle rings; whole to the feet',
        'high', 'the reference every boss frame is drawn from; a bat can come pink-eared, fanged, see-through winged or as a monster'),
    job('pb-boss-fly', R16, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side three-quarter view facing right, a wide flying pose, one clean figure whole and complete, {BOSS_LOOK}, hanging in the air with both great wings spread wide and level, each wing as long as her body is tall, the near wing reaching toward us and the far wing behind her, her body upright, her legs drawn up and her head lowered to look ahead, {BOSS_LIGHT}, the wings two solid shapes of umber skin between darker finger ribs, no motion lines, no wind streaks, {BOSS_END}, {BODY}',
        'boss reference, in the air: how the body and the spread wings look, for the wing gust, the dive and the call (16:9, magenta)', '1.0', 'about 250 × 150 s in a 256 × 200 s frame',
        '`purekey`, `key 0.19`, `match` 48 colours',
        'the same Bat Mother in the air with both wings spread wide and level; whole, no streaks',
        'high (spread wings: solid, whole, not pink)', 'the pose most of the fight is drawn from; wings can come torn, see-through or cut by the picture\'s edge'),
    job('pb-boss-things', R16, True,
        f'pixel art sheet of separate game sprites, the things of a giant bat spirit of a temple hill, each whole and lying level: a collar of seven small bronze temple bells on a cord; one bronze bell by itself; an orange marigold garland in a loop; a plain bronze ankle ring; one great bat wing spread flat, warm umber skin between five darker finger ribs with one curved wrist claw; the same wing folded shut; one tall pointed ear; a clawed foot; bronze, marigold orange, {BAT}, lit by {L_SUMMIT}, the wing solid and not see-through, no symbols, {NOS}',
        'the Bat Mother\'s things as their own sprites: her bell collar (it rings in code), her garland and rings, and a wing spread and folded for the animation tool (16:9, magenta)', '1.0', 'collar 44 × 16 s, bell 8 × 10 s, garland 36 × 20 s, ring 12 × 8 s, spread wing 150 × 90 s, folded wing 40 × 110 s',
        '`key 0.15`, `pieces`',
        'a collar of bronze bells, one bell, a marigold garland, an ankle ring, a wing spread and folded, an ear, a foot',
        'medium'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles with soft rounded rims and corners and '
    'clear walkable top lines at many different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, golden-tan bamboo, rust-brown laterite, grey-buff sandstone and pale limestone with '
    'small warm amber lights, no health bars, no score, no interface, no signs, no ladders, no flags, no banners, '
    'no symbols, no letters, no text, no pink, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('pb-mock-river', R16, False,
        f'{MOCK}, a river bank in dry-season rice country on a clear afternoon: a low pale sand bar at the left with a small laterite landing pavilion and a wooden fishing boat propped on logs, a creek mouth cut through the bank with a fallen sugar palm trunk lying level across it as a bridge and green-brown water under it, a higher bank of banded ochre clay with a grass lip, an ox-cart loaded with bamboo poles, a bamboo fishing platform on tall posts, low earth steps up to a still higher bank with a raider camp fire and a tarped stack of bamboo, and at the far right the head of a long bamboo bridge on tall poles running out over the river, a big bamboo water wheel turning behind, tall sugar palms, water buffalo with white egrets, a myna on the boat, {RIVER} behind the bank, gold stubble fields beyond it and far off at the right a steep hill with five small temple towers on its top and a thin pale stair up its side, {L_RIVER}, the bank steps upward to the right, {MOCK_END.format(where="standing on the sand bar beside the boat")}',
        'look target for the Riverbank (16:9, no key)', '—', 'one screen', 'not cut',
        'a sand bar, the creek under the palm-trunk bridge, banks at three heights, the ox-cart, the fishing platform, the bridge\'s head, the water wheel, the hill with five towers far off',
        'medium'),
    job('pb-mock-bridge', R16, False,
        f'{MOCK}, seen exactly from the side at eye level like a cut through the scene, nothing seen from above, the bridge running across the picture from the left edge to the right edge as one level line and the river only a flat band of water along the bottom: a long Khmer bamboo bridge crossing a slow river in the afternoon, a level deck of split bamboo on a forest of tall thick bamboo poles standing in {RIVER}, in the middle of the picture a wide fishermen\'s stage on the bridge with a thatch lean-to, big solid fish baskets, drying fish and a look-out post, at the left a short span sagging in a V with a flat sand barge moored under it, at the right two steps down to a lower span close to the water and a gap where a span has been pulled down with a small bamboo raft floating in it, a kingfisher on a pole, a canoe, two raiders in straw hats on the stage, behind the bridge in the distance a flat far bank with sugar palms and the foot of a steep limestone hill with a long stone stair climbing out of the top of the picture, {L_RIVER}, {MOCK_END.format(where="standing on the bridge deck at the left")}',
        'look target for the Sangker Bridge (16:9, no key)', '—', 'one screen', 'not cut',
        'the bamboo bridge on tall poles over green-brown water, the fishermen\'s stage in the middle, the sagging span and the barge, the low span and the gap with the raft, the hill\'s foot and the stair ahead',
        'medium'),
    job('pb-mock-stair', R16, False,
        f'{MOCK}, an ancient Khmer stairway climbing a limestone hill in low gold late-afternoon light: flights of worn rust-brown laterite steps rising to the right between wide level landings, each landing a block or two higher than the last, a grey sandstone balustrade shaped like the long scaled body of a serpent running along the back of every landing and flight and rearing at the foot of the stair into a tall fan of seven cobra heads, two stone guardian lions on pedestals at the foot, a gap where the roots of a strangler fig have torn the stair open with a level beam of thick roots across it and a hollow under it, a fallen sandstone coping stone lying on two stumps as a floating platform, a juice seller\'s handcart with a thatch shade, a sledge of roped sacks, frangipani trees with cream-yellow flowers, macaques sitting on the balustrade, the top landing at the upper right shut by a rockfall and a palisade of bamboo stakes with a plank walkway leading off along a pale cliff, far below at the left a river valley with a tiny bamboo bridge, long gold shafts of light through the trees, {L_STAIR}, {MOCK_END.format(where="standing on the first landing")}',
        'look target for the Naga Stair (16:9, no key)', '—', 'one screen', 'not cut',
        'laterite flights and landings stepping up to the right, the naga-body balustrade and its seven-headed fan, the lions, the root bridge over the torn gap, the rockfall and the walkway at the top, the valley far below, gold light',
        'medium'),
    job('pb-mock-shrine', R16, False,
        f'{MOCK}, a pale limestone cave inside a hill that pilgrims visit: at the left a tall cave mouth with low gold sunlight pouring in through it in a wide wedge, a roof of blunt stalactites along the top of the picture with two holes in it and a slanting shaft of pale blue-green daylight through each, a high floor of smooth cream flowstone at the left with a mass of stalagmites, rimstone terraces stepping down to the right like a staircase of shallow bowls each holding {POOL}, a lower hall with a natural alcove in the back wall where one great stalactite drips into a plain stone basin on a pedestal with many lit candles and marigold garlands round it and no statue, a chasm pool crossed by a low natural rock bridge, a higher hall at the right with raider sacks, shovels and a tarped stack of crates, wavering water light on the roof, cream flowstone curtains, {L_SHRINE}, {MOCK_END.format(where="standing on the high floor beside the stalagmites")}',
        'look target for the Shrine Cave (16:9, no key)', '—', 'one screen', 'not cut',
        'the cave mouth with gold light pouring in, a roof with two daylight shafts, floors at three heights, rimstone pools stepping down, the dripping-water shrine with candles, the rock bridge over the chasm pool',
        'medium'),
    job('pb-mock-deep', R16, False,
        f'{MOCK}, seen exactly from the side at eye level like a cut through the cave, nothing seen from above, no map, every floor a level ledge seen edge-on and the river only a flat band of water along the bottom, mid-bright all over, the cave rock dark grey-brown and not black: a great low cave hall deep under a limestone hill where raiders dig bat guano, a roof of heavy dark stalactites along the top of the picture with hundreds of small bats hanging asleep from it in dense clusters, a still underground river of dark teal water along the bottom, a heap of broken pale flowstone on a rock island at the left under a hole in the roof with a thin shaft of pale light, a long timber boardwalk on short posts standing in the water, a gap in the boardwalk with a small bamboo raft and two stalagmite stumps to step on, a wide rock island with a crust of pale guano, a big wooden tub of sacks hanging on a rope from a pulley, a plank deck hung on four ropes in a low passage, a higher rock floor at the right with stacks of sacks, a guano cart, two campfires and burning resin torches, and at the far right an open timber hoist deck on two ropes between two guide posts in a chimney that goes up out of the picture, a burst of about forty bats crossing the hall from right to left, dark grey-brown rock streaked with pale ochre, {L_DEEP}, {MOCK_END.format(where="standing on the boardwalk at the left")}',
        'look target for the Deep (16:9, no key)', '—', 'one screen', 'not cut',
        'the bats\' roost along the roof, the underground river, the boardwalk and its gap with the raft, the rock island, the hanging tub, the hung deck in the low passage, the camp and the hoist in its chimney, a flurry of bats crossing',
        'medium'),
    job('pb-mock-summit', R16, False,
        f'{MOCK}, the stone platform in front of five ancient Khmer sandstone temple towers on a hill top in the evening: a long level floor of worn sandstone paving over laterite across the picture, at the left a timber head frame over a shaft mouth, three stone fire bowls on short pillars burning warm amber and gold along the platform, a fallen cornice block and a stack of two laterite blocks as cover, at the right a low plinth and five steps up to a small sandstone gate tower with one tall dark doorway, behind the platform the five towers in a row with the middle one tallest, each with a stepped roof and a lotus-bud top, frangipani trees, a bell pavilion, and in the air above the middle of the platform a giant bat spirit three times as tall as the hero with slate-brown fur, an ochre ruff, amber eyes and a collar of small bronze bells, her great wings spread wide, behind her a dense river of thousands of small bats streaming across the whole picture from right to left, the sky a low band of amber at the left under deep blue-teal with two pale stars, the plain far below with one thin gold line of river, {L_SUMMIT}, amber, gold, slate-brown and blue-teal only, no red, no violet, {MOCK_END.format(where="standing on the platform at the left beside a burning fire bowl")}',
        'look target for the Five Towers (16:9, no key)', '—', 'one screen', 'not cut',
        'the platform with the hoist\'s head, three burning fire bowls, two cover blocks and the gate tower at the right, the five towers behind, the Bat Mother in the air with her wings spread, the stream of bats across an amber and blue-teal evening sky',
        'medium'),
])
