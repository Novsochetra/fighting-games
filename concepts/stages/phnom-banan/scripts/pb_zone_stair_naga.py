"""The Naga Stair's rails: a scaled body on turned posts that follows the steps it is built for, and the
hoods it rears up into. The body is laid column by column, so its scales stay whole on the slope."""
from pb_zone_stair_tools import SAND, blank, keep, lay, mixed, mossed, np, painting, picture_of, pixels_of, ramped, snapped, trim

BODY = 22
PLINTH = 5
# the rows of the painted post that a lower one keeps: its head, its ball and its foot
POST_ROWS = (23, 27, 29, 31, *range(33, 43), 44, 46)
POST = len(POST_ROWS)
TALL = BODY + POST + PLINTH
STEP = 16


def stone(picture, share=0.68):
    return mixed(picture, ramped(picture, SAND, gamma=0.72), share)


def rail_parts():
    """The body's scales, one post and one block of the plinth, cut from the painted rail."""
    pixels = pixels_of(stone(trim(painting('naga-rail-b'))))
    post = pixels[list(POST_ROWS), 36:49]
    block = pixels[48:48 + PLINTH, 74:74 + STEP].copy()
    block[1:, 0, :3] = block[-1, :, :3].min(axis=0)
    block[-1, :, :3] = (block[-1, :, :3] * 0.6).astype(np.uint8)

    return pixels[:BODY, :119], picture_of(post), picture_of(block)


def line_of(steps, width):
    """The rise of the body over every column, from the middle of one step to the middle of the next."""
    smooth = np.interp(np.arange(width), [x for x, _ in steps], [rise for _, rise in steps])
    padded = np.pad(smooth, 8, mode='edge')

    return np.array([padded[i:i + 17].mean() for i in range(width)])


def rail(steps, broken=(False, False), seed=1, lead=()):
    """A rail over `steps`, each the middle of a step and its rise; the picture's foot is the lowest.
    `lead` is where the body comes from before its first post."""
    scales, post, block = rail_parts()
    width = steps[-1][0] + STEP // 2
    height = TALL + max(rise for _, rise in steps) + 2
    canvas = blank(width, height)
    for x, rise in steps:
        lay(canvas, block, x - STEP // 2, height - rise - PLINTH)
        lay(canvas, post, x - 6, height - rise - PLINTH - POST)

    body = np.zeros((height, width, 4), np.uint8)
    for x, rise in enumerate(line_of([*lead, *steps], width)):
        top = height - TALL - int(np.floor(rise + 0.5))
        body[top:top + BODY, x] = scales[:, x % scales.shape[1]]

    body = picture_of(body)
    for side, breaks in zip((-1, 1), broken):
        body = snapped(body, side, seed + side) if breaks else body

    return mossed(lay(canvas, body, 0, 0), seed, share=0.34)


def hood(name, box, dropped):
    """A reared hood with its tail to the right, its pedestal lowered by the rows `dropped`."""
    pixels = pixels_of(stone(trim(painting(name).crop(box))))
    kept = [y for y in range(pixels.shape[0]) if y not in dropped]

    return picture_of(pixels[kept])


def scaled(head, first, pedestal):
    """The hood's smooth tail grown over with the rail's own scales, from the column `first` on."""
    scales = rail_parts()[0]
    pixels = pixels_of(head)
    height, width = pixels.shape[:2]
    for x in range(first, width):
        rows = np.nonzero(pixels[:height - pedestal, x, 3])[0]
        breaks = np.nonzero(np.diff(rows) > 1)[0]
        top = rows[breaks[-1] + 1] if len(breaks) else rows[0]
        thick = rows[-1] - top + 1
        share = (x - first) / (width - first)
        for y in range(top, rows[-1] + 1):
            if (x * 5 + y * 3) % 8 / 8 < share * 1.4:
                pixels[y, x] = scales[(y - top) * (BODY - 1) // thick, (x - width) % scales.shape[1]]

    return picture_of(pixels)


def hooded(head, tail, over=2):
    """A hood grown together with the rail behind it, both on the same foot."""
    width = head.width + tail.width - over
    height = max(head.height, tail.height)
    canvas = blank(width, height)
    lay(canvas, tail, head.width - over, height - tail.height)

    return lay(canvas, head, 0, height - head.height)


def bridgehead(head, tail, rise):
    """The bridge's small hood on two courses, and its rail `rise` higher on the crest."""
    plinth = rail_parts()[2]
    canvas = blank(head.width + tail.width - 2, max(tail.height + rise, head.height + 2 * PLINTH))
    lay(canvas, tail, head.width - 2, canvas.height - rise - tail.height)
    for x in range(4, head.width - 8, STEP):
        lay(canvas, plinth, x, canvas.height - PLINTH)
        lay(canvas, plinth, x - 6, canvas.height - 2 * PLINTH + 1)

    return lay(canvas, head, 0, canvas.height - head.height - 2 * PLINTH + 2)


def flight(rises, lead=0, after=0):
    """Steps of a flight as `rail` takes them, with level blocks before and after it."""
    levels = [rises[0]] * lead + list(rises) + [rises[-1]] * after

    return [(STEP // 2 + i * STEP, rise - rises[0]) for i, rise in enumerate(levels)]


if __name__ == '__main__':
    great = scaled(hood('naga-heads-b', (0, 0, 115, 122), range(103, 111)), 44, 14)
    small = scaled(hood('naga-heads-b', (130, 0, 226, 122), range(66, 71)), 30, 14)
    print(great.size, small.size)
    keep('st-naga-first', mossed(hooded(great, rail(flight([0, 8, 16, 24, 32, 40, 48], after=2), (False, True), 3)), 5, 0.2), 24)
    keep('st-naga-last', rail(flight([0, 8, 16, 24, 32, 40], after=1), (True, True), 8), 20)
    crest = rail(flight([0, 0, 0]), (False, True), 11, lead=((-1, -9),))
    keep('st-naga-bridge', mossed(bridgehead(small, crest, 16), 6, 0.2), 20)
