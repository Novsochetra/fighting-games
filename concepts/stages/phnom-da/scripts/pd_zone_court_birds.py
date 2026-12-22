"""The village's duck and drake in the court's low gold light: their black outline a warm brown that
does not close up at this size, and the sun along their backs."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS, home

FRAMES = 4
OUTLINE, SUN = (72, 50, 46), (240, 198, 118)
BLACK, HEAD = 16, (40, 92, 70)


def in_the_sun(bird):
    pixels = np.asarray(bird.convert('RGBA')).copy()
    solid = pixels[..., 3] > 0
    dark = solid & (pixels[..., :3] @ np.array([0.3, 0.59, 0.11]) < BLACK)
    open_above = ~np.pad(solid, ((1, 0), (0, 0)))[:-1]
    green = solid & ~dark & (pixels[..., 1].astype(int) > pixels[..., 0] + 14) & (pixels[..., 0] < 40)
    pixels[green, :3] = HEAD
    pixels[dark, :3] = OUTLINE
    pixels[(dark | green) & open_above, :3] = SUN

    return Image.fromarray(pixels)


# the duck's sheet has her on the wing in its last two frames; the drake flies in her shape
ON_THE_WING = (4, 5)
GREY, BREAST = np.array((150, 148, 146)), np.array((92, 58, 50))


def as_drake(bird):
    """Grey over the back and the wings, the head green, the breast dark."""
    pixels = np.asarray(bird.convert('RGBA')).copy()
    rows, columns = np.nonzero(pixels[..., 3])
    front = columns.max()
    for y, x in zip(rows, columns):
        colour = pixels[y, x, :3].astype(float)
        value = colour @ np.array([0.3, 0.59, 0.11])
        if value < BLACK or (x > front - 4 and colour[0] > 150):
            continue
        if x > front - 8:
            pixels[y, x, :3] = HEAD
        elif x > front - 11:
            pixels[y, x, :3] = BREAST
        else:
            pixels[y, x, :3] = np.clip(GREY * (0.45 + value / 190), 0, 255)

    return Image.fromarray(pixels)


# where the wing ends and the body begins: the row, and the head's first column
SHOULDER, NECK, LOW = 11, 14, 0.75


def wing_down(bird):
    """The stroke the sheet has no frame of: the raised wing turned under him, foreshortened."""
    pixels = np.asarray(bird.convert('RGBA'))
    wing, body = pixels[:SHOULDER, :NECK], pixels.copy()
    body[:SHOULDER - 1, :NECK] = 0
    tall = round(SHOULDER * LOW)
    out = np.zeros((SHOULDER + 2 + tall, *pixels.shape[1:]), np.uint8)
    for row in range(tall):
        out[SHOULDER + 2 + row, :NECK] = wing[SHOULDER - 1 - round(row / LOW)]
    kept = body[:len(out)]
    solid = kept[..., 3] > 0
    out[:len(kept)][solid] = kept[solid]

    return Image.fromarray(out)


def ducks():
    swimming = {f'court-{bird}-{frame}': in_the_sun(Image.open(BACKDROPS / f'dress/{bird}-{frame}.png'))
                for bird in ('duck', 'drake') for frame in range(FRAMES)}
    flying = {}
    for i, frame in enumerate(ON_THE_WING):
        hen = Image.open(home(f'dress/duck-{frame}.png'))
        shape = hen if i == 0 else wing_down(hen)
        flying[f'court-duck-fly-{i}'] = in_the_sun(shape)
        flying[f'court-drake-fly-{i}'] = in_the_sun(as_drake(shape))

    return {**swimming, **flying}
