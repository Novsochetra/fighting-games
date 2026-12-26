"""What stands behind and before the Drowned Causeway besides its trees, all out of paintings: the broken
gallery in the lake (c-gallery.png), the drowned pillars of the old road going off to the island
(np-cause-mid), the wooded shore (far-shore.png), and the dark leaves in the screen's lower corners
(reeds-front.png)."""
import numpy as np
from PIL import Image

from np_art import MISSION, graded, painting, pieces, trimmed
from np_layers_water_kit import aired, mix
from np_layers_water_things import parts
from np_zone_causeway_air import AIR
from np_zone_causeway_calm import still_water
from np_zone_causeway_painted import GREYED, HONEY, cut, stone, tinted

# (the middle's column, the row of its waterline, the painting's width it is cut at, which of its five
# pillars, how much air lies over it), farthest first. The road goes on behind the far bank: one more, nearer
# still, would stand right behind the peg of the ferry's rope as the last fight is on
PILLARS = [(566, 116, 150, 2, 0.68), (579, 118, 170, 0, 0.66), (597, 120, 210, 3, 0.64), (619, 123, 250, 1, 0.61),
           (648, 128, 320, 0, 0.58), (686, 134, 430, 2, 0.54)]
# the warm haze low over the lake they stand in; the gallery nearer by lies in cooler air
WARM_AIR, COOL_AIR = '#ccc9a8', '#aebfb2'
# a pillar's image in the lake: rows under its foot, how much of its width is left, how much of its colour
IMAGE = [(0, 1, 0.62), (1, 1, 0.56), (2, 0.9, 0.5), (4, 0.72, 0.4), (5, 0.72, 0.36), (8, 0.5, 0.3), (12, 0.3, 0.22)]
# and a tone under the lake's own light, or they would shine out before the nearer, darker island
SHADED = {'pillar': (0.87, 0.88, 0.89), 'gallery': (0.93, 0.93, 0.93)}
# the painter's own water round a pillar's foot, the lake here has its own
RIPPLED = 0.21
# what stands before the road is dark, and no higher than the lowest edge of its path
NEAR = (0.52, 0.66, 0.66)
HIGHEST = 190


def pillar(width, which):
    standing = [piece for piece in parts('cause-mid', width, 2, 6) if piece.height < width * 0.09]
    piece = sorted(standing, key=lambda one: -one.height)[which]
    dry = piece.crop((0, 0, piece.width, round(piece.height * (1 - RIPPLED))))

    return trimmed(tinted(dry, HONEY, GREYED))


def avenue():
    """(piece, its left column, the row of its waterline) of each, farthest first."""
    placed = []
    for middle, line, width, which, share in PILLARS:
        piece = graded(aired(pillar(width, which), WARM_AIR, share, 12), SHADED['pillar'])
        placed.append((piece, middle - piece.width // 2, line))

    return placed


def gallery():
    """Far paler than the quay before it, whose stone it is."""
    return graded(aired(trimmed(stone('c-gallery', 192)), COOL_AIR, 0.54, 24), SHADED['gallery'])


def streaks(canvas, piece, x, line):
    """A small pillar's image: it begins right under the foot and parts into three level streaks."""
    pixels = np.asarray(piece).astype(float)
    foot = pixels[-1, :, 3] > 0
    middle, wide = x + np.flatnonzero(foot).mean(), foot.sum()
    colour = pixels[-3:][pixels[-3:, :, 3] > 0][:, :3].mean(axis=0)
    for down, share, strong in IMAGE:
        half = max(1, round(wide * share / 2))
        tone = mix(still_water(line + down), colour, strong * 0.7)
        left = round(middle) - half + (down > 3)
        canvas.paste((*tone.round().astype(int), 255), (left, line + down, left + half * 2, line + down + 1))


def gap_near(solid, column):
    """The emptiest column within 40 of this one, so the shore is never cut through a crown."""
    near = range(max(0, column - 40), min(solid.shape[1], column + 40))

    return min(near, key=lambda x: (solid[:, x].sum(), abs(x - column)))


def shore(width, share, start=40):
    """About `width` of the painted far shore with only its trees, bushes and kerbs, washed by `share`."""
    strip = painting(str(MISSION / 'chatgpt/far-shore.png'), width=560, colours=32)
    pixels = np.asarray(strip).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    sky = (blue > green - 6) & (blue > red + 14) & (green > 104)
    cloud = (red > 196) & (green > 204) & (blue > 180)
    pixels[sky | cloud] = 0
    pixels[..., :3] = (pixels[..., :3] * np.array((1.0, 0.92, 0.94))).astype(np.uint8)
    solid = pixels[..., 3] > 0
    left = gap_near(solid, start)
    right = gap_near(solid, left + width)

    return aired(trimmed(Image.fromarray(pixels).crop((left, 0, right, strip.height))), AIR, share, 24)


def front():
    """Each clump in a lower corner where the camera rests: on the screen at column - 1.25 camera."""
    reeds, lotus, fern, root, _ = pieces(cut('reeds-front', 256), gap=2)
    out = Image.new('RGBA', (2440, 216))
    for piece, x in ((reeds, 226), (lotus, 744), (root, 1206), (fern, 1240), (lotus, 1972), (reeds, 2000)):
        out.alpha_composite(tinted(piece, NEAR, 0.8), (x, max(HIGHEST, 216 - piece.height)))

    return out
