"""Build the Tonle Sap pieces round 5 paints outside the lake sprites.

    python3 tools/tonle_sap_round5_pieces.py [<concepts>]

reads the keyed game-size cut-outs in concepts/stages/tonle-sap/game-size/r5/ and writes the
night village gate that closes the stage, whole and smashed, and the Bayon's broken gate the stage
is entered by, at night (assets/sprites/props/), and two front layers of the stage's scenes
(assets/backdrops/tonle-sap/): the lake's near swell, see-through over the hulls' waterline, and
the still water of Croc's Pool. Each is folded and tinted like the lake sprites, by
`tonle_sap_sprites.py`'s own steps.
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from painting_layers import column_cost  # noqa: E402
from tonle_sap_sprites import CONCEPTS, fold, night, save, scaled, without_specks  # noqa: E402

GAME = Path(__file__).resolve().parent.parent / 'apps/web/games/steel-and-dust/assets'
PROPS = GAME / 'sprites/props'
BACKDROPS = GAME / 'backdrops/tonle-sap'
# the first row of the chop painting's crests, at the scale tonle_sap_round5.py cut it
CHOP_TOP = 124
POOL_WATER_TOP = 127
# the pool's scene runs 918 columns, from halfway along the boardwalk in to past the road's end: one
# strip that wide never wraps, and its water fades in short of the raft, so the boardwalk's pilings
# stand in clear lake water up to it instead of being cut off by the layer's edge
POOL_SPAN = 918
POOL_CLEAR = 92
POOL_FADE = 40


def build_gate(sheet):
    gates = sheet('r5/r5-lake-gate.png')
    for box, name in (((18, 22, 133, 142), 'lake-gate.png'), ((145, 22, 259, 142), 'lake-gate-broken.png')):
        # a wall and its broken twin share one even width, so the smashed one stands on the
        # columns the whole one stood on
        gate = scaled(gates.crop(box), 112 / 120)
        cell = Image.new('RGBA', (108, 112))
        cell.alpha_composite(gate, ((108 - gate.width) // 2, 0))
        # the lanterns' tassels came out as loose orange specks hanging under them
        save(cell, PROPS / name, 28, 6, 0.5, without_specks)


def build_night_entry():
    # the Bayon's broken gate is the way in, as the last road left it, but in the lake's night
    gate = Image.open(PROPS / 'temple-gate-broken.png').convert('RGBA')
    out = gate.copy()
    for x in range(gate.width):
        for y in range(gate.height):
            red, green, blue, alpha = gate.getpixel((x, y))
            if alpha:
                out.putpixel((x, y), (*night((red, green, blue), 1), alpha))

    out.save(PROPS / 'temple-gate-broken-night.png')
    print('temple-gate-broken-night.png', out.size)


def seamless(image, min_width):
    pixels_of = image.load()
    pairs = ((a, b) for a in range(1, image.width - min_width) for b in range(a + min_width, image.width))
    left, right = min(pairs, key=lambda pair: column_cost(pixels_of, image.height, *pair))

    return image.crop((left, 0, right, image.height))


def see_through(image, water, crest):
    # the swell lies over the hulls' waterline: its water lets them show a little, its crests not
    out = image.copy()
    for x in range(image.width):
        for y in range(image.height):
            red, green, blue, alpha = image.getpixel((x, y))
            if alpha:
                out.putpixel((x, y), (red, green, blue, crest if red + green + blue > 360 else water))

    return out


def build_lake_front(sheet):
    chop = sheet('r5/r5-lake-chop.png')
    band = seamless(chop.crop((0, CHOP_TOP, chop.width, CHOP_TOP + 20)), 400)
    out = fold(band, 20, 2, 0.3)
    see_through(out, 200, 215).save(BACKDROPS / 'lake-front.png')
    print('lake-front.png', out.size)


def faded_in(layer):
    pixels = layer.load()
    for x in range(POOL_CLEAR + POOL_FADE):
        share = max(0, x - POOL_CLEAR) / POOL_FADE
        for y in range(layer.height):
            red, green, blue, alpha = pixels[x, y]
            pixels[x, y] = (red, green, blue, round(alpha * share))

    return layer


def build_pool_water(sheet):
    # round 5's lily water as a front layer in Croc's Pool, 216 rows like every scene layer: its
    # surface lies under the fighters' feet and over the raft's lower logs, so the raft floats
    water = sheet('r5/r5-pool-water.png')
    band = seamless(water.crop((0, POOL_WATER_TOP, water.width, POOL_WATER_TOP + 24)), 380)
    tile = see_through(fold(band, 24, 2, 0.3), 235, 255)
    layer = Image.new('RGBA', (POOL_SPAN, 216))
    for x in range(0, POOL_SPAN, tile.width):
        layer.alpha_composite(tile, (x, 216 - tile.height))

    faded_in(layer).save(BACKDROPS / 'pool-water.png')
    print('pool-water.png', layer.size)


def build(concepts):
    def sheet(name):
        return Image.open(concepts / name).convert('RGBA')

    build_gate(sheet)
    build_night_entry()
    build_lake_front(sheet)
    build_pool_water(sheet)


if __name__ == '__main__':
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else CONCEPTS)
