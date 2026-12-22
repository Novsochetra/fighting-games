"""The moat's water in front of whoever wades it, one picture to each stretch of shallows, laid at the
world's own pace so what stands in it is given back where it stands:

    fx/mo-wade-moat.png       from the landing's bank to the court's: dark under the arches and the
                              culvert, their piers given back in broken brick-red streaks, the openings
                              in pale ones, the culvert lamp's warmth in long orange dashes; what stands
                              in it wet along the waterline
    fx/mo-wade-deep.png       a second thickness of it over the foot of the shell's quay
    fx/mo-shell-stands.png    what the tower shell gives back while it stands, over that
    fx/mo-shell-shade.png     the shade it throws over the open water to its right while it stands
    fx/mo-shell-lies.png      and once it lies there as a bridge, with the foam along it and its sunk bricks
    fx/mo-wade-marsh.png      the marsh under the boardwalk
    fx/mo-wade-*-mend.png     one row of either, laid whole over the pool's own ruled line
    fx/mo-shore-foot-*.png    the water over the sills of the shell's two shores, mud and ripples round them
    dress/mo-walk-shade.png   the dark under the boardwalk
    fx/mo-wade-ripple.png     a few loose ripples and glints that drift over all of them
    fx/mo-deck-shade.png      the causeway's shade on whoever is under it, thin and soft at its ends
    fx/mo-arch-light-*.png    the light the water throws up into the arches: two pictures that swell in turn
    fx/mo-vault-light-*.png   and on the culvert's back wall, long and soft

Each stretch runs on behind the stones of its banks (`mo-bank-*`, sp_zone_moat_quay.py).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_water.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_lib import GAME, WATER, arch_mask, own_palette, rgb, save, stored
from sp_zone_moat_mirror import HEIGHT, MUD, body, given_back, shore_foot, sky_in_it

# rows over the water's top where stone standing in it is wet
OVER = 3
# the spans of shallows, from the zone's left wall, and what stands over each: piers (dark) and
# openings (light) as [from, to, kind], and lamps as their x
MOAT = dict(span=(130, 770), stands=[
    (130, 153, 'pier'), (153, 189, 'under'), (189, 202, 'pier'), (202, 238, 'under'), (238, 251, 'pier'),
    (251, 287, 'under'), (287, 300, 'pier'), (332, 364, 'heap'), (364, 396, 'pier'),
    (428, 444, 'pier'), (444, 572, 'vault'), (572, 588, 'pier'), (588, 621, 'quay'), (752, 770, 'heap'),
], clear=[(300, 332), (396, 428), (622, 752)], lamps=[511])
MARSH = dict(span=(1010, 1092), stands=[(1010, 1036, 'heap'), (1036, 1068, 'under'), (1068, 1092, 'heap')], clear=[], lamps=[])
STANDS_IN_IT = {'pier', 'heap', 'quay'}


def surface(values, rng):
    """its top: a broken pale line that rises and falls a row, never a ruled one"""
    width = values.shape[1]
    x = int(rng.integers(0, 5))
    while x < width:
        length = int(rng.integers(2, 11))
        row = int(rng.integers(0, 2))
        tone = WATER[7] if rng.random() < 0.45 else WATER[6]
        values[row, x:x + length, :3] = rgb(tone)
        values[row + 1, x + 1:x + length - 1, :3] = rgb(WATER[4])
        x += length + int(rng.integers(3, 16))


def tapering(values, rng, tones, whole, thins, rows=(4, HEIGHT)):
    """broken streaks of `tones`, close together within `whole`, fewer and shorter over `thins` px past it, so
    they end on no line; the water shows between them"""
    left, right = whole
    for row in range(*rows):
        x = left - thins + int(rng.integers(0, 5))
        while x < right + thins:
            past = max(left - x, x - right, 0) / thins
            length = int(rng.integers(3, 12)) if past == 0 else int(rng.integers(2, 6))
            if rng.random() > 0.3 + past * 0.6 + (row / HEIGHT) * 0.3:
                part = values[row, max(0, x):max(0, x + length)]
                part[:] = (*rgb(tones[0 if rng.random() < 0.65 else 1 + row % 2]), 255)

            x += length + int(rng.integers(2, 6))


BRICK_BACK = ['#5c302f', '#492c2f', '#733c34']
# lying, it shows the water its shaded side
DARK_BACK = ['#3a2a30', '#2b3e47', '#5c302f']
# what the shell gives back is laid from here, over the stretch's own picture: x of its left edge, its width
STANDS_FROM, STANDS_WIDE, LIES_FROM, LIES_WIDE = 572, 74, 604, 172


DEEP_FROM, DEEP_WIDE = 596, 48


def deep(whole):
    """the same water once more over the quay's foot, whose edge showed through as a ruled line: whole in the
    middle, thinned out pixel by pixel to its ends and its top"""
    rng = np.random.default_rng(2)
    left = DEEP_FROM - MOAT['span'][0]
    values = whole[:, left:left + DEEP_WIDE].copy()
    for y in range(values.shape[0]):
        for x in range(DEEP_WIDE):
            share = min(1, min(x, DEEP_WIDE - 1 - x) / 13) * min(1, max(0, y - OVER - 1) / 3)
            if rng.random() > share:
                values[y, x] = 0

    return values


def shell_stands():
    values = np.zeros((HEIGHT + OVER, STANDS_WIDE, 4))
    tapering(values, np.random.default_rng(8), BRICK_BACK, (586 - STANDS_FROM, 622 - STANDS_FROM), 14)

    return values


SHADE_WIDE = 116


def shell_shade():
    """noon throws the shell's shade short and to the right: whole beside its quay, longer with every row toward us,
    both its ends frayed into the ripples, and the water still glinting through it here and there"""
    rng = np.random.default_rng(12)
    values = np.zeros((HEIGHT + OVER, SHADE_WIDE, 4))
    for row in range(OVER + 1, HEIGHT + OVER):
        start, end = 22 + int(rng.integers(-6, 7)), 64 + row * 1.3 + int(rng.integers(-5, 6))
        values[row, start:int(end) - 16] = (*rgb(WATER[0] if row % 4 else WATER[1]), 255)
        for left, right in ((0, start - 2), (int(end) - 16, int(end) + 12)):
            x = left + int(rng.integers(0, 7))
            while x < right:
                length = min(int(rng.integers(3, 9)), right - x)
                values[row, x:x + length] = (*rgb(WATER[1] if x > end - 4 else WATER[0]), 255)
                x += length + int(rng.integers(2, 6))

        for _ in range(2 + row // 8):
            x = int(rng.integers(start, end))
            values[row, x:x + int(rng.integers(3, 10))] = 0

    return values


def shell_lies():
    """its whole length broken in the water, foam where it stops the ripples, bricks of it just under"""
    rng = np.random.default_rng(6)
    values = np.zeros((HEIGHT + OVER, LIES_WIDE, 4))
    tapering(values, rng, DARK_BACK, (18, LIES_WIDE - 20), 12, rows=(5, 17))
    for x in (34, 57, 63, 96, 118, 141):
        sunk = int(rng.integers(6, 10))
        long = int(rng.integers(6, 9))
        values[sunk:sunk + 3, x:x + long] = (*rgb('#6c3a30'), 255)
        values[sunk, x:x + long - 1] = (*rgb('#a7664d'), 255)
        values[sunk + 2, x + 1:x + long] = (*rgb('#3a2a30'), 255)

    x = 14
    while x < LIES_WIDE - 14:
        length = int(rng.integers(3, 10))
        row = OVER - 1 + int(rng.integers(0, 3))
        values[row, x:x + length] = (*rgb(WATER[7] if rng.random() < 0.5 else WATER[6]), 255)
        values[row + 1, x + 1:x + length - 1] = (*rgb(WATER[4]), 255)
        x += length + int(rng.integers(1, 7))

    return values


def lamp_dashes(values, lamps, origin, rng):
    for lamp in lamps:
        for row in range(3, HEIGHT - 2, 2):
            spread = 2 + row // 3
            x = lamp - origin + int(rng.integers(-spread, spread))
            values[row, x - 2:x + 2 + int(rng.integers(0, 3)), :3] = rgb('#e08a30' if row < 12 else '#a8501c')


def waterline(values, stands, origin, rng):
    """the rows over the water: dark where stone stands wet in it, and foam broken along its foot"""
    whole = np.vstack([np.zeros((OVER, values.shape[1], 4)), values])
    for left, right, kind in stands:
        if kind not in STANDS_IN_IT:
            continue

        for x in range(left - origin, right - origin):
            wet = 1 + int(rng.integers(0, 3))
            whole[OVER - wet:OVER, x] = (*rgb('#1b2431'), 255)

        x = left - origin - 1
        while x < right - origin + 1:
            length = int(rng.integers(2, 6))
            run = slice(max(0, x), min(x + length, whole.shape[1], right - origin + 1))
            whole[OVER - int(rng.integers(0, 2)), run] = (*rgb(WATER[6] if rng.random() < 0.6 else WATER[7]), 255)
            x += length + int(rng.integers(2, 6))

    return whole


def strip(spec, seed):
    rng = np.random.default_rng(seed)
    origin, end = spec['span']
    values = body(end - origin, rng)
    sky_in_it(values, [(left - origin, right - origin) for left, right in spec['clear']], rng)
    given_back(values, spec['stands'], origin, rng)
    lamp_dashes(values, spec['lamps'], origin, rng)
    surface(values, rng)

    return waterline(values, spec['stands'], origin, rng)


def mended(whole):
    # the engine draws a pool's top as one line, six rows down these pictures
    return whole[OVER + 3:OVER + 4]


def sills(whole):
    left = MOAT['span'][0]

    return [shore_foot(whole, foot - left, 52, 11 + i) for i, foot in enumerate((661, 702))]


def walk_shade(width=52, height=12):
    """the shade under the boards, the far water's light creeping in along its foot"""
    rng = np.random.default_rng(4)
    values = np.zeros((height, width, 4))
    values[...] = (*rgb('#23343b'), 255)
    for row, tones in ((height - 6, WATER[1:2]), (height - 4, WATER[1:3]), (height - 3, WATER[2:3]), (height - 1, WATER[2:4])):
        x = int(rng.integers(0, 6))
        while x < width:
            long = int(rng.integers(3, 11))
            values[row, x:x + long] = (*rgb(tones[int(rng.integers(0, len(tones)))]), 255)
            x += long + int(rng.integers(2, 9))

    return values


def ripples(width=192, seed=3):
    rng = np.random.default_rng(seed)
    values = np.zeros((HEIGHT, width, 4))
    for _ in range(26):
        row, x, length = int(rng.integers(3, HEIGHT - 2)), int(rng.integers(0, width - 8)), int(rng.integers(2, 7))
        values[row, x:x + length] = (*rgb(WATER[6] if row < 10 else WATER[5]), 255)

    return values


def deck_shade(width=160, height=48):
    """whole under the deck, thinning without an edge to both ends and down to where the water gives light back"""
    yy, xx = np.mgrid[0:height, 0:width]
    side = np.clip(np.minimum(xx, width - 1 - xx) / 22, 0, 1)
    down = np.clip((height - yy) / 26, 0, 1)
    values = np.zeros((height, width, 4))
    values[...] = (*rgb('#10303a'), 0)
    values[..., 3] = 255 * side * down

    return values


# where the light plays: along each arch's crown and down the inner side that faces the sun
ARCHES = [(13, 49), (62, 98), (111, 147)]


def arch_light(seed, width=160, height=46):
    """threads of light wavering over the arches' insides, black where none falls, as it is added on"""
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    values[..., 3] = 255
    for left, right in ARCHES:
        opening = arch_mask(width, height, 34, 14, (left, right))
        inner = np.zeros_like(opening)
        inner[4:, :-9] = opening[:-4, 9:]
        inside = opening & ~inner
        for row in range(15, height, 3):
            x = left + int(rng.integers(0, 6))
            while x < right:
                length = int(rng.integers(3, 9))
                for cx in range(x, min(right, x + length)):
                    y = row + int(round(np.sin(cx * 0.5 + row + seed) * 1.3))
                    if 0 <= y < height and inside[y, cx]:
                        values[y, cx, :3] = np.array(rgb(WATER[6])) * (0.95 if y > 26 else 0.7)

                x += length + int(rng.integers(2, 7))

    return values


def strand(values, inside, at, long, bow):
    """one long flat band of light, lifted or let down by `bow` rows at its middle and thin at both ends; the under one
    of two is the dimmer"""
    x, row = at
    bright = 1 if bow > 0 else 0.6
    near = (row - 22) / (values.shape[0] - 22)
    for step in range(long):
        cx, y = x + step, row - int(round(bow * np.sin(np.pi * (step + 0.5) / long)))
        if cx < values.shape[1] and 0 <= y < values.shape[0] and inside[y, cx] and abs(cx - 70) > 13:
            ends = min(1, min(step, long - 1 - step) / 3 + 0.35)
            values[y, cx, :3] = np.array(rgb(WATER[4])) * (0.28 + 0.5 * near) * ends * bright


def vault_light(seed, width=128, height=46):
    """flat bands on the culvert's back wall, some of them joined two and two at their ends, dim and close at the water,
    gone before the crown; dark round the lamp's niche, whose own light is stronger"""
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    values[..., 3] = 255
    inside = arch_mask(width, height, 26, 12, (0, width - 8))
    for row in range(26, height, 5):
        x = int(rng.integers(0, 10))
        while x < width - 8:
            long = int(rng.integers(12, 27))
            at = (x, row + int(rng.integers(-1, 2)))
            if rng.random() < 0.55:
                strand(values, inside, at, long, -1.6)

            strand(values, inside, at, long, 1.6)
            x += long + int(rng.integers(3, 12))

    return values


def save_raw(values, name):
    stored(Image.fromarray(values.round().astype(np.uint8), 'RGBA'), GAME / 'fx' / f'{name}.png')
    print(name, values.shape[1], 'x', values.shape[0])


if __name__ == '__main__':
    PALETTE = own_palette(WATER + MUD + ['#e08a30', '#a8501c'])
    WHOLE = {'moat': strip(MOAT, 1), 'marsh': strip(MARSH, 4)}
    for NAME, WADED in WHOLE.items():
        save(WADED, f'mo-wade-{NAME}', PALETTE, folder='fx')
        save(mended(WADED), f'mo-wade-{NAME}-mend', PALETTE, folder='fx')
    for LETTER, FOOT in zip('ab', sills(WHOLE['moat'])):
        save(FOOT, f'mo-shore-foot-{LETTER}', PALETTE, folder='fx')
    save(deep(WHOLE['moat']), 'mo-wade-deep', PALETTE, folder='fx')
    save(walk_shade(), 'mo-walk-shade', PALETTE)
    save(shell_stands(), 'mo-shell-stands', PALETTE, folder='fx')
    save(shell_shade(), 'mo-shell-shade', PALETTE, folder='fx')
    save(shell_lies(), 'mo-shell-lies', PALETTE, folder='fx')
    save(ripples(), 'mo-wade-ripple', PALETTE, folder='fx')
    save_raw(deck_shade(), 'mo-deck-shade')
    save_raw(arch_light(1), 'mo-arch-light-a')
    save_raw(arch_light(2), 'mo-arch-light-b')
    save_raw(vault_light(1), 'mo-vault-light-a')
    save_raw(vault_light(5), 'mo-vault-light-b')
