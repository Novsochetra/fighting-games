"""Stonework for the hill's backdrops, laid block by block from the painted quarry wall so a face
can be any width and step where it likes without a repeat, and the grass that hangs over its ledges."""

import numpy as np
from PIL import Image

from pd_art import graded, painting
from pd_hill_kit import HEIGHT, flipped, picture_of, rgba

PAINTED = 176
# the mortar rows between the courses of `shaft-quarry` and its second seed, painted 176 wide
COURSES = {
    'shaft-quarry': [(143, 159), (159, 174), (174, 189), (189, 205), (205, 220), (220, 235)],
    'shaft-quarry-b': [(153, 169), (169, 185), (185, 201), (201, 217), (217, 233)],
}
NICHES = {'shaft-quarry': (68, 110, 174), 'shaft-quarry-b': (66, 110, 185)}
RIGHT_ENDS = {'shaft-quarry': 175, 'shaft-quarry-b': 150}


def joints(band):
    """Columns of upright mortar in one course: dark from top to bottom."""
    light = band.mean(0)
    dark = light < np.median(light) * 0.55

    return [x for x in range(1, len(light) - 1) if dark[x] and light[x] == light[x - 1:x + 2].min()]


def quarry_blocks(width=PAINTED, light=62):
    """Every whole painted laterite block without its mortar, all as tall and as bright, the wall
    painted `width` across; and how tall a course of them is."""
    scale = width / PAINTED
    tall = round(15 * scale) - 1
    blocks = []
    for name, courses in COURSES.items():
        wall = painting(name, width, keyed=False)
        grey = np.asarray(wall.convert('L')).astype(float)
        from_x, to_x, niche_top = (edge * scale for edge in NICHES[name])
        for top, foot in [(round(upper * scale), round(lower * scale)) for upper, lower in courses]:
            edges = joints(grey[top + 2:foot - 1])
            for left, right in zip(edges, edges[1:]):
                in_niche = top >= niche_top and left < to_x and right > from_x
                fits = 11 * scale <= right - left <= 40 * scale
                if not fits or right > RIGHT_ENDS[name] * scale or in_niche:
                    continue

                block = wall.crop((left + 1, top + 1, right, top + 1 + tall))
                mean = np.asarray(block.convert('L')).mean()
                blocks.append(without_violet(graded(block, (light / mean,) * 3)))

    return blocks, tall + 1


def without_violet(block):
    pixels = rgba(block)
    pixels[..., 2] = np.minimum(pixels[..., 2], pixels[..., 1] * 1.05)

    return picture_of(pixels)


def tops_of(benches, width):
    """The row each column's stone starts at, from `(left, right, top)` benches."""
    tops = np.full(width, HEIGHT)
    for left, right, top in benches:
        tops[max(left, 0):right] = np.minimum(tops[max(left, 0):right], top)

    return tops


def lay(scene, piece, x, top):
    if top < 0:
        piece, top = piece.crop((0, -top, piece.width, piece.height)), 0
    if piece.height > 0 and x < scene.width:
        scene.alpha_composite(piece, (int(x), int(top)))


def grass_strip(width=250, name='tile-terrace-fringe', rows=(74, 176)):
    """The grass of a painted ledge, its blades hanging: only what is green."""
    ledge = painting(name, width)
    scale = width / 1368
    pixels = np.asarray(ledge.crop((0, round(rows[0] * scale), width, round(rows[1] * scale)))).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    leaf = (green >= red + 2) & (green + 6 >= blue) | (red + green + blue < 130) & (green >= red - 4)
    pixels[~leaf] = 0

    return Image.fromarray(pixels)


def grassed(scene, benches, strip, rng, over=3):
    """Grass along every bench's top, `over` rows of it above the ledge, no two runs alike."""
    for left, right, top in benches:
        x = max(left - 1, 0)
        while x < min(right + 1, scene.width):
            run = min(rng.randint(28, 70), right + 1 - x)
            start = rng.randint(0, strip.width - run)
            tuft = strip.crop((start, 0, start + run, strip.height))
            lay(scene, flipped(tuft) if rng.random() < 0.5 else tuft, x, top - over)
            x += run

    return scene


VINE = ((58, 74, 42), (84, 104, 50), (118, 138, 66))


def vines(scene, spots, rng, colours=VINE):
    """Strands with a leaf every few rows, hung from `(x, top, length)`."""
    pixels = np.asarray(scene).copy()
    for x, top, length in spots:
        column = x
        for y in range(top, min(top + length, scene.height)):
            column += rng.choice((-1, 0, 0, 0, 0, 1)) if y % 3 == 0 else 0
            if not 1 <= column < scene.width - 2:
                break

            pixels[y, column] = (*colours[0], 255)
            if y % 3 == 0:
                side = rng.choice((-1, 1))
                pixels[y, column + side] = (*rng.choice(colours[1:]), 255)
                pixels[y + 1 if y + 1 < scene.height else y, column + side] = (*colours[1], 255)

    scene.paste(Image.fromarray(pixels))

    return scene
