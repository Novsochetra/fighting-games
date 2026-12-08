"""Koh Ker's light and air laid as dressing: the midday sun's short teal shadows and contact
shadows, the lanterns' amber pools and halos, incense smoke, stone dust puffs and the road's
dapples.
Writes `out/dress/` and `review/light-pieces.png`.
"""
import numpy as np
from PIL import Image, ImageDraw

from kk_dress import OUT, REVIEW, contact
from kk_ramps import RAMPS, rgb
from kk_under import SHADE

AMBER = rgb('#ffb85c')
DUST = rgb('#e8dcc0')
SMOKE = rgb('#f0ece0')
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16

def wisp(seed, tall=14, wide=7, colour=SMOKE):
    # pale smoke rising from an incense pot: thick at its foot, thinning to nothing at its top
    rng = np.random.default_rng(seed)
    out = np.zeros((tall, wide, 4), np.uint8)
    x = wide // 2
    for y in range(tall - 1, -1, -1):
        x = int(np.clip(x + rng.choice((-1, 0, 0, 1)), 1, wide - 2))
        share = 1 - y / tall
        out[y, x] = (*colour, int(190 * (1 - share) + 30))
        if share < 0.6:
            out[y, x + 1] = (*colour, int(110 * (1 - share)))

    return Image.fromarray(out, 'RGBA')


def shade(width, tall=12, slant=6, alpha=135):
    # the short shadow hard midday sun on the upper left throws down to the right of a thing
    out = np.zeros((tall, width + slant, 4), np.uint8)
    for y in range(tall):
        shift = round(slant * (y + 1) / tall)
        out[y, shift:shift + width, :3] = SHADE
        out[y, shift:shift + width, 3] = int(alpha * (1 - y / tall) ** 0.8)

    return Image.fromarray(out, 'RGBA')


def contact_shadow(width, alpha=165):
    out = Image.new('RGBA', (width, 3))
    draw = ImageDraw.Draw(out)
    draw.line((2, 0, width - 3, 0), fill=(*SHADE, alpha // 2))
    draw.line((0, 1, width - 1, 1), fill=(*SHADE, alpha))
    draw.line((2, 2, width - 3, 2), fill=(*SHADE, alpha // 2))

    return out


def glow(width, height, colour, peak):
    # a soft pool or halo of one colour: strongest in its middle, gone at its edge
    ys, xs = np.mgrid[0:height, 0:width]
    fall = np.clip(1 - ((xs - (width - 1) / 2) / (width / 2)) ** 2 - ((ys - (height - 1) / 2) / (height / 2)) ** 2, 0, 1)
    out = np.zeros((height, width, 4), np.uint8)
    out[..., :3] = colour
    out[..., 3] = (fall ** 0.8 * peak).astype(np.uint8)

    return Image.fromarray(out, 'RGBA')


def puff(frame, seed=5, size=(22, 16)):
    # stone dust: a small dense puff that grows, lifts and thins over four frames; round lobes in
    # three flat strengths, its edge broken by loose specks (no screen-door pattern)
    rng = np.random.default_rng(seed)
    strength = np.zeros((size[1], size[0]))
    ys, xs = np.mgrid[0:size[1], 0:size[0]]
    grow = 0.5 + 0.2 * frame
    for _ in range(6):
        cx = size[0] / 2 + rng.uniform(-0.22, 0.22) * size[0] * grow
        cy = size[1] - 4 - rng.uniform(0, 0.45) * size[1] * grow - frame * 1.5
        radius = rng.uniform(2.2, 3.6) * grow * 1.5
        distance = np.sqrt((xs - cx) ** 2 + ((ys - cy) * 1.25) ** 2) / radius
        strength = np.maximum(strength, np.clip(1.15 - distance, 0, 1))
    levels = np.select([strength > 0.6, strength > 0.3, strength > 0.05], [1.0, 0.65, 0.35], 0)
    specks = (strength > 0) & (strength <= 0.3) & (rng.random(strength.shape) < 0.35 + 0.1 * frame)
    levels[specks] = 0
    out = np.zeros((size[1], size[0], 4), np.uint8)
    out[..., :3] = DUST
    out[..., 3] = (levels * (215 - 45 * frame)).astype(np.uint8)

    return Image.fromarray(out, 'RGBA')


def dapple(width, height=5, peak=120):
    # sun through the leaves on the ground: a soft pale-gold patch, broken at its edge
    patch = np.asarray(glow(width, height, rgb(RAMPS['light'][1]), peak)).copy()
    ys, xs = np.mgrid[0:height, 0:width]
    patch[(BAYER[ys % 4, xs % 4] > 0.7) & (patch[..., 3] < peak * 0.5), 3] = 0

    return Image.fromarray(patch, 'RGBA')


def main():
    made = {'incense-0': wisp(1), 'incense-1': wisp(2), 'incense-2': wisp(3),
            'pool-amber': glow(52, 12, AMBER, 160), 'halo-amber': glow(26, 26, AMBER, 125)}
    made.update({f'shade-{width}': shade(width) for width in (16, 32, 48, 64, 96)})
    made.update({f'contact-{width}': contact_shadow(width) for width in (16, 24, 32, 48)})
    made.update({f'dust-{i}': puff(i) for i in range(4)})
    made.update({'dapple-a': dapple(30), 'dapple-b': dapple(22, 4), 'dapple-c': dapple(14, 3, 140)})
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')

    contact(made, scale=4, width=1500).save(REVIEW / 'light-pieces.png')
    print({name: piece.size for name, piece in made.items()})


if __name__ == '__main__':
    main()
