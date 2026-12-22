"""The quarry's wreckage half under in the flood, no two pieces alike: a carrying basket gone down by one
side, its handle broken, and a cart's wheel with a spoke out and weed caught on it. The light is from the
left; their last row is the water's."""
import numpy as np

from pd_dress_hill_tone import WOOD
from pd_zone_cut_stone import LEAF
from pd_zone_cut_wood import DARK, pole, rope

# wet through and nearer the eye than the benches
SUNK = (0.72, 0.74, 0.78)
# the basket lies palest of them and nearest the eye
SOAKED = (0.52, 0.55, 0.66)
CANE = [(40, 28, 22), (74, 52, 34), (112, 82, 50), (150, 114, 68), (188, 152, 94), (216, 188, 134)]


def basket():
    """Seen flat from its side, narrower toward its foot: a bound rim, a twilled weave, a band half way down."""
    out = np.zeros((24, 34, 4))
    tilt = 0.3
    for y in range(24):
        for x in range(34):
            right, down = x + 0.5 - 16, y + 0.5 - 11.5
            across, along = right * np.cos(tilt) + down * np.sin(tilt), -right * np.sin(tilt) + down * np.cos(tilt)
            half = 12.5 - max(along, 0) * 0.28 + (along < 2.4)
            if not 0 <= along < 16 or abs(across) > half:
                continue
            turn = across / half
            tone = 3.0 - turn * 1.3 - abs(turn) ** 4 * 1.2 + (0.4 if (int(across + 40) + int(along)) // 2 % 2 else -0.4)
            if along < 2.4 or 7 <= along < 8.6:
                tone = 4.4 - turn * 1.2 - (int(across + 40) % 3 == 0) * 1.2
            if 2.4 <= along < 3.4 or 8.6 <= along < 9.6:
                tone -= 1.2
            out[y, x] = (*(DARK if abs(turn) > 0.95 and turn > 0 else CANE[int(np.clip(round(tone), 0, 5))]), 255)
    for step in range(40):
        share = step / 40 * 0.72
        x, y = 5.5 + 20 * share, 9 + 6 * share - 34 * share * (1 - share)
        out[int(y), int(x)] = (*CANE[5 if share < 0.4 else 3], 255)
        out[int(y) + 1, int(x)] = np.where(out[int(y) + 1, int(x), 3], out[int(y) + 1, int(x)], (*CANE[2], 255))
    out[..., :3] *= SOAKED

    return out[:20]


HUB, RIM, ROUND = (16, 15), 14.0, 11.2
SPOKES = (0.12, 0.66, 1.2, 1.72, 2.62)


def wheel():
    """A cart's wheel standing in the mud: rim of three felloes, its hub over the water, one spoke gone."""
    out = np.zeros((18, 34, 4))
    for y in range(18):
        for x in range(34):
            right, up = x + 0.5 - HUB[0], (HUB[1] - y - 0.5) * 1.06
            away, angle = np.hypot(right, up), np.arctan2(up, right)
            light = 2.6 - np.cos(angle - 2.4) * -1.5
            if ROUND < away <= RIM:
                joint = min(abs(angle - at) for at in (0.9, 2.1)) < 0.05
                tone = 0 if joint else light + (away > RIM - 1.2) * (1 if angle > 1.1 else -1.6)
            elif away <= 3.4:
                tone = light + 0.6 if away > 1.5 else 0
            elif away <= ROUND and any(abs(np.sin(angle - at)) * away < 1.05 and np.cos(angle - at) > 0 for at in SPOKES):
                side = min((np.sin(angle - at) * away for at in SPOKES if np.cos(angle - at) > 0), key=abs)
                tone = 3.6 if side > 0 else 1.4
            else:
                continue
            out[y, x] = (*WOOD[int(np.clip(round(tone), 0, 5))], 255)
    for x in range(20, 29):
        row = int(np.argmax(out[:, x, 3] > 0))
        for down in range(2 + (x * 5) % 4):
            if row + down < 17:
                out[row + down, x] = (*LEAF[max(3 - down, 0)], 255)

    out[..., :3] *= SUNK

    return out[:16]


# the two boards that worked loose from the yard's cover, `(length, how far its far end lies up, seed)`
LOOSE = ((27, 1, 71), (21, -1, 74))


def loose_board(which):
    """One of the cover's own boards afloat before it, and the end of the rope that still holds it, going up
    to the tie it slipped out of."""
    long, lift, seed = LOOSE[which]
    out = np.zeros((12, long + 4, 4))
    pole(out, (2, 9 + (lift < 0)), (long, 9 - lift), (5, 5), WOOD, seed, -0.2)
    held = 6 if which else long - 6
    for x in (held, held + 1, held + 2):
        out[7:11, x, :3] = np.where(out[7:11, x, 3:] > 0, CANE[4 if x == held else 3], out[7:11, x, :3])
    rope(out, (held + 1, 8), (held + (3 if which else -1), 0), 1, 0.4)

    return out[:11]
