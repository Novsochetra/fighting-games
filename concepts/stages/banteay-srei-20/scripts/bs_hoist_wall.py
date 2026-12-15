"""Round 2: the hoist's wall is the plan's `bs-shaft-wall` (its carved friezes, bead courses,
balustered windows, drain spout, ferns and grass) at the game's pixel size, not the kit's fill. Its
copies meet behind two timber guide posts that run the whole height (the hauling chain beside the
left one, the counterweight beside the right), with the hoist's gears bolted to them here and
there. Sooted and fire-lit at its foot, gold at its top; whole blocks down to its last row (the
galleries' last screen shows the same picture from the road up, so the ride goes on with no seam),
and no opening to the sky.

    shaft-terrace   384 x 832
"""
import numpy as np
from PIL import Image

from bs_art import AIR, array, fold, guard, keyed, picture, pieces, resized, rimmed, save, toward, trimmed
from bs_cut import painting
from bs_rides import EMBER, SOOT, column_ramp

WIDTH, HEIGHT = 384, 832
TILE = (146, 260)
POSTS = (126, 272)
POST_W = 10


def wall_tiles():
    tile = painting('bs-shaft-wall').resize(TILE, Image.Resampling.LANCZOS).convert('RGBA')
    tile = toward(tile, (196, 104, 84), 0.12)
    out = Image.new('RGBA', (WIDTH, HEIGHT))
    # each bay between the posts starts its courses at its own height, so no window lines up
    for x, shift in ((POSTS[0] - TILE[0], 0), (POSTS[0], 130), (POSTS[1], 65)):
        for y in range(-shift, HEIGHT, TILE[1]):
            out.alpha_composite(tile, (x, y))

    return out


def guide_post(height):
    # a squared timber, shaded left, the sun's warm edge right, grain running down it
    rng = np.random.default_rng(5)
    tones = [(46, 30, 26), (84, 54, 40), (112, 74, 52), (138, 94, 64), (120, 82, 58), (164, 116, 78)]
    values = np.zeros((height, POST_W, 4))
    values[..., 3] = 255
    for x in range(POST_W):
        values[:, x, :3] = tones[min(len(tones) - 1, x * len(tones) // POST_W)]

    values[:, 0, :3], values[:, -1, :3] = (28, 20, 20), (196, 146, 96)
    for _ in range(height // 3):
        y, x = int(rng.integers(0, height - 6)), int(rng.integers(2, POST_W - 2))
        values[y:y + int(rng.integers(3, 7)), x, :3] = tones[1]

    return picture(values)


def gears():
    found = [image for _, image in pieces(keyed('bs-lift-gears'), join=4)]
    sized = lambda index, size: trimmed(resized(found[index], size / found[index].width))

    return {'wheel': sized(0, 40), 'gear': sized(1, 28), 'small': sized(2, 15)}


def bolted(out, parts):
    # the gears on the posts at uneven heights, so nothing climbs in a rhythm
    for name, post, y in (('wheel', 0, 96), ('small', 1, 210), ('gear', 0, 372), ('wheel', 1, 520),
                          ('small', 0, 610), ('gear', 1, 700)):
        image = parts[name]
        middle = POSTS[post] + POST_W // 2
        out.alpha_composite(image, (middle - image.width // 2, y - image.height // 2))


def terrace_wall():
    out = wall_tiles()
    post = guide_post(HEIGHT)
    for x in POSTS:
        out.alpha_composite(post, (x, 0))

    bolted(out, {name: guard(rimmed(image, AIR['terrace']['sun'], 1, 0.3)) for name, image in gears().items()})
    out = column_ramp(out, (255, 214, 150), 0.14, SOOT, 0.85)
    glow = column_ramp(Image.new('RGBA', out.size, (0, 0, 0, 255)), (0, 0, 0), 0, EMBER, 0.3)
    out = picture(array(out) + array(glow) * [1, 1, 1, 0])

    return guard(fold(out, 64))


if __name__ == '__main__':
    save(terrace_wall(), 'shaft-terrace.png')
    print('shaft-terrace', (WIDTH, HEIGHT))
