"""The Sanctuary of the Sun, one screen: the valley far below in the amber all round, a calm face tower on
each side, and the sanctuary in the middle over the terrace, its door lit from inside and the lintel over it
an empty hollow, Reahu's own place. The sun (118, 68) has open sky on every side.
"""
import numpy as np
from PIL import ImageDraw

from bc_art import painting, pieces
from bc_layers_temple_gallery_court import treeline
from bc_layers_temple_heart import rimmed
from bc_layers_temple_kit import by_light, canvas, dyed, field, image, lifted, noise, nth, pixels, put, smaller
from bc_layers_temple_read import asked
from bc_layers_temple_stones import halo
from bc_sun_terrace import RAILS, rail

HILLS = [(150, 128, 96), (122, 114, 98), (94, 100, 98), (72, 88, 96)]
CANOPY = [(44, 64, 78), (54, 76, 86), (72, 92, 92), (118, 116, 90)]
TOWER = [(54, 74, 92), (76, 95, 108), (106, 119, 118), (150, 146, 122), (206, 180, 126)]
HONEY = [(60, 76, 89), (94, 104, 104), (134, 131, 114), (178, 162, 126), (224, 198, 142)]
LEAF = [(42, 66, 74), (58, 84, 82), (84, 104, 84), (120, 128, 88)]
AMBER, FLAME, INSIDE = (248, 178, 88), (255, 230, 168), [(96, 78, 66), (148, 104, 66), (206, 146, 76)]
WATER = [(214, 158, 86), (244, 200, 116)]
HOLLOW = [(38, 52, 64), (52, 68, 78)]
TOWER, HONEY, LEAF = (lifted(ramp, 1.12) for ramp in (TOWER, HONEY, LEAF))
# the zone starts at this column of the standing layer, as one walks in from the left
PAD = 320
TEMPLE = {'middle': 207, 'foot': 152, 'scale': 0.72}


def ridge(out, base, tall, colour, seed):
    """One far line of forest: long swells, with crowns along the top."""
    width = out.shape[1]
    # crowns of every width: an even wave would read as beads
    crowns = noise(width, 5, seed + 20) * 2.6 + noise(width, 14, seed + 30) * 2.8
    line = base - np.round(noise(width, 83, seed) * tall + crowns)
    out[np.arange(216)[:, None] >= line[None]] = (*colour, 255)


def valley():
    """Forest behind forest in the light, the great reservoir as a bright line, and the near trees' roof."""
    out = np.zeros((216, 470, 4), np.uint8)
    for base, tall, colour, seed in zip((120, 123, 127, 131), (9, 7, 6, 4), HILLS, (3, 5, 8, 9)):
        ridge(out, base, tall, colour, seed)

    rows = np.arange(216)[:, None]
    water = field((216, 470), (46, 2), 12)
    for top, foot in ((117, 119), (125, 129), (134, 139)):
        band = (rows >= top) & (rows < foot) & (out[..., 3] > 0)
        out[band & (water > 0.42), :3] = WATER[0]
        out[band & (water > 0.68), :3] = WATER[1]

    picture = image(out)
    picture.alpha_composite(treeline(470, 148, [CANOPY[0], CANOPY[1], CANOPY[2], CANOPY[2]], 51, (9, 17)))
    picture.alpha_composite(treeline(470, 160, CANOPY, 52, (13, 24)))

    return picture


def face_towers():
    """Left and right of the sky's open middle; a little further off than the sanctuary."""
    out = canvas(580)
    left = smaller(max(pieces(painting('face-tower')), key=lambda part: part.width * part.height), height=146)
    gate = max(pieces(asked('drowned-gate'), smallest=200), key=lambda part: part.width * part.height)
    right = smaller(gate.crop((0, 0, gate.width, 236)), height=128)
    left = rimmed(by_light(left, TOWER, (56, 92, 122, 158)), 0.7)
    right = rimmed(by_light(right, TOWER, (66, 106, 138, 178)), 0.7)
    put(out, left, 187 + 46 - left.width // 2, 172)
    put(out, right, 187 + 303 - 52, 162)

    return out


def doorway(values, box):
    """The painting's black door becomes a room with a lamp on its floor: rings of light, dim at the lintel."""
    left, top, right, foot = box
    middle = (left + right) / 2
    for y in range(top, foot):
        for x in range(left, right):
            if values[y, x, 3] and values[y, x, :3].sum() < 110:
                away = np.hypot((x - middle) * 1.5, foot - y) / (foot - top)
                values[y, x, :3] = INSIDE[2 if away < 0.45 else 1 if away < 0.78 else 0]


def lintel():
    """The carved lintel whose middle is only a hollow the shape of a great head, two stone hands beside it."""
    whole = nth('reahu-lintel-r2', 1).crop((49, 0, 167, 53))
    small = smaller(whole, width=62)
    out = pixels(by_light(small, HONEY, (46, 84, 116, 158)))
    dark = pixels(small)[..., :3].astype(int).sum(axis=2) < 150
    middle = small.width // 2
    rows, columns = np.mgrid[:small.height, :small.width]
    inside = dark & (np.abs(columns - middle) < 9) & (rows < small.height - 4) & (out[..., 3] > 0)
    out[inside, :3] = HOLLOW[1]
    out[inside & (rows < small.height * 0.42), :3] = HOLLOW[0]

    return image(out)


def temple():
    whole = nth('sanct-skyline', 0)
    small = smaller(whole, height=int(whole.height * TEMPLE['scale']))
    values = pixels(small)
    painted = pixels(by_light(small, HONEY, (58, 96, 128, 164)))
    # lichen green only in the little tree on the roof: lower down it would speckle the carving
    painted[:34, :70] = pixels(dyed(small, HONEY, LEAF, HONEY, 0.12))[:34, :70]
    dark = (values[..., :3].astype(int).sum(axis=2) < 110) & (values[..., 3] > 0)
    painted[dark] = values[dark]
    middle = small.width // 2
    doorway(painted, (middle - 16, 60, middle + 18, small.height - 8))
    still = (painted[..., :3].astype(int).sum(axis=2) < 110) & (painted[..., 3] > 0)
    painted[still, :3] = HONEY[0]

    return rimmed(image(painted), 0.7)


def walls(out):
    """What stands along the back of the terrace: the gate one comes in by, then an old balustrade on both sides
    of the sanctuary."""
    gate, balustrade = rail(RAILS['gate']), rail(RAILS['balustrade'])
    put(out, gate, 0, 153)
    # its middle post and both breaks stand clear of the sanctuary
    put(out, balustrade.crop((0, 0, 132, balustrade.height)), PAD + 2, 153)
    put(out, balustrade.crop((252, 0, balustrade.width, balustrade.height)), PAD + 282, 153)


def sanctuary():
    out = canvas(PAD + 420)
    walls(out)

    house = temple()
    x = TEMPLE['middle'] + PAD
    put(out, house, x - house.width // 2, TEMPLE['foot'])
    head = lintel()
    put(out, head, x - head.width // 2, 99)
    out.alpha_composite(halo(26, AMBER, 4), (x - 26, 104))
    for lamp_x in (x - 52, x + 52):
        out.alpha_composite(halo(13, AMBER, lamp_x), (lamp_x - 13, 134))
        ImageDraw.Draw(out).rectangle((lamp_x - 1, 146, lamp_x, 148), fill=(*FLAME, 255))

    return out


def layers():
    return {'sanct-far': valley(), 'sanct-towers': face_towers(), 'sanct-temple': sanctuary()}
