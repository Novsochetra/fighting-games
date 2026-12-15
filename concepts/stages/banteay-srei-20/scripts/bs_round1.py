"""What Koh Rong's first review marked down, done for Banteay Srei:

    tell-dust-0/1, tell-burst-0/1   the hidden raider's tell, dark and 13 px so it reads on any cover: a
                                    sooty puff with pebbles, kicked 4 px higher in its second frame; the
                                    vault's burst dark-edged and wide
    chain-48 … chain-168           a chain hung from the top of the view down to what it holds
    oil-fire-0..3                  a trough of burning oil: dark glossy oil in a stone gutter, flames
                                    running along it in four frames (its glow is fx `pool-oil`)
"""
import numpy as np
from PIL import Image

from bs_art import array, black_fx, contact, fold, guard, keyed, picture, pieces, resized, save, trimmed

SOOT = (26, 18, 18)
DUST = (66, 48, 42)
LIP = (176, 120, 84)


def puff(seed, width, height, lift):
    # a round sooty puff, dark rim, a dust-brown core lit on its upper right, pebbles under it
    rng = np.random.default_rng(seed)
    values = np.zeros((height + lift, width, 4))
    ys, xs = np.mgrid[0:height, 0:width]
    blobs = [(width * 0.35, height * 0.6, height * 0.42), (width * 0.62, height * 0.5, height * 0.48),
             (width * 0.5, height * 0.3, height * 0.36)]
    inside = np.zeros((height, width), bool)
    for cx, cy, r in blobs:
        inside |= (xs - cx) ** 2 + (ys - cy) ** 2 <= r * r

    edge = inside & ~np.roll(inside, 1, 0) | inside & ~np.roll(inside, -1, 1) | inside & ~np.roll(inside, 1, 1)
    lit = inside & ~np.roll(inside, 1, 0) & (xs > width * 0.45)
    body = np.where(lit[..., None], LIP, np.where(edge[..., None], SOOT, DUST))
    values[:height, :, :3] = body
    values[:height, :, 3] = inside * 255
    for _ in range(4):
        x, y = int(rng.integers(0, width - 1)), height + int(rng.integers(0, lift)) if lift else height - 1
        values[min(y, height + lift - 1), x, :3], values[min(y, height + lift - 1), x, 3] = SOOT, 255

    return picture(values)


def tells():
    # both frames on one 13 x 18 canvas, so the puff visibly jumps 5 px when he kicks
    rest = Image.new('RGBA', (13, 18))
    rest.alpha_composite(puff(1, 13, 10, 0), (0, 8))
    kicked = Image.new('RGBA', (13, 18))
    kicked.alpha_composite(puff(2, 13, 11, 6), (0, 1))
    burst = puff(3, 22, 14, 6)
    wide = Image.new('RGBA', (30, 18))
    wide.alpha_composite(puff(4, 14, 12, 0), (0, 4))
    wide.alpha_composite(puff(5, 16, 14, 0), (13, 2))

    return {'tell-dust-0': rest, 'tell-dust-1': kicked, 'tell-burst-0': burst, 'tell-burst-1': wide}


def chains():
    link = trimmed(resized(pieces(keyed('bs-lift-gears'), join=4)[7][1], 0.1))
    out = {}
    for length in (48, 72, 96, 120, 144, 168):
        chain = Image.new('RGBA', (link.width, length))
        for y in range(length - link.height, -link.height, -link.height):
            chain.alpha_composite(link, (0, y))
        out[f'chain-{length}'] = guard(fold(chain, 12))

    return out


def oil_frames():
    flames = black_fx('bs-fx-firewall').convert('RGBA')
    flames = trimmed(resized(flames, 0.06))
    gutter = np.zeros((7, 48, 4))
    gutter[..., :3], gutter[..., 3] = (120, 66, 52), 255
    gutter[0, :, :3] = (214, 150, 110)
    gutter[1:5, 3:45, :3] = (22, 16, 18)
    gutter[1, 6:42:5, :3] = (120, 96, 90)
    gutter[6, :, :3] = (70, 36, 32)
    base = picture(gutter)
    out = {}
    for frame in range(4):
        x = frame * 11 % max(1, flames.width - 44)
        strip = flames.crop((x, 0, x + 44, flames.height))
        image = Image.new('RGBA', (48, strip.height + 5))
        image.alpha_composite(strip, (2, 0))
        image.alpha_composite(base, (0, strip.height - 2))
        out[f'oil-fire-{frame}'] = guard(fold(image, 32))

    return out


def build():
    # the dust tell is round 2's now (bs_round2.py); only the burst stays from here
    out = {name: image for name, image in tells().items() if name.startswith('tell-burst')}
    out.update(chains())
    out.update(oil_frames())

    return out


if __name__ == '__main__':
    made = build()
    for name, image in made.items():
        save(image, f'dress/{name}.png')
        print(name, image.size)

    contact(list(made.items()), 'round1.png', 4, colour=(176, 120, 90), columns=8)
