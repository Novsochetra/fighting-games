"""The mission's own pictures: half-see-through pixels, light that ends on its box, and another pixel size."""
import numpy as np
from PIL import Image

from pk_faults_lib import GAME, runs_of

FOLDER = GAME / 'assets/backdrops/preah-khan'
SPRITES = GAME / 'assets/sprites'
LIGHT = ('halo', 'haze', 'glass', 'pool', 'shaft', 'beam', 'veil', 'streamer', 'light', 'dust', 'lake', 'smoke', 'ray')
FINE = ('door', 'elephant', 'damrei', 'cart', 'krut', 'people', 'monk', 'preah-khan', 'sambor-prei-kuk')


def all_pictures():
    """every picture the mission ships, by its path under the game"""
    found = [*FOLDER.rglob('*.png'), *SPRITES.rglob('pk-*.png'), *SPRITES.rglob('preah-khan*.png')]
    return sorted(str(path.relative_to(GAME)) for path in found)


def _doubled(rgba):
    """the share of 2 x 2 cells of one colour where the picture is best laid on such a grid, and where it is worst"""
    height, width = (size // 2 * 2 for size in rgba.shape[:2])
    shares = []
    for y in range(2):
        for x in range(2):
            part = rgba[y : height - 2 + y, x : width - 2 + x].astype(np.int16)
            cells = np.stack([part[i::2, j::2] for i in range(2) for j in range(2)])
            drawn = (cells[..., 3] > 0).any(axis=0)
            same = (cells.max(axis=0) == cells.min(axis=0)).all(axis=-1)
            shares.append(same[drawn].mean() if drawn.any() else 0)
    return max(shares), min(shares)


def _box_edge(alpha):
    """how many px of a light's outermost rows and columns are still seen, in one stretch"""
    sides = (alpha[0], alpha[-1], alpha[:, 0], alpha[:, -1])
    return max((right - left for side in sides for left, right in runs_of(side >= 24)), default=0)


def picture_faults(file):
    """what is wrong with a picture as it lies on disk, whoever places it"""
    rgba = np.asarray(Image.open(GAME / file).convert('RGBA'))
    alpha, name = rgba[:, :, 3], file.split('/')[-1]
    soft = (alpha > 0) & (alpha < 255)
    is_light = any(word in name for word in LIGHT)
    if soft.any() and not is_light:
        share = soft.sum() / max(1, (alpha > 0).sum())
        what = f'{soft.sum()} half-see-through px, {100 * share:.0f}% of the picture'
        yield 'soft', min(80, 20 + soft.sum() / 8), what
    if soft.any() and is_light and 'edge' not in name and _box_edge(alpha) >= 12 and rgba.shape[1] < 300:
        what = f'light that ends on its box, {_box_edge(alpha)} px in a line: right only where it lies on a floor'
        yield 'soft', min(60, 10 + _box_edge(alpha) / 2), what
    if min(alpha.shape) >= 8:
        best, worst = _doubled(rgba)
        if best > 0.9 and best - worst > 0.25:
            yield 'pixel size', 70, f'drawn twice as large: {100 * best:.0f}% of its 2 x 2 cells are of one colour'


def write_pictures(out):
    """a list of its own for the pictures as they lie on disk: a light is on no zone's list, as no piece carries it"""
    files = all_pictures()
    named = ((score, kind, file, what) for file in files for kind, score, what in picture_faults(file))
    found = sorted(named, reverse=True)
    lines = [f'{len(files)} pictures, {len(found)} with something to look at, the plainest first', '']
    lines += [f'{score:3.0f}  {kind:10}  {file}: {what}' for score, kind, file, what in found]
    (out / 'pictures-faults.txt').write_text('\n'.join(lines) + '\n')
    return len(found)


def placed_faults(piece):
    """a picture laid in the scene larger or finer than one of its pixels to a world pixel"""
    part = piece.get('part') or (0, 0, piece['width'], piece['height'])
    if not part[2] or any(word in piece['file'] for word in FINE):
        return
    across, down = piece['width'] / part[2], piece['height'] / part[3]
    if abs(across - down) > 0.02:
        yield 'pixel size', 60, f'stretched: {across:.2f} across, {down:.2f} down'
    elif abs(across - 1) > 0.02:
        yield 'pixel size', 50, f'its pixels lie at {across:.2f} of a world pixel'
