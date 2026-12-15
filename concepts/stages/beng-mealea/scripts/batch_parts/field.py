from .common import (
    BLOCK_END, CARVE, GREEN, L_FIELD, NEW_WOOD, NOS, BLOCK_RULES, R16, R21, STONE, TS, ZONES,
    block_job, tile_blocks, dress, job,
)

LAYER_END = 'no pink, no purple, no black areas, no people, no animals, no flags, no signs, no fog, no mist, no glow, no text'


# the boardwalk is timber on posts with air under it, so its sheet is the same six pieces in timber:
# the solid block is a crib of stacked baulks and the frame is an open trestle bay
def deck_blocks():
    units = 'the plank ends and the baulk ends'

    return (
        f'{TS}, one single painting of the six pieces that a raider boardwalk of new timber is cut from, set well '
        f'apart on flat magenta, in one palette of {ZONES["deck"]["palette"]}: at the upper left one solid square '
        f'crib of timber, as wide as it is tall, squared baulks stacked in level courses and seen end-on as even '
        f'rows of small square sawn ends, all of one size, no big feature in the middle, with a soft rounded rim on '
        f'all four sides, a chunky outline of thicker beams with worn edges, its corners rounded; beside it a '
        f'square open trestle frame of the same timber, one third wider: along its top a deck of square plank ends '
        f'on one long beam, down each side one round post with a short slanted brace, along its bottom one sill '
        f'beam, and a square opening of flat magenta in its middle; at the upper right a flat level bar of the same '
        f'deck, three times as wide as it is tall, a row of square plank ends on two bearers, and under it one '
        f'small square block of two stacked baulks a third as wide as the crib, both rimmed all round; across the '
        f'lower part, alone on the magenta, one long thin level strip of what lies along the walkable top: thick '
        f'planks laid crosswise and seen end-on as a row of square plank ends, with wet fallen leaves and a little '
        f'sawdust on them, with a rounded end at each side; and under it a second long strip of what hangs under '
        f'the deck, its top edge straight and level: the round ends of joists, hanging rope ends of different '
        f'lengths and short lashed bamboo braces; {NEW_WOOD}, {BLOCK_RULES.format(units=units)}, lit by '
        f'{L_FIELD}, new timber only and no grey weathered wood, plain posts with no rungs, no pegs and no steps, '
        f'no handrail, no netting, {BLOCK_END}'
    )


FIELD = ('The Rubble Field (3 screens): the boardwalk', [
    job('bm-field-far', R21, True,
        f'pixel art side-scrolling game far background layer, straight side view, the long outer gallery of a huge fallen Khmer temple seen from far away across a field of rubble: four short separate lengths of low gallery wall with curved stone roofs, with wide gaps between them where the gallery has fallen into low rounded heaps of blocks, a few small blind windows along each length, giant pale-trunked trees of different sizes at uneven spacing growing out of the roofs and the heaps with wide deep green crowns, some close together and some far apart, near the right end a small bamboo scaffold with a hoist arm against one length of wall, the stone pale blue-grey, the uneven top line sits in the upper third of the image, soft shapes with little detail, {L_FIELD}, no bright emerald green, no pink, no purple, no black areas, no flags, no fog, no mist, no text, flat solid magenta above the roofs and the trees, the rubble runs off the bottom edge',
        'far strip of the Rubble Field (21:9, magenta)', '0.12', '504 × about 120 w, its foot on row 170',
        '`key 0.3214`, haze 0.4 toward `#b8cc9c`, ends joined with `join`',
        'the outer gallery as four broken lengths of roof with low heaps of blocks in the gaps, giant trees of different sizes at uneven spacing, the scaffold small at the right: where he is going',
        'low'),
    job('bm-field-mid', R21, True,
        f'pixel art side-scrolling game middle background layer, straight side view, four separate big things from the rubble field of a fallen Khmer temple in one row, small, with a wide margin of flat magenta on all four sides of the picture and wide gaps of flat magenta between the things, nothing on the ground between them: a strangler fig tree sitting on a short length of sandstone wall with its pale roots pouring down the wall like thick cords; an old stone doorframe, two pillars and a lintel, standing on a small low heap of blocks no wider than itself; a raider timber derrick, two stout legs and a long jib arm with a wooden pulley and a hanging rope; a short stretch of boardwalk on tall posts with a thick bamboo handrail; {STONE}, {NEW_WOOD}, lit by {L_FIELD}, rich colours, {GREEN}, {CARVE}, thick roots with wide gaps and no fine mesh, no ladders, {LAYER_END}, flat solid magenta background, each thing ends at its own foot with flat magenta between the feet, nothing under them, no ground strip, no rubble strip',
        'middle layer (21:9, magenta)', '0.25', 'fig on its wall 130 w tall, doorframe 70, derrick 110, boardwalk 50',
        '`key 0.3214`, `pieces` into 4, `place` over 760 w with gaps, haze 0.3 toward `#b8cc9c`, `groundhaze` rows 100–180',
        'four pieces standing apart: a strangler fig on a wall, a lone doorframe on a small heap, a raider derrick, a far stretch of boardwalk',
        'low'),
    job('bm-field-near', R21, True,
        f'pixel art side-scrolling game near background layer, straight side view, six separate pieces standing apart on one ground line with clear gaps of flat magenta between them: a heap of fallen sandstone blocks with ferns growing from it; a row of three broken square stone pillar stumps of different heights; a long stone lintel carved with leaf scrolls lying half buried in leaf litter; a raider shelter, a patched tan tarp stretched over four bamboo poles with rice sacks under it; the foot of a giant tree, a pale smooth trunk with great buttress roots gripping fallen blocks, the trunk cut off flat at the top of the piece; a wooden sledge loaded with one squared stone block tied down with rope; {STONE}, {NEW_WOOD}, lit by {L_FIELD}, rich colours, {GREEN}, {CARVE}, {LAYER_END}, flat solid magenta background, the feet cut off flat on one line at the bottom',
        'near layer (21:9, magenta)', '0.45', 'on a 900 w strip: heap 40 w tall, pillar stumps 50, lintel 18, shelter 44, tree foot 120, sledge 26',
        "`key 0.3214`, `pieces`, `place … 900 187 '#b8cc9c' 0.2 48`; the tree foot runs up out of the screen",
        'six pieces: a ferny block heap, three pillar stumps, a half-buried carved lintel, a raider tarp shelter, the buttressed foot of a giant tree, a sledge with a roped block',
        'low'),
    job('bm-field-front', R21, True,
        'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very close to the camera rising from the bottom edge with very wide gaps of flat magenta between them: the mossy corner of a great fallen sandstone block, a clump of big arching fern fronds, a bamboo post with a rope tied round it, the hump of a thick tree root, a tilted stone carved with lotus petals, deep green and blue-green shapes with a thin pale gold-green rim of light on their left edges, green-gold forest daylight from the upper left, simple inner detail, solid shapes with no holes, no bright emerald green, no pink, no purple, no text, no fog, no mist, nothing in the upper two thirds of the image',
        'foreground front layer along the bottom (21:9, magenta)', '1.3', 'pieces 30–66 w tall, all below row 150',
        '`key 0.3214`, `pieces`, gaps of 200 w or more',
        'a mossy block corner, fern fronds, a roped bamboo post, a root hump, a tilted lotus-petal stone; deep green with a pale gold-green rim on the left',
        'medium'),
    job('bm-field-canopy', R21, True,
        'pixel art side-scrolling game foreground layer, straight side view, things hanging down from the top edge of the picture very close to the camera with very wide gaps of flat magenta between them: a leafy branch with big oval leaves, two long loops of thick liana, a bunch of hanging aerial roots of a fig tree, a second smaller leafy branch, a single long vine with a few leaves, deep green and olive shapes with a thin pale gold-green rim of light on their left edges, green-gold forest daylight from the upper left, simple inner detail, solid shapes with no holes, no bright emerald green, no pink, no purple, no text, no fog, no mist, nothing in the lower two thirds of the image',
        'foreground front layer along the top: the roof of leaves over the field (21:9, magenta)', '1.2', 'pieces 30–60 w long, all above row 60',
        '`key 0.3214`, `pieces`, gaps of 150 w or more',
        'leafy branches, liana loops, hanging fig roots and a vine from the top edge; deep green with a pale rim on the left',
        'medium'),
    job('bm-library', R16, True,
        f'pixel art side-scrolling game background building, straight side view, flat with no perspective, one small old Khmer temple hall of the kind called a library, standing whole and complete in a field of fallen blocks: a long narrow stone hall on a high moulded plinth, a curved stone roof carved with rows of rounded ridges like roof tiles, along its side wall five blind windows each filled with a row of turned stone balusters in front of solid warm grey-brown shadow, not see-through and not black, square pilasters between the windows, at its left end a short flight of worn steps up to a porch with two pillars under a pointed gable carved with leaf scrolls, the doorway showing warm shadowed grey-brown and not black, one small tree and ferns growing on the roof, pale roots running down one corner, {STONE}, dark rain streaks under the cornice, lit by {L_FIELD}, the foot cut off flat on one line at the bottom, nothing touching the top or the sides of the picture, {CARVE}, no name, no letters, {GREEN}, {NOS}',
        'the library, `once`: the landmark behind wave 3 of the Rubble Field, on its terrace; never broken, never stood on (16:9, magenta)', '0.45 or 1.0 behind the fighters', 'about 300 × 190 s (150 × 95 w)',
        '`key 0.22`',
        'a small Khmer library hall from the side: a high plinth, a curved stone roof carved like tiles, five blind balustered windows, a gabled porch with a stair at the left, a tree on its roof',
        'high (a building must come whole, plain and with no faces in its carving)', 'the landmark of the field; its windows must not come black or see-through, its gable must show leaves only'),
    block_job('deck', deck_blocks(),
              'the one painting all the new boardwalk is cut from, the raiders own, the timber that holds: the deck on its posts, the ramps, the hung shelves, the high deck over the court and its underside',
              'a rounded crib of stacked honey-gold baulks, an open trestle frame (deck, two braced posts, a sill), a deck bar and a small block of two baulks, the strip of plank ends that lies on top and the strip that hangs under (joist ends, rope ends, braces)'),
    job('bm-tile-deck-dress', R16, True,
        dress('deck', 'a raider timber camp in a ruined temple',
              'a sawhorse with a long saw lying across it, a coil of tan rope, a wooden bucket of pegs, a bundle of six bamboo poles tied with rattan, a stack of three sawn planks, a wooden mallet with two wedges, a small heap of sawdust, a clay water jug, an unlit clay oil lamp on a short bamboo pole, a folded tan tarp, a wooden tool chest with a rope handle, two rolled coils of rattan',
              'honey-gold wood and tan rope, no labels and no letters on anything, '),
        'small things set on the boardwalk so no run looks bare (16:9, magenta)', '1.0', '8–24 w each',
        '`key 0.1`, `pieces`',
        'twelve small boardwalk things: sawhorse, rope, bucket of pegs, bamboo bundle, planks, mallet and wedges, sawdust, water jug, lamp pole, tarp, tool chest, rattan coils',
        'low'),
    block_job('rubble', tile_blocks('rubble'),
              'the one painting all the ground of the rubble is cut from: the court under the deck, the pits under the old spans, the heaps, the block steps and the blocks held in roots',
              'a rounded block of small tumbled sandstone blocks rimmed with bigger mossy ones, a frame, a bar and a small block of the same, the strip that lies on its top (moss, leaf litter, ferns) and the strip that hangs under it (block corners, roots, ferns)'),
    job('bm-tile-rubble-dress', R16, True,
        dress('rubble', 'a ruined temple in a wet forest',
              'a clump of small ferns, a cushion of deep green moss, a flat rain puddle with one pale glint, a fallen stone carved with lotus petals, a square stone pillar base, a turned stone baluster lying on its side, a tree seedling with four leaves, a heap of wet yellow and brown leaves, three tan mushrooms on a root, a loop of thick pale tree root, a broken roof stone carved with rounded ridges, a small squared block with moss',
              f'{CARVE}, '),
        'small things set on the rubble so no run looks bare (16:9, magenta)', '1.0', '8–24 w each',
        '`key 0.1`, `pieces`',
        'twelve small rubble things: ferns, moss, puddle, lotus-petal stone, pillar base, baluster, seedling, leaves, mushrooms, a root loop, a ridged roof stone, a small block',
        'low'),
    job('bm-derrick', R16, True,
        f'pixel art sheet of 3 separate game sprites of a raider lifting rig, straight side view, standing apart with wide gaps of flat magenta, each whole: on the left a timber derrick on a flat foot line, two stout timber legs meeting at the top in a point, a long jib arm reaching out to the right with a big wooden pulley block at its tip, a hand winch drum with a crank at its foot and two stay ropes cut off short; in the middle one squared sandstone block tied in a sling of four thick ropes that meet at an iron hook above it, hanging; on the right the same block in its sling standing on the ground with the ropes slack; {NEW_WOOD}, {STONE}, lit by {L_FIELD}, thick ropes with wide gaps and no netting, no ladders, {NOS}',
        'the swinging block, a hazard on the library terrace: the derrick stands behind the fighters, the block swings across on its rope on a beat (16:9, magenta)', '1.0', 'derrick 120 × 110 w, block in its sling 24 × 30 w',
        '`key 0.25`, `pieces`; the rope from the pulley to the hook is a line in code',
        'a timber A-frame derrick with a jib, a pulley and a winch; a roped sandstone block hanging from a hook; the same block at rest',
        'medium'),
    job('bm-scaffold', R16, True,
        f'pixel art game set piece sprite, straight side view at eye level, flat with no perspective, one raider scaffold of bamboo and timber, all wood and bamboo, small in the frame, the whole of it fits inside the picture with a wide margin of flat magenta on every side: a frame of six thick upright yellow-green bamboo poles and three level bamboo poles lashed together with tan rattan rope, with wide open gaps of flat magenta between the poles; inside the frame a short ramp of four honey-gold wooden plank steps rising from the lower left to the upper right, each step a deep tread of three thick sawn planks side by side, twice as deep as it is tall, resting on a timber cross beam lashed to the poles, rough planks with visible wood grain and nail heads, every step exactly the same height and depth; at the top of the ramp a level honey-gold plank landing lashed across the poles at the right; two rope coils and an unlit clay oil lamp hanging on the poles; the feet of the poles end on one level well above the bottom edge of the picture, nothing under them, no ground strip, {NEW_WOOD}, lit by {L_FIELD}, on a flat solid pure magenta background, no stone, no sandstone, no bricks, no stone blocks, no steps of blocks, no wall, no building, no rungs, no ladders, no netting, no fine lattice, no cage, nothing touching the edges of the picture, {GREEN}, {NOS}',
        'the scaffold, `once`: the walked crossing from the Rubble Field up onto the Gallery Roofs; its frame stands behind the fighters, the walked steps are half blocks of the boardwalk kit (16:9, magenta)', '1.0', 'about 260 × 240 s (130 × 120 w); the ramp rises 32 w over 64 w',
        '`key 0.19`; lay the ramp of the picture on the ground line of the map, or lay it from the `half` cells of `kit-bm-deck.png`',
        'a low bamboo scaffold frame with one short ramp of four deep honey-gold plank steps rising to the right onto a plank landing, all wood and bamboo with no stone, all well inside the picture',
        'high (a scaffold wants to be a lattice with ladders, or its steps turn to stone; it must be thick poles and one walked ramp of planks)', 'the crossing to the roofs; a ladder, a net or a fine lattice must not appear'),
])
