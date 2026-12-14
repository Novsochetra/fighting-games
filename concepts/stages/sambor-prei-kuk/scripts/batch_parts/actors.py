from .common import (
    BODY, CARVE, L_DIG, L_FIG, L_FOREST, L_MOAT, L_RAVINE, L_TERRACE, LEAF, NOS, R1, R9, R16, R21, job,
)

DOOR_TEXT = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'grey-buff sandstone steps rising from the ground to a low stone porch, then the left side wall of a small very '
    'old gate pavilion of a temple enclosure: one square room of big dark rust-red laterite blocks pitted with '
    'small holes, on a moulded sandstone base, {roof}, the whole roof shown; that left side wall faces the steps '
    'and holds the only entrance, one tall open doorway in a grey-buff sandstone frame seen at an angle, a round '
    'stone colonette with ring mouldings at each side of it and over it a sandstone lintel carved with an arch of '
    'leaf scrolls, its door frame drawn in perspective and its inside a deep warm dark brown that is almost black, '
    'so someone climbing the steps from the left walks straight into it; the front wall turns away to the right '
    'and has no door, only one blind window of five turned stone balusters carved in solid stone that is not '
    'see-through, a small clay oil lamp on a bracket stone beside the doorway lit warm amber, blooms of pale '
    'lichen and dry moss on the blocks, the steps and the building stand together on one flat level ground line '
    'along the very bottom, nothing under them, no roots, no rocks, no leaf piles, no slope, the bottom edge is a '
    'straight horizontal line, ' + L_TERRACE + ', dark rust-red laterite and grey-buff sandstone, the whole '
    'building small in the middle of the picture with wide empty space above its roof and on both sides, nothing '
    'touching the edges of the picture, no ground and no ledge under it, no plants at its foot, ' + CARVE + ', '
    'no statues, no people, no flags, no signs, no letters, no text, no dust, no mist, no glow, no light rays, '
    'no pink, no purple'
)
ROOF = (
    'under a low roof of three stepped sandstone courses, each smaller than the one below, ending in a row of '
    'three small lotus-bud finials along its ridge'
)
ROOF_TALL = (
    'under a tall tower roof of orange-red brick in four stepped storeys, each smaller than the one below, as '
    'tall again as the room, with a blind niche on each storey and one lotus-bud finial at its top'
)
DOOR_USE = (
    'the END door of Sambor Prei Kuk: the east gate pavilion of the sanctuary\'s laterite enclosure, which opens '
    'when the lions sit down again and which the heroes walk into after the boss; Preah Khan of Kampong Svay '
    'starts on it turned round'
)
DOOR_SHOW = (
    'steps on the left up to a porch, the left side wall of laterite with the only doorway (sandstone frame, '
    'colonettes, leaf-scroll lintel, warm dark inside), a lit oil lamp beside it, the front wall turning away '
    'with no door, a stepped sandstone roof; ONE flat ground line under steps and building'
)

DOOR = ('The end door', [
    job('sp-door-end', R1, True, DOOR_TEXT.format(roof=ROOF),
        DOOR_USE + ' (1:1, magenta)', '1.0', 'about 170 × 190 s, as `pine-ridge.png`',
        '`purekey`, `key 0.2`; check the bottom row is one straight line; the lamp\'s glow is `sp-fx-light`',
        DOOR_SHOW,
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles'),
    job('sp-door-end-tall', R9, True, DOOR_TEXT.format(roof=ROOF_TALL),
        DOOR_USE + ', with a brick tower roof (9:16, magenta)', '1.0', 'about 150 × 230 s',
        '`purekey`, `key 0.18`; use it only if neither 1:1 picture passes, or if a taller landmark reads better behind the lions',
        DOOR_SHOW + '; the roof a taller stepped brick tower',
        'high'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'warm gold rim light from the upper left and blue-teal shade on his right side'

RAIDERS = ('Raiders (reference pictures)', [
    job('sp-hodman', R1, True,
        f'{RAIDER}, standing ready pose with his right arm drawn back to throw one orange-red brick, a stocky strong raider with sun-browned skin, a faded red checkered krama wound round his head as a turban, a sleeveless padded dust-brown vest, a wide leather belt, dark trousers rolled to the knee, cloth wraps on his forearms and bare feet, on his back a tall wooden carrying frame with a solid basket stacked high with orange-red bricks held by two rope shoulder straps, a second brick held ready in his left hand, brick dust on his arms and shins, {RAIDER_LIGHT}, {BODY}',
        '`hodman` concept and stance: the Brick Hod carries the looted bricks and throws them, one after another, from the back of a fight and from perches (stand-in: `sling`) (1:1, magenta)', '1.0', 'body 56 s tall, the frame to 64 s',
        '`purekey`, `key 0.07`, `match`',
        'a stocky raider with a krama turban and a back frame stacked with bricks, one brick drawn back to throw and one ready; body only',
        'low'),
    job('sp-shorer', R1, True,
        f'{RAIDER}, standing braced pose holding a long thick squared timber beam level under his right arm like a ram, its front end bound with a rusty iron band, a huge broad heavy raider with sun-browned skin and a shaved head, a faded red checkered krama tied round his brow, a thick padded brown vest, a long leather apron, heavy cloth wraps on his forearms, dark trousers and heavy sandals, a coil of thick rope over his left shoulder and a wooden mallet hanging at his belt, the beam as long as he is tall, {RAIDER_LIGHT}, {BODY}',
        '`shorer` concept and stance: the Shore Man sets the timbers that hold the leaning towers; he charges with his beam as a ram and swings it wide (stand-in: `juggernaut`) (1:1, magenta)', '1.0', 'body 62 s tall, wide; the beam 70 s long',
        '`purekey`, `key 0.07`, `match`',
        'a huge raider with a krama brow band and a leather apron holding an iron-bound timber beam level as a ram, rope over his shoulder, a mallet at his belt; body only',
        'low'),
    job('sp-hauler', R1, True,
        f'{RAIDER}, crouched ready pose with his right hand low holding a three-pronged iron grappling hook on a short length of thick rope about to swing it, a lean long-armed raider with sun-browned skin, a faded red checkered krama tied round his neck, a short dark padded vest over a rust-brown shirt with rolled sleeves, leather gloves, dark trousers tied at the shin and cloth-wrapped feet, three big coils of thick rope worn across his chest from shoulder to hip, a wooden pulley block hanging at his belt, the rope thick and plain, {RAIDER_LIGHT}, no net, {BODY}',
        '`hauler` concept and stance: the Rope Hauler throws a grappling hook that drags a fighter to him, or pulls a loose stone down from above (stand-in: `vineman`) (1:1, magenta)', '1.0', 'body 56 s tall',
        '`purekey`, `key 0.07`, `match`',
        'a lean raider with coils of thick rope across his chest, a krama at his neck, a three-pronged grappling hook on a rope held low; body only',
        'medium (thin rope and hook prongs on magenta)'),
])

LION_FEATURES = (
    'a big round head with a mane of rows of tight round curls like beads, bulging round amber eyes, a wide muzzle '
    'with square stone teeth, a short thick tail curled up over its back, clearly carved stone with chisel marks, '
    'fine cracks and worn edges'
)
LION = (
    'a great guardian lion statue of grey-buff sandstone come alive, carved in a very old style: a heavy barrel '
    'body, a broad chest, thick straight legs with big square paws, ' + LION_FEATURES
)
# the barrel body and straight square-pawed legs stood the lion up on all fours in every leap painted
LEAPER = 'a guardian lion statue of grey-buff sandstone come alive, carved in a very old style: ' + LION_FEATURES
ROARER = 'its mouth wide open in a roar, blooms of rust-orange lichen on its mane and shoulders'
WATCHER = 'its mouth shut with only two blunt fangs showing, dark green dry moss along its back and flanks and one ear chipped'
LION_LIGHT = 'strong white-gold rim light from the upper left and blue-teal shade on its right side and underside'
LION_BANS = 'a stone animal and not a living one, no fur, no wings, no horns, no crown, no jewellery, no rider'
BOSS_SPRITE = 'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body'

BOSS = ('Boss: the Lion Pair (reference pictures)', [
    job('sp-boss-roar', R1, True,
        f'{BOSS_SPRITE}, side three-quarter view facing right, standing on all four legs in an idle pose, one clean figure whole and complete, {LION}, {ROARER}, its head held high and its chest pushed out, its four paws planted wide, {LION_LIGHT}, {LION_BANS}, {BODY}',
        'boss concept, the Roarer, idle: the reference the animation tool works from for the first lion (stand-in body: `khla`) (1:1, magenta)', '1.0', 'in a 256 × 160 s frame: body 110 s long and 84 s tall, feet at (128, 156)',
        '`purekey`, `key 0.15`, `match` 48 colours',
        'the Roarer standing: a heavy sandstone lion with a bead-curl mane, bulging amber eyes, an open mouth with square teeth, an upcurled tail, rust lichen on the mane; body only',
        'high', 'the reference every frame of both lions is drawn from; it must read as carved stone, in the old seated-lion style, not as a living lion'),
    job('sp-boss-watch', R1, True,
        f'{BOSS_SPRITE}, side three-quarter view facing right, crouched low on all four legs ready to spring with its hindquarters raised and its head down, one clean figure whole and complete, {LION}, {WATCHER}, {LION_LIGHT}, {LION_BANS}, {BODY}',
        'boss concept, the Watcher, ready: the second lion, told from the first by its shut mouth, its moss and its chipped ear (1:1, magenta)', '1.0', 'in a 256 × 160 s frame: body 110 s long and 70 s tall crouched',
        '`purekey`, `key 0.15`, `match` 48 colours',
        'the Watcher crouched to spring: the same lion with its mouth shut on two blunt fangs, dark moss on its back, one chipped ear; body only',
        'high (it must be the same carving as the Roarer)'),
    job('sp-boss-pounce', R21, True,
        f'a stone lion flying through the air in one long flat leap, its body filling only the middle half of the picture\'s width, seen exactly from the side facing right, small in the middle of the picture with a wide margin of flat magenta on all four sides, the top of its mane well below the top edge, nothing under it, no ground strip, one clean figure whole and complete, {BOSS_SPRITE}, {LEAPER}, {ROARER}, its body long, level and stretched out, its front legs reaching straight ahead with the paws spread, its hind legs stretched straight back in line with the body, all four paws in the air and none hanging below the belly, {LION_LIGHT}, no slash arc, no motion lines, {LION_BANS}, {BODY}',
        'boss reference, the pounce: how the heavy stone body looks stretched in a leap, for the pounce, the crossing pounce and the slam (21:9, magenta)', '1.0', 'about 220 × 100 s in a 256 × 160 s frame',
        '`purekey`, `key 0.28`, `match` 48 colours',
        'the same lion flying level in one long flat leap across the middle half of the picture, front paws reaching, hind legs stretched straight back; body only, no arc',
        'medium'),
    job('sp-boss-stone', R16, True,
        f'pixel art sheet of separate game sprites, straight side view, the same stone guardian lion statue on the same low square sandstone plinth with lotus-petal moulding in three states from left to right, each whole, all facing right: asleep, the statue sitting upright on its haunches with its front legs straight, its mouth open, plain blind stone eyes, dry moss and pale lichen on it and a dry leaf on its head; waking, the same statue in the same seat with fine cracks across its chest and shoulders, its eyes two bright amber dots, one front paw lifted off the plinth and its head turned a little down; at rest again, the same statue sitting whole and still with blind stone eyes, clean of moss, and a garland of orange marigolds round its neck; a sandstone statue in a very old style, a big round head with a mane of rows of tight round curls like beads, a broad chest, a short thick tail curled up its back, grey-buff sandstone lit by {L_TERRACE}, the same size and the same flat foot line in all three, {LION_BANS}, {NOS}',
        'the lions as statues on their plinths: asleep through the hoist ride\'s end and the walk in, waking as the fight starts, and at rest again when it ends, whole, with the garland; the swap for a lion that turns to stone mid-fight (16:9, magenta)', '1.0', 'statue and plinth about 70 × 110 s each (the plinth 16 w tall)',
        '`key 0.2`, `pieces`; mirrored for the second plinth',
        'one seated stone lion on a lotus plinth: asleep with moss, waking with cracks, lit eyes and a lifted paw, and at rest again with a marigold garland',
        'high (three states of one statue; the seat must be the old upright one)'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles with clear walkable top lines at many '
    'different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, warm rust-red earth, orange-red brick, grey-buff sandstone and dry gold with ' + LEAF +
    ', blue-teal shade and small warm amber lights, carvings only of leaf scrolls and tiny palace shapes with no '
    'figures and no faces, no health bars, no score, no interface, no signs, no ladders, no flags, no banners, '
    'no symbols, no letters, no text, no pink, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('sp-mock-forest', R16, False,
        f'{MOCK}, a dry open forest of tall straight pale-trunked trees on red earth in the early morning: a red earth track at the lower left with a wooden ox-cart loaded with bricks, a bank of red earth bound by roots rising to a higher forest floor covered in dry leaves, a gully cut through it with a great dead tree fallen across as a bridge and a small cave under the bank with a candle in it, a red termite mound, a shelf of earth held by roots floating above with roots hanging under it, a raiders\' lookout deck of planks on two thick bamboo posts, a small wooden spirit house on a post with a marigold garland, a resin torch lit warm amber, long slanting shafts of gold sunlight through dusty air and dappled light on the ground, far off between the trunks at the right the stepped top of an old brick temple tower and a glint of water, {L_FOREST}, the track and the light both lead the eye to the right, {MOCK_END.format(where="standing on the track beside the cart")}',
        'look target for the Dry Forest (16:9, no key)', '—', 'one screen', 'not cut',
        'red earth ground at three heights, the ox-cart, a gully under a fallen dead tree, a cave, a termite mound, a root shelf, a lookout deck, shafts of dusty light, a brick tower far off at the right',
        'medium'),
    job('sp-mock-moat', R16, False,
        f'{MOCK}, seen exactly from the side like a 16-bit platformer, no floor surface visible from above, no top-down view, no map, an old laterite causeway across a wide moat on a clear bright morning, laid out in one line from left to right: the ground blocks seen face-on in one row along the bottom, the moat\'s still green-brown water a flat level band below the causeway with lotus pads and cream-white lotus flowers along its top line; at the far left a plank raft with a rope rail at a low jetty, then a causeway of dark rust-red laterite blocks with a grey-buff sandstone kerb, then a broken span where three square pier stumps stand in the water as stepping stones, then block steps up to a higher gate platform backed by a long brick wall carved with four panels of tiny tiered palaces, then a plain brick tower shell lying fallen across a gap of water as a bridge, then a court with an upturned canoe on trestles, at the far right a raider palisade gate of sharpened logs, a floating shelf of laterite with grass hanging under it above the court, behind everything an eight-sided brick temple tower with a stepped roof and the forest edge, {L_MOAT}, {MOCK_END.format(where="standing on the causeway")}',
        'look target for the Moat and Causeway (16:9, no key)', '—', 'one screen', 'not cut',
        'the raft at the left, the laterite causeway, pier stumps in a broken span, the palace-relief wall, a fallen tower shell as a bridge, the eight-sided tower behind the court, a palisade gate at the right',
        'medium'),
    job('sp-mock-ravine', R16, False,
        f'{MOCK}, a dry ravine cut through rust-orange laterite rock in dry forest in the hot late morning: a high west rim of pitted laterite at the left with a raiders\' brick stack under a lean-to, rock ledges stepping down into a sandy dry stream bed with boulders, on the very lip of the west rim a tall plain bare brick tower shell leaning hard to the right out over the ravine, held up by two thick timber shores that stand in the bed below it, to its right a tall stack of rock in the middle of the ravine, a rope-and-plank bridge from the stack to a high east rim at the right, a small cave under the east rim with a pool of water and a candle, a floating rock shelf with roots hanging under it, a timber sledge with a stone block on the east rim, a bamboo scaffold ramp climbing away at the far right toward a great fig tree wrapped round a brick tower, dry trees along both rims, a pale hot sky, {L_RAVINE}, {MOCK_END.format(where="standing in the bed beside one of the timber shores")}',
        'look target for the Ravine (16:9, no key)', '—', 'one screen', 'not cut',
        'two high laterite rims and a sand bed, the leaning bare tower shell on two shores, the rock stack, the rope bridge, a cave under the east rim, the scaffold ramp and the fig tower far right',
        'high (the leaning tower held by two shores is the mission\'s idea in one picture)'),
    job('sp-mock-fig', R16, False,
        f'{MOCK}, a ruined brick temple platform under great strangler fig trees: a floor of old orange-red brick paving heaved up and split by thick pale grey roots, a cracked sunken slab in the floor, a pit of brick rubble crossed by one huge level root as a bridge, behind it a brick temple tower wholly wrapped in the pale roots of a great fig tree whose crown fills the top of the picture, a fallen brick pinnacle lying on the floor, block steps up to a higher platform with a spoil heap and a timber windlass, a tall plain bare brick gate pier leaning over a split in the floor, a floating piece of brick floor held up by roots, hanging aerial roots in thick strands, candles at the foot of the fig tower, soft green-gold light with slanting dusty shafts and dappled spots on the brick, {L_FIG}, {MOCK_END.format(where="standing on the brick floor in front of the fig tower")}',
        'look target for the Fig Ruin (16:9, no key)', '—', 'one screen', 'not cut',
        'a heaved brick floor split by roots, a cracked slab, a rubble pit under a root bridge, the fig-wrapped tower, a fallen pinnacle, a leaning gate pier, the dig camp on a higher platform',
        'medium'),
    job('sp-mock-dig', R16, False,
        f'{MOCK}, a raiders\' dig tunnelled under an old brick temple platform: a low ceiling of brick footings and pale hanging fig roots along the top of the picture with three ragged holes in it, a slanting shaft of warm dusty daylight falling through each hole from the upper left, walls of packed red-brown earth held back by timber planks and posts, a plank walkway on the low floor at the left with a heap of earth baskets, two pairs of thick timber props holding up a loose block of brick footing, a pool of still seep water under a broken plank walk, earth steps up to a higher floor with a stack of looted stone lintels carved with leaf scrolls on log rollers, a low squeeze where the footing comes down, and at the far right an open brick hoist deck hanging on thick ropes in a timber frame under a square hole of daylight, clay oil lamps and resin torches lit warm amber, {L_DIG}, mid-bright and not dark, {MOCK_END.format(where="standing on the plank walkway beside the baskets")}',
        'look target for the Dig (16:9, no key)', '—', 'one screen', 'not cut',
        'a root-hung brick ceiling with daylight shafts through three holes, shored earth walls, plank walks at two heights, timber props under a loose block, a seep pool, the lintel stack, the hoist at the right',
        'medium'),
    job('sp-mock-terrace', R16, False,
        f'{MOCK}, the wide terrace in front of the main sanctuary of a very old brick temple at bright noon: a level floor of big grey-buff sandstone flagstones over a moulded brick terrace wall, at each end of the floor a low square stone plinth, two tall plain bare brick piers leaning inward, a stone gateway with a heavy lintel standing in the middle behind the floor, behind everything the great brick sanctuary tower with a stepped roof, a sandstone doorway with colonettes and a leaf-scroll lintel and a wide flight of steps, at the far right a small gate pavilion of dark laterite with stone steps on its left and one doorway, a timber hoist frame with a rope at the far left edge, dry forest behind, two great stone guardian lions with bead-curl manes come alive on the floor, one at the left with its mouth open in a roar and one at the right crouched to spring, both carved grey-buff sandstone with amber eyes, short hard shadows, {L_TERRACE}, {MOCK_END.format(where="standing in the middle of the floor between the two lions")}',
        'look target for the Lion Terrace (16:9, no key)', '—', 'one screen', 'not cut',
        'the flagstone terrace with two plinths, two leaning bare piers, the gateway lintel perch, the sanctuary tower behind, the gate pavilion door at the right end, the hoist head at the left, the two stone lions either side of the hero',
        'medium'),
])
