"""Phnom Banan's powder keg, assets/sprites/fx/pbKeg.png: the game's own, with the skull off it (no skulls on this road).
Each pixel of the sign takes the wood just above or below it in the same plank. Nothing is drawn."""
import numpy as np
from PIL import Image

from pb_art import GAME
from pb_true_pixels import chosen_from, weighed_of
from pb_warden_sheet import in_inks

WIDE = 39
# the sign's place on the keg, in the first frame's pixels
SIGN = (slice(28, 54), slice(6, 34))


def sign_of(frame):
    red, green, blue = (frame[..., i].astype(int) for i in range(3))
    mask = np.zeros(frame.shape[:2], bool)
    mask[SIGN] = ((red > green * 2) & (red > blue * 1.6) & (red > 70))[SIGN]

    return mask


def without(frame, sign):
    out = frame.copy()
    for y, x in zip(*np.nonzero(sign)):
        clear = [row for row in range(SIGN[0].start - 2, SIGN[0].stop + 2) if not sign[row, x]]
        # a little further on than the nearest, so a plank keeps its grain and not one long streak
        clear.sort(key=lambda row: (abs(row - y), row))
        out[y, x] = frame[clear[(x * 7 + y * 3) % 3], x]

    return out


if __name__ == '__main__':
    sheet = np.asarray(Image.open(GAME / 'sprites/fx/keg.png').convert('RGBA'))
    frames = [sheet[:, at * WIDE:(at + 1) * WIDE] for at in range(3)]
    sign = sign_of(frames[0]) | sign_of(frames[1])
    print(sign.sum())
    bare = np.concatenate([without(frame, sign) for frame in frames], axis=1)
    inks = chosen_from(*weighed_of([bare]), 24).astype(np.uint8)
    in_inks(Image.fromarray(bare), inks).save(GAME / 'sprites/fx/pbKeg.png')
