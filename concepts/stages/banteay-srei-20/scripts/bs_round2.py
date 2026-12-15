"""Round 2's smaller fixes (concepts/stages/banteay-srei-20/quality/round-1.md):

    terrace-far        the sage haze behind its palms was a flat pale cut-out: now a warm haze a few
                       steps under the gold sky, its top edge dithered away into the sky
    dress/seam-pilaster   a carved pilaster set into the road's face where the moat's laterite meets
                       the wall's block (moat offset 1302), so the change of stone has a reason
    tell-dust-0/1      the hidden raider's tell: light dust, dithered, rising (it read as hair)
    fx/shaft-red       a shaft of red dawn through the gate passage onto its paving
    dress/basket-out   the fire basket gone out: coals smoking, no flame (the court after the king)
    doors/koh-rong-out-dawn   Koh Rong's storehouse (the entry, turned round) warmed out of its
                       moonlight into the red dawn, the sun's rim on its right edges
    dress/hide-crates-terrace   a raiders' crate stack for the terraces' first cover, in place of the
                       offering shrine (nothing holy is hidden behind)
    kit-bs-moat/wall/terrace   the curved crack of two face cells (their second course) filled in:
                       laid in a course it repeated on block after block
"""
import numpy as np
from PIL import Image

from bs_art import BAYER, array, dithered_alpha, fold, guard, picture, rimmed, save, toward
from bs_cut import OUT
from bs_fx import light
from bs_pillar import pillar, ramp

HAZE = (204, 142, 98)


def warm_backing(image, rows=10):
    values = array(image.convert('RGBA'))
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    solid = values[..., 3] > 0
    sage = solid & (green >= red * 0.92) & (np.abs(red - blue) < 70)
    values[sage, :3] = values[sage, :3] * 0.25 + np.array(HAZE) * 0.75
    # the backing's top rows thin out in the ordered dither, so it melts into the sky
    tops = np.argmax(solid, axis=0)
    height, width = solid.shape
    ys = np.arange(height)[:, None]
    depth = (ys - tops[None, :]) / rows
    threshold = BAYER[ys % 4, np.arange(width)[None, :] % 4]
    gone = sage & (depth < 1) & (threshold > depth)
    values[gone] = 0

    return picture(values)


def seam_pilaster():
    # the road face's own rose stone, a pilaster down from the walk line past the screen's foot
    slab = Image.open(OUT / 'decks' / 'bsLintel48.png').convert('RGBA')

    return pillar(12, 70, ramp(slab), seed=7)


def puff(seed, width, height):
    # a loose dust cloud lit from the upper right: light tan, dithered, densest at its foot
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:height, 0:width]
    cover = np.zeros((height, width))
    for _ in range(5):
        cx, cy = rng.uniform(width * 0.25, width * 0.75), rng.uniform(height * 0.35, height * 0.85)
        r = rng.uniform(height * 0.22, height * 0.38)
        cover = np.maximum(cover, np.clip(1 - np.hypot(xs - cx, ys - cy) / r, 0, 1))

    colour = np.where((xs > width * 0.5)[..., None], (232, 196, 150), (176, 140, 110))
    values = np.dstack([colour, np.clip(cover * 1.6, 0, 1) * 210])

    return dithered_alpha(picture(values), levels=(0, 120, 210))


def tells():
    # rest: a low puff at the cover's top; kicked: the puff risen 6 px, thinner, grit under it
    rest = Image.new('RGBA', (13, 18))
    rest.alpha_composite(puff(1, 13, 10), (0, 8))
    kicked = Image.new('RGBA', (13, 18))
    kicked.alpha_composite(puff(2, 13, 11), (0, 2))
    values = array(kicked)
    for x in (3, 7, 10):
        values[15 + x % 3, x] = (150, 116, 92, 255)

    return {'tell-dust-0': rest, 'tell-dust-1': picture(values)}


def shaft_red(width=64, height=118):
    ys, xs = np.mgrid[0:height, 0:width]
    down = ys / (height - 1)
    middle = width * 0.78 - 0.3 * ys
    half = 4 + down * width * 0.3
    across = np.clip(1 - np.abs(xs - middle) / half, 0, 1)

    return light(across ** 0.9 * (0.2 + 0.8 * down), (255, 104, 70), 0.6)


def basket_out():
    # the basket's own picture with its flame rows burnt down to smoking coals
    basket = array(Image.open(OUT / 'dress' / 'basket-0.png').convert('RGBA'))
    hot = (basket[..., 0] > 200) & (basket[..., 1] > 90) & (basket[..., 3] > 0)
    rows = np.nonzero(hot.any(axis=1))[0]
    top = int(rows.max()) - 1 if len(rows) else 0
    basket[:top] = 0
    coals = hot & (np.arange(basket.shape[0])[:, None] >= top)
    basket[coals, :3] = (150, 52, 30)

    return guard(fold(picture(basket), 24))


def dawn_door():
    door = Image.open(OUT.parents[1] / 'sprites/props/doors/koh-rong-out.png').convert('RGBA')
    values = array(door)
    lightness = values[..., :3].mean(axis=2, keepdims=True) / 255
    dawn = np.array((255, 170, 120)) * (0.35 + 0.75 * lightness)
    values[..., :3] = values[..., :3] * 0.55 + dawn * 0.45

    return guard(rimmed(picture(values), (255, 186, 120), 1, 0.45))


def terrace_crates():
    from bs_covers import cover

    crate = cover('bs-breakables-crates', 0, 44, 'terrace')

    return guard(toward(crate, (150, 94, 66), 0.3))


def filled_cracks(kit, cells=((3, 1), (6, 1))):
    # each dark crack pixel inside the cell takes the mean of its uncracked neighbours, pass by pass
    values = array(kit.convert('RGBA'))
    for column, row in cells:
        box = values[row * 16 + 2:row * 16 + 14, column * 16 + 2:column * 16 + 14]
        lightness = box[..., :3].mean(axis=2)
        crack = lightness < np.median(lightness) * 0.72
        for _ in range(8):
            for y, x in zip(*np.nonzero(crack)):
                near = [(y + dy, x + dx) for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0))
                        if 0 <= y + dy < 12 and 0 <= x + dx < 12 and not crack[y + dy, x + dx]]
                if near:
                    box[y, x, :3] = np.mean([box[ny, nx, :3] for ny, nx in near], axis=0)
                    crack[y, x] = False

    return picture(values)


if __name__ == '__main__':
    from bs_layers_inner import terrace_layers

    for kit in ('bs-moat', 'bs-wall', 'bs-terrace'):
        save(filled_cracks(Image.open(OUT / f'kit-{kit}.png')), f'kit-{kit}.png')

    save(guard(fold(warm_backing(terrace_layers()['terrace-far']), 40)), 'terrace-far.png')
    save(seam_pilaster(), 'dress/seam-pilaster.png')
    for name, image in tells().items():
        save(image, f'dress/{name}.png')

    save(shaft_red(), 'fx/shaft-red.png')
    save(basket_out(), 'dress/basket-out.png')
    save(terrace_crates(), 'dress/hide-crates-terrace.png')
    save(dawn_door(), '../../sprites/props/doors/koh-rong-out-dawn.png')
    print('terrace-far, seam-pilaster, tell-dust-0/1, fx/shaft-red, basket-out')
