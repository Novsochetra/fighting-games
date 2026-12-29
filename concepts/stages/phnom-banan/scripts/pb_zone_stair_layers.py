"""The Naga Stair's own far layers: the hill's woods as they were laid for it, with the ordered trees
standing in them in place of the painted ones."""
from PIL import Image

from pb_layers_day_hillside import hillside, nearest_trees
from pb_layers_day_kit import aired, blank, cut, folded, laid_on, mirrored, tapered
from pb_layers_day_stair import TEAL
from pb_fit import shrunk
from pb_zone_stair_tools import BACKDROPS, np, olive, ordered, picture_of, pixels_of

RAIN_TREE = (2, 5, 440, 196)
PALMS = (134, 32, 241, 193)
PALE_TREE = (225, 5, 359, 193)
FIG = (326, 43, 474, 193)
# the width the ordered forest is taken at for the far shoulders, so that their trees are small
SMALL = 340
MID_BREAKS = ((56, 44, 1), (904, 46, -1))


def far_tree(name, box, share, air, colours=24):
    """An ordered tree at the size its distance gives it, some way into the air."""
    tree = olive(cut(ordered(name), box, gap=2))
    tree = shrunk(folded(tree, 24), width=round(tree.width * share)) if share < 1 else tree

    return aired(tree, TEAL, air, colours)


def mended(woods, breaks):
    """Where the sugar palms were taken out of the far hills their line breaks off upright: over so many
    columns beside each break (column, columns, side) the hill comes down as it goes up beyond it."""
    pixels = pixels_of(woods)
    for column, wide, side in breaks:
        for step in range(wide):
            mine, other = column + side * step, column - side * step
            hill = np.nonzero(pixels[:, other, 3])[0]
            open_rows = pixels[:, mine, 3] == 0
            down = step * step // wide // 2
            taken = hill[hill + down < pixels.shape[0]]
            taken = taken[open_rows[taken + down]]
            pixels[taken + down, mine] = pixels[taken, other]

    return picture_of(pixels)


def far():
    """641 columns: two shoulders of the hill with their sugar palms, the farther one almost air."""
    every = (0, 1, 2, 3, 4)
    faint = [(0, 44), (110, 50), (220, 30), (330, -4), (420, -2), (540, 26), (641, 46)]
    out = aired(hillside(641, faint, [(every, False), (every, True)], SMALL), '#b9c9b2', 0.6, 14)
    line = [(0, 14), (70, 20), (180, 52), (236, 50), (340, 12), (420, 6), (540, 44), (641, 62)]
    out.alpha_composite(aired(hillside(641, line, [(every, True), (every, False)], SMALL), '#8fb0a8', 0.46, 20))

    pixels = pixels_of(folded(out, 30))
    pixels[:92, 618:] = 0
    under = pixels[..., 3] == 0
    under[:150] = False
    pixels[under] = (70, 100, 102, 255)

    return picture_of(pixels)


def mid():
    """972 columns: the wooded side of the hill, high about the court, open where the plain shows, with
    one great rain tree over the torn stair."""
    line = [(0, -36), (110, -34), (240, -8), (300, -6), (420, -26), (560, -28), (720, 14), (972, 40)]
    woods = hillside(972, line, [((), False), ((), True), ((), False)])
    woods = mended(woods, MID_BREAKS)
    laid_on(woods, far_tree('trees-day', PALMS, 1, 0.08), 122, 172)
    laid_on(woods, far_tree('rain-tree', RAIN_TREE, 0.5, 0.06), 400, 168)

    return aired(woods, TEAL, 0.22, 44)


def near():
    """1540 columns: the crowns of the nearest trees low along the road, over them a tall pale tree and a
    crooked fig that the gallery's arch frames."""
    out = blank(1540)
    laid_on(out, far_tree('trees-day', PALE_TREE, 1, 0.16, 32), 150, 206)
    laid_on(out, far_tree('trees-day', FIG, 1, 0.2, 32), 880, 236)

    trees = aired(nearest_trees(), TEAL, 0.14, 32)
    low = blank(1180, 100)
    for piece, x, down in ((trees, -60, 14), (mirrored(trees), 418, 8), (trees, 890, 4)):
        low.alpha_composite(piece.crop((max(-x, 0), 0, 480, 100 - down)), (max(x, 0), down))

    laid_on(out, tapered(low, 0, 60), 0, 252)

    return folded(out, 44)


def front():
    """The day's own fronds and boughs with the shade of the near bank on them."""
    pixels = pixels_of(Image.open(BACKDROPS / 'stair-front.png').convert('RGBA'))
    pixels[..., :3] = (pixels[..., :3] * np.array((0.6, 0.72, 0.76)) + np.array((2, 8, 12))).astype(np.uint8)

    return picture_of(pixels)


if __name__ == '__main__':
    for name, build in (('st-far', far), ('st-mid', mid), ('st-near', near), ('st-front', front)):
        picture = build()
        picture.save(BACKDROPS / f'{name}.png', optimize=True)
        print(name, picture.size)
