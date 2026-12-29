"""A pole at any lean, drawn pixel by pixel: round, lit from the upper left, its nodes marked. What the
Riverbank's works are lashed together from."""
import numpy as np
from PIL import Image

# dark to light, the first one the line round it
STRAW = ((62, 40, 28), (104, 70, 42), (146, 104, 58), (184, 140, 80), (214, 174, 108), (240, 212, 150))
SHADED = ((44, 34, 28), (74, 54, 38), (104, 78, 50), (130, 100, 62), (154, 122, 78), (178, 146, 96))
GREEN = ((34, 32, 26), (72, 80, 40), (118, 118, 52), (168, 158, 74), (212, 198, 112), (242, 232, 168))
WOOD = ((40, 28, 24), (78, 50, 36), (112, 76, 48), (148, 106, 66), (184, 140, 90), (216, 180, 126))


def pole(out, ends, half, ramp=STRAW, **look):
    """Lays a pole on the picture `out` from one end to the other, `half` its half width (or that at each
    end), a node every `node` pixels, `lined` with a dark outline or only on its shaded side."""
    (ax, ay), (bx, by) = ends
    first, last = half if isinstance(half, tuple) else (half, half)
    long = float(np.hypot(bx - ax, by - ay))
    across, down = (bx - ax) / long, (by - ay) / long
    # the side that faces the light, whichever end the pole is drawn from
    if down * 0.5 - across * 0.86 > 0:
        return pole(out, (ends[1], ends[0]), (last, first), ramp, **look)

    pixels = np.asarray(out).copy()
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    far = (x - ax) * across + (y - ay) * down
    side = -(x - ax) * down + (y - ay) * across
    wide = first + (last - first) * np.clip(far / long, 0, 1)
    inside = (far >= -0.5) & (far <= long + 0.5) & (np.abs(side) <= wide)

    share = side / np.maximum(wide, 0.5)
    tone = np.select([share < -0.62, share < -0.1, share < 0.4, share < 0.78], [4, 5, 3, 2], 1)
    node = (far + look.get('from_', 4)) % look.get('node', 11)
    tone = np.where(node < 1, np.maximum(tone - 2, 1), np.where(node < 2, np.minimum(tone + 1, 5), tone))

    if look.get('lined'):
        rim = (far >= -1.5) & (far <= long + 1.5) & (np.abs(side) <= wide + 1) & ~inside
        pixels[rim] = (*ramp[0], 255)

    pixels[inside, :3] = np.array(ramp)[tone][inside]
    pixels[inside, 3] = 255
    out.paste(Image.fromarray(pixels, 'RGBA'))

    return out


def lashing(out, x, y, wide=7, tall=4):
    """Rope wound round a joint: light and dark turns by turns, a loose end under it."""
    for row in range(tall):
        for column in range(wide):
            tone = (232, 212, 164) if (column + row) % 3 else (156, 124, 82)
            out.putpixel((x + column, y + row), (*(tone if row < tall - 1 else (110, 82, 54)), 255))
    out.putpixel((x + wide - 2, y + tall), (190, 160, 112, 255))

    return out
