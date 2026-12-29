"""The mission's road props: what breaks for a prize, the raiders' barricade, and the plank walk
that falls from the cliff and the sagging span."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_dress_day_tools import bit, calm, canvas, lay, small, specks, stand
from pb_fit import folded

SPRITES = BACKDROPS.parents[1] / 'sprites' / 'lake'


def save(name, frames, colours=24):
    width, height = frames[0].size
    sheet = canvas(width * len(frames), height)
    for i, frame in enumerate(frames):
        lay(sheet, frame, i * width, 0)
    folded(specks(calm(sheet), 2), colours).save(SPRITES / f'{name}.png', optimize=True)


def framed(picture, width, height, foot):
    return stand(canvas(width, height), picture, (width - picture.width) // 2, foot)


def breakables():
    """Whole and broken in turn, in the order of the engine's kinds: jar, crate, basket, sack."""
    pairs = (('breakables-jars', 1, 0.52, 0, 0.55), ('breakables-crates-r2b', 1, 0.5, 0, 0.52),
             ('breakables-jars', 3, 0.7, 2, 0.58), ('breakables-crates-r2b', 3, 0.48, 2, 0.45))
    frames = []
    for painting, whole, factor, broken, share in pairs:
        frames.append(framed(small(bit(painting, whole), factor=factor), 48, 30, 30))
        frames.append(framed(small(bit(painting, broken), factor=share), 48, 30, 30))
    save('pb-breakables', frames)


def seasoned(picture):
    """The painting's grey green turned to sun-dried wood and sacking."""
    hsv = np.asarray(picture.convert('RGB').convert('HSV')).copy()
    green = (hsv[..., 0] > 38) & (hsv[..., 0] < 140)
    hsv[..., 0][green] = 24
    hsv[..., 1][green] = np.clip(hsv[..., 1][green] * 1.15, 0, 255)
    out = Image.fromarray(hsv, 'HSV').convert('RGB').convert('RGBA')
    out.putalpha(picture.getchannel('A'))

    return out


def fence():
    frames = []
    for index in range(3):
        piece = seasoned(bit('barricade-break', index))
        frames.append(framed(small(piece, factor=0.84), 68, 50, 50))
    save('pb-fence', frames)


def board(left, width):
    """One weathered plank seen from its edge, its light along the top."""
    out = canvas(width, 7)
    tones = ((236, 202, 132), (178, 134, 80), (148, 108, 66), (120, 84, 54), (92, 62, 46))
    for y in range(6):
        for x in range(width):
            tone = tones[min(4, y)]
            if (left + x * 3 + y * 5) % 17 < 3 and y > 0:
                tone = tones[min(4, y + 1)]
            edge = x in (0, width - 1) or y == 5
            out.putpixel((x, y), (40, 26, 26, 255) if edge else (*tone, 255))

    return out


def walk_piece():
    """A plank's length of walk (64 wide, its surface on row 8 of 40): boards, the pole under them,
    two pegs driven into the rock and a lashed strut from each."""
    out = canvas(66, 87)
    for x in (10, 50):
        for row in range(14, 40):
            column = x + (row - 14) // 3
            for dx, colour in enumerate(((214, 168, 94), (150, 108, 60), (62, 42, 34))):
                out.putpixel((column + dx, row), (*colour, 255))
        for dy, colour in enumerate(((160, 148, 130), (96, 86, 82), (48, 38, 40))):
            for column in range(x - 1, x + 5):
                out.putpixel((column, 14 + dy), (*colour, 255))
    for x in range(1, 65):
        for dy, colour in enumerate(((198, 156, 88), (140, 100, 58), (70, 46, 36))):
            out.putpixel((x, 13 + dy), (*colour, 255))
    for i, x in enumerate((1, 14, 27, 40, 53)):
        lay(out, board(i * 11, 12), x, 8 - (i == 2))
    for x in (7, 33, 58):
        for y in range(9, 17):
            out.putpixel((x, y), (232, 214, 164, 255) if y % 2 else (128, 98, 66, 255))

    return out


def shaking(whole):
    out = canvas(*whole.size)
    for left, width, drop in ((0, 14, 1), (14, 13, -1), (27, 13, 2), (40, 13, 0), (53, 13, 1)):
        lay(out, whole.crop((left, 0, left + width, whole.height)), left, drop)
    for x, y in ((6, 18), (22, 24), (45, 20), (58, 27), (31, 30)):
        out.putpixel((x, y), (214, 190, 140, 255))
        out.putpixel((x + 1, y + 2), (150, 130, 100, 255))

    return out


def falling(whole):
    out = canvas(*whole.size)
    for left, width, turn, at in ((0, 27, 24, (0, 10)), (27, 13, -12, (26, 26)),
                                  (40, 26, -28, (37, 12))):
        piece = whole.crop((left, 4, left + width, 42))
        lay(out, piece.rotate(turn, resample=Image.Resampling.NEAREST, expand=True), *at)

    return out


def planks():
    whole = walk_piece()
    save('pb-planks', [whole, shaking(whole), falling(whole)])


def build():
    breakables()
    fence()
    planks()
