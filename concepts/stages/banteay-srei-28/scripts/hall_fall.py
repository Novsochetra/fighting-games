"""The fall from the Courts through their broken last floor into the drowned hall, set together from three paintings
(`chatgpt/hall/fall-*.png`): the torn ground on both sides of the hole, the old wall far back in it, the raiders' planks that
break, and dust. Two parts of a painting meet along the joints of their stones.

    ride/hall-way.png           the ground he falls through, from the Courts' last rows into the hall's ceiling
    ride/hall-hole.png          the hole in the Courts' floor, its edges the game's own stone
    ride/hall-cover.png, -sags  the planks over it, whole, and as they give
    ride/hall-gone.png          nothing, once they are gone
    ride/hall-near-*.png, -far  broken boards and stones, turning
    ride/hall-dust-*.png        one burst of dust
    ride/hall-day.png           the day that falls in after him

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python hall_fall.py
"""
import numpy as np
from PIL import Image, ImageOps

from court_hoist import seam
from court_pieces import WOOD, dull_rims
from sd_art import CACHE, MISSION, cleared, graded, pieces, save, trimmed
from sd_one_sheet import pixelized
from way_pieces import no_plum

HALL = MISSION / 'chatgpt/hall'
SPOTS = 4
# what the picture shows left and right of the middle of the hole, and its rows
LEFT, RIGHT, ROWS = 312, 280, 256
GROUND_COLOURS, PART_COLOURS, DUST_COLOURS = 60, 28, 10
# where each painting's own left edge lies from the middle; the left one's foot is set further in, to end over the
# ceiling's own broken edge
LEFT_AT, FOOT_IN, FOOT_ROWS, RIGHT_AT = -378, 64, (600, 760), -8
TOP = {'multiply': (0.8, 0.84, 0.82), 'saturation': 0.66}
BOTTOM = {'multiply': (0.8, 0.9, 0.9), 'saturation': 0.66}
FAR = {'multiply': (1.05, 1.1, 1.08), 'saturation': 0.8}
DUST = {'multiply': (0.94, 0.94, 0.94), 'saturation': 0.7}
OVERLAP = 88
FLOOR, UNDER = 160, 56
# the capture of the Courts' ground with the hole left open, and the hole's middle in it
PIT, MIDDLE, HALF = HALL / 'cut/court-pit.png', 304, 56
COVER = (176, 64, 8)
TURNS = 4
TORN_FROM, TORN_UNDER = 26, 9
# the planks' own shade on the wall under them: its stones stay to be seen
SHADE = 0.86
# how wide the stones are its ends break in
STONES = (9, 14, 6, 11, 17, 8, 12)
# the broken sides of the hole, from the top down: how tall each stone is, and how far it broke back, left and right
SIDES = ((7, 1, 3), (9, 6, 0), (5, 2, 8), (11, 9, 5), (6, 4, 10), (8, 11, 3), (10, 5, 7))
RIM = 0.62


def painted(name):
    return cleared(Image.open(HALL / f'fall-{name}.png'))


def toned(picture):
    """the sunny court's red at the top, the wet ceiling's grey at the foot"""
    high, low = (np.asarray(graded(picture, **tone)).astype(float) for tone in (TOP, BOTTOM))
    share = np.clip((np.arange(picture.height) - 380) / 420, 0, 1)[:, None, None]

    return Image.fromarray((high * (1 - share) + low * share).round().astype(np.uint8))


def stepped_in(picture):
    """its lower part moved right by FOOT_IN, the two meeting along the joints between FOOT_ROWS"""
    pixels = np.asarray(picture)
    moved = np.zeros_like(pixels)
    by = FOOT_IN * SPOTS
    moved[:, by:] = pixels[:, :-by]
    moved[:, :by] = pixels[:, by:by * 2][:, ::-1]
    first, last = FOOT_ROWS
    a, b = pixels[first:last, :, :3].astype(float), moved[first:last, :, :3].astype(float)
    cuts = seam((np.abs(a - b).sum(-1) + (a + b).sum(-1)).T)
    out = pixels.copy()
    for x, cut in enumerate(cuts):
        out[first + cut:, x] = moved[first + cut:, x]

    return Image.fromarray(out)


def in_steps(cuts, spots):
    """a stone breaks off whole: one level for each, no comb"""
    out, x, i = [], 0, 0
    while x < len(cuts):
        wide = STONES[i % len(STONES)] * spots
        out += [int(np.median(cuts[x:x + wide]))] * wide
        x, i = x + wide, i + 1

    return out[:len(cuts)]


def ragged(picture, rows, top, spots=SPOTS):
    """ends along the dark joints within its first or last `rows`, as broken stones do"""
    pixels = np.asarray(picture).copy()
    part = slice(0, rows) if top else slice(len(pixels) - rows, None)
    light = pixels[part][..., :3].astype(float).sum(-1)
    for x, cut in enumerate(in_steps(seam(light.T), spots)):
        if top:
            pixels[:cut, x] = 0
        else:
            pixels[len(pixels) - rows + cut:, x] = 0

    return Image.fromarray(pixels)


def far_wall(tall):
    parts = Image.open(HALL / 'fall-parts.png').crop((0, 0, 680, 1024))
    wall = graded(trimmed(cleared(parts)), **FAR)
    size = round(wall.width * tall / wall.height), tall

    return wall, size


def way():
    size = (LEFT + RIGHT) * SPOTS, ROWS * SPOTS
    whole = Image.new('RGBA', size)
    for picture, at in ((stepped_in(toned(painted('left'))), LEFT_AT), (toned(painted('right')), RIGHT_AT)):
        x = (LEFT + at) * SPOTS
        whole.alpha_composite(ragged(ragged(picture, OVERLAP, True), 48, False), (max(x, 0), 0), (max(-x, 0), 0))

    return whole, (LEFT + RIGHT, ROWS)


def debris():
    parts = Image.open(HALL / 'fall-parts.png')
    right = cleared(parts).crop((690, 0, 1536, 1024))
    found = [trimmed(dull_rims(no_plum(piece))) for piece in pieces(right, smallest=900)]
    wide = sorted(found, key=lambda piece: -piece.width)
    cover, rest = wide[0], wide[1:]
    boards = [piece for piece in rest if piece.width > piece.height * 3]
    stones = [piece for piece in rest if piece.width <= piece.height * 3]

    return cover, boards, stones


def turned(piece, scale, tone):
    """a painting turned a step further each time, for a board or a stone that tumbles"""
    for turn in range(TURNS):
        part = piece.rotate(-180 * turn / TURNS, Image.Resampling.NEAREST, expand=True)
        part = graded(trimmed(part), **tone)
        yield part, (max(1, round(part.width * scale)), max(1, round(part.height * scale)))


def tumbling(name, places, looks, size):
    """`places`: (piece, x, y, its first turn, +1 or -1)"""
    for frame in range(TURNS):
        out = Image.new('RGBA', size)
        for piece, x, y, first, way_round in places:
            picture = looks[piece][(first + frame * way_round) % TURNS]
            out.alpha_composite(picture, (x - picture.width // 2, y - picture.height // 2))
        save(out, f'ride/hall-{name}-{frame}.png')


def dust():
    sheet = graded(cleared(Image.open(HALL / 'fall-dust.png')), **DUST)
    row = sheet.crop((0, 90, 1536, 312))

    return [(row.crop((256 * i, 0, 256 * (i + 1), row.height)), (78, 68)) for i in range(6)]


def day(rows):
    """flat steps of pale light, the middle strongest"""
    out = np.zeros((rows, 96, 4), np.uint8)
    for inset, alpha in ((0, 26), (10, 50), (26, 78)):
        for y in range(rows):
            lean = y // 12
            out[y, inset + lean // 2:78 - inset + lean // 2] = (226, 224, 190, alpha)

    return Image.fromarray(out)


def broken_sides(pit):
    """its two sides broken back stone by stone, each new edge in its own shade"""
    pixels = np.asarray(pit).copy()
    y = 0
    for tall, left, right in SIDES:
        rows = pixels[y:y + tall]
        edge, other = HALF - 41 - left, HALF + 41 + right
        rows[:, edge:other, 3] = 0
        for x in (edge - 1, other):
            rows[:, x, :3] = (rows[:, x, :3] * RIM).round()
        y += tall

    return Image.fromarray(pixels)


def hole(far, ground, lit):
    """the far wall between the game's own broken stone"""
    pit = Image.open(PIT).convert('RGBA').crop((MIDDLE - HALF, FLOOR, MIDDLE + HALF, FLOOR + UNDER))
    pit = broken_sides(pit)
    wall = far.crop((0, 0, far.width, UNDER))
    if not lit:
        pixels = np.asarray(wall).astype(float)
        pixels[..., :3] *= SHADE
        wall = Image.fromarray(pixels.round().astype(np.uint8))
    out = Image.new('RGBA', pit.size)
    left = (pit.width - wall.width) // 2
    out.alpha_composite(wall.crop((max(-left, 0), 0, max(-left, 0) + pit.width, UNDER)), (max(left, 0), 0))
    # torn stones of the ground stand out from under the slabs' edge
    torn = ground.crop((LEFT - HALF, TORN_FROM, LEFT + HALF, TORN_FROM + UNDER - TORN_UNDER))
    out.alpha_composite(torn, (0, TORN_UNDER))
    edges = np.asarray(pit)[..., 3] > 0
    first = [np.flatnonzero(column)[0] if column.any() else UNDER for column in edges.T]
    pixels = np.asarray(out).copy()
    for x, top in enumerate(first):
        if x < HALF - 41 or x >= HALF + 41:
            pixels[:min(top, SIDES[0][0]), x] = 0
    pixels[:2] = 0
    out = Image.fromarray(pixels)
    out.alpha_composite(pit)

    return out


def cover(planks, far, ground, down):
    width, height, top = COVER
    out = Image.new('RGBA', (width, height))
    out.alpha_composite(hole(far, ground, False), (width // 2 - HALF, top))
    out.alpha_composite(planks, (width // 2 - 66, top - down))

    return out


if __name__ == '__main__':
    ground, far = pixelized('hall-way', [way(), far_wall(UNDER + ROWS)], GROUND_COLOURS)
    whole = Image.new('RGBA', ground.size)
    back = ragged(far.crop((0, UNDER, far.width, far.height)), 14, False, 1)
    # beside the Courts' own stone it is no wider than the hole there
    rows = OVERLAP // SPOTS
    x = LEFT + 6 - far.width // 2
    whole.alpha_composite(back.crop((LEFT - 40 - x, 0, LEFT + 40 - x, rows)), (LEFT - 40, 0))
    whole.alpha_composite(back.crop((0, rows, back.width, back.height)), (x, rows))
    whole.alpha_composite(ground)
    save(whole, 'ride/hall-way.png')
    save(hole(far, ground, True), 'ride/hall-hole.png')
    save(day(UNDER + ROWS + 20), 'ride/hall-day.png')
    save(Image.new('RGBA', (4, 4)), 'ride/hall-gone.png')

    sagging, boards, stones = debris()
    looks = [(name, list(turned(piece, 0.25, WOOD if name < 10 else TOP))) for name, piece in
             [*enumerate(boards), *enumerate(stones, 10)]]
    sag = graded(sagging, **WOOD), (147, round(147 * sagging.height / sagging.width))
    flat = [sag] + [part for _, turns in looks for part in turns]
    done = pixelized('hall-parts', flat, PART_COLOURS)
    # court_scene.py leaves them there
    save(cover(Image.open(CACHE / 'court/court-planks.png').convert('RGBA'), far, ground, 2), 'ride/hall-cover.png')
    save(cover(done[0], far, ground, 2), 'ride/hall-cover-sags.png')
    shown = {name: done[1 + TURNS * i:1 + TURNS * (i + 1)] for i, (name, _) in enumerate(looks)}
    tumbling('near', [(0, 34, 110, 0, 1), (1, 104, 84, 2, -1), (2, 78, 156, 1, 1), (10, 132, 138, 0, 1), (13, 52, 54, 1, -1),
                      (12, 88, 118, 3, 1), (4, 132, 38, 3, 1)], shown, (172, 196))
    tumbling('far', [(3, 40, 44, 1, -1), (5, 112, 70, 0, 1), (11, 24, 92, 2, 1), (14, 76, 22, 0, 1), (15, 124, 26, 1, -1),
                     (16, 66, 100, 2, 1), (17, 104, 116, 0, -1)], shown, (150, 140))

    # the right one a step behind the left: two alike side by side would make a face
    puffs = pixelized('hall-dust', dust(), DUST_COLOURS)
    for i, puff in enumerate(puffs):
        cloud = Image.new('RGBA', (156, 68))
        if i:
            cloud.alpha_composite(ImageOps.mirror(puffs[i - 1]), (66, 0))
        cloud.alpha_composite(puff, (6, 0))
        save(cloud, f'ride/hall-dust-{i}.png')
    print(whole.size, far.size, len(boards), 'boards', len(stones), 'stones')
