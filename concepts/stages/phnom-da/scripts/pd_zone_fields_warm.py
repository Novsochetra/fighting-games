"""Where the camp's fire falls on what stands by it: baked into the pictures,
edge by edge, so the light has a shape and is not only a halo laid over it."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_kit_fields import GRASS
from pd_zone_fields_tools import picture

AMBER = np.array((255, 178, 84), float)
STRAW = np.array((246, 240, 214), float)
WET_LINE = np.array((92, 84, 70), float)


def edges_toward(solid, spot):
    """The pixels whose neighbour on the side of `spot` (x, row) is clear air."""
    height, width = solid.shape
    y, x = np.mgrid[0:height, 0:width]
    padded = np.pad(solid, 1)
    left, right = ~padded[1:-1, :-2], ~padded[1:-1, 2:]
    above, below = ~padded[:-2, 1:-1], ~padded[2:, 1:-1]

    return solid & (((x >= spot[0]) & left) | ((x < spot[0]) & right) | ((y >= spot[1]) & above) | ((y < spot[1]) & below))


def light_on(pixels, spot, reach, body, rim):
    """What a flame at `spot` makes of every pixel within `reach`, and how much of it is seen there: most
    on the edges turned to it, the rest a little."""
    height, width = pixels.shape[:2]
    y, x = np.mgrid[0:height, 0:width]
    near = np.clip(1 - np.hypot(x - spot[0], (y - spot[1]) * 1.2) / reach, 0, 1)
    # in three steps, as the rest of the light is drawn
    near = np.ceil(near * 4) / 4
    # an ink line round a thing takes no light: the colour inside it does
    solid = (pixels[..., 3] > 0) & (pixels[..., :3].max(-1) > 40)
    share = np.where(edges_toward(solid, spot), rim, body) * near * solid
    lit = AMBER * (0.45 + pixels[..., :3].astype(float).mean(-1, keepdims=True) / 235)

    return np.clip(lit, 0, 255), share


def warmed(pixels, spot, reach, body=0.2, rim=0.75):
    """Lit from `spot`, over `reach` pixels: a rim on the edges turned to it, the rest a little."""
    out = pixels.copy()
    lit, share = light_on(pixels, spot, reach, body, rim)
    rgb = out[..., :3].astype(float)
    out[..., :3] = np.clip(rgb + (lit - rgb) * share[..., None], 0, 255).round().astype(np.uint8)

    return out


def skylit(piece, strength=0.5):
    """The pale break low on the left finds the edges turned to it: a thin rim down them, and the ink
    line outside it gone from black to brown."""
    out = np.asarray(piece.convert('RGBA')).astype(float)
    solid = out[..., 3] > 200
    ink = solid & (out[..., :3].max(-1) < 46)
    clear = np.pad(~solid, ((0, 0), (3, 0)), constant_values=True)
    first = solid & clear[:, 2:-1]
    second = solid & ~first & clear[:, 1:-2]
    third = solid & ~first & ~second & clear[:, :-3]
    out[first & ink, :3] = WET_LINE
    lined = np.zeros_like(ink)
    lined[:, 1:] = (first & ink)[:, :-1]
    for where, share in ((first & ~ink, strength), (second & lined & ~ink, strength), (second & ~lined & ~ink, strength * 0.4),
                         (third & ~ink, strength * 0.35)):
        out[where, :3] += (STRAW - out[where, :3]) * share

    return picture(out.round().astype(np.uint8))


def read(name):
    return np.asarray(Image.open(home(f'dress/{name}.png')).convert('RGBA'))


WET_STRAW = np.array((74, 66, 48), float)


def sodden(piece, dry, most=0.5):
    """Straw that has stood in the wet: from row `dry` down it goes dark in three uneven steps, so who
    fights before it is seen against shade and only its dome is pale."""
    out = np.asarray(piece).astype(float)
    height, width = out.shape[:2]
    ragged = np.array([0, 2, 1, 3, 0, 1, 2, 0, 3, 1, 0, 2, 2, 1, 4])[np.arange(width) % 15]
    share = np.clip((np.arange(height)[:, None] + ragged[None] - dry) / max(1, (height - dry) * 0.6), 0, 1)
    share = np.ceil(share * 3) / 3 * most
    out[..., :3] += (WET_STRAW * (0.35 + out[..., :3].mean(-1, keepdims=True) / 170) - out[..., :3]) * (share * (out[..., 3] > 200))[..., None]

    return picture(np.clip(out, 0, 255).round().astype(np.uint8))


def in_the_grass(pixels, reach=3):
    """Its feet stand in the turf: under each a dark mat two rows deep, as what they shade, and before it the
    blades that came up round it, none as tall as its neighbour."""
    feet = np.flatnonzero(pixels[-3, :, 3] > 200)
    random = np.random.default_rng(31)
    height, width = pixels.shape[:2]
    near = np.array([np.abs(feet - column).min() for column in range(width)])
    for column in np.flatnonzero(near <= reach):
        inside = near[column] == 0
        pixels[-2:, column] = (*GRASS[1 if inside else 2].astype(int), 255)
        tall = int(random.choice((1, 2, 2, 3, 4) if inside else (2, 3, 4, 5, 6))) - (near[column] == reach) * 2
        for step in range(max(0, tall) if (column * 7) % 5 else 0):
            tone = int(np.clip(2 + step * 0.8 + random.integers(0, 2), 2, 5))
            pixels[height - 2 - step, column] = (*GRASS[tone].astype(int), 255)

    return pixels


def lit_from_the_break():
    """The sheaf by the rick and the boat on its trestles are the dressing's own, with the sky's light on
    them."""
    return {'fields-sheaf': sodden(picture(read('sheaf')), 8, 0.55),
            'fields-boat-rack': picture(in_the_grass(np.array(skylit(picture(read('boat-trestle'))))))}
