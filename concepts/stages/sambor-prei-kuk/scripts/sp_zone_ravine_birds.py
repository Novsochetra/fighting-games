"""The hornbill that crosses the sky (`fx/hornbill-0..2`), seen from the side: a long body on one level line, neck
and bill held out, white tail; one wing that goes up, level and down, its flight feathers apart at the tip and
white along their ends. The painted one's two wings met over its back in a ring with the sky showing through.
"""
import numpy as np
from PIL import Image, ImageDraw

from sp_layers_west_kit import image

SIZE = (36, 30)
DARK, DEEP, MID, SHEEN = (40, 64, 80), (54, 82, 98), (82, 114, 128), (124, 154, 160)
WHITE, CREAM = (242, 238, 218), (204, 206, 190)
BILL, BILL_LOW, CASQUE = (240, 178, 74), (196, 118, 52), (252, 218, 130)
# where the wing leaves the body, front and back, and in each beat the tips of its feathers, the first the longest
ROOT = [(12, 15), (21, 14)]
TIPS = [
    [(12, 0), (8, 2), (6, 5), (5, 9)],
    [(1, 9), (2, 12), (5, 14), (8, 15)],
    [(9, 29), (6, 26), (6, 22), (8, 19)],
]
# the wing's front edge from the shoulder: it bends at the wrist
WRISTS = [(19, 7), (13, 9), (19, 22)]


def body(draw):
    draw.polygon([(0, 16), (9, 14), (11, 17), (2, 19)], fill=WHITE)
    draw.line([(3, 17), (9, 16)], fill=MID)
    draw.polygon([(9, 14), (14, 13), (22, 13), (26, 14), (25, 17), (20, 19), (14, 19), (10, 17)], fill=DEEP)
    draw.line([(10, 14), (22, 13)], fill=MID)
    draw.line([(13, 19), (20, 19)], fill=CREAM)
    draw.line([(14, 18), (19, 18)], fill=WHITE)

    # neck and head, then the bill, a little bent down, its casque lying on it
    draw.polygon([(22, 13), (25, 12), (28, 12), (28, 15), (24, 16)], fill=DARK)
    draw.point((26, 13), fill=WHITE)
    draw.polygon([(28, 13), (31, 13), (34, 16), (30, 15), (28, 15)], fill=BILL)
    draw.line([(28, 15), (32, 16)], fill=BILL_LOW)
    draw.line([(27, 11), (31, 12)], fill=CASQUE)


def wing(draw, beat):
    wrist, tips = WRISTS[beat], TIPS[beat]
    back, shoulder = ROOT
    draw.polygon([shoulder, wrist, tips[0], tips[1], tips[2], tips[3], back], fill=DARK if beat < 2 else DEEP)
    for tip in tips[1:]:
        draw.line([(wrist[0] - 3, wrist[1] + (3 if beat < 2 else -3)), tip], fill=MID)

    # the ends of its feathers, white, a gap of sky between the two longest
    for (x, y), (to_x, to_y) in zip(tips[1:], tips[2:] + [back]):
        draw.line([(x, y), ((x + to_x) // 2, (y + to_y) // 2)], fill=WHITE)

    draw.point(((tips[0][0] + tips[1][0]) // 2, (tips[0][1] + tips[1][1]) // 2), fill=(0, 0, 0, 0))
    draw.line([shoulder, wrist, tips[0]], fill=SHEEN if beat < 2 else MID)


def flying(beat):
    out = Image.new('RGBA', SIZE)
    draw = ImageDraw.Draw(out)
    body(draw)
    wing(draw, beat)

    return image(np.asarray(out).astype(float))
