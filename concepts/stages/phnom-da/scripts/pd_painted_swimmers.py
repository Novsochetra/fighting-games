"""Phnom Da's buffalo and calves that swim, cut from the paintings: they show only what is over the water."""
import numpy as np
from PIL import Image

from pd_painted import animal, packed

RAIN = dict(sat=0.8, light=0.95)
FOAM = (208, 220, 218)


def foam(canvas, line, chest, frame):
    """The water a beast pushes: a bright lip at the chest, two broken lines running back from it."""
    for x in range(canvas.width):
        if (x + frame * 3) // 5 % 3 and canvas.getpixel((x, line - 1))[3]:
            canvas.putpixel((x, line), (*FOAM, 230))
        if (x + frame * 4 + 6) // 7 % 3 == 0 and x < chest + 4 and line + 1 < canvas.height:
            canvas.putpixel((x, line + 1), (*FOAM, 130))

    return canvas


def cow_swims(frame, size=(52, 19)):
    """Sunk to her back, her head up and rocking a row as she goes."""
    swims = animal('bm-life-buffalo', 1, box=(0, 0, 75, 26), width=48, **RAIN)
    out = packed(size, (swims, 1, size[1] - 3 - (frame in (1, 2))))

    return np.asarray(foam(out, size[1] - 2, 32, frame))


def cow_crosses(frame, size=(50, 16)):
    """The same two on their way out of the quarry."""
    swims = animal('bm-life-buffalo', 0, box=(0, 0, 78, 20), width=46, **RAIN)
    out = packed(size, (swims, 2, size[1] - 3 - (frame == 2)))

    return foam(out, size[1] - 2, 28, frame)


def calf_paddles(frame, size=(30, 11)):
    swims = animal('pd-life-buffalo', 5, width=26, sat=0.6)
    out = packed(size, (swims, 1, size[1] - 3 - (frame in (1, 2))))

    return np.asarray(foam(out, size[1] - 2, 18, frame))


def cut_swimmers():
    return {**{f'cut-buffalo-{frame}': cow_crosses(frame) for frame in range(4)},
            **{f'cut-calf-{frame}': Image.fromarray(calf_paddles(frame, (28, 10))) for frame in range(4)}}
