"""How the openings under the Carved Gallery's plinth are painted: the wall's foot in shade, plain
courses, arched mouths, lamp niches, blind windows, light that falls and light that glows. Offsets
are the zone's, rows the screen's; the wall's picture starts 320 before the zone.
"""
import numpy as np

from bc_ec_lib import RAMPS, Brush

RAMPS['crypt'] = [(10, 20, 30), (18, 36, 46), (30, 54, 62), (48, 76, 78), (76, 102, 94), (122, 134, 110)]
# a cloudy noon seen through the wall
RAMPS['day'] = [(30, 54, 62), (72, 98, 96), (112, 136, 130), (146, 164, 154), (170, 182, 168), (190, 198, 180)]
RAMPS['glow'] = [(58, 44, 34), (98, 66, 38), (142, 96, 48), (190, 138, 70), (226, 180, 104), (250, 222, 150)]

BEFORE = 320
FOOT = 216
# from this row down the wall stands in the plinth's shade, a step darker each time
SHADES = ((160, 0.12), (168, 0.34), (178, 0.5), (190, 0.62))
DEEP = np.array((12, 28, 38))


def shaded(values):
    for (row, share), (end, _) in zip(SHADES, (*SHADES[1:], (FOOT, 0))):
        part = values[row:end, :, :3].astype(float)
        values[row:end, :, :3] = part + (DEEP - part) * share

    return values


class Under(Brush):
    """A brush over the whole wall whose x is a zone's offset."""

    def __init__(self, width, ramp, seed=1):
        super().__init__(width, FOOT, ramp, seed)

    def rect(self, x0, y0, x1, y1, tone):
        super().rect(x0 + BEFORE, y0, x1 + BEFORE, y1, tone)

    def courses(self, x0, x1, y0, y1, base=2):
        """Plain worn stones filling a place."""
        y = y0
        while y < y1:
            tall = min(self.dice.choice((7, 8, 9)), y1 - y)
            x = x0 - self.dice.randint(0, 8)
            while x < x1:
                wide = self.dice.randint(10, 19)
                left, right = max(x, x0), min(x + wide - 1, x1 - 1)
                tone = base + self.dice.choice((0, 0, 0, -1, 1))
                self.rect(left, y, right, y + tall - 1, 0)
                self.rect(left + 1, y + 1, right, y + tall - 1, tone)
                self.rect(left + 1, y + 1, right - 1, y + 1, tone + 1)
                x += wide

            y += tall


def arch_rows(middle, half, crown, foot):
    """A corbel arch: (row, left, right) from its crown down, in steps of stone."""
    steps = ((0, 0.3), (3, 0.55), (6, 0.75), (10, 0.9), (15, 1))
    for row in range(crown, foot):
        share = max(share for start, share in steps if row - crown >= start)
        yield row, middle - round(half * share), middle + round(half * share)


def mouth(brush, middle, half, crown, tone, rim=3):
    """An arched opening with a lit rim of dressed stones round it."""
    for row, left, right in arch_rows(middle, half + rim, crown - rim, FOOT):
        brush.rect(left, row, right, row, 3)
        brush.rect(left, row, left, row, 4)
        brush.rect(right, row, right, row, 1)

    for row, left, right in arch_rows(middle, half, crown, FOOT):
        brush.rect(left - 1, row, right + 1, row, 0)
        brush.rect(left, row, right, row, tone)


def culvert(brush, day, middle):
    """The moat's way in under the wall: ring behind ring, the pale day on the water at its end."""
    mouth(brush, middle, 21, 168, 1)
    for half, crown, tone in ((16, 171, 0), (13, 173, 2), (10, 175, 1)):
        for row, left, right in arch_rows(middle, half, crown, FOOT):
            brush.rect(left, row, right, row, tone)

    for row, half in enumerate((1, 2, 2, 3, 3, 4, 4, 4, 4, 4, 4, 4)):
        day.rect(middle - half, 174 + row, middle + half, 174 + row, 3 if row < 7 else 2)
        day.rect(middle - half, 174 + row, middle - half, 174 + row, 1)

    # reeds against it
    for x, tall in ((-3, 4), (-1, 6), (2, 3), (3, 5)):
        day.rect(middle + x, 185 - tall, middle + x, 185, 0)


def niche(brush, glow, x, top, lit=True):
    """A lamp's place in the wall, 13 wide; the lamp itself is dressing."""
    brush.rect(x - 9, top - 3, x + 9, top - 1, 3)
    brush.rect(x - 9, top - 3, x + 8, top - 3, 4)
    brush.rect(x - 7, top, x + 7, top + 16, 0)
    brush.rect(x - 9, top + 16, x + 9, top + 19, 3)
    brush.rect(x - 9, top + 16, x + 9, top + 16, 5 if lit else 4)
    if lit:
        for inset, tone in ((0, 0), (2, 1), (4, 2)):
            glow.rect(x - 6 + inset, top + 2 + inset * 2, x + 6 - inset, top + 15, tone)


def balusters(brush, x0, count, y0, y1):
    """A blind window of turned stone bars."""
    x1 = x0 + count * 6 + 2
    brush.rect(x0 - 3, y0 - 3, x1 + 2, y1 + 2, 3)
    brush.rect(x0 - 3, y0 - 3, x1 + 2, y0 - 3, 4)
    brush.rect(x0, y0, x1 - 1, y1, 0)
    for i in range(count):
        x = x0 + 2 + i * 6
        brush.rect(x, y0, x + 3, y1, 2)
        brush.rect(x, y0, x, y1, 4)
        brush.rect(x + 3, y0, x + 3, y1, 1)
        for y in range(y0 + 3, y1, 6):
            brush.rect(x - 1, y, x + 4, y, 3)


def lit(values, spot, reach, colour, shares=(0.46, 0.3, 0.16)):
    """Lamplight on the stone behind it: steps of warmth with an uneven edge, never a smooth ball."""
    (x, row), (wide, tall) = (spot[0] + BEFORE, spot[1]), reach
    rows, columns = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    away = np.hypot((columns - x) / wide, (rows - row) / tall)
    uneven = 0.07 * np.sin(columns * 0.9 + rows * 0.5) + 0.05 * np.sin(rows * 1.7 - columns * 0.4)
    steps = np.linspace(0, 1, len(shares) + 1)[1:]
    near = away + uneven
    for share, inner, outer in zip(shares, (-1, *steps[:-1]), steps):
        ring = (near >= inner) & (near < outer) & (values[..., 3] > 0) & (rows >= 124)
        part = values[ring][:, :3].astype(float)
        values[ring, :3] = part + (np.array(colour) - part) * share

    return values


def shaft_of_day(values, top, foot, colour):
    """A slanted beam from a hole (`top`: row, left, right) to where it lands (`foot`, the same). It
    fills with lit air, so the joints behind it hardly show, or it would read as rungs."""
    (start, left, right), (end, low_left, low_right) = top, foot
    air = np.array((104, 122, 112), float)
    for row in range(start, end):
        far = (row - start) / (end - start)
        x0 = round(left + (low_left - left) * far) + BEFORE
        x1 = round(right + (low_right - right) * far) + BEFORE
        middle = x0 + (x1 - x0) * 3 // 5
        for first, last, share, light in ((x0, x1, 0.62, 0), (x0 + 3, middle, 0.8, 0.3)):
            beam = values[row, first:last, :3].astype(float)
            tone = air + (np.array(colour) - air) * light * (1 - far * 0.4)
            values[row, first:last, :3] = beam + (tone - beam) * share * (1 - far * 0.3)

    return values
