"""The stair's frangipani, taken out of the mock stair screen by the flat tones the haze is painted in."""
from pb_layers_day_kit import LIGHT, Image, art, cut, mix, np, rgb

HAZE = {'pale': '#9ea89a', 'soft': '#83a099', 'teal': '#6a9296', 'deep': '#396068', 'olive': '#547765'}


def mock():
    return art('mock-stair', 520, keyed=False)


def of_tones(values, names, within=8):
    away = [np.abs(values[..., :3].astype(int) - rgb(HAZE[name])).max(axis=-1) for name in names]

    return np.min(away, axis=0) <= within


def frangipani():
    """The frangipani in flower on the first landing: its crown and the forked trunk to the rail."""
    values = np.asarray(mock())[74:170, 108:236].copy()
    values[of_tones(values, HAZE, 9)] = 0
    values[74:, 79:] = 0
    values[92:] = 0
    tree = cut(Image.fromarray(values, 'RGBA'), (0, 0, 128, 96), gap=0)

    return rooted(warm(tree))


def warm(picture):
    """The mock's red bark goes over to the brown of the painted trees."""
    values = np.asarray(picture).astype(float).copy()
    red = values[..., 0] > values[..., 1] * 1.5
    light = values[..., :3] @ LIGHT
    bark = np.array([1.22, 0.94, 0.72])[None, None] * light[..., None]
    flower = light > 150
    values[red & ~flower, :3] = mix(values[..., :3], bark, 0.75)[red & ~flower]

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')


def rooted(tree, more=46):
    """The trunk goes on down behind the road: its last rows over again, turned about each time."""
    values = np.asarray(tree)
    trunk = values[-14:].copy()
    columns = np.flatnonzero(trunk[-1, :, 3])
    trunk[:, :columns[0] - 2] = 0
    trunk[:, columns[-1] + 3:] = 0
    turned = np.concatenate([trunk[::-1], trunk])
    down = np.concatenate([turned] * (more // len(turned) + 1))[:more]

    return Image.fromarray(np.concatenate([values, down]), 'RGBA')
