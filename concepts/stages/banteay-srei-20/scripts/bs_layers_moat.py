"""Moat Causeway's layers, the last dark before sunrise: the enclosure wall and its palms across
the water (far), two smoke columns over it, the moat's water, the rice bank with its stilt house,
straw stack, rain tree and buffalo (mid), torches, a spirit post, the raiders' tent and reeds (near),
dark rice, lotus and a mooring post passing in front, and the mist on the water.
"""
from bs_art import save
from bs_cut import keyed
from bs_layer_kit import band, columns, faded_ends, finished, front, hazed, joined, strip, toward, veil
from bs_smoke import noise, plume
import numpy as np
from PIL import Image
from bs_art import dithered_alpha
from bs_art import resized, trimmed

ZONE = 'moat'


def far():
    whole = band('bs-moat-far', (0, 129, 1568, 475), 0.2)
    gateless = band('bs-moat-far', (0, 129, 880, 475), 0.2)
    wall = faded_ends(joined([whole, gateless]), 14)
    wall = hazed(wall, ZONE, 0.32, foot_extra=0.12)

    return finished(strip(wall.width, [(wall, 0, 172)]), 40)


def smoke():
    # two plumes off the citadel's fires across the moat, lit red from below, thinning into the teal
    colours = ((236, 118, 52), (40, 40, 46), (240, 160, 116), (84, 100, 108))
    plumes = [plume(170, 104, colours, seed=3, lean=0.7), plume(150, 92, colours, seed=8, lean=0.55)]

    return finished(strip(520, [(plumes[0], 110, 170), (plumes[1], 330, 172)]), 32)


def water():
    surface = trimmed(resized(keyed('bs-moat-water', box=(0, 150, 1250, 470)), 0.15))
    surface = toward(surface, (40, 78, 88), 0.18)

    return finished(strip(surface.width * 4, [(surface, i * surface.width, 216) for i in range(4)]), 32)


MID = [(20, 345), (345, 690), (695, 868), (868, 1290), (1290, 1500)]


def mid():
    bank = band('bs-moat-mid', (0, 34, 1568, 672), 0.14)
    palms, house, straw, tree, buffalo = columns(bank, [(round(a * 0.14), round(b * 0.14)) for a, b in MID])
    grass = bank.crop((0, bank.height - 14, bank.width, bank.height))
    reeds = band('bs-moat-near', (1225, 93, 1523, 572), 0.13)
    items = [(grass, x, 188) for x in range(0, 760, grass.width - 2)]
    items += [(palms, 10, 186), (house, 120, 186), (straw, 196, 186), (tree, 300, 186)]
    items += [(buffalo, 380, 186), (palms, 470, 186), (reeds, 610, 188), (reeds, 700, 188)]

    return finished(hazed(strip(760, items), ZONE, 0.16, foot_extra=0.1, top=100), 48)


def near():
    found = [band('bs-moat-near', box, 0.2) for box in (
        (49, 439, 114, 572), (313, 365, 382, 571), (416, 378, 510, 571), (528, 286, 669, 572),
        (646, 374, 1046, 572), (1225, 93, 1523, 572))]
    post, tripod, tripod_b, spirit, tent, reeds = found
    items = [(tent, 40, 182), (tripod, 140, 182), (spirit, 210, 182), (reeds, 300, 186)]
    items += [(post, 420, 184), (post, 440, 184), (tripod_b, 520, 182), (reeds, 640, 186), (tripod, 780, 182)]

    return finished(hazed(strip(900, items), ZONE, 0.08), 48)


def front_strip():
    found = [band('bs-moat-front', box, 0.11) for box in (
        (13, 333, 411, 672), (419, 514, 558, 672), (559, 252, 1317, 672), (1353, 389, 1561, 672))]
    rice, stone, lotus, mound = [front(piece, ZONE) for piece in found]
    items = [(rice, 60, 234), (lotus, 380, 238), (stone, 620, 226), (mound, 840, 236), (rice, 980, 236)]

    return finished(strip(1100, items), 32)


def mist():
    # low wisps lying apart on the water, never one flat band: the painted mist kept only where a
    # slow noise is high, so it breaks into separate drifting tongues
    sheet = veil('bs-fx-mist', (0, 440, 1568, 672), 0.5, gain=0.8, tint=(196, 226, 222), most=90, squash=0.22)
    values = np.asarray(sheet).astype(float)
    patches = noise(values.shape[0], values.shape[1], 21, 40)
    values[..., 3] *= np.clip((patches - 0.5) * 3, 0, 1)
    sheet = dithered_alpha(Image.fromarray(values.astype(np.uint8), 'RGBA'), levels=(0, 45, 90))

    return strip(sheet.width * 2, [(sheet, 0, 198), (sheet, sheet.width, 198)])


LAYERS = {
    'moat-far': far,
    'moat-smoke': smoke,
    'moat-water': water,
    'moat-mid': mid,
    'moat-near': near,
    'moat-front': front_strip,
    'moat-mist': mist,
}

if __name__ == '__main__':
    for name, make in LAYERS.items():
        image = save(make(), f'{name}.png')
        print(name, image.size)
