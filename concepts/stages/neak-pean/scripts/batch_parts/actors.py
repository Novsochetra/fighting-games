from .common import (
    BODY, K_ALL, K_BARAY, K_ISLE, L_ALL, L_BARAY, L_CAUSE, L_DRAIN, L_EDGE, L_ISLE, L_POOL, NOS, PLATE, R1, R9, R16,
    R21, job, shaded,
)

HORSE = (
    'a great powerful pure white horse of Khmer legend with a strong arched neck, a long flowing cream-white mane '
    'and tail, pale gold hooves, dark gentle eyes, a thick garland of orange marigolds round its neck and one '
    'small bronze bell on a red cord at its throat'
)
HORSE_LIGHT = 'soft warm white-gold rim light from the upper left and pale silver-blue shade on its belly and right side'
HORSE_KEYED = f'soft warm white-gold rim light from the upper left, {shaded("pale silver-blue", "horse")}'
HORSE_END = (
    'white with pale silver-blue shade and never pink, hard edges and a dark outline all round, no saddle, no '
    'bridle, no reins, no armour, no wings, no horn, no rider'
)

RIDES = ('The rides: Balaha, the hoist and the well', [
    job('np-balaha', R1, True,
        f'pixel art game creature sprite, detailed like a modern 16-bit fighting game, straight side view facing right, standing idle pose, one clean figure whole and complete, {HORSE}, standing square with its head high and one front hoof a little raised, the mane and the tail hanging still, {HORSE_LIGHT}, {HORSE_END}, {BODY}',
        'Balaha, the guardian horse of the baray, standing: the reference every frame of the ride is drawn from; he is a helper and is never hit (1:1, magenta)', '1.0', 'in a 160 × 128 s frame: body 120 s long and 104 s tall at the ears, hooves at row 124',
        '`purekey`, `key 0.15`, `match` 40 colours; check the white for a pink fringe',
        'a great white horse standing: arched neck, long cream mane and tail, gold hooves, a marigold garland and a small bronze bell; no saddle, no wings, body only',
        'high (the mission\'s new thing; a white body on magenta)', 'the ride\'s whole look; a white horse may take a pink fringe or come with a saddle'),
    job('np-balaha-gallop', R21, True,
        f'pixel art sprite sheet, 4 frames in one row, four clearly different poses of the same horse, each horse alone with a wide gap of flat magenta between it and the next, no frame touching another, the first tail and the last nose well clear of the edges of the picture, straight side view facing right, {HORSE}; the legs different in every frame: frame 1 all four hooves bunched together under its belly and its back rounded up; frame 2 both front legs reaching far forward and both hind legs still tucked under its belly; frame 3 all four legs stretched straight out, the front legs straight forward and the hind legs straight back like a rocking horse, no hoof under its body; frame 4 both front legs planted straight down under its chest and both hind legs kicked high up behind; the mane and the tail streaming level behind it in every frame, the same size in every frame, {HORSE_LIGHT}, {HORSE_END}, no speed lines, {BODY}',
        'Balaha\'s gallop in four key poses: what he does for the whole ride (21:9, magenta)', '1.0', '4 cells of 160 × 128 s',
        '`purekey`, `key 0.36`, cut in fourths; the in-between frames come from the animation tool',
        'the same white horse gathered, reaching, flying and landing, mane and tail streaming',
        'high (four frames that must stay the same horse)', 'Krea draws key poses, not loops: the four must match in size and markings'),
    job('np-balaha-poses', R21, True,
        f'pixel art sprite sheet, 4 frames in one row, four clearly different poses of the same horse and only one of them rearing, each horse alone with a wide gap of flat magenta between it and the next, straight side view facing right, {HORSE}: frame 1 rearing up on its hind legs with its front hooves in the air; frame 2 flying high through the air over nothing in a long level leap like a horse jumping a fence, its body stretched out level, all four hooves far off the ground, its front legs folded up tight under its chest and its hind legs stretched straight out behind it; frame 3 kneeling on its front knees with its head bowed low to the ground; frame 4 standing with its head turned back over its shoulder, same size in every frame, {HORSE_KEYED}, {HORSE_END}, {BODY}',
        'Balaha\'s other poses: he rears when the gong calls him, leaps the fences and the booms, kneels for the hero to mount and to get down, and looks back before he goes (21:9, magenta)', '1.0', '4 cells of 160 × 150 s',
        '`purekey`, `key 0.36`, cut in fourths',
        'the same white horse rearing, leaping, kneeling with its head bowed, and looking back',
        'medium'),
    job('np-balaha-rider', R1, True,
        f'pixel art game sprite, detailed like a modern 16-bit fighting game, straight side view facing right, one clean figure whole and complete, small in the frame, the whole horse from the tip of its tail to its nose inside the picture with a wide margin of flat magenta on every side: {HORSE}, stretched out level in a full gallop with all four hooves off the ground, and on its bare back one small lone warrior hero in dark clothes with a green scarf sitting astride with his knees gripping, leaning forward with one hand in the mane and one short blade raised in the other hand, the mane, the tail and the scarf streaming level behind, {HORSE_KEYED}, white with pale silver-blue shade and never pink, hard edges and a dark outline all round, no saddle, no bridle, no reins, no armour, no wings, no horn, no speed lines, {BODY}',
        'reference only: how the hero sits Balaha and where his blade arm is, for the mounted frames the animation tool draws (1:1, magenta)', '1.0', 'about 160 × 140 s; the rider\'s seat 70 s over the hooves',
        '`purekey`, `key 0.16`; not used in the game as it is',
        'the white horse at full stretch with the small hero astride, bareback, one blade raised',
        'medium'),
    job('np-rescued', R16, True,
        f'pixel art sheet of separate game character sprites, detailed like a modern 16-bit game, side view, two rows of three, each one a Khmer lake fisherman, whole and complete, the bottom row in poses clearly different from the top row: top row an old thin fisherman in a faded blue shirt and a red checkered krama scarf standing and waving both arms over his head; a young fisherman in rolled trousers crouched with both arms wrapped round an upright pole; a stocky fisherman in a straw hat reaching out one hand to the right; bottom row the old fisherman lying flat in the air on his belly over nothing, his whole body level and stretched long from his head to his feet, both arms reaching forward holding on and his legs trailing straight back; the young fisherman sitting upright over nothing with his legs spread wide apart and bent down on both sides as if astride a horse, both hands held forward gripping; the three of them standing together with their palms pressed together in thanks, sun-browned skin, plain worn clothes, {K_BARAY}, {BODY}, clear readable details, dark outlines',
        'the three stranded fishermen of the Gallop: each waves from his perch, is swept up as Balaha passes, clings on (as the worn figures of the statue do) and thanks the hero on the far side (16:9, magenta)', '1.0', 'each about 40 × 56 s',
        '`purekey`, `key 0.1`, `pieces`',
        'three fishermen: waving, clinging to a pole, reaching; then lying level holding on, sitting astride, and all three giving thanks',
        'medium'),
    job('np-shaft-pit', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, the side of a deep raider dig pit sunk through the floor of an old temple pool, seen from inside the pit, the pit wall fills the whole picture from edge to edge with no opening anywhere; the whole wall shored up with rough horizontal raider planks held by upright bamboo props in front of every layer; from the top down: a solid band of pale honey sandstone kerb and three laterite pool steps that runs right up to the top edge of the picture, solid stone with no opening above it and no sky; a thick layer of grey silt with white shells and dry lotus roots; a layer of packed red-brown earth with pebbles; a layer of old rust-red laterite foundation blocks in level courses; and at the bottom the broken-open corbelled roof of a stone drain, its inside warm grey-brown and not black, two thin threads of water seeping down, thin tree roots, cool pale aqua daylight from the upper left with deep jade-teal shadows on the right sides and undersides, mid-bright all over with no dark areas, no hoist, no rope, no ladder, no sky, no figures, no faces, {PLATE}',
        'the hoist ride\'s shaft: the pit that scrolls up past the cradle as it goes down from the Four Pools to the Conduit (9:16, no key)', '1.0 upward', '384 × 684 w',
        'scale 0.5, no key; a band of the fill cells of `kit-np-drain` goes on below it',
        'a pit wall in layers from the top: sandstone kerb and pool steps, silt with shells, red earth, laterite foundations, the drain\'s broken roof; raider planks and bamboo props',
        'high (five layers stacked in one tall picture)', 'the ride\'s whole story; the layers can come out of order or near black'),
    job('np-hoist', R1, True,
        f'pixel art game sprite, straight side view at eye level, one raider dredging hoist cradle hanging in the air, whole and complete: a wide flat level deck of thick planks on two long bamboo beams, along the back of the deck a single low bamboo rail on three short posts, from each end of the deck two thick ropes rising and leaning inward so the four ropes meet at the top centre in one big wooden pulley block with an iron hook, a short piece of thick rope going up from the block and cut off, a bamboo basket of grey silt and an unlit clay pot lantern on the deck, the deck is four times as wide as the rail is tall so a fighter can stand on it, the open space between the ropes, the rail and the deck is flat magenta, pale gold bamboo, grey-brown planks and tan rope lit by {L_ALL}, solid shapes with no mesh, no net, no cage, no roof, no walls, {BODY}, clear readable details, dark outlines',
        'the dredging hoist, body only: the heroes stand on its cradle and it lowers them through the dig pit (1:1, magenta)', '1.0', 'about 200 × 190 s (deck 96 w wide, rail 8 w, pulley block 84 w up)',
        '`purekey`, `key 0.2`; the rope goes on up in code',
        'a wide plank cradle on bamboo beams, a low back rail, four ropes meeting at one wooden pulley block, a silt basket and an unlit lantern',
        'high (a hoist wants to be a net, a cage or a bucket)', 'the deck must be open, level and wide enough to stand on'),
    job('np-shaft-well', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, a flat stone wall seen straight on: the inside wall of a great old stone well under a temple island drawn as one flat wall and not a curved cylinder, every course of stone one perfectly straight level line from the left edge to the right edge, the wall fills the whole picture from edge to edge with no opening anywhere, from the bottom up: level courses of wet rust-brown laterite blocks with green algae; then courses of grey-buff sandstone blocks, every fourth course carved as a band of plain lotus petals; then at the top courses of pale honey-white sandstone, four level dark water-stain lines at different heights as old water marks, three small solid square stone water-slot blocks sticking out of the wall, each mouth a warm mid grey-brown, with a dark streak under each, thin pale roots creeping down from above, the wall growing lighter and warmer toward the top, cool pale aqua daylight from the upper left with deep jade-teal shadows on the right sides and undersides, mid-bright all over with no dark areas, no curve, no round shape, no window, no hole, no opening to the sky, no raft, no rope, no ladder, no rungs, no sky, no water, no figures, no faces, {PLATE}',
        'the well ride\'s shaft: the wall that scrolls down as the water lifts the raft from the Conduit to the Island (9:16, no key)', '1.0 upward', '384 × 684 w',
        'scale 0.5, no key; repeated once with a band of the fill cells of `kit-np-isle` between; tinted from aqua to white-gold as it rises',
        'a flat well wall from wet laterite at the bottom through sandstone courses with petal bands to pale stone at the top, old water lines, three water-slot blocks',
        'medium'),
    job('np-well-raft', R1, True,
        f'pixel art game sprite, straight side view at eye level, one raider well raft floating, whole and complete: a wide flat level deck of thick bamboo poles lashed with rope on one row of five big sealed brown clay jars as floats, along the back of the deck a single low bamboo rail on three short posts, at each end of the deck one short upright bamboo post with a rope ring on its top, an unlit clay pot lantern hanging on the left post, a coil of rope and a wooden bucket on the deck, the deck is five times as wide as the rail is tall so a fighter can stand on it, the open space between the posts, the rail and the deck is flat magenta, pale gold bamboo, tan rope and brown clay lit by {L_ALL}, solid shapes with no mesh, no cabin, no roof, no sail, its foot cut off flat on one level water line, {BODY}, clear readable details, dark outlines',
        'the well raft, body only: the heroes stand on it and the rising water lifts it up the well (1:1, magenta)', '1.0', 'about 200 × 90 s (deck 96 w wide, rail 8 w, posts 20 w)',
        '`purekey`, `key 0.2`; two guide ropes are lines in code through its rings',
        'a wide bamboo deck on a row of clay-jar floats, a low back rail, two short end posts with rope rings, an unlit lantern',
        'high (it wants a roof or a cabin)', 'the last ride of the mission; the deck must be open and level'),
    job('np-water-rise', R21, True,
        'pixel art side-scrolling game foreground strip, straight side view, one long band of rising flood water across the full width of the picture in the lower half with flat magenta above it: the top edge of the band is a churning surface, a line of low rounded swells with white foam caps and small thrown drops, under it solid jade-green water with pale swirl marks going to deep teal at the bottom edge, the same all along so the left end matches the right end and it tiles sideways, ' + L_DRAIN + ', solid colour that is not see-through, no plants, no stones, no fish, no mist, no sparkles, no pink, no purple, no black areas, no text',
        'the water that rises in the well under the raft: its churning top is drawn at the raft\'s foot for the whole ride, with `np-water-section` under it (21:9, magenta)', '1.0', '504 × about 40 w',
        '`key 0.3214`, crop the band, `tile`; scrolled sideways slowly',
        'a band of churning jade water with foam caps along its top, tiling sideways',
        'medium'),
    job('np-hoist-gear', R16, True,
        f'pixel art sheet of separate game sprites of raider lifting gear made of timber, bamboo and rope, straight side view, two rows, each whole: a sheer-legs crane, two tall thick poles lashed together at the top with a wooden pulley block hanging from the lashing; a hand windlass, a rope drum on a timber frame with two crank handles; one big wooden pulley wheel seen exactly face-on as a flat round disc with four spokes and a hub hole; a counterweight, a bamboo basket of stones on a short rope; a wooden sluice board in a stone frame, shut; the same sluice board raised, open, with its lever up; grey-brown timber, pale gold bamboo and tan rope lit by {L_ALL}, wide gaps between the poles and no fine lattice, no water, {NOS}',
        'the turning parts of the two lifts, each its own sprite: the sheer-legs and the windlass over the dig pit, the pulley wheel that turns, the counterweight, and the sluice whose opening floods the well (16:9, magenta)', '1.0', 'sheer-legs 60 × 100 w, windlass 50 × 40 w, pulley wheel 20 w, counterweight 16 × 30 w, sluice 30 × 40 w',
        '`key 0.2`, `pieces`',
        'a sheer-legs crane, a hand windlass, a pulley wheel face-on, a basket counterweight, a sluice board shut and open',
        'medium'),
])

DOOR_TEXT = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'laterite steps rising from the ground to a low stone porch, then the left side wall of a small old Khmer gate '
    'pavilion, the gate lodge of a temple enclosure: one square room of big weathered rust-red laterite blocks on a '
    'low moulded base with a door frame of pale honey sandstone, under {roof}, the whole roof shown; that left side '
    'wall faces the steps and holds the only entrance, one tall open doorway between two plain round sandstone '
    'colonettes under a pointed pediment carved with leaf scrolls, seen at an angle, its door frame drawn in '
    'perspective and its inside {inside}, so someone climbing the steps from the '
    'left walks straight into it; the front wall turns away to the right and has no door, only one blind window '
    'filled with five solid turned stone balusters that are not see-through, an orange marigold garland hung beside '
    'the doorway, grey-green lichen and small ferns on the stones, {foot}, {light}, rust-red laterite and pale honey '
    'sandstone, the whole building small in the middle of the picture with wide empty space above its roof and on '
    'both sides, nothing touching the edges of the picture, no ground and no ledge under it, no plants at its foot, '
    'no water, no people, no statues, no human figures, no faces, no flags, no signs, no letters, no text, no mist, '
    'no glow, no light rays, no pink, no purple'
)
DOOR_FIRST = {
    'inside': 'a deep warm dark brown that is almost black',
    'foot': (
        'the steps and the building stand together on one flat level ground line along the very bottom, '
        'nothing under them, no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight '
        'horizontal line'
    ),
    'light': L_ISLE,
}
# the tall door's ground line was painted across the whole picture, so it says nothing lies under it,
# and its doorway is a named mid colour, as "almost black" came out black
DOOR_TALL = {
    'inside': 'a warm mid grey-brown',
    'foot': (
        'the feet of the steps and of the building level with one another with nothing under them, no ground '
        'strip, no ground line, no dirt, no roots, no rocks, no leaf piles, no slope'
    ),
    'light': K_ISLE,
}
ROOF = 'a low roof of two stepped corbelled stone tiers with a row of small lotus-bud finials along its ridge'
ROOF_TALL = (
    'a tall roof of four stepped corbelled stone tiers, each smaller than the one under it, ending in one big '
    'lotus-bud finial, the roof as tall as the room under it'
)
DOOR_USE = (
    'the END door of Neak Pean: the west gate pavilion on its quay at the far end of the Island, which the heroes '
    'walk into after the boss; Phnom Banan starts on it turned round, at the foot of its hill stair'
)
DOOR_SHOW = (
    'laterite steps on the left up to a porch, the left side wall with the only doorway (warm dark inside) between '
    'two colonettes under a leaf-scroll pediment, the front wall turning away with a blind baluster window and no '
    'door, a stepped stone roof with lotus-bud finials; ONE flat ground line under steps and building'
)

DOOR = ('The end door', [
    job('np-door-end', R1, True, DOOR_TEXT.format(roof=ROOF, **DOOR_FIRST),
        DOOR_USE + ' (1:1, magenta)', '1.0', 'about 170 × 190 s, as `pine-ridge.png`',
        '`purekey`, `key 0.2`; check the bottom row is one straight line',
        DOOR_SHOW,
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles'),
    job('np-door-end-tall', R9, True, DOOR_TEXT.format(roof=ROOF_TALL, **DOOR_TALL),
        DOOR_USE + ', with a taller roof (9:16, magenta)', '1.0', 'about 150 × 230 s',
        '`purekey`, `key 0.18`; use it only if neither 1:1 picture passes, or if a taller roof reads better against Phnom Banan\'s hill',
        'laterite steps on the left up to a porch, the left side wall with the only doorway (warm mid grey-brown inside) between two colonettes under a leaf-scroll pediment, the front wall turning away with a blind baluster window and no door, a tall stepped stone tower roof with a lotus-bud finial; steps and building level, nothing under them',
        'high'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'soft warm white-gold rim light from the upper left and cool teal shade on his right side'
RAIDER_KEYED = f'soft warm white-gold rim light from the upper left, {shaded("cool teal", "figure")}'

RAIDERS = ('Raiders (reference pictures)', [
    job('np-diver', R1, True,
        f'{RAIDER}, crouched ready pose with a short two-pronged fish spear held low in both hands, a lean wiry lake raider with sun-browned wet skin and a shaved head, a faded red checkered krama tied round his brow, a short hollow reed held in his teeth for breathing under water, a dark wet sleeveless tunic and a knee-length dark teal wrap tied between his legs, cloth wraps on his forearms, bare feet, a small bamboo fish pot and a coil of cord at his belt, strands of green water weed on one shoulder, {RAIDER_LIGHT}, no drops, {BODY}',
        '`diver` concept and stance: the Reed Diver waits under the water breathing through a reed and bursts out beside a stone or a kerb (stand-in: `assassin`, coming in by `burrowIn`) (1:1, magenta)', '1.0', 'body 54 s tall',
        '`purekey`, `key 0.07`, `match`',
        'a lean wet raider with a breathing reed in his teeth, a red krama on his brow, a two-pronged fish spear held low, water weed on his shoulder; body only',
        'medium'),
    job('np-prow', R1, True,
        f'{RAIDER}, standing guard pose braced behind a big wooden boat prow board that he holds upright in front of him like a tall shield with his left arm through two rope loops, the prow board plain smooth flat wood painted in three wide solid bands of worn ochre and teal with a plain rounded curl at its top, no carving on the board, no marks, no patterns, no lettering, no glyphs, a huge broad heavy lake raider with sun-browned skin, a faded red checkered krama round his neck, a sleeveless padded brown vest, a wide cloth belt, dark trousers rolled to the knee and bare feet, in his right hand a long heavy wooden paddle held like a club, {RAIDER_KEYED}, no eyes, no face, no letters and no symbols painted on the board, nothing under his feet, no shadow strip, {BODY}',
        '`prow` concept and stance: the Prow Bearer walks behind a boat\'s prow board as his shield and swings a paddle (stand-in: `shield`) (1:1, magenta)', '1.0', 'body 62 s tall, wide',
        '`key 0.07`, `match`',
        'a huge raider behind a tall plain prow board in ochre and teal bands held as a shield, a heavy paddle in his other hand; no eyes, marks or lettering on the board',
        'low'),
    job('np-rider', R16, True,
        f'pixel art game character sprite, detailed like a modern 16-bit fighting game, straight side view facing left, one clean figure whole and complete: a stocky lake raider with sun-browned skin riding bareback on a big slate-grey water buffalo at a full run, the buffalo with wide swept-back horns, its head low and stretched forward, its legs in a running stride, a rope halter and a red checkered krama tied round its neck, the raider leaning forward with his knees gripping, a straw hat tied on his back, a sleeveless brown vest and rolled dark trousers, swinging a long thick bamboo pole level in one hand, {RAIDER_LIGHT}, no saddle, no armour on the buffalo, no drops, no splashes, {BODY}',
        '`rider` concept: the Buffalo Rider charges along the sandbar beside Balaha and swings his pole across; struck, the raider falls into the shallows and his buffalo trots away unhurt (stand-in: `hound`, at one and a half times its size) (16:9, magenta)', '1.0', 'about 150 × 110 s, the rider\'s head 100 s over the hooves',
        '`purekey`, `key 0.14`, `match`',
        'a raider bareback on a running water buffalo, a long bamboo pole swung level, facing left; body only',
        'medium (a rider and a mount as one figure)'),
])

BOSS_LOOK = (
    'a graceful golden mermaid of Khmer legend, a young woman with warm brown skin and long black hair, on her '
    'head a tall pointed golden Khmer dancer crown with small side wings, a wide golden collar over her shoulders, '
    'golden arm bands and bracelets, a fitted high-necked bodice of gold cloth with a jade-green sash, and from '
    'the waist down a long strong fish tail covered in bright gold scales with a red-orange edge on each fin, '
    'two small side fins at her hips and one wide fan-shaped tail fin'
)
BOSS_LIGHT = 'strong bright white-gold rim light from the upper left and cool teal-blue shade on her right side'
BOSS_KEYED = f'strong bright white-gold rim light from the upper left, {shaded("cool teal-blue", "figure")}'
# the bodice came as a bra top over a bare midriff, so a picture reworded after review says what it covers
BOSS_DRESSED = (
    'her gold bodice covering her whole body from her neck down to where her scales begin, no bare midriff, no '
    'bare belly, no bra top'
)
BOSS_END = 'calm and proud with a small smile, no weapon, no trident, no shell, no mirror, no wings, no halo'

BOSS = ('Boss: Sovanmacha (reference pictures)', [
    job('np-boss', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side three-quarter view facing left, one clean figure whole and complete, {BOSS_LOOK}, risen upright and balanced on the strong curl of her tail as if she stood half out of water, her tail curving down and back to the right with the fan fin raised, one hand held up with its fingers bent back in a Khmer dance gesture and the other hand low at her side, {BOSS_LIGHT}, the gold bright with hard pixel highlights and no glow painted round it, {BOSS_END}, {BODY}',
        'boss concept, risen from the pool: the reference the animation tool works from (stand-in body: `crocKing`, who also fights from a pool) (1:1, magenta)', '1.0', 'in a 256 × 160 s frame: body 110 s tall above the water line, the whole tail 190 s long, the water line at row 130',
        '`purekey`, `key 0.15`, `match` 48 colours',
        'Sovanmacha risen on the curl of her tail: a tall pointed golden crown, a golden collar, a gold bodice with a jade sash, a long gold-scaled tail with a fan fin, one hand in a dance gesture; body only',
        'high', 'the reference every boss frame is drawn from; she must stay graceful and fully dressed, with no weapon'),
    job('np-boss-leap', R16, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, straight side view facing left, a wide leaping pose, one clean figure whole and complete, {BOSS_LOOK}, stretched out in a long level arc as at the top of a leap, her arms reaching forward to the left with both hands together, her back arched and her tail trailing level behind to the right with the fan fin spread wide, her hair streaming back, {BOSS_LIGHT}, the gold bright with hard pixel highlights and no glow painted round it, no motion lines, {BOSS_END}, {BODY}',
        'boss reference, the leap: how she looks stretched out as she crosses the terrace from pool to pool, for the leap and the dive (16:9, magenta)', '1.0', 'about 240 × 90 s in a 256 × 160 s frame',
        '`purekey`, `key 0.18`, `match` 48 colours',
        'the same mermaid stretched in a level arc, arms forward, tail trailing with the fin spread; body only',
        'medium'),
    job('np-boss-rest', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, side three-quarter view facing left, one clean figure whole and complete, {BOSS_LOOK}, {BOSS_DRESSED}, resting on her front with her two forearms folded flat one over the other on one straight level line in front of her chest, her elbows out to the sides, her chin resting on her folded forearms, her hands lying on her forearms and not on the ground, her shoulders and her back above the line, and her tail lifted in a lazy curl behind her to the right with the fan fin in the air, {BOSS_KEYED}, the gold bright with hard pixel highlights and no glow painted round it, no kerb, no stone, nothing under her, {BOSS_END}, {BODY}',
        'boss reference, at rest on the kerb: the moment after a tail slap when she can be struck, and how she yields at the end (1:1, magenta)', '1.0', 'about 150 × 110 s; her forearms\' line is the kerb\'s top',
        '`purekey`, `key 0.15`, `match` 48 colours',
        'the same mermaid leaning on folded forearms along one level line, her tail curled up behind; body only',
        'medium'),
    job('np-boss-things', R16, True,
        f'pixel art sheet of separate game sprites, the things of a golden mermaid of Khmer legend, small in the frame, each with a wide margin of flat magenta round it and nothing touching the edges of the picture, each whole and lying level or standing: one single small golden fish scale on its own, a flat rounded fan shape like a scallop shell with a bright rim, much smaller than the crown and not a fin; a pointed golden Khmer dancer crown with small side wings; a wide golden collar; two golden arm bands; one wide fan-shaped tail fin of gold scales with a red-orange edge; a cream-white lotus flower on a short stem; one low sandstone pedestal slab carried on the backs of four small golden carp; a row of five small golden carp swimming one behind another, five fish in the row; bright gold, pale sandstone and cream-white lit by {K_ALL}, the gold bright with hard pixel highlights and no glow painted round it, no water, {NOS}',
        'Sovanmacha\'s things as their own sprites: her crown and jewels for the frames, the scale she leaves (the charm), the lotus she gives, and her fish carrying a stone away as in the old story (16:9, magenta)', '1.0', 'crown 30 × 44 s, collar 40 × 16 s, tail fin 60 × 50 s, scale 16 × 16 s, lotus 20 × 24 s, carried slab 64 × 40 s, carp string 80 × 14 s',
        '`key 0.14`, `pieces`; check the cream lotus for a pink fringe',
        'her crown, her collar, arm bands, her tail fin, one golden scale, a cream lotus, a pedestal slab carried by four carp, a string of golden carp',
        'medium'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles with clear walkable top lines at many '
    'different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
# the island and the pools came drawn from above, so their mocks say the side view before anything else
MOCK_SIDE = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, seen exactly from the '
    'side at eye level, flat with no perspective, every floor and every pool seen edge-on as a level band with '
    'its top not visible, no view from above, no isometric view, the ground built from square block tiles with '
    'walkable top lines at many heights, the play plane a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, jade, turquoise, rust-red laterite and honey sandstone with pale gold light, '
    'no health bars, no score, no interface, no signs, no ladders, no flags, no banners, no symbols, no letters, '
    'no text, no pink, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('np-mock-edge', R16, False,
        f'{MOCK}, the bank of a great still reservoir lake in Cambodia on a hazy late morning: a high grassy dyke of rust-red laterite blocks at the upper left with a flight of low laterite steps going down to a middle terrace, a fish-drying rack and a dugout canoe turned upside down on trestles on the terrace, a bamboo fishing stage on tall legs, a sluice cut through the dyke with a plank bridge over it and a corbelled culvert cave under the terrace with a candle in it, a lower terrace with reeds and big clay jars, more steps down to a laterite landing at the water line with an open timber pavilion holding a bronze gong, the cut-off posts of an old boardwalk going out into the water, a white egret on the canoe, sugar palms and a stilt house behind, the wide still jade lake to the right with pale bare drowned trees and a small far island with a temple tower, {L_EDGE}, the dyke and the light both lead the eye down and to the right, {MOCK_END.format(where="standing on the middle terrace beside the canoe")}',
        'look target for the Baray\'s Edge (16:9, no key)', '—', 'one screen', 'not cut',
        'the dyke in three terraces going down to the water: steps, a sluice cut with a plank bridge and a culvert cave, the landing pavilion with its gong, the cut boardwalk, the far island',
        'medium'),
    job('np-mock-gallop', R16, False,
        f'{MOCK}, a great white horse galloping to the right over the surface of a wide still lake in bright hazy late morning with a small warrior on its back: the horse in the left third of the picture stretched out in a full gallop with rings of light on the water under its hooves and a fan of bright spray behind it, ahead of it a low sandbar of pale wet sand, a fish-trap fence of bamboo stakes standing in the water to be leapt, a raider on a long bamboo raft with a pole, a raider riding a water buffalo along the sandbar, a fisherman waving from a bamboo fishing stage on tall legs, pale bare drowned trees standing in the water in three depths, lotus leaves, a leaping silver fish, far ahead on the right a small island with tall trees and a temple tower, the whole scene mirrored in the still water with level bands of glitter, {L_BARAY}, long level streaks of speed, {MOCK_END.format(where="riding bareback on the white horse with one blade raised")}',
        'look target for the Gallop (16:9, no key)', '—', 'one screen', 'not cut',
        'Balaha at a gallop on the water in the left third with hoof rings and spray, a sandbar, a fence to leap, a raft raider, a buffalo rider, a fisherman on a stage, drowned trees, the island ahead',
        'medium'),
    job('np-mock-causeway', R16, False,
        f'{MOCK}, an old stone causeway standing broken in a still lake in clear late-morning light: at the lower left a landing slab and three stepping stones of stacked sandstone blocks rising in height out of jade water, then a standing length of grey-buff sandstone causeway on square piers with a fallen leaf-scroll lintel on it, from its broken end a raider boardwalk of bamboo and planks running level to the right on tall bamboo stilts, and under the boardwalk a low drowned embankment of the same grey-buff stone under a skin of moss-green algae with water lying over it ankle-deep, a gap of open water in the embankment, at the right a low stone quay with a bamboo barricade, a bamboo sheer-legs crane and a rope ferry raft on clay jars, pale bare drowned trees, lotus leaves and a white egret, the long side of a temple island with tall trees and a tower in the background on the right, the stones mirrored in the water, {L_CAUSE}, {MOCK_END.format(where="standing on the standing causeway")}',
        'look target for the Drowned Causeway (16:9, no key)', '—', 'one screen', 'not cut',
        'stepping stones up to a standing span, a bamboo boardwalk over a submerged embankment, a quay with a barricade and the ferry raft, drowned trees, the island behind',
        'medium'),
    job('np-mock-pools', R16, False,
        f'{MOCK_SIDE}, the stone kerbs between the square pools of a small ancient Khmer water temple under tall forest trees: a broad sandstone kerb with a lotus-petal lip at the left with a small stone chapel with a stepped roof standing on it and a carved elephant-head spout pouring an arc of water into a full pool, the pool a band of jade water seen from the side between two kerbs with lotus leaves on its level surface, a raider bamboo stage on stilts over the pool in two halves with a gap between them, a second kerb, then walked pool steps going down into a drained pool, a lower floor of cracked grey silt, a dredging punt on its side, silt baskets and a loot stage on bamboo legs, steps up again to a third kerb with a second chapel, a bamboo sheer-legs crane and a plank cradle hanging over a dig pit at the right, hanging boughs and vines along the top of the picture, behind it all far off a small temple tower on a round stepped base, the lowest rows of the picture the warm rust-red laterite face of the kerbs and not dark, {L_POOL}, {MOCK_END.format(where="standing on the first kerb in front of the chapel")}',
        'look target for the Four Pools (16:9, no key)', '—', 'one screen', 'not cut',
        'kerbs at one height with a full pool and a drained pool between them, two spout chapels, the stage over the water, the silt floor, the hoist over the pit, boughs overhead, the island tower behind',
        'medium'),
    job('np-mock-conduit', R16, False,
        f'{MOCK}, an old stone drain under the pools of a water temple: a corbelled laterite ceiling along the top of the picture with three openings in it, a slanting shaft of pale aqua daylight falling through each from the upper left, a low laterite floor at the left under a thin sheet of water with a heap of fallen blocks, a sump of deeper jade water with one square stone pier standing in it, a higher floor beyond it where the ceiling comes down low, a thin curtain of water falling from a slot in the ceiling, a stack of big sealed clay jars, raider timber props and a burning bamboo torch, steps down at the right to a round stone well with a bamboo raft on clay jars floating in it, corbelled side openings and pale tree roots on the back wall, rippling lines of water light on the walls, {L_DRAIN}, mid-bright and not dark, {MOCK_END.format(where="standing in the shallow water on the low floor")}',
        'look target for the Conduit (16:9, no key)', '—', 'one screen', 'not cut',
        'a corbelled ceiling with three daylight shafts, floors at two heights, a sump with a pier, a water curtain, the well and its raft at the right, water light on the walls',
        'medium'),
    job('np-mock-island', R16, False,
        f'{MOCK_SIDE}, the sandstone terrace of a small island temple in the middle of a wide square pool at bright glittering noon: one long level terrace across the middle of the picture seen edge-on, its front face of pale sandstone blocks showing with a lotus-petal lip along its top and its top surface not visible, a band of jade water along the bottom of the picture in front of its foot and jade water at both of its ends, two low pedestal slabs one block high standing on it, a low round well head at its left end, behind the terrace a round stepped base of lotus-petal rings with two great stone serpents coiled round it and a small sandstone tower with a lotus-bud crown, at the right end across a gap of water a small laterite gate pavilion with stone steps on its left and one doorway, a weathered stone statue of a galloping horse standing in the water, tall trees and piled white clouds behind, points of white-gold glitter all over the water, a golden mermaid with a tall pointed golden crown and a long gold-scaled tail risen half out of the water at the right end of the terrace with a sheet of bright water falling from her tail and small golden fish leaping, {L_ISLE}, {MOCK_END.format(where="standing on the terrace at the left facing her")}',
        'look target for the Island (16:9, no key)', '—', 'one screen', 'not cut',
        'the terrace between two pools with two pedestal slabs and the well head, the sanctuary with its serpents behind, the gate pavilion door at the right, the horse statue in the water, glitter, Sovanmacha risen at the right end',
        'medium'),
])
