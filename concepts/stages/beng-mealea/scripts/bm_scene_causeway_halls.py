"""The far temple's long low parts: vaulted galleries with barred windows, and the posts of one whose roof is gone."""
from bm_scene_causeway_ruin import antefix


def gallery(ruin, left, right, foot, wall=11, roof=7, bay=9):
    """A long house: a plinth, barred windows between piers, a vault with lines of tiles and a ridge of leaves."""
    top = foot - wall
    ruin.box(left, top, right, foot, (3.6, 3.2, 2.8))
    ruin.row(foot - 1, left - 1, right + 1, (5, 4.6, 3.6))
    ruin.row(foot - 2, left, right, 1.6)
    for x in range(left + 3, right - 6, bay):
        ruin.box(x, top + 3, x + 5, foot - 3, 0.4)
        for bar in (x + 1, x + 3):
            ruin.box(bar, top + 3, bar + 1, foot - 3, 3)

        ruin.row(top + 2, x - 1, x + 6, 5)
        ruin.box(x + bay - 3, top + 2, x + bay - 2, foot - 2, 5)

    ruin.row(top, left - 2, right + 2, 1)
    for up in range(roof):
        inward = (up * up) // 9
        ruin.row(top - 1 - up, left - 2 + inward, right + 2 - inward, (5.4, 5, 4.2) if up in (0, 3) else (4 - up * 0.1, 3.6, 2.6))

    for x in range(left + 2, right - 1, 5):
        antefix(ruin, x, top - roof, 2, 5)

    return top - roof


def colonnade(ruin, left, foot, count, tall=11, gap=8, fallen=()):
    """Posts whose roof is gone, the sky between them; a lintel still lies on some."""
    for i in range(count):
        x = left + i * gap
        high = tall - (4 if i in fallen else 0)
        ruin.box(x, foot - high, x + 3, foot, 4)
        ruin.box(x, foot - high, x + 1, foot, 5.6)
        ruin.box(x + 2, foot - high, x + 3, foot, 1.4)
        ruin.row(foot - high - 1, x - 1, x + 4, (6, 5, 3))
        if i + 1 < count and i not in fallen and i + 1 not in fallen:
            ruin.box(x - 1, foot - high - 4, x + gap + 4, foot - high - 1, (4, 3.6, 3))
            ruin.row(foot - high - 5, x - 2, x + gap + 5, 6)
