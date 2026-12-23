"""Timber that comes toward the eye: the sawn ends of logs, small ones on a baulk and great ones close to."""
import numpy as np

from bm_kit_timber import HONEY, put, shade

# the sawn end of a log, a digit a tone: rings round its heart that keep the square it was hewn to
END = ('555555553', '544444442', '543333342', '543444342', '543454342', '543444341', '543333321', '322111111')


def butt(frame, box, tone=0.0, wood=HONEY):
    """A log's end that comes toward the eye, turned over now and then, a row or a column short if it is smaller."""
    left, top, wide, tall = box
    shade(frame, box)
    art = np.array([[float(mark) for mark in row] for row in END])
    rings = art[1:-1, 1:-1][:, ::frame.random.choice((-1, 1))]
    art[1:-1, 1:-1] = rings
    rows = np.r_[0:tall - 1, len(art) - 1]
    columns = np.r_[0:wide - 1, art.shape[1] - 1]
    y, x = np.mgrid[0:tall, 0:wide]
    put(frame, y + top, x + left, art[np.ix_(rows, columns)] - 0.6 + tone, wood)


def sawn(frame, box, tone=3.4):
    """The end of a great log close to: rings that keep the square it was hewn to, a check at its foot."""
    left, top, wide, tall = box
    y, x = np.mgrid[0:tall, 0:wide]
    heart = wide * frame.random.uniform(0.4, 0.6), tall * frame.random.uniform(0.42, 0.62)
    out_x = np.abs(x + 0.5 - heart[0]) / np.where(x + 0.5 < heart[0], heart[0], wide - heart[0])
    out_y = np.abs(y + 0.5 - heart[1]) / np.where(y + 0.5 < heart[1], heart[1], tall - heart[1])
    ring = np.floor(np.maximum(out_x, out_y) * min(wide, tall) / 2)
    out = tone + np.where(ring % 2 == 1, -0.8, 0.3) - np.where((x > wide * 0.7) & (y > tall * 0.5), 0.6, 0)
    out = np.where((y == 0) | (x == 0), tone + 1.7, out)
    out = np.where((y == tall - 1) | (x == wide - 1), tone - 2.3, out)
    check = (x == np.round(heart[0] + (y - heart[1]) * 0.7)) & (y > tall * 0.72) & (y < tall - 1)
    put(frame, y + top, x + left, np.where(check, 0.9, out))
