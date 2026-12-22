"""The Laterite Cut's falls, four frames each: the torrent out of the gully's head and the run-off over the
spur's end, both in strands that leave their lip narrow and whole, fray wider as they fall and end in
ropes and mist; and the film of water that feeds the spur's along its top."""
import numpy as np

from pd_fx_falls import froth, under
from pd_fx_tools import FRAMES, SPILL, picture, wavy
from pd_hill_kit import rgba

FALLING = 12
# each strand is `(middle at the lip, width at its top, at its waist, at its foot, seed, how far it leans
# out by its foot, the share of its fall it holds together)`
GULLY_TALL, GULLY_WIDE = 117, 92
TORRENT = [(36, 13, 17, 29, 75, -5, 0.2), (58, 4.4, 9, 17, 77, 5, 0.26), (49, 1.5, 2.2, 5, 78, 1, 0.12),
           (65, 1.4, 1.4, 3.0, 79, 2, 0.08), (26, 1.2, 1.6, 3.4, 80, -4, 0.06)]
STRANDS_TALL, STRANDS_WIDE = 84, 34
STRANDS = [(11, 3.0, 4.6, 9.5, 41, -4, 0.24), (18, 1.4, 1.4, 3.6, 42, 1, 0.12), (24, 2.4, 2.8, 6.0, 43, 5, 0.18)]


def torn_strand(out, strand, frame):
    """Water that leaves its lip whole and tears as it falls: its edges swell and draw in, holes open in
    it lower down, a streak in three is only a thin film, and it ends in ropes with the wall between."""
    middle, top, waist, foot, seed, lean, holds = strand
    size = (FALLING * FRAMES, out.shape[1])
    grain, fine, film = (np.roll(wavy(size, across, down, seed + i), FALLING * frame, axis=0)
                         for i, (across, down) in enumerate(((1.5, 13), (1.1, 5), (1.3, 24))))
    swell = np.roll(wavy((size[0], 8), 8, 20, seed + 20)[:, 0], FALLING * frame)
    for row in range(out.shape[0]):
        share = row / out.shape[0]
        half = np.interp(share, (0, 0.4, 1), (top, waist, foot)) * (1 + swell[row % size[0]] * 0.4 * share) / 2
        torn = np.interp(share, (0, holds, 0.7, 1), (-2, -0.75, -0.1, 0.16))
        for x in range(out.shape[1]):
            side = (x + 0.5 - middle - lean * share ** 1.6) / half
            flow = grain[row % size[0], x]
            if abs(side) > 1 or flow < torn + abs(side) ** 3 * 0.5 * share:
                continue
            thin = film[row % size[0], x] < -0.32 and share > 0.06 or abs(side) > 0.8
            tone = 3.1 + flow * 0.9 + fine[row % size[0], x] * 0.7 - side * 0.5 - share * 0.4
            colour = (*SPILL[int(np.clip(round(tone), 1, 4))], 125 if thin else 255)
            if colour[3] >= out[row, x, 3]:
                out[row, x] = colour


def misted(out, tall, frame, seed, most=130):
    """A low bank of spray over the foam: three flat veils that billow, thickest at the foot."""
    height, width = out.shape[:2]
    lie = wavy((tall, width), 15, 5, seed) * 0.6 + np.roll(wavy((tall, width), 9, 4, seed + 1), frame * width // FRAMES, axis=1) * 0.5
    for down in range(tall):
        for x in range(width):
            aside = abs(x - width / 2 + 0.5) / (width / 2)
            thick = (down + 1) / tall * 1.25 - aside ** 2 * 1.5 + lie[down, x] * 0.45
            veil = int(np.clip(np.floor(thick * 3.4), 0, 3))
            row = height - tall + down
            if veil:
                share = most * veil / 3 / 255
                there = out[row, x, 3] / 255
                alpha = share + there * (1 - share)
                out[row, x, :3] = (np.array(SPILL[4]) * share + out[row, x, :3] * there * (1 - share)) / alpha
                out[row, x, 3] = alpha * 255

    return out


# what it brings down with it: the lower it is, the more it has the flood's own ochre
SILT = np.array((0.96, 0.89, 0.76))
# the torrent stands in the hill's own shade: no whiter than the lamp under the bench is bright
SHADED = 0.82


def silted(out):
    """The lower third of a fall and its foam turning from white to the cream of the flood it goes into."""
    share = np.clip((np.arange(out.shape[0]) / out.shape[0] - 0.5) / 0.4, 0, 1)
    out[..., :3] *= 1 + (SILT - 1) * (np.round(share * 4) / 4)[:, None, None]

    return out


def fallen(size, strands, foam, frame):
    """A whole fall: its strands, the shade of its mouth on their first rows, mist and foam at its foot."""
    tall, wide = size
    out = np.zeros((tall, wide, 4))
    for strand in strands:
        torn_strand(out, strand, frame)
    for row, light in enumerate((0.5, 0.6, 0.7, 0.8, 0.9)):
        out[row, :, :3] *= light
    tall_foam, seed = foam
    out = misted(out, tall_foam * 2, frame, seed + 5)

    whole = under(out, froth(wide, tall_foam, frame, seed), tall - 1)

    return picture(silted(np.asarray(whole).astype(float)))


RIVULET = (24, 4)


def rivulet(frame):
    """`cut-rivulet`: a thin sheet of water running right along the spur's top, glints moving with it."""
    wide, tall = RIVULET
    out = np.zeros((tall, wide, 4))
    rng = np.random.default_rng(5)
    for x in range(wide):
        out[2:, x] = (*SPILL[1], 150)
        out[1, x] = (*SPILL[2], 110)
    for start in rng.choice(wide, 6, replace=False):
        x = (start + frame * 3) % wide
        out[2, x] = (*SPILL[4], 255)
        out[1, (x + 1) % wide] = (*SPILL[3], 200)

    return picture(out)


TRUNK = (56, 19)


def trunk_wet():
    """`cut-trunk-wet`: the dark of the spray on the fallen trunk where the fall passes behind it, with
    a few bright drops along its top."""
    wide, tall = TRUNK
    rng = np.random.default_rng(8)
    out = np.zeros((tall, wide, 4))
    for x in range(wide):
        edge = min(x, wide - 1 - x)
        out[:, x] = (24, 14, 14, min(110, 18 * edge))
    for x in rng.choice(wide - 4, 9, replace=False) + 2:
        out[0, x] = (*SPILL[4], 255)
        out[1, x] = (*SPILL[2], 200)

    return picture(out)


def falls():
    # a ring on the flood waits on an empty picture between two drops
    out = {'cut-trunk-wet': trunk_wet(), 'cut-ring-none': picture(np.zeros((3, 13, 4)))}
    for frame in range(FRAMES):
        torrent = rgba(fallen((GULLY_TALL, GULLY_WIDE), TORRENT, (20, 79), frame))
        out[f'cut-fall-{frame}'] = picture(torrent * (SHADED, SHADED, SHADED * 1.03, 1))
        out[f'cut-strands-{frame}'] = fallen((STRANDS_TALL, STRANDS_WIDE), STRANDS, (9, 44), frame)
        out[f'cut-rivulet-{frame}'] = rivulet(frame)

    return out
