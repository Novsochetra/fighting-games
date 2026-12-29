"""The small animals are written a letter a pixel: at seven to twenty eight pixels a shrunk painting
breaks its legs and loses its eyes. Colours are taken from chatgpt/small-life and cave-life.
"""
from PIL import Image



def drawn(rows, inks):
    out = Image.new('RGBA', (max(len(row) for row in rows), len(rows)))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out.putpixel((x, y), (*inks[letter], 255))

    return out


def on_canvas(frames, hung=False):
    """One size for a motion's frames: feet on one row (their tops if it hangs), middles together."""
    width = max(frame.width for frame in frames)
    height = max(frame.height for frame in frames)
    out = []
    for frame in frames:
        canvas = Image.new('RGBA', (width, height))
        canvas.alpha_composite(frame, ((width - frame.width) // 2, 0 if hung else height - frame.height))
        out.append(canvas)

    return out


def placed(size, items):
    """(picture, x, y) laid on an empty canvas of `size`."""
    out = Image.new('RGBA', size)
    for picture, x, y in items:
        out.alpha_composite(picture, (x, y))

    return out


def changed(rows, spots):
    """The rows with a few pixels rewritten: {(x, y): letter}."""
    out = [list(row) for row in rows]
    for (x, y), letter in spots.items():
        out[y][x] = letter

    return [''.join(row) for row in out]
