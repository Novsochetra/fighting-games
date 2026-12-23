"""A wisp of the Ap's gone off, in four frames: it breaks open, throws out tongues of four lengths before a
soft ring of glow, lets go of them, and ends in curling threads and falling sparks."""
import numpy as np

from bm_fx_her import STEPS
from bm_fx_strokes import stroke, tapered, walked
from bm_fx_tools import lit_by, on_grid

WIDE = 47
# each tongue: (its way in degrees, how far it gets, which way it curls)
TONGUES = ((8, 13, 1), (38, 21, -1), (71, 10, 1), (97, 20, 1), (128, 14, -1), (163, 21, 1), (199, 10, -1), (228, 15, 1), (262, 9, -1),
           (291, 14, 1), (334, 18, -1))
# at each frame: how far out the tongues have got, how far their roots have left the heart, half their
# width, how much they curl, how bright; the heart's size and how bright it is; how wide the ring of glow
# is and how strong; the shortest tongue that is still alight
FRAMES = (
    dict(out=0.48, root=0.0, half=1.9, curls=0.1, bright=0.86, heart=4.6, lit=1, ring=(9, 0.32), least=0),
    dict(out=1.0, root=0.0, half=2.1, curls=0.3, bright=0.84, heart=3.8, lit=1, ring=(17, 0.46), least=0),
    dict(out=1.08, root=0.27, half=1.5, curls=1.0, bright=0.72, heart=4.4, lit=0.74, ring=(22, 0.32), least=11),
    dict(out=1.1, root=0.4, half=1.0, curls=1.5, bright=0.56, heart=1, lit=0, ring=(23, 0.16), least=13.5),
)
# sparks of the last two frames: (across, down) from the middle, and how bright
SPARKS = {
    2: ((-14, 3, 0.8), (-7, 12, 0.7), (4, 10, 0.8), (13, 5, 0.8), (17, -7, 0.6)),
    3: ((-16, 9, 0.66), (-9, 18, 0.5), (-3, 13, 0.4), (4, 19, 0.6), (9, 14, 0.4), (14, 12, 0.66), (19, 2, 0.4), (-19, 1, 0.36)),
}


def tongue(way, reach, side, look):
    """Wide and white where it leaves the heart, thin and jade at its tip."""
    along = np.linspace(0, 1, 60)
    start, long = reach * look['root'], reach * (look['out'] - look['root'])
    turns = np.radians(way) + side * look['curls'] * along ** 1.5
    middle = (WIDE - 1) / 2
    x, y = walked((middle + np.cos(np.radians(way)) * start, middle - np.sin(np.radians(way)) * start), turns, long / 60)
    # once it has let go it comes to a point at both ends
    half = look['half'] * ((1 - along) ** 0.8 if look['root'] == 0 else tapered(60, 0.35, 0.4)) * (0.7 + reach / 50)

    return stroke((WIDE, WIDE), x, y, half + 0.12, look['bright'] * (1 - (0.6 if look['root'] == 0 else 0.35) * along))


def burst(index):
    look = FRAMES[index]
    x, y = on_grid(WIDE, WIDE)
    far = np.hypot(x, y)
    ring, strong = look['ring']
    # it opens in its middle only as it goes out
    glow = strong * np.clip((1 - far / ring) * 1.25, 0, 1) ** 0.8 * np.clip((far - (ring * 0.4 if index == 3 else -9)) / 5, 0, 1)
    heart = look['lit'] * np.clip(1.5 - far / look['heart'], 0, 1)
    cover = np.maximum.reduce([glow, heart, *(tongue(*each, look) for each in TONGUES if each[1] >= look['least'])])
    for across, down, bright in SPARKS.get(index, ()):
        column, row = WIDE // 2 + across, WIDE // 2 + down
        cover[row:row + (2 if bright > 0.6 else 1), column] = bright

    return lit_by(cover, STEPS, seam=1.3)


def pictures():
    return {'ap-burst': [burst(index) for index in range(len(FRAMES))]}
