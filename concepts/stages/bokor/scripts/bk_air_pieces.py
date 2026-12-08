"""Pieces of Bokor's air and water laid as dressing or layers (the VFX pass): the cistern's still
water, the iron chain a catwalk hangs from, a patch of mist on the gully's floor, grass tufts in two
poses to sway, and the wisps of fog crawling over the roof's tiles.
"""
import numpy as np
from PIL import Image

from bk_cut import WIDE, array, fold, glow, light_pieces, painting, picture, resized, trimmed

IRON = [(28, 44, 48), (43, 65, 70), (63, 91, 95)]
FOG = (226, 234, 232)


def chain(height=160):
    values = np.zeros((height, 3, 4))
    for y in range(height):
        link = (y // 3) % 2
        values[y, 1, :3] = IRON[1 + link]
        values[y, 0 if link else 2, :3] = IRON[2 if link else 0]
        values[y, :, 3] = 255
        if link:
            values[y, 2, 3] = 0
        else:
            values[y, 0, 3] = 0

    return picture(values)


def cistern_water(phase, width=128, depth=14):
    rng = np.random.default_rng(3)
    values = np.zeros((depth, width, 4))
    values[..., :3] = (36, 70, 78)
    values[..., 3] = 170
    values[1:3, :, :3] = (63, 104, 110)
    values[0, :, :3] = (150, 196, 194)
    values[0, :, 3] = 230
    for x in range(phase * 5, width, 11):
        values[0, x:x + 4, :3] = (220, 240, 236)

    for x in rng.integers(0, width, 10):
        values[int(rng.integers(5, depth)), x:x + 3, :3] = (52, 94, 100)

    return picture(values)


def mist_patch():
    puff = max(light_pieces('bk-fx-fog-wisps', 0.3), key=lambda piece: piece.width * piece.height)
    values = array(puff.convert('RGBA'))
    cover = values[..., :3].max(axis=2) * 0.55
    out = np.dstack([np.broadcast_to(np.array(FOG, float), values[..., :3].shape), cover])

    return resized(picture(out), size=(64, 18))


def tufts():
    from bk_dress import finished, found, sized

    tuft = sized(found('bk-tile-heath-dress')[0], ('h', 10))
    values = np.asarray(tuft).copy()
    swayed = np.zeros_like(values)
    for y in range(values.shape[0]):
        lean = (values.shape[0] - y) // 5
        swayed[y] = np.roll(values[y], lean, axis=0)

    return {'tuft-0': finished(tuft), 'tuft-1': finished(Image.fromarray(swayed, 'RGBA'))}


def wisps():
    long_ones = sorted(light_pieces('bk-fx-fog-wisps', 0.3), key=lambda piece: piece.width, reverse=True)[:2]
    out = Image.new('RGBA', (1536, 216))
    for i, wisp in enumerate(long_ones * 3):
        values = array(wisp.convert('RGBA'))
        cover = values[..., :3].max(axis=2) * 0.25
        pale = picture(np.dstack([np.broadcast_to(np.array(FOG, float), values[..., :3].shape), cover]))
        out.alpha_composite(pale, (40 + i * 250, 176 - pale.height // 2 + (i % 2) * 8))

    return out


def pieces():
    # chains in several lengths: a hanger takes the longest that ends clear of what is under it
    chains = {f'chain-{length}': chain(length) for length in (48, 72, 96, 120, 144, 168)}

    return {**chains, 'mist-patch': mist_patch(), **tufts()}
