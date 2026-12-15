# sky plates, cards, the layers of each zone and the set pieces
from bs_common import CARVE, GREEN, KEYTAIL, LATERITE, LIGHT, PLATETAIL, SHADE, STONE, group, job

PLATE = 'pixel art, wide side-scrolling game background, fine detailed pixel art, '
PLATE_CUT = '`plate <src> {} 0 672 504 48`; never repeats at 0.03'
FAR = 'pixel art side-scrolling game far background layer, straight side view, '
MID = 'pixel art side-scrolling game middle background layer, straight side view, '
NEAR = 'pixel art side-scrolling game near background layer, straight side view, '
FRONT = (
    'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very '
    'close to the camera rising from the bottom edge with very wide gaps of flat magenta between them: '
)
FAR_END = 'flat solid magenta sky above it, cut off flat along the bottom edge'
ROW_END = 'flat solid magenta background, the feet cut off flat on one line at the bottom'
SET = 'pixel art game background set piece, straight side view, '
SET_END = (
    'wide flat magenta all around and nothing touching the edges of the picture, no people, no statues of '
    'people, no figures in the carvings, no faces, no fire, no smoke, the foot flat on one line, ' + KEYTAIL
)
CITADEL = 'an ancient Khmer temple citadel of ' + STONE

group('Whole road')

job(
    'bs-sky-first-light', 'u', False,
    PLATE + 'the last minutes before sunrise over a flat rice plain, the sky deep teal-blue at the top with a '
    'few last small stars, going down through blue-green to a wide band of ember-red and gold along the '
    'horizon that is brightest at the right edge, long thin level cloud bars lit red-gold from below and from '
    'the right, the horizon a low level line in the lower third of the image with a far row of tall sugar '
    'palms with round crowns and a few rounded trees as small clear teal silhouettes, ripe gold rice fields '
    'and thin strips of still water catching the red-gold sky, the lowest quarter of the image soft pale gold '
    'and teal haze over the fields with little detail, no sun disc, no moon, no mist, no fog, no smoke, no '
    'fire, no buildings, no big trees in front, no dark foreground, no roads, ' + PLATETAIL,
    use='back plate of the Moat Causeway (21:9, no key)', par='0.03', size='504 × 216 w',
    cut=PLATE_CUT.format('back-moat.png') + '; horizon near row 150',
    shows='blue hour: teal sky, an ember-red and gold band on the right, sugar palms and rice as small '
    'silhouettes, the lowest quarter pale and plain', risk='low',
)

job(
    'bs-sky-red-dawn', 'u', False,
    PLATE + 'a red dawn over a flat rice plain seen from the top of an old wall, a huge sky of crimson-orange '
    'and gold with long level cloud bars burning red-gold on their undersides, teal-blue only at the very '
    'top, the glow strongest at the right edge where the sun is about to rise so everything is lit from the '
    'right, the horizon a level line near the middle of the image with rows of small sugar palms, ripe gold '
    'rice fields in a patchwork with thin shining water lines and far low blue-teal hills, the lowest quarter '
    'of the image soft pale gold haze with little detail, no sun disc, no moon, no mist, no fog, no smoke, '
    'no fire, no buildings, no big trees in front, no dark foreground, no roads, ' + PLATETAIL,
    use='back plate of the Gate Wall (21:9, no key)', par='0.03', size='504 × 216 w',
    cut=PLATE_CUT.format('back-wall.png') + '; horizon near row 115; fold any pink toward `#f08a3a`',
    shows='the red dawn from the wall top: crimson-orange and gold cloud bars, the rice plain small below, '
    'the lowest quarter pale and plain', risk='medium (a red sky drifts to pink)',
)

job(
    'bs-sky-smoke', 'u', False,
    PLATE + 'the dawn sky above a burning temple yard seen from down between high walls: the whole sky a low '
    'heavy ceiling of smoke in flat rolling bands of umber-brown, burnt orange and dull ember-red, lit hot '
    'orange along its underside from the fires below and from the lower right, three ragged gaps showing a '
    'red-gold dawn sky behind, the bands leaning to the left as the smoke drifts, the lowest quarter of the '
    'image a soft even glow of pale amber-gold with little detail, no flames, no sparks, no buildings, no '
    'trees, no sun disc, no grey-black, ' + PLATETAIL,
    use='back plate of the Burning Galleries; swapped out for `bs-sky-sunrise` half way up the hoist ride '
    '(21:9, no key)', par='0.03', size='504 × 216 w', cut=PLATE_CUT.format('back-burn.png'),
    shows='a smoke ceiling in umber and ember-orange bands, lit from below, three gaps of red-gold sky, the '
    'lowest quarter a pale amber glow', risk='medium (it may come near black: lift it in code)',
)

job(
    'bs-sky-sunrise', 'u', False,
    PLATE + 'sunrise seen from a high temple terrace: a clear pale gold sky at the horizon going up to fresh '
    'light blue-teal at the top, a few small high clouds lit gold on their right sides, the sun still just '
    'under the horizon at the right edge with a bright wide glow of pale gold there, far below a flat plain '
    'of ripe gold rice fields, thin shining water lines, rows of sugar palms and far blue-teal hills, three '
    'thin level strips of pale gold morning haze painted flat over the fields, the horizon near the middle '
    'of the image, the lowest quarter of the image soft pale gold with little detail, no sun disc, no moon, '
    'no smoke, no fire, no buildings, no big trees in front, no dark foreground, no roads, ' + PLATETAIL,
    use='back plate of the Library Terraces, the top of the hoist ride, and the plate the court fades to when '
    'the Ash King falls (21:9, no key)', par='0.03', size='504 × 216 w',
    cut=PLATE_CUT.format('back-terrace.png') + '; horizon near row 110',
    shows='clear gold sunrise: pale gold horizon, light blue-teal above, the rice plain far below, the '
    'lowest quarter pale and plain', risk='low',
)

job(
    'bs-sky-court', 'u', False,
    PLATE + 'the sun has just risen over a flat rice plain: exactly one round white-gold sun disc sitting on '
    'the horizon a little right of the middle of the image, the sky round it blazing gold and orange, going '
    'out to crimson-orange and then deep teal-blue at the top, long level cloud bars with burning gold edges '
    'lit from the sun, two thin bands of umber-brown smoke drifting high across the sky, the horizon a low '
    'level line in the lower third with tiny sugar palm silhouettes, the lowest quarter of the image a soft '
    'even pale gold glow with little detail, one sun only, no moon, no lens flare, no mist, no buildings, no '
    'big trees in front, no dark foreground, no magenta, ' + PLATETAIL,
    use='the boss arena\'s plate (21:9, no key)', par='0.03', size='504 × 216 w',
    cut=PLATE_CUT.format('back-court.png') + '; the sun near x 300, row 140, between the towers of '
    '`bs-court-sanctuary`; fold any pink toward `#f2843c`',
    shows='the risen sun on the horizon right of the middle, gold and crimson-orange sky, teal at the top, '
    'two thin smoke bands, the lowest quarter a pale gold glow (the band behind the fighters)',
    risk='high (the finale\'s whole look, and a sunrise drifts to pink)',
    twin='the finale\'s whole look; a sunrise drifts toward pink and purple',
)

job(
    'bs-card', 'w', False,
    'pixel art key art for a game mission card, ' + CITADEL + ' at dawn, seen from across its moat: a '
    'straight causeway of rust-red laterite lined with square stone posts crossing still water full of round '
    'lotus leaves toward a gate pavilion with a tall triangular pediment whose corners curl up like flames, '
    'a long low enclosure wall, and behind it three small richly carved sanctuary towers standing close '
    'together, raider torches burning along the wall, two columns of smoke rising and a fire glow inside the '
    'walls, tall sugar palms and ripe gold rice fields on both sides, a red-gold dawn sky with teal-blue at '
    'the top reflected in the moat, every stone lit red-gold from the right with deep teal-blue shadows, in '
    'the lower left corner a lone Khmer warrior with two blades seen from behind, small, looking across the '
    'causeway, cinematic low camera, no flags, no banners, no pink, no purple, no text, no letters, no logo',
    use='mission card (16:9, no key)', par='—', size='like the other cards',
    cut='`plate <src> card.png 0 768 384 64`',
    shows='the whole citadel across the moat at dawn: causeway, flame-gabled gate, wall, three towers, '
    'torches and smoke, palms and rice, the hero small in the corner', risk='medium (the stone may go pink)',
)

job(
    'bs-card-boss', 'w', False,
    'pixel art key art for a game mission summary picture, the inner court of ' + CITADEL + ' at sunrise, '
    'three small richly carved sanctuary towers standing close together behind, fires burning in iron '
    'baskets and smoke drifting, in the middle a tall raider king standing on a heavy war wagon of timber '
    'and bronze, wearing a dark bronze helm with a crest of five flame-shaped tongues and a charcoal-grey '
    'mantle, holding a long-handled war axe with a curved blade, the white-gold sun rising behind the '
    'towers, sparks in the air, red-gold light from the right with deep teal-blue shadows, dramatic low '
    'camera, no flags, no banners, no pink, no purple, no text, no letters, no logo',
    use='mission summary picture (16:9, no key)', par='—', size='384 × 216 w',
    cut='`plate <src> summary.png 0 768 384 64`',
    shows='the Ash King on his siege throne before the three towers, the sun rising behind, fire and sparks',
    risk='low',
)

job(
    'bs-card-ending', 'w', False,
    'pixel art key art for the ending picture of a game, peace after the battle: ' + CITADEL + ' in clear '
    'morning light seen from its causeway, the three small carved sanctuary towers and the flame-gabled gate '
    'whole and glowing warm, the fires out and only two thin threads of pale smoke left, white lotus flowers '
    'open on the still moat, a flock of small birds flying over the towers, a white frangipani tree in '
    'flower, tall sugar palms and ripe gold rice fields, a clear pale gold and light blue-teal morning sky, '
    'warm gold light from the right with soft teal-blue shadows, in the lower left a lone Khmer warrior with '
    'two sheathed blades seen from behind, small, walking away along the causeway, calm wide composition, no '
    'flags, no banners, no pink, no purple, no text, no letters, no logo',
    use='the picture after the last boss falls: the game\'s ending (16:9, no key)', par='—', size='384 × 216 w',
    cut='`plate <src> ending.png 0 768 384 64`',
    shows='the citadel at peace in full morning: fires out, lotus open, birds back, the hero walking away',
    risk='low',
)

group('Moat Causeway (3 screens)')

job(
    'bs-moat-far', 'u', True,
    FAR + 'the far bank of a wide temple moat seen from far away: a long low enclosure wall of ' + LATERITE
    + ' running level across the whole width, many tall sugar palms with round crowns and a few rounded '
    'trees standing behind it and in front of it, a small gate pavilion with a pointed gable whose corners '
    'curl up like flames right of the middle, the stepped tops of three small sanctuary towers of ' + STONE
    + ' showing over the wall on the right, ripe gold rice at its foot, soft shapes with little detail in '
    'cool teal haze, the right-hand edges touched by red-gold first light from the right, the uneven top '
    'line sits in the upper third of the image, ' + GREEN + ', no fire, no smoke, no flags, no text, no '
    'pink, no purple, no black areas, ' + FAR_END,
    use='far strip (21:9, magenta)', par='0.12', size='504 × about 110 w, its foot on row 172',
    cut='`key 0.3214`, haze 0.35 toward `#3f7f86`, ends joined with `join`',
    shows='the citadel across the moat: the long laterite wall, sugar palms, a small flame-gabled gate, '
    'three tower tops', risk='low',
)

job(
    'bs-moat-mid', 'u', True,
    MID + 'a row of five big things of a rice village standing apart with wide gaps of flat magenta between '
    'them, every one whole and complete inside the picture: a clump of three tall sugar palms with rough '
    'dark trunks and round crowns of stiff fan leaves; a small farmer\'s wooden house on tall stilts with a '
    'steep thatch roof and an empty veranda; a tall rice straw stack built round a pole; a big old rounded '
    'rain tree with a wide crown; a water buffalo lying down beside a small wooden plough; tall ripe gold '
    'rice and reeds at their feet, ' + LIGHT['moat'] + ', rich colours, ' + GREEN + ', no people, no '
    'ladders, no flags, no text, no pink, no purple, no black areas, nothing touching the top or the sides '
    'of the picture, ' + ROW_END,
    use='middle layer (21:9, magenta)', par='0.25', size='palms 120–160 w tall, house 70, stack 50, '
    'buffalo 22',
    cut='`key 0.3214`, `pieces` into 5, `place` over 760 w with gaps, haze 0.25 toward `#3f7f86`, '
    '`groundhaze` rows 100–180',
    shows='five pieces standing apart: sugar palms, a stilt house, a straw stack, a rain tree, a resting '
    'water buffalo', risk='low',
)

job(
    'bs-moat-near', 'u', True,
    NEAR + 'six separate pieces standing apart on one ground line with clear gaps of flat magenta between '
    'them: a row of three short square stone boundary posts with lotus-bud tops; a raider torch stand, an '
    'iron fire basket on a tripod of three poles, unlit; a small wooden spirit house on a single post with a '
    'tiny tile roof, marigold garlands and two candles; a raider tent of patched tan canvas with roped '
    'crates and clay jars; a low stone guardian lion statue worn smooth and round, sitting on a plinth; a '
    'clump of tall reeds with one young sugar palm; the posts and the lion of ' + STONE + ', ' + SHADE
    + ', weathered wood and canvas, ' + LIGHT['moat'] + ', rich colours, ' + GREEN + ', no flames painted, '
    'no people, no animals, no signs, ' + KEYTAIL + ', ' + ROW_END,
    use='near layer (21:9, magenta)', par='0.45',
    size='on a 900 w strip: posts 26 w tall, torch stand 40, spirit house 34, tent 40, lion 30, reeds 60',
    cut='`purekey`, `key 0.3214`, `pieces`, `place … 900 187 \'#3f7f86\' 0.2 48`',
    shows='six causeway-side pieces: stone posts, a torch tripod, a spirit house, a raider tent, a guardian '
    'lion, reeds and a young palm', risk='medium (rose stone on magenta)',
)

job(
    'bs-moat-front', 'u', True,
    FRONT + 'a clump of ripe rice stalks with heavy gold ears bending to the left, a short square stone post '
    'leaning, three big round lotus leaves on tall stems with one closed bud, tall reeds with seed heads, a '
    'wooden mooring pole with a rope coil, dark teal-brown shapes with a thin bright red-gold rim of first '
    'dawn light from the right on their right edges, simple inner detail, solid shapes with no holes, no '
    'bright emerald green, no people, no flags, no text, no pink, no purple, nothing in the upper two '
    'thirds of the image',
    use='foreground front layer (21:9, magenta)', par='1.3', size='pieces 30–66 w tall, all below row 150',
    cut='`key 0.3214`, `pieces`, gaps of 200 w or more',
    shows='ripe rice, a leaning post, lotus leaves, reeds, a mooring pole; dark with a red-gold rim on the '
    'right', risk='medium',
)

job(
    'bs-moat-water', 'u', False,
    'pixel art side-scrolling game water strip, straight side view at eye level, a close-up cross-section '
    'of a still temple moat at first light that fills the picture from edge to edge: the top quarter is the '
    'calm surface in flat level bands of deep teal and blue-green with long thin horizontal streaks of '
    'red-gold reflected dawn light and a few small ripple rings, lit from the right, below the surface line '
    'clear teal water getting deeper and plainer toward the bottom with a few pale lotus stems, the same '
    'all along so its left end matches its right end and it tiles sideways with a seamless edge, mid-bright '
    'with no black areas, no lotus flowers, no leaves on top, no fish, no boats, no banks, no stones, no '
    'sky, no characters, no pink, no purple, no text',
    use='the moat\'s water in the broken span: the lake\'s surface and swell, as Tonle Sap\'s `lake.png` '
    '(21:9, no key)', par='1.0', size='504 × 64 w, tiles',
    cut='scale 0.3214, crop so the surface line is the first full row, `tile`',
    shows='still teal water in cross-section with red-gold streaks on its surface, plainer below',
    risk='medium (it may come as a top-down pond)',
)

job(
    'bs-moat-boats', 'w', True,
    'pixel art sheet of 4 separate game sprites of small wooden moat boats, straight side view, each '
    'floating level with its hull cut off flat along the waterline at the bottom: a long narrow '
    'flat-bottomed raider pole boat with a flat plank deck from end to end, empty; the same kind of boat '
    'with roped crates and clay jars at its left end and a clear flat deck on the rest; a short square raft '
    'of lashed bamboo with a plank deck and one unlit iron lantern on a post; the bow half of a sunk boat '
    'sticking up at an angle; weathered brown wood and tan rope, ' + LIGHT['moat'] + ', every deck a '
    'straight level line a fighter can stand on, no oars, no sails, no nets, no water painted, ' + KEYTAIL,
    use='boats on the moat: the two decks the hero crosses on (`boats`), the raft the raiders pole in on '
    '(`boatIn`), the wreck as dressing (16:9, magenta)', par='1.0',
    size='pole boats 168 × 40 s and 112 × 40 s, raft 88 × 40 s, wreck 60 × 56 s; drawn one pixel to a '
    'world pixel like `longboat.png`',
    cut='`key 0.25`, `pieces`; decks cut level by hand', shows='an empty pole boat, a loaded one, a bamboo '
    'raft, a sunk bow', risk='medium',
)

group('Gate Wall (3 screens)')

job(
    'bs-wall-far', 'u', True,
    FAR + 'the inside of ' + CITADEL + ' seen from far away over its walls: a long gallery roof line, two '
    'small gate pavilions with pointed gables whose corners curl up like flames, and in the middle three '
    'small sanctuary towers standing close together, each with a stepped roof and a lotus bud top, a few '
    'sugar palms and rounded trees between the buildings, soft shapes with little detail in warm red-gold '
    'haze, lit by low red-gold dawn light from the right with teal-blue left sides, the uneven top line '
    'sits in the upper third of the image, ' + GREEN + ', no fire, no smoke, no flags, no text, no pink, no '
    'purple, no black areas, ' + FAR_END,
    use='far strip, `once` (21:9, magenta)', par='0.12', size='504 × about 120 w, its foot on row 170',
    cut='`purekey`, `key 0.3214`, haze 0.35 toward `#f0a868`',
    shows='the citadel\'s roofs over the wall: a gallery, two flame-gabled gates, the three towers in the '
    'middle, palms between', risk='medium (rose stone on magenta)',
)

job(
    'bs-wall-mid', 'u', True,
    MID + 'a row of four buildings of ' + CITADEL + ' standing apart with wide gaps of flat magenta between '
    'them, every one whole and complete inside the picture: a long low gallery with a stone tile roof and a '
    'row of windows filled with turned stone balusters; a small gate pavilion with a porch and a tall '
    'triangular pediment whose corners curl up like flames; a small square library building with a carved '
    'false door and a flame-cornered pediment on a high moulded plinth; a square tower half hidden in raider '
    'timber scaffolding with a block crane on top; every wall ' + CARVE + ', ' + SHADE + ', the doorways '
    'warm shadowed stone and not black, ' + LIGHT['wall'] + ', no fire, no smoke, nothing touching the top '
    'or the sides of the picture, ' + KEYTAIL + ', ' + ROW_END,
    use='middle layer of the Gate Wall and, hazed gold, of the Library Terraces (21:9, magenta)',
    par='0.25', size='buildings 80–140 w tall',
    cut='`purekey`, `key 0.3214`, `pieces`, `place` over 760 w, haze 0.25 toward `#f0a868` (Terraces: '
    '`#f6d79a`)',
    shows='four buildings standing apart: a gallery with baluster windows, a flame-gabled gate, a library, '
    'a tower in raider scaffolding', risk='medium (rose stone on magenta; figures in a pediment)',
)

job(
    'bs-wall-near', 'u', True,
    NEAR + 'six separate pieces standing apart on one ground line with clear gaps of flat magenta between '
    'them: a row of three square stone posts with lotus-bud tops; a kneeling stone guardian statue with a '
    'simple round lion-like head worn smooth, on a moulded plinth; a white frangipani tree in flower with a '
    'twisted grey trunk; a raider torch stand, an iron fire basket on a tripod of three poles, unlit; a '
    'patched tan raider tent with a rack of spears beside it; a neat stack of three carved stone lintel '
    'blocks on timber skids roped for hauling; the stone ' + STONE + ', ' + SHADE + ', the carving leaf '
    'scrolls only, ' + LIGHT['wall'] + ', rich colours, ' + GREEN + ', no flames painted, no animals, no '
    'signs, no faces, ' + KEYTAIL + ', ' + ROW_END,
    use='near layer (21:9, magenta)', par='0.45',
    size='on a 900 w strip: posts 26 w tall, guardian 38, frangipani 80, torch stand 40, tent 40, lintel '
    'stack 30',
    cut='`purekey`, `key 0.3214`, `pieces`, `place`; check the white flowers for a pink fringe',
    shows='six pieces: stone posts, a kneeling guardian, a white frangipani, a torch tripod, a raider tent, '
    'lintels roped for hauling (the looting, told early)', risk='medium',
)

job(
    'bs-stone-front', 'u', True,
    FRONT + 'a broken round carved stone colonette standing as a stump, a fallen stone block carved with '
    'lotus petals, a tuft of dry gold grass, a square stone post leaning, a stone lotus-bud finial lying on '
    'its side, dark brick-brown and deep teal shapes with a thin bright gold rim of low dawn sunlight from '
    'the right on their right edges, simple inner detail, solid shapes with no holes, no bright emerald '
    'green, no people, no faces, no flags, no text, no pink, no purple, nothing in the upper two thirds of '
    'the image',
    use='foreground front layer of the Gate Wall, the Library Terraces and the court (21:9, magenta)',
    par='1.3 (court 1.15)', size='pieces 30–66 w tall, all below row 150',
    cut='`key 0.3214`, `pieces`, gaps of 200 w or more',
    shows='a colonette stump, a lotus block, grass, a leaning post, a fallen finial; dark with a gold rim',
    risk='medium',
)

job(
    'bs-gate-pillars-front', 'u', True,
    'pixel art side-scrolling game foreground layer, straight side view, 4 separate tall square stone gate '
    'pillars standing far apart with very wide gaps of flat magenta between them, each running from the top '
    'edge of the picture to the bottom edge: one whole with a moulded base, a moulded capital and one '
    'carved band of leaf scrolls; one chipped with a long crack; one with an iron torch bracket, unlit; one '
    'broken off at two thirds of its height; dark brick-brown and deep teal shapes with a thin bright '
    'red-gold rim of low dawn light from the right on their right edges, simple inner detail, solid shapes '
    'with no holes, no figures, no faces, no flames, no flags, no text, no pink, no purple',
    use='front layer at every gate passage: pillars that pass in front of the hero as he walks through '
    '(21:9, magenta)', par='1.2', size='pillars 14–20 w wide, 216 tall',
    cut='`key 0.3214`, `pieces`; two a gate, 120 w or more apart',
    shows='four dark pillars with a red-gold rim: whole, cracked, with a torch bracket, broken off',
    risk='low',
)

group('Burning Galleries (3 screens)')

job(
    'bs-burn-far', 'u', True,
    FAR + 'the inner wall of a burning temple yard seen from inside: a long high enclosure wall of '
    + LATERITE + ' with a coping of ' + STONE + ', its top line uneven where blocks have fallen, and behind '
    'it the stepped tops of three small sanctuary towers and one flame-cornered gate roof, soot-brown '
    'shapes that are clearly brown and not black, lit hot orange from below and from the lower right with deep teal-brown left sides, soft shapes '
    'with little detail in amber-brown haze, the top line sits in the upper third of the image, no flames '
    'painted, no smoke painted, no trees, no flags, no text, no pink, no purple, no black areas, ' + FAR_END,
    use='far strip, `once` (21:9, magenta)', par='0.12', size='504 × about 130 w, its foot on row 170',
    cut='`purekey`, `key 0.3214`, haze 0.3 toward `#c9713a`',
    shows='the inner wall and, over it, the three tower tops and a gate roof, soot-dark and lit from below',
    risk='medium',
)

job(
    'bs-burn-mid', 'u', True,
    MID + 'a row of four ruins of ' + CITADEL + ' standing apart with wide gaps of flat magenta between '
    'them, every one whole and complete inside the picture: a length of ruined gallery, a row of six square '
    'pillars on a plinth still carrying part of its corbelled stone roof; a collapsed gallery end with '
    'pillars leaning and roof stones in a heap; a wall with three windows of turned stone balusters and a '
    'fallen top; a tall raider block crane of timber with a jib arm, a pulley and one carved stone block '
    'hanging on a chain; the stone soot-streaked, ' + SHADE + ', ' + LIGHT['burn'] + ', no flames painted, '
    'no smoke painted, no figures, no faces, nothing touching the top or the sides of the picture, '
    + KEYTAIL + ', ' + ROW_END,
    use='middle layer (21:9, magenta)', par='0.25', size='ruins 70–120 w tall, the crane 130',
    cut='`purekey`, `key 0.3214`, `pieces`, `place` over 760 w, haze 0.2 toward `#c9713a`',
    shows='four ruins standing apart: a roofed gallery run, a collapsed gallery end, a baluster-window '
    'wall, the raiders\' block crane with a carving on its chain', risk='medium',
)

job(
    'bs-burn-near', 'u', True,
    NEAR + 'six separate pieces of a raiders\' looting yard standing apart on one ground line with clear '
    'gaps of flat magenta between them: an awning of patched tan canvas on four poles over stacked crates; a '
    'stack of plank crates with a carved stone lotus block showing between the planks of one; a row of '
    'three square stone pillars with a stone lintel across their tops; a heap of charred roof timbers and '
    'fallen stone with small dull red embers and no flames; an iron fire basket on a tripod of three poles, '
    'unlit; a hand cart with two big wheels carrying a carved stone gable block under ropes; the stone '
    + STONE + ' streaked with soot, ' + SHADE + ', ' + LIGHT['burn'] + ', no flames painted, no smoke '
    'painted, no animals, no signs, no faces, ' + KEYTAIL + ', ' + ROW_END,
    use='near layer (21:9, magenta)', par='0.45',
    size='on a 900 w strip: awning 44 w tall, crates 34, pillars 60, charred heap 26, fire basket 40, hand '
    'cart 32',
    cut='`purekey`, `key 0.3214`, `pieces`, `place`; `bs-fx-flame-big` and `bs-fx-embers` go on the heap',
    shows='six pieces of the looting yard: an awning, crated carvings, a pillar row, a charred heap, a fire '
    'basket, a hand cart with a gable block', risk='medium',
)

job(
    'bs-burn-front', 'u', True,
    FRONT + 'a charred timber roof beam lying at an angle, a broken square stone pillar stump, a heap of '
    'rubble blocks, a toppled iron fire basket, a burnt cart wheel, dark soot-brown and deep teal shapes '
    'with a thin hot orange rim of firelight from the lower right on their right and lower edges, simple '
    'inner detail, solid shapes with no holes, no flames, no smoke, no people, no flags, no text, no pink, '
    'no purple, nothing in the upper two thirds of the image',
    use='foreground front layer (21:9, magenta)', par='1.3', size='pieces 30–66 w tall, all below row 150',
    cut='`key 0.3214`, `pieces`, gaps of 200 w or more',
    shows='a charred beam, a pillar stump, rubble, a toppled fire basket, a burnt wheel; dark with an '
    'orange rim', risk='medium',
)

job(
    'bs-burn-smoke', 'u', True,
    'pixel art side-scrolling game background layer, straight side view, 3 separate tall columns of smoke '
    'standing far apart with wide gaps of flat magenta between them, each rising from the bottom edge and '
    'leaning a little to the left as it climbs, thick rolling billows with hard pixel edges in umber-brown, '
    'warm grey-brown and burnt orange, lit hot orange from below at the foot and from the lower right, the '
    'left sides deep teal-brown, each column a different width and height and the tallest reaching near the '
    'top of the picture, solid shapes with no holes and no soft fading edges, no flames, no sparks, no '
    'buildings, no pale grey, no white, no text, no pink, no purple, no black areas',
    use='smoke columns behind the walls from the Gate Wall on, drifting left and slowly scrolled upward '
    '(21:9, magenta)', par='0.1–0.2', size='columns 40–90 w wide, 120–200 w tall',
    cut='`purekey`, `key 0.3214`, `pieces`; each column\'s top faded out in code',
    shows='three smoke columns in umber and burnt orange, lit from below, leaning left',
    risk='high (soft smoke on magenta keys badly: the pieces must stay hard-edged)',
)

group('Library Terraces (2 screens)')

job(
    'bs-terrace-near', 'u', True,
    NEAR + 'six separate pieces of a temple terrace standing apart on one ground line with clear gaps of '
    'flat magenta between them: a kneeling stone guardian statue with a simple round lion-like head worn '
    'smooth, on a moulded plinth; a second kneeling stone guardian statue with a simple round monkey-like '
    'head worn smooth, on a moulded plinth; a white frangipani tree in flower with a twisted grey trunk; a '
    'stone lantern post with a lotus-bud top; a low stone offering table with a brass tray of marigolds and '
    'bananas and one stick of incense; a big stone urn carved with lotus petals holding a small lotus plant '
    'with round leaves; the stone ' + STONE + ', ' + SHADE + ', ' + LIGHT['terrace'] + ', rich colours, '
    + GREEN + ', no fine faces, no smoke, no animals, no signs, ' + KEYTAIL + ', ' + ROW_END,
    use='near layer; the guardians also stand at the steps on the play plane, never broken (21:9, magenta)',
    par='0.45 and 1.0', size='on a 700 w strip: guardians 38 w tall, frangipani 80, lantern 34, table 24, '
    'urn 30',
    cut='`purekey`, `key 0.3214`, `pieces`, `place`; check the white flowers for a pink fringe',
    shows='two kneeling guardians, a white frangipani, a stone lantern, an offering table, a lotus urn',
    risk='medium (a statue may grow a detailed face)',
)

job(
    'bs-library', 'w', True,
    SET + 'one small library building of an ancient Khmer temple seen from its end, whole and complete: a '
    'high moulded plinth with a stair of five steps in the middle, a square hall with a carved stone false '
    'door between two round colonettes, above it a tall triple pediment, three triangular gables one '
    'behind the other and each a little smaller, every gable with corners that curl up like flames and a '
    'face filled with deep leaf scroll carving, a stepped stone roof with a lotus bud finial, the walls '
    'covered with fine carved bands of leaf scrolls and lotus petals, all of it ' + STONE + ', ' + SHADE
    + ', the door a closed carved stone false door and not an opening, ' + LIGHT['terrace'] + ', ' + SET_END,
    use='the landmark of the Library Terraces, `once`, behind the second fight; its plinth edge is a ledge '
    'the fire-pot throwers stand on (16:9, magenta)', par='0.45 or 1.0',
    size='about 300 × 240 s (150 × 120 w), plinth 24 w tall',
    cut='`purekey`, `key 0.32`; look at every gable for a figure',
    shows='the library from its end: high plinth and stair, false door, the triple flame-cornered '
    'pediment, a stepped roof', risk='high (the mission\'s finest carving; rose stone on magenta)',
    twin='the finest carving of the mission in the stone colour the key may cut',
)

group('Sanctuary Court (boss)')

job(
    'bs-court-sanctuary', 'u', True,
    'pixel art side-scrolling game background layer, straight side view, the heart of an ancient Khmer '
    'temple citadel seen from the side, whole and complete inside the picture: one long low moulded stone '
    'platform with a short stair at its left end, on it three small sanctuary towers standing close '
    'together in a row with clear gaps of sky between them, the middle one the tallest, each a square '
    'shrine with a carved stone false door between colonettes, a triple pediment with flame-shaped corners, '
    'and a stepped roof of four tiers ending in a lotus bud finial, six small kneeling stone guardian '
    'statues with simple round heads along the front edge of the platform, every wall covered in fine deep '
    'carving of leaf scrolls and lotus petals, all of it ' + STONE + ', ' + SHADE + ', ' + LIGHT['court']
    + ', the doors closed carved stone and not black, the platform\'s top line straight and level, wide '
    'flat magenta sky above and between the towers and at both sides, the lowest part plain and paler, cut '
    'off flat along the bottom edge, no figures in the carvings, no fine faces, no fire, no smoke, '
    + KEYTAIL,
    use='the arena\'s near layer, `once`: the three towers behind the fight, the risen sun of '
    '`bs-sky-court` between the middle and the right one (21:9, magenta)', par='0.3',
    size='504 × about 150 w, its foot on row 178',
    cut='`purekey`, `key 0.3214`, haze 0.12 toward `#f4b860` from row 120 down',
    shows='the three sanctuary towers in a row on their platform, six small guardians along its edge, sky '
    'between the towers', risk='high (it is the finale\'s arena; rose stone on magenta)',
    twin='the finale\'s backdrop, a wide piece that must stay whole and keep its stone colour',
)

job(
    'bs-court-props', 'w', True,
    'pixel art sheet of separate game prop sprites of a raider king\'s camp in a temple court, straight '
    'side view, two rows, each standing on its own flat foot line: a big raider war drum on a timber stand; '
    'a rack of spears and long-handled curved axes; an iron fire basket on a tripod of three poles, unlit; '
    'a heap of looted bronze bowls and lamps with one carved stone block; a heavy empty wooden chair on a '
    'low plank dais with a tiger-striped hide over its back; a crate of round clay fire pots packed in '
    'straw; a bundle of long ballista bolts tied with rope; a bronze gong hanging in a timber frame; '
    + LIGHT['court'] + ', no flames painted, no glow, ' + KEYTAIL,
    use='arena dressing; the drum and the gong sound in the fight (16:9, magenta)',
    par='0.45, small ones on the court at 1.0', size='pieces 16–50 w tall', cut='`key 0.15`, `pieces`',
    shows='war drum, weapon rack, fire basket, loot heap, the king\'s chair, fire pots, ballista bolts, a '
    'gong', risk='low',
)

group('Set pieces')

job(
    'bs-gate-east', 'w', True,
    SET + 'one outer gate pavilion of an ancient Khmer temple citadel seen from its long side, whole and '
    'complete: a raised platform of ' + LATERITE + ' blocks with a moulded base, in the middle a porch with '
    'a wide open doorway framed by round colonettes under a lintel carved with leaf scrolls, above it one '
    'tall triangular pediment whose corners curl up like flames, to the left and to the right a short wall '
    'wing of laterite with a stone coping and one window of turned stone balusters each, a stair of four '
    'steps in front of the doorway, the porch, the door frame and the pediment of ' + STONE + ', ' + SHADE
    + ', the inside of the doorway warm shadowed stone and not black, ' + LIGHT['moat'] + ', ' + SET_END,
    use='the outer gate at the causeway\'s end, `once`, behind the last fight of the Moat Causeway (16:9, '
    'magenta)', par='0.45 or 1.0', size='about 360 × 200 s (180 × 100 w)',
    cut='`purekey`, `key 0.27`', shows='the outer gate: laterite platform and wings, a rose-red porch, one '
    'flame-cornered pediment', risk='medium',
)

job(
    'bs-gate-great', 'w', True,
    SET + 'one great inner gate pavilion of an ancient Khmer temple citadel seen from its long side, whole '
    'and complete: a high moulded platform, in the middle a tall porch with a wide open doorway framed by '
    'round carved colonettes under a deep lintel of leaf scrolls, above it a towering triple pediment, '
    'three triangular gables stacked one behind the other and each a little smaller, their corners curling '
    'up like flames and their faces filled with deep leaf scroll carving, a pointed finial on top, to the '
    'left and to the right a lower wing with a stone tile roof, two windows of turned stone balusters and a '
    'smaller flame-cornered gable at its end, a stair of five steps in front of the doorway with a square '
    'lotus-bud post at each side, every surface ' + STONE + ', ' + SHADE + ', the inside of the doorway '
    'warm shadowed stone and not black, ' + LIGHT['wall'] + ', ' + SET_END,
    use='the great gate, `once`: the landmark of the Gate Wall, behind its sunk court (16:9, magenta)',
    par='0.45 or 1.0', size='about 400 × 240 s (200 × 120 w)',
    cut='`purekey`, `key 0.3`; look at every gable for a figure',
    shows='the stage\'s signature building: porch and doorway under a towering triple pediment with flame '
    'corners, two wings with baluster windows', risk='high (the gable is the picture; rose stone on magenta)',
    twin='the flame-cornered triple pediment is the picture people know the temple by',
)

job(
    'bs-endwall', 'w', True,
    'pixel art sheet of 2 separate game props, straight front view, the same tall raider timber gate built '
    'across an ancient stone gateway in two states from left to right, both the same width and height: '
    'closed and whole, two heavy doors of upright planks with iron bands and two big iron rings, set '
    'between two square gate pillars of ' + STONE + ' with a stone lintel carved with leaf scrolls across '
    'the top, an iron fire basket on each pillar top, unlit, rice sacks and a clay jar at its foot; smashed '
    'open, the same stone pillars, lintel and fire baskets still standing but both doors broken off and '
    'lying in splintered planks on the ground, the opening between the pillars flat magenta; solid shapes '
    'with no nets, weathered grey-brown timber and rusty iron, ' + SHADE + ', ' + LIGHT['all'] + ', no '
    'flames painted, no figures, no faces, ' + KEYTAIL,
    use='the gate that closes the last fight of the Moat Causeway and the Gate Wall\'s court, and its '
    'broken twin (16:9, magenta)', par='1.0', size='each about 164 × 190 s, as `warden-gate.png` is 196 × 204',
    cut='`purekey`, `key 0.3`, `pieces`; pad the narrower state to the wider',
    shows='a raider plank gate between two rose-red stone pillars under a lintel; then the same with the '
    'doors smashed off', risk='high (two states must match)',
)

job(
    'bs-posts-run', 'u', True,
    'pixel art game background strip, straight side view at eye level, one long row of stone boundary posts '
    'that runs perfectly level across the full width from the left edge to the right edge of the picture, '
    'as a band across the middle of the picture with flat magenta above it, below it and between the posts: '
    'about twelve short square posts of ' + STONE + ' standing evenly spaced on one low continuous kerb of '
    + LATERITE + ', each post the same height with a moulded neck and a lotus-bud top, two of them chipped '
    'and one leaning a little, small tufts of dry gold grass at their feet, the same all along so its left '
    'end matches its right end and it tiles sideways with a seamless edge, ' + SHADE + ', ' + LIGHT['all']
    + ', flat magenta shows between every two posts down to the kerb, no rail, no rope, no chain, no '
    'figures, no faces, ' + KEYTAIL,
    use='the processional posts along the causeway and the Gate Wall\'s paved way, a tile: one run behind '
    'the fighters, one low run in front of their feet (21:9, magenta)', par='1.0',
    size='504 × about 26 w (posts 22 w tall, 28 w apart)',
    cut='`purekey`, `key 0.3214`, crop the band, `tile`; the front run is drawn after the fighters, '
    'darkened 0.25', shows='a level row of lotus-bud posts on a laterite kerb, the same all along',
    risk='high (it must tile; rose stone on magenta)',
)

job(
    'bs-lift-head', 'w', True,
    SET + 'the top of a raider block hoist where it reaches the edge of an ancient temple terrace: the tops '
    'of four heavy timber posts rising from the bottom edge of the picture, joined by a thick head beam '
    'that carries two big iron pulley wheels with heavy chains hanging straight down between the posts, '
    'beside it on the terrace a great wooden treadwheel as tall as two men in a timber frame, empty, with a '
    'chain drum on its axle, a plank gangway leading to the right onto the flat paving edge of the terrace, '
    'on the terrace edge a moulded cornice of ' + STONE + ' and one square stone post with a lotus-bud top, '
    'a coil of chain and a water jar on the paving, weathered grey-brown timber and rusty iron, ' + SHADE
    + ', ' + LIGHT['terrace'] + ', the gaps between the timbers flat magenta, solid shapes with no nets, '
    'nothing touching the top or the sides of the picture, no cloth, no fire, ' + KEYTAIL,
    use='the top of the hoist ride, `once`: where the ride ends and the Library Terraces begin (16:9, '
    'magenta)', par='1.0', size='about 300 × 180 s (150 × 90 w)',
    cut='`purekey`, `key 0.22`; the gangway\'s top line is the terrace\'s ground row; the treadwheel of '
    '`bs-lift-gears` turns over this one',
    shows='the hoist\'s head: post tops, the pulley beam, a great empty treadwheel, a gangway onto the '
    'terrace edge', risk='medium',
)
