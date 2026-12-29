"""The bats of the river of bats, from chatgpt/bat-small, at any size: a small one is set anew from how much of
each pixel its shape covers, so its wing keeps its outline and its few tones."""
import numpy as np
from PIL import Image

from pb_art import cleared
from pb_layers_cave_kit import CHATGPT
from pb_zone_deep_tones import rgb

# left, top, right, bottom of the six poses of one beat, in a sheet taken as 420 px wide, and the snout in it
SHEET = 420
POSES = [(12, 28, 55, 84), (78, 36, 129, 84), (131, 52, 212, 84), (216, 54, 276, 101), (299, 54, 340, 108),
         (368, 32, 408, 84)]
SNOUTS = [(13, 69), (79, 69), (152, 65), (229, 68), (301, 69), (369, 69)]
# body, wing in the shade, wing, the light along its upper edge
NEAR = ('10181d', '232629', '3a322e', '86674a')
AWAY = ('18252c', '253136', '343a3a', '5a5548')
FAR = ('22363d', '2b4046', '37494c', '4a5a57')
COVERED = 0.4


def cells(values, box, scale):
    """How much of each new pixel the bat covers, and how much of that is wing."""
    left, top, right, bottom = [round(edge * values.shape[1] / SHEET) for edge in box]
    piece = values[top:bottom, left:right].astype(float)
    solid = piece[..., 3] > 128
    wing = solid & (piece[..., 0] > 110) & (piece[..., 0] > piece[..., 2] + 50)
    size = values.shape[1] / SHEET / scale
    high, wide = int(np.ceil(piece.shape[0] / size)), int(np.ceil(piece.shape[1] / size))
    cover, winged = np.zeros((high, wide)), np.zeros((high, wide))
    for row in range(high):
        for column in range(wide):
            place = (slice(int(row * size), int((row + 1) * size)), slice(int(column * size), int((column + 1) * size)))
            cover[row, column] = solid[place].mean()
            winged[row, column] = wing[place].sum() / max(1, solid[place].sum())

    return cover, winged


def pose(values, number, scale, tones):
    cover, winged = cells(values, POSES[number], scale)
    shown = cover > COVERED
    over = np.vstack([np.zeros((1, shown.shape[1]), bool), shown[:-1]])
    kind = np.where(winged > 0.55, 2, np.where(winged > 0.2, 1, 0))
    kind[shown & ~over & (winged > 0.1)] = 3
    palette = np.array([[*rgb(tone), 255] for tone in tones], np.uint8)
    out = palette[kind]
    out[~shown] = 0
    snout = [(SNOUTS[number][axis] - POSES[number][axis]) * scale for axis in (0, 1)]

    return Image.fromarray(out, 'RGBA'), tuple(round(at) for at in snout)


def beat_of(wide, tones):
    """The six pictures of a beat, for a bat `wide` px from wing tip to wing tip."""
    values = np.asarray(cleared(Image.open(CHATGPT / 'bat-small.png')))

    return [pose(values, number, wide / 81, tones) for number in range(len(POSES))]
