"""How squared blocks lie: lengths that fill a course, and courses of many heights over each other."""
from bm_kit_ashlar import block


def lengths(total, sizes, random):
    """Lengths that fill `total`, no two neighbours nearly alike."""
    out = []
    while sum(out) < total:
        size = int(random.integers(*sizes))
        if not out or abs(size - out[-1]) > 3:
            out.append(size)

    out[-1] -= sum(out) - total
    if out[-1] < sizes[0] * 0.6 and len(out) > 1:
        last = out.pop()
        out[-1] += last

    return out


def courses(wall, heights, sizes, look, slips=0.16):
    """A wall in level courses of many heights; now and then a block has slipped a pixel or two and shows the
    dark over it, and a tall one is two low ones."""
    height, width = wall.tones.shape
    top = 0
    for tall in heights:
        left = int(wall.random.integers(width))
        for wide in lengths(width, sizes, wall.random):
            slip = int(wall.random.integers(1, 4)) if wall.random.random() < slips else 0
            if tall > 15 and wide > 11 and wall.random.random() < 0.18:
                up = int(wall.random.integers(6, tall - 6))
                block(wall, (left, top, wide, up), look)
                block(wall, (left, top + up, wide, tall - up), look)
            else:
                block(wall, (left, top + slip, wide, tall - slip), look)

            left += wide

        top += tall
