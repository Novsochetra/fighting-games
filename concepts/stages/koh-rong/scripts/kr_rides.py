"""The two rides of Koh Rong: the boat hoist up the headland and the lamp lift down through the
hill (plan.md, "The two rides"). The carriers are cut so their decks are as wide as the zone specs
ask (96 and 80 w); the tall plates are the 9:16 paintings at half size, 384 x 684 w. The two heads
the rides start and end at stand on the hill as set pieces.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from kr_cut import AIR, OUT, array, fold, keyed, leaned, no_pink, painting, picture, resized, trimmed
import kr_cliffs
import kr_shaft
from kr_props import finished, to_width

HALF = 0.5
HERE = Path(__file__).resolve().parent


def widest_rows(image, share=0.85):
    alpha = np.asarray(image.getchannel('A')) > 0
    widths = alpha.sum(axis=1)

    return np.nonzero(widths >= share * widths.max())[0]


def carrier(name, deck_width, zone):
    image = trimmed(no_pink(keyed(name)))
    rows = widest_rows(image)
    alpha = np.asarray(image.getchannel('A')) > 0
    deck = alpha[rows[0]]
    xs = np.nonzero(deck)[0]
    scale = deck_width / (xs.max() - xs.min() + 1)
    out = finished(resized(image, scale), zone, 0.1, 48)
    top = int(widest_rows(out)[0])
    print(name, out.size, 'deck row', top, 'deck from', round(xs.min() * scale), 'to', round(xs.max() * scale))

    return out


def plate(name, keyed_plate=False):
    image = keyed(name) if keyed_plate else painting(name).convert('RGBA')
    image = resized(image, HALF)

    return fold(trimmed(image) if keyed_plate else image, 48)


def lifted(image, floor=(26, 42, 50), share=0.22):
    # the plan's "never black": every pixel raised part of the way to a deep teal floor
    values = array(image.convert('RGBA'))
    values[..., :3] = values[..., :3] * (1 - share) + np.maximum(values[..., :3], floor) * share + np.array(floor) * share * 0.5

    return picture(np.clip(values, 0, 255))


# the grotto painting below its skylight (rows 330 on), at 0.4: 307 x 384, and where its mouth
# opened on the sea (kr_grotto.py fills it with rock)
GROTTO_ROWS = (330, 1290)
GROTTO_SCALE = 0.4
MOUTH = (333, 560, 760, 1010)


def near_walls(values, width=384, seed=11):
    # the cave's near walls either side, between the lift and the light: stone in deep shade with a
    # ragged inner edge and a faint rim of the sea's light on it, never a turned copy nor a flat
    # near-black band (round 5, row 16)
    rng = np.random.default_rng(seed)
    side = (width - values.shape[1]) // 2
    height = values.shape[0]
    out = np.zeros((height, width, 4))
    out[:, side:side + values.shape[1]] = values
    rows = np.arange(height)
    # bulges of rock and small notches, so neither inner edge ever runs straight
    reach = np.array([side + 18 + 9 * np.sin(rows / (19 + 7 * i) + i * 2.3) + np.convolve(rng.integers(-8, 9, height), np.ones(5) / 5, mode='same') for i in range(2)])
    # the near walls are rock: the shaft's own stones in deep shade, lighter toward the light
    rock = kr_shaft.wall(seed=13)[:height, :width]
    for y in range(height):
        for columns in (range(0, int(reach[0, y])), range(width - int(reach[1, y]), width)):
            for x in columns:
                inward = min(x, width - 1 - x) / side
                out[y, x, :3] = rock[y, x, :3] * (0.42 + 0.3 * inward) + np.array(NEAR_WALL) * 0.3
                out[y, x, 3] = 255
        out[y, int(reach[0, y]) - 1, :3] = NEAR_RIM
        out[y, width - int(reach[1, y]), :3] = NEAR_RIM

    return out


NEAR_WALL = (14, 28, 36)
NEAR_RIM = (44, 82, 94)


def lit_lip(values, depth=18, seed=3):
    # the shaft opens into the cave on a ragged edge of rock lit by the sea's light below
    rng = np.random.default_rng(seed)
    tops = np.convolve(rng.integers(0, depth, values.shape[1]), np.ones(4) / 4, mode='same').astype(int)
    out = values.copy()
    for x, top in enumerate(tops):
        out[:top, x, 3] = 0
        out[top:top + 2, x, :3] = (120, 178, 190)

    return picture(out)


def grotto_back():
    # the dark rock inside the sea arch under the hill's spirit-house landing, from the grotto's
    # own wall, so the hollow reads as a cave and not a window onto the sky
    wall = plate('kr-shaft-grotto').convert('RGBA').crop((0, 96, 128, 160))

    return moonlit_wall(leaned(wall, (12, 26, 32), 0.35))


MIST_TEAL = (92, 138, 144)


def moonlit_wall(wall, top=14, share=0.6, lift=1.3):
    # the dark raiders vanished against it in the gully and the hollow (round 10, row 0): at the
    # height a fighter stands it takes the road's moonlit mist-teal, its rock still drawn in it; its
    # top rows and its left edge stay dark, so the hollow still reads as a cave
    values = array(wall)
    height, width = values.shape[:2]
    rows = np.clip((np.arange(height) - top) / 10, 0, 1)[:, None]
    columns = np.clip(np.arange(width) / 8, 0, 1)[None, :]
    amount = (share * rows * columns)[..., None]
    lit = values[..., :3] * lift
    values[..., :3] = lit * (1 - amount) + (np.array(MIST_TEAL) + (lit - lit.mean()) * 0.6) * amount

    return fold(picture(np.clip(values, 0, 255)), 32)


def unsnowed(image):
    # the shaft's pale kerb stones read as snow under the moon: taken down to moonlit granite
    values = array(image)
    pale = values[..., :3].mean(axis=2) > 165
    values[pale, :3] = values[pale, :3] * np.array([0.68, 0.74, 0.8])

    return fold(picture(values), 40)


def rides():
    # these two read this module's grotto cut, so they load once it has
    import kr_grotto
    import kr_lift_shaft

    return {
        'hoist': carrier('kr-hoist', 96, 'pier'),
        'lamplift': carrier('kr-lamplift', 80, 'hill'),
        **kr_cliffs.cliffs(),
        # the shaft rebuilt on Bokor's goods lift, its grotto solid rock (round 7)
        **kr_lift_shaft.lift_shaft(),
        'shaft-grotto': kr_grotto.grotto(),
        'back-grotto': grotto_back(),
        # turned, so its jib reaches out over the cliff and the hoist's rope runs up to its pulley
        # (round 7, row 8)
        'dress/set-hoist-head': finished(to_width(trimmed(keyed('kr-hoist-head').transpose(Image.Transpose.FLIP_LEFT_RIGHT)), 150), 'hill', 0.1, 40),
        'dress/set-lamplift-head': unsnowed(finished(to_width(trimmed(keyed('kr-lamplift-head')), 110), 'hill', 0.1, 40)),
    }
