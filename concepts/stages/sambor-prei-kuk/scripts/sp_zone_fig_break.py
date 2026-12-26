"""What the Fig Ruin's floor does as it gives way:

    fall-chunk-a..c-0..7    three big pieces of the paving, its mossy lip on them, each turning in eight steps
    fx/fi-ring-0..4         brick dust rolling out along the floor both ways from the hole
    fx/fi-fall-beam         the day that comes in with the hole, wider as it goes down, dust in it

    python3 sp_zone_fig_break.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice, save
from sp_layers_east_light import stepped
from sp_zone_dig_dust import packed, puffs
from sp_zone_fig_draw import CLAY, EARTH, MOSS, blank, dot, looked, only_looking

BACK = 'backdrops/sambor-prei-kuk'
PAVE = [(214, 192, 154), (180, 164, 118), (146, 142, 92), (104, 106, 74)]
EDGE = (32, 36, 40)
TURNS, FINE = 8, 6
SUN = np.array((-0.6, -0.8))
# how long and how deep each is, and how far its two ends lean in
CHUNKS = {'a': (30, 15, 4, 7), 'b': (21, 14, 5, 2), 'c': (25, 11, 2, 6)}


def clod(name):
    """one piece lying as it lay: moss and paving on top, two broken courses of brick under it"""
    long, deep, left, right = CHUNKS[name]
    rng = dice(f'fall-chunk-{name}')
    values = blank(long, deep)
    for y in range(deep):
        share = y / (deep - 1)
        start = round(left * share + rng.uniform(-0.9, 0.9))
        end = long - round(right * share + rng.uniform(-0.9, 0.9))
        for x in range(max(0, start), min(long, end)):
            course = (y - 5) // 5
            joint = y > 4 and ((y - 5) % 5 == 4 or (x + course * 5) % 10 == 0)
            top = MOSS[int(rng.integers(3))] if y < 2 and rng.random() < 0.55 else PAVE[min(3, y // 2 + (rng.random() < 0.25))]
            dot(values, x, y, top if y < 5 else EARTH[2] if joint else CLAY[1 + (x // 10 + course) % 2])

    return values


def turned(values, step):
    """turned by eighths, each pixel the colour most of it lands on, then lit again from the upper left"""
    side = 40
    square = Image.new('RGBA', (side, side))
    square.alpha_composite(Image.fromarray(values, 'RGBA'), ((side - values.shape[1]) // 2, (side - values.shape[0]) // 2))
    fine = square.resize((side * FINE, side * FINE), Image.Resampling.NEAREST).rotate(-45 * step - 12, Image.Resampling.NEAREST)
    out = np.asarray(art.shrunk(fine, height=side)).copy()
    solid = np.pad(out[..., 3] > 0, 2)
    body = solid[2:-2, 2:-2]
    toward = sum(np.roll(solid, (round(-SUN[1] * reach), round(-SUN[0] * reach)), (0, 1)) for reach in (1, 2))[2:-2, 2:-2]
    away = sum(np.roll(solid, (round(SUN[1] * reach), round(SUN[0] * reach)), (0, 1)) for reach in (1, 2))[2:-2, 2:-2]
    lit, shaded = body & (toward < 2), body & (away < 2)
    colours = out[..., :3].astype(float)
    colours[lit] = np.minimum(255, colours[lit] * 1.22 + 10)
    colours[shaded] = colours[shaded] * 0.6 + np.array((34, 56, 66)) * 0.28
    # they go down out of the day, into the shaft's dusk
    out[..., :3] = np.rint(colours * 0.8 + np.array((24, 38, 44)) * 0.2)
    rim = np.zeros_like(solid)
    for across, down in ((1, 0), (0, 1)):
        rim |= np.roll(solid, (down, across), (0, 1)) & ~solid

    out[rim[2:-2, 2:-2]] = (*EDGE, 255)

    return Image.fromarray(out, 'RGBA')


# (puff, how far out from the middle of the hole its near end is, rows sunk into the floor), the last one in front
RINGS = [
    [('splash', 32), ('puff', 60)],
    [('low', 30, 4), ('small', 60)],
    [('settled', 24, 2), ('big', 60)],
    [('low', 40), ('curl', 76)],
    [('settled', 41, 4), ('low', 50, 3)],
]


def rings(half=108, height=32):
    """the same dust the Dig's footings raise, run out along the floor from both lips of the hole"""
    soft = puffs()
    out = {}
    for i, placed in enumerate(RINGS):
        east = packed((half, height), [[(soft[name], *place) for name, *place in placed]])
        ring = Image.new('RGBA', (2 * half, height))
        ring.paste(east, (half, 0))
        ring.paste(east.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (0, 0))
        out[f'fi-ring-{i}'] = ring

    return out


def fall_beam(size=(184, 470), top=66, foot=126):
    width, height = size
    rng = np.random.default_rng(31)
    y, x = np.mgrid[0:height, 0:width].astype(float)
    down = y / height
    wide = top + (foot - top) * down
    across = (x - top / 2 - (width - (top + foot) / 2) * down) / (wide / 2)
    body = np.clip(1.3 - np.abs(across) ** 2 * 1.3, 0, 1)

    streaks = sum(np.sin(across * k + p) for k, p in zip((4.1, 7.3, 11.7), rng.uniform(0, 6, 3))) / 3
    strength = body * (0.7 + 0.3 * streaks) * (1 - down) ** 0.8
    motes = (rng.random((height, width)) > 0.99) & (body > 0.3)

    return stepped(strength + motes * 0.3 * body * (1 - down), [(150, 146, 92), (252, 240, 196)], 0.8).quantize(32).convert('RGB')


def main():
    chunks = {f'fall-chunk-{name}-{step}': turned(clod(name), step) for name in CHUNKS for step in range(TURNS)}
    looked({**{name: image for name, image in chunks.items() if name[-1] in '0123'}, **rings()}, 3)
    if only_looking():
        return

    for name, image in chunks.items():
        art.save(image, f'{BACK}/{name}.png')

    for name, image in rings().items():
        save(image, name, 'fx')

    fall_beam().save(art.GAME / BACK / 'fx/fi-fall-beam.png', optimize=True)


if __name__ == '__main__':
    main()
