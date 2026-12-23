"""Rice and salt in hemp sacks: a tied neck, a seam, a belly that sags where it rests."""
import numpy as np

from bm_props_matter import blank, drawn, lay, put
from bm_props_shapes import grain, ringed
from bm_props_wood import cloth

HEMP = 'tarp'
EARS = ('.kk...kk.', 'khhk.khok', 'khhhkhook', '.khhhook.', '..krrrk..', '..krrrk..')
EAR_INKS = dict(k=(HEMP, 0.0), h=(HEMP, 0.86), o=(HEMP, 0.56), r=('rust_cloth', 0.6))


def belly(width, height, lean=0.0):
    """Half its width row by row: narrow under the tie, widest low down, its foot spread on the ground."""
    down = np.linspace(0, 1, height)
    half = np.interp(down, (0, 0.08, 0.24, 0.5, 0.78, 0.94, 1), (0.3, 0.52, 0.8, 0.95, 1, 0.95, 0.84)) * width / 2

    return half, width / 2 + lean * (0.5 - down) * height


def tied_sack(width, height, seed, base=0.64, stripe=None, lean=0.0):
    """A full sack standing, its folds running out from the tie."""
    half, middle = belly(width, height, lean)
    y, x = np.mgrid[0:height, 0:width]
    across, down = (x + 0.5 - middle[:, None]) / half[:, None], y / height
    round_ = np.interp(across, (-1, -0.7, -0.3, 0.2, 0.7, 1), (0.02, 0.2, 0.16, 0, -0.18, -0.32))
    folds = np.sin(across * 8 + seed) * 0.16 * np.clip(0.5 - down, 0, 1) * 2
    light = base + round_ + folds - (down - 0.45) * 0.24 + grain(width, height, (3, 3), seed, 0.05)
    light = np.where((np.abs(across - 0.46) < 1.2 / half[:, None]) & (down > 0.22) & (y % 3 != 0), light - 0.24, light)
    out = put(blank(width, height + 5), ringed(np.where(np.abs(across) <= 1, np.clip(light, 0.16, 1), np.nan)), HEMP, 0, 5)
    if stripe:
        band = (np.abs(down - 0.56 - across ** 2 * -0.05) < 0.07) & (np.abs(across) < 0.94)
        part = out.ink[5:]
        part[band & (out.light[5:] > 0.1)] = stripe

    return lay(out, drawn(EARS, EAR_INKS), round(middle[0] - 4.5), 0)


def lying_sack(width, height, seed, base=0.6, stripe=None):
    """A full sack on its side over what is under it, its tied end to the right."""
    upright = tied_sack(height, width - 5, seed, base, stripe)
    out = blank(upright.height, upright.width)
    out.light, out.ink = np.rot90(upright.light, 3).copy(), np.rot90(upright.ink, 3).copy()
    y = np.arange(out.height)[:, None] / (out.height - 1)
    body = out.light > 0.1
    # turned over, the light must still come from above
    out.light = np.where(body, np.clip(base + 0.26 - y * 0.5 + (out.light - base) * 0.35, 0.16, 0.95), out.light)

    return out


def scarf_over(tops, foots, seed, ink='rust_cloth'):
    """A folded scarf laid over a corner: two pale threads along its hem, a fringe under it."""
    face = cloth(tops, foots, seed, base=0.5, fold=0.14, every=5)
    out = put(blank(len(tops), face.shape[0] + 2), face, ink)
    for x, foot in enumerate(foots):
        for up in (2, 4):
            out.ink[foot - up, x], out.light[foot - up, x] = 'tarp', 0.74 if x % 4 else 0.5

        out.light[foot + 1, x], out.ink[foot + 1, x] = 0.0 if x % 2 else 0.7, ink

    out.light[tops[-1]:foots[-1] + 1, -1] = 0.1

    return out


def sacks():
    """The camp's rice: two sacks up, two on their sides, a scarf thrown over one."""
    out = blank(46, 33)
    lay(out, tied_sack(20, 17, 3, base=0.44), 13, 11)
    lay(out, lying_sack(31, 14, 6, base=0.62), 8, 2)
    lay(out, scarf_over([4, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [11, 12, 13, 13, 12, 12, 11, 10, 10, 9, 9, 8], 4), 8, 0)
    lay(out, tied_sack(19, 18, 1, stripe='indigo', lean=0.06), 0, 10)
    lay(out, tied_sack(20, 16, 2, base=0.6, stripe='rust_cloth', lean=-0.08), 26, 12)

    return lay(out, lying_sack(16, 9, 4, base=0.6), 15, 24)
