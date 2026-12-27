"""The shards of this road's clay jars, painted by PixelLab (`pixellab/shards`) after the painted jar itself: the piece with the rim, one of
its side and a small one, each tumbling once over in eight turns. `pk_goods_pieces.py` lays them on its strip.

    from pk_pixellab_shards import shards
"""
from pk_pixellab_strips import coloured, inks, painted

CLAY = inks('#271813', '#3e251a', '#542c20', '#723b20', '#7f4f33', '#99572b', '#aa6c3f', '#d2a06c')
SHARDS, TURNS, RAW_CELL = ('rim', 'side', 'small'), 8, 16


def shards(cell):
    """For each shard its turns, in arrays `cell` wide and high, out of the middle of the raw pictures."""
    out = (RAW_CELL - cell) // 2
    box = (out, out, out + cell, out + cell)

    return [[coloured(painted(f'shards/{name}-{turn}', box), CLAY).round().astype('uint8') for turn in range(TURNS)] for name in SHARDS]
