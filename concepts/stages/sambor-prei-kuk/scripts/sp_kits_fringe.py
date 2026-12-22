"""What hangs under a kit's undersides: the wall itself broken off in teeth, whole stones thinning out to
points, darker as they go down, with the painter's own roots and creepers hanging between them.
"""
import numpy as np
from scipy import ndimage

from sp_kits_colour import SHADE, light, stones_of
from sp_kits_edges import OUTLINE, way_down


def reaches(length, spec, seed):
    """How far down the wall holds in each column: `teeth` is (how many, from, to, half width) for each size."""
    random = np.random.default_rng(seed)
    down = np.full(length, float(spec.get('least', 5)))
    columns = np.arange(length)
    for count, low, high, half in spec['teeth']:
        for i in range(count):
            x = (i + random.uniform(0.1, 0.9)) * length / count
            tall, wide = random.uniform(low, high), half * random.uniform(0.7, 1.35)
            far = np.abs(columns - x)
            far = np.minimum(far, length - far)
            down = np.maximum(down, tall * (1 - (far / wide) ** spec.get('blunt', 1.15)))

    return down


FIRST = 6


def kept_stones(wall, down, limit, joint=None):
    """The stones the teeth reach, and all of the first course; none that would be cut at the strip's foot."""
    stones, _ = stones_of(wall, joint)
    keep = np.zeros(stones.shape, bool)
    height, length = stones.shape
    ys, xs = np.mgrid[:height, :length]
    for one in np.unique(stones[stones > 0]):
        mine = stones == one
        # the strip wraps sideways only: a stone that comes round from its foot is another one
        if ys[mine].max() - ys[mine].min() > height * 0.7:
            mine &= ys < height // 2

        if ys[mine].max() >= limit:
            continue

        turn = np.exp(2j * np.pi * xs[mine] / length).mean()
        column = int(np.angle(turn) / (2 * np.pi) * length) % length
        if ys[mine].min() <= FIRST or ys[mine].mean() + 0.22 * np.ptp(ys[mine]) < down[column]:
            keep |= mine

    return keep


def held(mask):
    """Only what still hangs from the top row, its holes closed, wrapped sideways."""
    length = mask.shape[1]
    wide = np.concatenate([mask, mask, mask], axis=1)
    wide = np.pad(wide, ((4, 4), (0, 0)))
    wide = ndimage.binary_closing(wide, structure=np.ones((3, 3)), iterations=2)[4:-4]
    wide = ndimage.binary_fill_holes(wide)
    wide[:3] = True
    labels, _ = ndimage.label(wide)

    return (labels == labels[0, 0])[:, length:2 * length]


def on_a_joint(wall, reach=26):
    # the wall is moved up until a course of it starts at the strip's top
    paid = [light(wall[y:y + 2]).mean() for y in range(reach)]

    return np.roll(wall, -int(np.argmin(paid)), axis=0)


def rock_under(wall, down, limit, slack=5):
    """Rock with no stones to count: it breaks off along its own cracks, near where the teeth end."""
    cost = light(ndimage.gaussian_filter(wall, (0.6, 0.6, 0)))
    rows = np.arange(len(wall))[:, None]
    near = np.abs(rows - down[None])
    foot = np.where(near <= slack, cost + near * 3, np.inf).argmin(axis=0)

    return rows <= np.minimum(foot, limit - 1)[None]


def broken_wall(wall, spec, seed, limit, far=False):
    """`wall` (rows, length, 3) wraps sideways; answers with the teeth cut out of it, `limit` rows of them at
    most. The `far` ones hang behind the others, shorter and deep in the shade."""
    wall = on_a_joint(wall)
    down = reaches(wall.shape[1], spec, seed) * (0.8 if far else 1)
    solid = rock_under(wall, down, limit - 1) if spec.get('rock') else held(kept_stones(wall, down, limit - 1, spec.get('joint')))
    around = np.concatenate([solid, solid, solid], axis=1)
    grown = ndimage.binary_dilation(around, structure=ndimage.generate_binary_structure(2, 1))
    grown = grown[:, solid.shape[1]:2 * solid.shape[1]]

    rows = np.arange(len(wall))[:, None]
    fade = 1 - np.clip(rows / spec.get('fades', 46), 0, 1) * spec.get('dark', 0.5)
    values = SHADE + (wall - SHADE) * (fade * (0.5 if far else 1))[..., None]
    lit = solid & ~np.roll(solid, 2, 1)
    values[lit & (light(wall) > 40)] += 0 if far else spec.get('lit', 18)
    values[grown & ~solid] = OUTLINE

    return np.dstack([np.clip(values, 0, 255), np.where(grown, 255.0, 0)])[:limit]


def rooted(strip, rows=(0, 5)):
    """Its root is cut along the joints too, so no line shows where it goes up into the wall."""
    upright = strip[:rows[1] + 3].transpose(1, 0, 2)
    way = way_down(upright[..., :3], *rows)
    out = strip.copy()
    for x, start in enumerate(way):
        out[:start, x] = 0

    return out


def before(front, back):
    return np.where(front[..., 3:4] > 0, front, back)


def hung(strip, sprites, spec, seed):
    """Roots and creepers (RGBA pictures) hung in the strip, their heads hidden behind its teeth."""
    random = np.random.default_rng(seed)
    height, length = strip.shape[:2]
    behind = np.zeros_like(strip)
    count = spec.get('hangers', 0)
    for i in range(count if sprites else 0):
        sprite = sprites[int(random.integers(len(sprites)))]
        left = int((i + random.uniform(0.1, 0.9)) * length / count)
        solid = np.flatnonzero(strip[:, (left + sprite.shape[1] // 2) % length, 3])
        foot = solid[-1] if len(solid) else 0
        top = int(np.clip(foot - random.integers(3, 8), 0, height - 6))
        rows = min(len(sprite), height - top)
        columns = (left + np.arange(sprite.shape[1])) % length
        part = sprite[:rows]
        into = behind[top:top + rows][:, columns]
        behind[np.ix_(np.arange(top, top + rows), columns)] = np.where(part[..., 3:4] > 0, part, into)

    return before(strip, behind)
