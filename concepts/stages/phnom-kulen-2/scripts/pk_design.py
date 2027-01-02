"""The design of a zone as its own file in `scene/` lays it (`pk_lay.Zone`), without drawing it."""
import runpy
import sys

from pk_art import MISSION

SCENE = MISSION / 'scene'


def zone_of(name):
    sys.path.insert(0, str(SCENE))
    import pk_lay

    laid, draw = [], pk_lay.run
    pk_lay.run = lambda zone, arguments: laid.append(zone)
    runpy.run_path(str(SCENE / f'{name}.py'), run_name='__main__')
    pk_lay.run = draw

    return laid[0]
