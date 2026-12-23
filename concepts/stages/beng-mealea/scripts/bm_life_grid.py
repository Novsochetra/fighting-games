"""How the animals are drawn: by hand, pixel by pixel, as rows of letters. Each letter is one step of
an ink; `ringed` lays the dark line round what is drawn, softer on the side the light comes from."""
import numpy as np
from PIL import Image


def key(**letters):
    """Letters to colours: `key(a=ROOT[3])`. A dot is clear."""
    return {letter: tuple(int(part) for part in np.asarray(colour).round()) for letter, colour in letters.items()}


def grid(text, colours):
    """A picture out of rows of letters; short rows are filled up with clear pixels."""
    rows = [row.strip() for row in text.strip().splitlines()]
    out = np.zeros((len(rows), max(len(row) for row in rows), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out[y, x] = (*colours[letter], 255)

    return Image.fromarray(out)


def grids(texts, colours):
    return [grid(text, colours) for text in texts]


def ringed(image, dark, soft=None):
    """One pixel wider each way: a line of `dark` round the picture, `soft` where it faces the light."""
    pixels = np.pad(np.asarray(image), ((1, 1), (1, 1), (0, 0)))
    solid = np.pad(pixels[..., 3] > 0, 1)
    below, right = solid[2:, 1:-1], solid[1:-1, 2:]
    above, left = solid[:-2, 1:-1], solid[1:-1, :-2]
    clear = ~solid[1:-1, 1:-1]
    out = pixels.copy()
    out[clear & (below | right | above | left)] = (*np.asarray(dark).astype(int)[:3], 255)
    if soft is not None:
        out[clear & (below | right) & ~above & ~left] = (*np.asarray(soft).astype(int)[:3], 255)

    return Image.fromarray(out)


def placed(size, parts):
    """Parts laid over each other, the first at the back: (picture, x, y)."""
    out = Image.new('RGBA', size)
    for picture, x, y in parts:
        layer = Image.new('RGBA', size)
        layer.paste(picture, (x, y))
        out.alpha_composite(layer)

    return out


def parted(under, piece, spot, shade):
    """`piece` over `under` with a line of `shade` where the two meet, so a wing never melts into the body
    it crosses."""
    line = placed(under.size, [(ringed(piece, shade), spot[0] - 1, spot[1] - 1)])
    pixels, body = np.asarray(line).copy(), np.asarray(under)[..., 3] > 0
    pixels[~body] = 0
    out = under.copy()
    out.alpha_composite(Image.fromarray(pixels))
    out.alpha_composite(placed(under.size, [(piece, *spot)]))

    return out


def banked(drawing, lean):
    """A flyer with one wing dropped: its columns slid down on one side and up on the other."""
    lines = drawing.split('|')
    wide, tall = len(lines[0]), len(lines) + 2
    out = [['.'] * wide for _ in range(tall)]
    for row, line in enumerate(lines):
        for column, letter in enumerate(line):
            slide = round(lean * (column - wide // 2) / (wide // 2))
            if letter != '.':
                out[row + 1 + slide][column] = letter

    return '\n'.join(''.join(line) for line in out)


def turned(image):
    return image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def recoloured(image, one, other):
    """Every colour of the key `one` as the same letter of `other`."""
    pixels = np.asarray(image)
    out = pixels.copy()
    for letter, colour in one.items():
        out[(pixels[..., :3] == colour).all(-1) & (pixels[..., 3] > 0), :3] = other[letter]

    return Image.fromarray(out)
