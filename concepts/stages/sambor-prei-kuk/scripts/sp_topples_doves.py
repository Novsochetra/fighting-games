"""The doves a fall frightens out of the tower, drawn pixel by pixel."""
import numpy as np

from sp_topples_shape import picture

# a dove in ten pixels, wings up, level and down: body, wing, shade, breast, eye
DOVE_TONES = {'b': (196, 176, 164), 'w': (236, 226, 208), 'g': (110, 104, 112), 'p': (214, 158, 122), 'k': (38, 30, 36)}
DOVE = [
    ['....w.....', '...wwg....', '...wwg....', '....wwg.bk', 'ggbbbbbbbp', '..gbbpppp.', '....pp....'],
    ['..........', '..........', '.wwww...bk', 'gggwwwbbbp', '..gbbbppp.', '....ppp...', '..........'],
    ['..........', '..........', '........bk', 'ggbbbbbbbp', '..gwwwppp.', '...wwgp...', '...wg.....'],
]
# the same dove further off, then a speck
FAR_DOVE = [['.w..w.', '.wggw.', 'gbbbpk'], ['......', 'wwbbww', '..bp..'], ['..bb.k', '.wggw.', 'w....w']]
SPECK = [['w.w', '.g.'], ['...', 'wgw'], ['.g.', 'w.w']]
DOVES = [((0, 0), (2.9, -2.1)), ((-9, 3), (3.4, -1.5)), ((6, 5), (2.2, -2.6)), ((-16, 1), (-2.6, -2.2)), ((12, 2), (3.8, -2.0))]


def dove_wings(i, bird):
    """a dove's picture on this frame: it is seen smaller as it flies off, each on its own beat"""
    near = i + bird % 3
    shapes = DOVE if near < 6 else FAR_DOVE if near < 11 else SPECK

    return shapes[[0, 1, 2, 1][(i + bird) % 4]]


def dove_frames(count=14, frame=(170, 104), foot=(76, 96)):
    """a handful of doves bursting up and away until they are out of sight"""
    frames = []
    for i in range(count):
        canvas = np.zeros((frame[1], frame[0], 4), np.uint8)
        for bird, ((x, y), (dx, dy)) in enumerate(DOVES):
            wing = dove_wings(i, bird)
            left = round(foot[0] + x + dx * i * 1.5) - len(wing[0]) // 2
            top = round(foot[1] + y + dy * i * 1.5) - len(wing) - (2 if (i + bird) % 4 == 3 else 0)
            for row, line in enumerate(wing):
                for column, mark in enumerate(line if dx > 0 else line[::-1]):
                    px, py = left + column, top + row
                    if mark != '.' and 0 <= px < frame[0] and 0 <= py < frame[1]:
                        canvas[py, px] = (*DOVE_TONES[mark], 255)

        frames.append(picture(canvas))

    return frames
