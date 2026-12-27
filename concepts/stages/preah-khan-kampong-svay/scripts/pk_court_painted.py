"""Everything of the Garuda Court that is ChatGPT's own painting, one part after the other, or only those named.

    ~/flux3-env/bin/python pk_court_painted.py [sky wood streaks wall plinth covers house floor krut]
        [way way_plinth terrace terrace_water mynas] [storm_bank storm_burst storm_shade gale gust]

The two dust devils of his gale are `pk_pixellab_devil.py`'s.
"""
import runpy
import sys

FIGHT = ('sky', 'wood', 'streaks', 'wall', 'plinth', 'covers', 'house', 'floor', 'krut')
WAY_IN = ('way', 'way_plinth', 'terrace', 'terrace_water', 'mynas')
DUST = ('storm_bank', 'storm_burst', 'storm_shade', 'gale', 'gust')

if __name__ == '__main__':
    for part in sys.argv[1:] or (*FIGHT, *WAY_IN, *DUST):
        runpy.run_module(f'pk_court_painted_{part}', run_name='__main__')
