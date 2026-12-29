"""The formations of the Shrine Cave (cream) and of the deep gallery (slate), by size.

Names that end in a number are one thing in several sizes, the number its height.
"""
from pb_dress_cave_basin import basin, dripping, spilling
from pb_dress_cave_flowstone import curtain, mound
from pb_dress_cave_drips import cluster, stalactite, straws
from pb_dress_cave_rock import group, stalagmite
from pb_dress_cave_stone import CREAM, SLATE
from pb_dress_cave_tools import canvas, despeckled, moving, stood, still

CURTAINS = {32: 28, 48: 44, 72: 48}
MOUNDS = {24: 40, 36: 56, 48: 72}
FANGS = {32: 5, 48: 7, 64: 9}


def walls(prefix, ramp, seed):
    out = {}
    for tall, width in MOUNDS.items():
        out[f'{prefix}-mound-{tall}'] = still(mound(width, tall, ramp, seed + tall), sink=2)

    return out


def roofs(prefix, ramp, seed):
    out = {}
    for tall, width in CURTAINS.items():
        out[f'{prefix}-curtain-{tall}'] = curtain(width, tall, ramp, seed + tall)
    for tall, half in FANGS.items():
        out[f'{prefix}-fang-{tall}'] = despeckled(stalactite(tall, half, seed + tall, ramp), 6)
    out[f'{prefix}-teeth-40'] = despeckled(cluster(64, 40, ramp, seed), 6)
    out[f'{prefix}-teeth-24'] = despeckled(cluster(40, 24, ramp, seed + 5), 6)
    out[f'{prefix}-straws-28'] = straws(32, 28, ramp, seed + 2)

    return {name: moving(dripping(piece), 10) for name, piece in out.items()}


def floors(prefix, ramp, seed):
    return {
        f'{prefix}-spire-56': still(group(52, 58, [(14, 36, 7), (38, 29, 6), (27, 54, 10)], ramp, seed), sink=2),
        f'{prefix}-spire-40': still(group(44, 42, [(31, 26, 6), (17, 40, 9)], ramp, seed + 1), sink=2),
        f'{prefix}-spire-24': still(group(34, 26, [(11, 16, 5), (21, 24, 7)], ramp, seed + 2), sink=2),
        f'{prefix}-tooth-20': still(stalagmite(20, 5, seed + 3, ramp), sink=1),
        f'{prefix}-tooth-34': still(stalagmite(34, 7, seed + 4, ramp, 0.05), sink=1),
    }


def basins():
    out = {
        'sh-basin-wide': (56, 16, 40),
        'sh-basin-mid': (40, 20, 9),
        'sh-basin-small': (26, 12, 17),
        'sh-basin-tall': (44, 32, 30),
    }

    made = {name: moving(spilling(basin(wide, tall, seed=wide + tall), at), 6, sink=1)
            for name, (wide, tall, at) in out.items()}
    made['sh-basin-steps'] = stepped([made[f'sh-basin-{name}'] for name in ('tall', 'mid', 'small')])

    return made


def stepped(basins_):
    """Three basins stood side by side, each a step under the last, as one terrace."""
    frames = []
    for beat in range(4):
        parts = [look['frames'][beat] for look in basins_]
        out = canvas(sum(part.width for part in parts) - 8, parts[0].height)
        left = 0
        for part in parts:
            stood(out, part, left)
            left += part.width - 4
        frames.append(out)

    return moving(frames, 6, sink=1)


def cream_forms():
    return walls('sh', CREAM, 3) | roofs('sh', CREAM, 21) | floors('sh', CREAM, 40) | basins()


def slate_forms():
    return walls('dp', SLATE, 103) | roofs('dp', SLATE, 121) | floors('dp', SLATE, 140)
