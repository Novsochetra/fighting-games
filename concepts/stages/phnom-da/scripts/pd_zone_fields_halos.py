"""The light that stands round the zone's flames on the damp air: flat steps with worn edges, each step
faint, so it is neither a disc nor a screen of dots."""
import numpy as np

from pd_kit_matter import noise
from pd_zone_fields_tools import blank, picture

AMBER, EMBER = (255, 168, 74), (255, 140, 62)
# each light: how far it goes, how many steps it lets go in, how much its middle is seen, its colour, seed
HALOS = {
    'fields-halo': (27, 5, 92, AMBER, 3),
    'fields-halo-lamp': (22, 5, 84, AMBER, 5),
    'fields-halo-fire': (47, 7, 96, EMBER, 7),
    'fields-halo-small': (12, 3, 70, AMBER, 9),
}


def halo(reach, steps, most, colour, seed):
    y, x = np.mgrid[-reach:reach + 1, -reach:reach + 1]
    turn = np.arctan2(y, x)
    size = max(32, 2 * reach + 1)
    drift = noise((size, size), (9, 6), seed)[:2 * reach + 1, :2 * reach + 1]
    # thicker here and there, as the damp it lights is
    far = np.hypot(x, y * 1.14) / reach + 0.03 * np.sin(turn * 3 + seed) + drift * 0.05
    level = np.ceil(np.clip(1 - far, 0, 1) * steps) / steps
    out = blank(*far.shape)
    out[..., :3] = colour
    out[..., 3] = (level ** 1.35 * most).round()
    out[out[..., 3] == 0] = 0

    return picture(out)


def halo_pieces():
    return {name: halo(*spec) for name, spec in HALOS.items()}
