"""What crosses the causeway in the Yeak's fight: the laterite block he throws, turning in the air,
standing and breaking up, and the log, the roof and the door the high water carries over the stones."""
import numpy as np
from PIL import Image

from pd_art import painting, pieces, trimmed

# the stone he holds in his hands (yeak-throw.png), dark to light
LATERITE = [(24, 14, 24), (62, 24, 32), (96, 40, 40), (122, 54, 46), (142, 72, 50), (178, 94, 48), (236, 178, 92)]
BLOCK = 32


def block():
    """The painting's flat block of cut laterite in the colours of the one in his hands."""
    stones = [piece for piece in pieces(painting('summit-props', None, 48), rows=True) if piece.size == (32, 32)]
    pixels = np.asarray(stones[0]).copy()
    solid = pixels[..., 3] > 0
    tone = pixels[..., :3].astype(float) @ np.array([0.4, 0.5, 0.1])
    level = np.digitize(tone, [26, 44, 62, 84, 108, 150])
    pixels[solid, :3] = np.array(LATERITE)[level[solid]]

    return pixels


def _edged(pixels):
    """A turned block is lit again from the upper left and has its dark outline back."""
    out = pixels.copy()
    solid = out[..., 3] > 0
    gone = lambda dx, dy: solid & ~np.roll(np.roll(solid, dx, 1), dy, 0)
    inner = solid & np.roll(solid, 1, 0) & np.roll(solid, 1, 1) & np.roll(solid, -1, 0) & np.roll(solid, -1, 1)
    out[inner & np.roll(~inner, 1, 0) & solid, :3] = LATERITE[5]
    out[inner & np.roll(~inner, 1, 1) & solid, :3] = LATERITE[5]
    out[inner & np.roll(~inner, -1, 0) & solid, :3] = LATERITE[1]
    out[inner & np.roll(~inner, -1, 1) & solid, :3] = LATERITE[2]
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        out[gone(dx, dy), :3] = LATERITE[0]

    return out


def turned(pixels, degrees, size):
    """Turned large and cut back to single pixels, so its colours stay its own."""
    whole = Image.new('RGBA', (size, size))
    whole.paste(Image.fromarray(pixels), ((size - BLOCK) // 2, (size - BLOCK) // 2))
    big = whole.resize((size * 8, size * 8), Image.NEAREST).rotate(-degrees, Image.NEAREST)
    small = np.asarray(big)[4::8, 4::8]

    return _edged(small)


def flight(size=48):
    stone = block()

    return [turned(stone, degrees, size) for degrees in (0, 28, 58, 90, 118, 148)]


def broken(stone, size, foot):
    """A crack runs down through it: it is about to go."""
    cracked = np.zeros((size, size, 4), np.uint8)
    top, left = foot - BLOCK, (size - BLOCK) // 2
    cracked[top:foot, left : left + BLOCK] = stone
    line = [16, 15, 15, 16, 17, 18, 18, 17, 16, 14, 13, 13, 14, 15, 17, 19, 20, 20, 19, 18, 16, 15, 14, 14, 15, 17, 18, 18, 17, 16, 15, 15]
    for y, x in enumerate(line):
        cracked[top + y, left + x : left + x + 2] = (*LATERITE[0], 255)
        cracked[top + y, left + x + 2] = (*LATERITE[2], 255) if y else cracked[top + y, left + x + 2]

    return cracked


def standing(size=48, foot=46):
    stone = block()
    whole = np.zeros((size, size, 4), np.uint8)
    left = (size - BLOCK) // 2
    whole[foot - BLOCK : foot, left : left + BLOCK] = stone

    return [whole, broken(stone, size, foot)]


def drift(cell, foot):
    """The log, the thatch and the door of `pd-flotsam`, each cut level where it lies in the water."""
    found = pieces(painting('flotsam', None, 40), rows=True)
    log, door, roof = found[0], found[2], found[4]
    out = []
    for piece, draught in ((log, 4), (roof, 9), (door, 1)):
        piece = trimmed(piece)
        picture = Image.new('RGBA', cell)
        left = foot[0] - piece.width // 2
        top = foot[1] + draught - piece.height
        picture.paste(piece.crop((0, 0, piece.width, piece.height - draught)), (left, top))
        out.append(np.asarray(picture))

    return out
