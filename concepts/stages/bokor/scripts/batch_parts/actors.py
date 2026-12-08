from .common import BODY, GREEN, L_ALL, L_CELLAR, L_HEATH, L_HOTEL, L_ROAD, L_ROOF, NOS, PLATE, R1, R9, R16, job

RIDES = ('The two rides: tall plates and lifts', [
    job('bk-shaft-cliff', R9, False,
        f'pixel art vertical game background, straight front view of the wet cliff under the top of a high mountain, the cliff fills the whole picture from edge to edge: dark grey-blue rock in rough level layers with long upright cracks, ferns and tufts of grass on every small ledge, beards of grey-green moss, tree roots creeping down from above, two thin threads of water running down the rock, three bigger ledges with a stunted tree on one, a rusted iron pipe running straight up the face on brackets, two old iron cable brackets bolted to the rock, blooms of rust-orange lichen, {L_ROAD}, mid-bright all over with no dark areas, no sky, no ground, no caves, no buildings, {GREEN}, {PLATE}',
        'the cable car ride\'s shaft: the cliff that scrolls down behind the car (9:16, no key)', '1.0 upward', '384 × 684 w',
        'scale 0.5, no key; repeated upward with `bk-tile-rock-fill` between, each join hidden in a band of `bk-fx-fog-veil`',
        'the wet cliff face from edge to edge: layered rock, ferns, moss, roots, water threads, ledges, an iron pipe, two cable brackets',
        'medium'),
    job('bk-cablecar', R1, True,
        f'pixel art game sprite, straight side view at eye level, one old open cargo cable car hanging in the air, whole and complete: a wide flat level deck of thick wet planks in a riveted iron frame, along the back of the deck a single low iron rail on three short posts, from each end of the deck one straight iron hanger arm rising and leaning inward so the two arms meet at the top centre in a carriage of two grooved iron wheels side by side, the wheels sit on a short level piece of thick steel cable that is cut off at both ends, a brass hurricane lantern hanging unlit from one arm, a coil of rope and a wooden crate lid on the deck, the deck is four times as wide as the rail is tall so a fighter can stand and fight on it, the open space between the arms, the rail and the deck is flat magenta, rust-orange iron with flakes of old teal paint and grey-brown timber lit by {L_ALL}, solid shapes with no mesh, no cage, no roof, no walls, no cargo, no pylon, {BODY}, clear readable details, dark outlines',
        'the cable car, body only, idle: the heroes ride and fight on its deck while the screen scrolls up (1:1, magenta)', '1.0', 'about 200 × 190 s (deck 96 w wide, rail 8 w, wheels 84 w up)',
        '`purekey`, `key 0.2`; the cable goes on to both sides as a line in code',
        'one wide plank deck in an iron frame, a low back rail, two hanger arms meeting at a two-wheel carriage on a short cable, an unlit lantern; nothing on it',
        'high (the mission\'s first device; a deck may come too short, or as a closed cabin)', 'a cable car wants to be a closed cabin; it must be an open deck to fight on'),
    job('bk-shaft-hotel', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, the back wall of a tall brick lift shaft inside an old abandoned grand hotel, the wall fills the whole picture from edge to edge: level courses of red-brown and grey brick, two rusty pipes and one thick cable running straight up the left side, and at four levels from the bottom to the top a wide arched opening onto a floor of the hotel with a thick riveted iron floor beam under it: at the bottom a kitchen with copper pots on a wall; above it a grand lobby with a dusty brass chandelier and the foot of a wide stair with a carved banister; above it a guest corridor with three closed panelled doors, peeling grey-green wallpaper and one wall lamp lit warm amber; at the top an attic with bare rafters, stacked trunks and one round window, each room seen straight on through its arch in warm shadowed grey-brown and not black, {L_CELLAR}, mid-bright all over with no dark areas, no lift, no cage, no ladder, no numbers, no letters, no sky, {PLATE}',
        'the goods lift ride\'s shaft: the hotel\'s floors pass behind the lift, from the kitchens to the attic (9:16, no key)', '1.0 upward', '384 × 684 w',
        'scale 0.5, no key; `bk-tile-cellar-fill` goes on above and below it; the lit wall lamp gets a `bk-fx-light` disc',
        'a brick shaft wall with four arched openings one above another: kitchen, lobby with a chandelier and stair, guest corridor with a lit wall lamp, attic with trunks',
        'high (four rooms stacked in one tall picture)', 'the ride\'s whole story; rooms can come out of order, black, or with numbers on the doors'),
    job('bk-goods-lift', R1, True,
        f'pixel art game sprite, straight side view at eye level, one old hotel goods lift platform hanging in the air, whole and complete: a wide flat level deck of thick planks in a heavy riveted iron frame, along the back of the deck a single low iron rail of plain bars on three short posts, at each end of the deck one tall upright iron post, the tops of the two posts joined by one straight iron cross-head beam, in the middle of the beam a big spoked pulley wheel with two short thick chains going up from it and cut off, at the left end of the deck a hand lever on a toothed brass quadrant, a brass bell and an unlit brass lantern hanging on the right post, the deck is four times as wide as the rail is tall so a fighter can stand and fight on it, the open space between the posts, the beam and the rail is flat magenta, dark teal-grey iron with rust-orange stains, brass and grey-brown timber lit by {L_ALL}, solid shapes with no mesh, no cage, no roof, no walls, no doors, no cargo, {BODY}, clear readable details, dark outlines',
        'the hotel\'s goods lift, body only, idle: the heroes ride and fight on its deck from the Cellars to the Roof (1:1, magenta)', '1.0', 'about 210 × 190 s (deck 100 w wide, rail 8 w, beam 84 w up)',
        '`purekey`, `key 0.2`; the chains go on up in code',
        'one wide plank deck in an iron frame with a low back rail, two end posts under a cross-head beam with a pulley wheel, a hand lever, a bell and an unlit lantern; no cage',
        'high (a lift wants to be a closed cage)', 'a hotel lift wants to be a cage with a mesh gate; it must be an open deck'),
    job('bk-tile-lift-frame', R9, True,
        f'pixel art tileset piece for a side-scrolling platform game, straight side view, flat with no perspective, 2 separate tall narrow strips side by side with a very wide gap of flat magenta between them, each running from the top edge of the picture to the bottom edge: the left guide rail and the right guide rail of an old goods lift shaft, each a heavy riveted iron beam bolted to a narrow strip of brick wall by one iron bracket in every bay, every bay as tall as a standing fighter and every bay the same so each strip tiles up and down with a seamless edge and is cut flat at the top and at the bottom, the left rail has its smooth running face on its right side and the right rail has it on its left side, dark teal-grey iron with rust-orange stains and red-brown brick lit by {L_CELLAR}, no rungs, no landings, no chains, no cables, no platform, no mesh, {NOS}',
        'the goods lift\'s two guide rails: they scroll down past the deck in front of `bk-shaft-hotel` (9:16, magenta)', '1.0 upward; the near rail 1.15', '2 strips of about 20 × 684 w, 110 w apart',
        '`purekey`, `key 0.5`, `pieces`; each tiles upward',
        'two riveted iron guide rails on strips of brick, a bracket in every bay, no rungs',
        'medium (it must not read as a ladder)'),
    job('bk-lift-gear', R16, True,
        f'pixel art sheet of separate game sprites of old lift machinery, straight side view, two rows, each whole: a timber and iron head frame holding two big spoked sheave wheels side by side; an old winding engine, a rope drum with a brake lever and a big flywheel on an iron bed plate; a square iron counterweight block on a short chain; three iron cog wheels of three sizes seen exactly face-on as flat round discs with square teeth and a hub hole; one big grooved cable wheel seen exactly face-on with six spokes; an iron pylon arm with two small rollers; dark teal-grey iron with rust-orange stains, brass and oiled timber lit by {L_ALL}, {NOS}',
        'the turning parts of both lifts, each its own sprite to turn in code: the goods lift\'s head frame, engine and counterweight, the cable car\'s wheel and the pylon arm it passes (16:9, magenta)', '1.0', 'head frame 80 × 50 w, engine 70 × 46 w, cogs 10, 16 and 24 w, cable wheel 30 w, pylon arm 50 × 20 w',
        '`key 0.2`, `pieces`',
        'a head frame with two sheave wheels, a winding engine, a counterweight, three cog wheels face-on, a cable wheel face-on, a pylon arm',
        'medium'),
])

DOOR_TEXT = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'grey stone steps rising from the ground to a low stone porch, then the left side wall of a small old stone '
    'beacon house, the sea lamp of an abandoned hill station: one square room of big weathered grey stone blocks '
    'under a low slate roof, and rising from the middle of its roof {turret}, the whole roof and the whole turret '
    'shown; that left side wall faces the steps and holds the only entrance, one tall open doorway under a round '
    'stone arch seen at an angle, its door frame drawn in perspective and its inside a deep warm dark brown that '
    'is almost black, so someone climbing the steps from the left walks straight into it; the front wall turns '
    'away to the right and has no door, only one small closed wooden shutter, an iron lantern on a bracket beside '
    'the doorway lit warm amber, blooms of rust-orange lichen and dark moss on the stones, the steps and the '
    'building stand together on one flat level ground line along the very bottom, nothing under them, no roots, '
    'no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line, ' + L_ROOF + ', cool '
    'blue-grey stone and dark slate, the whole building small in the middle of the picture with wide empty space '
    'above its roof and on both sides, nothing touching the edges of the picture, no ground and no ledge under '
    'it, no plants at its foot, no people, no flags, no signs, no letters, no text, no fog, no mist, no glow, '
    'no light rays, no pink, no purple'
)
TURRET = (
    'a short round lantern turret with a ring of tall glass panes of solid dull blue-grey that are not '
    'see-through, a plain iron gallery rail round it and a pointed copper-green cap'
)
TURRET_TALL = (
    'a round stone lantern tower twice as tall as the room, with one small window slit, a ring of tall glass '
    'panes of solid dull blue-grey that are not see-through at its top, a plain iron gallery rail round the '
    'panes and a pointed copper-green cap'
)
DOOR_USE = (
    'the END door of Bokor: the beacon house at the far end of the roof, which the heroes walk into after the '
    'boss; Koh Rong starts on it turned round'
)
DOOR_SHOW = (
    'steps on the left up to a porch, the left side wall with the only doorway (warm dark inside), a lit lantern '
    'beside it, the front wall turning away with no door, a glazed lantern turret on the roof; ONE flat ground '
    'line under steps and building'
)

DOOR = ('The end door', [
    job('bk-door-end', R1, True, DOOR_TEXT.format(turret=TURRET),
        DOOR_USE + ' (1:1, magenta)', '1.0', 'about 170 × 190 s, as `pine-ridge.png`',
        '`purekey`, `key 0.2`; check the bottom row is one straight line; the turret\'s lamp glow is `bk-fx-light`',
        DOOR_SHOW,
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles'),
    job('bk-door-end-tall', R9, True, DOOR_TEXT.format(turret=TURRET_TALL),
        DOOR_USE + ', as a taller tower (9:16, magenta)', '1.0', 'about 150 × 230 s',
        '`purekey`, `key 0.18`; use it only if neither 1:1 picture passes, or if a taller landmark reads better over the fog',
        DOOR_SHOW + '; the turret a taller round tower',
        'high'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'soft cool silver rim light from the upper left and blue-green shade on his right side'

RAIDERS = ('Raiders (reference pictures)', [
    job('bk-stalker', R1, True,
        f'{RAIDER}, crouched ready pose with two short curved sickles held low at his sides, a lean silent mountain raider with sun-browned skin, a long ragged hooded rain cape of grey-teal oilcloth that hangs to his knees with the hood up, a plain pale grey carved wooden half mask over his eyes and nose with two narrow eye slits and no mouth, a faded red checkered krama scarf round his neck, a dark padded vest, cloth wraps on his forearms and shins, bare feet, a coil of rope at his belt, {RAIDER_LIGHT}, the cape hanging still, {BODY}',
        '`stalker` concept and stance: the Fog Stalker waits in the fog or behind an obstacle and leaps out with two sickles (stand-in: `assassin`) (1:1, magenta)', '1.0', 'body 56 s tall',
        '`purekey`, `key 0.07`, `match`',
        'a lean raider in a hooded grey-teal rain cape, a plain pale wooden half mask, a red krama, two sickles held low; body only',
        'medium (a pale mask and a grey cape on magenta)'),
    job('bk-lampman', R1, True,
        f'{RAIDER}, standing ready pose with his right arm drawn back to throw a small brass oil lantern, a wiry stooped mountain raider with sun-browned skin, a wide conical straw rain hat, a short straw rain cape over a rust-brown jacket, a faded red checkered krama sash at his waist, dark trousers tied at the shin, cloth-wrapped feet, a long bamboo carrying pole over his left shoulder with one brass storm lantern hanging from its front end with an unlit amber glass, a leather bandolier of four small clay oil flasks across his chest, {RAIDER_LIGHT}, no flame, no smoke, {BODY}',
        '`lampman` concept and stance: the Lantern Bearer throws oil lanterns that burn where they land; his lantern shows through the fog before he does (stand-in: `bomber`) (1:1, magenta)', '1.0', 'body 57 s tall, pole 70 s long',
        '`purekey`, `key 0.07`, `match`',
        'a stooped raider in a straw rain hat and cape, a carrying pole with a storm lantern, a bandolier of oil flasks, a small lantern ready to throw; no flame painted',
        'low'),
    job('bk-porter', R1, True,
        f'{RAIDER}, standing guard pose braced behind a big old brass-bound leather travel trunk that he holds in front of him like a shield with both forearms through its straps, a huge broad heavy raider with sun-browned skin and a shaved head, a faded red checkered krama tied round his brow, a sleeveless padded brown vest, a long leather apron, thick cloth wraps on his forearms, dark trousers and heavy sandals, a smaller leather case strapped on his back, a short iron-shod club hanging at his belt, {RAIDER_LIGHT}, no labels, no stickers and no letters on the trunk, {BODY}',
        '`porter` concept and stance: the Trunk Porter walks behind a travel trunk as his shield and throws it (stand-in: `shield`) (1:1, magenta)', '1.0', 'body 62 s tall, wide',
        '`key 0.07`, `match`',
        'a huge raider behind a brass-bound travel trunk held as a shield, a case on his back, a club at his belt; no labels on the trunk',
        'low'),
])

BOSS_LOOK = (
    'a very tall gaunt raider chief with sun-browned skin and long grey-streaked black hair, a wide conical straw '
    'rain hat, a plain pale grey carved wooden half mask over his eyes and nose with two narrow eye slits, a long '
    'patched grey-teal oilskin coat with a high collar that hangs to his shins, a faded crimson and cream checkered '
    'krama sash at his waist, a leather belt hung with five small brass oil lanterns with unlit amber glass, dark '
    'wrapped shins and cloth-wrapped feet, a bronze hand bell at his hip'
)
BOSS_LIGHT = 'strong cool silver rim light from the upper left and blue-teal shade on his right side'

BOSS = ('Boss: the Lamplighter (reference pictures)', [
    job('bk-boss', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side three-quarter view facing right, standing idle pose, one clean figure whole and complete, {BOSS_LOOK}, in his right hand a long iron lamp pole twice his own height held upright with its butt on the ground, its top bent into a hook, and from the hook hangs one big brass storm lantern with an amber glass, calm and still with his feet apart and his left hand resting on the bell, {BOSS_LIGHT}, the lantern glass bright amber with no halo and no rays painted round it, the coat hanging still, no flying cloth trails, no banner or flag on his back, {BODY}',
        'boss concept, idle: the reference the animation tool works from (stand-in body: `djinn`) (1:1, magenta)', '1.0', 'in a 256 × 160 s frame: body 100 s tall, the lamp pole up to 156 s, feet at (128, 156)',
        '`purekey`, `key 0.15`, `match` 48 colours',
        'the Lamplighter standing: straw rain hat, pale wooden half mask, long grey-teal oilskin coat, a belt of small lanterns, a bell, the tall hooked lamp pole with one big lantern; body only, no halo',
        'high', 'the reference every boss frame is drawn from'),
    job('bk-boss-cast', R16, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side view facing right, a wide attack pose, one clean figure whole and complete, {BOSS_LOOK}, lunging forward on a bent front leg and sweeping a long iron lamp pole level in front of him with both hands, the pole twice his own height with a hooked tip and one big brass storm lantern with an amber glass swinging from the hook, his coat tails spread behind him, {BOSS_LIGHT}, the lantern glass bright amber with no halo and no rays painted round it, no slash arc, no motion lines, no banner or flag on his back, {BODY}',
        'boss reference, the lantern sweep: how the coat and the pole look in a wide pose, for the sweep and the throw (16:9, magenta)', '1.0', 'about 230 × 120 s in a 256 × 160 s frame',
        '`purekey`, `key 0.17`, `match` 48 colours',
        'the same chief lunging with the lamp pole swept level, the lantern swinging at its tip, coat tails spread; body only, no arc',
        'medium'),
    job('bk-boss-weapons', R16, True,
        f'pixel art sheet of separate game sprites, the things of a raider chief who fights with lanterns, each whole and lying level or standing: a long iron lamp pole with a hooked tip; a big brass storm lantern with an amber glass, unlit; the same big lantern lit bright amber; the same big lantern broken and dark with its glass smashed; three small brass oil lanterns; a bronze hand bell with a wooden handle; a plain pale grey carved wooden half mask with two eye slits; a wide conical straw rain hat; iron, brass and bronze lit by {L_ALL}, the lit lantern shows a bright amber glass and no halo painted round it, {NOS}',
        'the Lamplighter\'s things as their own sprites: the pole, his lantern in three states (it goes out when he is beaten), the small lanterns he throws, the bell that calls the fog, and what he drops (16:9, magenta)', '1.0', 'pole 160 × 12 s, big lantern 28 × 40 s, small lanterns 16 × 20 s, bell 20 × 28 s, mask 20 × 16 s, hat 44 × 20 s',
        '`key 0.14`, `pieces`',
        'the lamp pole, the big lantern unlit, lit and broken, three small lanterns, a hand bell, the wooden half mask, the straw hat',
        'medium'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles with clear walkable top lines at many '
    'different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, cool blue-green, teal and grey with rust-orange lichen and small warm amber lights, '
    'no health bars, no score, no interface, no signs, no ladders, no flags, no banners, no symbols, no letters, '
    'no text, no pink, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('bk-mock-road', R16, False,
        f'{MOCK}, an old cliff road climbing a wet mountain above the sea on an overcast afternoon: a stone-paved road at the lower left with an abandoned rusted 1930s motor car on it, a flight of low stone steps up to a higher road on a retaining wall of grey stone blocks, a gully cut through the road with a thin thread waterfall falling into it and a plank bridge across, a round stone culvert cave under the road with a candle in it, two block steps up to a third road at the upper right, a rock shelf floating above with ferns and roots dripping under it, a rusted water tank on its side, an iron street lamp lit warm amber, tree ferns and pitcher plants on the lips, at the upper right an open cable car deck hanging from a cable at a small stone station, the grey-green sea and a far coast far below at the left edge under a silver overcast sky, thin low fog lying in the gully, {L_ROAD}, the road and the light both lead the eye up and to the right, {MOCK_END.format(where="standing on the lower road beside the car")}',
        'look target for the Cliff Road (16:9, no key)', '—', 'one screen', 'not cut',
        'the road in three heights with steps, a gully with a waterfall and a plank bridge, a culvert cave, a rock shelf, the car, the cable car at the upper right, the sea at the left',
        'medium'),
    job('bk-mock-heath', R16, False,
        f'{MOCK}, the top of a wet mountain heath inside the cloud: a low grassy rock ground at the left, rock steps up to a wide terrace of rounded grey bedrock with a small old stone chapel with a square bell tower behind it, a toppled stone fountain on the terrace, a stream gully with a single-arch stone footbridge over it and stepping stones below, more rock steps up to a higher knoll with a ruined wooden pagoda with a two-tiered roof, a timber deck on round posts, a floating rock shelf with grass and hanging roots, candles on a rock, an iron lamp post lit warm amber, pitcher plants and tussock grass on every lip, a crow on the fountain, a great bank of pale fog rolling in from the right and hiding the far side of the screen, dim shapes of two raiders inside the fog, {L_HEATH}, {MOCK_END.format(where="standing on the terrace in front of the chapel")}',
        'look target for the Chapel Heath (16:9, no key)', '—', 'one screen', 'not cut',
        'rock terraces at three heights, the chapel, the footbridge over the gully, the pagoda on its knoll, a floating shelf, the fog tide coming in from the right with shapes in it',
        'medium'),
    job('bk-mock-terraces', R16, False,
        f'{MOCK}, the terraces in front of an old abandoned grand hotel in the rain: the long hotel front with an arcade of round arches, rows of empty windows, a few lit warm amber, and rust-orange lichen on grey-green plaster fills the background, in front of it a grand stone stair rising from the lower left to a lower terrace of chequer tiles, two block steps up to an upper terrace, a section of the upper terrace collapsed into a pit of rubble with one broken balcony slab hanging in the gap, three more broken balconies on iron brackets floating at different heights with creepers dripping under them, a stack of furniture under a dust sheet, a luggage trolley piled with trunks, stone urns and a broken balustrade, a stair down at the right to a loggia with a brass chandelier hanging over it, thin slanted rain and puddles on every floor, {L_HOTEL}, {MOCK_END.format(where="standing on the lower terrace")}',
        'look target for the Hotel Terraces (16:9, no key)', '—', 'one screen', 'not cut',
        'the hotel front behind; a grand stair, two terraces, a collapsed section with a hanging balcony, floating balconies, the furniture stack and the luggage trolley, rain',
        'medium'),
    job('bk-mock-cellars', R16, False,
        f'{MOCK}, the vaulted brick cellars under an old grand hotel: a brick vault ceiling with pipes along the top of the picture with three holes in it, a slanting shaft of pale blue-green daylight falling through each hole from the upper left, a low flagstone floor at the left with a pyramid of wine barrels, a flooded cistern of still teal water with a broken iron catwalk hanging on chains over it, brick steps up to a higher floor with a big cast-iron boiler and a steam pipe, a low passage where the vault comes down, steps up again to a kitchen floor with a range and copper pots, an iron shelf hanging on chains, and at the far right an open goods lift deck on chains in a brick shaft, wine racks and brick arches on the back wall, candles in bottles and three wall candles lit warm amber, puddles, drips falling from the ceiling, {L_CELLAR}, mid-bright and not dark, {MOCK_END.format(where="standing on the low floor beside the barrels")}',
        'look target for the Cellars (16:9, no key)', '—', 'one screen', 'not cut',
        'a vault ceiling with daylight shafts through three holes, floors at three heights, the flooded cistern under a broken catwalk, the boiler, the kitchen, the goods lift at the right',
        'medium'),
    job('bk-mock-roof', R16, False,
        f'{MOCK}, the flat roof terrace of an old grand hotel on a mountain top at blue hour above a sea of fog: a floor of red-brown and slate roof tiles over a deep stone cornice, two low raised skylight bases one block high near the two ends, a squat brick chimney stack and a rusted water tank standing on the roof as cover, two tall brick chimney stacks with flat tops that stand higher than a man can jump, a broken stone balustrade behind, more chimney stacks and a slate pavilion roof with a lightning rod against the sky, iron lamp posts lit warm amber, at the far right end of the roof a small stone beacon house with stone steps on its left, an arched doorway and a glazed lantern turret, beyond the roof\'s edge a level sea of pale moonlit fog, a full moon at the upper left and the dark sea with a silver moon path far away, a very tall gaunt raider chief in a long grey-teal coat and a straw rain hat holding up a tall lamp pole with one big amber lantern at the right, {L_ROOF}, {MOCK_END.format(where="standing at the left facing him")}',
        'look target for the Roof Terrace (16:9, no key)', '—', 'one screen', 'not cut',
        'the roof with two raised bases, a chimney and a tank as cover, two tall chimney tops as perches, the beacon house door at the right end, the fog sea beyond, the moon, the Lamplighter with his lantern',
        'medium'),
])
