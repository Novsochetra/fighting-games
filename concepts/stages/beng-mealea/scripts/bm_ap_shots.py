"""One frame of her as the strips ask for it: which way her head is turned, what her face shows, how
far her hair is between two of its poses, and the wave that runs down it."""
from dataclasses import dataclass, field

import numpy as np

from bm_ap_figure import Look, figure
from bm_ap_inks import CLEAR
from bm_ap_rig import Wave, bent, between, dragged, stretched, tipped, waved

SIZE = (256, 160)
MIDDLE = (128, 69)
# as she hangs still or drifts, these end beside a longer one of their broad lock
PAIRED = Look(short=('f2', 'b9', 'f5', 'b7'))
# floating, it is broader, and springs from all along the back of her skull
AFLOAT = Look(parted=('b8', 'b7'), thin=('b1', 'b5', 'b6', 'b7', 'b8'), kindles=0.12, full=1.25)
# and in the streak behind her only the long ones have an end of their own
DRAWN_OUT = Look(short=('b3', 'b5', 'b7', 'f1', 'f2', 'f5'))


@dataclass(frozen=True)
class Shot:
    """`hair` is (from, to, how far between them); `lean` bends the tips by so many degrees, `tilt` all
    of the hair, `tips` her head to one side with the roots of her hair, `long` stretches the locks and `drag` is how
    far their tips are behind as her head moves; `sways` is which rows of her fringe have swung a pixel aside. `look` is how the locks are drawn, `light` changes the
    inks of the drawn frame, and what is `over` her is drawn last. `at` is even both ways: her face is one drawing,
    and moved by one pixel its lines would come out as thick as the gaps between them (bm_ap_heads_redrawn). A frame that is
    `mirrored` shows her looking the other way."""

    head: str = 'calm'
    face: str = 'calm'
    hair: tuple = ('hang', 'hang', 0)
    wave: Wave = field(default_factory=Wave)
    lag: float = 0.6
    lean: float = 0
    tilt: float = 0
    tips: float = 0
    long: float = 1
    drag: tuple = (0, 0)
    sways: tuple = None
    at: tuple = (0, 0)
    look: Look = Look()
    light: object = None
    over: tuple = ()
    mirrored: bool = False


def hair_of(shot):
    start, end, share = shot.hair
    hair = between(start, end, share, shot.head, shot.lag)
    hair = stretched(bent(hair, shot.lean, shot.tilt), shot.long)

    return dragged(waved(tipped(hair, shot.tips), shot.wave), shot.drag)


def frame(shot):
    if not isinstance(shot, Shot):
        return shot(SIZE, MIDDLE)

    middle = (MIDDLE[0] + shot.at[0], MIDDLE[1] + shot.at[1])
    grid = figure(SIZE, middle, hair_of(shot), shot.head, shot.face, shot.look, shot.sways, shot.tips)
    for thing in shot.over:
        thing(grid, middle)

    grid = shot.light(grid, middle) if shot.light else grid

    return turned_away(grid) if shot.mirrored else grid


def turned_away(grid):
    """It turned over about the column she is hung by, so an even column stays an even one."""
    out = np.full(grid.shape, CLEAR)
    out[:, 1:] = grid[:, :0:-1]

    return out


def swaying(turn):
    """The rows of her fringe a breath has swung aside: it runs down it, and lets go from above."""
    return (None, None, (-24, -16), (-24, -8), (-24, -8), (-24, -8), (-15, -8), None)[round(turn * 8) % 8]


def idle(turn, face='calm', look=PAIRED, **more):
    return Shot(face=face, wave=Wave(turn, 0.24, under=0.6), look=look, sways=swaying(turn), **more)


def bobbing(turn):
    """How far down her head is as she glides: it dips and rises, and holds at each end."""
    return (-2, 0, 2, 2, 2, 0, -2, -2)[round(turn * 8) % 8]


def drifting(turn):
    """The tips of her hair come after her head."""
    down = bobbing(turn)

    return Shot('drift', hair=('drift', 'drift', 0), wave=Wave(turn, 0.34, waves=0.9, apart=0.16, under=0.8), look=PAIRED,
                sways=swaying(turn), at=(0, down), drag=(0, bobbing(turn - 1 / 8) - down))


def setting_off(share, turn):
    """Her hair on its way from its hang to how it trails as she drifts, or back again as she comes to rest."""
    return Shot('drift' if share > 0.5 else 'calm', hair=('hang', 'drift', share), wave=Wave(turn, 0.26, under=0.7), lag=0.1,
                look=PAIRED)


def diving(turn):
    return Shot('dive', hair=('stream', 'stream', 0), wave=Wave(turn, 0.2, waves=1.05, apart=0.03), look=DRAWN_OUT, tilt=-7)


def plunging(turn):
    return Shot('steep', hair=('plunge', 'plunge', 0), wave=Wave(turn, 0.14, waves=1.05, apart=0.03), look=DRAWN_OUT, long=0.96)


def rising(share, turn, face='wide', **more):
    floats = share > 0.5

    return Shot('lifted' if floats else 'calm', face, hair=('hang', 'lift', share), wave=Wave(turn, 0.16), lag=0.1,
                look=AFLOAT if floats else Look(), **more)


def sinking(share, turn, face='calm', **more):
    return Shot(face=face, hair=('sink', 'hang', share), wave=Wave(turn, 0.14), **more)


def folding(share, turn, face='closed', **more):
    """Her hair draws in round her as her light goes, or turns to gold."""
    return Shot(face=face, hair=('hang', 'fold', share), wave=Wave(turn, 0.12), **more)
