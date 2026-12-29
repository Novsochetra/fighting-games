"""The rock of the cliff path: the pale fluted face that the cave opens in, cut from the ordered
picture of a cliff to a profile of its own, so that the whole valley stands open on its left."""
from pb_layers_day_hillside import hillside, mirrored, nearest_trees
from pb_layers_day_kit import LIGHT, TALL, Image, aired, art, blank, folded, laid_on, mix, np, rgb
from pb_layers_day_stair import plant

# columns are the shrine zone's offsets from here
FROM = -420
WIDE = 470
# the rock's edge toward the valley, and the one where the cave begins: row, offset
OPEN_EDGE = [(0, -168), (14, -160), (26, -132), (34, -104), (58, -92), (84, -86), (104, -92), (122, -96), (134, -112),
             (160, -118), (178, -132), (200, -140), (216, -150)]
CAVE_EDGE = [(0, 26), (20, 20), (40, 6), (70, 2), (100, 6), (130, 12), (170, 18), (216, 26)]
BLUE_SHADE = '#5f8284'
WARM_LIGHT = '#f3dfae'


def rock(width=440):
    """The painted face in this road's light: its rose shade goes to grey-green, its light to straw,
    and its leaves from bright green to olive."""
    values = np.asarray(art('cliff-face', width, keyed=False).convert('RGB')).astype(float)
    light = values @ LIGHT
    leaf = (values[..., 1] > values[..., 0] + 6) & (values[..., 1] > values[..., 2] + 20)
    rust = (values[..., 0] > values[..., 2] * 1.75) & ~leaf
    stone = ~leaf & ~rust
    near = np.clip((light - 120) / 90, 0, 1)[..., None]
    grade = rgb('#50757a') * (1 - near) + rgb(WARM_LIGHT) * near
    grade = grade * (light / (grade @ LIGHT))[..., None]
    values[stone] = mix(values, grade, 0.62)[stone]
    olive = rgb('#7f8a3c') * (light / (rgb('#7f8a3c') @ LIGHT))[..., None]
    values[leaf] = mix(values, olive, 0.55)[leaf]

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')


def edge(stops, seed):
    """The profile by row: it follows the stops in upright faces, small chips and now and then a ledge."""
    line = np.interp(np.arange(TALL), *zip(*stops))
    chance = np.random.default_rng(seed)
    out = np.zeros(TALL, int)
    at = line[0]
    for row in range(TALL):
        away = line[row] - at
        if abs(away) > 7 or (abs(away) > 2 and chance.random() < 0.16):
            at += away * chance.uniform(0.5, 1.2)
        elif chance.random() < 0.3:
            at += chance.choice([-1, 1])

        out[row] = round(at)

    return out - FROM


def face():
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    source = np.asarray(rock())[14:14 + TALL]
    left, right = edge(OPEN_EDGE, 5), edge(CAVE_EDGE, 8)
    into_cave = np.interp(np.arange(TALL), *zip(*CAVE_EDGE)) - FROM
    for row in range(TALL):
        columns = np.arange(left[row], right[row])
        colour = source[row, columns - 236].astype(float)
        out[row, columns] = colour
        out[row, columns, :3] = lit(colour[:, :3], columns - left[row], into_cave[row] - columns)

    return folded(Image.fromarray(out, 'RGBA'), 40)


def lit(colour, inside, before):
    """A thin light along the edge the sun meets; the rock darkens in flutes as it turns into the cave."""
    rim = np.where(inside < 1, 0.6, np.where(inside < 3, 0.25, 0))[:, None]
    deep = (np.clip((50 - before) / 10, 0, 5).round() / 5)[:, None] * 0.62

    return np.clip(mix(mix(colour, rgb('#fff0c4'), rim), rgb('#2f5257'), deep), 0, 255)


def spurs():
    """The woods at the foot of the cliff, far below the walk: the olive crowns behind, the nearest
    trees before them."""
    line = [(0, 74), (90, 62), (210, 84), (330, 80), (420, 60), (620, 40)]
    out = aired(hillside(620, line, [((), True), ((), False)]), '#8fb0a8', 0.36, 28)
    trees = aired(nearest_trees(), '#8fb0a8', 0.2, 28)
    laid_on(out, trees, -150, 278)
    laid_on(out, mirrored(trees), 328, 266)

    return folded(out, 32)


def front():
    """Ferns by the last wall of the stair and a mossy stone where the rock closes in."""
    out = blank(700)
    laid_on(out, plant('leaves'), 96, 240)
    laid_on(out, plant('fern'), 40, 234)
    laid_on(out, plant('stone'), 470, 240)

    return folded(out, 24)
