"""The diggers' timber in the Deep, cut from chatgpt/mine-rail: the low boardwalk in the water, the walk over
it, the raft, the hung deck, the camp's upper deck with its rails. Aged brown, never orange.

    python pb_zone_deep_wood.py            # writes decks/pbDeep*.png and dress/dp-boardwalk.png
"""
import numpy as np

from pb_art import save
from pb_layers_cave_kit import read
from pb_zone_deep_lay import blank, flipped, lay
from pb_zone_deep_tones import luminance, pictured, rgb

DRAWN = 300
WOOD = np.array([rgb(tone) for tone in ('11191d', '2a231f', '453226', '644a33', '856543', 'a88557', 'c9aa77', 'e8d3a4')],
                np.uint8)
IRON = np.array([rgb(tone) for tone in ('11191d', '1c2a30', '31434a', '4c6066', '6f8283', '95a5a1', 'bcc7bd', 'dfe5d6')],
                np.uint8)
STEPS = (34, 58, 84, 112, 140, 172, 206)


def timbered(values, shade=0):
    """Wood keeps its grain in eight browns, what is grey becomes iron; `shade` steps darker."""
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    step = np.clip(np.digitize(luminance(values), STEPS) - shade, 0, 7)
    out = values.copy()
    out[..., :3] = np.where((red > blue + 24)[..., None], WOOD[step], IRON[step])
    out[values[..., 3] == 0] = 0

    return out


def part(left, top, right, bottom, shade=0):
    return timbered(np.asarray(read('mine-rail', DRAWN, True))[top:bottom, left:right].copy(), shade)


def long_beam(width, shade=0):
    """The prop's cross beam, as long as wanted: its grain runs on, turned round every other time."""
    grain, out = part(120, 81, 158, 90, shade), blank(width, 9)
    for number, x in enumerate(range(0, width, 34)):
        lay(out, flipped(grain) if number % 2 else grain, x, 0, left=4 if x else 0)

    return out


def post(height, shade=0):
    trunk, out = part(159, 92, 168, 125, shade), blank(9, height)
    for number, top in enumerate(range(0, height, 32)):
        lay(out, trunk, 0, top)

    return out


def planks(width, seed):
    """The edge of a floor of planks: a line of light, their ends with dark joints, the shade under them."""
    rng = np.random.default_rng(seed)
    out = blank(width, 5)
    x = 0
    while x < width:
        wide = int(rng.integers(7, 13))
        tone = int(rng.integers(3, 6))
        out[0, x:x + wide, :3] = WOOD[min(7, tone + 2)]
        out[1:3, x:x + wide, :3] = WOOD[tone]
        out[3, x:x + wide, :3] = WOOD[tone - 1]
        out[0:4, x + wide - 1:x + wide, :3] = WOOD[1]
        out[1, x + 1:x + 2, :3] = WOOD[min(7, tone + 1)]
        x += wide

    out[4, :, :3] = WOOD[0]
    out[..., 3] = 255

    return out


def brace(width, height, shade=1):
    """A slanting timber three pixels thick, lit along its upper edge, from low left to high right."""
    out = blank(width, height)
    for x in range(width):
        top = round((height - 4) * (1 - x / max(1, width - 1)))
        for row, tone in enumerate((5, 4, 3, 0)):
            out[top + row, x] = [*WOOD[max(0, tone - shade)], 255]

    return out


def framed(width, height, posts, braces=()):
    """A walk on posts: `posts` are [first column, how far down], `braces` [column, row, width, height, mirrored]."""
    out = blank(width, height)
    for x, row, wide, high, flip in braces:
        lay(out, flipped(brace(wide, high)) if flip else brace(wide, high), x, row)
    for x, foot in posts:
        lay(out, post(foot - 5, shade=1), x, 5)
    lay(out, long_beam(width), 0, 4)
    lay(out, planks(width, width), 0, 0)
    for x, _ in posts:
        lay(out, part(234, 106, 244, 116), x - 1, 4)

    return out


def raft():
    """Boards on two long logs, roped; seen from its side no log shows its end."""
    out = blank(64, 16)
    log = long_beam(56, shade=1)
    lay(out, log, 4, 6)
    out[13:15, 6:58, :3] = WOOD[1]
    out[13:15, 6:58, 3] = 255
    out[6:15, (4, 59)] = 0
    lay(out, planks(64, 5), 0, 0)
    for x in (10, 11, 30, 31, 51, 52):
        out[1:13, x] = [*(WOOD[6] if x % 2 else WOOD[5]), 255]

    return out


def rope(height):
    out = blank(3, height)
    for row in range(height):
        out[row, 0] = [*WOOD[5 if row % 4 < 2 else 3], 255]
        out[row, 1] = [*WOOD[7 if row % 4 < 2 else 5], 255]
        out[row, 2] = [*WOOD[2], 255]

    return out


def hung(width, up):
    """A deck on ropes up to the roof, `up` rows over its floor."""
    out = blank(width, up + 14)
    lay(out, long_beam(width, shade=1), 0, up + 4)
    lay(out, planks(width, 11), 0, up)
    for x in (6, 54, width - 10):
        lay(out, rope(up + 12), x, 0)
        out[up + 11:up + 14, x - 1:x + 4] = [*WOOD[6], 255]

    return out


def roof_beam():
    """The beam the hung deck's ropes are thrown over, held to the roof by two iron straps."""
    out = blank(124, 13)
    lay(out, long_beam(124, shade=1), 0, 2)
    out[11, :, :3] = WOOD[0]
    out[11, :, 3] = 255
    for x in (12, 60, 108):
        lay(out, rope(13), x, 0)
    for x in (2, 118):
        out[0:12, x:x + 4] = [*IRON[2], 255]
        out[0:12, x] = [*IRON[4], 255]
        out[(3, 8), x + 1] = [*IRON[6], 255]

    return out


def main():
    low = framed(116, 48, [(4, 48), (34, 48), (64, 48), (96, 48)], [(12, 12, 24, 26, False), (72, 12, 26, 26, True)])
    save(pictured(low), 'dress/dp-boardwalk.png')
    high = framed(128, 56, [(3, 32), (34, 56), (72, 56), (114, 56)],
                  [(43, 14, 30, 34, False), (81, 14, 34, 34, True)])
    save(pictured(high), 'decks/pbDeepWalk128.png')
    save(pictured(roof_beam()), 'dress/dp-mine-beam.png')
    save(pictured(raft()), 'decks/pbDeepFloat64.png')
    save(pictured(hung(112, 64)), 'decks/pbDeepHung112.png')
    camp = framed(96, 48, [(4, 48), (44, 48), (83, 48)], [(13, 14, 32, 26, False), (53, 14, 31, 26, True)])
    save(pictured(camp), 'decks/pbDeepCamp96.png')


if __name__ == '__main__':
    main()
