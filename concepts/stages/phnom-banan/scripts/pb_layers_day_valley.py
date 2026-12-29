"""The valley as it is seen from the stair and the cliff: the ordered picture of the plain with the
river's loops, the tiny bamboo bridge and the village. Its left end, a tree and a wall that would
frame it, is painted over with more of its own plain, as the road has a wall of its own there."""
from pb_layers_day_kit import LIGHT, Image, art, folded, mix, np, rgb
from pb_layers_day_quilt import grow

WIDTH = 540
PICTURE = 480
# from here down the picture's rows are taken, so that the plain begins at row 67
TOP = 43
LEFT = WIDTH - PICTURE
SCALE = PICTURE / 1672
# the frame's right edge on the source's own points: (down, across)
FRAME = [(0, 625), (130, 625), (160, 565), (205, 510), (212, 340), (250, 290), (410, 285), (545, 285), (690, 340),
         (735, 430), (800, 500), (845, 640), (941, 640)]
HILLS, PLAIN = 45, 75
# the village and the bridge stand in the picture once: (top, bottom, left, right) on the source
ONCE = [(540, 665, 1050, 1450), (680, 720, 670, 905)]
# a clump of the river's trees, and where it stands again to hide the river's painted end
GROVE = (742, 862, 690, 1105)
RIVER_END = (182, 187)
# the bridge that was crossed: its deck's row and ends, and the columns between its posts, uneven
DECK, ENDS = 156, (254, 317)
GAPS = (4, 6, 5, 7, 5, 6, 4, 7, 6, 5)


def on_plate(across=None, down=None):
    return round(across * SCALE + LEFT) if down is None else round(down * SCALE - TOP)


def framed():
    """The picture on the plate's columns, and which of its pixels are good."""
    values = np.zeros((216, WIDTH, 3))
    values[:, LEFT:] = np.asarray(art('valley-view', PICTURE, keyed=False, colours=64))[TOP:TOP + 216, :, :3]
    downs, acrosses = zip(*FRAME)
    edge = np.interp((np.arange(216) + TOP) / SCALE, downs, acrosses) * SCALE + LEFT + 3

    return values, edge.astype(int)


def with_sky(values, edge):
    """Left of the clouds the air goes on in its own bands; the far hills turn back on themselves."""
    air = np.array([np.median(values[row, edge[row]:edge[row] + 9], axis=0) for row in range(HILLS)])
    for row in range(PLAIN):
        end = edge[row]
        if row < HILLS:
            values[row, :end] = np.median(air[max(0, row - 3):row + 4], axis=0)
        else:
            values[row, :end] = values[row, end:2 * end][::-1]

    return values


def water_in(values):
    red, green, blue = (values[..., i] for i in range(3))
    wet = (np.abs(red - green) < 24) & (blue > green * 0.66) & (blue < green * 0.86) & (green > 125)
    wet[:90] = False

    return wet


def whole_plain(values, edge, seed=4):
    clean = np.arange(WIDTH)[None] >= edge[:, None]
    clean[:PLAIN] = True
    source = clean.copy()
    source[:, :on_plate(261)] = False
    for top, bottom, left, right in ONCE:
        source[on_plate(down=top):on_plate(down=bottom), on_plate(left):on_plate(right)] = False

    return grow(values, clean, source, water_in(values), seed)


def grove(values):
    """The clump alone: its leaves are the only thing there that is dark and greener than red."""
    top, bottom, left, right = GROVE
    part = values[on_plate(down=top):on_plate(down=bottom), on_plate(left):on_plate(right)]
    leaves = (part[..., 1] > part[..., 0]) & (part @ LIGHT < 132)

    return Image.fromarray(np.dstack([part, leaves * 255]).astype(np.uint8), 'RGBA').transpose(Image.FLIP_LEFT_RIGHT)


def straw_and_olive(values):
    """Orange fields go over to stubble straw and lime ones to olive, each at its own light."""
    light = values @ LIGHT
    red, green, blue = (values[..., i] for i in range(3))
    grades = [
        ((red > green + 26) & (blue < 150), '#e6c88a', 0.42),
        ((np.abs(red - green) < 26) & (blue < green * 0.6), '#a9a862', 0.5),
    ]
    for where, colour, share in grades:
        same_light = rgb(colour) * (light / (rgb(colour) @ LIGHT))[..., None]
        values[where] = mix(values, same_light, share)[where]

    return values


def bridge(values):
    """So small, the painted bridge kept its deck and lost its posts: they are put back in its browns,
    each with its own broken image, and the thin rail over them."""
    left, right = ENDS
    values[DECK, left:right] = rgb('#d9ab62')
    values[DECK + 1, left:right] = rgb('#7a5636')
    values[DECK - 3, left + 3:right - 2] = rgb('#a98350')
    for i, x in enumerate(left + np.cumsum(GAPS)):
        values[DECK + 2:DECK + 6 + i % 2, x] = rgb('#5f4a38')
        values[DECK - 2:DECK, x] = rgb('#a98350')
        values[[DECK + 7, DECK + 9], x] = rgb('#8c9668')

    return values


def plate():
    values, edge = framed()
    whole = Image.fromarray(whole_plain(with_sky(values, edge), edge).astype(np.uint8)).convert('RGBA')
    whole.alpha_composite(grove(values), RIVER_END)
    graded = bridge(straw_and_olive(np.asarray(whole)[..., :3].astype(float)))

    return folded(Image.fromarray(np.clip(graded, 0, 255).astype(np.uint8)).convert('RGBA'), 64)
