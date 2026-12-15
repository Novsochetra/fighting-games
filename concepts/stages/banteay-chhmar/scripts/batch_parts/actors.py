from .common import (
    BODY, L_ALL, L_BARAY, L_BRONZE, L_CAUSE, L_GALLERY, L_HEAP, L_SANCT, L_YARD, KEYED_END, KEYED_FIGURES_END, PLATE_END,
    R1, R9, R16, R21, STONE, WATERLINE, job,
)

TIMBER = 'thick square timber lashed with rope, weathered grey-brown, with no fine lattice'
# stone that carries: the boat and the shields are the wall's own carving, so they are its stone and whole
LIVING = (
    'all one weathered grey-buff sandstone with chisel marks and pale grey-green lichen, old carving come alive, '
    'whole and undamaged with no cracks and no broken parts'
)

RIDES = ('The crossings: the war boat, the rope-way, the incline and the bridge of shields', [
    job('bc-warboat', R21, True,
        f'pixel art game sprite, straight side view at eye level, one long old Khmer war boat carved from stone and afloat, facing right, whole and complete: a long low narrow hull with a flat level deck that runs straight from end to end, at the right end a high upswept prow carved as the head of a crested serpent with an open mouth, at the left end a high curled stern like a tail, along the whole side of the hull below the deck a row of twelve round shields carved in low relief and between them the heads and shoulders of seated rowers as flat low carving that is part of the hull, the deck itself clear and empty with only a low raised rim along its far edge, the deck is ten times as long as the rim is tall so fighters can stand and fight on it, {LIVING}, lit by {L_CAUSE}, the hull {WATERLINE}, no oars, no mast, no sail, no cabin, no roof, no separate figures standing on the deck, no eyes painted on it, {BODY}, clear readable details, dark outlines',
        'the war boat that rows out of the wall, body only: it brings stone soldiers across the moat and then carries the heroes over; a fight is on its deck (21:9, magenta)', '1.0', 'about 330 × 100 s (deck 128 w long on the base line, prow 44 w and stern 36 w over it, hull 14 w down to the water line)',
        '`purekey`, `key 0.21`; the oars are `bc-warboat-oars`, behind and in front of the hull; mirrored in `bc-moat-plane`',
        'a long stone war boat facing right: a flat clear deck, a serpent-head prow, a curled stern, a row of round shields and rowers in low relief along its side; cut flat at the water line',
        'high (the deck must come flat, clear and long; a boat wants a crew, a sail or a cabin)', 'the ride the mission is remembered by; it must be stone, whole, and have a deck to fight on'),
    job('bc-warboat-relief', R16, True,
        f'pixel art sheet of 3 separate game sprites, straight front view, in one row with wide gaps of flat magenta between them, the same long sandstone wall panel in three states, each the same size: on the left the panel with one long war boat carved on it in flat low relief, facing right, with a serpent-head prow, a curled stern, a row of round shields along its side and a band of carved wave lines under it; in the middle the same panel with the boat\'s prow and the front half of its hull now round and solid and standing out from the wall while its stern is still flat carving; on the right the same panel with only an empty smooth shallow hollow in the exact shape of the boat above the same band of wave lines; all one weathered grey-buff sandstone with pale lichen and the fine joints of the wall\'s blocks, the hollow a little darker slate-buff and not black, lit by {L_GALLERY}, no cracks, no rubble, no broken stone, no glow, no dust, no water, {KEYED_FIGURES_END}',
        'how the war boat leaves the wall and goes back into it: the panel in `bc-wall-boats` at the gallery\'s water stair; the hollow is shown while the boat is out. Nothing breaks (16:9, magenta)', '1.0, behind', '3 panels of about 150 × 60 s (75 × 30 w each)',
        '`purekey`, `key 0.11`, cut in thirds; played backward when the boat comes home',
        'one wall panel three times: a war boat carved flat, the boat half out of the stone, and the panel with an empty hollow in the boat\'s shape',
        'high (the same panel in three states)'),
    job('bc-warboat-oars', R21, True,
        f'pixel art sprite sheet, 3 rows one above another, each row a separate frame, with a wide band of flat magenta between the rows and a wide margin of flat magenta on all four sides, small: every row six short stone oars in a line with wide even gaps between them, each a straight shaft with a leaf-shaped blade at its lower end, each oar short, about a sixth as tall as the row is long, straight side view; top row all six oars leaning forward to the right at the same 30 degree slant, parallel; middle row all six oars standing straight upright, parallel; bottom row all six oars leaning back to the left at the same 30 degree slant, parallel; the oars of one row never cross each other and never reach into the next row, the tops of the oars on one level line and the blades ending on one level line in every row, all one weathered grey-buff sandstone lit by {L_CAUSE}, same size in every row, only the oars, no boat, no hands, no rowers, no water, {KEYED_END}',
        'the war boat\'s oars as their own sprite, drawn in front of its hull and dipping together, so the boat rows without a single rower being drawn (21:9, magenta)', '1.0', '3 cells of 256 × 44 s (the row 128 w long, each oar 22 w)',
        '`key 0.19`, cut in thirds; `bc-fx-splash` gives the swirls',
        'the same row of six short stone oars three times, one row each: slanted forward, upright, slanted back; no oar crossing another',
        'medium (three frames of one row)'),
    job('bc-boat-landing', R1, True,
        f'pixel art game set piece sprite, the water gate of an old Khmer temple gallery, seen exactly from the side at eye level, its top surface not visible, drawn as a flat edge-on profile, small in the middle of the picture with a wide margin of flat magenta on all four sides: a low stone landing four blocks wide, one flat straight front of big grey-buff sandstone blocks with a flat level top line; on it two square sandstone pillars standing in one flat row, one near each end, carrying one plain straight lintel with leaf scrolls, an open porch with nothing inside it and flat magenta between the pillars; at the landing\'s left end three stone steps drawn as a flat stepped profile going down to the left; grey-buff sandstone with pale lichen and a dark green water-stain line along the lowest course, lit by {L_CAUSE}, the bottom edge of the landing straight and level, nothing under it, no water painted, no ground strip, no paving seen from above, no roof, no doors, no faces, no statues, {KEYED_END}',
        'the gallery\'s water gate, where the war boat sets the heroes down; the quay at the foot of the causeway\'s water stair, where it comes in, is cut from the first painting (1:1, magenta)', '1.0', 'quay 48 × 24 w; water gate 64 × 70 w with its landing 16 w over the water line',
        '`key 0.2`, one sprite; the landing\'s top is on the base line, level with the boat\'s deck',
        'the water gate alone, flat from the side: a stone landing with an open two-pillar porch and steps into the water',
        'medium'),
    job('bc-ropeway-cradle', R1, True,
        f'pixel art game sprite, straight side view at eye level, one raider rope-way cradle hanging in the air, whole and complete: a wide flat level deck of thick planks on two long timber bearers, along the back of the deck a single low rail on three short posts, from each end of the deck two thick ropes rising and leaning inward to one heavy timber trolley beam above the middle, and on that beam two big grooved wooden wheels side by side, one a little higher than the other, as if they ran on a rope that slants down to the right, a short wooden brake lever on the beam, an empty rope sling and one sandbag on the deck, the deck is level although the wheels are on a slant, the deck is five times as wide as the rail is tall so a fighter can stand on it, the open space between the ropes, the rail and the deck is flat magenta, {TIMBER}, tan rope and dark iron lit by {L_ALL}, solid shapes with no mesh, no net, no cage, no roof, no walls, no long rope drawn through the wheels, {BODY}, clear readable details, dark outlines',
        'the rope-way cradle, body only: the raiders slide cut carvings down it from the wall top into the yard; the heroes ride it (1:1, magenta)', '1.0', 'about 200 × 170 s (deck 96 w wide, rail 8 w, trolley wheels 76 w up)',
        '`purekey`, `key 0.2`; the slanted rope is a line in code through its two wheels',
        'a wide plank cradle hung by four ropes from a trolley beam with two grooved wooden wheels set on a slant, a low back rail, a brake lever',
        'high (a cradle wants to be a cage, a basket or a cable car)', 'the deck must be open, level and wide enough to fight on, and the wheels must sit on a slant'),
    job('bc-ropeway-stations', R16, True,
        f'pixel art sheet of 2 separate game set piece sprites, straight side view, standing apart with a wide gap of flat magenta between them, each on its own flat foot line: on the left the top station of a raider rope-way, a tall A-shaped frame of two thick timber legs with a cross beam, a big wooden rope drum with two crank handles at its foot, a heavy rope going from the drum up over a wooden wheel at the top of the frame and then off to the right and down at a slant, cut off, two sandbags and a wooden chock; on the right the bottom station, a low heavy timber anchor frame braced with two slanting props and weighed down with a pile of sandbags and one squared stone block, a heavy rope coming in from the upper left at the same slant, cut off, and tied round its beam, with a landing deck of thick planks two blocks wide in front of it; {TIMBER}, tan rope and plain sacking lit by {L_ALL}, the space inside the A-frame flat magenta, no ladder, no rungs, no steps, {KEYED_END}',
        'the two ends of the rope-way: the top station on the gallery wall\'s top and the anchor in the Numbering Yard; both rope ends leave at the same slant so code can draw the rope between them (16:9, magenta)', '1.0, behind', 'top station 60 × 80 w; anchor 70 × 36 w with its landing deck on the yard\'s walk line',
        '`key 0.22`, `pieces`',
        'a timber A-frame with a rope drum and a rope leaving down to the right, and a low sandbagged anchor frame with a plank landing',
        'medium (the two rope ends must leave at one slant)'),
    job('bc-shaft-wall', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, the inner side of a great temple gallery wall seen from the court behind it, the wall fills the whole picture from edge to edge, from the top down: a band of broken corbelled vault stones with dry grass and a small fig sapling on the wall\'s top; courses of big plain grey-buff sandstone blocks with one long band of carved leaf scrolls; a row of three blind windows each filled with five solid turned stone balusters that are not see-through; more plain courses with thick pale fig roots running down them and blooms of grey-green and rust-orange lichen; a moulded base of two plain rounded bands; and at the bottom a strip of pale sand with wood shavings, the wall plain and with no figures, {L_GALLERY}, mid-bright all over with no dark areas, no cradle, no rope, no ladder, no scaffold, no sky, no figures, no faces, {PLATE_END}',
        'the rope-way ride\'s wall: it scrolls up past the cradle as it comes down from the wall top to the yard (9:16, no key)', '1.0 upward', '384 × 684 w',
        'scale 0.5, no key; a band of the fill cells of `kit-bc-gallery` goes on above it and one of `kit-bc-yard` below',
        'the plain inner face of the gallery wall from the top: broken vault stones, plain courses with a leaf-scroll band, three blind baluster windows, fig roots, a moulded base, the yard\'s sand',
        'high (six bands stacked in one tall picture, and a temple wall wants figures)', 'the ride\'s whole background; the bands can come out of order, and the wall must stay plain'),
    job('bc-incline-truck', R1, True,
        f'pixel art game sprite, one heavy wooden wagon for hauling stone up a slope, seen exactly from the side at eye level, flat with no perspective, whole and complete: its body is a right-triangle frame of heavy squared timber, tall at its left end and low at its right end, its long slanted side at the bottom rising from the lower left to the upper right; on top of the triangle a flat level deck of thick planks, straight and level from end to end; four small solid wooden wheels with no spokes set in a slanting line along the slanted bottom side, the left wheel lowest and the right wheel highest, so the wagon stands on a slope that rises to the right while its deck stays level; along the back of the deck a single low rail on three short posts, an iron ring at the right end of the frame with a short piece of thick rope leading up to the right and cut off, a timber brake lever at the left end, one roped squared stone block low at the left end of the deck with a small plain white paint dot on it, the deck is five times as wide as the rail is tall so a fighter can stand on it, {TIMBER}, tan rope and dark iron lit by {L_ALL}, solid shapes with no mesh, no cage, no roof, no walls, no cab, no engine, no round body, no rails under the wheels, no numbers, {BODY}, clear readable details, dark outlines',
        'the incline truck, body only: the conservators\' block truck that the raiders use to bring carvings down; the heroes ride it up the heap (1:1, magenta)', '1.0', 'about 200 × 110 s (deck 96 w wide, rail 8 w, the wedge 40 w tall at its left end)',
        '`purekey`, `key 0.2`; the haul rope goes on in code',
        'a level plank deck on a wedge-shaped timber frame with four solid wheels along its slanting underside, a low back rail, a haul ring and rope, a brake lever, one tagged block',
        'high (a level deck on a slanted undercarriage)', 'the last ride of the campaign; the deck must be level and open, and the wedge must read at a glance'),
    job('bc-incline-ramp', R16, True,
        f'pixel art sheet of 3 separate game set piece sprites, seen exactly from the side at eye level, flat with no perspective, the rails a thin edge-on line, top surfaces not visible, standing apart with wide gaps of flat magenta between them: one single length of mason\'s incline ramp, two thick plank rails seen edge-on as one straight thin line on heavy timber trestles of growing height, so that it rises in one straight line from the lower left to the upper right at a gentle slant, both ends cut off straight so lengths of it join along the slope, the space under the rails between the trestles flat magenta; a counterweight, a heavy open timber box seen from the side as a flat plank rectangle with rough stones heaped above its rim, on two small solid wooden wheels; and the head of the incline, a big wooden winding drum seen end-on as one round flange with a thick rope wound behind it, on a low timber frame, with a long brake pole; {TIMBER}, tan rope and grey stones lit by {L_ALL}, not seen from above, no ladder, no rungs, no steps, no metal rails, {KEYED_END}',
        'the incline up the heap: the ramp is laid along the slope in joined lengths behind the truck, the counterweight comes down beside it as the truck goes up, the winding drum stands at the top (16:9, magenta)', '1.0, behind', 'ramp length 160 × 80 w (rising 1 in 2); counterweight 40 × 30 w; drum 50 × 40 w',
        '`key 0.25`, `pieces`',
        'one rising length of plank rails on trestles, a counterweight box of stones on wheels, a winding drum with a brake pole; all flat from the side',
        'medium (the ramp must rise in one straight line and join end to end)'),
    job('bc-shaft-heap', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, the side of the great fallen heap of a ruined temple, the heap fills the whole picture from edge to edge, from the bottom up: a strip of pale sand with rows of sorted squared blocks on timber sleepers; a slope of tumbled grey-buff sandstone blocks lying at small angles with dry leaves; a band where thick pale fig roots grip the blocks and ferns grow; a standing stone doorway half buried in the heap and held up by two heavy timber props; a band of big fallen roof stones with dark moss; and at the top the level edge of a pale sandstone terrace with a lotus-petal moulding, the light growing dimmer and bluer toward the top with a thin pale bronze rim on the left edge of every block, {L_HEAP}, mid-bright all over with no dark areas, no truck, no rope, no rails, no ladder, no sky, no figures, no faces, {PLATE_END}',
        'the incline ride\'s background: the side of the heap that scrolls down past the truck as it climbs from the yard to the Fallen Heart (9:16, no key)', '1.0 downward', '384 × 684 w',
        'scale 0.5, no key; a band of the fill cells of `kit-bc-heap` goes on above and below it; tinted from steel-grey to blue-pewter as it rises',
        'the heap\'s side from the bottom: the yard\'s block rows, tumbled blocks, a band of fig roots, a propped doorway, fallen roof stones, a terrace edge',
        'high (six bands stacked in one tall picture)', 'the last climb; the bands can come out of order or near black'),
    job('bc-ride-gear', R16, True,
        f'pixel art sheet of separate game sprites of raider hauling gear, straight side view, two rows, each whole on its own flat foot line: a tall timber brake lever in a slotted wooden block, upright; the same lever pulled over to the right; a big wooden pulley block with an iron hook; a wooden rope drum on a short frame with a crank; three coils of thick tan rope of different sizes; a timber chock wedge; a stack of four sandbags; a plain round timber post with a rope ring on its top; a short length of thick rope hanging straight and cut off at both ends, the same from top to bottom so it tiles up and down; {TIMBER}, tan rope and dark iron lit by {L_ALL}, {KEYED_END}',
        'the gear of the two rides: the lever the hero pulls to start each (two states), pulleys, a drum, the rope tile, chocks and posts to dress the stations (16:9, magenta)', '1.0', 'lever 12 × 30 w, pulley 14 w, drum 30 × 24 w, coils 10–20 w, post 8 × 30 w, rope tile 4 × 32 w',
        '`key 0.14`, `pieces`',
        'a brake lever upright and pulled, a pulley block, a rope drum, rope coils, a chock, sandbags, a ring post, a length of hanging rope that tiles',
        'low'),
    job('bc-shield-bridge', R21, True,
        f'pixel art sheet of 3 separate platform sprites for a side-scrolling game, straight side view at eye level, standing apart with wide gaps of flat magenta between them, each one a flat level stone shield held up overhead, seen edge-on as a thick slab with a straight level walkable top line: on the left one stone soldier kneeling on one knee and holding one round shield flat over his head on both hands, the shield one block wide; in the middle two stone soldiers kneeling side by side and holding one long shield flat over their heads, two blocks wide; on the right three stone soldiers kneeling in a row and holding two long shields end to end as one level deck three blocks wide; each is {STONE}, his head bowed under the shield, {LIVING}, lit by {L_HEAP}, every shield\'s top at the same height, every knee and foot on one flat level foot line, no spears, no weapons, no water, no glow, {KEYED_FIGURES_END}',
        'the bridge of shields: when the Fallen Heart is clear the stone soldiers of its wall wade out, kneel on the pillar stumps of the still basin and hold their shields up for the hero to walk on, across to the sanctuary (21:9, magenta)', '1.0', 'shields 16, 32 and 48 w wide and 5 w thick; each soldier kneeling 20 w tall, so a shield\'s top is 26 w over his knee line',
        '`purekey`, `key 0.16`, `pieces`; each stands on a stump of `bc-basin-pillars`; the top line is on the base line',
        'kneeling stone soldiers holding shields flat overhead as platforms: one with a round shield, two with one long shield, three with two long shields',
        'high (a new kind of platform: people holding it; the tops must be level and at one height)', 'the image the finale turns on: the wall\'s army, which fought him, carries him; it must be calm and whole, never a pile of bodies'),
    job('bc-shield-kneel', R21, True,
        f'pixel art sprite sheet, 4 frames in one row, the same stone soldier in every frame, straight side view facing right, {STONE}, with a round stone shield: frame 1 standing upright with the shield on his left arm and his right hand open at his side; frame 2 bowing his head and bending one knee; frame 3 kneeling on one knee with the shield held level in front of his chest on both hands; frame 4 kneeling on one knee and holding the shield flat over his bowed head on both hands, its top a straight level line; {LIVING}, same size in every frame, his foot and knee on one flat level foot line, lit by {L_HEAP}, calm and willing, no spear, no weapon, no water, no dust, no glow, {KEYED_FIGURES_END}',
        'how a soldier makes himself a step: key poses for the moment the bridge of shields forms, one soldier after another (21:9, magenta)', '1.0', '4 cells of about 60 × 76 s',
        '`purekey`, `key 0.1`, cut in fourths; played backward when he rises and walks home to his wall',
        'the same stone soldier four times: standing with his shield, bowing, kneeling with the shield before him, kneeling with it flat overhead',
        'medium (four key poses of one figure)'),
])

DOOR_TEXT = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'grey-buff sandstone steps rising from the ground to a low moulded plinth of rust-red laterite blocks, then the '
    'left side wall of a small old Khmer gate pavilion of the late 12th century, the west gate of a great temple\'s '
    'outer wall: one square room of big weathered grey-buff sandstone blocks under a roof of three stepped corbelled '
    'stone tiers, each smaller than the one under it, with a lotus-bud top, the whole roof shown; that left side '
    'wall faces the steps and holds the only entrance, one tall open doorway between two slim round sandstone '
    'colonettes under a pointed pediment carved with leaf scrolls, seen at an angle, its door frame drawn in '
    'perspective and {inside}, so someone climbing the steps from the left walks straight into it; the front wall '
    'turns away to the right and has no door, only one blind window filled with five solid turned stone balusters '
    'that are not see-through, an orange marigold garland hung over the doorway and a small clay oil lamp on the '
    'plinth beside it, pale grey-green lichen on the stones and dry grass on the ledges of the roof, the steps and '
    'the building stand together on one flat level ground line along the very bottom, nothing under them, no roots, '
    'no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line, ' + L_SANCT + ', grey-buff '
    'sandstone and rust-red laterite, the whole building small in the middle of the picture with wide empty space '
    'above its roof and on both sides, nothing touching the edges of the picture, no ground and no ledge under it, '
    'no plants at its foot, no water, no people, no statues, no human figures, no faces, no flags, no signs, '
    'no letters, no text, no mist, no glow, no light rays, no pink, no purple'
)
INSIDE_DARK = 'its inside a deep warm dark brown that is almost black'
INSIDE_SUN = (
    'its inside a warm bright gold, as if the sunlit open country beyond shone through the gate, with a darker '
    'warm brown only along the top and the sides of the opening'
)
DOOR_USE = (
    'the END door of Banteay Chhmar and of the campaign: the west gate pavilion at the right end of the sanctuary '
    'terrace, which the heroes walk into once the sun is back; beyond it is the open road home (`bc-card-end`)'
)
DOOR_SHOW = (
    'sandstone steps on the left up to a laterite plinth, the left side wall with the only doorway between two '
    'colonettes under a leaf-scroll pediment, a marigold garland and a lamp, the front wall turning away with a '
    'blind baluster window and no door, a stepped stone roof with a lotus-bud top; ONE flat ground line under '
    'steps and building'
)

DOOR = ('The end door', [
    job('bc-door-end', R1, True, DOOR_TEXT.format(inside=INSIDE_DARK),
        DOOR_USE + ' (1:1, magenta)', '1.0', 'about 170 × 200 s (85 × 100 w)',
        '`purekey`, `key 0.2`; check the bottom row is one straight line; painted in full sun, tinted bronze in code until the boss falls',
        DOOR_SHOW + '; the inside warm dark',
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles, and a Khmer gate of this age wants carved faces'),
    job('bc-door-end-sun', R1, True, DOOR_TEXT.format(inside=INSIDE_SUN),
        DOOR_USE + ', with daylight showing through the doorway: the way out of the campaign is a door into the sun (1:1, magenta)', '1.0', 'about 170 × 200 s (85 × 100 w)',
        '`purekey`, `key 0.2`; used only if the user picks it over the classic dark doorway (see plan.md, "Not decided")',
        DOOR_SHOW + '; the inside bright warm gold',
        'high (a bright doorway can read as a wall and not as a way in)'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'soft warm white-gold rim light from the upper left and cool teal shade on his right side'
STONE_LIGHT = 'pale silver rim light from the upper left on the stone and slate-teal shade on his right side'
STONE_END = 'calm and stern and not a monster, no glowing eyes, no cracks through him, no broken parts, no moss beard'

RAIDERS = ('Raiders and the soldiers of the wall (reference pictures)', [
    job('bc-sawyer', R1, True,
        f'{RAIDER}, crouched ready pose, holding level across his body at waist height a long iron two-man saw for cutting stone: a long thin flat straight blade as long as he is tall, a row of big square teeth along its lower edge and an upright wooden handle at each end, one hand on each handle, the blade horizontal and not raised, not a sword and not a cleaver, a lean wiry temple raider with sun-browned skin powdered pale with stone dust, a faded red checkered krama tied over his nose and mouth against the dust and a second cloth round his brow, a sleeveless dust-grey tunic, a wide leather belt with two wooden wedges and a small mallet in it, dark trousers rolled to the knee and rope sandals, cloth wraps on his forearms, {RAIDER_LIGHT}, no dust cloud, {BODY}',
        '`sawyer` concept and stance: the Stone Sawyer, one of the men cutting the carvings off the wall; he thrusts and sweeps with his long saw (stand-in: `vulture`) (1:1, magenta)', '1.0', 'body 54 s tall, the saw 70 s long',
        '`purekey`, `key 0.07`, `match`',
        'a lean raider pale with stone dust, a krama over his nose and mouth, a long two-handled saw with a thin toothed blade held level by its two handles, wedges and a mallet at his belt; body only',
        'medium'),
    job('bc-cratebearer', R1, True,
        f'{RAIDER}, standing guard pose braced behind the big square side of a wooden packing crate that he holds upright in front of him like a tall shield with his left arm through two rope loops, a huge broad heavy temple raider with sun-browned skin, a faded red checkered krama round his neck, a sleeveless padded brown vest, a wide cloth belt, dark trousers rolled to the knee and rope sandals, in his right hand a long heavy iron crowbar held like a club, the crate side made of four thick nailed planks with two cross battens and tufts of packing straw at its edges, {RAIDER_LIGHT}, no labels, no letters and no symbols on the planks, {BODY}',
        '`crater` concept and stance: the Crate Bearer walks behind the side of a packing crate as his shield and swings a crowbar (stand-in: `shield`) (1:1, magenta)', '1.0', 'body 62 s tall, wide',
        '`key 0.07`, `match`',
        'a huge raider behind the plank side of a packing crate held as a shield, a crowbar in his other hand; nothing written on the planks',
        'low'),
    job('bc-stone-spear', R1, True,
        f'{RAIDER}, ready pose with his weight on his back foot, a long stone spear held level in his right hand and a round stone shield on his left arm, {STONE}, his body thick and heavy like carving, a little stiff, {STONE_LIGHT}, {STONE_END}, no dust, {BODY}',
        '`stonespear` concept and stance: the Stone Spearman, a foot soldier who has stepped out of the wall; slow, heavy, hard to stagger, he thrusts and shield-bashes; beaten, he walks back into his panel and is carving again, whole (stand-in: `tombguard`) (1:1, magenta)', '1.0', 'body 60 s tall',
        '`purekey`, `key 0.07`, `match`',
        'a sandstone foot soldier come alive: crossed chest bands, a short waist cloth, a hair knot, blank stone eyes, a stone spear held level and a round stone shield; body only',
        'high (he must be stone all through and still read as a calm man, not a monster or a zombie)', 'the mission\'s new enemy and the figure on its card; he must match the soldiers carved on `bc-wall-army`'),
    job('bc-stone-shield', R1, True,
        f'{RAIDER}, standing guard pose with a long tall stone shield held out in front of him on the right side of the picture, between him and what he faces, its rounded top at his chin and its foot at his shin, his body half hidden behind it, and a short heavy stone club with a rounded head raised behind the shield in his other hand, {STONE}, broader and heavier than a spearman, small fine pixels and clear detail, {STONE_LIGHT}, the shield plain with one raised rim and one round boss and no face and no symbol on it, {STONE_END}, no dust, {BODY}',
        '`stoneshield` concept and stance: the Stone Shield-bearer walks in front of the spearmen behind his long shield; later he is one of those who kneel for the bridge of shields (stand-in: `shield`) (1:1, magenta)', '1.0', 'body 62 s tall, wide',
        '`purekey`, `key 0.07`, `match`',
        'a broad sandstone soldier behind a long plain stone shield with a rounded top held out in front of him, a short stone club raised behind it; body only',
        'medium'),
    job('bc-stone-drummer', R16, True,
        f'pixel art sheet of 2 separate game character sprites, detailed like a modern 16-bit fighting game, full body, side view facing right, standing apart with a wide gap of flat magenta between them, the same figure in two poses: on the left standing with a barrel drum of stone slung level at his waist on a stone strap over one shoulder, both hands raised high over it with the palms open; on the right the same figure with one hand down flat on the drum\'s head and the other hand raised; {STONE}, the drum and its strap the same grey-buff sandstone as he is, with a band of plain lotus petals round each end, {STONE_LIGHT}, {STONE_END}, no drum sticks, no weapon, no sound lines, no dust, {BODY}',
        '`stonedrum` concept: the Stone Drummer steps out of the wall and does not fight: while he beats, another soldier wakes every few seconds; one blow sends him back to his panel, so the player learns to reach him first (stand-in: a `shield` body with no attack) (16:9, magenta)', '1.0', 'each body 60 s tall, the drum 34 s long',
        '`purekey`, `key 0.09`, `match`; the two poses are his loop; `bc-fx-ring` shows the beat',
        'the same sandstone drummer twice: both open hands raised over a stone barrel drum slung at his waist, and one hand down on it',
        'medium (two poses of one figure)'),
])

# a crown and "living stone" named early turn him into a calm Buddha head, so the ogre's face comes first
# and the crown last; the bite sheet names the eyes and the mouth of each face itself
OGRE = 'a fierce ogre demon face like a yaksha temple guardian, not a calm face and not a human face'
TUSKS = (
    'two long curved pale bronze-gold tusks jutting up from the corners of the lower jaw past the upper lip, big '
    'square teeth and sharp fangs'
)
OGRE_REST = (
    'a broad flat flared nose, heavy jowls, all of it dark slate-teal living stone with chisel marks, long ears '
    'with round bronze ear pendants; he is the demon who swallows the sun, a head with no body; last, on top of '
    'the head, a small pointed Khmer crown of three tiers in dull bronze'
)
BOSS_LOOK = (
    f'{OGRE}: round bulging staring eyes that shine pale bronze-gold under thick curled scowling brows, {TUSKS}, '
    f'{OGRE_REST}'
)
BITE_LOOK = f'{OGRE}: thick curled brows, {TUSKS}, {OGRE_REST}'
HAND_LOOK = (
    'a great thick-fingered hand of the same dark slate-teal living stone with short blunt pale bronze-gold nails '
    'and one wide dull bronze bangle at the wrist, the arm behind the bangle cut off short and flat'
)
BOSS_LIGHT = 'strong pale gold rim light from the upper left and deep umber-teal shade on his right side, mid-bright and not dark'
BOSS_END = (
    'fierce and proud and old, a carved demon and not a rotting one, the slate-teal clearly a colour and not black, '
    'no body, no neck, no chest, no legs, no wings, no weapon, no flames'
)

BOSS = ('Boss: Reahu (reference pictures)', [
    job('bc-boss', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, a huge snarling ogre demon head with its mouth gaping open in a roar, fangs and tusks bared, side three-quarter view facing left, one clean figure whole and complete, {BOSS_LOOK}, the head alone floating upright, nothing under its chin, {BOSS_LIGHT}, the bronze bright with hard pixel highlights and no glow painted round it, {BOSS_END}, no hands in this picture, {BODY}',
        'boss concept, the head: the reference the animation tool works from. Reahu is the carving of `bc-reahu-lintel` grown vast and come alive (stand-in body: `djinn` or `khleng`, who also float) (1:1, magenta)', '1.0', 'in a 256 × 224 s frame: the head 190 s wide and 200 s tall with its crown (about 96 × 100 w)',
        '`purekey`, `key 0.2`, `match` 48 colours',
        'Reahu\'s bodiless head in three-quarter view: a fierce ogre face of dark slate-teal living stone, its mouth gaping in a roar, long bronze-gold tusks, fangs, bulging shining eyes, ear pendants, a small three-tiered bronze crown on top; no hands',
        'high', 'the reference every boss frame is drawn from; he must be a bodiless head, slate-teal and not black, and nothing under the chin'),
    job('bc-boss-bite', R16, True,
        f'pixel art sheet of 3 separate game boss sprites, detailed like a modern 16-bit fighting game, three clearly different faces of one ogre demon head, side three-quarter view facing left, in one row standing apart with wide gaps of flat magenta between them, each the same size: on the left the head tipped back and roaring, its lower jaw dropped far down so the mouth gapes open as wide as it goes, a huge deep umber mouth with a broad bronze tongue and every fang and tusk showing, its round eyes bulging; in the middle a different face, the mouth clamped shut in a tight flat line and both cheeks puffed out round like full balloons, the eyes narrowed to pleased slits; on the right a third face, knocked out, the head drooping and tilted to one side, both eyes squeezed shut into creases, the brows knotted, the mouth hanging slack and crooked with the tongue lolling out; each head has {BITE_LOOK}; {BOSS_LIGHT}, the bronze bright with hard pixel highlights and no glow painted round it, no sun, no disc, no light in the mouth, no hands, {BOSS_END}, {BODY}',
        'boss reference, the three faces of the fight: the bite (jaws wide), the swallow (cheeks full: the sun is inside and the sky is at totality), and stunned by a gong (the moment he can be struck and the sun gains a step) (16:9, magenta)', '1.0', '3 heads of about 190 × 200 s',
        '`purekey`, `key 0.16`, `match` 48 colours, cut in thirds; the sun in his mouth is `bc-fx-sun` and `bc-fx-corona`',
        'the same fanged ogre head with three clearly different faces: roaring with its jaws wide open, its mouth clamped shut with puffed-out cheeks, and drooping stunned with its eyes squeezed shut and its tongue out',
        'high (three states of one head)', 'the fight is read from his face; the three must be the same head'),
    job('bc-boss-hands', R16, True,
        f'pixel art sheet of 6 separate game boss sprites, detailed like a modern 16-bit fighting game, straight side view, two rows of three, standing apart with wide gaps of flat magenta, each one {HAND_LOOK}, the same hand in six poses: top row the hand open with its fingers spread, reaching to the left; the hand as a clenched fist held high; the fist down flat on one level line with its knuckles on the line, as after a slam; bottom row the hand flat and upright on its edge with its fingers together, as it sweeps along a floor to the left; the hand cupped with its palm up; the hand held flat and upright with its palm toward the viewer and its fingers together, as a hand covering eyes; {BOSS_LIGHT}, the bronze bright with hard pixel highlights and no glow painted round it, the slate-teal clearly a colour and not black, no claws, no body, no head, {BODY}',
        'boss reference, the hands: each is a part of its own with its own health; the slam (the fist stays down a moment and can be struck), the floor sweep (jump it or stand on a gong pedestal), the reach, and the hand over his eyes when the sun comes back (16:9, magenta)', '1.0', 'each hand about 96 × 90 s (48 × 45 w); the second hand is the first mirrored',
        '`purekey`, `key 0.14`, `match` 48 colours, `pieces`',
        'one great stone hand with a bronze bangle in six poses: open reaching, a raised fist, a fist slammed down, flat on its edge sweeping, cupped, and held flat as if covering eyes',
        'high (six poses of one hand)', 'the hands are what the player fights most of the time; they must match the head\'s stone'),
    job('bc-boss-wide', R21, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, straight front view, a very wide pose, one clean figure whole and complete: in the upper middle of the picture a big snarling ogre demon head looking straight out and down with its mouth gaping open, fangs and tusks bared, {BOSS_LOOK}; and far out to its left and to its right two small hands, each only half as wide as the head, thick-fingered, of the same dark slate-teal living stone with short blunt pale bronze-gold nails and one wide dull bronze bangle at the wrist, the arm behind the bangle cut off short and flat, held low with their palms down and their fingers spread as if about to press down on a floor, wide flat magenta between the head and each hand and nothing joining them, the two hands the same size and well above the bottom edge with a wide margin of magenta below them, {BOSS_LIGHT}, the bronze bright with hard pixel highlights and no glow painted round it, {BOSS_END}, no arms joining the hands to the head, {BODY}',
        'boss reference, the whole of him as he fills the arena: the head over the sanctuary tower and one hand over each half of the terrace; it fixes the sizes of the three parts against each other (21:9, magenta)', '1.0', 'about 480 × 200 s: head 190 s wide, each hand 96 s, 100 s of air between',
        '`purekey`, `key 0.31`, `match` 48 colours; the three parts are cut apart',
        'Reahu from the front: the fanged ogre head with its mouth open in the upper middle, and two separate hands, each half the head\'s width, low at the far left and right, palms down, nothing joining them',
        'high (three separate parts in one wide picture want to be joined by arms or a body)', 'it shows whether the head and hands read as one being when they are not joined'),
    job('bc-boss-things', R16, True,
        f'pixel art sheet of separate game sprites, the things of a sun-eating stone demon of Khmer legend, each whole and lying level or standing: a tall pointed Khmer crown of three tiers in dull bronze; two short curved pale bronze-gold tusks; a round bronze ear pendant; a wide dull bronze bangle; the same demon\'s head as a small plain carving in low relief on a square block of grey-buff sandstone, calm, with its mouth closed; the same square block with only an empty smooth shallow hollow in the shape of the head; a great open hand of dark slate-teal stone lying flat and still with its palm down; dull bronze, pale bronze-gold, slate-teal and grey-buff sandstone lit by {L_ALL}, the bronze bright with hard pixel highlights and no glow painted round it, no cracks, no broken stone, {KEYED_FIGURES_END}',
        'Reahu\'s things as their own sprites: his crown and tusks for the frames, the bangle that rings on the terrace when a hand is beaten, a hand lying still, and the small carved block for the moment he turns back to carving (16:9, magenta)', '1.0', 'crown 60 × 70 s, tusks 20 × 30 s, pendant 16 s, bangle 40 × 24 s, carved blocks 48 × 48 s, resting hand 96 × 40 s',
        '`key 0.14`, `pieces`',
        'his crown, two tusks, an ear pendant, a bangle, his head as a small calm carving on a block, the same block with an empty hollow, a hand lying still',
        'medium'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles with clear walkable top lines at many '
    'different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, grey-buff sandstone, rust-red laterite, olive green and {tone}, '
    'no health bars, no score, no interface, no signs, no ladders, no flags, no banners, no symbols, no letters, '
    'no text, no pink, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('bc-mock-baray', R16, False,
        f'{MOCK}, the dry bed and the bank of a great old temple reservoir in north-west Cambodia on a clear bright morning, the ground seen exactly from the side like a cut through the earth, every top line flat and level, only the front faces of the ground visible and no ground surface going into the distance: at the left a high bank of rust-red laterite blocks, its front a flat wall of block tiles, with a small sandstone gate tower on it; in the middle the reservoir bed, a level floor of pale clay block tiles lower than the bank, its top one flat line; a long old wooden boat lying upside down and level across a low pit in the bed as a bridge; the high prow of a stranded boat sticking up with a plank shelf on it; at the right a higher level of block tiles with a packed red earth dike road on it and a village, a rice barn on posts whose floor is a platform, a wooden house on stilts with silk hanks drying, a drum on a stand and a small bronze gong in a bamboo frame, and at the far right a shallow ford with three ox-carts loaded with crates standing in it one behind another, all seen from the side, sugar palms, a round straw rick, a myna bird, in the far distance across the plain the long grey wall and five towers of a ruined temple, and in the upper left of a clear blue sky the round sun with one small round bite out of its right edge, {L_BARAY}, {MOCK_END.format(where="standing on the cracked clay bed beside the upturned boat", tone="warm gold light")}',
        'look target for the Dry Baray (16:9, no key)', '—', 'one screen', 'not cut',
        'the laterite bank and gate at the left, the low clay bed with the boat bridge and the prow perch, the dike road with the barn platform and the village, the three carts in the ford, the temple far off, the sun with a first bite; all flat from the side',
        'medium'),
    job('bc-mock-causeway', R16, False,
        f'{MOCK}, a long old stone causeway crossing the wide moat of a ruined Khmer temple in thin morning light: a high causeway of grey-buff sandstone paving on square piers with corbel arches runs across the upper part of the picture with a stone serpent balustrade on short plain posts, a break in it bridged by raider planks, and under its first spans a low flat of olive mud with lotus leaves and a raider stone sledge, a flight of steps joining the two levels, toward the right the causeway steps down in two terraces to a water stair and a low quay at the level of the water, a bamboo barricade on the last terrace, wide still olive-green water with lotus and pale glints, and on the right across the water the long carved gallery wall of the temple with face towers behind it, a long stone war boat with a serpent prow and a row of round shields rowing out from the foot of the wall, in the upper left of a pale silver-blue sky the sun with a third of it eaten from the right, {L_CAUSE}, {MOCK_END.format(where="standing on the high causeway beside the serpent rail", tone="pale silver-gold light")}',
        'look target for the Long Causeway (16:9, no key)', '—', 'one screen', 'not cut',
        'the high causeway on arches with the mud flat under its spans, a plank-bridged break, two terraces down to the water stair, the moat, the carved wall across the water, the stone war boat rowing out, the sun a third eaten',
        'medium'),
    job('bc-mock-gallery', R16, False,
        f'{MOCK}, the long carved gallery of a ruined Khmer temple in thin cool half-eclipse light: the whole back of the picture is one long grey sandstone wall carved in three level registers with a marching army of small soldiers in low relief, in front of it a moulded sandstone plinth one block high with square pillar stumps and fallen vault blocks, a sunken bay in the floor crossed by a fallen lintel, a raider cutting stage of plank decks on tall timber legs running along the wall at twice a man\'s height with crates and stone saws on it, a tall timber frame with ropes standing round one big wall panel, a rope winch behind crates, and in the middle of the wall one carved soldier stepping out of his panel, grey stone like the wall, with a spear and a round shield, his empty hollow left in the stone behind him, a stone face tower rising over the wall top, small sharp crescents of light scattered on the floor under a tree, in the upper left of a pewter sky the sun half eaten from the right, {L_GALLERY}, {MOCK_END.format(where="standing on the plinth facing the stone soldier", tone="pewter-silver light")}',
        'look target for the Carved Gallery (16:9, no key)', '—', 'one screen', 'not cut',
        'the relief wall behind everything, the plinth with stumps and a sunken bay, the cutting stage above it, the roped frame round a panel, a stone soldier stepping out of the wall, crescent dapples, the sun half eaten',
        'medium'),
    job('bc-mock-yard', R16, False,
        f'{MOCK}, the stone-numbering yard of a ruined Khmer temple in weak steel-grey eclipse light: a floor of pale sand with plank duckboards, long level rows of sorted squared sandstone blocks on timber sleepers at two heights that are walked on like terraces, every block with one small white paint dot and a blank cloth tag, a wheeled timber gantry with a block hanging from it in a rope sling, a stone slab hung on ropes as a perch, a thatched work shelter with a lit oil lamp, a sieve pit crossed by a plank walk, at the upper left a rope slanting down from the top of a high wall with a plank cradle hanging on it, at the right a timber ramp of plank rails climbing a great heap of tumbled blocks with a heavy wooden wagon at its foot, a right-triangle timber frame under a level plank deck on four small solid wooden wheels, no lorry, no motor vehicle, no cab, no engine, lamps lit on bamboo poles although it is day, a line of white egrets flying home across the sky, in the upper left of a deep steel-blue sky the sun a crescent with three quarters eaten, {L_YARD}, {MOCK_END.format(where="standing on a row of blocks under the gantry", tone="steel-grey light with warm amber lamp glow")}',
        'look target for the Numbering Yard (16:9, no key)', '—', 'one screen', 'not cut',
        'rows of tagged blocks walked as terraces, the gantry and its swinging block, the hung slab, the rope-way coming down at the left, the incline climbing the heap at the right with the wooden wagon at its foot, lamps lit by day, egrets going to roost, the sun a crescent',
        'medium'),
    job('bc-mock-heap', R16, False,
        f'{MOCK}, the fallen heart of a great ruined Khmer temple at the deep of an eclipse: a path over tumbled grey sandstone blocks bound by thick pale fig roots at three heights, a conservation scaffold of plain plank decks on thick timber legs at two more heights above it, one deck hung on ropes, a stone doorway held up by heavy timber props with a low passage running under a deck, a short wall of carved soldiers in low relief with one empty hollow, a still basin of dark teal water at the right with square pillar stumps standing in it and on each stump a kneeling stone soldier holding a shield flat over his head, the shields making a level bridge across the water to a pale sandstone terrace with a ruined sanctuary tower between two towers that each bear a great calm stone face, fireflies in the air, birds asleep in a row on a scaffold rail, lit oil lamps, a deep blue-teal sky with one bright planet and in its upper left the sun as a thin crescent, {L_HEAP}, {MOCK_END.format(where="standing on the blocks at the edge of the basin before the first shield", tone="blue-pewter light with thin bronze rims")}',
        'look target for the Fallen Heart (16:9, no key)', '—', 'one screen', 'not cut',
        'the root-bound block path, the scaffold decks over it, the propped doorway and passage, the bridge of shields over the still basin to the sanctuary terrace, fireflies, sleeping birds, the sun a thin crescent',
        'medium'),
    job('bc-mock-sanctuary', R16, False,
        f'{MOCK}, the boss arena on the high terrace of a ruined Khmer temple in the bronze half-light of a nearly total eclipse, and filling the upper middle of the picture the giant demon Reahu, only a head and two hands and no body: a huge snarling ogre demon head with its mouth gaping open in a roar, fangs and tusks bared, {BOSS_LOOK}, a thin crescent of the sun held between its open jaws, the head floating high over the sanctuary, his head ends at his jaw, no shoulders, no chest; one great thick-fingered hand of the same dark slate-teal stone hanging low over each half of the terrace; below him a ruined sanctuary tower with a corbel doorway and an empty hollow in the lintel over its door; at the far right a small sandstone gate pavilion with steps on its left and one doorway; the terrace a thin band across the lower quarter of the picture, pale sandstone paving with a lotus-petal lip and only a thin edge of stone under it, no tall wall of blocks, at each end of it a low stone pedestal one block high with a big bronze gong hanging in a timber frame on it; a deep blue-teal sky with a few stars and a band of amber glow along the whole horizon, {L_BRONZE}, no calm faces, no smiling faces, {MOCK_END.format(where="standing on the terrace at the left beside a gong, facing up at him", tone="bronze and amber light")}',
        'look target for the Sanctuary of the Sun (16:9, no key)', '—', 'one screen', 'not cut',
        'Reahu\'s fanged ogre head over the sanctuary with the crescent sun in his open jaws and a hand over each half of the floor, the sanctuary with its empty lintel, the gate pavilion door at the right, the terrace as a thin band low in the picture with a gong on a pedestal at each end, the amber horizon',
        'medium'),
])
