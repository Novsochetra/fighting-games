"""What moves on the Sangker bridge and before it, out of the painted bamboo: the span that sags, shakes and tears (the
lake's plank frames, 66 x 87, its walk on row 8) and the toll bar at each height it swings through. Each is turned at its
painting's own size; Pixelize makes the pixels last."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_bamboo_parts import blank, cut, post_run as old_post_run, rope
from pb_bamboo_sheet import SCALE, enlarged, on_pixels
from pb_bridge_parts import broken_post, crossed_rope, deck_tones as gold, post_run
from pb_bridge_tones import deck_tones, held_tones

WIDTH, HEIGHT, WALK, LONG = 66, 87, 8, 64
# the pole one walks on, and where a rope holds it
THICK, TIES = 6, (1, 58)
TOLL, PIVOT = (112, 102), (27, 68)
# it gives a little, swings up, goes past its rest and settles
SWING = (0, 3, 14, 30, 46, 57, 63, 60)


def lying(pole):
    """a painted post laid down, its lit side up and its head to the right"""
    return pole.transpose(Image.ROTATE_270)


def weak():
    """one pole of bamboo from post to post, tied at both ends"""
    run = blank(LONG, THICK + 3)
    run.paste(lying(post_run(THICK, LONG)), (0, 0))
    for x in TIES:
        run.alpha_composite(tie(), (round(x * SCALE), 0))

    return run


def tie():
    knot = crossed_rope()

    return knot.resize((round(knot.width * 0.55), (THICK + 1) * SCALE), Image.LANCZOS)


def hanging(depth):
    run = gold(on_pixels(weak()))
    out = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    for x in range(LONG):
        down = WALK + round(depth * np.sin(np.pi * (x + 0.5) / LONG))
        out[down:down + len(run), x + 1] = run[:, x]

    return out


def torn():
    """the pole broken in two, each half hanging from its own end"""
    half, sheet = lying(broken_post(THICK, LONG // 2 - 2)), blank(WIDTH, HEIGHT)
    left = half.rotate(-58, Image.BICUBIC, expand=True)
    sheet.alpha_composite(left, (0, WALK * SCALE))
    sheet.alpha_composite(left.transpose(Image.FLIP_LEFT_RIGHT), (sheet.width - left.width, WALK * SCALE))

    return gold(on_pixels(sheet), WALK)


def span():
    out = Image.new('RGBA', (WIDTH * 3, HEIGHT))
    for i, frame in enumerate((hanging(0), hanging(1.6), torn())):
        out.alpha_composite(Image.fromarray(frame), (i * WIDTH, 0))

    return out


def crossed(front):
    """the painted crossed poles the bar lies on; `front` is only the arm it lies behind"""
    poles = next(piece for piece in cut(3) if piece.width in range(280, 310))
    large = poles.resize((345, 470), Image.LANCZOS)
    if front:
        large.paste((0, 0, 0, 0), (165, 0, 345, 470))
        large.paste((0, 0, 0, 0), (0, 200, 345, 470))
    sheet = blank(*TOLL)
    sheet.alpha_composite(large, (PIVOT[0] * SCALE - 172, TOLL[1] * SCALE - 470))

    return sheet


def bar(degrees, reach=72):
    """the bar about its pivot, thinner to its far end, and where its near end is"""
    long, near, half = (reach + 19) * SCALE, 19 * SCALE, 60
    pole = old_post_run(5, reach + 19).transpose(Image.ROTATE_90)
    square = Image.new('RGBA', (long * 2, long * 2))
    for x in range(long):
        tall = round(half * (1 - 0.35 * x / long))
        square.paste(pole.crop((x, 0, x + 1, pole.height)).resize((1, tall)), (long - near + x, long - tall // 2))
    sheet = blank(*TOLL)
    turned = square.rotate(degrees, Image.BICUBIC)
    corner = [PIVOT[0] * SCALE - long, PIVOT[1] * SCALE - long]
    sheet.alpha_composite(turned.crop((-corner[0], -corner[1], long * 2, long * 2)).crop((0, 0, *sheet.size)))
    turn = np.radians(degrees)

    return sheet, (PIVOT[0] - 19 * np.cos(turn), PIVOT[1] + 19 * np.sin(turn))


def toll(degrees, reach=72):
    """one of the Riverbank's stones, that weighs the bar's near end down hangs upright whatever its angle"""
    stone = Image.open(BACKDROPS / 'dress/rb-rocks-b.png').convert('RGBA').crop((0, 5, 14, 17))
    dark = Image.fromarray(held_tones(np.asarray(stone)))
    lying, (x, y) = bar(degrees, reach)
    sheet = crossed(front=False)
    sheet.alpha_composite(lying)
    sheet.alpha_composite(crossed(front=True))
    sheet.alpha_composite(enlarged(dark), ((round(x) - 6) * SCALE, min(TOLL[1] - 12, round(y) + 2) * SCALE))
    sheet.alpha_composite(rope().crop((0, 0, 60, 90)), (round((x - 2) * SCALE), round((y - 3.5) * SCALE)))

    return deck_tones(on_pixels(sheet), walk=TOLL[1])


def tolls():
    return [Image.fromarray(toll(degrees)) for degrees in SWING]
