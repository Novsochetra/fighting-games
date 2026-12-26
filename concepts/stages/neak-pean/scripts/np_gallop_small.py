"""The small things of the Gallop: what a hoof leaves on the water, the raft's lamp and the sandbar. Two pixels to a world pixel."""
import numpy as np
from PIL import Image

from np_art import cleared, graded, labelled, painting, pieces, trimmed
from np_fit import folded
from np_gallop_cut import STRIPS
from np_gallop_horse import LAKE, placed, row
from np_gallop_own import REWORK, aired, own_pixels, without_pink
from np_gallop_wet import lapped, steps
from np_settle import settled

LAMP = (26, 40)


def lit(picture, colours, floor=26, levels=4):
    """Light painted on black, as so many strengths of a few pale colours on nothing."""
    pixels = np.asarray(picture.convert('RGB')).astype(int)
    bright = pixels.max(-1)
    step = np.ceil(np.clip((bright - floor) / (255 - floor), 0, 1) * levels).astype(int)
    ramp = np.array(colours)
    out = np.zeros((*bright.shape, 4), np.uint8)
    out[..., :3] = ramp[np.clip(step - 1, 0, len(ramp) - 1)]
    out[..., 3] = step * 255 // levels

    return Image.fromarray(out)


def hoof_rings():
    marks = pieces(lit(painting('fx-hooves', keyed=False), [(148, 214, 204), (196, 236, 224), (238, 250, 236), (255, 255, 246)]), gap=6, rows=True)
    middle = [placed(ring, 24 - ring.width // 2, 8 - ring.height // 2, (48, 14)) for ring in marks[:4]]

    return row([middle[i] for i in (0, 1, 3, 2)])


# the small old lantern on the post of the edge's things, a rope's end at its top: where it is painted,
# how large one of its pixels is, and how far its body has swung in each frame
LANTERN, LANTERN_PIXEL = (770, 604, 866, 756), 4
SWINGS = (0, 1, 1, 0, 0, -1, -1, 0)
ROPE = 4


def lamp():
    """Dull brass, and lit only as much as a lamp is by day."""
    sheet = own_pixels(REWORK / 'edge-props.png', LANTERN_PIXEL)
    box = [round(edge * sheet.width / 1536) for edge in LANTERN]
    whole = graded(without_pink(sheet.crop(box)), (0.86, 0.84, 0.78), 0.72)

    labels, count = labelled(np.asarray(whole)[..., 3] > 0)
    largest = max(range(1, count + 1), key=lambda label: (labels == label).sum())
    pixels = np.asarray(whole).copy()
    pixels[labels != largest] = 0
    hung = trimmed(Image.fromarray(pixels))

    frames = []
    for swing in SWINGS:
        cell = Image.new('RGBA', LAMP)
        left = (LAMP[0] - hung.width) // 2
        cell.alpha_composite(hung.crop((0, 0, hung.width, ROPE)), (left, 0))
        cell.alpha_composite(hung.crop((0, ROPE, hung.width, hung.height)), (left + swing, ROPE))
        frames.append(cell)

    return row(frames)


# the painter's outline round the bar, and its foot where the lake wets it
EARTH = {'line': (124, 104, 66), 'wet': (150, 128, 84), 'soaked': (112, 112, 82)}
SHORE = 94


def beach():
    """Where the lake lies along the near shore: it comes toward us in the middle and draws back to
    both ends, in tongues of sand and small bays."""
    along = np.linspace(-1, 1, 415)
    rows = SHORE - 9 * along**4 - 3 * np.sin(along * 9 + 1) ** 2 + 2 * steps(415, 7, (6, 19))

    return rows.round().astype(int)


def shored(cell):
    """The outline is earth, not plum; the sand darkens toward the water, and goes on under it."""
    pixels = np.asarray(cell).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    pixels[(pixels[..., 3] > 0) & (red < 125) & (green < 72) & (blue > green - 8), :3] = EARTH['line']
    bands = steps(415, 8, (4, 12))
    # the shallows run out at both ends, as the bar does
    deep = (3 + 11 * (1 - np.linspace(-1, 1, 415) ** 4) + 4 * steps(415, 9, (5, 14))).astype(int)
    for x, row_ in enumerate(beach()):
        top = int(np.argmax(pixels[:, x, 3] > 0))
        if pixels[top, x, 3] == 0 or top > row_ - 2:
            pixels[:, x] = 0
            continue

        wet = 3 + round(bands[x] * 4)
        pixels[row_:, x] = 0
        pixels[row_ : row_ + deep[x], x] = (*EARTH['wet'], 255)
        pixels[max(top + 1, row_ - wet) : row_, x, :3] = EARTH['wet']
        pixels[max(top + 1, row_ - 2) : row_, x, :3] = EARTH['soaked']

    return Image.fromarray(pixels)


def sandbar():
    """The long bar seen from the side, its posts and ropes, paled a little by the lake's air."""
    flat = cleared(Image.open(STRIPS / 'sandbar-flat.png'))
    bar = trimmed(flat.resize((round(flat.width / 4.9), round(flat.height / 4.9)), Image.NEAREST))
    cell = Image.new('RGBA', (415, 114))
    bar = bar.crop((0, max(0, bar.height - 94), min(415, bar.width), bar.height))
    cell.alpha_composite(bar, ((415 - bar.width) // 2, 96 - bar.height))
    bar = graded(shored(folded(cell, 28)), (0.80, 0.77, 0.72), 0.6)

    # a calm lake: a third of the shore has a line of foam, and that is thin
    return lapped(aired(bar, 0.14), beach(), 3, clear=(0.7, 0.2), fade=(187, 0, 16), foam=(0.34, 150))


def main():
    hoof_rings().save(LAKE / 'np-hoof-rings.png', optimize=True)
    settled(lamp(), 0.02).save(LAKE / 'np-raft-lamp.png', optimize=True)
    sandbar().save(LAKE / 'np-sandbar.png', optimize=True)


if __name__ == '__main__':
    main()
