"""The camp's own stage: doors and boat boards laid over a frame of grey timber, not the bamboo of
the farmers' watch stage. Its first row is the walk line."""
import numpy as np

from pd_kit_matter import noise, paint
from pd_zone_fields_cart import ox_cart
from pd_zone_fields_props import GREY, outlined
from pd_zone_fields_tools import blank, line, picture
from pd_zone_fields_watch import watch_stage

TIMBER = np.array(((38, 34, 31), *GREY[::-1], (176, 166, 144)), float)
HEMP = ((158, 136, 98), (118, 98, 68), (66, 54, 42))
WIDE, DROP = 64, 48
# each board: its two ends, its top row, how thick, how pale
BOARDS = ((0, 23, 0, 3, 0.5), (24, 46, 0, 3, -0.2), (47, 64, 0, 3, 0.8), (2, 38, 4, 3, -0.7), (35, 62, 4, 3, -0.3))


def board(out, spec, seed):
    """One board from its edge: a worn top, grain and a check along it, its two sawn ends darker."""
    left, right, top, thick, pale = spec
    wide = right - left
    grain = noise((64, 16), (11, 1.4), seed)[:thick, :wide] * 0.7
    tones = 3.6 + pale + grain + np.linspace(1.4, -1.2, thick)[:, None]
    tones[:, 0] -= 1.2
    tones[:, -2:] -= 1.5
    if wide > 20:
        tones[1, wide // 3:wide // 3 + 7] -= 1.6
    out[top:top + thick, left:right] = paint(tones, TIMBER)

    return out


def leg(out, left, lean):
    """A squared post, its lit edge on the left, checked, gone dark where the boards shade it."""
    tall = DROP - 8
    grain = noise((16, 64), (2, 12), left)[:tall, :5] * 0.6
    tones = 3.0 + grain + np.array([1.2, 0.5, 0, -0.7, -1.6])[None]
    tones[:6] -= np.array([2.2, 1.8, 1.3, 0.9, 0.5, 0.2])[:, None]
    tones[14:23, 2] -= 1.5
    art = paint(tones, TIMBER)
    for row in range(tall):
        x = left + round(lean * (1 - row / tall))
        out[8 + row, x:x + 5] = art[row]

    return out


def lashed(out, left, top):
    """Three turns of rope round a post, each a lit row over a dark one, their knot let down at the right."""
    for turn in range(3):
        row = top + turn * 2
        out[row, left:left + 8] = (*HEMP[0], 255)
        out[row, left + 5:left + 8] = (*HEMP[1], 255)
        out[row + 1, left:left + 8] = (*HEMP[2], 255)
    line(out, (left + 6, top + 6), (left + 7, top + 11), HEMP[1])

    return out


def plank_stage():
    """Boards of four lengths over a beam, on two squared posts that lean in a little; one knee brace,
    only on the lit side, and a turn of rope where the other brace was lost."""
    out = blank(WIDE, DROP)
    out = leg(leg(out, 6, 2), 52, -2)
    for down, tone in enumerate((4, 3, 1)):
        line(out, (13, 21 + down), (24, 10 + down), TIMBER[tone].astype(int))
    beam = 2.6 + noise((64, 16), (12, 2), 77)[:3, :WIDE - 6] * 0.6 + np.array([[0.4], [0], [-1.2]])
    out[7:10, 3:WIDE - 3] = paint(beam, TIMBER)
    for seed, spec in enumerate(BOARDS):
        out = board(out, spec, 90 + seed)
    out = lashed(out, 50, 12)
    out = outlined(np.pad(out, ((1, 1), (1, 1), (0, 0))))[1:, 1:-1]

    return picture(out[:DROP])


def deck_pieces():
    return {'pdFieldsStage64': plank_stage(), 'pdFieldsWatch64': watch_stage(), 'pdOxCart': ox_cart()}
