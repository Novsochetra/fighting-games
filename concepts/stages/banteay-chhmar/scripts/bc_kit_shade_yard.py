"""The Numbering Yard's kit, `bc-yard`: cream stones of the temple, dressed and sorted, standing in stacks on
dark timber bearers, a slit of shade between one stack and the next, pale sand drifted between them and
over their tops (paintings `tile-yard-*`). A duckboard lies on the sand here and there; ropes, plank ends
and running sand hang below."""
import numpy as np

from bc_kit_shade_edges import CELL, art_of
from bc_kit_shade_lay import lengths
from bc_kit_shade_matter import calmed, noise, paint, ramp, sheet_of, stacked
from bc_kit_shade_stacks import dressed, wall
from bc_kit_shade_stones import each, pile, shaded
from bc_kit_shade_tops import ENDS, WIDE, cast, kit_of
from bc_kit_shade_wood import beam, beam_end, rope_ends_and_planks

CREAM = ramp('#223844', '#324c58', '#4d6266', '#74796c', '#9a947b', '#bdb291', '#d8cca6', '#ebe1be', '#fbf4da')
HONEY = ramp('#223844', '#324c58', '#526162', '#7d7663', '#a58f6f', '#c6ab82', '#dec59a', '#eedcb4', '#fbf4da')
GREY = ramp('#223844', '#324c58', '#496167', '#697a76', '#8c958a', '#afb29f', '#cccbb3', '#e2dfc6', '#fbf4da')
STONE = np.array([CREAM, HONEY, GREY])
SAND = ramp('#3d4f56', '#6f6d60', '#968a6c', '#bca982', '#dac79c', '#efe1ba', '#fdf5da')
WOOD = ramp('#1f323c', '#33403f', '#514b40', '#735f49', '#957a58', '#b99b71', '#d8bd8e')
ROPE = ramp('#3c4441', '#6d5a3e', '#a28450', '#cfae72', '#eed8a0')
RAMPS = (CREAM, HONEY, GREY, SAND, WOOD, ROPE)
SHADE = (38, 60, 74)

SPEC = dict(
    seed=240, base=4.7, joint=0.5, outline=0.2, rough=0.7, round=0.35, shy=0.6, own=0.42, mix=(0.6, 0.27, 0.13), corner=(1.0, 2.2), quoin=(1.0, 2.0), warp=0.35, edge=2.6, turn=2.0,
    broad=0.3, long=(14, 17), short=(10, 14), back=(0, 0, 0, 1), feet=(12, 26), lit_side=0.4, dark_side=0.5, under=1.0, glow=(251, 236, 196),
)


def lip_of_sand(width, seed, ends=''):
    """The walked top: sand trodden level along the line, a few rows deep, running down in tongues where
    the stones under it leave a joint."""
    size, rows = (max(width, 64), CELL * 2), np.arange(CELL * 2)[:, None]
    fine, broad = noise(size, (5, 40), seed)[0][:width], noise(size, (34, 40), seed + 1)[0][:width]
    hem = CELL + 3.4 + broad * 1.6 + fine * 1.1
    random = np.random.default_rng(seed)
    for x in random.integers(0, width, width // 58):
        long, slim = random.uniform(6, 11), random.uniform(1.1, 2.4)
        hem = np.maximum(hem, CELL + long - np.abs((np.arange(width) - x + width // 2) % width - width // 2) * slim)
    crown = CELL - (noise(size, (15, 40), seed + 2)[0][:width] > 0.5).astype(int)
    if ends:
        bend = np.array([3, 1, 1] + [0] * 13)
        crown = CELL + np.maximum(bend if 'l' in ends else 0, bend[::-1] if 'r' in ends else 0)
    grain = noise(size, (3, 2), seed + 3)[:, :width]
    tones = np.select([rows <= crown, rows < crown + 2], [6.0, 5.0], 4.2) + np.where(grain > 0.5, 0.8, 0) - np.where(grain < -0.55, 0.9, 0)
    tones = np.where(rows >= hem - 1, np.minimum(tones, 2.6), tones)

    return np.where((rows >= crown) & (rows <= hem), tones, np.nan)


def slabs(width, seed, ends=''):
    """The course the sand lies on: long dressed stones, then the bearers they stand on in deep shade."""
    random = np.random.default_rng(seed)
    if ends:
        first, last = (1 if 'l' in ends else -8), (CELL if 'r' in ends else CELL + 8)
        boxes = [(CELL + first, CELL, last - first, 12)]
    else:
        boxes, left = [], 0
        for wide in lengths(width, (24, 50), random):
            boxes.append((left, CELL, wide, 12))
            left += wide
    size = (max(width, CELL * 3), CELL * 2)
    laid = pile(size, [dressed(box, SPEC, random) for box in boxes], seed + 1, warp=0.3, joint=1.0)
    tones = calmed(shaded(laid, dict(SPEC, base=5.0)))
    tones = np.where(laid['deep'] == -0.5, 0.2, np.where(laid['deep'] > 0, tones, np.nan))
    columns = slice(0, width) if not ends else slice(CELL, CELL * 2)
    tones, kinds = tones[:, columns].copy(), each(laid, 'kind')[:, columns]
    seam = tones[CELL + 1:CELL + 10]
    if not ends:
        seam[np.isnan(seam)] = 0.2
    tones[CELL + 12:CELL + 15], tones[:CELL] = np.nan, np.nan

    return tones, kinds


def bearers_of(width, seed, ends):
    out, random = sheet_of(width, CELL * 2), np.random.default_rng(seed)
    inset = 2 if 'l' in ends else 0, 2 if 'r' in ends else 0
    out[CELL + 12:CELL + 15, inset[0]:width - inset[1]] = 0.3
    if ends:
        beam_end(out, (4, CELL + 12), (8, 4), random)

        return out

    x = 5
    while x < width - 12:
        beam_end(out, (x, CELL + 12), (int(random.integers(8, 13)), 4), random)
        x += int(random.integers(22, 45))

    return out


def strewn(seed):
    """On the sand of a long run: chips of stone, shavings, a sprig of dry grass, and three duckboards."""
    random = np.random.default_rng(seed)
    chips, boards = sheet_of(WIDE, CELL * 2, 2)
    for x in random.permutation(WIDE)[:46]:
        wide, tall = int(random.integers(2, 5)), int(random.integers(1, 3))
        row = CELL + int(random.choice((0, 0, 2, 3)))
        chips[row - tall:row, (x + np.arange(wide)) % WIDE] = np.linspace(7.6, 5.0, wide)[None] - np.arange(tall)[:, None] * 2
    for x, wide in ((84, 58), (322, 46), (571, 66)):
        chips[:, x - 2:x + wide + 2] = np.nan
        beam(boards, (x, CELL), (wide, 4), random)
        boards[CELL + 4, x + 1:x + wide - 1] = 0.4
        for at in (x + 6, x + wide // 2, x + wide - 11):
            beam_end(boards, (at, CELL + 4), (6, 3), random)

    return paint(chips, CREAM), paint(boards, WOOD)


def top(key, seed):
    ends = ENDS[key]
    width = CELL if ends else WIDE
    layers = [art_of(slabs(width, seed, ends), STONE), paint(bearers_of(width, seed + 3, ends), WOOD), paint(lip_of_sand(width, seed + 5, ends), SAND)]

    return cast(stacked(*layers, *([] if ends else strewn(seed + 9))), SHADE)


def tread(key, seed):
    """A free step half a block thick: a thick plank with sand on it."""
    ends = ENDS[key]
    width, out = CELL if ends else WIDE, sheet_of(CELL if ends else WIDE, CELL)
    random, left = np.random.default_rng(seed), 0
    for wide in lengths(width, (46, 90), random) if not ends else [width]:
        beam(out, (left, 1), (wide, 6), random)
        left += wide
    for hand, column in (('l', 0), ('r', -1)):
        if hand in ends:
            out[:, column] = np.nan
    sand = lip_of_sand(width, seed + 5, ends)[CELL:].copy()
    sand[3:] = np.nan
    out[0] = 5.4

    return stacked(paint(out, WOOD), paint(sand, SAND))


def kit():
    tops = {key: top(key, 801 + i * 20) for i, key in enumerate(ENDS)}

    return dict(kit_of(SPEC, STONE, SHADE, tops), treads={key: tread(key, 901 + i) for i, key in enumerate(ENDS)}, fill=wall(SPEC, RAMPS),
                fringe=rope_ends_and_planks(SPEC, dict(stone=STONE, wood=WOOD, rope=ROPE, sand=SAND)))
