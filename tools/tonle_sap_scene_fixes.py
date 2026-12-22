"""Mend the Tonle Sap scene strips where a piece was sliced off by the edge of its painting.

    python3 tools/tonle_sap_scene_fixes.py [<backdrops> [<concepts>]]

Run it once, on the strips as scripts/export_scenes.py wrote them. The round 4 paintings ran their end props off the canvas, and the strips built from them kept those
pieces with a straight cut down one side. Each fix here completes a piece from its own whole half,
mirrored round its pole or middle, or takes out what cannot be completed:

- village-near: the grey stilt house sliced in half is replaced by the whole one from the second
  seed of the same painting, mirrored, in the strip's own colours, behind its neighbours
- market-near: the fruit stall, the two fish-rack boats and the shop each mirror their whole half
  over the sliced one; the strip grows to hold the last fish rack
- village-front: a scrap of a post, sliced on every side, is taken out, and the lantern, which hung
  under the screen's bottom, is lifted on its arm
- market-front: the awning cut through its stripes at both ends gets a dark hem down each
- pool-front: the root at the strip's right end is the left one mirrored, so where two copies of
  the strip meet the roots run on into each other instead of ending on two different cuts; the
  strip is then rolled so that meeting falls in open water, not in the boss arena
- village-near: the second watchtower, which stood beside the first on one screen, is taken out
- village-front: the naga prow, whose crest alone showed at the screen's bottom, is taken out
- pool-near: the fig's canopy, cut flat along its top, gets a ragged edge, and round 6's whole
  crown over it
- lake-near: the fisherman's boat is moved to the one stretch of the strip that never passes behind
  a pier or the pool's skull pole; the stilt hut and the sail boat are taken out
- lake-posts: the mooring post that hid the fight on the decks is taken out; the reeds stay
- market-near: the gateway's lit floor, read as a plank across the gap below it, is darkened, and
  the last fish-rack boat, which slid behind the market pier's hut, is taken out
- ground: the boardwalk is laid again from its one upright plank and one piling, so it repeats
  with no fan of planks and no pair of pilings at its seam
- the specks the cut left in market-near, pool-near, lake-near and lake-posts are cleared, with
  the pool's two skull poles, one rising out of the closing gate's roof and one sliding behind the
  forest pier, and a lantern alone in the village's sky
"""
import math
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tonle_sap_sprites import connected_parts, scaled, solid, trimmed, without_specks  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BACKDROPS = ROOT / 'apps/web/games/steel-and-dust-2/assets/backdrops/tonle-sap'
CONCEPTS = ROOT / 'concepts/stages/tonle-sap/game-size/r4'


def part_starting_at(image, left):
    return next(part for part in connected_parts(image) if min(x for x, _ in part) == left)


def without_part(image, left):
    out = image.copy()
    for spot in part_starting_at(image, left):
        out.putpixel(spot, (0, 0, 0, 0))

    return out


def nearest_in(palette, colour):
    return min(palette, key=lambda candidate: (candidate[0] - colour[0]) ** 2 * 3 + (candidate[1] - colour[1]) ** 2 * 4 + (candidate[2] - colour[2]) ** 2 * 2)


def in_palette(image, palette):
    out = image.copy()
    for x in range(out.width):
        for y in range(out.height):
            pixel = out.getpixel((x, y))
            if pixel[3]:
                out.putpixel((x, y), nearest_in(palette, pixel[:3]) + (255,))

    return out


def palette_of(image):
    return sorted({image.getpixel((x, y))[:3] for x in range(image.width) for y in range(image.height) if image.getpixel((x, y))[3]})


def mirrored(image, spans):
    out = image.copy()
    for top, bottom, middle, start in spans:
        for y in range(top, bottom):
            for x in range(min(start, middle), max(start, middle)):
                target = 2 * middle - x - 1
                if 0 <= target < out.width:
                    out.putpixel((target, y), image.getpixel((x, y)))

    return out


def widened(image, width):
    out = Image.new('RGBA', (width, image.height))
    out.alpha_composite(image)

    return out


def mend_village_near(strip, concepts):
    source = Image.open(concepts / 'r4-village-houses-b.png').convert('RGBA')
    house = Image.new('RGBA', source.size)
    for spot in part_starting_at(source, 182):
        house.putpixel(spot, source.getpixel(spot))

    house = solid(house.crop((182, 82, 319, 216)))
    house = scaled(house, 83 / house.height).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    house = in_palette(house, palette_of(strip))

    out = Image.new('RGBA', strip.size)
    out.alpha_composite(house, (390, 192 - house.height))
    out.alpha_composite(without_part(strip, 415))

    return out


# (top, bottom, middle, from) for each sliced stall; the hull rows start further from the cut,
# clear of the neighbouring boat's bow
MARKET_STALLS = [
    (88, 194, 41, 79),
    (100, 172, 298, 257),
    (172, 194, 298, 261),
    (80, 160, 525, 575),
    (160, 188, 525, 566),
    (80, 160, 612, 572),
    (160, 188, 612, 578),
]


# the market's near layer's lamps as src/data/backdrops/tonle-sap-scenes.js had them before the
# mend, so the mirrored stalls' lanterns get theirs
MARKET_NEAR_LIGHTS = [
    [30, 102], [41, 160], [65, 111], [69, 135], [117, 162], [151, 136], [175, 124],
    [269, 128], [362, 138], [391, 111], [424, 112], [497, 122], [567, 122], [591, 123],
]


def mend_market_near(strip):
    return mirrored(widened(strip, 653), MARKET_STALLS)


def mend_pool_front(strip):
    out = without_part(strip, 439)
    root = strip.crop((0, 0, 64, strip.height))
    for x in range(64):
        for y in range(strip.height):
            pixel = root.getpixel((x, y))
            if pixel[3]:
                out.putpixel((strip.width - 1 - x, y), pixel)

    return out


def is_cloth(pixel):
    red, green, blue, alpha = pixel

    return alpha and red > green + 20 and red > blue + 20


def darkest_cloth(image):
    cloth = [image.getpixel((x, y)) for x in range(image.width) for y in range(30) if is_cloth(image.getpixel((x, y)))]

    return min(cloth, key=lambda pixel: sum(pixel[:3]))


def hemmed(strip, left, right, rows=24):
    # the awning's two ends were cut through its stripes: a dark hem down each makes them the
    # cloth's own edge
    out = strip.copy()
    hem = darkest_cloth(strip)
    for y in range(rows):
        cloth = [x for x in range(left, right) if is_cloth(strip.getpixel((x, y)))]
        for x in (cloth[0], cloth[-1]) if cloth else ():
            out.putpixel((x, y), hem)

    return out


def mirrored_lights(lights, spans):
    out = []
    for x, y in lights:
        moved = False
        for top, bottom, middle, start in spans:
            low, high = min(start, middle), max(start, middle)
            if top <= y < bottom and low <= x < high:
                out.append([2 * middle - x - 1, y])

            far_low, far_high = 2 * middle - high, 2 * middle - low
            if top <= y < bottom and far_low <= x < far_high:
                moved = True

        if not moved:
            out.append([x, y])

    # a light on a mirror's own middle comes back on itself, a pixel off
    kept = []
    for light in sorted(out):
        if not any(abs(light[0] - x) <= 2 and light[1] == y for x, y in kept):
            kept.append(light)

    return kept


# the specks the cut left, each the part under one of these points (found by the Fable reviews);
# the pool's right skull pole rose out of the closing gate's roof, its left one slid behind the
# forest pier's torch and spirit house as the lake gave onto the pool, and a lantern hung in the
# village's sky
SPECKS = {
    'market-near': [(476, 104), (475, 130), (477, 155), (423, 119), (109, 129), (566, 164), (570, 159)],
    'pool-near': [(184, 76), (183, 78), (231, 99), (244, 113), (225, 156), (235, 166), (76, 172), (340, 130), (24, 175)],
    'lake-posts': [(597, 192)],
    'village-near': [(533, 89)],
    'lake-near': [(216, 105), (418, 158)],
}
# the gateway's lit floor sits at the road's height behind the second gap and read as a plank
# across it
GATEWAY_FLOOR = (352, 179, 463, 185)
# the market's last fish-rack boat slid behind the market pier's hut, its umbrella standing on the
# hut's roof: it is taken out, clear of the shop beside it, whose mirrored hull ends at 566
LAST_STALL = [(571, 0, 653, 160), (567, 160, 653, 216)]
# the fig's crown over the pool was a thin band of leaves: round 6 painted it whole, set over the
# band at this width, its middle and its top row, its trunk stub and red twigs left out
CROWN = {'painting': ROOT / 'concepts/stages/tonle-sap/game-size/r6/r6-fig-crown.png', 'width': 196, 'middle': 224, 'top': 2}
# the boardwalk tile was one painting's whole width, so its planks fanned from a vanishing point
# that came round every 137 px and its pilings paired up at the seam: it is laid again from the
# upright plank round column 68 above the shadow row, and from one piling's slice under it, each
# repeated, so the planks stand straight and the pilings stand evenly across every seam
# each plank a shade of its own and the two pilings in turn, so the repeat reads as boards, not stamps
# above `deckTop` the slice is the far water, which keeps one shade
BOARDWALK = {'deck': (63, 74), 'pilings': [(30, 63), (69, 102)], 'split': 18, 'planks': 12,
             'shades': [1.0, 0.9, 1.06, 0.95], 'deckTop': 2}
# the lake's near strip drifts at a quarter of the camera's pace, so a piece on it stays in sight for
# longer than the open water lasts between the market pier and the forest pier: its stilt hut sat
# on the market pier's rail, and its fisherman behind the forest pier's spirit house or the pool's
# skull pole wherever he was moved. Only strip columns 178-280 meet none of them, room for one
# piece: the fisherman keeps it, the hut and the sail boat go
FISHERMAN = ((366, 122, 426, 160), -167)
LAKE_NEAR_DROPPED = [(12, 90, 70, 160), (180, 98, 246, 160)]
# found by the last Fable review: the market gateway's floor still bridged the gap under it between
# its pillars; the red hut in the village carried a pale-blue rim, a keying halo no other piece
# has; and a cut sliver of cloth hung off the market awning's end
GATEWAY_GAP = (382, 176, 435, 190)
PALE_RIMS = {'village-near': (600, 100, 678, 200)}
AWNING_SLIVER = (264, 0, 272, 41)
# the red hut's rim stood as spikes above its roof's top row; turned dark, they stood there as lumps
RED_HUT_RIDGE = (600, 100, 678, 127)
# the village front's lantern hung 11 rows under the screen's bottom: it and its arm are lifted,
# still hooked to the post; the arm's root is lifted alone, above the rope bound round the post
VILLAGE_LANTERN = ([(52, 115, 54, 133), (54, 115, 87, 193)], 11)
# the naga prow beside the lantern stood so low in the front layer that only its crest showed, a dark
# lump on the screen's bottom edge
VILLAGE_PROW = (88, 120, 144, 216)
# the pool strip's two copies met in the boss arena: rolled, they meet in its empty water instead
POOL_FRONT_ROLL = 306
# the fig's canopy was cut flat along this row, from the first column to the last
CANOPY = (42, 130, 308)


def without_parts_at(image, points):
    out = image.copy()
    parts = connected_parts(image)
    for point in points:
        for spot in next((part for part in parts if point in part), []):
            out.putpixel(spot, (0, 0, 0, 0))

    return out


def darkened(image, box, factor):
    out = image.copy()
    x0, y0, x1, y1 = box
    for x in range(x0, x1):
        for y in range(y0, y1):
            red, green, blue, alpha = image.getpixel((x, y))
            out.putpixel((x, y), (round(red * factor), round(green * factor), round(blue * factor), alpha))

    return out


def rolled(image, columns):
    out = Image.new('RGBA', image.size)
    out.alpha_composite(image.crop((columns, 0, image.width, image.height)), (0, 0))
    out.alpha_composite(image.crop((0, 0, columns, image.height)), (image.width - columns, 0))

    return out


def ragged_top(image, top, left, right):
    # a few rows bitten from the top of each column, in clumps, so the leaves end unevenly
    out = image.copy()
    for x in range(left, right):
        bite = round(2.5 + 2.5 * math.sin(x * 0.45) * math.cos(x * 0.17 + 0.6))
        for y in range(top, top + bite):
            out.putpixel((x, y), (0, 0, 0, 0))

    return out


def raised(image, boxes, rows):
    out = image.copy()
    for box in boxes:
        out.paste((0, 0, 0, 0), box)

    for box in boxes:
        out.alpha_composite(image.crop(box), (box[0], box[1] - rows))

    return out


def without_twigs(image):
    out = image.copy()
    for x in range(image.width):
        for y in range(image.height):
            red, _, blue, alpha = image.getpixel((x, y))
            if alpha and red > blue + 30 and red > 90:
                out.putpixel((x, y), (0, 0, 0, 0))

    return out


def crowned(strip):
    painted = Image.open(CROWN['painting']).convert('RGBA')
    leaves = trimmed(without_twigs(painted))
    leaves = in_palette(scaled(leaves, CROWN['width'] / leaves.width), palette_of(strip))
    # scaling blends the twigs' last pixels into the leaves' edge: those are cleared again, and any
    # leaf left loose by them
    leaves = without_specks(without_twigs(leaves))

    out = strip.copy()
    out.alpha_composite(leaves, (CROWN['middle'] - leaves.width // 2, CROWN['top']))

    return out


def shaded(image, factor, top):
    out = image.copy()
    pixels = out.load()
    for x in range(out.width):
        for y in range(top, out.height):
            red, green, blue, alpha = pixels[x, y]
            pixels[x, y] = tuple(min(255, round(channel * factor)) for channel in (red, green, blue)) + (alpha,)

    return out


def level_boardwalk(strip):
    deck_left, deck_right = BOARDWALK['deck']

    split = BOARDWALK['split']
    plank = deck_right - deck_left
    width = plank * BOARDWALK['planks']
    out = Image.new('RGBA', (width, strip.height))

    board = strip.crop((deck_left, 0, deck_right, split))
    shades = BOARDWALK['shades']
    for i, x in enumerate(range(0, width, plank)):
        out.alpha_composite(shaded(board, shades[i % len(shades)], BOARDWALK['deckTop']), (x, 0))

    pilings = [strip.crop((left, split, right, strip.height)) for left, right in BOARDWALK['pilings']]
    for i, x in enumerate(range(0, width, pilings[0].width)):
        out.alpha_composite(pilings[i % len(pilings)], (x, split))

    return out


def moved(image, box, columns, rows=0):
    out = image.copy()
    out.paste((0, 0, 0, 0), box)
    out.alpha_composite(image.crop(box), (box[0] + columns, box[1] + rows))

    return out


def is_pale_blue(pixel):
    red, green, blue, alpha = pixel
    return alpha and blue > red + 30 and red + green + blue > 360


def without_pale_rim(image, box):
    # inside the piece the rim was painted over its outline: the darkest colour stands in for it
    out = image.copy()
    x0, y0, x1, y1 = box
    inside = [image.getpixel((x, y)) for x in range(x0, x1) for y in range(y0, y1)]
    dark = min((pixel for pixel in inside if pixel[3] and not is_pale_blue(pixel)), key=lambda pixel: sum(pixel[:3]))
    for x in range(x0, x1):
        for y in range(y0, y1):
            if is_pale_blue(image.getpixel((x, y))):
                out.putpixel((x, y), (0, 0, 0, 0) if on_edge(image, x, y) else dark)

    # what the rim held on to is left loose: a speck of a pixel or two
    region = out.crop(box)
    for part in connected_parts(region):
        if len(part) <= 2:
            for spot_x, spot_y in part:
                out.putpixel((x0 + spot_x, y0 + spot_y), (0, 0, 0, 0))

    return out


def on_edge(image, x, y):
    near = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]

    return any(not (0 <= nx < image.width and 0 <= ny < image.height) or image.getpixel((nx, ny))[3] == 0
               or is_pale_blue(image.getpixel((nx, ny))) and on_rim_tip(image, nx, ny) for nx, ny in near)


def on_rim_tip(image, x, y):
    return any(0 <= x + dx < image.width and 0 <= y + dy < image.height and image.getpixel((x + dx, y + dy))[3] == 0
               for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))


def cleared(image, box):
    out = image.copy()
    out.paste((0, 0, 0, 0), box)

    return out


def mend(backdrops, concepts, out):
    def strip(name):
        return Image.open(backdrops / f'{name}.png').convert('RGBA')

    village = without_part(mend_village_near(strip('village-near'), concepts), 531)
    village = without_pale_rim(without_parts_at(village, SPECKS['village-near']), PALE_RIMS['village-near'])
    village = cleared(village, RED_HUT_RIDGE)
    village.save(out / 'village-near.png')

    market = mend_market_near(strip('market-near'))
    for box in LAST_STALL:
        market.paste((0, 0, 0, 0), box)

    market = without_parts_at(market, SPECKS['market-near'])
    cleared(darkened(market, GATEWAY_FLOOR, 0.35), GATEWAY_GAP).save(out / 'market-near.png')

    front = without_part(strip('village-front'), 562)
    cleared(raised(front, *VILLAGE_LANTERN), VILLAGE_PROW).save(out / 'village-front.png')
    rolled(mend_pool_front(strip('pool-front')), POOL_FRONT_ROLL).save(out / 'pool-front.png')
    cleared(hemmed(strip('market-front'), 40, 276), AWNING_SLIVER).save(out / 'market-front.png')

    pool = without_parts_at(strip('pool-near'), SPECKS['pool-near'])
    crowned(ragged_top(pool, *CANOPY)).save(out / 'pool-near.png')
    lake = without_parts_at(strip('lake-near'), SPECKS['lake-near'])
    for box in LAKE_NEAR_DROPPED:
        lake = cleared(lake, box)

    moved(lake, *FISHERMAN).save(out / 'lake-near.png')
    posts = without_part(strip('lake-posts'), 18)
    without_parts_at(posts, SPECKS['lake-posts']).save(out / 'lake-posts.png')
    level_boardwalk(strip('ground')).save(out / 'ground.png')


if __name__ == '__main__':
    backdrops = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS
    concepts = Path(sys.argv[2]) if len(sys.argv) > 2 else CONCEPTS
    out = Path(sys.argv[3]) if len(sys.argv) > 3 else backdrops
    mend(backdrops, concepts, out)
    lights = [light for light in mirrored_lights(MARKET_NEAR_LIGHTS, MARKET_STALLS) if light[0] < LAST_STALL[0][0]]
    print('market-near lights moved to', lights)
