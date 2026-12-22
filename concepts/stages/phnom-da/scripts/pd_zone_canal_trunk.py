"""The trunks of the old canal's dead trees, out of a painting: their bark in long plates, snapped branches, moss, the torn
end. Each is bent to its taper on the painting's own pixels, before Pixelize, so that no bark is squashed: thick where
its roots flare, thin where it broke, its upper side level. Graded to the canal's dead wood."""
import numpy as np
from PIL import Image

from pd_art import CACHE, cleared, painting, raw_path
from pd_zone_canal_gate_growth import LEAF
from pd_zone_canal_limbs import BARK, HEART

PAINTED = 'trunk-bridge-r2b'
# the painting's own pixels to one of the game's, what is taken of it from its flare to its splinters, and the rows
# its trunk lies between
GRAIN, TAKEN, BAND = 6, (366, 1176), (353, 496)
# how thick the drowned tree's is along its length, as shares of it
TAPER = [(0, 29), (0.1, 24), (0.3, 20), (0.6, 16.5), (0.86, 13), (1, 10.5)]
OVER, UNDER = 9, 12
# how light a pixel of the painting is for each tone of the bark
LIGHTS = (8, 30, 62, 98, 128, 165)
DAMP = (0.74, 0.76, 0.8)


def bent(across, taper, taken):
    """The painting's trunk `across` game pixels long, on its own pixels, tapering under a level upper side."""
    source = np.asarray(cleared(Image.open(raw_path(PAINTED))))
    columns = np.linspace(*taken, across * GRAIN, endpoint=False).astype(int)
    shares, thick = zip(*taper)
    size = np.interp(np.linspace(0, 1, across * GRAIN), shares, thick) * GRAIN / (BAND[1] - BAND[0])
    down = np.arange(-OVER * GRAIN, (round(max(thick)) + UNDER) * GRAIN)[:, None]
    rows = (BAND[0] + down / size[None]).astype(int)

    return Image.fromarray(source[np.clip(rows, 0, source.shape[0] - 1), columns[None]])


def pixelized(across, taper, taken):
    alone = bent(across, taper, taken)
    backed = Image.new('RGB', alone.size, (208, 0, 176))
    backed.paste(alone.convert('RGB'), (0, 0), alone.getchannel('A'))
    source = CACHE / f'canal-{PAINTED}-bent-{across}-{taken[0]}-{round(taper[0][1])}.png'
    backed.save(source)

    return np.array(painting(str(source), across, 24))


def trunk(across, taper=TAPER, taken=TAKEN):
    """One `across` game pixels long, its level upper side on row OVER."""
    pixels = pixelized(across, taper, taken)
    rgb = pixels[..., :3].astype(int)
    light = rgb @ np.array([0.3, 0.59, 0.11])
    solid = pixels[..., 3] > 0
    green = (rgb[..., 1] > rgb[..., 2] + 40) & (rgb[..., 1] >= rgb[..., 0] - 6)
    heart = ~green & (light > 112) & (np.arange(across) > across * 0.87)
    pixels[..., :3] = np.array(BARK)[np.digitize(light, LIGHTS)]
    pixels[green, :3] = np.array(LEAF)[np.digitize(light, (60, 90, 120))][green]
    pixels[heart, :3] = (np.array(HEART)[np.digitize(light, (150, 192))] * DAMP)[heart]
    pixels[~solid] = 0

    return pixels
