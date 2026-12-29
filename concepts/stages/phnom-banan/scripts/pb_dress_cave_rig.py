"""What hangs and holds: the timber props, pulleys and hooks."""
from pb_dress_cave_draw import IRON, TIMBER, bar, block, dot, pole, rope
from pb_dress_cave_tools import canvas, outlined, still


def wheel(out, x, y, radius):
    for across in range(-radius, radius + 1):
        for down in range(-radius, radius + 1):
            far = (across * across + down * down) ** 0.5
            if far <= radius + 0.3:
                tone = (4 if across + down < 0 else 2) if far > radius - 1.4 else 1 + (across % 3 == 0)
                dot(out, x + across, y + down, IRON[tone])

    dot(out, x, y, IRON[4])


def grain(out, x, top, foot):
    for y in range(top, foot):
        if y % 13 < 9:
            dot(out, x, y, TIMBER[1])
        if (y + 5) % 17 < 8:
            dot(out, x + 2, y, TIMBER[3])


def prop(height):
    """Two posts, a lintel wedged under the roof and a brace at each corner."""
    out = canvas(44, height)
    for x in (4, 34):
        block(out, (x, 6, x + 6, height), TIMBER, x)
        grain(out, x + 2, 9, height - 3)
    block(out, (0, 0, 44, 7), TIMBER, 7, chips=4)
    pole(out, (10, 18), (18, 7), TIMBER, 3, 0)
    pole(out, (33, 18), (25, 7), TIMBER, 3, 0)
    for x in (5, 35):
        bar(out, (x, 8, x + 4, 10), IRON[2])
        bar(out, (x, height - 12, x + 4, height - 10), IRON[2])

    return outlined(out)


def hook_rope(length):
    """A rope with an iron eye and an open hook at its end."""
    out = canvas(11, length)
    rope(out, (5, 0), (5, length - 11))
    rope(out, (6, 0), (6, length - 11))
    for x, y, tone in ((4, 11, 3), (5, 12, 4), (6, 11, 2), (7, 10, 2), (4, 10, 3), (7, 11, 1)):
        dot(out, x, length - y + 1, IRON[tone])
    for y in range(3, 10):
        dot(out, 6, length - y, IRON[3])
        dot(out, 7, length - y, IRON[1])
    for x, y, tone in ((5, 2, 3), (4, 2, 4), (3, 2, 3), (2, 3, 3), (2, 4, 4), (6, 3, 2), (5, 1, 1),
                       (4, 1, 1), (3, 1, 2), (2, 5, 2)):
        dot(out, x, length - y, IRON[tone])

    return outlined(out)


def pulley(length):
    """A block on a strap, its wheel between two cheeks, a fall of rope on either side."""
    out = canvas(15, length)
    for x in (4, 10):
        rope(out, (x, 8), (x, length - 1 if x == 4 else length - 9))
    block(out, (1, 0, 14, 3), TIMBER, length)
    bar(out, (6, 3, 9, 5), IRON[2])
    wheel(out, 7, 8, 4)
    for x, y, tone in ((9, 9, 3), (10, 9, 4), (11, 8, 2), (10, 8, 1), (10, 7, 3)):
        dot(out, x, length - y, IRON[tone])

    return outlined(out)


def rig_pieces():
    out = {}
    for height in (56, 80):
        out[f'dp-prop-{height}'] = still(prop(height), behind=True, sink=1)
    out |= {f'dp-hook-{length}': still(hook_rope(length)) for length in (24, 40, 64)}
    out |= {f'dp-pulley-{length}': still(pulley(length)) for length in (32, 56)}

    return out
