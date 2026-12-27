from .common import (
    BODY, GREEN, L_ALL, L_BARAY, L_COURT, L_GALLERY, L_ROAD, L_WALL, LATERITE, NOS, PLATE, R1, R9, R16, R21,
    SANDSTONE, TS, ground, job,
)

ELEPHANT = (
    'a great bull Asian elephant with dusty grey hide, a high domed head, small ears with pale mottled edges, long '
    'curved tusks with one plain bronze band on each, thick legs like pillars with ochre dust up to the knees and a '
    'thin tail with a tuft'
)
OXEN = 'two pale fawn-and-white humped oxen with short horns, side by side under one wooden yoke on a long cart pole'
CALM = 'calm and unhurt, no wounds, no chains, no goad marks'

RIDES = ('The crossings: the elephant, the carts, the fall and the ferry', [
    job('pk-elephant', R16, True,
        f'pixel art game sprite, straight side view at eye level, one great bull Asian elephant alone and bare, standing still facing right, whole and complete, small in the middle of the picture with a wide margin of flat magenta on all four sides and under its feet: {ELEPHANT}, its trunk hanging straight down with the tip curled, all four legs standing straight, its back one smooth bare curve of grey hide with nothing on it, no deck, no pad, no saddle cloth, no harness, no straps, no howdah, grey hide lit by {L_ALL}, {CALM}, no rider, no driver, no bells, {BODY}, clear readable details, dark outlines',
        'the war elephant\'s body, standing, painted bare: its deck is the whole deck of `pk-howdah-deck`, joined onto its back in cleanup; the heroes ride and fight on that deck across the Dry Baray (16:9, magenta)', '1.0', 'about 290 × 190 s (the elephant 120 w long and 54 w to its back, the deck 104 w wide, its top 64 w over the bed)',
        '`purekey`, `key 0.22`; the deck from `pk-howdah-deck` is set on its back for the stand-in, and drawn as a rigid floor over the walking body',
        'one great bull elephant standing, bare: no deck, no pad, no harness, nothing on its back; its whole body and its feet inside the picture',
        'medium (the deck is joined in cleanup, so the body must come bare and whole)', 'the model will not put a long plank deck on an elephant, so the body is painted bare; a second seed so that one comes whole with its feet clear of the edge'),
    job('pk-elephant-walk', R21, True,
        f'pixel art sprite sheet, 4 frames in one row, the same elephant in every frame, straight side view facing right, with nothing on its back: {ELEPHANT}, four key poses of one slow walk: frame 1 the right foreleg and the left hind leg reaching forward; frame 2 passing, all four legs near upright; frame 3 the left foreleg and the right hind leg reaching forward; frame 4 passing again; the head a little lower in frames 1 and 3, the trunk swinging a little, the back level and at the same height in every frame, same size in every frame, lit by {L_ALL}, {CALM}, no harness, no deck, no rider, {BODY}, dark outlines',
        'reference for the elephant\'s walk: four key poses; its walk frames come later from another tool, as the boss\'s do (21:9, magenta)', '1.0', '4 cells of about 250 × 130 s',
        '`purekey`, `key 0.2`, cut in fourths',
        'the same bull elephant in four key poses of a slow walk, its back level in all four',
        'medium (key poses, not a loop)'),
    job('pk-elephant-parts', R16, True,
        f'pixel art sheet of 5 separate game sprites, the moving parts of one war elephant, straight side view facing right, with wide gaps of flat magenta between them, each whole: top row its head and trunk alone in three clearly different poses, first the trunk hanging straight down, second the trunk rolled up into a tight spiral under the chin, third the trunk raised high over the head with its tip open as it trumpets; bottom row its thin tufted tail alone in two poses, one tail hanging straight down, a second tail curved up in a C; dusty grey hide with pale mottled ear edges and curved tusks with a plain bronze band, lit by {L_ALL}, {CALM}, no loose ears, no legs, {BODY}, dark outlines',
        'the elephant\'s head and trunk and its tail as their own sprites, to move in code; the ear (flat and swung) and the lifted foreleg are cut from this job\'s first painting: it flaps its ears, flicks its tail, trumpets when the ride starts and sweeps a cart away with its trunk (16:9, magenta)', '1.0', 'head and trunk 90 × 110 s, ear 40 × 50 s, tail 12 × 50 s, leg 30 × 60 s',
        '`purekey`, `key 0.2`, `pieces`',
        'the head and trunk in three poses (hanging, rolled in a spiral under the chin, raised to trumpet), a tail hanging and curved up in a C',
        'medium (parts must match the whole elephant)'),
    job('pk-howdah-deck', R16, True,
        f'{TS}, the fighting deck of a war elephant alone, with no elephant, in 3 separate pieces one above the other with wide gaps of flat magenta between them and a wide magenta margin above the top piece and its bell: at the top a whole deck seen edge-on, a long flat level floor of thick planks in a heavy timber frame lashed with rope, a single low bamboo rail on three short posts along its back, two brass bells under its right end, its top one straight level line; in the middle a bare plank floor alone with no rail, no posts and no bells, one plank at its right end snapped with its end hanging down; at the bottom the thick quilted red-brown pad and the three broad rawhide straps that go under it, alone; bleached timber, rope, rawhide and quilted cloth lit by {L_ALL}, the open space between the rail and the deck is flat magenta, no roof, no canopy, no seat, {NOS}',
        'the elephant\'s deck as its own piece: the floor of the ride, joined onto the bare `pk-elephant` in cleanup and drawn level over the walking body (16:9, magenta)', '1.0', 'deck 208 × 28 s (104 × 14 w), pad and straps 150 × 60 s',
        '`key 0.2`, `pieces`; its top row is the walk line',
        'a long plank deck in a lashed timber frame with a low bamboo rail and two bells; a bare plank floor with no rail and one snapped plank hanging; the pad and straps alone',
        'medium'),
    job('pk-oxcart', R16, True,
        f'pixel art game sprite, straight side view at eye level, one raider war cart drawn by oxen, standing still facing right, whole and complete: {OXEN}, and behind them a heavy Khmer ox-cart carrying a tall closed box of solid planks standing on the cart, its flat top a level fighting deck twice as high above the ground as the wheel is tall, its front, back and sides solid planks with no gaps, no posts and no open frame; the cart seen exactly from the side, one very big wooden wheel with eight thick spokes and an iron tyre, the far wheel hidden exactly behind the near one, a long pole that curves up at its front end, a low plank board along the back of the deck, a rack of three spears and a plain oxhide hanging on the box\'s side, the top of the deck one straight level line, the space between the wheel spokes flat magenta, bleached timber, rawhide, iron and pale hides lit by {L_ALL}, the oxen {CALM}, no driver, no riders, no roof, no canopy, no posts, no open cage, no flags, {BODY}, clear readable details, dark outlines',
        'the raiders\' ox-cart, body only, standing: it races in beside the elephant and its raiders jump onto the deck (16:9, magenta)', '1.0', 'about 250 × 150 s (oxen 44 w long, wheels 36 w across, the stage 48 w wide with its top 70 w over the bed)',
        '`purekey`, `key 0.2`; the wheels and the oxen are cut off and moved in code',
        'a pair of humped oxen under a yoke, a big-wheeled Khmer cart with an upswept pole, a raised plank fighting stage with solid sides, spears, a hide; nobody on it',
        'high (a new vehicle: oxen, wheels and a stage in one sprite)', 'the chase is these carts; spoked wheels may key badly and the stage may come as a covered wagon'),
    job('pk-ox-trot', R21, True,
        f'pixel art sprite sheet, 4 frames in one row with gaps of flat magenta between them, straight side view facing right, in each frame a heavy wooden yoke across both necks with a long pole running back from it, and the pair it joins: {OXEN}, the near ox in front and the far ox a little higher behind it, two separate heads each with its own pair of horns, with no cart; each frame its own trot pose: frame 1 the forelegs stretched far forward and the hind legs stretched far back; frame 2 all four legs bunched together straight under the belly; frame 3 the forelegs folded back under the chest and the hind legs reaching forward; frame 4 one foreleg lifted high and bent at the knee and the other legs on the ground; heads low and forward, tails flying back, the yoke at the same height in every frame, same size in every frame, lit by {L_ALL}, {CALM}, {BODY}, dark outlines',
        'reference for the oxen\'s trot: four key poses; their frames come later from another tool (21:9, magenta)', '1.0', '4 cells of about 110 × 70 s',
        '`purekey`, `key 0.12`, cut in fourths',
        'the same yoked pair of humped oxen in four key poses of a trot',
        'medium (key poses, not a loop)'),
    job('pk-oxcart-parts', R16, True,
        f'pixel art sheet of 4 separate game sprites of the parts of a raider ox-cart, straight side view at eye level, flat with no perspective, with wide gaps of flat magenta between them, each whole: the cart\'s body alone, a tall closed box of solid planks with a flat top, with no wheels, no pole and no oxen, its front, back and sides solid planks with no gaps; the cart\'s wreck seen exactly from the side, a tall plank box lying tipped over on its side and split open along one corner, a pole snapped in two beside it, no wheel on it; a heavy wooden yoke on the front end of a long pole that curves up, alone; one loose cart wheel lying flat on the ground, seen exactly edge-on as a thin flat bar; bleached timber, iron and rawhide lit by {L_ALL}, no wheels seen face-on, no flags, {NOS}',
        'the cart\'s body, its wreck, its yoke and a loose wheel: a cart whose raiders are all beaten falls behind and tips over; the turning wheels, face-on, are cut from this job\'s earlier paintings (16:9, magenta)', '1.0', 'wheels 72 and 56 s across, body 120 × 110 s, wreck 150 × 80 s',
        '`key 0.2`, `pieces`',
        'the cart body as a tall closed plank box with no wheels, the wreck tipped on its side seen flat from the side, a yoke on its pole, a loose wheel edge-on; no face-on wheels',
        'medium'),
    job('pk-stage-east', R16, True,
        f'pixel art side-scrolling game set piece sprite, straight side view at eye level, flat with no perspective, the raiders\' elephant loading stage standing alone, no dike, no earth, no ground, the whole stage small in the middle with flat magenta on all four sides: a level deck of thick planks on a frame of heavy timber posts and cross beams, four blocks tall and six blocks wide, the top of the deck one straight level line, its left side one straight upright row of posts and its right side sheer, with two thick bumper logs wrapped in rope where the elephant stands against it, on the deck a heavy picket post with a short broken end of thick rope and a brass bell, a rack of sugar cane and palm leaves as fodder, a wooden water trough and a mounting block, under the deck stacked crates of stone, every bay of the frame square and as tall as a standing fighter so it reads as a staging and not as a ladder, bleached timber, rope and rawhide lit by {L_ROAD}, the open bays flat magenta, no rungs, no elephant, no rocks, no stone slope, {NOS}',
        'set piece, `once`: the end of the Laterite Road, where the hero walks onto the elephant\'s deck (16:9, magenta)', '1.0', 'about 192 × 170 s (96 × 64 w of staging, the things on it up to 20 w more)',
        '`key 0.2`',
        'a timber staging four blocks tall standing alone with no dike and no ground, a level plank deck, bumper logs on its sheer right side, a picket post with a broken rope and a bell, fodder, a trough, crates under it',
        'medium'),
    job('pk-landing-west', R16, True,
        f'{TS}, 2 separate pieces of an ancient Khmer stone landing terrace on the bank of a dried-up reservoir, standing apart on one foot line with a wide gap of flat magenta between them: on the left the terrace itself, six blocks wide and four blocks tall, a level top of worn sandstone paving slabs with a rounded lip, its top one straight level line, its body of {LATERITE} on a moulded sandstone base, along its front under the lip a low frieze of small carved geese in a row, its left side sheer with two short square stone mooring posts on its top edge, its right side cut off perfectly straight; on the right its stair, one flight of eight low worn sandstone steps going down from left to right, each step half a block tall and one block deep, solid laterite underneath down to the foot line, cut off straight at both ends; every block the same size on one regular pixel grid, {ground('wall')}, lit by {L_WALL}, no statues, no human figures, no faces, no handrail, no water, {GREEN}, {NOS}',
        'set piece, `once`: where the elephant comes in on the baray\'s west bank, and the walked flight down from it to the foot of the Outer Wall (16:9, magenta)', '1.0', 'terrace 96 × 64 w, stair 128 × 64 w',
        '`key 0.25`, `pieces`',
        'a laterite and sandstone landing terrace with a paved top, a frieze of small geese, two mooring posts on its sheer left side; and a flight of eight low steps going down to the right',
        'medium'),
    job('pk-fall-shaft', R9, False,
        f'pixel art vertical game background, straight front view, flat with no perspective, one flat wall face only of a ruined ancient Khmer temple, seen straight on and filling the whole picture from edge to edge, no side walls, no corners, no floor, no room: {SANDSTONE} in level courses running straight across from edge to edge, at the top the stepped corbel stones of a broken vault round a ragged hole filled with plain pale gold, below it a band of plain lotus-petal moulding running straight across, then a false window of turned stone balusters carved solid on the wall, a shallow niche with an empty lotus pedestal, dry fig roots running down the wall from the hole, one thick raider rope hanging straight down the left side, the courses running on down to the bottom edge, {L_GALLERY}, mid-bright all over with no dark areas, no paving, no rubble, no statues, no figures, no faces, no ladder, no sky, {PLATE}',
        'the fall\'s shaft: what scrolls up behind the heroes as they drop from the gate\'s roof into the Fallen Galleries (9:16, no key)', '1.0 upward', '384 × 684 w; the fall shows its lowest 430 w',
        'scale 0.5, no key; its lowest 216 w is the first screen of the galleries; a `pk-fx-light` shaft and `pk-fx-sand` motes fall through the hole',
        'one flat sandstone wall face from a broken corbel vault with a pale hole at the top, down past a moulding, a false window, an empty niche and fig roots to the bottom edge; no side walls, no floor (the heap they land on is set in front)',
        'medium (a tall interior can come near black)'),
    job('pk-ferry-raft', R21, True,
        f'pixel art game sprite, one rope ferry raft of an old temple moat, seen exactly from the side so the deck is one thin straight line and its top is not visible, drawn as a flat edge-on profile at eye level, the whole raft small in the middle of the picture with flat magenta beyond both ends and under it, floating, whole and complete: a long level deck of thick planks seen only as its edge, on a raft of big bamboo bundles lashed with rope and seen along their length, the top of the deck one straight level line, a single low bamboo rail on three short posts standing up from the deck, at each end of the deck one short upright timber post with a wooden rope guide on its top, a short length of thick rope running level through the two guides and ending just past each post, a bronze bell hanging on the right post, nothing lying on the deck, the deck is five times as wide as the rail is tall so a fighter can stand on it, the open space between the rail, the posts and the deck is flat magenta, a thin dark wet band along the bottom of the bamboo, straw-gold and grey bamboo, bleached planks and rope lit by {L_ALL}, no water, no roof, no cabin, no sail, no nets, no deck surface seen from above, {BODY}, clear readable details, dark outlines',
        'the rope ferry, body only: the heroes stand on it and are drawn across the lily moat to the Garuda Court (21:9, magenta)', '1.0', 'about 200 × 90 s (deck 96 w wide, posts 20 w tall)',
        '`purekey`, `key 0.17`; the rope goes on to both banks as a line in code',
        'a long plank deck edge-on on lashed bamboo bundles, a low rail, two short posts with rope guides and a short rope through them, a bell; nothing else on it; the whole raft inside the picture',
        'high (a raft wants a hut or a sail; it must be an open deck)', 'the last crossing before the boss; a raft may come with a thatch hut on it'),
    job('pk-ferry-posts', R16, True,
        f'pixel art sheet of separate game sprites of the two ends of a rope ferry, straight side view, in one row standing apart, each whole on its own flat foot line: a heavy timber mooring post with the ferry rope wound three times round it and tied off; a taller timber post with a big wooden pulley wheel seen exactly face-on near its top; a short plank gangway on two logs; a sandstone landing step of three low steps with one short stone mooring post; bleached timber, thick straw-coloured rope and grey-buff sandstone lit by {L_WALL}, the rope ends cut off, no boats, no water, {NOS}',
        'the ferry\'s rope posts on the near and the far bank of the moat, its gangway and the far landing step (16:9, magenta)', '1.0', 'posts 10 × 40 and 12 × 56 w, gangway 32 × 8 w, landing step 48 × 24 w',
        '`key 0.15`, `pieces`',
        'a mooring post with a wound rope, a taller post with a pulley wheel, a plank gangway, a sandstone landing step with a mooring post',
        'low'),
])

DOOR_TEXT = (
    'pixel art side-scrolling game prop, a building seen from the side for a side-scrolling platform game, drawn in '
    'three-quarter view from the front left, read from left to right: on the far left a short flight of five worn '
    'grey-buff sandstone steps rising from the ground to a low stone porch, then the left end wall of a small '
    'ancient Khmer rest house of an old royal road: one long narrow hall of grey-buff sandstone and rust-red '
    'laterite blocks on a low moulded base under a curved stone roof carved like rows of tiles, and rising over '
    'its far right end {tower}, the whole roof and the whole tower shown; that left end wall faces the steps and '
    'holds the only entrance, one tall open doorway with two round colonettes under a lintel carved with leaf '
    'scrolls and a small flame-shaped pediment, seen at an angle, its door frame drawn in perspective and its '
    'inside a deep warm dark brown that is almost black, so someone climbing the steps from the left walks '
    'straight into it; the long front wall turns away to the right and has no door, only three false windows of '
    'turned stone balusters carved solid on the wall, a small clay oil lamp burning in a niche beside the '
    'doorway, streaks of charcoal-grey lichen and ochre stains on the stones, the steps and the building stand '
    'together on one flat level ground line along the very bottom, nothing under them, no roots, no rocks, no leaf '
    'piles, no slope, the bottom edge is a straight horizontal line, ' + L_ALL + ', grey-buff stone and rust-red '
    'laterite, the whole building small in the middle of the picture with wide empty space above its roof and on '
    'both sides, nothing touching the edges of the picture, no ground and no ledge under it, no plants at its '
    'foot, no statues, no figures, no faces, no people, no flags, no signs, no letters, no text, no dust clouds, '
    'no haze, no glow, no light rays, no pink, no purple'
)
TOWER = 'a short stepped lotus-bud tower of three tiers with a rounded top'
TOWER_TALL = (
    'a stepped lotus-bud tower twice as tall as the hall, of five tiers with a false door on its lowest tier and '
    'a rounded top'
)
DOOR_USE = (
    'the END door of Preah Khan: the stone rest house on the old royal road at the far end of the court, which '
    'the heroes walk into after the boss; Beng Mealea starts on it turned round'
)
DOOR_SHOW = (
    'steps on the left up to a porch, the left end wall with the only doorway (warm dark inside) under a '
    'leaf-scroll lintel, a lit oil lamp beside it, the long front wall turning away with false windows and no '
    'door, a lotus-bud tower over the far end; ONE flat ground line under steps and building'
)

DOOR = ('The end door', [
    job('pk-door-end', R1, True, DOOR_TEXT.format(tower=TOWER),
        DOOR_USE + ' (1:1, magenta)', '1.0', 'about 180 × 170 s, as `pine-ridge.png`',
        '`purekey`, `key 0.2`; check the bottom row is one straight line; the lamp\'s glow is `pk-fx-light`',
        DOOR_SHOW,
        'high (the door rule: three-quarter view, one doorway, a flat ground line)', 'doors need several seeds; earlier ones floated on roots and leaf piles'),
    job('pk-door-end-tall', R9, True, DOOR_TEXT.format(tower=TOWER_TALL),
        DOOR_USE + ', with a taller tower (9:16, magenta)', '1.0', 'about 150 × 230 s',
        '`purekey`, `key 0.18`; use it only if neither 1:1 picture passes, or if a taller landmark reads better in the jungle of Beng Mealea',
        DOOR_SHOW + '; the tower twice as tall as the hall',
        'high'),
])

RAIDER = (
    'pixel art game character sprite, detailed like a modern 16-bit fighting game, full body, side view facing '
    'right, one clean figure whole and complete'
)
RAIDER_LIGHT = 'warm gold rim light from the upper right on his front and dusty teal shade on his back'

RAIDERS = ('Raiders (painted, and not used)', [
    job('pk-lancer', R1, True,
        f'{RAIDER}, standing ready pose holding a very long bamboo ox goad level in both hands, its tip an iron spike with a curved iron hook, a tall rangy raider cart driver with sun-browned skin, a wide flat straw hat tied under his chin, a faded red checkered krama over his nose and mouth against the dust, a sleeveless rawhide jerkin, a short rust-brown wrapped kilt, cloth wraps from ankle to knee, bare feet, a coiled rope at his belt and a small round hide shield slung on his back, {RAIDER_LIGHT}, {BODY}',
        '`lancer` concept and stance: the Goad Lancer fights from a cart\'s stage with a long hooked goad and pulls a fighter toward the deck\'s edge (stand-in: `vulture`, with the chain hook\'s pull) (1:1, magenta)', '1.0', 'body 60 s tall, goad 110 s long',
        '`purekey`, `key 0.07`, `match`',
        'a rangy cart driver in a flat straw hat with a krama over his face, a rawhide jerkin, a very long bamboo goad with an iron hook held level; body only',
        'low'),
    job('pk-runner', R1, True,
        f'{RAIDER}, low running crouch pose with two short curved sickles held back at his sides, a small lean dust raider with sun-browned skin, wrapped from his head to his knees in strips of ochre and tan cloth, only his narrowed eyes showing between a head wrap and a faded red checkered krama over his nose and mouth, leather bracers on bare forearms, a faded red krama sash, bare shins and bare feet, a small water gourd at his belt, {RAIDER_LIGHT}, the cloth hanging still, {BODY}',
        '`runner` concept and stance: the Dust Runner comes fast and low out of the dust, slides under a blow and is gone again (stand-in: `jackal`) (1:1, magenta)', '1.0', 'body 50 s tall',
        '`purekey`, `key 0.07`, `match`',
        'a small lean raider wrapped in ochre cloth strips with only his eyes showing, a red krama over his face, two sickles, in a low running crouch; body only',
        'medium (ochre cloth on magenta)'),
    job('pk-hauler', R1, True,
        f'{RAIDER}, standing braced pose leaning a little forward under a load, a huge broad heavy raider with sun-browned skin and a shaved head, a faded red checkered krama tied round his brow, a thick rawhide shoulder pad, a sleeveless padded brown vest, a long leather apron, thick cloth wraps on his forearms, dark trousers and heavy sandals, on his back a tall timber carrying frame with one big squared block of plain rough stone roped to it, as wide as his shoulders, his hands gripping the frame\'s two shoulder poles, an iron pry bar hanging at his belt, {RAIDER_LIGHT}, a plain rough block with no carving, {BODY}',
        '`hauler` concept and stance: the Stone Hauler turns his back and the block is his shield; then he heaves it over his head and throws it, and it stays where it lands as a step (stand-in: `shield`) (1:1, magenta)', '1.0', 'body 62 s tall, wide',
        '`key 0.07`, `match`',
        'a huge raider bent under a carrying frame with one big plain block of stone roped to it, a rawhide shoulder pad, a pry bar at his belt; body only',
        'low'),
])

BOSS_LOOK = (
    'Krut, a great winged guardian of living stone and gold: the tall broad-chested body and strong arms of a man '
    'with skin the colour of warm red-brown sandstone, the head of an eagle with a strong hooked beak of dull gold, '
    'round calm eyes and a crest of short feathers under a tiered Khmer crown of dull gold, two great wings of '
    'layered rust-red and gold feathers growing from his shoulders, a jewelled collar, armbands and bracelets of '
    'dull gold, a short wrapped kilt of dark red cloth with a gold belt and a long front sash, feathered thighs, '
    'eagle legs with scaled shins and heavy dark talons, and a short fan of tail feathers'
)
BOSS_LIGHT = 'strong warm copper-gold rim light from the right on his front and umber-teal shade on his back'
BOSS_MOOD = 'noble, calm and dignified, a guardian and not a monster, his beak closed'

BOSS = ('Boss: Krut (reference pictures)', [
    job('pk-boss', R1, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side three-quarter view facing right, standing idle pose, one clean figure whole and complete, {BOSS_LOOK}, standing upright with his feet apart on the ground, his wings half folded behind him with their tips near the ground, his arms loose at his sides with open taloned hands, {BOSS_MOOD}, {BOSS_LIGHT}, the feathers lying still, no flying feathers, no weapon, no banner or flag, {BODY}',
        'boss concept, standing: the reference the animation tool works from (stand-in body: `djinn`) (1:1, magenta)', '1.0', 'in a 256 × 160 s frame: body 110 s tall, the folded wings to 130 s, feet at (128, 156)',
        '`purekey`, `key 0.15`, `match` 48 colours',
        'Krut standing: a man\'s body in sandstone red-brown, an eagle\'s head under a tiered gold crown, half-folded rust-red and gold wings, a gold collar, a dark red kilt, eagle legs; calm; body only',
        'high', 'the reference every boss frame is drawn from; he must come noble, not monstrous'),
    job('pk-boss-fly', R16, True,
        f'pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body, side three-quarter view facing right, hovering in the air, one clean figure whole and complete, {BOSS_LOOK}, both wings spread wide and level, one to the left and one to the right, every long feather shown, his legs drawn up a little with the talons open, his arms held out low with open hands, {BOSS_MOOD}, {BOSS_LIGHT}, no flying feathers, no wind lines, no weapon, no banner or flag, {BODY}',
        'boss reference, in the air: his wing span and how the wings join his back, for the hover, the wing beat and the gale (16:9, magenta)', '1.0', 'about 250 × 130 s in a 256 × 160 s frame',
        '`purekey`, `key 0.19`, `match` 48 colours',
        'the same guardian hovering with both wings spread wide and level, legs drawn up, talons open; body only, no wind lines',
        'high (two great wings spread in one wide picture)', 'most of the fight is in this pose; wings can come uneven or cut by the edges'),
    job('pk-boss-swoop', R9, True,
        f'a man with an eagle\'s head and great wings diving straight down head first, seen exactly from the side, large in the picture, his whole figure upright from his tail feathers at the top to his crowned eagle head at the bottom, a margin of flat magenta above his tail and below his crown, one clean figure whole and complete, pixel art game boss sprite, detailed like a modern 16-bit fighting game, full body: {BOSS_LOOK}, both wings swept back along his body and folded close, their tips reaching up past his feet, his arms pressed back along his sides, his eagle legs drawn up under his chest with the talons open and pointing down the way his head points, his chest and talons toward the left side of the picture and his back and wings toward the right, {BOSS_MOOD}, warm copper-gold light on his gold and his feathers, not standing, not crouching, not hovering, no flying feathers, no speed lines, no weapon, no banner or flag, {BODY}',
        'boss reference, the swoop: how the wings and the talons look in the low dive along the floor; painted upright as a dive straight down and turned level in cleanup (9:16, magenta)', '1.0', 'about 230 × 90 s in a 256 × 160 s frame, once turned level',
        '`purekey`, turn 90° counter-clockwise so his head points right and his talons hang under him (mirror it if they come out on top), `key 0.21`, `match` 48 colours',
        'the same guardian as `pk-boss` (a man\'s body and arms, red kilt, gold crown, eagle head) diving head first with his wings swept back along his body and his talons forward, upright in the painting; body only, no speed lines',
        'medium (painted upright and turned in cleanup; it must keep the man\'s body and not come as a plain eagle)'),
    job('pk-boss-parts', R16, True,
        f'pixel art sheet of separate game sprites, the parts of a great winged guardian, each whole and lying level or standing: one great wing spread flat with three rows of rust-red and gold feathers; the same wing folded; one long flight feather with a bronze-gold edge; three small body feathers; a tiered Khmer crown of dull gold; a jewelled gold collar; one eagle foot with heavy dark talons; a short fan of tail feathers; rust-red, gold and dull gold lit by {L_ALL}, {NOS}',
        'Krut\'s parts as their own sprites: a wing spread and folded for the animation tool, the feathers he throws, and what lies on the court when he has gone back to his wall (16:9, magenta)', '1.0', 'wing 150 × 80 s spread, 60 × 100 s folded, feathers 12–28 s, crown 24 × 28 s, collar 30 × 14 s, foot 24 × 30 s, tail 40 × 30 s',
        '`key 0.14`, `pieces`',
        'a wing spread and folded, a flight feather, three small feathers, a tiered crown, a collar, a taloned foot, a tail fan',
        'medium'),
])

MOCK = (
    'pixel art mock-up of one full screen of a side-scrolling platform beat em up game, straight side view, flat '
    'with no perspective, the ground is built from square block tiles with clear walkable top lines at many '
    'different heights, never one flat floor, the play plane reads as a clear shape against a paler background'
)
MOCK_END = (
    'one small lone warrior hero in dark clothes with a green scarf and two short blades, about one eighth of the '
    'picture tall, {where}, rust-red, straw-gold, ochre and dusty teal with long shadows reaching to the left, '
    'no health bars, no score, no interface, no signs, no ladders, no flags, no banners, no symbols, no letters, '
    'no text, no pink, no purple, no black areas'
)

MOCKS = ('Zone mocks (the look to build toward; nothing is cut from them)', [
    job('pk-mock-road', R16, False,
        f'{MOCK}, an old raised laterite road through dry forest on a hot dry-season afternoon: a low road of packed red earth at the left with a raider ox-cart loaded with a crated stone and a tall termite mound, a flight of low laterite steps up to a higher road on an embankment of rust-red laterite blocks, an ancient laterite bridge of tall narrow corbel arches over a dry stream bed with a way down into the bed and a candle shrine under the arches, the far end of the bridge broken with a heap of fallen blocks, a block step up to the top of a great earth dike at the right with a raider picket gate of sharpened logs, a floating laterite shelf with dry roots hanging under it, leafless dry-forest trees, sugar palms and straw-gold grass, a clay smelting furnace with sparks, big dry leaves falling, a thin dust devil far off, {L_ROAD}, the road and the light both lead the eye up and to the right, {MOCK_END.format(where="standing on the lower road beside the cart")}',
        'look target for the Laterite Road (16:9, no key)', '—', 'one screen', 'not cut',
        'the road in three heights with a walked flight, the corbel-arched bridge with a cave under it, its broken end, the dike and the picket gate at the upper right',
        'medium'),
    job('pk-mock-baray', R16, False,
        f'{MOCK}, a ride across a huge dried-up reservoir late in the afternoon: in the middle of the screen a great bull war elephant walking to the right over pale cracked mud, on its back a long flat plank floor lashed with rope, no box, no seat, no cloth, no howdah, the hero standing on top of that plank floor, high above the ground; on the left a raider ox-cart with two humped oxen and very big spoked wheels racing beside it with a raised plank stage as high as the elephant\'s plank floor and a raider with a long hooked goad on it, knee-deep gold dust rolling under the elephant and the cart, a shallow pool with lily pads, white lilies and a grey water buffalo ahead on the right with white egrets flying up from it, dead silver trees and sugar palms standing in the bed, a small ruined sandstone island temple in the middle distance, a long far bank with a laterite wall and ruined towers, a low sun at the right in an amber and orange sky, {L_BARAY}, {MOCK_END.format(where="high on the plank floor on the elephant, facing left toward the cart")}',
        'look target for the Dry Baray (16:9, no key)', '—', 'one screen', 'not cut',
        'the war elephant with a long flat plank floor on its back and the hero standing on it, an ox-cart with a stage alongside, knee-deep dust, the pool with buffalo and egrets, the island temple, the far wall, the low sun',
        'medium'),
    job('pk-mock-wall', R16, False,
        f'{MOCK}, every surface seen exactly from the side, no floor surfaces visible, no steps seen from above, no road going into the distance, the outer wall of a ruined Khmer temple city late in the afternoon: a great rampart of rust-red laterite blocks four blocks tall with a sandstone coping running across the screen, its top a walkway, a raider scaffold of lashed bamboo with a plank stair and decks against its left part, a breach in the middle where the wall has fallen to a lower rubble floor with a rope-and-plank bridge across it, at the right a ruined sandstone gate tower with a flame-shaped pediment of leaf scrolls, bare trees and sugar palms beyond the wall, a far wall of dust storm rising at the right under a burnt orange sky with the sun low, {L_WALL}, {MOCK_END.format(where="standing on top of the wall near the breach")}',
        'look target for the Outer Wall (16:9, no key)', '—', 'one screen', 'not cut',
        'the laterite wall seen flat from the side with a bamboo scaffold up it, the wall walk, the breach under a rope bridge, the gate tower at the right, the storm rising',
        'medium'),
    job('pk-mock-galleries', R16, False,
        f'{MOCK}, the fallen galleries inside a ruined Khmer temple: a long sandstone gallery with square pillars and a corbelled stone roof along the top of the picture with three holes in it, a slanting shaft of warm gold sunlight with dust motes falling through each hole from the upper right, a paved floor at the left with a heap of fallen roof stones, a section where the roof is gone and a heap of blocks makes steps up onto the roof, the curved stone roof as a second walkway above with one cracked slab, a low doorway half blocked by a fallen lintel, a raised cloister court at the right open to an orange sky with a slab on two pillar stumps, false windows of stone balusters on the back wall, a candle shrine in a niche, strangler fig roots over a doorframe, torches lit warm amber, a ruined lotus-bud tower over the wall, {L_GALLERY}, {MOCK_END.format(where="standing on the gallery floor in a shaft of light")}',
        'look target for the Fallen Galleries (16:9, no key)', '—', 'one screen', 'not cut',
        'a roofed gallery with sun shafts through three holes, a block heap up to the roof walk, a cracked slab, a low doorway, the open cloister court at the right, a tower over the wall',
        'medium'),
    job('pk-mock-moat', R16, False,
        f'{MOCK}, the crossing of an old temple moat late in the afternoon: a sandstone quay with a paved top at the left with a timber rope post, still olive-teal water across the middle of the screen with green lily pads, white water lilies and tall lotus leaves, a rope ferry raft of bamboo bundles with a plank deck and a low rail half way across on a level rope, its wake two thin lines, a red dragonfly and a frog on a lily pad, at the right a second quay with a landing step, and beyond the water a long sandstone wall with a row of great carved winged guardian figures holding up its cornice, three ruined towers over it, a towering ochre wall of dust storm filling the sky behind them with a dim copper sun, gold glints on the water, {L_WALL}, {MOCK_END.format(where="standing on the raft looking to the right")}',
        'look target for the lily moat crossing (16:9, no key)', '—', 'one screen', 'not cut',
        'two sandstone quays, lily water between, the rope ferry half way across, the wall of winged guardians beyond, the dust storm towering behind it',
        'medium'),
    job('pk-mock-court', R16, False,
        f'{MOCK}, the central court of a ruined Khmer temple inside a dust storm at the end of the afternoon: a floor of big worn sandstone paving slabs with ridges of blown sand, two low raised platforms one block high near the two ends, a fallen pediment block and a stack of column drums standing on the floor as cover, a broken square pillar with a flat top, behind them a long sandstone wall with five great carved winged guardian figures holding up its cornice and one empty niche, a great heap of fallen blocks with one doorway standing over the wall, at the far right a small stone rest house with steps on its left, a doorway and a lotus-bud tower, walls of ochre dust over both ends of the court, two tall spinning dust devils, sand streaking level, a dim copper sun at the right, and in the air above the court a great winged guardian with an eagle\'s head, a tiered gold crown and spread rust-red and gold wings, his shadow on the paving under him, {L_COURT}, {MOCK_END.format(where="standing at the left looking up at him")}',
        'look target for the Garuda Court (16:9, no key)', '—', 'one screen', 'not cut',
        'the paved court with two raised bases, two covers and a low pillar, the Garuda wall with its empty niche, the rest house door at the right, dust walls and dust devils, Krut in the air with his shadow under him',
        'medium'),
])
