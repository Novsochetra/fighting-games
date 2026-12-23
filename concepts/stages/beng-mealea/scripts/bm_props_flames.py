"""The flames of a carved border, cut by hand for each way one can point, all lit from the upper left. A
turned picture would blur them, and they are what tells a gable from a tent."""
import numpy as np

from bm_props_carve import nearest
from bm_props_matter import drawn, lay, put

TONES = dict(k=0.0, h=0.92, o=0.72, m=0.5, d=0.3)
# each stamp and the pixel of it that sits on the stone's edge
LEAVES = dict(
    west=(('...kkkkk.', '.kkhhhhhk', 'khhhooomk', '.kkooomdk', '...kkmdk.', '.....kk..'), (7, 3)),
    northwest=(('.kk......', 'khhk.....', 'khhhk....', 'khhhhk...', '.khhhok..', '.khhhoomk', '..khhommk', '...khommk', '....kkkk.'), (6, 8)),
    north=(('...k....', '..khk...', '..khok..', '.khhok..', '.khhomk.', 'khhhomdk', 'khhoomdk', '.khoomk.', '..kkkk..'), (3, 8)),
    northeast=(('......kk.', '.....kodk', '....khodk', '...khomdk', '..khoomdk', 'khhoomdk.', 'khhomddk.', 'khhomdk..', '.kkkkk...'), (2, 8)),
    east=(('.kkkkk...', 'khhhhokk.', 'khhooommk', 'koomddkk.', '.kddkk...', '..kk.....'), (1, 3)),
)
CROWNS = dict(
    northwest=(('.kk........', 'khhkk......', '.khhhkk....', '.khhhhhk...', '.khhhhook..', '..khhhoomk.', '..khhhoomdk', '...khhoomdk',
                '....koomdk.', '.....kkkk..'), (8, 9)),
    north=(('....k....', '...khk...', '...khok..', '..khhok..', '..khhomk.', '.khhhomk.', 'khhhoomdk', 'khhhoomdk', 'khhhoomdk',
            '.khhomdk.', '..kkkkk..'), (4, 9)),
    northeast=(('........kk.', '......kkhok', '....kkhhok.', '...khhhook.', '..khhhoomk.', '.khhhoomk..', 'khhhoomdk..', 'khhoomdk...',
                '.koomdk....', '..kkkk.....'), (2, 8)),
)


def facing(way, names):
    """Which of the stamps points most nearly along `way`."""
    turn = dict(west=180, northwest=135, north=90, northeast=45, east=0)
    angle = np.degrees(np.arctan2(-way[1], way[0]))

    return min(names, key=lambda name: abs((turn[name] - angle + 180) % 360 - 180))


def stamped(out, stamps, way, spot, ink):
    rows, (x, y) = stamps[facing(way, stamps)]

    return lay(out, drawn(rows, {letter: (ink, light) for letter, light in TONES.items()}), spot[0] - x, spot[1] - y)


def outward(foot, tip, middle):
    along = (tip - foot) / np.hypot(*(tip - foot))
    side = np.array([along[1], -along[0]])

    return along, side if side @ (middle - foot) < 0 else -side


def border(out, foot, tip, middle, count, ink):
    """The flames up one side of a gable, each lapping the one over it, on the shade they grow from."""
    along, side = outward(foot, tip, middle)
    far, _ = nearest([foot + side * 2, tip + side * 2], (out.width, out.height))
    put(out, np.where(far < 2.2, 0.3, np.nan), ink)
    for i in range(count - 1, -1, -1):
        stamped(out, LEAVES, along * 0.3 + side, foot + (tip - foot) * (i + 0.12) / (count + 0.35), ink)

    return out
