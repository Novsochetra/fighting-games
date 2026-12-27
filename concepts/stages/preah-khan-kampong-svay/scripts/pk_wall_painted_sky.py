"""The evening sky of `wall-far-3` over the Outer Wall, with the far forest under it: its low sun stands behind the high
temple tower, and both are on one picture, so the sun is behind that tower wherever he stands."""
import numpy as np

from pk_wall_painted_cut import HIGH, painting

FAR = 'wall-far-3'
# the far view is painted this much lower than the game's horizon
RISE = 17
# the painting goes round after so many columns, only its top cloud does not meet itself and is joined over the last of them.
# The picture begins this far before its first column, so that the sun stands right of the tunnel's hole, and is so wide
AROUND, MEETS, BEFORE, SKY_WIDE = 383, 60, 134, 461
# from this row down the light of the sun lies in the sky: left of it that part is taken from where there is none, or half a
# sunset would show there again, and turned round. Its first column, how wide it is, and how wide the two overlap
LOW, NO_SUN, NO_SUN_WIDE, SHARED = 98, 4, 160, 24
# the forest's foot, and the mist under it row by row
MIST = 139
# the forest and the fields are painted a pale peach: they go over into the orange of the sky over them, and between these
# rows of the game the sky does
GOLD, TURNS_GOLD = (1.03, 0.96, 0.7), (98, 116)


def joined(left, right, shared):
    """Two pictures joined along the line where they differ least."""
    cost = np.abs(left[:, -shared:] - right[:, :shared]).sum(-1)
    for row in range(1, len(cost)):
        above = np.pad(cost[row - 1], 1, constant_values=np.inf)
        cost[row] += np.minimum(np.minimum(above[:-2], above[1:-1]), above[2:])
    out = np.concatenate([left, right[:, shared:]], 1)
    start, at = left.shape[1] - shared, int(cost[-1].argmin())
    for row in range(len(cost) - 1, -1, -1):
        out[row, start + at:left.shape[1]] = right[row, at:shared]
        if row:
            low = max(at - 1, 0)
            at = low + int(cost[row - 1, low:at + 2].argmin())

    return out


def raised(art, rise=RISE):
    """The last row goes on under the picture's old foot, where nothing of it is seen."""
    out = np.roll(art, -rise, 0)
    out[-rise:] = out[-rise - 1]

    return out


def golden(art, share=1):
    """In the orange of the evening, as deep as the sky's own."""
    out = art.copy()
    out[..., :3] *= 1 + (np.array(GOLD) - 1) * share

    return out


def sky():
    art = painting(FAR).copy()
    art[MIST:] = np.median(art[MIST:], 1, keepdims=True)
    whole = joined(art[:, AROUND - BEFORE - MEETS:AROUND], art, MEETS)[:, :SKY_WIDE]

    calm = art[LOW:, NO_SUN:NO_SUN + NO_SUN_WIDE][:, ::-1]
    whole[LOW:] = joined(calm, whole[LOW:, NO_SUN_WIDE - SHARED:], SHARED)
    whole = raised(whole)
    whole = golden(whole, np.interp(np.arange(len(whole)), TURNS_GOLD, (0, 1))[:, None, None])

    return np.dstack([whole, np.full(whole.shape[:2], 255.0)])[:HIGH - 16]
