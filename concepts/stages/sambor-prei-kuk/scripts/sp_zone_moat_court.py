"""The court of the eight-sided tower, in the zone's own bricks and stones:

    dress/mo-bay.png          the back wall of the enclosure's bay: cool worn courses that go into the shade
                              brick by brick at its sides, and up out of the candles' light the same way
    dress/mo-pier-west.png    its two piers, laurel to laurel: the side that looks at the candles broken in
    dress/mo-pier-east.png    teeth and warm in their light, the outer one as the sun finds it
    dress/mo-lip.png          the broken end of the wall-walk over the west pier
    dress/mo-face-court.png   the ground's face under the court: its stones as the sun strikes them, and the
                              mouth of an old drain among them
    dress/mo-face-landing.png the same under the raiders' lookout
    dress/mo-spout-*.png      what still runs out of that drain

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_court.py
"""
import numpy as np
from scipy import ndimage

from sp_zone_moat_arches import ends_shaded, face
from sp_zone_moat_lib import BRICK, COURSE, MOSS, WATER, arch_mask, graded, own_palette, rgb, save, weathered
from sp_zone_moat_stones import cropped, laid, stones

BAY = (96, 44)
# from the shade under the lintel to the bricks nearest the flames
COOL = ['#1b2b33', '#22363f', '#2b434c', '#35525a', '#42636a', '#527478']
WARM = ['#3c3a40', '#54403e', '#6c4438', '#8a5238', '#ac6c44']
# the candles in the middle of the bay and the lamp by them: (x, row, how far their light goes)
FLAMES = [(50, 32, 29), (70, 34, 17), (26, 32, 12)]


def bay_brick(out, box, step, ramp):
    left, top, right, bottom = box
    tones = [rgb(ramp[int(np.clip(step + lift, 0, len(ramp) - 1))]) for lift in (1, 0, -1)]
    out[top:bottom, left:right, :3] = tones[1]
    out[top, left:right, :3] = tones[0]
    out[bottom - 1, left:right, :3] = tones[2]
    out[top:bottom, right - 1, :3] = tones[2]


def bay():
    """each brick is one tone: how deep in the shade it lies, or which ring of the light it is in"""
    rng = np.random.default_rng(12)
    width, height = BAY
    out = np.zeros((height, width, 4))
    out[...] = (*rgb('#152229'), 255)
    for i, top in enumerate(range(0, height, COURSE + 1)):
        for left in range(-int(rng.integers(0, 6)) - i % 2 * 6, width, BRICK + 1):
            x0, x1, bottom = max(0, left), min(width, left + BRICK), min(height, top + COURSE)
            if x1 - x0 < 2 or bottom - top < 2:
                continue

            middle, row = (x0 + x1) / 2, top + 2
            side = min(middle, width - middle)
            shade = 0.4 + min(3, side / 11) * 0.8 + min(1.6, row / 14) + rng.normal(0, 0.45)
            light = max((1 - np.hypot(middle - x, (row - y) * 1.1) / reach) for x, y, reach in FLAMES) + rng.normal(0, 0.05)
            if light > 0:
                bay_brick(out, (x0, top, x1, bottom), round(light * 3.9), WARM)
            else:
                bay_brick(out, (x0, top, x1, bottom), round(shade), COOL)

    for x, y in ((22, 13), (61, 7), (74, 25)):
        out[y - 1:y + 4, x:x + BRICK - 2, :3] = rgb('#152229')
        out[y + 3, x:x + BRICK - 2, :3] = rgb(COOL[3])

    return weathered(out, 5, holes=0, moss=16, creepers=1, cracks=2)


# how far each course of a pier's inner side stands out into the bay, from its capital down
TEETH = {'west': [2, 0, 3, 4, 1, 0, 3], 'east': [0, 3, 1, 0, 4, 2, 1]}


def pier(side):
    """16 wide and up to 4 of teeth on the side that looks at the candles, its capital worn off at both ends"""
    width, height = 20, 40
    values = face(width + 4, 11 if side == 'west' else 19, 1, creepers=0)[4:4 + height, 2:2 + width]
    lit = np.linspace(1.22, 0.8, width)[None, :, None]
    values[..., :3] = np.clip(values[..., :3] * lit * 1.18, 0, 255)
    values = graded(values, (26, 40), WATER[0], 0.22)
    for i in range(height // (COURSE + 1) + 1):
        rows = slice(4 + i * (COURSE + 1), 4 + (i + 1) * (COURSE + 1))
        gone = 4 - TEETH[side][min(i, 6)]
        if side == 'west':
            values[rows, width - gone:] = 0
        elif gone:
            values[rows, :gone] = 0

    ends_shaded(values)
    warmed(values, side)
    capital(values, side)

    return values


def warmed(values, side):
    """the last two columns of every course on that side, the lower the warmer"""
    for y in range(5, values.shape[0]):
        solid = np.nonzero(values[y, :, 3])[0]
        edge = solid[-3:] if side == 'west' else solid[:3]
        joint = values[y, edge, :3].mean() < 42
        share = min(1, (y - 2) / 26) * (0.3 if joint else 0.85)
        for x, much in zip(edge if side == 'west' else edge[::-1], (0.35, 0.7, 1)):
            values[y, x, :3] = values[y, x, :3] * (1 - share * much) + np.array(rgb('#d88a4c')) * share * much


def capital(values, side):
    ends = (0, 19) if side == 'west' else (2, 20)
    values[:4] = 0
    for row, tone in enumerate(('#cdc28e', '#918c69', '#918c69', '#4d4c41')):
        values[row, ends[0] + (row == 3):ends[1] - (row in (0, 3)) * 2] = (*rgb(tone), 255)

    # a corner knocked off, and moss where the wet runs down
    values[0:2, ends[0]] = 0
    for x in range(ends[0] + 5, ends[0] + 10):
        values[1 + x % 2, x] = (*rgb(MOSS[1 + x % 3]), 255)


def lip():
    """the wall-walk's end: the stones of its coping and its bed, none as long as the next"""
    out = np.zeros((21, 24, 4))
    grey, red = stones('grey'), stones('red')
    for stone, wide, tall, x, y in ((red[5], 15, 8, 8, 13), (grey[8], 13, 7, 11, 7), (grey[0], 21, 10, 2, 0)):
        jointed(out, sunlit(cropped(stone, wide, tall)), (x, y))

    return out


def sunlit(stone):
    """pale along its upper left, cool along its foot and right end, as every stone of the road is"""
    solid = stone[..., 3] > 0
    grown = np.pad(solid, 1)
    up, left = grown[:-2, 1:-1], grown[1:-1, :-2]
    down, right = grown[2:, 1:-1], grown[1:-1, 2:]
    out = stone.copy()
    out[..., :3] *= 1.14

    edge = solid & (~up | ~left)
    out[edge, :3] = out[edge, :3] * 0.55 + np.array(rgb('#e2c896')) * 0.45
    foot = solid & (~down | ~right)
    out[foot, :3] = out[foot, :3] * 0.5 + np.array(rgb('#2a4650')) * 0.5

    return np.clip(out, 0, 255)


def chosen(some, instead, count):
    """the stone the dice gave, or the one named for that place, turned round if it says so"""
    if count not in instead:
        return some

    kind, index, turned = instead[count]
    stone = stones(kind)[index]

    return stone[:, ::-1] if turned else stone


def coursed(width, height, seed, *, grey=0.42, left_out=0.12, instead={}):
    """whole stones in uneven courses, a joint round each and nothing between them, so the ground they are laid
    on goes on through and they end where a stone ends; `instead` names a stone for a place where the dice gave
    one twice"""
    rng = np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    y = count = 0
    while y < height - 5:
        course = int(rng.integers(12, 17))
        x = int(rng.integers(0, 14))
        while x < width - 12:
            some = stones('grey' if rng.random() < grey else 'red')[:12]
            stone = chosen(some[int(rng.integers(0, len(some)))], instead, count)
            stone = cropped(stone, int(rng.integers(15, 28)), course - 1)
            count += 1
            if x + stone.shape[1] + 2 > width or y + stone.shape[0] + 2 > height:
                break

            if rng.random() > left_out:
                jointed(out, sunlit(stone), (x + 1, y + int(rng.integers(0, 2))))

            x += stone.shape[1] + 2

        y += course

    return out


def jointed(out, stone, at):
    x, y = at
    stone = stone[:out.shape[0] - y]
    halo = np.zeros((stone.shape[0] + 2, stone.shape[1] + 2, 4))
    grown = np.pad(stone[..., 3] > 0, 1)
    ring = grown | np.roll(grown, 1, 0) | np.roll(grown, -1, 0) | np.roll(grown, 1, 1) | np.roll(grown, -1, 1)
    halo[ring] = (*rgb('#14202a'), 255)
    laid(out, halo, (x - 1, y - 1), joint=False)
    laid(out, stone, (x, y), joint=False)


# where the drain's mouth is in the face, and its size
MOUTH = (62, 1, 26, 21)


PIPE = ['#0f1a22', '#16262e', '#1e333c', '#294650', '#38606a']


def pipe(hole, seed=3):
    """the pipe's own worn brick, darkest under its crown and down its sunward side, opening out below"""
    rng = np.random.default_rng(seed)
    height, width = hole.shape
    yy, xx = np.mgrid[0:height, 0:width]
    near = ndimage.distance_transform_edt(hole)
    step = 0.3 + yy / height * 2.6 + xx / width * 0.7 - np.where((near < 2.6) & (yy + xx < 24), 1.2, 0)
    for i, top in enumerate(range(3, height, 4)):
        x = int(rng.integers(-3, 2))
        while x < width:
            long = int(rng.integers(4, 8))
            box = (slice(top, top + 3), slice(max(0, x), max(0, x + long - 1)))
            step[box] += rng.normal(0, 0.45)
            step[top:top + 1, box[1]] += 0.6 if i else 0
            step[top:top + 3, max(0, x + long - 1):max(0, x + long)] -= 0.9
            x += long

        step[top + 3:top + 4] -= 0.9

    step[8:11, 12:17] = -1

    return np.array([rgb(tone) for tone in PIPE])[np.clip(np.rint(step), 0, 4).astype(int)]


def wet_floor(target, hole, seed=9):
    """what runs along it: its far edge a row up or down, its glints short and never in a row"""
    rng = np.random.default_rng(seed)
    foot = hole.shape[0]
    edge = foot - 4 + (np.sin(np.arange(hole.shape[1]) * 0.9) > 0.35)
    for x in range(hole.shape[1]):
        for y in range(edge[x], foot):
            if hole[y, x]:
                target[y, x, :3] = rgb(WATER[2] if y > edge[x] else WATER[3])

    for row, count in ((foot - 4, 2), (foot - 3, 2), (foot - 1, 3)):
        for _ in range(count):
            x, long = int(rng.integers(5, 17)), int(rng.integers(1, 5))
            run = slice(x, x + long)
            target[row, run, :3][hole[row, run]] = rgb(WATER[5 if rng.random() < 0.6 else 6])


def worn_ring(target, ring, seed=6):
    """its wedges as weathered as the stones round it: pitted, chipped at the lip, moss where it is flat"""
    rng = np.random.default_rng(seed)
    spots = np.argwhere(ring)
    for y, x in spots[rng.choice(len(spots), 26, replace=False)]:
        target[y, x, :3] *= rng.choice([0.72, 0.8, 1.14])

    for y, x, long, tone in ((0, 10, 4, 2), (1, 7, 3, 1), (0, 17, 2, 1), (2, 20, 2, 2), (12, 0, 3, 2), (13, 1, 2, 1)):
        run = target[y, x:x + long]
        run[ring[y, x:x + long], :3] = rgb(MOSS[tone])


def drain_mouth(out):
    """a ring of wedge bricks, the pipe's own courses going back into the dark, water on its floor and a wet
    streak down the stones under it"""
    left, top, wide, tall = MOUTH
    hole = np.pad(arch_mask(wide - 10, tall - 5, 8, 0, (0, wide - 10)), ((5, 0), (5, 5)))
    ring = np.pad(arch_mask(wide, tall, 13, 0, (0, wide)), 0) & ~hole
    yy, xx = np.mgrid[0:tall, 0:wide]
    angle = np.degrees(np.arctan2(12 - yy, xx + 0.5 - wide / 2))
    joint = np.where(yy < 12, (angle % 26) < 4.5, yy % 6 == 5)
    tone = np.where(xx + yy * 0.5 < 13, 3, np.where(xx < 20, 2, 1))
    ramp = [rgb(each) for each in ('#3a2a30', '#5c302f', '#8a4636', '#b86a48')]
    target = out[top:top + tall, left:left + wide]
    target[ring | hole, 3] = 255
    for step in range(4):
        target[ring & (tone == step), :3] = ramp[step]

    worn_ring(target, ring)
    target[ring & joint, :3] = rgb('#1b2431')
    outer = ring & (np.roll(ring, 1, 0) == 0) & (yy < 12)
    target[outer & (xx < 17) & (xx % 7 != 3), :3] = rgb('#dea077')
    target[hole, :3] = pipe(hole)[hole]
    wet_floor(target, hole)
    wet_streak(out, (left + 7, left + 19), top + tall)


def wet_streak(out, span, top):
    """dark and cool where it runs, wider as it goes, a green edge to it"""
    rng = np.random.default_rng(3)
    for y in range(top, out.shape[0]):
        over = (y - top) // 5 + int(rng.integers(0, 2))
        x0, x1 = span[0] - over, span[1] + over
        out[y, x0:x1, :3] = out[y, x0:x1, :3] * (0.5, 0.66, 0.72)
        for x in (x0, x1 - 1):
            if rng.random() < 0.7:
                out[y, x, :3] = rgb('#3c4a34')


# the places in each face where the dice gave the red stone with the pale mark again: (kind, which, turned)
COURT_STONES = {0: ('red', 3, False), 1: ('red', 12, True), 7: ('grey', 9, False)}
LANDING_STONES = {4: ('red', 12, True)}


def face_court():
    out = coursed(142, 42, 21, left_out=0.06, instead=COURT_STONES)
    drain_mouth(out)

    return out


# the ledge the water strikes under the drain, by the spout's own rows
STRIKES = 12
# drops thrown up off it, frame by frame
SPRAY = [[(5, 11), (11, 11)], [(4, 10), (11, 10)], [(4, 9), (12, 11)], [(3, 11), (12, 10)]]


def spout(frame):
    """a sheet over the drain's sill that draws in to a rope of water, a thread beside it, spray where it strikes"""
    out = np.zeros((22, 16, 4))
    for y in range(22):
        half = 3 if y < 2 else 2 if y < 5 or y > STRIKES else 1
        middle = 7 + (y // 6 + frame) % 2
        for x in range(middle - half, middle + half + 1):
            bright = (x * 5 + y * 3 - frame * 4) % 12
            tone = WATER[6] if bright < 3 else WATER[4] if x == middle + half else WATER[5]
            if y <= STRIKES or (x + y + frame) % 3:
                out[y, x] = (*rgb(tone), 255)

        if y > 2 and (y + frame * 5) % 11 > 3:
            out[y, 11] = (*rgb(WATER[5]), 255)

    for x, y in SPRAY[frame]:
        out[y, x] = (*rgb(WATER[5]), 255)

    for x in range(4 + frame % 2, 13):
        if (x * 3 + frame * 2) % 5 < 3:
            out[STRIKES + (x + frame) % 2, x] = (*rgb(WATER[6 if x % 3 else 5]), 255)

    return out


if __name__ == '__main__':
    TONES = [*WATER, *COOL, *WARM, '#152229', '#b86a48', '#8a4636', '#dea077', '#d88a4c', '#2a4650', '#1f3840', '#182a32']
    PALETTE, WET = own_palette(TONES), own_palette([*TONES, *PIPE])
    save(bay(), 'mo-bay', PALETTE)
    for SIDE in TEETH:
        save(pier(SIDE), f'mo-pier-{SIDE}', PALETTE)
    save(lip(), 'mo-lip', PALETTE)
    save(face_court(), 'mo-face-court', WET)
    save(coursed(76, 34, 34, grey=0.5, left_out=0.25, instead=LANDING_STONES), 'mo-face-landing', PALETTE)
    for FRAME in range(4):
        save(spout(FRAME), f'mo-spout-{FRAME}', WET)
