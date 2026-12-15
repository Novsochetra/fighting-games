from .common import (
    BODY, CARVE, GREEN, L_ALL, L_FIELD, L_HEAP, L_MOAT, L_PASS, L_ROOFS, NEW_WOOD, NOS, PLATE, R1, R9,
    R16, R21, STONE, job,
)

SPRITE = 'pixel art game sprite, straight side view at eye level'
DECK_RULE = 'so a fighter can stand and fight on it'

RIDES = ('The rides and the fall: plates, the raft and the hoist', [
    job('bm-raft', R16, True,
        f'{SPRITE}, one raider rope ferry raft floating on still water, seen exactly from the side at eye level, the top of its deck not visible at all, drawn as a flat edge-on profile, whole and complete: a thin level horizontal band ten times as wide as it is thick {DECK_RULE}, a row of square plank ends along its top over two rows of round ends of fat bamboo poles lashed with tan rattan rope, a flat level waterline along its foot; standing up from the middle of the band one stout upright timber post as tall as a man with a big wooden pulley wheel at its top, a short level piece of thick rope running through the pulley and cut off at both ends; an unlit clay oil lamp on a short bamboo pole at the right end; nothing lying on the deck, the open space above the band beside the post is flat magenta, {NEW_WOOD}, lit by {L_ALL}, solid shapes with no mesh, no cabin, no roof, no walls, no sail, no oars, no cargo, no water painted, {BODY}, clear readable details, dark outlines',
        'the rope ferry, body only, idle: the heroes ride and fight on its deck across the open water of the moat (16:9, magenta)', '1.0', 'about 300 × 110 s (deck 144 w wide, its top on the walk line, post 40 w up)',
        '`purekey`, `key 0.3`; the ferry rope goes on to both banks as a line in code; a boat kind of the engine, drawn one pixel to one world pixel',
        'one thin side-on band of plank and bamboo ends, its top not seen, a rope post with a pulley in its middle, an unlit lamp; nothing on it',
        'high (the first device of the mission; a raft may come too short, or with a hut on it)', 'a ferry wants a cabin or a sail; it must be one open deck wide enough to fight on'),
    job('bm-dugout', R16, True,
        f'pixel art sheet of 2 separate game sprites, straight side view, the same raider dugout canoe in two states from left to right, each with a flat level waterline along its foot: afloat, a long narrow canoe hollowed from one dark tree trunk with a raised pointed prow at the right and a raised stern at the left, decked across its middle with four flat planks that make one straight level top line where men can stand, a long bamboo punting pole lying along it and a coil of rope in the stern; overturned, the same canoe upside down with its rounded hull up and the planks and the pole floating beside it; dark wet wood with a paler worn rim and honey-gold planks, lit by {L_ALL}, no engine, no sail, no oars, no people, no water painted, {NOS}',
        'the boat the raiders pole alongside the raft, and its wreck (16:9, magenta)', '1.0', 'about 176 × 40 s (88 w long, its plank deck 44 w long), as the raider boat of the engine',
        '`key 0.26`, `pieces`',
        'a long dugout canoe with a raised prow and a level plank deck across its middle, afloat; and the same overturned',
        'medium'),
    job('bm-moat-surface', R21, False,
        'pixel art, wide side-scrolling game background layer, the open water of a wide temple moat seen from just above its surface, the water fills the whole picture from edge to edge: still olive-green and green-gold water lying in long level bands, darker blue-green at the bottom of the image and paler toward the top where it runs back to a straight level far edge, long thin level streaks of pale reflected sky, soft upright smears where far trees are mirrored near the top, a few very small far rafts of lotus leaves, clear rain-washed green-gold morning sunlight from the upper left, mid-bright with no dark areas, the left edge matches the right edge so it tiles sideways, only water, no shore, no bank, no boats, no birds, no big leaves in front, no sky, no characters, no fog, no mist, no pink, no purple, no black, no text',
        'the open water of the raft crossing: the surface behind the raft from bank to bank (21:9, no key)', '1.0', '504 × about 60 w, its top row on the water line',
        '`plate`, crop a band 60 w tall from the middle, ends joined with `join`; the near swell in front of the raft is its lowest 12 rows at half strength',
        'still green-gold water in level bands running back to a straight far edge, streaks of reflected sky, mirrored trees, a few far lotus rafts',
        'medium'),
    job('bm-shaft-heap', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, the wall of a shaft the raiders dug up through a great heap of fallen temple stones, held up by big raider timber shoring: four big level honey-gold timber cross beams run right across the whole picture from the left edge to the right edge at four heights, each held up by stout upright honey-gold timber props, the timber frames large and plain to see; thick pale tree roots run down the wall from the top edge to the bottom between the beams; behind the frames the wall fills the whole picture from edge to edge: great tumbled blue-grey sandstone blocks lying at odd angles and jammed tight together, the narrow gaps between the blocks filled with mid slate-blue shade and earth and not black; a few stones carved with lotus petals and one pointed gable stone carved with leaf scrolls caught among the blocks, near the bottom the mouth of a low tunnel framed by timber props, its inside mid slate-blue and not black, with one small clay oil lamp lit warm amber beside it, half way up a broken window frame with three turned balusters in front of slate-blue shade, pale lichen and deep green moss more and more toward the top, {L_PASS}, mid-bright all over with no dark areas, {CARVE}, no lift, no cage, no ladder, no sky, no skulls, no bones, {GREEN}, {PLATE}',
        'the shaft of the hoist ride: the inside of the heap scrolls down behind the hoist (9:16, no key)', '1.0 upward', '384 × 684 w',
        'scale 0.5, no key; the fill of `kit-bm-heap.png` goes on above and below it; tinted toward `#6c98a0` in its top third, where the blue hour comes in',
        'the inside of the heap from edge to edge: big honey-gold props and cross beams across the whole wall at four heights, roots, jammed blocks with slate-blue gaps, carved stones caught in it, a shored tunnel mouth with a lamp near the bottom, more moss toward the top',
        'high (a heap of blocks must fill a tall picture and stay mid-bright)', 'the whole story of the ride; it can come as a built wall, or black between the blocks'),
    job('bm-hoist', R1, True,
        f'{SPRITE}, one raider block hoist platform hanging in the air, whole and complete: a wide flat level deck of thick planks on two squared timber bearers, along the back of the deck a single low rail of one thick bamboo pole on three short posts, at each end of the deck one stout upright timber post, the tops of the two posts joined by one squared timber cross beam, in the middle of the beam a big wooden pulley block with two short thick ropes going up from it and cut off, a round bronze gong hanging on the right post, an unlit clay oil lamp hanging on the left post, a coil of rope on the deck, the deck is four times as wide as the rail is tall {DECK_RULE}, the open space between the posts, the beam and the rail is flat magenta, {NEW_WOOD}, bronze, lit by {L_ALL}, solid shapes with no mesh, no cage, no roof, no walls, no doors, no cargo, {BODY}, clear readable details, dark outlines',
        'the block hoist, body only, idle: the heroes ride and fight on its deck from the Passages up through the heap to the court (1:1, magenta)', '1.0', 'about 210 × 190 s (deck 100 w wide, rail 8 w, beam 84 w up)',
        '`purekey`, `key 0.2`; the ropes go on up in code',
        'one wide plank deck with a low bamboo back rail, two end posts under a cross beam with a pulley block, a gong and an unlit lamp; no cage',
        'high (a lift wants to be a closed cage)', 'a hoist wants a cage or a basket; it must be an open deck'),
    job('bm-tile-hoist-frame', R9, True,
        f'pixel art tileset piece for a side-scrolling platform game, straight side view, flat with no perspective, 2 separate tall narrow strips side by side with a very wide gap of flat magenta between them, each running from the top edge of the picture to the bottom edge: the left guide mast and the right guide mast of a raider hoist in a shaft dug through fallen stones, each mast three thick bamboo poles lashed together with tan rattan rope, wedged against a narrow strip of tumbled sandstone blocks by one short timber strut in every bay, every bay as tall as a standing fighter and every bay the same so each strip tiles up and down with a seamless edge and is cut flat at the top and at the bottom, the left mast has its smooth running face on its right side and the right mast has it on its left side, {NEW_WOOD}, blue-grey sandstone, lit by {L_PASS}, no rungs, no pegs, no landings, no ropes, no platform, no mesh, {NOS}',
        'the two guide masts of the hoist: they scroll down past the deck in front of `bm-shaft-heap` (9:16, magenta)', '1.0 upward; the near mast 1.15', '2 strips of about 20 × 684 w, 110 w apart',
        '`purekey`, `key 0.5`, `pieces`; each tiles upward',
        'two lashed bamboo guide masts on strips of tumbled blocks, a strut in every bay, no rungs',
        'medium (it must not read as a ladder)'),
    job('bm-hoist-gear', R16, True,
        f'pixel art sheet of separate game sprites of a raider hoist, straight side view, two rows, each whole: a counterweight, a big open box of solid thick planks heaped with squared sandstone blocks, hanging in a sling of four thick ropes that meet at an iron hook; a head frame of two stout timber legs holding two big wooden sheave wheels side by side; a hand winch, a rope drum with two cranks on a timber bed; one big wooden pulley wheel seen exactly face-on as a flat round disc with six spokes and a hub hole; one small wooden pulley wheel seen face-on; a coil of thick rope; {NEW_WOOD}, {STONE}, lit by {L_ALL}, a box of solid planks and not a woven basket, thick ropes with no netting, {NOS}',
        'the parts of the hoist, each its own sprite to move in code: the counterweight that passes going down, the head frame at the top, the winch in the hoist hall, the wheels that turn (16:9, magenta)', '1.0', 'counterweight 40 × 56 w, head frame 80 × 50 w, winch 50 × 36 w, wheels 24 and 12 w',
        '`key 0.2`, `pieces`',
        'a plank box of blocks in a rope sling, a head frame with two sheave wheels, a hand winch, two pulley wheels face-on, a rope coil',
        'medium'),
    job('bm-fall-vault', R16, False,
        f'pixel art side-scrolling game background, straight side view, flat with no perspective, the inside of the stone vault of an old Khmer temple gallery seen in section, the picture filled from edge to edge with stone and shade and no sky: the roof band fills the whole top edge of the picture, a thick level band of blue-grey roof stones cut through, with only one small ragged hole in its middle where a little flat pale gold shows; under the roof band a big pale slate-blue triangular space, the hollow of the vault, wide at the bottom and narrow at the top, its two sides of blue-grey stone blocks stepping inward toward the top like stairs; six thick pale roots hanging down from the hole to the middle of the picture; a few loose stones resting on the steps; along the bottom the plain upper courses of the two gallery walls; blue-grey sandstone with pale lichen and deep green moss, warm gold light at the hole and cool pale blue-white daylight below it, mid-bright slate-blue shade and not black, no dark bands, {CARVE}, no floor, no falling stones, no dust, {PLATE}',
        'what the heroes fall past between the Gallery Roofs and the Passages: one screen of the vault in section (16:9, no key)', '1.0 upward', '384 × 216 w',
        '`plate <src> fall-vault.png 0 768 384 64`',
        'the vault in section: the roof band along the whole top edge with one small ragged hole of gold, a big pale slate-blue triangular hollow under it with stepped sides, six roots hanging from the hole; no sky band, no black',
        'medium'),
])

DOOR_TEXT = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'stone steps rising from the ground to a low stone porch, then the left side wall of a small old Khmer '
    'sandstone gate pavilion, the last standing gate of a fallen temple: one small square room of weathered warm '
    'grey-buff sandstone blocks on a low moulded plinth of pitted rust-red laterite, under {roof}, the whole roof '
    'shown; that left side wall faces the steps and holds the only entrance, one small open doorway in a moulded '
    'stone frame between two slim round stone columns under a pointed gable carved with leaf scrolls, seen at an '
    'angle, its door frame drawn in perspective and its inside a deep warm dark brown that is almost black, so '
    'someone climbing the steps from the left walks straight into it; the front wall turns away to the right and '
    'has no door, only one blind window of five turned stone balusters in front of solid shadow, a small clay oil '
    'lamp on a stone bracket beside the doorway lit warm amber, pale lichen and deep green moss on the stones, the '
    'steps and the building stand together on one flat level ground line along the very bottom, nothing under '
    'them, no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line, ' + L_ALL
    + ', the whole building small in the middle of the picture with wide empty space above its roof and on both '
    'sides, nothing touching the edges of the picture, no ground and no ledge under it, no plants at its foot, '
    'the only carving is leaf scrolls and lotus petals, no figures, no faces, no people, no flags, no signs, '
    'no letters, no text, no fog, no mist, no glow, no light rays, no pink, no purple'
)
ROOF_LOW = 'a curved stone roof carved with rows of rounded ridges like roof tiles, with a pointed gable at each end'
ROOF_TALL = (
    'a stone roof tower in three stepped tiers, each tier smaller than the one under it and ringed with pointed '
    'stone leaves, with a stone finial shaped like a closed lotus bud on top, the tower as tall as the room'
)
DOOR_USE = (
    'the END door of Beng Mealea: the last standing gate of the sanctuary, at the far end of the court, which the '
    'heroes walk into after the boss; Banteay Srei starts on it turned round'
)
DOOR_SHOW = (
    'steps on the left up to a porch, the left side wall with the only doorway (two slim columns, a leaf-scroll '
    'gable, warm dark inside), a lit clay lamp beside it, the front wall turning away with a blind window and no '
    'door, a laterite plinth; ONE flat ground line under steps and building'
)

DOOR = ('The end door', [
    job('bm-door-end', R1, True, DOOR_TEXT.format(roof=ROOF_LOW),
        DOOR_USE + ' (1:1, magenta)', '1.0', 'about 170 × 190 s, as `pine-ridge.png`',
        '`purekey`, `key 0.2`; check the bottom row is one straight line; tinted to the blue hour in code',
        DOOR_SHOW,
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles'),
    job('bm-door-end-tall', R9, True, DOOR_TEXT.format(roof=ROOF_TALL),
        DOOR_USE + ', with a stepped roof tower (9:16, magenta)', '1.0', 'about 150 × 230 s',
        '`purekey`, `key 0.18`; use it only if neither 1:1 picture passes, or if a taller landmark reads better against the heaps',
        DOOR_SHOW + '; the roof a three-tiered tower with a lotus-bud finial',
        'high'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'soft warm gold rim light from the upper left and jade-green shade on his right side'

RAIDERS = ('Raiders (reference pictures)', [
    job('bm-vaulter', R1, True,
        f'{RAIDER}, crouched ready pose holding one long thick bamboo pole upright in both hands with its butt on the ground, the pole twice his own height, a lean quick young temple raider with sun-browned skin and short black hair, a faded red checkered krama tied round his brow, a short sleeveless indigo jacket, tan wrap trousers tied at the knee, cloth wraps on his forearms and shins, bare feet, a coil of rope over one shoulder and a short billhook at his belt, {RAIDER_LIGHT}, a plain smooth pole with no blade and no flag on it, {BODY}',
        '`vaulter` concept and stance: the Pole Vaulter vaults over gaps and fallen spans on his bamboo pole, strikes from far with it and vaults away (stand-in: `assassin`) (1:1, magenta)', '1.0', 'body 56 s tall, pole 116 s',
        '`purekey`, `key 0.07`, `match`',
        'a lean raider with a red krama headband and an indigo jacket holding a bamboo pole twice his height; body only',
        'low'),
    job('bm-sawyer', R1, True,
        f'{RAIDER}, standing ready pose holding a long two-handled timber saw level in front of him in both hands like a staff, a broad stocky temple raider with sun-browned skin and thick forearms, a faded red checkered krama round his neck, a sleeveless rust-brown shirt under a long leather apron, dark trousers tied at the shin, rope sandals, a straw hat hanging on his back by its cord, a wooden mallet and two wedges at his belt, pale sawdust on his arms and apron, {RAIDER_LIGHT}, a plain steel saw blade with big teeth and a wooden handle at each end, {BODY}',
        '`sawyer` concept and stance: the Sawyer saws at the post of an old span while the others fight, and the span drops when he is done unless he is stopped (stand-in: `scrapper`) (1:1, magenta)', '1.0', 'body 58 s tall, saw 80 s long',
        '`purekey`, `key 0.07`, `match`',
        'a stocky raider in a leather apron holding a long two-handled saw level, a mallet at his belt, a straw hat on his back; body only',
        'low'),
    job('bm-thornman', R1, True,
        f'{RAIDER}, standing guard pose braced behind a tall hurdle of cut thorny bamboo canes that he holds in front of him like a shield with both forearms through two rope loops, the hurdle as tall as his shoulder, a dense solid mass of dry yellow-green canes lashed on a frame with many big pale thorns sticking out toward the right and no holes to see through, a huge broad heavy temple raider with sun-browned skin, a thick padded tan hood and padded sleeves against the thorns, a faded red checkered krama sash at his waist, a long padded vest, dark trousers and heavy sandals, a short wooden club hanging at his belt, {RAIDER_LIGHT}, {BODY}',
        '`thornman` concept and stance: the Thorn Bearer walks behind a hurdle of thorn canes as his shield and shoves with it; where he falls it stays as a low thorn fence (stand-in: `shield`) (1:1, magenta)', '1.0', 'body 62 s tall, wide',
        '`key 0.07`, `match`',
        'a huge raider in a padded hood behind a shoulder-high hurdle of thorny bamboo held as a shield, a club at his belt',
        'medium (the hurdle can come as a see-through lattice)'),
])

BOSS_LOOK = (
    'the ghost of Khmer folk tales called the Ap, shown only as the floating head of a woman and her hair with '
    'nothing below it: a calm still face of pale jade-white that is solid and not see-through, closed lips, thin '
    'dark brows and pale aqua eyes, and very long straight dark blue-green hair with a few paler strands, the hair '
    'falls down both sides of her face and closes together under her chin into one long hanging tail of hair that '
    'tapers to a point, so no neck and no body show at all, a plain face with no crown, no jewellery and no paint'
)
BOSS_LIGHT = 'soft pale silver-aqua rim light from the upper left and deep blue-green shade on the right side of her face and hair'
BOSS_END = (
    'eerie and quiet, no body, no neck, no shoulders, no arms, no dress, no halo, no trail of light painted, '
    'no teeth showing, no red anywhere'
)

BOSS = ('Boss: the Ap (reference pictures)', [
    job('bm-boss', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, side three-quarter view facing right, floating idle pose in the middle of the picture, one clean figure whole and complete, {BOSS_LOOK}, her eyes half closed, her hair hanging still with its ends lifting a little to the left as if in slow water, {BOSS_LIGHT}, {BOSS_END}, {BODY}',
        'boss concept, idle: the reference the animation tool works from (stand-in body: `djinn`, for its floating and its vanish) (1:1, magenta)', '1.0', 'in a 256 × 160 s frame: the head 44 s tall, the hair down to 120 s, the middle of the face at (128, 50)',
        '`purekey`, `key 0.15`, `match` 48 colours; check the pale face for a pink fringe',
        'the Ap floating: a calm pale jade face with half-closed aqua eyes, long dark blue-green hair closing under the chin into one hanging tail; head and hair only, no glow painted',
        'high', 'the reference every boss frame is drawn from; she must come eerie and clean, a head and hair and nothing else'),
    job('bm-boss-lash', R16, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, side view facing right, a wide attack pose, one clean figure whole and complete, {BOSS_LOOK}, her head turned sharply to the right and her eyes wide open, and all her long hair whipped out to the right in front of her in one long level sweep as wide as three of her heads, its locks spread a little like the lash of a whip, {BOSS_LIGHT}, no slash arc, no motion lines, {BOSS_END}, {BODY}',
        'boss reference, the hair lash: how her hair looks swept out level, for the lash and the stone lift (16:9, magenta)', '1.0', 'about 230 × 100 s in a 256 × 160 s frame',
        '`purekey`, `key 0.17`, `match` 48 colours',
        'the same head turned with all her hair whipped out level to the right like a lash; no arc painted',
        'medium'),
    job('bm-boss-swoop', R16, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, side view facing right, a diving attack pose, small in the middle of the picture with a wide margin of flat magenta on all four sides, one clean figure whole and complete: the ghost of Khmer folk tales called the Ap, only the floating head of a woman and her hair, her whole head tilted 45 degrees nose-down as she dives toward the lower right, a calm still face of pale jade-white that is solid and not see-through, closed lips, thin dark brows and pale aqua eyes wide open, and all her very long straight dark blue-green hair stretched out behind her in one straight horizontal tail to the left of her head, three times as long as her head, no hair below her chin, no hair hanging down, no ear, a plain face with no crown, no jewellery and no paint, {BOSS_LIGHT}, no streak of light, no motion lines, {BOSS_END}, {BODY}',
        'boss reference, the swoop: how her hair streams as she dives across the court (16:9, magenta)', '1.0', 'about 220 × 120 s in a 256 × 160 s frame',
        '`purekey`, `key 0.17`, `match` 48 colours',
        'the head tilted 45 degrees nose-down, diving to the lower right, all her hair stretched straight back to the left in one level tail, nothing below her chin; no streak painted',
        'medium'),
    job('bm-boss-parts', R16, True,
        f'pixel art sheet of separate game sprites, the floating ghost head of Khmer folk tales in four states in the top row and her hair in the bottom row, each whole: top row from left to right, first her face caught in thorns: the pale jade-white face of a woman with her eyes shut tight, two thick pale thorny canes crossing over her dark blue-green hair and her forehead, their long thorns plain to see; then the calm pale jade-white face with half-closed eyes framed by dark blue-green hair cut off at the chin; then the face with wide open pale aqua eyes; then the face unlit, all in deep blue-jade shade with its eyes closed; bottom row three separate long locks of dark blue-green hair, one hanging straight, one curved like a slow wave and one coiled at its end, and one small round bead of warm gold light with a dark outline; {BOSS_LIGHT}, the faces solid and not see-through, closed lips on every face, no crown, no jewellery, {BOSS_END}, no fog, no pink, no purple, no text, dark outlines',
        'the Ap in pieces, each its own sprite: her face calm, alert, gone dim (she puts her light out) and caught in thorns; three locks of hair to wave in code; and the small warm light she becomes when she is beaten (16:9, magenta)', '1.0', 'faces 44 × 48 s, locks 16 × 80 s, the bead 8 s',
        '`key 0.14`, `pieces`',
        'her face in four states (caught in thorns, with two big thorny canes over her hair, then calm, wide-eyed, unlit), three locks of hair, a small bead of warm light',
        'medium'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles with clear walkable top lines at many '
    'different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, blue-grey stone, deep green moss, honey-gold bamboo and small warm amber lamp lights, '
    'no health bars, no score, no interface, no signs, no ladders, no flags, no banners, no symbols, no letters, '
    'no text, no pink, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('bm-mock-causeway', R16, False,
        f'{MOCK}, a raised stone causeway across the wide green moat of a huge fallen Khmer temple on the morning after rain: a low earth bank with a laterite kerb at the left, a short stone stair up to a causeway of worn sandstone paving that stands on a row of short round columns in the water, a long stone serpent balustrade running behind it and rearing into a fan of seven carved heads at a stair, the causeway broken in the middle with a low bamboo pontoon bridge on the water and two column tops to hop across, a higher terrace with a carved lintel lying on it, one old silver-grey plank across a second gap, a raider camp with a thorn fence and a bamboo raft moored at the right end, lotus leaves with cream flowers, an egret, a water buffalo wallowing, across the water the far bank with the heaps and broken roofs of the temple under giant trees, thin low mist on the water, {L_MOAT}, {MOCK_END.format(where="standing on the causeway")}',
        'look target for the Naga Causeway (16:9, no key)', '—', 'one screen', 'not cut',
        'the causeway on its columns in the moat with the naga rail behind, a breach with a pontoon and column tops, the terrace, the old plank, the raft at the right, the temple across the water',
        'medium'),
    job('bm-mock-field', R16, False,
        f'{MOCK}, a field of fallen sandstone blocks inside a huge fallen Khmer temple under giant trees: a new honey-gold timber boardwalk on posts climbing from a stone gate at the left by a plank ramp of low steps, one span of old silver-grey boards sagging over a pit among the blocks, a higher deck on tall posts with a paved court under it where the hero can also walk, block steps up to a terrace where a small stone library hall with a curved roof and balustered windows stands, a raider timber derrick with a roped block hanging over the terrace, a stack of sawn planks, plank shelves hung on ropes, and at the right a bamboo scaffold with a plank ramp up to the top of a gallery wall, ferns and moss on every block, patches of sunlight on the boards, {L_FIELD}, {MOCK_END.format(where="standing on the new boardwalk")}',
        'look target for the Rubble Field (16:9, no key)', '—', 'one screen', 'not cut',
        'the new boardwalk and one old grey span over a pit, the high deck with the court under it, the library on its terrace, the derrick, the scaffold up to the roofs at the right',
        'medium'),
    job('bm-mock-roofs', R16, False,
        f'{MOCK}, the stone roofs of the galleries of a huge fallen Khmer temple at the height of the treetops late in the afternoon: the hero runs along the level ridge of a curved stone roof carved like tiles, the roof is broken into stretches at three heights, between two stretches a roofless bay opens down into the gallery below with a fallen tree trunk lying across it as a bridge, through the bay the inside of the gallery shows in cool blue shade with one small pale jade light far inside it, a giant fig tree sits astride the ridge with its root legs running down both sides, a lower side roof, one span of old silver-grey planks across a second bay, a raider camp on the roof with a tarp shelter, a thorn fence and a clay lamp on a pole, balustered windows in the gallery wall under the roof, treetops all round and a great heap of fallen blocks with giant trees far off at the right, {L_ROOFS}, {MOCK_END.format(where="standing on the ridge of the first roof")}',
        'look target for the Gallery Roofs (16:9, no key)', '—', 'one screen', 'not cut',
        'roof ridges at three heights, a roofless bay crossed on a fallen trunk with the cool gallery and a pale light seen inside, the fig astride the ridge, an old plank span, the roof camp, the heap far off',
        'medium'),
    job('bm-mock-passages', R16, False,
        f'{MOCK}, the stone galleries inside a huge fallen Khmer temple: the vault ceiling fills the whole top edge of the picture, a corbel vault of blue-grey stone with only three small gaps in it, a slanting shaft of cool pale blue-white daylight falling through each gap from the upper left; the floors and the stones under them fill the picture down to the bottom edge, mid-bright blue-grey stone and no black; a paved floor at the left with a heap of fallen stones under the first gap, a flooded stretch of shallow still rain water with a plank walk on stone stubs over it, block steps up to a higher hall with a raider timber prop holding a cracked lintel, a low place where the vault comes down and is shored with timber, steps up again to a camp behind a thorn fence with clay lamps lit warm amber, and at the far right an open timber hoist deck on ropes in a shaft, square pillars, balustered windows with green daylight and shadowed doorways on the back wall, thick pale roots hanging from the vault, far along the passage one small pale jade light, no sky, {L_PASS}, {MOCK_END.format(where="standing on the paved floor at the left")}',
        'look target for the Passages (16:9, no key)', '—', 'one screen', 'not cut',
        'a corbel vault filling the whole top with cool daylight shafts through three small gaps, floors at three heights with mid-bright stone down to the bottom edge and no sky, the flooded stretch under a plank walk, the propped lintel, the squeeze, the thorn-fenced camp, the hoist at the right, a pale light far along',
        'medium'),
    job('bm-mock-heap', R16, False,
        f'{MOCK}, a hollow court enclosed on all sides by tall heaps of fallen blue-grey sandstone blocks inside a fallen Khmer temple tower at the blue hour, the heaps rising high at the left, at the right and behind, the trees only on top of the heaps: a level floor of great fallen blocks in the middle, a shoulder of heaped blocks one step high at each end, a stone lintel on two pillar stumps above each shoulder as a ledge, two man-high thickets of thorny bamboo on the floor, two square pillars leaning together like a tent, raider clay lamps on bamboo poles, a timber hoist head at the left end, at the right end a small old stone gate pavilion with steps on its left, a doorway under a carved gable and a curved stone roof, five giant pale-trunked trees growing from the tops of the heaps against a deep blue-jade sky with first stars and a thin crescent moon, fireflies, and in the air over the middle of the court a floating ghost of Khmer folk tales, only the pale softly glowing head of a woman and her long dark hair, nothing under her chin, the ground and the blocks mid-bright all the way down to the bottom edge, {L_HEAP}, {MOCK_END.format(where="standing at the left facing her")}',
        'look target for the Fallen Sanctuary (16:9, no key)', '—', 'one screen', 'not cut',
        'the hollow court ringed by tall heaps of blocks with the giant trees on top of them, two shoulders and two lintel ledges, two thorn thickets, the leaning pillars, the gate pavilion door at the right end, first stars, the Ap floating as a head and hair only; mid-bright down to the bottom edge',
        'medium'),
    job('bm-mock-section', R21, False,
        f'{MOCK}, a cut through one long gallery of a huge fallen Khmer temple that shows two levels at once: on top the level ridge of its curved stone roof in warm gold afternoon sunlight with treetops behind it, a hero path along the ridge with a fallen tree trunk across one gap and one span of old silver-grey planks across another; and under the roof, seen through the broken front wall, the inside of the same gallery in cool blue shade, a paved passage with square pillars, fallen blocks and a flooded stretch, lit only by three slanting shafts of pale daylight that fall through the gaps in the roof above, raider clay lamps lit warm amber, thick pale roots hanging through the gaps from the top level to the bottom level, at the left a bamboo scaffold with a plank ramp up to the roof and at the right a timber hoist deck on ropes, one small pale jade light far along the passage, the light from the upper left, {MOCK_END.format(where="standing on the roof above, and nothing else alive")}',
        'look target for "over and under": the Gallery Roofs and the Passages as one picture, the same holes seen from both sides (21:9, no key)', '—', 'two levels on one wide screen', 'not cut',
        'the roof ridge in gold light above and the same gallery in cool shade below, joined by three gaps with daylight shafts and hanging roots; the scaffold at the left, the hoist at the right, a pale light far along',
        'medium'),
])

