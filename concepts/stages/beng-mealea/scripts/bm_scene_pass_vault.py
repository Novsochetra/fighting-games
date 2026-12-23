"""The roof that slid down over the squeeze, stone by stone: each block of one stone or another, its grain, its
broken corners, its courses where it is big enough to show them, moss where the day reaches it, and every face
lit from where the light is. `vault` gives it as the gloom leaves it, in the colours that are seen, whatever lies
over them in the game; the two lamps under it are bm_scene_pass_vault_lit.py's.
"""
import numpy as np

from bm_kit_matter import noise, ramp
from bm_pieces import labelled
from bm_scene_pass_parts import grown
from bm_scene_pass_road import DAY, SAGS, SLID, SLID_AT
from bm_scene_pass_rubble import rubble
from bm_scene_pass_worn import chipped, coursed, facing, grained

# the stones as they are seen in the gloom: the slate most of them are, one that was always greener, one browner
SEEN = {
    'slate': ramp('#172338', '#1f3149', '#243a54', '#30506a', '#446a82', '#6b93a4', '#a4c6cc', '#dcefee'),
    'damp': ramp('#17272f', '#203640', '#26434c', '#35595f', '#4b7376', '#739693', '#abc6bd', '#e0efe2'),
    'warm': ramp('#1a1f26', '#282f38', '#3a434b', '#50595e', '#6d7575', '#949a93', '#c0c3b4', '#e8ecdb'),
    'moss': ramp('#142722', '#21402f', '#375a38', '#547642', '#7c9450', '#a9b968'),
    'root': ramp('#22262c', '#3b3d3c', '#5c594f', '#857d68', '#aca184', '#cfc5a4'),
}
KINDS = ('slate', 'damp', 'slate', 'slate', 'warm', 'damp', 'slate', 'damp', 'slate')
JOINT = 0.1
BIG, COURSED = 260, 9


def heap():
    """Great blocks at every angle, jammed over one another between the course that held and the raiders' beam."""
    wide, tall = SLID
    foot = np.interp(np.arange(wide), *zip(*SAGS)) + 3 * noise((wide + 6, 16), (13, 16), 3)[0][:wide]
    y = np.arange(tall)[:, None]
    head = 10 + 7 * noise((wide + 6, 16), (21, 16), 5)[0][:wide]

    # the greatest of them are held by what lies on them, so they may jut out as far as they like
    return rubble(wide, tall, 14, where=(y < foot[None] - 5) & (y > head[None]), inside=-1, base=0.42, deep=0.06, form=0.75)


def stones_in(light):
    """The blocks by their joints, biggest first: (name, its rows, its columns)."""
    names, count = labelled(np.nan_to_num(light) > JOINT)
    sizes = np.bincount(names.ravel(), minlength=count + 1)
    order = [name for name in np.argsort(-sizes[1:], kind='stable') + 1 if sizes[name] > 20]

    return names, [(name, *np.nonzero(names == name)) for name in order]


def worn_stones(seed=6):
    """The heap with every block of it a stone of its own."""
    out = heap()
    random = np.random.default_rng(seed)
    names, stones = stones_in(out.light)
    solid = ~np.isnan(out.light)
    middle = np.where(solid, out.light, 0)
    out.light = np.where(solid, np.where(middle > JOINT, 0.3 + (middle - 0.3) * 0.62, middle), np.nan)
    for place, (_, rows, columns) in enumerate(stones):
        out.ink[rows, columns] = KINDS[place % len(KINDS)]
        out.light[rows, columns] += random.uniform(-0.05, 0.05)
        if len(rows) > BIG and place < COURSED:
            coursed(out, rows, columns, random)

        if len(rows) > 90:
            chipped(out, rows, columns, random)

    grained(out, seed + 3)
    out.light = np.where(solid, np.clip(np.where(middle > JOINT, out.light, middle), 0.03, 0.8), np.nan)

    return out, names


def day_on(shape):
    """What little of the day comes over the course that held, where it is nearest."""
    y, x = np.mgrid[0:shape[0], 0:shape[1]] + np.array([SLID_AT[1], SLID_AT[0]])[:, None, None]

    return np.clip(1.1 - np.hypot((x - DAY[0]) / 58, (y - DAY[1]) / 52), 0, 1)


def vault():
    """The heap in the gloom: (the drawing, its stones by name)."""
    out, names = worn_stones()
    solid = ~np.isnan(out.light)
    block = solid & (np.nan_to_num(out.light) > JOINT)
    around = day_on(solid.shape)
    tops = facing(block, (0, -1), 2)
    rim = np.maximum(tops, 0.8 * facing(block, (-1, 0), 1))
    # the edges that look up take what day there is
    out.light = out.light + block * (0.05 * tops + 0.32 * rim * around - 0.035)

    mossy = block & (grown(facing(block, (0, -1), 2) > 0)) & (noise(SLID, (17, 11), 41) + 0.7 * around + 0.4 * noise(SLID, (3, 3), 42) > 0.62)
    out.ink[mossy] = 'moss'
    out.light[mossy] = 0.34 + 0.4 * tops[mossy] + 0.12 * noise(SLID, (3, 2), 43)[mossy] + 0.16 * around[mossy]

    # nothing hangs lower than the room under it, and what does hang is dark along its foot
    under = solid & ~np.roll(solid, -1, 0)
    under[-1] = False
    out.light[under] = 0.05
    out.light = np.where(solid, np.clip(out.light, 0.02, 0.99), np.nan)

    return out, names


def seen(drawing):
    """A drawing in the colours of the gloom."""
    out = np.zeros((drawing.height, drawing.width, 4))
    solid = ~np.isnan(drawing.light)
    for ink in np.unique(drawing.ink[solid]):
        mine, colours = solid & (drawing.ink == ink), SEEN[str(ink)]
        out[mine, :3] = colours[np.clip((drawing.light[mine] * (len(colours) - 1)).round().astype(int), 0, len(colours) - 1)]
        out[mine, 3] = 255

    return out
