"""What the causeway's face wears: its kerb (`pd_zone_court_long_kerb.py`), what hangs over it, and
the shade and the light laid over it."""
from pd_zone_court_long_kerb import long_kerb
from pd_zone_court_root import root
from pd_zone_court_shade import shades
from pd_zone_court_vines import vines


def marks():
    return {**long_kerb(), **root(), **vines(), **shades()}
