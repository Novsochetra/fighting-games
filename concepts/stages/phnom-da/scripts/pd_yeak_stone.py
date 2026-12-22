"""The guardian turned back to stone. He comes out of the flood in gold light, which hides that he is
smaller there, and on his pedestal it runs off him down to his soles. Then a band of gold runs up him, and
what it leaves behind it is the other statue of the painting his twin beside the door is from
(`pd_zone_court_guards.py`), the two of them turned to each other over the water."""
import numpy as np

GOLD = [(150, 84, 28), (206, 132, 40), (240, 184, 70), (252, 222, 128), (255, 246, 206)]
BAND = 10


def brightness(pixels):
    return pixels[..., :3].astype(float) @ np.array([0.3, 0.59, 0.11])


def _ragged(width):
    """Tongues of the gold's upper edge: three waves that never line up, whole pixels high."""
    xs = np.arange(width)

    return np.round(1.8 * np.sin(xs * 0.9) + 1.6 * np.sin(xs * 0.41 + 1) + np.sin(xs * 1.7 + 2)).astype(int)


def gilded(pixels, statue, share, span):
    """`share` 0..1 of the way up `span`, from his soles to his crown: gold where the light is, the
    statue under it, himself over it."""
    soles, crown = span
    height, width = pixels.shape[:2]
    rows = np.arange(height)[:, None]
    top = soles - share * (soles - crown + 2 * BAND) + _ragged(width)
    foot = top + 2 * BAND

    # the stone is there already where the gold is, so its outline is the statue's own
    out = np.where((rows >= top)[..., None], statue, pixels)
    inside = (statue[..., 3] > 0) & (rows >= top) & (rows < foot)
    # brightest at its front, and dying down to the stone's own light behind it
    heat = 1 - (rows - top) / (2 * BAND)
    form = np.clip((brightness(statue) - 70) / 110, 0, 1)
    level = np.clip(form * 2.4 + heat * 2.6 - 0.6, 0, len(GOLD) - 1).round().astype(int)
    out[inside, :3] = np.array(GOLD)[level[inside]]

    return out


def in_gold(pixels):
    """All of him in the gold's light: his folds and edges amber, only what is lit most nearly white."""
    solid = pixels[..., 3] > 0
    form = np.clip((brightness(pixels) - 24) / 150, 0, 1)
    level = np.clip(0.3 + form * 4.4, 0, len(GOLD) - 1).round().astype(int)
    out = pixels.copy()
    out[solid, :3] = np.array(GOLD)[level[solid]]

    return out


def cooled(pixels, share, span):
    """`share` 0..1 of the way down `span`, from his soles to his crown: himself over the ragged edge
    the gold runs off him with, which is its brightest, and the gold still on him under it."""
    soles, crown = span
    height, width = pixels.shape[:2]
    rows = np.arange(height)[:, None]
    edge = crown + share * (soles - crown) + _ragged(width)
    out = np.where((rows >= edge)[..., None], in_gold(pixels), pixels)
    rim = (pixels[..., 3] > 0) & (rows >= edge) & (rows < edge + 3)
    out[rim, :3] = GOLD[-1]

    return out
