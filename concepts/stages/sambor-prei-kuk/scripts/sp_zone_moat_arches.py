"""The causeway's arches and the gate platform's culvert, in the zone's own bricks:

    dress/mo-causeway.png   three arches under the causeway's deck, their barrels seen in depth, the
                            water under the deck in its shade; keyed into the landing's stones on the
                            left, and broken off on the right in teeth, half an arch still out over the gap
    dress/mo-culvert.png    one low vault under the gate platform, its back wall cool teal with the
                            water's light on it, a lamp in a niche of it; the other half of the broken
                            span springs from its left end
    dress/mo-pier.png       a brick pier with a laterite capital, for the court's enclosure wall

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_arches.py
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_zone_moat_lib import (
    COURSE, FLAME, GAME, WATER, arch_mask, brickwork, folded, graded, lit_field, own_palette, rgb, save, stored, weathered,
)

RING = 5
DEEP = '#20343c'
TALL = 60
# rows of the picture: the water's front, and where the shade under a deck starts on the water beyond
SURFACE = 43
SHADED_FROM = 29
SHADE = '#10303a'


def ring_of(opening, reach):
    return ndimage.binary_dilation(opening, iterations=reach) & ~opening


def angles(shape, middle, centre):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]

    return np.degrees(np.arctan2(centre - yy, xx + 0.5 - middle))


def voussoirs(values, opening, middle, spring, bow=(0, 13)):
    """the ring of an arch: wedge bricks on its radii, lit on the left of the crown, the edge that looks
    at the sun a pale line and the other a dark one. `bow`: how far under the spring a flat arch is struck
    from, and the degrees of one wedge"""
    under, wide = bow
    yy, xx = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    solid = values[..., 3] > 0
    ring = ring_of(opening, RING) & (yy < spring + 2) & solid
    lip = ring_of(opening, 1) & solid

    angle = angles(values.shape, middle, spring + under)
    wedge = np.floor(angle / wide).astype(int)
    sunlit = angle > (74 if not under else 84)

    tones = np.array([rgb(tone) for tone in ('#733c34', '#6c3a30', '#7d4236')], np.float64)
    lit = np.array([rgb(tone) for tone in ('#9c4f3d', '#a7664d', '#9e5c3e')], np.float64)
    values[ring, :3] = np.where(sunlit[ring][:, None], lit[wedge[ring] % 3], tones[wedge[ring] % 3])
    values[ring & (angle % wide < wide * 0.13), :3] = rgb('#3a2427')

    values[ring & ~ring_of(opening, RING - 1), :3] *= 1.16
    values[lip & (xx + 0.5 < middle), :3] = rgb('#3a2427')
    values[lip & (xx + 0.5 > middle) & (yy < spring) & ~sunlit, :3] = rgb('#c07b57')


def fallen_out(values, opening, middle, spring, gone):
    """wedges lost out of an arch's ring, over the degrees of `gone`: their dark bed with the next bricks in, the
    course over them lit along its foot where the water's light finds it"""
    yy, xx = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    angle = angles(values.shape, middle, spring)
    bed = ring_of(opening, RING) & (yy < spring) & (angle >= gone[0]) & (angle < gone[1])
    values[bed, :3] = rgb('#1b2431')
    values[bed & ((xx + yy // 3 * 4) % 7 < 5) & (yy % 3 > 0), :3] = rgb('#3a2427')
    under = bed & ~np.pad(bed, ((1, 0), (0, 0)))[:-1]
    values[under, :3] = rgb('#14202a')

    # the wedge below stands on alone: its upper face takes the sun
    sill = ring_of(opening, RING) & (yy < spring) & (angle >= gone[0] - 5) & (angle < gone[0])
    values[sill, :3] = rgb('#a7664d')


def far_end(opening, back, down):
    """the same opening at the barrel's other end, seen from a little to the left of it"""
    shifted = np.zeros_like(opening)
    shifted[down:, :-back] = opening[:-down, back:]

    return shifted & opening


def barrel(values, opening, far, middle, spring):
    """an arch's inside: its courses run away from us, darker with each, lifted by the light the water
    throws up near its foot, and rimmed at its far end by the day beyond"""
    inside = opening & ~far
    depth = ndimage.distance_transform_edt(~(ring_of(opening, 1)))
    yy, _ = np.mgrid[0:values.shape[0], 0:values.shape[1]]

    ramp = np.array([rgb(tone) for tone in ('#3a2a30', '#322a32', '#27252e', '#23343b', '#1b2431')], np.float64)
    step = np.clip((depth / 1.6).astype(int), 0, len(ramp) - 1)
    angle = angles(values.shape, middle, spring)
    joint = np.where(yy < spring, np.abs((angle % 17) - 8.5) > 7.6, yy % (COURSE + 1) == COURSE)

    values[inside, :3] = ramp[step[inside]]
    values[inside & joint, :3] = rgb('#14202a')
    values[inside & ndimage.binary_dilation(far), :3] = rgb('#3a6a68')
    values[inside, 3] = 255


def shaded_water(values, far):
    """the water under the deck lies in its shade; the day beyond stays bright, its edge dithered"""
    yy, xx = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    under = far & (yy >= SHADED_FROM + (xx // 2 + yy) % 2 * 2 + (xx // 5) % 3)
    values[far] = 0
    values[under] = (*rgb(SHADE), 122)


def toothed(values, side, edge, reach):
    """an end of the wall as courses that stop unevenly: `reach` past `edge`, course by course down"""
    xx = np.arange(values.shape[1])
    for i, far in enumerate(reach):
        rows = slice(i * (COURSE + 1), (i + 1) * (COURSE + 1))
        gone = xx >= edge + far if side == 'right' else xx < edge - far
        values[rows, gone] = 0


def ends_shaded(values):
    """a broken end's bricks: their right ends in the cool shade, what faces the sun lit"""
    solid = values[..., 3] > 0
    right = solid & ~np.pad(solid, ((0, 0), (0, 2)))[:, 2:]
    left = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    under = solid & ~np.pad(solid, ((0, 1), (0, 0)))[1:]
    values[right, :3] *= (0.55, 0.72, 0.86)
    values[left, :3] *= (1.2, 1.1, 0.95)
    values[under, :3] = rgb('#1b2431')


def string_course(values, spans):
    """the thin worn band over the arches, in the lengths that are left of it: `(left, right, how far its right end has
    slipped)`; its broken ends are ragged, and a length that is gone leaves its bed, dark under the course over it"""
    for (_, left, *_), (right, *_) in zip(spans, spans[1:]):
        if right - left > 4:
            values[3, left:right, :3] *= 0.5
            values[4, left:right, :3] *= 0.8

    for left, right, *slipped in spans:
        drop = slipped[0] if slipped else 0
        for x in range(left, right):
            row = 3 + round(drop * (x - left) / (right - left))
            end = x >= right - 1
            if values[row + 1, x, 3] == 0:
                continue

            if drop:
                values[3, x, :3] *= 0.55

            values[row, x, :3] = rgb('#4d4c41' if end else '#918c69')
            values[row + 1, x, :3] = rgb('#4d4c41' if end or x == left else '#605f50')
            values[row + 2, x, :3] *= 0.6


BRICK_TONES = {'top': '#a7664d', 'face': '#733c34', 'foot': '#3a2427'}


def loose_brick(values, at, long=9, tilt=0):
    """one that hangs by its mortar, tipped a row at a time"""
    x, y = at
    for dx in range(long):
        drop = y + (dx * tilt) // long
        for dy, part in enumerate(('top', 'face', 'face', 'foot')):
            values[drop + dy, x + dx] = (*rgb(BRICK_TONES[part]), 255)


def creeper(values, at, length, seed):
    rng = np.random.default_rng(seed)
    x, y = at
    for step in range(length):
        x += int(rng.choice([0, 0, 0, 1, -1]))
        values[y + step, x] = (*rgb('#505638' if step % 5 else '#757854'), 255)
        if step % 3 == 1:
            side = 1 if step % 2 else -1
            values[y + step, x + side] = (*rgb('#9c9652'), 255)
            values[y + step + 1, x + side] = (*rgb('#757854'), 255)


def cracked(values, points):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        for y in range(y0, y1):
            x = round(x0 + (x1 - x0) * (y - y0) / max(1, y1 - y0))
            if values[y, x, 3] > 0:
                values[y, x, :3] = rgb('#14202a')
                values[y, x - 1, :3] *= 1.18


def face(width, seed, holes, creepers=3):
    light = lit_field(width, TALL, sun=(0.98, 0.22), foot=0.24)
    light[:6] *= np.linspace(0.35, 0.9, 6)[:, None]
    values = weathered(brickwork(light, seed=seed), seed=seed + 1, holes=holes, creepers=creepers)
    values = graded(values, (40, TALL), DEEP, 0.45)
    values[0:3, :, :3] *= 0.55

    return values


# how far the wall is painted past the deck's own ends: into the landing, and out over the gap
KEYED, OUT = 12, 20
LANDING_TEETH = [-1, 0, -1, 6, 11, 5, 10, 4, 9, 6]
BROKEN_TEETH = [4, 9, 17, 15, 11, 8, 1, 0, 2, 1]


def causeway():
    spring, crown = 34, 14
    deck_end = KEYED + 160
    values = face(KEYED + 160 + OUT, 3, 5)
    toothed(values, 'left', KEYED, LANDING_TEETH)
    toothed(values, 'right', deck_end, BROKEN_TEETH)
    gap = arch_mask(values.shape[1], TALL, spring, crown, (deck_end, deck_end + 38))
    values[gap] = 0
    ends_shaded(values)
    string_course(values, [(KEYED, 50), (52, 73, 2), (77, 101), (113, 121), (124, deck_end - 9)])
    for left in (13, 62, 111):
        left += KEYED
        opening = arch_mask(values.shape[1], TALL, spring, crown, (left, left + 36))
        far = far_end(opening, 7, 3)
        voussoirs(values, opening, left + 18, spring)
        barrel(values, opening, far, left + 18, spring)
        if left == KEYED + 111:
            fallen_out(values, opening, left + 18, spring, (91, 117))

        shaded_water(values, far)
        values[spring:, left - 2:left, :3] *= (0.62, 0.78, 0.9)
        values[spring:, left + 36:left + 38, :3] *= (1.18, 1.1, 0.98)

    voussoirs(values, gap, deck_end + 19, spring)
    cracked(values, [(deck_end + 3, 6), (deck_end - 1, 14), (deck_end + 5, 22), (deck_end - 3, 33)])
    loose_brick(values, (deck_end + 2, 1), long=7)
    creeper(values, (deck_end + 6, 7), 13, 8)

    return values


def culvert():
    spring, crown = 26, 12
    left_end = 14
    values = face(left_end + 160 + 12, 7, 4, creepers=4)
    width = values.shape[1]

    toothed(values, 'left', left_end, [3, 7, 12, 10, 9, 4, 0, 2, 0, 1])
    toothed(values, 'right', left_end + 160, [2, 9, 5, 4, 2, 5, 3, 4, 2, 4])

    gap = arch_mask(width, TALL, 34, 14, (left_end - 34, left_end))
    values[gap] = 0
    ends_shaded(values)
    string_course(values, [
        (left_end + 12, left_end + 43), (left_end + 45, left_end + 74, -1), (left_end + 77, left_end + 112), (left_end + 125, left_end + 150, 1),
    ])

    sides = (left_end + 16, left_end + 144)
    opening = arch_mask(width, TALL, spring, crown, sides)
    back = brickwork(lit_field(width, TALL, sun=(0.3, 0.1), foot=0.45), seed=9, grey=0.3)
    back = graded(back, (0, TALL), WATER[3], 0.5)
    back = graded(back, (24, 6), WATER[0], 0.6)
    values[opening] = back[opening]
    niche(values, (left_end + 78, 30))
    voussoirs(values, opening, left_end + 80, spring, bow=(139, 3.4))

    far = far_end(opening, 7, 6)
    barrel(values, opening, far, left_end + 80, spring)
    rim_broken(values, opening & ~far & ndimage.binary_dilation(far), spring)
    voussoirs(values, gap, left_end - 17, 34)

    return values


def rim_broken(values, rim, spring):
    """the vault's far edge as the ends of its bricks: a few of them catch the light, fewer and dimmer down
    to the water, the rest lie in the shade like the wall behind"""
    for y, x in zip(*np.nonzero(rim)):
        brick = x // 6 + (y // (COURSE + 1)) * 3
        down = max(0, y - spring)
        lit = brick % 5 < (3 if down == 0 else 1) and down < 16
        values[y, x, :3] = rgb(('#35585c' if down == 0 else '#2c4a50') if lit else '#22343c')


def niche(values, at):
    """an arched niche in the back wall, a candle in it and its warmth on the stones round it; its flame moves
    and is `mo-culvert-flame` (sp_zone_moat_stir.py)"""
    x, y = at
    hole = arch_mask(12, 14, 6, 0, (1, 11))
    for dy, dx in zip(*np.nonzero(hole)):
        values[y + dy, x + dx, :3] = rgb('#3a2427') if dy < 8 else rgb('#5c302f')

    glow = np.hypot(*(np.mgrid[0:14, 0:12] - np.array((4, 5.5))[:, None, None]))
    for dy, dx in zip(*np.nonzero(hole & (glow < 4))):
        values[y + dy, x + dx, :3] = rgb('#8a4a34' if glow[dy, dx] < 2.6 else '#5c302f')

    values[y + 11, x + 2:x + 10, :3] = rgb('#d0aa74')
    values[y + 10, x + 4:x + 8, :3] = rgb('#8a6a4a')
    values[y + 6:y + 11, x + 5, :3] = rgb('#fff0c0')
    values[y + 6:y + 11, x + 6, :3] = rgb('#d0aa74')

    # whole bricks take the light, the nearer the more: (how far it reaches, how much of it they take)
    yy, xx = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    course = yy // (COURSE + 1)
    along = (xx + course % 2 * 6) // 13
    reach = np.hypot(along * 13 + 6 - course % 2 * 6 - x - 6, (course * (COURSE + 1) + 2 - y - 7) * 1.5)
    outside = ~np.pad(hole, ((y, values.shape[0] - y - 14), (x, values.shape[1] - x - 12)))
    light = (values[..., :3] @ (0.3, 0.59, 0.11))[..., None]
    for within, tone, share in ((24, '#5c302f', 0.45), (17, '#8a4a34', 0.6), (11, '#c07b57', 0.7)):
        lit = (reach < within) & outside
        glow = np.clip(np.array(rgb(tone)) * (0.5 + light / 80), 0, 235)
        values[lit, :3] = values[lit, :3] * (1 - share) + glow[lit] * share


def pier():
    light = lit_field(16, 40, sun=(1.1, 0.8), foot=0.55)
    values = weathered(brickwork(light, seed=11), seed=12, holes=1, moss=6, creepers=1, cracks=1)
    values[:, :2, :3] *= (1.2, 1.12, 0.95)
    values[:, -3:, :3] *= (0.58, 0.74, 0.9)
    values = graded(values, (24, 40), DEEP, 0.3)
    values[0:4, :, :3] = rgb('#918c69')
    values[0, :, :3] = rgb('#cdc28e')
    values[3, :, :3] = rgb('#4d4c41')

    return values


def save_glazed(values, name, palette, folder='dress'):
    """as `save`, with the clear shade on the water under the arches kept as it is"""
    glaze = (values[..., 3] > 0) & (values[..., 3] < 255)
    out = folded(values, palette)
    out[glaze] = values[glaze]
    stored(Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8), 'RGBA'), GAME / folder / f'{name}.png')
    print(name, out.shape[1], 'x', out.shape[0])


if __name__ == '__main__':
    PALETTE = own_palette(WATER + FLAME)
    save_glazed(causeway(), 'mo-causeway', PALETTE)
    save(culvert(), 'mo-culvert', own_palette([*WATER, *FLAME, '#fff0c0', '#d0aa74']))
    save(pier(), 'mo-pier', PALETTE)
