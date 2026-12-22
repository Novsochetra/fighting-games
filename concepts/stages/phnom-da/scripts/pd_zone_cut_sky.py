"""The storm over the Laterite Cut: two layers of cloud that run on round the picture, the heavy
bellies slow and high, the torn scud low and quick; the gust that blows a veil of rain across; and the
light of its lamps and its fire, which the game multiplies onto whatever stands near them (`color-dodge`),
so black stays black."""
import numpy as np
from PIL import Image

from pd_fx_lamps import LAMP, broken
from pd_fx_tools import wavy
from pd_hill_kit import HEIGHT, picture_of, without_specks
from pd_zone_cut_firelight import campfire

# dark belly to pale torn rim, out of the painted sky's own slate, toward indigo
SLATE = np.array([(21, 29, 40), (28, 39, 51), (38, 51, 64), (54, 69, 81), (80, 96, 107)], float)
# the storm's gloom under the bellies: its colour, how much of it at the top of the sky and lower down
GLOOM, GLOOMY = (21, 29, 43), ((0, 50, 72, 104, 140, 176), (0.8, 0.79, 0.64, 0.38, 0.2, 0))
# and the bank of it that stands over the pit alone, in steps from its top down
BANK, BANKED = (416, 112), (150, 142, 120, 64)
WIDTH = 1024
FRAMES = 3
FLICKER = (1, 0.88, 0.95)
# how many pixels further each light reaches in a frame, out of step with how bright it is
BREATH = (0, 1, -1)


def banked(field, solid, cuts):
    """Flat steps of tone by how deep a pixel lies in its cloud, the rim palest."""
    step = np.digitize(field, cuts)
    tones = SLATE[np.clip(len(SLATE) - 1 - step, 0, len(SLATE) - 1)]
    pixels = np.zeros((HEIGHT, WIDTH, 4))
    pixels[:field.shape[0]] = np.dstack([tones, solid * 255.0])

    return pixels


def bellies():
    """`cut-cloud`: the storm's low bellies along the top of the picture, and the gloom they throw on the sky
    under them, less of it toward the horizon, where the shear legs stand against what light is left."""
    rows = 60
    field = wavy((rows, WIDTH), 110, 30, 5) * 0.8 + wavy((rows, WIDTH), 34, 9, 6) * 0.42
    field += wavy((rows, WIDTH), 9, 3, 7) * 0.16
    field += 0.75 - np.arange(rows)[:, None] / 21

    clouds = banked(field, field > 0, (0.12, 0.3, 0.62, 1.1))
    shade = np.interp(np.arange(HEIGHT), *GLOOMY)[:, None].repeat(WIDTH, 1) * 255
    gloom = np.dstack([np.broadcast_to(np.array(GLOOM, float), (HEIGHT, WIDTH, 3)), shade])
    clear = clouds[..., 3] == 0
    clouds[clear] = gloom[clear]

    return picture_of(clouds)


def bank():
    """`cut-bank`: the storm's darkest, over the pit: the gloom once more, its foot torn, thinner by steps."""
    wide, rows = BANK
    down = np.arange(rows)[:, None] / rows + wavy((rows, wide), 60, 12, 31) * 0.16 + wavy((rows, wide), 17, 5, 32) * 0.06
    alpha = np.array((*BANKED, 0))[np.digitize(down, (0.4, 0.6, 0.78, 0.92))]
    pixels = np.zeros((HEIGHT, wide, 4))
    pixels[:rows] = np.dstack([np.broadcast_to(np.array(SLATE[0]), (rows, wide, 3)), alpha])

    return picture_of(pixels)


def rolled(picture, by):
    return Image.fromarray(np.roll(np.asarray(picture), by, axis=1))


def without_rags(picture, smallest):
    """The small rags taken out, one lying over the picture's end judged whole, so it still wraps."""
    half, quarter = WIDTH // 2, WIDTH // 4
    kept = np.asarray(without_specks(picture, smallest)).copy()
    round_the_end = np.asarray(rolled(without_specks(rolled(picture, half), smallest), half))
    kept[:, :quarter], kept[:, -quarter:] = round_the_end[:, :quarter], round_the_end[:, -quarter:]

    return Image.fromarray(kept)


# a gust: `(middle, half width, how thick)` of each of its veils, and how far it leans for every row
VEILS = [(180, 52, 1.15), (262, 26, 0.9), (318, 16, 0.6), (92, 22, 0.6), (430, 34, 0.55), (540, 20, 0.5)]
GUST = 640
LEAN = 0.4
# the drops in it, and the grey of what is too far to be drops: paler it was a sunbeam
RAIN, VEIL, DROP = (168, 184, 192), (108, 127, 140), 112
ALPHAS = np.array((0, 22, 42, 62, 80))


def gust():
    """`cut-gust`: sheets of rain torn into slanting veils, thinner air between them."""
    rows, columns = np.mgrid[0:HEIGHT, 0:GUST]
    along = (columns - rows * LEAN) % GUST
    grain = wavy((HEIGHT, GUST), 5, 90, 25)[rows, along.astype(int)]
    share = sum(np.exp(-(((along - middle) / half) ** 2)) * thick for middle, half, thick in VEILS)
    share *= (0.8 + grain * 0.35) * np.clip(1.15 - rows / 420, 0, 1)
    alpha = ALPHAS[np.clip(np.digitize(share, (0.16, 0.36, 0.6, 0.84)), 0, 4)].astype(float)

    rng = np.random.default_rng(26)
    for _ in range(270):
        middle, half, _ = VEILS[int(rng.integers(0, len(VEILS)))]
        x, top, long = rng.normal(middle, half * 0.8), int(rng.integers(0, HEIGHT - 24)), int(rng.integers(10, 26))
        for row in range(top, top + long):
            alpha[row, round(x + row * LEAN) % GUST] = DROP

    colours = np.where((alpha == DROP)[..., None], np.array(RAIN, float), np.array(VEIL, float))

    return picture_of(np.dstack([colours, alpha]))


def scud():
    """`cut-scud`: rags of cloud torn off under them."""
    rows = 84
    field = wavy((rows, WIDTH), 60, 9, 15) * 0.9 + wavy((rows, WIDTH), 17, 4, 16) * 0.4
    middle = np.abs(np.arange(rows)[:, None] - 50) / 26
    field += -0.66 - np.clip(middle - 0.5, 0, 2) * 1.4

    return without_rags(picture_of(banked(field - 0.02, field > 0, (0.34, 0.8, 9, 10))), 150)


def warm(size, peak, flicker, breath=0):
    """Light round a flame, wider than it is tall: the share of white each channel gains there."""
    width, height = size
    rows, columns = np.mgrid[0:height, 0:width]
    away = np.hypot((columns + 0.5 - width / 2) / (width / 2 - 1 + breath), (rows + 0.5 - height / 2) / (height / 2 - 1 + breath))
    share = np.clip(1 - away, 0, 1) ** 1.25 * flicker

    return picture_of(np.dstack([np.array(peak, float) * 255 * share[..., None], np.where(share > 0.01, 255, 0)]))


# each light: its size and how much its middle gains in red, green and blue
WARM = {'cut-warm-lamp': ((132, 92), (0.44, 0.31, 0.1)),
        # the first screen's gallery, as far as the boat drawn up in it
        'cut-warm-gallery': ((184, 104), (0.52, 0.36, 0.11)),
        'cut-warm-candle': ((60, 44), (0.32, 0.2, 0.04))}


def clouds():
    return {'cut-cloud': bellies(), 'cut-bank': bank(), 'cut-scud': scud(), 'cut-gust': gust()}


def lights():
    lamps = {f'{name}-{frame}': warm(size, peak, FLICKER[frame], BREATH[frame])
             for name, (size, peak) in WARM.items() for frame in range(FRAMES)}

    lamps.update({f'cut-reflect-{frame}': broken(31, 34, frame, 21, LAMP, 0.8) for frame in range(4)})

    return {**lamps, **{f'cut-warm-fire-{frame}': campfire(frame, FLICKER[frame]) for frame in range(FRAMES)}}
