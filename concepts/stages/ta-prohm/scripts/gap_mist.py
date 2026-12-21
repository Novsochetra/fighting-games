"""The mist in the Gallery Roof's gaps (gap-deep.png). The far roofs behind it ended on a line that showed
through, and the gallery far below started on another; the mist now closes before that line and lets
the gallery out slowly. `python3 gap_mist.py`.
"""
from chatgpt_tiles import OUT
from first_picture import first_picture

MIST = (216, 214, 168)
# the row the mist hides all behind it from, and the rows the gallery below comes out over
CLOSED = 30
GALLERY = (32, 72)


def eased(share):
    held = min(1, max(0, share))

    return held * held * (3 - 2 * held)


def main():
    gap = first_picture('gap-deep')
    first, last = GALLERY
    for y in range(gap.height):
        clear = eased((y - first) / (last - first))
        alpha = round(255 * eased(y / CLOSED))
        for x in range(gap.width):
            stone = gap.getpixel((x, y))
            mixed = (round(mist + (channel - mist) * clear) for mist, channel in zip(MIST, stone))
            gap.putpixel((x, y), (*mixed, alpha))

    gap.save(OUT / 'gap-deep.png')
    print('gap-deep', gap.size)


if __name__ == '__main__':
    main()
