"""The rooms under the Naga Stair: their back walls laid from the kit's own stones, what the raiders and
the old builders left standing before them, and the lamp that lights it all."""
from PIL import Image

from pb_zone_stair_tools import BACKDROPS, lay, mossed, np, onto, palette_of, picture_of, pixels_of

BAYER = np.array(((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))) / 16
DARK = np.array((0.36, 0.46, 0.5))
WARM = np.array((1.12, 0.9, 0.62))
LEVELS = 5


def piece(name):
    return Image.open(BACKDROPS / 'dress' / f'{name}.png').convert('RGBA')


def wall(left, top, width, height):
    """Stones of the ground's own kit, taken where it has no roots."""
    fill = Image.open(BACKDROPS / 'fill-pb-stair.png').convert('RGBA')

    return fill.crop((left, top, left + width, top + height))


def lamplit(picture, lamps, floor=0.0):
    """Light in five steps round each lamp (x, y, reach), dithered from one step to the next."""
    pixels = pixels_of(picture)
    height, width = pixels.shape[:2]
    down, across = np.mgrid[0:height, 0:width]
    light = np.full((height, width), floor)
    for x, y, reach in lamps:
        far = np.hypot(across - x, (down - y) * 1.15)
        light = np.maximum(light, 1 - far / reach)

    grain = BAYER[down % 4, across % 4]
    steps = np.clip(np.floor(light.clip(0, 1) * LEVELS + grain * 0.8), 0, LEVELS) / LEVELS
    tint = DARK + (WARM - DARK) * steps[..., None]
    pixels[..., :3] = np.clip(pixels[..., :3] * tint, 0, 255).astype(np.uint8)

    return picture_of(pixels)


def niche(width, height):
    """A dark recess with a sandstone frame."""
    frame = np.zeros((height, width, 4), np.uint8)
    frame[...] = (150, 128, 98, 255)
    frame[0], frame[:, 0] = (206, 184, 140, 255), (190, 166, 124, 255)
    for down in range(3, height - 4):
        frame[down, 3:-3] = (24 + down, 28 + down, 32 + down // 2, 255)

    frame[-4:-3, 3:-3] = (92, 74, 56, 255)
    frame[-1] = (74, 60, 50, 255)

    return picture_of(frame)


def tunnel(width, height, deep=4):
    """A drain that runs into the hill: its courses of stone one behind the other, each darker."""
    mouth = pixels_of(wall(330, 150, width, height))
    mouth[...] = np.where(mouth[..., :1] > 0, mouth, 255)
    for ring in range(deep + 1):
        inside = mouth[ring * 4:, ring * 4:width - ring * 4]
        shade = 0.62 ** (ring + 1)
        inside[..., :3] = pixels_of(wall(330 + ring * 9, 154, inside.shape[1], inside.shape[0]))[..., :3] * shade
        inside[0, :, :3] = np.minimum(255, inside[0, :, :3] * 1.9 + 6)
        inside[:, 0, :3] = np.minimum(255, inside[:, 0, :3] * 1.6 + 4)

    inner = (deep * 4 + 1, deep * 4 + 1)
    mouth[inner[0]:, inner[1]:width - inner[1], :3] = (22, 28, 32)
    chance = np.random.default_rng(4)
    for y in range(height - 7, height):
        inset = 4 + (height - 1 - y) * 2
        mouth[y, inset:width - inset, :3] = (38, 74, 76)
        for _ in range(3):
            x = chance.integers(inset, width - inset - 8)
            mouth[y, x:x + chance.integers(3, 9), :3] = (104, 158, 142)

    return picture_of(mouth)


def drain():
    """Behind the old drain: the tunnel it runs from, and roots that came in after the water."""
    canvas = lamplit(wall(300, 150, 136, 64), [(6, 52, 46), (130, 34, 56)], 0.2)
    lay(canvas, tunnel(48, 40), 34, 24)
    lay(canvas, piece('roots-0'), 84, 0)

    return mossed(canvas, 9, 0.1)


ROOMS = {'st-drain-back': drain}


if __name__ == '__main__':
    for name, build in ROOMS.items():
        picture = build()
        onto(picture, palette_of([picture], 32)).save(BACKDROPS / f'{name}.png', optimize=True)
        print(name, picture.size)
