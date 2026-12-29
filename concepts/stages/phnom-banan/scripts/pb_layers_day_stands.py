"""What stands along the river: the trees of the painted near bank one by one, low bars of sand with
grass on their backs, moored boats."""
from pb_layers_day_kit import LIGHT, Image, art, cut, mix, np, rgb, tapered, without_plum
from pb_layers_day_shore import hedge
from pb_art import pieces

AIR = '#cfe0d8'

# each tree of the painted near bank on 520 columns: left, top, right, bottom
STANDS = {
    'palms': (3, 14, 96, 221),
    'bamboo': (90, 36, 220, 221),
    'stack': (304, 76, 368, 221),
    'rain': (349, 42, 517, 221),
}


def clean(palm):
    """Without the light rim the pale sky left round its leaves."""
    values = np.asarray(palm).copy()
    light = values[..., :3] @ LIGHT
    values[light > 128] = 0

    return Image.fromarray(values, 'RGBA')


def stand(kind, width):
    """One tree or group of the painted near bank, the whole painting taken at `width`."""
    scale = width / 520
    box = tuple(round(edge * scale) for edge in STANDS[kind])

    return without_plum(cut(art('river-mid', width), box, gap=0), '#1f3c38')


def sandy(bank):
    """The painted red clay goes over to river sand, its light and its cracks kept."""
    values = np.asarray(bank).astype(float).copy()
    clay = (values[..., 0] > values[..., 1] + 10) & (values[..., 3] > 0)
    light = np.clip((values[..., :3] @ LIGHT) * 1.12 + 14, 0, 235)[..., None]
    sand = rgb('#d2bd86') * light / (rgb('#d2bd86') @ LIGHT)
    values[clay, :3] = mix(values[..., :3], sand, 0.88)[clay]

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')


def bar(width, seed=2, tall=9):
    """A low bar of sand with grass on its back, thin at both ends."""
    grass = np.asarray(sandy(hedge()))[14:14 + tall]
    across = (np.arange(width) + seed * 17) % 200
    across = np.where(across > 99, 199 - across, across)

    return tapered(Image.fromarray(grass[:, across], 'RGBA'), width // 3, width // 3, seed)


def moored(kind, width=72):
    """One of the painted long boats, small on far water: 0 pale and laden, 1 pale, 2 brown."""
    return [one for one in pieces(art('boats', width), gap=0, smallest=60, rows=False)][kind]
