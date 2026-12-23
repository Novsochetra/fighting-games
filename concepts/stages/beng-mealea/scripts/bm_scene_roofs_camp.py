"""The raiders' camp on the third roof and their watch on the first, from the set pieces painted for it:
a stump of a tower with the slinger's step on it, the watch deck, a lean-to, the krama on its line and
the ridge's own leaf finials. Cloth and leaves are the only things here that move."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of, pieces, snapped
from bm_kit_matter import ramp
from bm_scene_roofs_cloth import awning, watch_cloth
from bm_scene_roofs_stump import stump
from bm_scene_roofs_tones import CHATGPT

CANE = ramp('#5c3a1c', '#96642a', '#c0822c', '#dc9c36', '#efb344', '#ffd97a')
EDGE = (20, 38, 58)


def piece(number):
    cut = pieces(snapped(CHATGPT / 'roof-camp.png'))[number][1]

    return onto(cut, palette_of([cut], 28))


def tower():
    """The stump of it that still stands. The slinger stands 40 rows up."""
    return stump(piece(0))


def legs(wide, tall):
    """The watch deck's posts and their crossed braces, long enough to stand clear of a man."""
    out = np.zeros((tall, wide, 4), np.uint8)
    y, x = np.mgrid[0:tall, 0:wide]
    for start, end in ((8, wide - 9), (wide - 9, 8)):
        middle = start + (end - start) * (y - 6) / (tall - 12)
        for reach, tone in ((2.6, None), (1.6, 3)):
            on = (np.abs(x - middle) < reach) & (y >= 5) & (y < tall - 5)
            out[on] = (*(EDGE if tone is None else CANE[tone]), 255)

        out[(np.abs(x - middle + 0.6) < 0.7) & (y >= 5) & (y < tall - 5)] = (*CANE[4], 255)

    for left in (4, wide - 10):
        out[:, left:left + 6] = (*EDGE, 255)
        for across, tone in ((1, 4), (2, 5), (3, 3), (4, 2)):
            out[:, left + across] = (*CANE[tone], 255)

        for node in range(9, tall, 13):
            out[node, left + 1:left + 5] = (*CANE[1], 255)
            out[node + 1, left + 1:left + 5] = (*CANE[5], 255)

        for lash in (6, tall - 7):
            out[lash - 2:lash + 2, left:left + 6] = (*CANE[2], 255)
            out[lash - 1, left + 1:left + 5] = (*CANE[5], 255)

    return Image.fromarray(out)


def watch():
    """The deck of the picture on longer legs, 48 rows from its boards to the roof; its cloth is a picture
    of its own, that moves."""
    whole = piece(1)
    head = watch_cloth(whole.crop((0, 0, whole.width, 44)))[1]
    under = legs(whole.width - 8, 44)
    out = Image.new('RGBA', (whole.width, 86))
    out.alpha_composite(under, (4, 42))
    out.alpha_composite(head, (0, 0))

    return out


def blown(cloth, line, beat, reach=2.2, wave=9.0):
    """Cloth in the wind from the left: each row under the line leans a little, more toward its hem."""
    pixels = np.asarray(cloth)
    out = np.zeros_like(pixels)
    for row in range(cloth.height):
        depth = max(0, row - line) / max(1, cloth.height - line)
        across = int(round(reach * depth * (0.7 + np.sin(beat * np.pi / 2 - row / wave * 2))))
        out[row] = np.roll(pixels[row], across, 0)

    return Image.fromarray(out)


def on_poles(whole, line, posts):
    """The poles of a picture and its cloth apart, so only the cloth blows."""
    pixels = np.asarray(whole)
    x = np.arange(whole.width)[None]
    pole = np.zeros((1, whole.width), bool)
    for first, last in posts:
        pole |= (x >= first) & (x < last)

    fixed = np.where((pole | (np.arange(whole.height)[:, None] < line))[..., None], pixels, 0).astype(np.uint8)
    loose = np.where(pole[..., None], 0, pixels).astype(np.uint8)

    return Image.fromarray(fixed), Image.fromarray(loose)


def frames(whole, line, posts, **wind):
    fixed, loose = on_poles(whole, line, posts)
    found = []
    for beat in range(4):
        out = Image.new('RGBA', whole.size)
        out.alpha_composite(blown(loose, line, beat, **wind))
        out.alpha_composite(fixed)
        found.append(out)

    return found


# the four cloths of the line by their columns, and what became of each: the first as it was hung, one that
# is folded double, a monk's yellow one, wider and longer, and one that has slipped off its peg
FIRST, DOUBLE, YELLOW, SLIPPED = (7, 22), (23, 36), (37, 51), (51, 66)
SAFFRON = ramp('#6b3414', '#95501a', '#bd701f', '#dc9128', '#efb03c', '#fbd36a')


def rehung(whole):
    pixels = np.asarray(whole).copy()
    out = pixels.copy()
    out[11:, FIRST[1]:SLIPPED[1]] = 0

    left, right = DOUBLE
    fringe = 27
    out[8:18, left:right] = pixels[8:18, left:right]
    out[18:22, left:right] = pixels[fringe:fringe + 4, left:right]
    out[12, left + 1:right - 1, :3] = (out[12, left + 1:right - 1, :3] * 0.62).astype(np.uint8)
    yellow(out, 37, 54, 9, 33)

    left, right = SLIPPED
    for x in range(left + 4, right):
        down = int((right - x) * 0.55)
        column = pixels[8:30, x - 1]
        out[8 + down:30 + down, x][column[:, 3] > 0] = column[column[:, 3] > 0]

    return Image.fromarray(out)


def yellow(out, left, right, top, foot):
    """A plain cloth in deep folds: each fold lit on its left, its hem a shade darker with a line in it."""
    for x in range(left, right):
        end = foot - (x - left) // 5 + (x % 6 == 0)
        fold = (4.4, 3.8, 3.0, 2.2, 1.4)[(x - left) * 5 // 6 % 5]
        for y in range(top, end):
            tone = fold - 0.8 * (y > end - 5) + 0.7 * (y < top + 2) - 1.2 * (y == end - 6)
            edge = x in (left, right - 1) or y == end - 1
            out[y, x] = (*(EDGE if edge else SAFFRON[int(np.clip(round(tone), 0, 5))]), 255)


def krama():
    return frames(rehung(piece(4)), 8, ((0, 7), (66, 72)))


def over_the_watch():
    return watch_cloth(piece(1).crop((0, 0, 48, 44)))[0]


def lean_to():
    return awning(piece(2))


def finials(first, last):
    """A few of the ridge's leaves on the stone they grow from, some of them broken."""
    whole = piece(5)
    lefts = (0, 15, 26, 38, 50, 62, 73, 88)

    return whole.crop((lefts[first], 0, lefts[last], 18))
