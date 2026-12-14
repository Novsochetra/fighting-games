# words every Banteay Chhmar prompt shares, so the light, the colours and the bans are said the same
# way in all of them (make_batch.py joins these parts into batch1.json and the tables of prompts.md)
R21 = '21:9 (Ultrawide)'
R16 = '16:9 (Widescreen)'
R1 = '1:1 (Square)'
R9 = '9:16 (Portrait Widescreen)'

# one sun, always in the upper left, eaten a little more in every zone
L_BARAY = 'clear bright warm-gold morning sunlight from the upper left with crisp cool blue-teal shadows on the right sides and undersides'
L_CAUSE = 'thin pale silver-gold morning sunlight from the upper left, a little weak, with cool slate-blue shadows on the right sides and undersides'
L_GALLERY = 'thin cool pewter-silver sunlight from the upper left, weak and sharp, with hard-edged slate-teal shadows on the right sides and undersides'
L_YARD = 'weak cool steel-grey half-sunlight from the upper left with long sharp deep slate-blue shadows on the right sides and undersides, mid-bright and not dark'
L_HEAP = 'dim cool blue-pewter eclipse light from the upper left with a thin pale bronze rim on the left edges and deep slate-teal shadows on the right sides and undersides, mid-bright and not dark'
# the boss arena is painted in the sun that comes back; code lays the bronze half-light over it
L_SANCT = 'clear full warm white-gold sunlight from the upper left with clean cool teal shadows on the right sides and undersides'
L_BRONZE = 'low bronze-amber eclipse half-light from the upper left with a thin pale gold rim on the left edges and deep umber-teal shadows on the right sides and undersides, mid-bright and not dark'
L_ALL = 'soft clear warm white-gold daylight from the upper left with cool teal shadows on the right sides and undersides'

GREEN = 'olive, dusty sage and deep green leaves, dry gold grass and no bright emerald green'
SHADE = 'the shade deep slate-teal and not black'
BANS = (
    'no ladders, no flags, no signs, no symbols, no text, no letters, no numbers, no mist, no dust clouds, '
    'no glow, no light rays, no pink, no purple, no black areas, clear readable details, dark outlines'
)
KEYED_END = f'{SHADE}, no people, {BANS}'
KEYED_FIGURES_END = f'{SHADE}, {BANS}'
PLATE_END = (
    'no mist, no fog, no light rays, no sun disc, no characters, no birds, no flags, no signs, '
    'no pink, no purple, no black areas, no text'
)
TS = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, '
    'flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
BLACK = 'on a flat solid pure black #000000 background, evenly spaced, not touching'
BODY = (
    'no dust, no mist, no water, no splash, no glow, no light rays, no symbols, no letters, no text, '
    'nothing touching the edges of the picture, no pink, no purple, no black areas, no ground, no shadow'
)
# plain temple stone: the kits carry no figures, so nothing a fighter stands on has a face
PLAIN = 'carved only with plain lotus petals and leaf scrolls, no human figures, no faces'
CARVED = (
    'carved in shallow low relief as one flat plane of weathered grey-buff sandstone, the figures small and simple '
    'with worn smooth faces, old carving and not living people, whole and undamaged with no broken faces and no '
    'missing heads'
)
STONE = (
    'a foot soldier of an old Khmer army carved from grey-buff sandstone and come alive, every part of him and of '
    'what he carries one weathered stone with chisel marks, pale grey-green lichen blooms and one hairline crack, '
    'bare-chested with two crossed chest bands, a short tucked waist cloth, his hair pulled back in a small knot, '
    'a calm worn face with blank smooth stone eyes'
)
# water that is keyed must be one solid colour, and nothing that stands in it paints its own
WATERLINE = 'cut off flat on one level water line at the bottom with no water painted'

ZONES = {
    'bed': {
        'light': L_BARAY,
        'mat': 'pale grey-buff sun-baked lake clay split into big flat plates by deep cracks, with dry straw-gold grass roots and a few white snail shells in the cracks',
        'lip': 'the dry cracked bed of a great reservoir, a crust of pale clay plates whose curled edges hang a few pixels over the front, with tufts of dry gold grass, dead brown lotus stalks, small pebbles and a few white snail shells on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'dry clay teeth and broken crust plates of different lengths, hanging pale grass roots, dead lotus roots and a few loose clods',
    },
    'bank': {
        'light': L_BARAY,
        'mat': 'rust-red pitted laterite blocks in level stepped courses with packed red-brown earth in the joints, dry gold grass roots and patches of pale grey-green lichen',
        'lip': 'a packed red earth cart road edge with two shallow wheel ruts and a low lip of dry gold grass that hangs a few pixels over the front, with small pebbles, wisps of rice straw, a few fallen sugar-palm leaves and ox prints on it',
        'grid': 'every laterite block the same size, square blocks on one regular pixel grid',
        'hang': 'laterite teeth and broken block ends of different lengths, hanging dry grass roots, trailing creeper stems, a clay swallow nest and a few loose pebbles',
    },
    'cause': {
        'light': L_CAUSE,
        'mat': 'big weathered grey-buff sandstone causeway blocks with fine dark joints, pale grey-green and rust-orange lichen and one dark green water-stain line along the lowest course',
        'lip': 'a worn sandstone causeway paving edge with a rounded moulded kerb lip that hangs a few pixels over the front, with dry grass in the joints, pale lichen rings, a few fallen leaves and small stone chips on it',
        'grid': 'every stone block the same size, square blocks on one regular pixel grid',
        'hang': 'the stepped stones of a corbel arch, broken sandstone teeth of different lengths, hanging strands of dry water weed, thin pale roots and a small mud-wasp nest',
    },
    'flat': {
        'light': L_CAUSE,
        'mat': 'layered dark olive-brown moat mud and pale grey silt with half-buried sandstone blocks, thin pale roots and small shells',
        'lip': 'a moat-side mud flat edge of smooth olive-brown mud with a wet sheen and a low lip that hangs a few pixels over the front, with round lotus leaves lying flat, cream-white lotus buds, short green reed shoots, bird tracks and small snail shells on it',
        'grid': 'built from equal square units on one regular pixel grid so pieces fit together',
        'hang': 'mud teeth of different lengths, hanging lotus roots and thin pale root threads',
    },
    'gallery': {
        'light': L_GALLERY,
        'mat': 'the moulded sandstone plinth of a temple gallery, level courses of grey-buff blocks with one band of plain carved lotus petals and one plain rounded moulding, pale grey-green lichen and rust-orange stains',
        'lip': 'a temple gallery floor edge of big worn sandstone paving slabs with a rounded moulded lip that hangs a few pixels over the front, with pale stone dust, small chips of fresh-cut stone, a few dry leaves and tufts of dry grass in the joints on it',
        'grid': 'every stone block and every moulding the same size on one regular pixel grid',
        'hang': 'broken sandstone teeth of different lengths, thin pale roots, a hanging creeper and a few loose stones',
    },
    'yard': {
        'light': L_YARD,
        'mat': 'big dressed grey-buff sandstone blocks sorted in a level row on thick timber sleepers, every block square and clean with one small plain white paint dot on its face and a blank cloth tag tied to it, pale sand packed between the sleepers',
        'lip': 'the flat tops of sorted dressed sandstone blocks laid edge to edge, their front edge hanging a few pixels over, with pale stone dust, a few wood shavings, a short loop of hemp rope and small stone chips on them',
        'grid': 'every stone block the same size, square blocks on one regular pixel grid',
        'hang': 'the square ends of timber sleepers, hanging loops of hemp rope, blank cloth tags on strings and a few loose stone chips',
    },
    'heap': {
        'light': L_HEAP,
        'mat': 'tumbled grey-buff sandstone temple blocks lying at small angles and bound together by thick pale grey fig roots, with dark moss, pale lichen, dry leaves and packed earth in the gaps',
        'lip': 'a walked path over fallen temple blocks, their worn flat tops set level with a root-bound lip that hangs a few pixels over the front, with dry leaves, moss cushions, small ferns and one creeping fig root on it',
        'grid': 'the blocks close to equal square units on one regular pixel grid so pieces fit together',
        'hang': 'block corners and broken stone teeth of different lengths, thick hanging fig roots, thin root threads, beards of moss, a hanging creeper and a few loose stones',
    },
    'sanct': {
        'light': L_SANCT,
        'mat': 'pale honey-grey sandstone terrace blocks in level courses with one carved band of plain lotus petals, thin grey-green lichen and small ferns in the joints',
        'lip': 'a temple terrace paving edge of big pale sandstone slabs with a rounded lotus-petal moulded lip that hangs a few pixels over the front, with a few dry leaves, small tufts of grass in the joints and scattered cream-white flower petals on it',
        'grid': 'every stone block and every moulding the same size on one regular pixel grid',
        'hang': 'broken sandstone teeth of different lengths, thin pale roots, small ferns and a hanging creeper',
    },
}


def job(name, ratio, magenta, text, use, parallax, size, cut, show, risk, twin=''):
    return {
        'name': name, 'ratio': ratio, 'magenta': magenta, 'text': text, 'use': use,
        'parallax': parallax, 'size': size, 'cut': cut, 'show': show, 'risk': risk, 'twin': twin,
    }


def tile_top(zone, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, one long top-edge terrain strip that runs perfectly level across the full width from the left edge '
        f'to the right edge of the picture, as a band across the middle of the picture with flat magenta above it '
        f'and below it: the walkable top line is one straight level line, on it {words["lip"]}, and under the lip two '
        f'courses of {words["mat"]}, {words["grid"]}, the band is cut off straight and flat along its bottom so more tiles '
        f'can go under it, the same all along so its left end matches its right end and it tiles sideways with a '
        f'seamless edge, lit by {words["light"]}, {extra}nothing standing on it, no plants taller than the grass, '
        f'no water painted under it, {GREEN}, {KEYED_END}'
    )


def tile_caps(zone, edge):
    words = ZONES[zone]

    return (
        f'{TS}, 2 separate end cap pieces of a raised terrain mass standing apart with a wide gap of flat magenta '
        f'between them: on the left a left end cap whose outer side is its left side, on the right a right end cap '
        f'whose outer side is its right side, each three blocks wide and four blocks tall with a straight level '
        f'walkable top line and on it {words["lip"]}, each made of {words["mat"]}, {words["grid"]}, the outer side of each is '
        f'{edge}, the inner side and the bottom of each are cut off perfectly straight and flat so it joins the next '
        f'tile, the left cap\'s outer face is bright and the right cap\'s outer face is in deep slate-teal shade, lit by '
        f'{words["light"]}, flat magenta open air beyond each outer side, no water painted under it, {GREEN}, {KEYED_END}'
    )


def tile_under(zone, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, one long underside strip of an overhanging terrain mass that runs level across the full width from '
        f'the left edge to the right edge of the picture, as a band across the upper half of the picture with flat '
        f'magenta below it: its top is cut off perfectly straight and flat so it joins the next tile because it '
        f'hangs under other tiles, one course of {words["mat"]}, {words["grid"]}, and below that a ragged broken underside '
        f'hanging down: {words["hang"]}, {extra}the same all along so its left end matches its right end and it tiles '
        f'sideways with a seamless edge, lit by {words["light"]}, the light catching the left side of every hanging '
        f'tooth, the underside itself in deep slate-teal shade, no falling water, {GREEN}, {KEYED_END}'
    )


def tile_ledges(zone, what, under):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate floating platform pieces standing apart with wide gaps of flat magenta, not touching: '
        f'one block wide, two blocks wide and three blocks wide, each {what}, with a straight level walkable top '
        f'line, and {under}, {words["grid"]}, lit by {words["light"]}, flat magenta all around each piece, {GREEN}, {KEYED_END}'
    )


def tile_face(zone, left, right, pier):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate tall narrow vertical strips side by side with wide gaps of flat magenta between them, all '
        f'the same height and each as tall as the picture allows without touching its edges: {left}; {right}; {pier}; '
        f'each made of {words["mat"]}, {words["grid"]}, each strip the same from top to bottom so it tiles up and down with a '
        f'seamless edge and is cut off flat at its top and at its bottom, lit by {words["light"]}, {KEYED_END}'
    )


def tile_steps(zone, pieces, extra=''):
    words = ZONES[zone]

    return (
        f'{TS}, 3 separate step pieces standing apart on one foot line with gaps of flat magenta, each rising from '
        f'left to right: {pieces}, each with a straight level walkable top and on it {words["lip"]}, made of '
        f'{words["mat"]}, {words["grid"]}, solid underneath down to one flat foot line, the two sides and the bottom of each '
        f'piece cut off perfectly straight and flat so it joins the next tile, lit by {words["light"]}, the risers look '
        f'left and are bright, {extra}{GREEN}, {KEYED_END}'
    )


def fill(what, light, bans):
    return (
        f'pixel art seamless tileset texture for a side-scrolling platform game, {what}, equal square units, eight '
        f'across and eight rows, {light} on the top left edge of every block and cool slate-teal on the lower right '
        f'edges, mid-bright all over with no dark areas, flat and even all over so it tiles up and down and sideways '
        f'with seamless edges, {bans}, no figures, no faces, no sky, no water, no characters, no mist, no pink, '
        f'no purple, no black, no text'
    )


def dress(what, pieces, light, extra=''):
    return (
        f'pixel art sheet of separate small set dressing sprites that sit on the terrain tiles of {what}, straight '
        f'side view, two rows, each on its own flat foot line, each small and whole: {pieces}; lit by {light}, '
        f'{extra}{GREEN}, {KEYED_END}'
    )


def far(what, light, extra=''):
    return (
        f'pixel art side-scrolling game far background layer, straight side view, {what}, flat soft shapes with '
        f'little detail, the uneven top line sits in the upper third of the image, {light}, {extra}no bright emerald '
        f'green, no pink, no purple, no flags, no mist, no haze bands, no sun disc, no text, flat solid magenta sky '
        f'above the skyline, cut off flat along the bottom edge'
    )


def row(layer, count, where, pieces, look, light, extra=''):
    return (
        f'pixel art side-scrolling game {layer} background layer, straight side view, {count} {where} standing apart '
        f'with wide gaps of flat magenta between them, every one whole and complete inside the picture: {pieces}, '
        f'{look} lit by {light}, rich colours, {extra}{GREEN}, no pink, no purple, no black areas, no people, no flags, '
        f'no signs, no letters, no numbers, no mist, no glow, no light rays, no text, nothing touching the top or the '
        f'sides of the picture, flat solid magenta background, the feet cut off flat on one line at the bottom'
    )


def front(pieces, tone, rim, light):
    return (
        f'pixel art side-scrolling game foreground layer, straight side view from ground level, big shapes very close '
        f'to the camera rising from the bottom edge with very wide gaps of flat magenta between them: {pieces}, {tone} '
        f'shapes with a thin {rim} rim of light on their left edges, {light}, simple inner detail, solid shapes '
        f'with no holes, no faces, no bright emerald green, no pink, no purple, no black areas, no text, no mist, '
        f'nothing in the upper two thirds of the image'
    )


# a long carved wall that stands right behind the fighters: three registers, so a figure in the lowest is a
# fighter's own height and one of them can step out of it
def wall(scene, light):
    return (
        f'pixel art side-scrolling game background wall, straight front view, flat with no perspective, the picture '
        f'filled from edge to edge with one long carved sandstone temple wall of the late 12th century: three level '
        f'registers of carving one above another, separated by plain raised bands, {scene}, {CARVED}, the fine dark '
        f'joints of the wall\'s big blocks running through the carving on a regular grid, paler worn high points, '
        f'blooms of pale grey-green and rust-orange lichen, lit by {light} that rakes across the wall so every '
        f'figure throws a thin sharp shade to its right, mid-bright all over, the figures of the lowest register '
        f'stand on its base band and are the tallest, the left end matches the right end so the wall tiles sideways, '
        f'no paint, no gold, no sky, no ground, no plants in front, no scaffold, no mist, no light rays, no flags, '
        f'no banners, no signs, no letters, no pink, no purple, no black areas, no text'
    )
