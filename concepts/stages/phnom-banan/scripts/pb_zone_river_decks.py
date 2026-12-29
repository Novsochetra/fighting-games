"""The Riverbank's bamboo works, seen from the side: long split bamboo over lashed posts, cut from the
ordered bridge (`chatgpt/bamboo-bridge`), and the toll bar on its forked post, drawn at every height it
swings through as the way opens.

    PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/flux3-env/bin/python pb_zone_river_decks.py
"""
import numpy as np
from PIL import Image

from pb_art import save
from pb_dress_day_tools import calm, canvas, columns, graded, lay, rows, small, trim
from pb_fit import folded
from pb_zone_river_layers import parts
from pb_zone_river_poles import GREEN, SHADED, STRAW, WOOD, lashing, pole

# the ordered span's own rows: its hand rope and its floor
RAIL, FLOOR = (0, 14), (14, 22)


def aged(picture, strength=1.0):
    """The ordered bamboo is bright orange: sun and river have bleached ours to straw."""
    return graded(calm(picture), (0.9 * strength, 0.97 * strength, 0.98 * strength), 0.74, (4, 6, 6))


def band(top, foot, *spans):
    return columns(rows(parts('bamboo-bridge')[0], (top, foot)), *spans)


def finished(name, picture):
    save(folded(calm(picture), 16), f'decks/{name}.png')


def under(out, top, deep=16):
    """The deck's own shade on what stands under it, thinning out in three steps."""
    pixels = np.asarray(out).astype(float)
    for first, share in ((0, 0.66), (deep // 3, 0.78), (2 * deep // 3, 0.9)):
        pixels[top + first:top + first + deep // 3, :, :3] *= (share, share * 1.0, min(1, share * 1.04))

    return Image.fromarray(pixels.round().astype(np.uint8), 'RGBA')


def stage():
    """144 wide over the culvert: its end posts stand on the lips, the rest down in the bed. A hand rope
    along its left half; the right is open, where the loads swing in."""
    walk = RAIL[1]
    out = canvas(150, walk + 56)
    posts = ((5, 40), (37, 56), (75, 56), (112, 56), (143, 40))
    for (left, deep), (right, other) in zip(posts, posts[1:]):
        low = walk + min(deep, other) - 14
        pole(out, ((left + 3, low), (right - 2, walk + 10)), 1, SHADED, node=17)
        pole(out, ((left + 3, walk + 10), (right - 2, low)), 1, SHADED, node=15)
    for x, deep in posts:
        pole(out, ((x, walk + 6), (x, walk + deep)), 3, STRAW, node=12, from_=x)
        lashing(out, x - 4, walk + 9, 8, 3)
    out = under(out, walk + 6)
    lay(out, aged(band(*FLOOR, (2, 60), (71, 119), (122, 166))), 0, walk)
    lay(out, aged(band(*RAIL, (8, 92)), 0.94), 3, 0)
    finished('pbRiverStage144', out)


def perch():
    """48 wide, for one man with a sling: two posts 48 tall under a lashed floor, a stay behind his back."""
    walk = 12
    out = canvas(56, walk + 48)
    pole(out, ((10, walk + 34), (45, walk + 9)), 1, SHADED, node=17)
    pole(out, ((10, walk + 9), (45, walk + 34)), 1, SHADED, node=15)
    for x in (8, 47):
        pole(out, ((x, 0 if x == 8 else walk - 3), (x, walk + 48)), 3, STRAW, node=13, from_=x)
        lashing(out, x - 4, walk + 9, 8, 3)
    out = under(out, walk + 6)
    lay(out, aged(band(*FLOOR, (2, 34), (142, 166))), 0, walk)
    finished('pbRiverPerch48', out)


TOLL = (112, 102)
PIVOT = (27, 71)
# it gives a little, swings up, goes past its rest and settles
SWING = (0, 3, 14, 30, 46, 57, 63, 60)


def forked(front):
    """The post with its fork; `front` is only the prong the bar lies behind."""
    out = canvas(*TOLL)
    x, y = PIVOT
    if front:
        pole(out, ((x - 1, y + 5), (x - 7, y - 9)), (2.4, 2), WOOD, node=40, lined=True)

        return out

    pole(out, ((x + 1, y + 5), (x + 8, y - 9)), (2.4, 2), WOOD, node=40, lined=True)
    pole(out, ((x, y + 4), (x, TOLL[1] - 5)), 3.4, WOOD, node=60, lined=True)
    foot = small(trim(calm(parts('camp-things')[0]).crop((48, 56, 76, 70))), width=25)
    lay(out, foot, x - 13, TOLL[1] - foot.height)

    return out


def toll():
    stone = small(calm(trim(parts('camp-things')[0].crop((83, 41, 103, 56)))), width=15)
    x, y = PIVOT
    strip = canvas(TOLL[0] * len(SWING), TOLL[1])
    for i, degrees in enumerate(SWING):
        out, turn = forked(front=False), np.radians(degrees)
        tip = (x + 76 * np.cos(turn), y - 76 * np.sin(turn))
        end = (x - 19 * np.cos(turn), y + 19 * np.sin(turn))
        pole(out, (end, tip), (3, 1.9), GREEN, node=11, lined=True)
        lay(out, stone, round(end[0]) - 6, round(end[1]) - 1)
        lashing(out, round(end[0]) - 2, round(end[1]) - 3, 6, 4)
        lay(out, forked(front=True), 0, 0)
        lay(strip, out, TOLL[0] * i, 0)

    # one palette, or the post would change colour as the bar goes up
    strip = folded(calm(strip), 16)
    for i in range(len(SWING)):
        save(strip.crop((TOLL[0] * i, 0, TOLL[0] * (i + 1), TOLL[1])), f'dress/rb-toll-{i}.png')


if __name__ == '__main__':
    stage()
    perch()
    toll()
