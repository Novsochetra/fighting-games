"""The small wings PixelLab painted (`pixellab/birds`): the sparrow of the falling gate's roof (`gallery/sparrow-*`: at rest, its wings
up, level and down, turned round, picking), the same bird three times on the landing of the wall and on the trestle of the first road,
where they look and pick by turns (`wall/sparrows-*`, `road/sparrows-*`) and are off (`wall/sparrows-off-*`), and the yellow butterfly
of the road (`baray/butterfly-*`: wide open, half way, shut).

    ~/flux3-env/bin/python pk_pixellab_birds.py
"""
from pk_pixellab_strips import painted
from pk_shared_lib import set_on
from pk_sheet import OUT, clear, picture_of
from pk_wall_painted_save import written

# each: its box on the canvas. The feet of the three that sit are over one pixel of the last row; the one that looks behind it is turned round
SITS = {'0': ('sits', (5, 2, 23, 18)), 'looks': ('looks', (0, 2, 18, 18)), 'picks': ('picks', (2, 2, 20, 18))}
TURNED = {'looks'}
# on the wing its body is three rows higher, so that the wing that is down has room
FLIES = [(f'wings-{pose}', (5, 5, 23, 21)) for pose in ('up', 'level', 'down')]
# the open one is painted ten wide: the cut takes the outer edge of its far wing, as nine is all it may be beside the hero's head
BUTTERFLY = [(f'butterfly-wings-{pose}', (3, 4, 12, 12)) for pose in ('wide', 'half', 'shut')]

# three together, in pictures of one size. Where each stands: the pixel its feet are over, how high over the last row, and whether
# it looks to the left; what it does beat by beat; and how far one steps back as it bends, or its beak would lie on a stone or on the
# next one's tail
FLOCK, FEET = (28, 60), 9
FLOCKS = {
    # the one on the stone of the landing never turns round, or its tail would lie on the beak of the one below it
    'wall': (
        ((15, 0, True), (33, 0, False), (44, 8, True)),
        (('picks', '0', '0'), ('picks', 'looks', 'picks'), ('0', '0', '0'), ('0', 'picks', '0'), ('looks', 'picks', '0')),
        {(0, 'picks'): 2, (2, 'picks'): 4},
    ),
    # on the trestle of the first road, nearer to each other
    'road': (
        ((14, 0, False), (29, 0, False), (45, 0, True)),
        (('0', '0', '0'), ('picks', '0', '0'), ('0', 'looks', '0'), ('0', '0', 'picks')),
        {(0, 'picks'): -2},
    ),
}
# on the wing: where each is in their picture, so far apart that no tail touches a beak, and which of its poses each beat has; every next
# bird is a beat later
PLACES, BEATS = ((0, 12), (23, 1), (46, 8)), (0, 1, 2, 1)


def sitting(poses, stands, steps_back):
    out = clear(*FLOCK)
    for i, (pose, (foot, height, is_turned)) in enumerate(zip(poses, stands)):
        art = bird(*SITS[pose])[:, ::-1 if is_turned else 1]
        left = foot - FEET + is_turned + steps_back.get((i, pose), 0)
        out = set_on(out, art, left, FLOCK[0] - height - len(art))

    return out


def off(beat):
    out = clear(*FLOCK)
    for i, (x, y) in enumerate(PLACES):
        out = set_on(out, bird(*FLIES[BEATS[(beat + i) % len(BEATS)]]), x, y)

    return out


def bird(name, box):
    if name not in TURNED:
        return painted(f'birds/{name}', box)

    left, top, right, bottom = box
    whole = painted(f'birds/{name}')[:, ::-1]

    return whole[top:bottom, left:right]


if __name__ == '__main__':
    pictures = {f'gallery/sparrow-{name}': bird(*cut) for name, cut in SITS.items()}
    pictures |= {f'gallery/sparrow-{i}': bird(*cut) for i, cut in enumerate(FLIES, 1)}
    for place, (stands, beats, steps_back) in FLOCKS.items():
        pictures |= {f'{place}/sparrows-{beat}': sitting(poses, stands, steps_back) for beat, poses in enumerate(beats)}
    pictures |= {f'wall/sparrows-off-{beat}': off(beat) for beat in range(len(BEATS))}
    pictures |= {f'baray/butterfly-{i}': bird(*cut) for i, cut in enumerate(BUTTERFLY)}
    for name, art in pictures.items():
        written(picture_of(art), OUT / f'{name}.png')
        print(f'{name}: {art.shape[1]} x {art.shape[0]}')
