"""The Heart in Darkness: a green-teal hush. Far off the sanctuary between two face towers against the
bronze low in the sky; giant trees that hold towers in their roots, dark, with a thin bronze rim on the
side of the sun; nearer roots, pillars and doorways; and a basin that mirrors the sky.
"""
import numpy as np
from PIL import ImageDraw

from bc_art import painting, pieces
from bc_layers_temple_gallery_court import ground, treeline
from bc_layers_temple_growth import bush
from bc_layers_temple_kit import by_light, canvas, dyed, field, image, is_leaf, lifted, nth, pixels, put, smaller
from bc_layers_temple_read import asked, read
from bc_layers_temple_stones import halo

HAZE = [(64, 102, 116), (76, 116, 123), (92, 131, 131), (118, 146, 132)]
FAR_STONE = [(56, 93, 110), (70, 109, 119), (88, 126, 128), (120, 146, 134), (176, 166, 126)]
MID = [(42, 74, 87), (54, 91, 99), (71, 109, 109), (98, 129, 115), (142, 150, 117)]
MID_LEAF = [(42, 76, 85), (54, 95, 95), (74, 114, 102), (104, 134, 102)]
NEAR = [(42, 68, 77), (60, 88, 92), (84, 110, 104), (112, 131, 111), (154, 156, 119)]
NEAR_LEAF = [(38, 66, 71), (54, 88, 82), (78, 112, 88), (110, 134, 90)]
RIM, RIM_DIM = (206, 162, 98), (142, 128, 92)
AMBER, FLAME = (246, 178, 92), (255, 228, 164)
SKY_ROWS = [(38, 68, 88), (52, 89, 105), (75, 113, 119), (114, 138, 126), (196, 164, 110)]

HAZE, FAR_STONE, MID, MID_LEAF, NEAR, NEAR_LEAF = (lifted(ramp, 1.15) for ramp in (HAZE, FAR_STONE, MID, MID_LEAF, NEAR, NEAR_LEAF))


def rimmed(piece, strength=1.0, reach=1):
    """A thin bronze line on every edge that looks up and to the left, where the covered sun stands; it
    breaks here and there, as light through leaves does."""
    values = pixels(piece)
    solid = values[..., 3] > 0
    open_left = np.zeros(solid.shape, bool)
    open_left[:, reach:] = solid[:, reach:] & ~solid[:, :-reach]
    open_top = np.zeros(solid.shape, bool)
    open_top[reach:] = solid[reach:] & ~solid[:-reach]
    worn = field(solid.shape, 9, piece.width) < 0.62 * strength
    edge = (open_left | open_top) & worn
    values[edge, :3] = RIM
    values[(open_left | open_top) & ~worn, :3] = RIM_DIM

    return image(values)


def steady(piece, stone, leaf, lights, leaf_lights=(48, 84, 122)):
    """Stone and leaves by fixed lights: a face keeps its large calm planes."""
    values = pixels(by_light(piece, stone, lights))
    green = is_leaf(pixels(piece)) & (values[..., 3] > 0)
    values[green] = pixels(by_light(piece, leaf, leaf_lights))[green]

    return image(values)


def sanctuary():
    """The three towers on their terrace, without the dark hill and the trees the painting has round them."""
    whole = max(pieces(read('heap-far', 397, True), smallest=200), key=lambda part: part.width * part.height)
    values = pixels(whole.crop((0, 0, 397, 86)))
    values[:, :54] = 0
    values[:, 368:] = 0
    # beside and between the towers only what is lighter than the painted trees stays
    leafy = by_light(whole.crop((0, 0, 397, 86)), [(0, 0, 0), (1, 1, 1)], (66,))
    dim = pixels(leafy)[..., 0] == 0
    open_air = np.ones(dim.shape, bool)
    for left, right in ((104, 148), (156, 246), (252, 298)):
        open_air[:, left:right] = False

    open_air[62:] = False
    values[open_air & dim] = 0
    values[open_air & ~dim] = 0

    return rimmed(by_light(image(values), FAR_STONE[:4], (34, 74, 118)), 0.9)


def lit(out, x, y, radius):
    out.alpha_composite(halo(radius, AMBER, x), (max(x - radius, 0), max(y - radius, 0)))
    ImageDraw.Draw(out).rectangle((x - 1, y - 1, x, y), fill=(*FLAME, 255))


def heart_far():
    """The sanctuary stands right of the middle: behind the great fig at first, open once it is passed."""
    out = canvas(540)
    out.alpha_composite(treeline(540, 128, HAZE, 31, (30, 52)))
    put(out, sanctuary(), 216, 136)
    lit(out, 418, 111, 15)
    for x, wide, tall, foot in [(248, 44, 40, 140), (270, 34, 26, 142), (560, 40, 34, 140)]:
        put(out, bush(wide, tall, HAZE, 900 + x), x, foot)

    out.alpha_composite(treeline(540, 146, [HAZE[0], HAZE[0], HAZE[1], HAZE[2]], 32, (16, 28)))

    return out


def tower_tree(height):
    whole = steady(asked('great-fig'), MID, MID_LEAF, (46, 84, 122, 172))

    return rimmed(smaller(whole, height=height) if height != whole.height else whole)


def heart_trees():
    """The painting's row taken apart: a gate with carved head, a tall tree, a propped gate, a tree on a heap."""
    row = nth('heap-mid', 1)
    gate, propped = pixels(row.crop((0, 54, 76, 168))), pixels(row.crop((146, 30, 236, 168)))
    # the tall tree's crown hangs into both
    gate[:36, 54:] = 0
    gate[36:, 72:] = 0
    propped[:42, :24] = 0
    propped[42:58, :5] = 0

    return {'gate': image(gate), 'tree': row.crop((50, 0, 152, 168)), 'propped': image(propped), 'mound': row.crop((236, 0, 328, 168))}


def heart_mid():
    out = ground(canvas(790), 148, MID[:3], 71)
    things = {name: rimmed(steady(piece, MID, MID_LEAF, (44, 76, 108, 142))) for name, piece in heart_trees().items()}
    slim = rimmed(dyed(nth('heap-mid', 0), MID, MID_LEAF, MID))
    put(out, tower_tree(153), 172, 156)
    put(out, slim, 20, 152)
    put(out, things['propped'], 474, 156)
    put(out, things['mound'], 712, 156)
    for x in range(0, 790, 61):
        put(out, bush(34 + x % 23, 15 + x % 11, MID_LEAF, 570 + x), x + (x * 7) % 31, 154)

    return out


# columns of the flooded court in the near plane, and the row its water starts at
POOL = (636, 896, 160)


def pool(out, left, right, top):
    """Still water: what stands behind it, turned over, squeezed and broken into level strokes."""
    values = pixels(out)
    height = values.shape[0]
    rng = np.random.default_rng(5)
    edge = np.round((field((1, right - left), 15, 6)[0] - 0.5) * 6).astype(int)
    waves = field((height, right - left), (24, 2), 8)
    for y in range(top, height):
        source = max(int(top - (y - top) * 1.5) - 3, 0)
        for x in range(left, right):
            inset = min(x - left, right - 1 - x)
            if y < top + edge[x - left] or inset < 10 - (y - top) * 2:
                continue

            # strokes of a row slide together, never pixel by pixel
            slide = int(round((waves[y, x - left] - 0.5) * 9))
            found = values[source, int(np.clip(x + slide, 0, values.shape[1] - 1))]
            down = (y - top) / (height - top)
            sky = SKY_ROWS[min(int((1 - down) * 5 + (waves[y, x - left] - 0.5) * 1.6), 4) if down < 1 else 0]
            colour = found[:3] * 0.78 if found[3] else np.array(sky)
            values[y, x] = (*np.clip(colour, 0, 255).astype(np.uint8), 255)

    for _ in range(26):
        x, y, long = int(rng.integers(left + 12, right - 40)), int(rng.integers(top + 3, height - 4)), int(rng.integers(6, 26))
        values[y, x:x + long, :3] = SKY_ROWS[3] if rng.random() < 0.6 else SKY_ROWS[4]

    return image(values)


def pillars():
    return [rimmed(steady(piece, NEAR, NEAR_LEAF, (52, 92, 128, 172))) for piece in pieces(painting('basin-pillars-r2'), smallest=60)]


def heart_near():
    out = ground(canvas(1130), 154, NEAR[:3], 81)
    tall, broken, stump, short, least = pillars()[:5]
    for piece, x, foot in [(broken, 34, 158), (stump, 74, 160), (tall, 300, 160), (short, 350, 161), (tall, 402, 160), (stump, 450, 162),
                           (tall, 652, 161), (short, 704, 161), (broken, 738, 161), (stump, 802, 161), (tall, 862, 161), (least, 1010, 160),
                           (broken, 1050, 160)]:
        put(out, piece, x, foot)

    for x, y in [(330, 156), (724, 157), (842, 157), (1040, 157)]:
        lit(out, x, y, 13)

    out = pool(out, *POOL)
    for x in range(6, 1130, 71):
        if not POOL[0] - 30 < x < POOL[1]:
            put(out, bush(26 + x % 25, 13 + x % 9, NEAR_LEAF, 670 + x), x + (x * 5) % 37, 162)

    return out


def layers():
    return {'heart-far': heart_far(), 'heart-mid': heart_mid(), 'heart-near': heart_near()}
