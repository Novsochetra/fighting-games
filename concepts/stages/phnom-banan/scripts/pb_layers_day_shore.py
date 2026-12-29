"""The far side of the river: the paddies of the painted plain with the palms before them painted out,
the woods of the mock river screen, the palms and the hedge of the mock bridge screen, and the hills
of the painted valley."""
from pb_art import pieces
from pb_layers_day_kit import Image, art, np

MOCK_SKY = ('f5f1d1', 'dfeed1', 'c8e3cd', 'f3ebc4', 'cec491', 'd0ce9f', 'e7d2af')
BRIDGE_SKY = ('f7f3d2', 'ebecca', 'f8e3ac', 'bebc7e', 'c8c996', 'b5b17f', 'd6d9ad', 'dce2be', 'debb70')

# the painted plain on 520 columns: where its field starts, its hedge ends, and the palms' trunks
FIELD_TOP, FIELD_FOOT = 151, 184
TRUNKS = [27, 46, 97, 113, 151, 235, 290, 317, 364, 447, 480, 503]


def tones(names):
    return np.array([[int(name[i:i + 2], 16) for i in (0, 2, 4)] for name in names], int)


def near_to(values, names, within=6):
    away = np.abs(values[..., None, :3].astype(int) - tones(names)).max(axis=-1).min(axis=-1)

    return (away <= within) & (values[..., 3] > 0)


def filled(values, good, shifts):
    """What stands in the way is painted over with the same rows further along."""
    out, done = values.copy(), good.copy()
    width = values.shape[1]
    for shift in shifts:
        source = np.arange(width) - shift
        at = np.clip(source, 0, width - 1)
        take = ~done & good[:, at] & (source >= 0) & (source < width)
        out[take] = values[:, at][take]
        done |= take

    out[~done] = 0

    return out


def plain():
    """The field rows alone, the trunks that cross them painted out, on 520 columns."""
    values = np.asarray(art('river-far', 520))[FIELD_TOP:FIELD_FOOT].copy()
    good = np.ones(values.shape[:2], bool)
    for trunk in TRUNKS:
        good[:, max(0, trunk - 4):trunk + 5] = False

    good[24:] = True

    return filled(values, good, (9, -9, 13, -13, 18, -18))


WOOD_TONES = ('6e8485', '9fa267', '7c8e82', '969d6c', '758882', '8a936e', 'a5ab7c', '677d80', '7e8a70', '6f7c66', '868c61',
              'c6d1c5', 'd1d5bb')
# left and right of each hamlet on the painted plain, and the palm that stands before it
HAMLETS = [(126, 197, 25), (240, 299, 49)]


def hamlets():
    """The two groups of trees with a hut in their shade, without the palm before each."""
    values = np.asarray(art('river-far', 520))
    found = []
    for left, right, trunk in HAMLETS:
        cut = values[128:155, left:right].copy()
        cut[near_to(cut, WOOD_TONES, 5)] = 0
        cut[:6, trunk - 9:trunk + 9] = 0
        cut[:, trunk - 2:trunk + 3] = cut[:, trunk - 7:trunk - 2]
        cut[23:][near_to(cut[23:], ('e5c46b', 'd9b85f', 'ddc062', 'c9b66a', 'b8a350', 'a19c46', '9c9a54', 'c8a65a', 'cdae5a'), 12)] = 0
        found.append(biggest(cut))

    return found


def biggest(values):
    return max(pieces(Image.fromarray(values, 'RGBA'), gap=0), key=lambda one: one.width * one.height)


def squashed(field, foot):
    """The field's rows drawn together so that its last lies on `foot[x]`, counted from its top."""
    height, width = field.shape[:2]
    out = np.zeros((max(foot) + 1, width, 4), np.uint8)
    for x in range(width):
        rows = int(foot[x])
        if rows > 0:
            out[:rows, x] = field[np.minimum((np.arange(rows) + 0.5) * height / rows, height - 1).astype(int), x]

    return Image.fromarray(out, 'RGBA')


def woods():
    """The round olive woods of the mock river, 190 columns, falling away to their right end."""
    values = np.asarray(art('mock-river', 460, keyed=False))[72:108, 45:236].copy()
    values[near_to(values, MOCK_SKY)] = 0
    # two palms far behind it, and the tip of a fishing pole before its foot
    values[:11, 60:75] = 0
    values[:18, 132:146] = 0
    values[28:, 90:106] = values[28:, 74:90]

    return biggest(values)


def palms():
    """The seven sugar palms of the mock bridge screen in their two groups, cut off at the hedge."""
    values = np.asarray(art('mock-bridge', 440, keyed=False))[20:70, :119].copy()
    values[near_to(values, BRIDGE_SKY, 9)] = 0
    rows = values[44:]
    rows[near_to(rows, ('63652d', '707225', '6e6a2f', '605e2f', '555936', '4b4d40', '615633'), 6)] = 0
    whole = [one for one in pieces(Image.fromarray(values, 'RGBA'), gap=0, smallest=60)]

    return whole


def hedge():
    """The dark hedge, the grass and the clay under those palms, to the water."""
    values = np.asarray(art('mock-bridge', 440, keyed=False))[66:89, :111].copy()
    values[:8][near_to(values[:8], (*BRIDGE_SKY, '725e3c', '8d6347', 'b37446', '7e402c', 'a4986d', '9d8451', '715237'), 9)] = 0

    return Image.fromarray(values, 'RGBA')


def distant_hills():
    """The two ranges at the back of the painted valley, 540 columns, the first palms of the plain
    that stand up into their last rows painted out."""
    values = np.asarray(art('stair-far', 540))[33:67].copy()
    top = np.argmax(values[..., 3] > 0, axis=0)
    for x in range(540):
        values[top[x]:top[x] + 1, x] = values[top[x] + 2, x]

    good = np.ones(values.shape[:2], bool)
    for left, right in ((44, 62), (136, 176), (188, 204), (392, 420)):
        good[22:, left:right] = False

    return Image.fromarray(filled(values, good, (20, -20, 41, -41)), 'RGBA')
