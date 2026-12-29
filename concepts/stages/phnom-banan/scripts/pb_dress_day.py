"""Cuts the dressing of the river, the bridge, the stair and the cliff path, their decks and road
props, writes their tables and draws the catalogue. Run from this folder:

    PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/flux3-env/bin/python pb_dress_day.py [catalogue.png]
"""
import sys

import pb_dress_day_bridge as bridge
import pb_dress_day_camp as camp
import pb_dress_day_catalogue as catalogue
import pb_dress_day_cliff as cliff
import pb_dress_day_covers as covers
import pb_dress_day_decks as decks
import pb_dress_day_life as life
import pb_dress_day_naga as naga
import pb_dress_day_ordered_big as ordered_big
import pb_dress_day_ordered_small as ordered_small
import pb_dress_day_river as river
import pb_dress_day_small as small
import pb_dress_day_sprites as sprites
import pb_dress_day_tables as tables
import pb_dress_day_trees as trees
from pb_dress_day_tools import MADE

DECKS = ('pbPalm160', 'pbPerch48', 'pbStage144', 'pbStage160', 'pbRoof80', 'pbRaft64', 'pbRope96',
         'pbRoots128', 'pbGalleryRoof80', 'pbPavilion128')


def main():
    # the ordered pictures after the older ones, so theirs is kept where a name is cut twice, and
    # the decks after them, as they take their thatch and stone from those cuts
    # the small life after the covers and the ordered pieces: its myna and macaques are the ones kept
    for part in (river, bridge, naga, trees, camp, small, cliff, covers, sprites,
                 ordered_big, ordered_small, life, decks):
        part.build()
    tables.write(MADE)
    if len(sys.argv) > 1:
        print(catalogue.draw_all(MADE, sys.argv[1], DECKS))
    groups = {}
    for piece in MADE.values():
        groups[piece['group']] = groups.get(piece['group'], 0) + 1
    print(len(MADE), groups)


if __name__ == '__main__':
    main()
