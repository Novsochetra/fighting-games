"""What hangs under and lies on the faces of the ground (`dress/<name>.png`):

    hang-root, -24, -32, -48, -72, -104     pale tap roots, for `'hang'` (the engine takes the tallest that fits)
    hang-fig, -32, -48, -72, -104, -128     the fig's grey air roots
    hang-creep, -24, -32, -48, -72          leafy creepers
    hang-fringe, -24, -32                   a wide ragged skirt of roots and leaves, 44 w across
    fall-24, -32, -48 (fall-dry, fall-fig) creepers falling over a lip down its face
    wall-crack-a..d, wall-root-a..d, wall-fern-a..c, wall-moss-a..b    flat on a face
    wall-niche-<zone>, wall-drain, wall-leaf-niche, wall-gallery

    python3 sp_dress_wall.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import clean, dice, folded, main, piece, sized, toned, trimmed
from sp_hang_roots import build as hang_roots
from sp_roots import DRY, FIG_ROOT, LEAF, ROOT, RUST_ROOT, creepers, dot, fringe, strand

CRACK = (34, 30, 36)


def crack(name, width, height, sideways=False):
    rng = dice(name)
    values = np.zeros((height, width, 4), np.uint8)
    x = width / 2
    for y in range(height):
        wide = 2 if height * 0.15 < y < height * 0.55 else 1
        for i in range(wide):
            dot(values, int(x) + i, y, CRACK)

        dot(values, int(x) + wide, y, (186, 124, 84)) if rng.random() < 0.35 else None
        x = min(max(2, x + int(rng.integers(-1, 2)) * (2 if y % 5 == 0 else 1)), width - 4)
        if rng.random() < 0.12:
            side = int(rng.choice([-1, 1]))
            for reach in range(1, int(rng.integers(3, 7))):
                dot(values, int(x) + side * reach, y + reach // 2, CRACK)

    out = Image.fromarray(values, 'RGBA')

    return out.rotate(90, expand=True) if sideways else out


def wall_root(name, width, height, tones, stems=4, thick=3):
    # roots that come over the lip together and spread as they go down, each edge in its own shade
    rng = dice(name)
    values = np.zeros((height, width, 4), np.uint8)
    for i in range(stems):
        side = (i + 0.5) / stems * 2 - 1
        long = int(height * (1 - 0.35 * abs(side)) * rng.uniform(0.75, 1.0))
        strand(values, rng, width / 2 + side * width * 0.16, 0, long, thick, tones, 0.75, 0.08, side * 0.75)

    return trimmed(Image.fromarray(values, 'RGBA'))


def moss(name, width, height, tones):
    rng = dice(name)
    values = np.zeros((height, width, 4), np.uint8)
    for x in range(width):
        deep = int(height * (1 - abs(2 * x / width - 1) ** 2) * rng.uniform(0.45, 1.0))
        for y in range(deep):
            if rng.random() < 0.92 - 0.6 * y / height:
                dot(values, x, y, tones[0 if y < 1 else 1 if rng.random() < 0.65 else 2])

    return Image.fromarray(values, 'RGBA')


NICHE = """
....FFFFFFFFFFFF....
..FFfffffffffffFFs..
.FfffSSSSSSSSSSffFs.
FfffSddddddddddSffFs
FffSddddddddddddSffs
FffSddddddddddddSffs
FffSdddddddddddmSffs
FffSddddddddddmmSffs
FffSdddddwdddmmmSffs
FffSddwddowdmmmmSffs
FffSdwodowodmwmmSffs
FffSmoyomoymmowmSffs
FffSmyympyymmyomSffs
FffSmppmppmmmppmSffs
FffSmppmppmmmppmSffs
FffLLLLLLLLLLLLLLffs
FLLllllllllllllllLLs
ssssssssssssssssssss
"""

# the niche's own rim is its zone's stone; `d` its dark, `m` the wall the candles light
STONES = {
    'moat': [(196, 186, 156), (150, 142, 120), (84, 88, 84)],
    'fig': [(188, 116, 78), (146, 82, 58), (78, 58, 54)],
    'dig': [(164, 104, 70), (120, 72, 52), (62, 48, 46)],
    'ravine': [(192, 128, 84), (150, 90, 60), (84, 60, 56)],
}


def niche(stone):
    light, middle, dark = STONES[stone]

    return picture(NICHE, {'F': light, 'f': middle, 's': dark, 'S': dark, 'd': (38, 34, 40), 'm': (112, 62, 38), 'w': (255, 244, 190),
                           'o': (255, 176, 66), 'y': (240, 214, 150), 'p': (222, 204, 164), 'L': light, 'l': middle})


def opaque(name, box, height, *, light=0.9, sat=0.8):
    image = art.painting(name).crop(box).convert('RGBA')

    return folded(clean(sized(toned(image, sat, light), height=height)))


DRAIN = """
LLLLLLLLLLLLLL
LllllllllllllS
LlSSSSSSSSSSlS
LlSddddddddSlS
LlSddddddddLlS
LlSdddddddwLlS
LlSddddddwwLlS
LLLLLLLLLLLLLS
SllllllllllllS
.SSSStwtwtSSS.
.....twttt....
.....tttwt....
......ttt.....
......twt.....
.......tt.....
......tt......
.......t......
"""


def picture(lines, colours):
    lines = lines.strip('\n').split('\n')
    values = np.zeros((len(lines), len(lines[0]), 4), np.uint8)
    for y, line in enumerate(lines):
        for x, mark in enumerate(line):
            if mark != '.':
                dot(values, x, y, colours[mark])

    return Image.fromarray(values, 'RGBA')


def drain():
    # a stone mouth in the face with a green stain under it
    return picture(DRAIN, {'L': (178, 172, 148), 'l': (138, 134, 116), 'S': (74, 82, 80), 'd': (34, 38, 44), 'w': (92, 116, 96), 't': (66, 88, 72)})


FAMILIES = {
    'hang-creep': (creepers, LEAF, [24, 32, 48, 72], {}),
    'fall': (creepers, LEAF, [24, 32, 48], dict(width=18, strands=3)),
    'fall-dry': (creepers, DRY, [24, 32, 48], dict(width=18, strands=3, stem=(120, 90, 58))),
}


def build():
    out = hang_roots()
    for family, (make, tones, lengths, look) in FAMILIES.items():
        for length in lengths:
            name = f'{family}-{length}' if family.startswith('fall') or length != lengths[-1] else family
            out[name] = make(f'{family}-{length}', length, tones, **look)

    for name, length in (('hang-fringe-24', 24), ('hang-fringe-32', 32), ('hang-fringe', 48)):
        out[name] = fringe(name, length)

    for name, width, height in (('a', 9, 26), ('b', 11, 38), ('c', 8, 16), ('d', 10, 30)):
        out[f'wall-crack-{name}'] = crack(f'crack-{name}', width, height, name == 'd')

    for name, width, height, tones in (('a', 34, 26, ROOT), ('b', 34, 36, FIG_ROOT), ('c', 40, 20, RUST_ROOT), ('d', 40, 52, FIG_ROOT)):
        out[f'wall-root-{name}'] = wall_root(f'wall-root-{name}', width, height, tones)

    for name, width, height in (('a', 26, 7), ('b', 40, 10)):
        out[f'wall-moss-{name}'] = moss(f'moss-{name}', width, height, [(150, 148, 78), (104, 110, 60), (66, 80, 58)])

    fern = ('sp-tile-fig-dress-r2b', (576, 140, 743, 324), 'fi')
    out['wall-fern-a'] = piece(*fern, height=13, whole=True)
    out['wall-fern-b'] = piece(*fern, height=17, flip=True, whole=True)
    out['wall-fern-c'] = piece('sp-tile-forest-dress-r2', (511, 512, 637, 677), 'fo', height=14, whole=True)
    out.update({f'wall-niche-{stone}': niche(stone) for stone in STONES})
    out['wall-drain'] = drain()
    out['wall-leaf-niche'] = opaque('sp-shaft-dig-r2b', (296, 417, 474, 596), 24)
    out['wall-gallery'] = opaque('sp-shaft-dig-r2b', (228, 958, 548, 1300), 44)

    return out


if __name__ == '__main__':
    main(build, 'dress-wall')
