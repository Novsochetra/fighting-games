"""The ruined laterite gallery of the second landing, brought down to the game's size by taking whole
courses and whole columns of blocks out of the picture, never by scaling it."""
from pb_zone_stair_tools import BACKDROPS, Image, cleared, keep, np, olive, ordered, picture_of, pixels_of

FOOT = 220
OUT = 53
# where the picture is cut in columns, and the rows each part loses
LEFT, POST, SPAN, RIGHT = (12, 88), (104, 176), (220, 327), (327, 384)
# the broken end on the right: down to each row, so many columns are gone
END = ((37, 52), (54, 44), (60, 25), (66, 28), (76, 24), (88, 31), (97, 27), (104, 34), (109, 18), (142, 0))


def every(first, last, count):
    """`count` rows spread evenly over a part, so roots that run aslant stay whole."""
    return {int(row) for row in np.linspace(first, last - 1, count)}


def without(pixels, rows):
    """The part with those rows gone, its foot where it was."""
    kept = [y for y in range(FOOT) if y not in rows]
    part = pixels[kept]
    gone = np.zeros((FOOT - len(kept), *part.shape[1:]), np.uint8)

    return np.concatenate([gone, part])


def broken_end(pixels):
    """The right end taken down course by course, each course's cut edge in its own shade."""
    width = pixels.shape[1]
    first = 0
    for last, gone in END:
        edge = width - gone
        pixels[first:last, edge:] = 0
        if gone:
            rim = pixels[first:last, edge - 2:edge]
            rim[..., :3] = (rim[..., :3] * np.array([0.55, 0.5, 0.6])).astype(np.uint8)

        first = last

    return pixels


def gallery():
    pixels = pixels_of(ordered('laterite-gate'))
    courses = set(range(121, 147)) | set(range(151, 178))
    left = without(pixels[:, slice(*LEFT)], set(range(27, 51)) | set(range(94, 119)) | every(124, 206, OUT - 25))
    post = without(pixels[:, slice(*POST)], courses)
    span = without(pixels[:, slice(*SPAN)], courses)
    right = without(pixels[:, slice(*RIGHT)], set(range(95, 95 + OUT)) | set(range(30, 46)))
    whole = np.concatenate([left, post, span, right], axis=1)
    rows = np.nonzero(whole[..., 3].any(axis=1))[0]
    ruin = picture_of(broken_end(whole[rows[0]:]))

    return olive(cleared(ruin, (76, 0, 96, 16)))


# the arch's columns and rows, and how dark the shade is that filled the wall's holes in the painting
ARCH = (95, 45, 220, 142)
SHADE = 42


def beside(mask):
    """the mask and every pixel that touches it, corners too"""
    padded = np.pad(mask, 1)

    return np.any([np.roll(padded, (y, x), (0, 1)) for y in (-1, 0, 1) for x in (-1, 0, 1)], axis=0)[1:-1, 1:-1]


def opened():
    """The black that fills the arch between its broken courses is cut away, down to one dark line round the bricks, so
    the plain shows through it."""
    path = BACKDROPS / 'dress/st-gallery.png'
    pixels = np.asarray(Image.open(path).convert('RGBA')).copy()
    left, top, right, foot = ARCH
    part = pixels[top:foot, left:right]
    clear = part[..., 3] == 0
    dark = ~clear & (part[..., :3] @ np.array([0.3, 0.59, 0.11]) < SHADE)
    loose = dark & ~beside(~clear & ~dark)
    opening = clear
    while (wider := opening | (beside(opening) & loose)).sum() > opening.sum():
        opening = wider

    part[opening] = 0
    Image.fromarray(pixels).save(path, optimize=True)


if __name__ == '__main__':
    picture = gallery()
    print(picture.size)
    keep('st-gallery', picture, 24)
    opened()
