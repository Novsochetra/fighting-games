"""What years, the tide and the storm have done to a wall: moss, wet, stains and lichen, the shade with
depth, and the paving with what grows on it."""
import numpy as np

from pd_kit_matter import noise
from pd_kit_terrace import MOSS
from pd_zone_terraces_green import kerb_moss, slabs
from pd_zone_terraces_wall import GOLD, GROUND, ZONE_LEFT, rise_at

PAD = 8
# how deep the edge stones are
KERB = 12
# how much of its red, green and blue a soaked brick loses
WET = np.array((0.46, 0.4, 0.34))


def moss(wall, spots):
    """Cushions on a ledge, `(offset, rise, half its width, how far it hangs)`."""
    for at, rise, half, hangs in spots:
        for x in range(-half, half + 1):
            near = 1 - abs(x) / (half + 1)
            long = 1 + int(round(near ** 0.7 * hangs + wall.random.choice((0, 0, 1, 2)) * near))
            column = at + x - wall.left
            if not 0 <= column < wall.width:
                continue
            for y in range(long):
                row = GROUND - rise + y - wall.top - int(near > 0.6)
                if 0 <= row < wall.height and (wall.solid[row, column] or wall.solid[row + 2, column]):
                    tone = 4.4 - y * 3.2 / max(4, long) + wall.random.normal(0, 0.35)
                    wall.rgb[row, column] = MOSS[int(np.clip(round(tone), 0, 5))]
                    wall.solid[row, column] = True


def wet(wall, rise=6):
    """The tide has been here: dark and green under `rise`, ragged at its top."""
    line = rise + noise((max(wall.width, 16), 8), (9, 8), 4)[0][:wall.width] * 4
    deep = GROUND - wall.row < line[None]
    green = noise((max(wall.width, 16), max(wall.height, 16)), (5, 4), 9)[:wall.height, :wall.width] > 0.45
    wall.darken(wall.solid & deep, 0.3)
    wall.lay(wall.solid & deep & green, np.full(deep.shape, 1.0), MOSS, 0.7)


def stains(wall, spots):
    """Wet run down from a lip that leaks, `(offset, rise, wide, long)`: a tongue that narrows as it goes
    down. A brick drinks it whole, by how much of it lies in the tongue, so no edge of the wet cuts
    through one; threads of drip over it, down past its end."""
    for at, wanted, wide, long in spots:
        # from under the edge stones, never over them
        rise = min(wanted, *(rise_at(wall.heights, x) - KERB for x in (at, at + wide)))
        down = np.clip((wall.row - (GROUND - rise)) / max(long, 1), 0, 1)
        here = (wall.row >= GROUND - rise) & (wall.row < GROUND - rise + long) & wall.solid
        inside = here & (np.abs(wall.x + 0.5 - at - wide / 2) < wide * 0.7 * (1 - down) ** 0.6 + 1)
        share = np.round(wall.by_brick(np.where(inside, 1 - 0.6 * down, 0)) * 3) / 3
        wet = wall.solid & (share > 0.1)
        # darker as a wet brick is, and not laid over: its joints and its own lights stay as sharp
        wall.rgb[wet] *= 1 - share[wet][:, None] * WET
        drips(wall, at, rise, wide, long)


def drips(wall, at, rise, wide, long):
    """Threads of water off the lip: two pixels wide where they start, one further down, broken near their
    end, some with the green that lives on them at their head. The joints are as dark as they can be: a
    thread that crossed one would draw a cross there."""
    for _ in range(int(wall.random.integers(2, 4))):
        x = at + int(wall.random.integers(1, max(wide - 1, 2)))
        start = GROUND - rise + int(long * wall.random.uniform(0.0, 0.3))
        reach = int(long * wall.random.uniform(0.6, 1.05))
        head = reach * 0.18 if wall.random.random() < 0.4 else 0
        for step in range(reach):
            x += int(wall.random.random() < 0.12) * int(wall.random.choice((-1, 1)))
            if step > reach * 0.7 and step % 5 > 2:
                continue
            for aside in range(2 if step < reach * 0.35 else 1):
                drop(wall, start + step, x + aside, green=step < head and aside == 0)


def drop(wall, row, x, green):
    row, column = row - wall.top, x - wall.left
    if 0 <= row < wall.height and 0 <= column < wall.width and wall.solid[row, column]:
        if green:
            wall.rgb[row, column] = MOSS[1]
        elif not wall.is_joint()[row, column]:
            wall.rgb[row, column] *= (0.8, 0.81, 0.84)


def weathered(wall, seed=17):
    """Lichen in pale clouds and soot in dark ones, so a face is never one orange from end to end; none
    by the picture's own ends, where the kit's wall goes on."""
    size = (max(wall.width, 64), max(wall.height, 64))
    cut = lambda field: field[:wall.height, :wall.width]
    ends = np.clip((np.minimum(wall.x - wall.left, wall.left + wall.width - 1 - wall.x) - 10) / 20, 0, 1)
    grain = cut(noise(size, (4, 3), seed + 1)) * 0.35
    lichen = np.clip((cut(noise(size, (30, 20), seed)) + grain - 0.3) * 1.6, 0, 1) * ends
    soot = np.clip((cut(noise(size, (38, 24), seed + 2)) + grain - 0.34) * 1.6, 0, 1) * ends
    face = wall.solid & (wall.under > 8)
    # a brick at a time: a cloud's own soft edge would look sprayed on
    wall.darken(face, np.round(wall.by_brick(lichen) * 4) / 4 * 0.3, (150, 142, 112))
    wall.darken(face, np.round(wall.by_brick(soot) * 4) / 4 * 0.3, (58, 34, 38))


def overcast(wall, whole=300, none=384):
    """Under the storm's own sky the brick is a tenth duller, and its darks go toward the cloud's grey; past `whole`
    less of it, and by `none` the wall has its own red again."""
    light = wall.rgb @ np.array([0.3, 0.59, 0.11])
    share = np.clip((none - wall.x) / (none - whole), 0, 1) * np.where(wall.solid, np.clip((150 - light) / 90, 0.35, 1), 0)
    cool = np.dstack([light * 0.98, light * 0.96, light * 1.02 + 4])
    wall.rgb += (cool - wall.rgb) * share[..., None] * 0.26


def deepened(wall, depth_max=0.32):
    """The kit's own shade with depth, from the ground's smoothed height, in the engine's numbers: block by
    block, each with six on either side, those past the picture's ends too, so its ends meet the kit's."""
    first = (wall.left - PAD) // 16
    blocks = [GROUND - rise_at(wall.heights, block * 16 + PAD) for block in range(first - 6, first + wall.width // 16 + 9)]
    near = np.array([7 - abs(step) for step in range(-6, 7)]) / 49
    base = np.convolve(blocks, near, 'valid')[(wall.x[0] - PAD) // 16 - first]
    depth = (wall.row - base[None]) // 2 * 2
    wall.darken(wall.solid & (wall.under >= 0), np.clip((depth - 24) / 48, 0, 1) * depth_max)


def paved(wall, gold=0, moss=1):
    """The kit's own slabs along the walk line, in the world's columns, with moss of this zone's own."""
    run, world = slabs(), wall.x + ZONE_LEFT
    here = (wall.under >= -16) & (wall.under < 16) & ~wall.stairs
    art = run[np.clip(wall.under + 16, 0, 31), world % 64]
    wall.rgb += (art[..., :3] - wall.rgb) * (art[..., 3:4] / 255 * here[..., None])
    wall.solid |= here & (art[..., 3] > 200)
    if gold:
        wall.lay((wall.under == 0) & wall.solid, np.full(wall.solid.shape, 3), GOLD, gold)
    kerb_moss(wall, moss)
