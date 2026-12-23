"""The fig at the ferry. It stands in the moat right behind the landing stage and goes up out of the screen, so
the causeway's own scene ends behind its trunk and the open water of the crossing begins on its other side
(`cutAt`, beng-mealea-causeway-scene.js)."""
from bm_art import without_specks
from bm_inks import SUN
from bm_props_lines import grow
from bm_props_matter import blank, painted
from bm_scene_crossing_crowns import leaves
from bm_scene_crossing_parts import aired, clear, lay, sunlit

WIDE, TALL = 280, 190
# the column of the line it hides, which its trunk is never off
MIDDLE = 140
# it is a strangler's: nothing but roots that came down side by side and grew together. Their columns from the
# trunk's middle on these rows, and how broad each is at its two ends, the hindmost first
ROWS = (-12, 40, 88, 124, 148, 170, 190)
STRANDS = (
    ((-13, -15, -14, -19, -29, -46, -66), (15, 6)), ((13, 15, 15, 20, 31, 47, 64), (16, 6)),
    ((-1, 2, -1, 1, -2, 3, 0), (24, 14)), ((9, 6, 11, 12, 18, 27, 38), (15, 8)),
    ((-8, -10, -7, -11, -16, -24, -36), (16, 8)), ((3, -3, 5, 4, 8, 9, 14), (12, 8)),
    ((-4, 3, -3, -4, -7, -12, -17), (10, 8)), ((14, 10, 1, -5, -3, -4, -3), (6, 5)),
)
# its boughs leave the screen or end in leaves
BOUGHS = (
    (((-6, 52), (-22, 32), (-50, 19), (-86, 11), (-118, 13)), (12, 3)), (((6, 42), (26, 22), (60, 12), (104, 15)), (12, 3)),
    (((-40, 23), (-54, 7), (-62, -6)), (5, 3)), (((44, 16), (58, 3), (66, -8)), (5, 3)),
)
# its leaves: (middle, foot of the clump, width, height, seed), all cut by the screen's top
CROWN = ((-112, 25, 54, 30, 5), (-80, 18, 62, 34, 11), (-40, 12, 60, 30, 17), (0, 9, 60, 30, 13), (42, 12, 62, 30, 23), (84, 20, 64, 36, 29), (112, 26, 44, 28, 31))


def drawn(paths, seed):
    lines = blank(WIDE, TALL)
    for number, (path, broad) in enumerate(paths):
        grow(lines, [(MIDDLE + x, y) for x, y in path], broad, seed + number * 3, 'bark', base=0.56, swell=0.3)

    return painted(lines, 'moat')


def ferry_fig():
    out = clear(WIDE, TALL)
    out.alpha_composite(drawn(BOUGHS, 71))
    out.alpha_composite(drawn([(tuple(zip(columns, ROWS)), broad) for columns, broad in STRANDS], 40))
    for middle, foot, wide, tall, seed in CROWN:
        clump = leaves(wide, tall, seed)
        lay(out, clump, MIDDLE + middle - clump.width // 2, foot)

    return aired(sunlit(without_specks(out, 8), SUN['moat'], 0.3, 1), 0.08)
