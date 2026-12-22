"""What Phnom Da's light and water pictures are drawn with (pd_fx_*.py): colour ramps, noise that
tiles sideways and loops over its frames, soft dither, and the way each kind is stored.

- `solid` pictures (water, mist, rain, debris) are drawn as they are: a few steps of alpha.
- `glow` pictures (light) are added onto the game's picture: the colour scaled by its strength on
  full alpha, nothing where it adds nothing, as Banteay Srei's are.
"""
import numpy as np
from PIL import Image

from pd_art import save

FRAMES = 4
TURN = 2 * np.pi / FRAMES

# dark to light: the flood's one colour, from its deep to where the sky lies on it
SILT = [(52, 40, 28), (68, 52, 34), (86, 66, 42), (104, 82, 52), (122, 98, 63), (140, 115, 76), (158, 133, 92)]
PEWTER = [(136, 128, 108), (158, 154, 138), (182, 181, 168), (206, 207, 196)]
FOAM = (238, 234, 216)
# falling water: its thin film, its shade, its body and the white of it
SPILL = [(132, 110, 78), (162, 145, 114), (190, 177, 147), (215, 207, 182), (241, 237, 218)]


def picture(pixels):
    out = np.clip(np.asarray(pixels, float), 0, 255).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def array(image):
    return np.asarray(image.convert('RGBA')).astype(float)


def _spread(size, sigma=1.9):
    away = np.minimum(np.arange(size), size - np.arange(size))
    distance = away[:, None] ** 2 + away[None, :] ** 2

    return np.exp(-distance / (2 * sigma**2))


def soft_threshold(size=32, seed=21):
    """An even but patternless dither (void and cluster), so a halo has no weave of a grid in it."""
    kernel = np.fft.fft2(_spread(size))
    rng = np.random.default_rng(seed)
    crowd = rng.random((size, size)) * 1e-3
    rank = np.zeros((size, size))
    taken = np.zeros((size, size), bool)

    for order in range(size * size):
        spot = np.unravel_index(np.argmin(np.where(taken, np.inf, crowd)), crowd.shape)
        taken[spot] = True
        rank[spot] = order
        one = np.zeros((size, size))
        one[spot] = 1
        crowd += np.fft.ifft2(np.fft.fft2(one) * kernel).real

    return (rank + 0.5) / (size * size)


SOFT = soft_threshold()


def threshold(shape, stretch=1):
    """The dither over a picture; `stretch` pulls its grains level, as water's are."""
    ys, xs = np.mgrid[0 : shape[0], 0 : shape[1]]

    return SOFT[ys % 32, (xs // stretch) % 32]


def stepped(share, levels, stretch=1):
    """0..1 put onto `levels` steps, dithered between them."""
    at = np.clip(share, 0, 1) * levels
    whole = np.floor(at)

    return (whole + (threshold(share.shape, stretch) < at - whole)) / levels


def wavy(shape, across, down, seed):
    """Smooth noise of about -1..1, grains `across` x `down` pixels, tiling both ways."""
    height, width = shape
    rows = np.fft.fftfreq(height)[:, None] * height
    columns = np.fft.fftfreq(width)[None, :] * width
    keep = np.exp(-((rows * down / height) ** 2 + (columns * across / width) ** 2) * 1.6)
    rng = np.random.default_rng(seed)
    noise = np.fft.ifft2(np.fft.fft2(rng.standard_normal(shape)) * keep).real

    return noise / (noise.std() * 2 + 1e-9)


def looped(shape, across, down, seed, frame, frames=FRAMES):
    """The same noise as it changes over a loop of frames, back where it began after the last."""
    turn = 2 * np.pi * frame / frames
    first, second = (wavy(shape, across, down, seed + part) for part in (0, 1))

    return first * np.cos(turn) + second * np.sin(turn)


def long_runs(mask, shortest):
    """The mask without level runs under `shortest` pixels (its sides join up): no loose pixels."""
    out = mask.copy()
    for row in out:
        if row.all() or not row.any():
            continue

        turn = int(np.argmin(row))
        rolled = np.roll(row, -turn)
        edges = np.flatnonzero(np.diff(np.concatenate([[0], rolled.astype(int), [0]])))
        for start, end in zip(edges[::2], edges[1::2]):
            if end - start < shortest:
                rolled[start:end] = False

        row[:] = np.roll(rolled, turn)

    return out


def glow(strength, colour, peak=1.0, levels=10):
    """Light to be added: `strength` 0..1, dithered over `levels` soft steps up to `peak`."""
    share = stepped(strength, levels) * peak
    colours = np.array(colour, float) * share[..., None]

    return picture(np.dstack([colours, np.where(share > 0, 255, 0)]))


def veil(share, colour, levels=5, peak=1.0, stretch=1):
    """Air laid over the picture: one colour, `share` 0..1 as a few steps of alpha."""
    alpha = stepped(share, levels, stretch) * peak * 255
    colours = np.broadcast_to(np.array(colour, float), (*share.shape, 3))

    return picture(np.dstack([colours, alpha]))


def drawn(rows, colours):
    """A small picture from rows of letters, each letter a colour of `colours`; '.' is clear."""
    wide = max(len(row) for row in rows)
    out = np.zeros((len(rows), wide, 4))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter not in '. ':
                out[y, x] = (*colours[letter][:3], colours[letter][3] if len(colours[letter]) > 3 else 255)

    return picture(out)


def keep_all(found, folder='fx'):
    """Saves {name: picture}; a name with a leading '/' goes beside the fx folder."""
    for name, image in found.items():
        save(image, f'{name[1:]}.png' if name.startswith('/') else f'{folder}/{name}.png')

    return found


__all__ = [name for name in dir() if not name.startswith('_')]
