"""The two plates of the water zones: a painted sky over a horizon at row 128, and under it the
drowned plain, which is that sky again, broken into streaks and running to silt near the eye."""
import numpy as np
from PIL import Image

from pd_art import CACHE, graded, painting, raw_path
from pd_back_water_kit import few_colours, picture_of, pixels_of

HORIZON = 128
HEIGHT = 216
RAW_WIDTH = 1568
SILT = (150, 140, 112)

# the painting's row where its sky meets its water, and the plate's width
SKIES = {
    'sky-fields': {'horizon': 430, 'width': 512, 'water': (176, 187, 170), 'line': (205, 211, 184)},
    'sky-rain': {'horizon': 488, 'width': 528, 'water': (140, 163, 170), 'line': (176, 196, 202),
                 'rain_from': 392, 'dim': (0.9, 0.93, 0.95)},
}


def smooth(values, reach):
    kernel = np.ones(reach) / reach
    padded = np.pad(values, ((reach, reach), (0, 0)), mode='edge')

    return np.stack([np.convolve(padded[:, i], kernel, 'same') for i in range(3)], 1)[reach:-reach]


def rain_turned(rgb, top):
    """The painted rain leans against this storm's wind: that band is turned round, and given back
    the light it had from left to right."""
    band = rgb[top:].astype(float)
    turned = band[:, ::-1]
    gain = smooth(band.mean(0), 160) / smooth(turned.mean(0), 160)
    out = rgb.astype(float)
    share = np.clip(np.arange(len(band)) / 24, 0, 1)[:, None, None]
    out[top:] = band * (1 - share) + turned * gain[None] * share

    return np.clip(out, 0, 255).astype(np.uint8)


def sky(name):
    """The painted sky alone, its rows drawn together so that its foot stands on the horizon."""
    look = SKIES[name]
    rgb = np.asarray(Image.open(raw_path(name)).convert('RGB'))[:look['horizon']]
    if 'rain_from' in look:
        rgb = rain_turned(rgb, look['rain_from'])

    tall = round(HORIZON * RAW_WIDTH / look['width'])
    CACHE.mkdir(parents=True, exist_ok=True)
    source = CACHE / f'bw-{name}-{tall}-t.png'
    Image.fromarray(rgb).resize((RAW_WIDTH, tall), Image.Resampling.LANCZOS).save(source)
    picture = painting(str(source), look['width'], 32, keyed=False)
    picture = graded(picture, look.get('dim', (1, 1, 1)))

    return picture.resize((look['width'], HORIZON), Image.Resampling.NEAREST)


def streaked_row(row, chance, long):
    """One row of water: the sky's colours in level runs, as long as the row is near."""
    out = np.empty_like(row)
    x = -int(chance.integers(0, long))
    while x < len(row):
        run = int(chance.integers(long // 3 + 2, long + 3))
        middle = int(np.clip(x + run / 2 + chance.normal(0, long / 3), 0, len(row) - 1))
        out[max(x, 0):x + run] = row[middle]
        x += run

    return out


def water(sky_picture, look, seed=7):
    chance = np.random.default_rng(seed)
    above = pixels_of(sky_picture)[..., :3].astype(float)
    depth = HEIGHT - HORIZON
    out = np.empty((depth, above.shape[1], 3))
    row = 0
    while row < depth:
        near = row / depth
        thick = 1 + int(near > 0.35) + int(near > 0.75 and chance.random() < 0.5)
        mirrored = np.clip(HORIZON - 3 - row * 1.25 + chance.normal(0, 1.5 + 5 * near), 0, HORIZON - 1)
        streaks = streaked_row(above[int(mirrored)], chance, int(14 + 60 * near))
        flat = np.array(look['water'], float)
        silt = 0.42 * max(near - 0.25, 0) / 0.75
        mixed = (streaks * 0.42 + flat * 0.58) * (1 - silt) + np.array(SILT) * silt
        out[row:row + thick] = mixed
        row += thick

    out[0] = look['line']
    opaque = np.full(out.shape[:2] + (1,), 255.0)

    return few_colours(picture_of(np.concatenate([out, opaque], 2)), 14)


def plate(name):
    look = SKIES[name]
    above = sky(name)
    whole = Image.new('RGBA', (look['width'], HEIGHT))
    whole.paste(above, (0, 0))
    whole.paste(water(above, look), (0, HORIZON))

    return whole
