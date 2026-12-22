"""The storm's shelf of cloud over the old canal: it comes from the left with a ragged pale lip, its belly
near black over the water in slow swells, loose scud under it, and shafts of rain hang from it, blown to the right.
Column WIDTH is its lip; it is opaque aloft, so that the sky it covers is gone."""
import numpy as np

from pd_back_water_kit import picture_of
from pd_fx_air import LEAN
from pd_fx_tools import long_runs, wavy

WIDTH, HEIGHT = 1000, 216
# from the belly's dark to the lip's pale, the last two for the light it still takes from under the west
TONES = np.array([(30, 39, 49), (38, 49, 60), (48, 61, 72), (60, 75, 86), (78, 94, 103), (104, 121, 127),
                  (138, 153, 154), (172, 182, 174)])
SHAFT = (52, 66, 78)
# how far behind the lip each shaft hangs, how wide, and how strong
SHAFTS = [(236, 36, 0.5), (300, 170, 0.36), (340, 62, 0.62), (500, 46, 0.52), (560, 150, 0.32)]
BEHIND = np.arange(WIDTH)[::-1]


# its underside: how far behind the lip, and the row it hangs down to
UNDERSIDE = [(0, -6), (24, 5), (60, 14), (104, 30), (150, 44), (214, 58), (300, 63), (430, 60), (640, 52), (1000, 44)]


def cloudy(across, down, seed):
    """Cloud's own noise, big heads with smaller ones on them, drawn out level."""
    shape = (HEIGHT, WIDTH)

    return (0.6 * wavy(shape, across, down, seed) + 0.36 * wavy(shape, across / 2.6, down / 2, seed + 1)
            + 0.2 * wavy(shape, across / 7, down / 4, seed + 2))


def underside():
    away, rows = zip(*UNDERSIDE)
    # it hangs in two or three slow swells to a screen, lesser ones on them, and nothing on it comes to a point
    swells = sum(deep * wavy((1, WIDTH), wide, 1, seed)[0] for wide, deep, seed in ((120, 15, 503), (40, 7, 504), (14, 2, 505)))

    return np.interp(BEHIND, away, rows) + swells


def tones(over):
    """Each pixel's tone, `over` rows above the underside: the lip a pale torn roll that catches the last
    of the west, a second fainter one drawn up over it, the belly behind them nearly black."""
    heads = cloudy(120, 13, 512)
    lip = np.interp(BEHIND, [0, 200, 330], [1, 1, 0])[None]
    rag = over + cloudy(40, 5, 516) * 4
    rolls = cloudy(64, 7, 531)
    tone = 1.8 + heads * 1.5 + rolls * 1.3 + (np.abs(heads) < 0.12) * 0.8 - 1.5 * np.exp(-np.maximum(over, 0) / 13) * (1 - lip * 0.7)
    tone += lip * (4.4 * np.clip(1 - rag / 5.5, 0, 1) + 1.9 * np.clip(1 - np.abs(rag - 17) / 4, 0, 1) + 0.6)

    return np.clip(np.round(tone), 0, len(TONES) - 1).astype(int)


def shelf():
    rows = np.arange(HEIGHT)[:, None] * np.ones((1, WIDTH))
    foot = underside() + cloudy(30, 4, 520) * 1.6
    under = rows - foot

    out = np.zeros((HEIGHT, WIDTH, 4))
    tone = tones(-under)
    # behind the lip the belly's edge goes over to the sky by a tone between the two, in level strokes that thin out
    soft = np.interp(BEHIND, [90, 230], [0, 1])[None]
    strokes = 0.5 + 0.5 * wavy((HEIGHT, WIDTH), 8, 1.1, 551)
    solid = long_runs(under < 0, 3)
    lifted = solid & (1.25 + under / 5 > strokes * 1.2) & (soft > 0.5)
    tone = np.where(lifted, np.maximum(tone, 3), tone)
    out[..., :3] = TONES[tone]
    # behind its front the cloud thins into the storm's own grey
    fading = np.interp(BEHIND, [0, 460, 1000], [1, 1, 0.76])[None]
    out[..., 3] = np.where(solid, np.round(248 * fading), 0)
    hung = shafts(rows, foot) * ~solid
    out[hung > 0] = np.column_stack([np.tile(SHAFT, ((hung > 0).sum(), 1)), np.round(hung[hung > 0] * 255)])

    fringe = long_runs(~solid & (under < 7) & (soft > 0.2) & (1.1 - under / 5 > strokes * 1.2), 3)
    out[fringe] = np.column_stack([np.tile(TONES[4], (fringe.sum(), 1)), np.interp(under[fringe], [0, 2, 7], [225, 200, 130]) // 24 * 24])
    rags, heart = scud(rows, underside())
    out[rags] = np.column_stack([TONES[np.where(heart, 3, 4)[rags]], np.where(heart, 190, 115)[rags]])

    return picture_of(out)


# loose scud under the belly: how far behind the lip, rows under the edge there, how long, how thick
SCUD = [(236, 9, 40, 3), (300, 13, 74, 4.4), (372, 8, 46, 3), (430, 15, 88, 5), (505, 9, 50, 3.4), (560, 14, 70, 4),
        (640, 9, 58, 3.4), (706, 14, 84, 4.6), (800, 9, 60, 3.4), (880, 13, 76, 4.4)]


def scud(rows, foot):
    """Wisps torn off the belly and hanging free below it, long and level, frayed at both ends, darker at heart: where
    they are, and where their hearts are."""
    grain = cloudy(17, 2, 541)
    reach = np.zeros((HEIGHT, WIDTH))
    for behind, down, long, thick in SCUD:
        middle = WIDTH - behind
        along = (np.arange(WIDTH) - middle) / (long / 2)
        body = np.clip(1 - np.abs(along) ** 1.6, 0, 1)
        row = foot[middle] + down + 1.2 * np.sin(along * 3 + behind)
        reach = np.maximum(reach, np.where(body > 0, body * thick - np.abs(rows - row) * 1.3 + grain * 2 * body, 0))

    rags = long_runs(reach > 0.3, 4) & (rows > foot + 1)

    return rags, rags & (reach > 2)


def shafts(rows, foot):
    """Rain in the air under the belly: strands that lean before the wind and are gone over the hills."""
    strands = wavy((8, WIDTH), 2.6, 9, 521)[0]
    share = np.zeros((HEIGHT, WIDTH))
    columns = np.arange(WIDTH)[None] - (rows - 60) * abs(LEAN) * 1.4
    for behind, wide, strength in SHAFTS:
        across = np.abs(columns - (WIDTH - behind)) / (wide / 2 + (rows - 55) * 0.12)
        fall = np.clip((132 - rows) / 70, 0, 1)
        combed = 0.8 + 0.28 * np.take(strands, np.clip(columns, 0, WIDTH - 1).astype(int))
        share = np.maximum(share, strength * np.clip(1.25 - across, 0, 1) * fall * combed)

    share = np.where(rows >= foot - 1, share, 0)

    return np.round(np.clip(share, 0, 1) * 9) / 9
