from .common import (
    BODY, L_ALL, L_ARENA, L_COURT, L_MOAT, L_ROAD, L_WAY, NOS, PAL_ARENA, PAL_COURT, PAL_ROAD, PAL_WAY, R1, R9, R16, R21,
    RED, STONE, job,
)

DOOR_TEXT = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'laterite steps rising from the ground to a low stone porch, then the left side wall of a small ancient Khmer '
    'gate pavilion: one square room with walls of big rust-orange laterite blocks on a low moulded base {roof}, the '
    'whole roof shown; that left side wall faces the steps and holds the only entrance, one tall open doorway in a '
    'frame of orange-red sandstone with two slim colonnettes and a lintel carved with leaf scrolls, seen at an '
    'angle, its door frame drawn in perspective and its inside a deep warm dark brown that is almost black, so '
    'someone climbing the steps from the left walks straight into it; above the doorway one pointed pediment with '
    'a border of flame-shaped leaves that curls up into a point at each corner, filled with leaf scrolls; the '
    'front wall turns away to the right and has no door, only one blind window of five thick turned stone '
    'balusters set against solid stone, charcoal-grey lichen and olive moss on the stones, the steps and the '
    'building stand together on one flat level ground line along the very bottom, nothing under them, no roots, '
    'no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line, ' + L_ARENA + ', rust-orange '
    'laterite and orange-red sandstone, ' + RED + ', the whole building small in the middle of the picture with '
    'wide empty space above its roof and on both sides, nothing touching the edges of the picture, no ground and '
    'no ledge under it, no plants at its foot, no carved figures, no faces, no statues, no people, no flags, no '
    'signs, no letters, no text, no mist, no glow, no light rays, no pink, no magenta, no crimson, no purple'
)
ROOF = 'under a stepped roof of long curved stone slabs with a row of small stone finials along its ridge'
ROOF_TALL = (
    'under a stepped roof of long curved stone slabs, and rising from the middle of that roof a second smaller '
    'storey with its own small pointed pediment and a lotus-bud top, so the pavilion is twice as tall as its room'
)
DOOR_USE = (
    'the END door of Banteay Srei: the west gate pavilion at the far end of the platform, which the heroes walk '
    'into after the boss; Neak Pean starts on it turned round'
)
DOOR_SHOW = (
    'laterite steps on the left up to a porch, the left side wall with the only doorway in a sandstone frame '
    '(warm dark inside) under one flame-leaf pediment, the front wall turning away with a blind baluster window '
    'and no door, a stepped stone roof; ONE flat ground line under steps and building'
)

DOOR = ('The end door', [
    job('bs-door-end', R1, True, DOOR_TEXT.format(roof=ROOF),
        DOOR_USE + ' (1:1, magenta)', '1.0', 'about 170 × 190 s, as `pine-ridge.png`',
        '`purekey`, `key 0.2`; check the bottom row is one straight line',
        DOOR_SHOW,
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles'),
    job('bs-door-end-tall', R9, True, DOOR_TEXT.format(roof=ROOF_TALL),
        DOOR_USE + ', as a taller gate with a second storey (9:16, magenta)', '1.0', 'about 150 × 230 s',
        '`purekey`, `key 0.18`; use it only if neither 1:1 picture passes, or if a taller gate reads better against the towers',
        DOOR_SHOW + '; a second small storey with a lotus-bud top',
        'high'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'warm gold rim light from the left and umber shade on his right side'

RAIDERS = ('Raiders (reference pictures)', [
    job('bs-prybar', R1, True,
        f'{RAIDER}, braced ready pose holding a long heavy iron pry bar level in both hands like a quarterstaff, a short thickset temple raider with sun-browned skin and stone dust on his arms and shins, a brick-red and cream checkered krama tied round his head, a sleeveless padded tan vest, a long leather apron with two chisels and a mallet in its belt, wide dark trousers rolled to the knee, rope sandals, a coil of rope over one shoulder, {RAIDER_LIGHT}, {BODY}',
        '`prybar` concept and stance: the Pry Bar shoves with his long iron bar and pins a fighter against a wall or a gate; made for the tight courts (stand-in: `scrapper`) (1:1, magenta)', '1.0', 'body 54 s tall, bar 80 s long',
        '`purekey`, `key 0.07`, `match`',
        'a thickset raider with a long iron pry bar held level, a checkered krama headwrap, a leather apron with chisels; body only',
        'low'),
    job('bs-poler', R1, True,
        f'{RAIDER}, balanced ready pose with a very long bamboo punt pole held upright in both hands, its lower end shod with a short iron spike, a tall lean river raider with sun-browned skin, a wide conical palm-leaf hat, a faded brick-red and cream checkered krama round his neck, a short open tan jacket, dark trousers rolled above the knee, bare feet set wide apart, a short knife at his belt, {RAIDER_LIGHT}, {BODY}',
        '`poler` concept and stance: the Poler brings the raider boats alongside and jabs across the gap with his long pole (stand-in: `vulture`) (1:1, magenta)', '1.0', 'body 60 s tall, pole 120 s long',
        '`purekey`, `key 0.07`, `match`',
        'a lean raider in a conical palm-leaf hat with a very long iron-shod bamboo pole held upright; body only',
        'low'),
])

# every guardian is the temple stone come to life, so he is asked for in the stone own words
GUARD = (
    'a temple guardian statue carved of red sandstone that has come to life, the broad body of a strong man with '
    '{head}, a wide carved collar, armbands and wrist bands, a short pleated cloth with a carved belt and one long '
    'sash end, bare feet, every part of him is carved stone with fine chisel lines, hairline cracks and patches '
    'of charcoal-grey lichen and olive moss, burnt orange in the light and deep red-brown umber in the shade, '
    + RED + ', his eyes plain carved stone with no glow painted in them'
)
GUARD_LIGHT = 'warm gold rim light from the upper left and umber shade on his right side'
MONKEY = 'the head of a monkey, a short muzzle, round ears and a small pointed crown'
LION = 'the head of a lion, a wide jaw with carved teeth and a mane carved in tight round curls'
BIRD = 'the head of a bird of prey, a strong hooked beak, round eyes and a small feather crest, and no wings'
KNEEL = (
    'kneeling on his right knee with his left knee raised, his left hand resting on the raised knee and his right '
    'hand on the top of a short stone club that stands on the pedestal beside him'
)

GUARDIANS = ('The kneeling guardians (reference pictures and the statues themselves)', [
    job('bs-guard-kneel', R16, True,
        f'pixel art sheet of 3 separate game sprites, straight side view facing right, three kneeling guardian statues of an ancient Khmer temple in one row standing apart, each on its own low square moulded stone pedestal on one flat foot line, each a strong man carved in stone {KNEEL}, each with a wide carved collar, armbands and a short pleated cloth: the first has {MONKEY}; the second has {LION}; the third has {BIRD}; each statue and its pedestal of {STONE}, still, calm and whole, eyes plain carved stone, lit by {L_ARENA}, the same size and the same pose in all three, nothing broken, no weapons but the club, {NOS}',
        'the guardians asleep: set on their pedestals in the Courts and on the Central Platform, as dressing, until their wave wakes them; the pose a beaten guardian goes back to (16:9, magenta)', '1.0 behind the fighters', 'each statue about 60 × 68 s (30 × 34 w) on a pedestal 28 × 24 s',
        '`key 0.13`, `pieces`; cut each statue from its pedestal on the pedestal top row',
        'three kneeling stone guardians on pedestals, monkey-headed, lion-headed and bird-headed, one hand on the raised knee and one on a short club',
        'high (three statues in one pose; red stone on magenta)', 'the mission is named for them; a head can come human, or the three in three different poses'),
    job('bs-guard-wake', R21, True,
        f'pixel art sprite sheet, 4 frames in one row, the same monkey-headed stone guardian statue in every frame, straight side view facing right, each frame the same size with the same low square stone pedestal in the same place: frame 1 {KNEEL}, still as a statue; frame 2 the same pose with his head lifted and turned to look ahead and his left hand leaving his knee; frame 3 half risen, one foot planted on the pedestal, lifting the club; frame 4 standing upright on the pedestal with the club held ready across his body; {GUARD.format(head=MONKEY)}, lit by {L_ARENA}, no dust, no cracks of light, {NOS}',
        'how a guardian wakes, in four key poses: the animation tool draws the lion and the bird from the same four (21:9, magenta)', '1.0', '4 cells of about 80 × 110 s',
        '`key 0.2`, cut in fourths; `bs-fx-wake` and `bs-fx-dust` are laid on it in code',
        'the monkey guardian: kneeling, head lifted, half risen, standing on his pedestal with the club ready',
        'medium (four key poses of one figure)'),
    job('bs-guard-monkey', R1, True,
        f'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing right, one clean figure whole and complete, low crouched ready pose on bent legs with one hand near the ground and a short stone club held back in the other, lean and quick, {GUARD.format(head=MONKEY)}, {GUARD_LIGHT}, {BODY}',
        '`gmonkey` concept and stance: the Monkey Guardian leaps the length of a court and strikes as he lands (stand-in: `assassin`) (1:1, magenta)', '1.0', 'body 52 s tall crouched',
        '`purekey`, `key 0.07`, `match`',
        'a lean stone guardian with a monkey head in a low crouch with a short stone club; carved stone all over; body only',
        'medium (red stone on a magenta ground)'),
    job('bs-guard-lion', R1, True,
        f'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing right, one clean figure whole and complete, wide planted guard pose holding a long heavy stone mace upright in both hands in front of him, huge, broad and slow, {GUARD.format(head=LION)}, {GUARD_LIGHT}, {BODY}',
        '`glion` concept and stance: the Lion Guardian holds a doorway, takes many blows, and brings his mace down in a slam that shakes dust from the lintels (stand-in: `tombguard`) (1:1, magenta)', '1.0', 'body 66 s tall, wide',
        '`purekey`, `key 0.08`, `match`',
        'a huge stone guardian with a lion head and a carved curled mane, a long stone mace upright in both hands; body only',
        'medium (red stone on a magenta ground)'),
    job('bs-guard-garuda', R1, True,
        f'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing right, one clean figure whole and complete, upright fighting pose on the balls of his feet with one knee lifted and a short stone baton in each hand, tall and light, {GUARD.format(head=BIRD)}, {GUARD_LIGHT}, {BODY}',
        '`ggaruda` concept and stance: the Garuda Guardian hops back out of reach and comes in with a diving kick (stand-in: `vulture`) (1:1, magenta)', '1.0', 'body 60 s tall',
        '`purekey`, `key 0.07`, `match`',
        'a tall stone guardian with the head of a bird of prey, a baton in each hand, one knee lifted, no wings; body only',
        'medium (red stone on a magenta ground)'),
])

BOSS_LOOK = (
    'a giant demon king of an old Khmer legend, carved of red sandstone that has come to life, three times as '
    'tall as a man and very broad: one great fierce mask face with round bulging eyes, a broad nose and a wide '
    'mouth with two short tusks, and rising above it a tall tower of nine smaller faces of the same kind stacked '
    'in three tiers of three under one pointed crown, a huge chest with a wide carved collar of dull gold, heavy '
    'armbands and wrist bands of dull gold, a short pleated cloth with a jewelled belt and one long sash end, '
    'thick legs with ankle rings and bare feet, and behind each shoulder a fan of four more stone arms spread '
    'like the spokes of a wheel, so that he has ten arms in all, every part of him is carved stone with fine '
    'chisel lines, hairline cracks and patches of charcoal-grey lichen, burnt orange in the light and deep '
    'red-brown umber in the shade, ' + RED + ', his eyes plain carved stone with no glow painted in them'
)
BOSS_LIGHT = 'strong warm gold rim light from the upper left and umber shade on his right side'

BOSS = ('Boss: Krong Reap (reference pictures)', [
    job('bs-boss', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side three-quarter view facing right, standing idle pose, one clean figure whole and complete, {BOSS_LOOK}, standing with his feet wide apart, his two great front arms held low with the fists closed and the eight arms behind his shoulders spread wide and still, {BOSS_LIGHT}, no weapons, no flying cloth trails, no banner or flag on his back, no halo, {BODY}',
        'boss concept, idle: the reference the animation tool works from (stand-in body: `guardian`) (1:1, magenta)', '1.0', 'in a 256 × 160 s frame: body 132 s tall to the crown, the arm fans 180 s wide, feet at (128, 156)',
        '`purekey`, `key 0.15`, `match` 48 colours',
        'Krong Reap standing: one great mask face under a tower of nine small faces in three tiers, ten stone arms (two in front, a fan of four behind each shoulder), gold collar and bands; body only',
        'high (many heads and many arms in red stone on magenta)', 'the reference every boss frame is drawn from; the heads must stack in tiers and the arms must fan'),
    job('bs-boss-cast', R16, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side view facing right, a wide low pose, one clean figure whole and complete, {BOSS_LOOK}, down on his right knee with his left knee raised, his two great front arms driven down with both hands gripping the edge of the ground in front of him as if to lift it, his back bent with the effort and the eight arms behind his shoulders thrown wide open, the tower of faces tipped forward, {BOSS_LIGHT}, no ground drawn, no cracks, no dust, no weapons, no banner or flag on his back, {BODY}',
        'boss reference, the Mountain Shake: how he looks on one knee with every arm open, for the shake and the slab tip; it is the pose of his own carving (16:9, magenta)', '1.0', 'about 230 × 130 s in a 256 × 160 s frame',
        '`purekey`, `key 0.17`, `match` 48 colours',
        'the same giant on one knee, both front hands gripping the ground to lift it, the eight back arms thrown wide; body only',
        'medium'),
    job('bs-boss-parts', R16, True,
        f'pixel art sheet of separate game sprites, the parts of a giant demon king of living red sandstone, each whole and apart: a fan of four stone arms joined at one shoulder root, closed together; the same fan half open; the same fan fully open like the spokes of a wheel; one great stone hand open with its fingers spread; the same hand as a closed fist; and the tall tower of nine small fierce mask faces in three tiers of three under one pointed crown, alone; carved stone with chisel lines, hairline cracks and charcoal-grey lichen, dull gold wrist bands, burnt orange in the light and deep red-brown umber in the shade, {RED}, lit by {L_ALL}, eyes plain carved stone, no glow, {NOS}',
        'the moving parts of the boss as their own sprites: the arm fan in three spreads (drawn behind each shoulder and opened in code), his hand open and closed (the slam), the tower of faces (it tips and turns) (16:9, magenta)', '1.0', 'fan 90 × 90 s open, hand 40 × 36 s, face tower 44 × 70 s',
        '`key 0.14`, `pieces`',
        'an arm fan closed, half open and fully open, a great hand open and as a fist, the tower of nine faces',
        'medium'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles of one kind with softly rounded rims and '
    'corners, all in one palette, with clear walkable top lines at many different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, burnt orange, apricot, umber and olive with a pale dawn sky, '
    'no health bars, no score, no interface, no signs, no ladders, no flags, no banners, no symbols, no letters, '
    'no text, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('bs-mock-road', R16, False,
        f'{MOCK}, a red earth village road on a dike between flooded rice paddies at first light: a low road at the left, a village house on stilts whose plank deck stands over the road, low grassy earth steps up onto a higher dike, a gap in the dike with a plank walkway over a water channel, a palm-sugar camp with a clay stove and a wide pan and a rack of bamboo tubes, a bamboo platform lashed between two tall sugar palms, a step up to a higher bank with a raider stone sledge, and at the right a footbridge of two palm trunks over a stream with stepping stones under it, tall sugar palms, a water buffalo and a white egret in the paddy, low mist on the water, clay lamps still burning, far off on the right three small pointed towers of red stone above the trees, a blue-teal sky with a rose-gold band low on the left, the ground all in {PAL_ROAD}, {L_ROAD}, the road and the light both lead the eye to the right, {MOCK_END.format(where="standing on the low road under the stilt house")}',
        'look target for the Sugar-Palm Road (16:9, no key)', '—', 'one screen', 'not cut',
        'the road at three heights, the stilt house deck over it, the sluice gap under a plank, the palm-sugar camp, a bamboo platform between palms, the palm-trunk bridge at the right, the towers far off',
        'medium'),
    job('bs-mock-causeway', R16, False,
        f'{MOCK}, an old laterite temple causeway in dry forest at sunrise: a long low causeway of pitted red-brown laterite blocks with a row of low stone boundary posts with lotus-bud tops, low steps up to a higher gallery plinth with square sandstone pillars carrying stone beams that fighters can stand on, a slumped stretch crossed by raider planks on trestles with a dry ditch under it, a step up to a terrace in front of a small gate pavilion of carved orange-red stone with two stacked pointed pediments with flame-shaped tips, a raider gate of sharpened logs in its doorway, a stack of timber props and a tarped stack of crates, tall forest trees, behind the gate the tops of three pointed towers, a pale gold sunrise sky, the ground all in {PAL_WAY}, {L_WAY}, {MOCK_END.format(where="standing on the low causeway between the posts")}',
        'look target for the Causeway (16:9, no key)', '—', 'one screen', 'not cut',
        'the causeway with its posts, the gallery plinth with pillars and beams, the slumped stretch under raider planks, the terrace and the carved east gate with a log barrier in it',
        'medium'),
    job('bs-mock-moat', R16, False,
        f'{MOCK}, the crossing of a wide still temple moat in the early morning: laterite landing steps at the left going down to the water, three low craft in a row on the water with small gaps between them, a long bamboo raft, a wide plank rope ferry with a post at each end and a rope running through the posts from bank to bank, and a second bamboo raft, a long narrow raider dugout coming alongside with two raiders standing in it, a palm trunk drifting toward the rafts, lotus leaves with cream-white flowers, an egret lifting off, across the water the whole small temple of orange-red stone behind its low laterite wall with three pointed towers mirrored in the water, at the right a laterite landing with a tall timber hoist frame and a plank pallet hanging on ropes, gold glitter on jade-green water, {L_MOAT}, {MOCK_END.format(where="standing on the rope ferry")}',
        'look target for the Moat (16:9, no key)', '—', 'one screen', 'not cut',
        'two bamboo rafts and the rope ferry in a row on the water, a raider dugout alongside, a drifting trunk, lotus, the temple mirrored across the water, the hoist on the far landing',
        'medium'),
    job('bs-mock-courts', R16, False,
        f'{MOCK}, the narrow courts of a small ancient Khmer temple of finely carved orange-red sandstone in the morning: at the upper left the top of a laterite wall with a raider hoist landing, a timber ramp of low steps coming down into a narrow paved court, a low gate with a thick stone lintel only a little higher than a man with a raider barricade of beams and sandbags in it, a second narrow court with two kneeling stone guardian statues with animal heads on low pedestals, one of them with two points of pale ice-blue light in its eyes, low steps up to a raised terrace in front of a small library building with three stacked pointed pediments with flame-shaped tips, a second low gate, and at the right bamboo scaffold decks stepping up over the last court, crates under tarps and sandbags, every wall carved with leaf scrolls, shafts of gold sun slanting in from the upper left, the ground all in {PAL_COURT}, {L_COURT}, {MOCK_END.format(where="standing in the first narrow court")}',
        'look target for the Courts (16:9, no key)', '—', 'one screen', 'not cut',
        'the wall walk and the ramp down, two low gates with heavy lintels, narrow courts between them, kneeling guardians on pedestals (one waking), the library with stacked pediments, scaffold decks stepping up at the right',
        'medium'),
    job('bs-mock-arena', R16, False,
        f'{MOCK}, the central platform of a small ancient Khmer temple of finely carved orange-red sandstone in bright morning light: a low paved court at the left with a heap of fallen bamboo scaffold, low steps up onto a raised platform whose floor is three great paving slabs, one of them tipped like a see-saw with dust rolling off it, a row of kneeling stone guardian statues with animal heads on pedestals along the back, behind them three small pointed sanctuary towers, a raider timber gantry over the platform with a sling of stone blocks hanging from it and one sling falling, at the far right a small laterite gate pavilion with steps and one doorway, and on the platform a giant demon king of living red stone down on one knee with ten arms spread in two fans and a tall tower of small faces above his own, gripping the floor to heave it up, pale ice-blue light in the cracks of the floor, the ground all in {PAL_ARENA}, {L_ARENA}, {MOCK_END.format(where="standing at the left facing him")}',
        'look target for the Central Platform (16:9, no key)', '—', 'one screen', 'not cut',
        'the platform of three great slabs (one tipped), the kneeling guardians along the back, the three towers, the gantry with its sling loads, the gate door at the right end, Krong Reap on one knee',
        'medium'),
])
