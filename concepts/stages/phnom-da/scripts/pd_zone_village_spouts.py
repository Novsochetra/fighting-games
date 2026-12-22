"""Where the rain runs off the village: split bamboos out from under a deck and an eave, the stream that
leaves their tips, the crown it throws up in the headman's water jar; and two egrets that sit it out on
the back house's ridge."""
from pd_zone_village_matter import CANE, INK, blank, lashing, letters

STREAM = [(150, 160, 156), (206, 212, 200), (236, 240, 230)]


def gutter(length, fall):
    """Half a bamboo seen from its side, running down to its open tip on the left, the water a pale line
    along its lip, its cord at the end that is held."""
    canvas = blank(length + 1, 6 + fall)
    for x in range(length):
        y = 1 + round((length - 1 - x) * fall / (length - 1))
        joint = x in (4, length - 6)
        for down, level in enumerate((4, 3, 1)):
            canvas[y + down, x] = (*CANE[max(0, level - joint * 2)], 255)
        canvas[y + 3, x] = (*INK, 255)
        if canvas[y - 1, x, 3] == 0:
            canvas[y - 1, x] = (*(STREAM[2] if x < length - 3 else INK), 255)
    lashing(canvas, length - 4, 0, 3, 4)

    return canvas


# the stream's lumps from the top down: rows, first column, how many wide; it thins to a thread between them
LUMPS = ((6, 1, 3), (2, 2, 1), (9, 0, 4), (3, 1, 2), (1, 2, 1), (5, 1, 4), (7, 0, 3), (2, 1, 1), (4, 1, 3), (8, 1, 4))


def stream(width=5):
    """A roof's worth of storm falling: it comes in lumps, white at their heads and torn between, so that it is
    seen to run on down."""
    canvas = blank(width, sum(rows for rows, _, _ in LUMPS))
    y = 0
    for rows, left, wide in LUMPS:
        for step in range(rows):
            for across in range(wide):
                edge = across in (0, wide - 1) and wide > 2
                level = 0 if across == wide - 1 and wide > 1 else 2 if step > rows - 4 or (step + across) % 4 == 0 else 1
                canvas[y + step, left + across] = (*STREAM[level], 150 if edge else 255 if wide > 1 else 190)
        y += rows

    return canvas


CROWNS = (
    ['..w...w..', '...w.w...', '.w.lwl.w.', '..lwwwl..'],
    ['.w.....w.', '..w.w.w..', '...lwl...', '.lwwwwwl.'],
    ['....w....', '.w..l..w.', '..lwwwl..', '..lwwwl..'],
)
CROWN_INKS = {'w': STREAM[2], 'l': STREAM[1]}

EGRETS = (
    ['....ww..', '...wwoo.', '...w....', '...ww...', '..wwww..', '.wwwww..', 'gwwwwg..', '.gggg...', '...k....', '...k....'],
    ['........', '...ww...', '..wwwoo.', '..www...', '.wwwww..', '.wwwww..', 'gwwwwg..', '.gggg...', '...k....', '...k....'],
    ['....ww..', '..oowww.', '....w...', '...ww...', '..wwww..', '.wwwww..', 'gwwwwg..', '.gggg...', '...k....', '...k....'],
)
# as pale as the house they sit on
EGRET_INKS = {'w': (206, 214, 208), 'g': (152, 168, 168), 'o': (188, 156, 96), 'k': (74, 88, 92)}

SPOUTS = {
    'gutter-deck': lambda: gutter(20, 3),
    'gutter-eave': lambda: gutter(17, 2)[:, ::-1],
    'spout': stream,
    **{f'jar-crown-{i}': (lambda rows=rows: letters(rows, CROWN_INKS)) for i, rows in enumerate(CROWNS)},
    **{f'roof-egret-{i}': (lambda rows=rows: letters(rows, EGRET_INKS)) for i, rows in enumerate(EGRETS)},
}
