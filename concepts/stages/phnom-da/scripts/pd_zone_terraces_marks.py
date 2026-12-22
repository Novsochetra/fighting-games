"""What the Brick Terraces' walls carry that a plain wall has not: moss along a vault's ring, a drain's
mouth, a carved block, a picture set in, and a stair of sandstone steps where the walk line climbs in eights."""
import numpy as np

from pd_kit_terrace import BRICK, MOSS, PAVING
from pd_kit_matter import noise
from pd_zone_terraces_dressing import band
from pd_zone_terraces_wall import GOLD, GROUND, grown, shifted
from pd_zone_terraces_weather import moss, stains


def overgrown(wall, middle, wide, spring, crown, ring=6, seed=3):
    """Moss that follows a vault's ring over its crown, thinning down its sides, and runs of green
    that drip from the ring's inner edge: no cushion where nothing could hold one."""
    half, tall = wide / 2, crown - spring
    across, up = wall.x + 0.5 - middle, GROUND - wall.row - 0.5 - spring
    outer = (across / (half + ring + 1)) ** 2 + (np.maximum(up, 0) / (tall + ring + 1)) ** 2 < 1
    inner = (across / half) ** 2 + (np.maximum(up, 0) / tall) ** 2 < 1
    size = (max(wall.width, 32), max(wall.height, 32))
    field = noise(size, (5, 3), seed)[:wall.height, :wall.width]
    high = np.clip(up / max(tall, 1), 0, 1) ** 1.5
    green = outer & ~inner & wall.solid & (up > 0) & (field + high > 0.95)
    wall.lay(green, np.where(field > 0.4, 3, 2), MOSS, 0.85)
    drips = ~inner & shifted(inner, (-1, 0)) & wall.solid & (field > 0.2) & (np.abs(across) < half * 0.7)
    for down in range(4):
        reach = shifted(drips, (down, 0)) & wall.solid & (field < 0.9 - down * 0.2)
        wall.lay(reach, np.full(reach.shape, 1.0), MOSS, 0.7 - down * 0.12)

    return wall

def drain(wall, middle, wide, sill, tall):
    """A drain's mouth in the brick, water off its sill at rise `sill`: a round-headed throat, dark brown
    and deeper at its head, the flood in its foot, a sandstone lintel and sill laid in the courses, and
    a damp streak under it."""
    left, right = middle - wide // 2, middle + (wide + 1) // 2
    head, foot = GROUND - sill - tall, GROUND - sill
    corner = ((wall.x == left) | (wall.x == right - 1)) & (wall.row == head)
    throat = (wall.x >= left) & (wall.x < right) & (wall.row >= head) & (wall.row < foot) & ~corner
    depth = np.clip((wall.row - head) / max(tall, 1), 0, 1)
    wall.lay(throat, 0.3 + depth * 1.1, BRICK)
    wall.darken(throat & (wall.x == left), 0.35, (40, 24, 22))
    water = throat & (wall.row >= foot - 2)
    wall.rgb[water] = np.where((wall.row[water] == foot - 2)[:, None], (176, 160, 122), (134, 112, 78))
    rim = grown(throat, 1) & ~throat & wall.solid
    wall.darken(rim & (wall.x < middle), 0.4)
    wall.lay(rim & (wall.x >= middle) & (wall.row > head), np.full(rim.shape, 4.6), BRICK, 0.6)
    wall.solid |= throat
    band(wall, left - 3, right + 3, sill + tall + 3, 3, out=0)
    band(wall, left - 2, right + 2, sill, 2, out=2)
    stains(wall, [(left, sill - 2, wide, 30)])

    return wall

def dead_drain(wall, middle, wide, sill, tall):
    """A drain nobody has cleared: its lintel cracked through and one half of it slipped, half its sill gone, its throat
    choked with earth that ferns have found, and only the wet of it still going down the wall."""
    left, right = middle - wide // 2, middle + (wide + 1) // 2
    head, foot = GROUND - sill - tall, GROUND - sill
    ragged = np.array((2, 0, 0, 1, 0, 1, 3, 2))[(wall.x - left) % 8]
    throat = (wall.x >= left) & (wall.x < right + 1) & (wall.row >= head + ragged - 1) & (wall.row < foot)
    earth = throat & (wall.row >= foot - 3 - (wall.x - left) % 3)
    stains(wall, [(left - 3, sill, wide + 7, 44), (left, sill, wide, 32)])
    wall.solid |= throat
    wall.lay(throat, np.full(throat.shape, 0.4), BRICK)
    wall.lay(earth, 1.2 + (wall.x + wall.row) % 2 * 0.8, BRICK)
    rim = grown(throat, 1) & ~throat & (wall.row >= head)
    wall.lay(rim & (wall.x >= middle), np.full(rim.shape, 4.2), BRICK, 0.55)
    wall.darken(rim & (wall.x < middle), 0.4)
    band(wall, left - 4, middle + 1, sill + tall + 4, 3)
    band(wall, middle + 2, right + 4, sill + tall + 2, 3)
    band(wall, left - 3, middle, sill, 2)
    moss(wall, [(right, sill + 1, 3, 5), (left - 1, sill + 1, 2, 3)])

    return wall


def crack(wall, left, rise, long, seed=1):
    """A crack that goes the way the mortar goes: down an end joint, along the bed to the next one to its right
    or its left, and never two courses straight down, one pixel wide in the joints' own dark, the brick's
    broken edge pale beside it here and there."""
    random = np.random.default_rng(seed)
    row, x, foot = GROUND - rise - wall.top, left - wall.left, GROUND - rise - wall.top + long
    ends = np.zeros(wall.stone.shape, bool)
    ends[:, 1:] = wall.stone[:, 1:] != wall.stone[:, :-1]
    bed, way = wall.is_joint(), 1
    while row < foot:
        if bed[row, x]:
            spots = [step for step in (*range(3, 13), *range(-3, -13, -1)) if 0 < x + step < wall.width and ends[row + 1, x + step]]
            step = min(spots, key=lambda spot: abs(spot) + random.uniform(0, 6) + 4 * (np.sign(spot) != way), default=3 * way)
            for _ in range(abs(step)):
                split(wall, row, x, random)
                x += np.sign(step)
            way = np.sign(step) if random.random() < 0.6 else -np.sign(step)
        split(wall, row, x, random)
        row += 1

    return wall


def split(wall, row, x, random):
    if wall.solid[row, x]:
        wall.rgb[row, x] = BRICK[0]
        if random.random() < 0.35 and wall.solid[row, x + 1]:
            wall.rgb[row, x + 1] = BRICK[5]


# a lotus cut in one block of brick, seen from the front: eight petals round a bud, in a sunk square field
def lotus_block(wide=17, tall=14):
    rows, columns = np.mgrid[0:tall, 0:wide].astype(float)
    across, down = (columns - (wide - 1) / 2) / 1.12, rows - (tall - 1) / 2
    far, turn = np.hypot(across, down), np.arctan2(down, across)
    tones = np.full((tall, wide), 4.1)
    inner = (rows >= 1) & (rows < tall - 1) & (columns >= 1) & (columns < wide - 1)
    tones[inner] = 1.6
    tones[1, 1:wide - 1], tones[1:tall - 1, 1] = 0.8, 1.0
    tones[tall - 2, 1:wide - 1] = 2.6
    petals = 4.4 + 1.1 * (np.cos(turn * 8) > -0.1) - (across + down) * 0.13
    tones = np.where(far < 5.2, np.where(np.cos(turn * 8) > -0.55, petals, 1.5), tones)
    tones = np.where(np.abs(far - 2.5) < 0.5, 1.5, np.where(far < 2, 5.2 - (across + down) * 0.5, tones))
    # its lower right corner has broken away
    tones[(rows - tall) + (columns - wide) * 0.7 > -4.4] = 1.0

    return tones


def let_in(wall, tones, left, top):
    """A carved block built into the wall in the wall's own brick: a mortar joint round it in the wall's dark, its
    shade on the brick to its right and under it."""
    tall, wide = tones.shape
    box = (wall.x >= left) & (wall.x < left + wide) & (wall.row >= top) & (wall.row < top + tall)
    joint = grown(box, 1) & ~box & wall.solid
    wall.darken(joint, 0.75, BRICK[0])
    spread = np.zeros(wall.solid.shape)
    spread[box] = tones.ravel()
    wall.lay(box, spread, BRICK)
    lip = box & (wall.row == top)
    wall.lay(lip, np.full(box.shape, 5.4), BRICK, 0.8)
    wall.darken(shifted(box, (2, 1)) & ~box & ~joint & wall.solid, 0.4)

    return wall


def inlay(wall, picture, left, top):
    """A picture set into the wall, its left edge and top row in the world's own."""
    pixels = np.asarray(picture.convert('RGBA'))
    mask = np.zeros(wall.solid.shape, bool)
    rows, columns = top - wall.top, left - wall.left
    spot = (slice(rows, rows + pixels.shape[0]), slice(columns, columns + pixels.shape[1]))
    mask[spot] = pixels[..., 3] > 0
    wall.rgb[mask] = pixels[..., :3][pixels[..., 3] > 0]
    wall.solid |= mask

    return wall

def stair(wall, left, right, gold=0):
    """Where the walk line climbs in eights: each step a block of sandstone, its tread lit, its nosing a
    pixel proud and worn round, a dark line under it, and its riser in the step's own shade."""
    span = (wall.x >= left) & (wall.x < right)
    wall.stairs |= span & (wall.under >= -16) & (wall.under < 16)
    columns = np.arange(max(left, wall.left + 1), min(right, wall.left + wall.width)) - wall.left
    noses = [column for column in columns if wall.walk[column] != wall.walk[column - 1]]
    edges = [columns[0]] + noses + [columns[-1] + 1]
    for start, end in zip(edges, edges[1:]):
        step(wall, start, end, gold)

    return wall

def step(wall, start, end, gold):
    top = GROUND - int(wall.walk[start]) - wall.top
    tones = 3.2 + noise((max(end - start, 16), 16), (6, 3), start)[:10, :end - start] * 0.5
    tones[0], tones[1], tones[2] = 5.2, 4.3, 1.4
    tones[3:, 0] += 0.9
    tones[-1] = 1.2
    # a long tread is two or three stones, no two of a length
    joint = int(wall.random.integers(13, 18))
    while joint < end - start - 8:
        tones[1:, joint], tones[1:, joint + 1] = 1.3, tones[1:, joint + 1] + 0.7
        joint += int(wall.random.integers(12, 19))
    tones[3:6, -2:] -= 0.6
    rows = slice(top, top + 10)
    wall.rgb[rows, start:end] = PAVING[np.clip(np.round(tones), 0, 6).astype(int)]
    wall.solid[rows, start:end] = True
    wall.rgb[top, start] = PAVING[3]
    if gold:
        wall.rgb[top, start:end] += (GOLD[2] - wall.rgb[top, start:end]) * gold
    wall.darken(wall.solid & (wall.row == top + wall.top + 10) & (wall.x >= wall.left + start) & (wall.x < wall.left + end), 0.4)


def worn(wall, chips=(), nosings=(), mossed=()):
    """A stair that has been walked and rained on: `chips` are [offset, across, down], a corner gone from the
    tread's end there, the break pale; `nosings` are [offset, reach], a tread whose stone stands out over the
    one below; `mossed` are [offset, across], risers gone green from their foot."""
    for at, across, down in chips:
        top = GROUND - int(wall.walk[at - wall.left])
        gone = (wall.x >= at) & (wall.x < at + across) & (wall.row >= top) & (wall.x - at + (wall.row - top) * across / down < across)
        wall.solid &= ~gone
        bare = grown(gone, 1) & ~gone & wall.solid & (wall.x >= at)
        wall.lay(bare, np.full(bare.shape, 3.0), PAVING)
        wall.stairs &= ~gone
    for at, reach in nosings:
        top = GROUND - int(wall.walk[at - wall.left])
        stone = (wall.x >= at - reach) & (wall.x < at + 1) & (wall.row >= top) & (wall.row < top + 3)
        wall.solid |= stone
        wall.lay(stone, np.where(wall.row == top, 5.0, np.where(wall.row == top + 1, 4.2, 1.6)), PAVING)
        under = (wall.x >= at - reach) & (wall.x < at) & (wall.row >= top + 3) & (wall.row < top + 8) & wall.solid
        wall.darken(under, 0.4)
        wall.stairs |= stone
    for at, across in mossed:
        top = GROUND - int(wall.walk[at - wall.left])
        field = noise((max(wall.width, 32), max(wall.height, 32)), (3, 3), at)[:wall.height, :wall.width]
        riser = (wall.x >= at) & (wall.x < at + across) & (wall.row > top) & (wall.row < top + 9)
        green = riser & (field + (wall.row - top) / 9 - (wall.x - at) / across > 0.7)
        wall.lay(green, np.where(field > 0.5, 4, 3), MOSS, 0.9)

    return wall
