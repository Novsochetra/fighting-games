"""What lies half way out on the lake at Baray's Edge, every piece whole out of its painting and washed into
the lake's own air: a sandbar with old mooring stakes, an empty boat, a cormorant drying its wings, lotus.
"""
from np_art import MISSION, painting, pieces
from np_layers_water_kit import aired
from np_zone_edge_kit import olived, unplummed
from np_zone_edge_tone import AIR, settled


def sandbar():
    bar = pieces(painting(str(MISSION / 'chatgpt/sandbar-flat.png'), width=120), smallest=40)[0]

    return aired(settled(unplummed(bar), (0.84, 0.8, 0.7), 0.55, roof=135), AIR, 0.36, 12)


def moored():
    boat = pieces(painting('gallop-jumps-r2', width=126, colours=24), smallest=20)[2]

    return aired(settled(boat, (0.8, 0.78, 0.72), 0.8, roof=140), AIR, 0.36, 12)


def cormorant():
    return aired(unplummed(pieces(painting('life-birds', width=78, colours=24), smallest=20)[5]), AIR, 0.36, 12)


def lotus(kind):
    """0 leaves, one of them held up, 1 a thick stand, 7 a flower among its pads."""
    plant = pieces(painting('water-plants', width=86, colours=24), gap=0, smallest=20)[kind]

    return aired(settled(olived(plant), (0.8, 0.84, 0.76), 0.75, roof=150), AIR, 0.4, 12)


def on_the_lake(lake):
    """All of it set on the lake's layer: seen while the dyke's top is walked, under the sun's road and left of
    the island, hidden by the grove before that; the lotus comes in as the bar goes out."""
    for piece, x, row in [(sandbar(), 158, 133), (cormorant(), 126, 139), (moored(), 252, 139)]:
        lake.add(piece, x, row)

    for kind, x, row in [(0, 326, 141), (7, 346, 146), (0, 384, 149), (0, 566, 141), (7, 590, 147)]:
        lake.add(lotus(kind), x, row, foam=False)

    return lake
