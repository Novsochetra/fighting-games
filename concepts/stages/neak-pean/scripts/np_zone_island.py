"""The Island's scenery, into `assets/backdrops/neak-pean/`: the sky and its clouds (np_zone_island_sky.py),
the lake and its far shore (np_zone_island_lake.py), the round sanctuary between its two serpents in the lake (np_zone_island_temple.py,
_shore.py), the stone horse far out (np_zone_island_horse.py) and the great tree at the left
(np_zone_island_tree.py). Columns are screen columns, `PAD` more in the sanctuary's picture. The stone
before the water is np_zone_island_stone.py's; what stirs, np_zone_island_life.py's, _front.py's and
_glory.py's, to be run after this.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island.py
"""
import np_zone_island_horse as horse
import np_zone_island_lake as lake
import np_zone_island_shore as shore
import np_zone_island_sky as sky
import np_zone_island_temple as temple
from np_art import save
from np_settle import settled
from np_zone_island_kit import blank, lay
from np_zone_island_tree import tree_behind

PAD = 16
WIDE = 384 + PAD * 2
# the horse: his left column and the row he stands in the water on
HORSE = (82, 112)


def island_temple():
    out = blank(WIDE)
    lay(out, settled(horse.horse()), PAD + HORSE[0], HORSE[1])
    sanctuary = temple.sanctuary()
    out.alpha_composite(settled(shore.in_lake(sanctuary, temple.left_of(sanctuary), WIDE, PAD), 0.025))
    out.alpha_composite(settled(tree_behind(WIDE, PAD), 0.025))

    return out


def island_shore(beat):
    """The lake where the sanctuary and the horse stand in it, on one of its four beats."""
    out = blank(WIDE)
    statue, sanctuary = horse.horse(), temple.sanctuary()
    lay(out, horse.in_water(statue, beat), PAD + HORSE[0] - 4, HORSE[1] + statue.height // 2 + 3)
    out.alpha_composite(shore.mirrored(shore.in_lake(sanctuary, temple.left_of(sanctuary), WIDE, PAD), beat))

    return out


def layers():
    return {'island-sky': sky.island_sky(), 'island-clouds': sky.island_clouds(),
            'island-cloudbank': sky.island_cloudbank(), 'island-far': lake.island_far(),
            'island-temple': island_temple()}


if __name__ == '__main__':
    for name, picture in layers().items():
        save(picture, f'{name}.png')
