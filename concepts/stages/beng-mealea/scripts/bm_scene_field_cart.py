"""The raiders' cart at the brink of the library's terrace. Its load is the temple's own stone, cool and mossy as the
walls it was sawn out of, so it stands apart from the honey timber that carries it and the derrick that filled it."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, onto, palette_of
from bm_kit_matter import ramp
from bm_scene_field_rope import cord, knot, loose, roped
from bm_scene_field_tones import in_tones, lightness, stretched

# the block cart every zone may have, without its pole; the rows its load lies in and the ropes across that
WIDTH, LOAD, ROPES = 48, 23, ((13, 18), (36, 41))
# where each stone's back edge is, and where the rope that holds it goes: over that, down its face, round the bed
WAYS = (((19, 3), (15, 4), (13, 14), (14, 25)), ((34, 9), (38, 10), (39, 17), (38, 25)))
STONE = ramp('#16322b', '#27504b', '#3b6a60', '#55857a', '#7ba08a', '#a8bd9a', '#d3d9ae', '#f0ecc6')


def cart():
    pixels = np.asarray(Image.open(home_of(BACKDROPS / 'dress/hide-block-cart.png')).convert('RGBA')).copy()[:, :WIDTH]
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    column = np.arange(WIDTH)[None]
    rope = np.logical_or.reduce([(column >= left) & (column < right) for left, right in ROPES])
    moss = (green > red + 12) & (green > blue + 40)
    stone = (np.arange(len(pixels))[:, None] < LOAD) & ~rope & ~moss & (pixels[..., 3] > 250)
    pixels[stone, :3] = in_tones(stretched(lightness(pixels), 24, 246), STONE)[stone]
    # the stone goes on where the painting had its own ropes
    for left, right in ROPES:
        for x in range(left, right):
            pixels[:30, x] = pixels[:30, 2 * left - 1 - x]

    # the cart's bed ends where its pole was
    pixels[24:29, WIDTH - 1, :3] = pixels[24, 0, :3]
    out = Image.fromarray(pixels)
    tones = np.full(pixels.shape[:2], np.nan)
    for way in WAYS:
        cord(tones, way)
        knot(tones, way[-1][0] - 1, way[-1][1] - 1)
        loose(tones, way[-1][0] + 3, way[-1][1] + 1, 5)

    out.alpha_composite(roped(tones))

    return onto(out, palette_of([out], 32))


CART = {'field-cart': cart}
