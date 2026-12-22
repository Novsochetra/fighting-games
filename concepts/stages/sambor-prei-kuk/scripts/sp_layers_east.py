"""What the scenery of the last four zones (Fig Ruin, Dig, Gallery, Lion Terrace) is laid with: pieces
cut from the paintings at their own pixels, toned and hazed by how far they stand, and laid over
each other on long strips whose feet are always hidden.
"""
from functools import lru_cache

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import keyed, onto, painting, palette_of, pink, save, shrunk
from bs_cut import unpurpled

VIEW = 216
GRAIN = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
OUT = 'backdrops/sambor-prei-kuk'


def picture(values):
    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def numbers(image):
    return np.asarray(image.convert('RGBA')).astype(float)


def largest(piece):
    # the thing itself, without the crumbs of its neighbours that its box also holds
    values = np.asarray(piece).copy()
    solid = values[..., 3] > 0
    labels, count = ndimage.label(solid, np.ones((3, 3)))
    sizes = ndimage.sum(solid, labels, range(1, count + 1))
    values[labels != 1 + int(np.argmax(sizes))] = 0

    return Image.fromarray(values, 'RGBA')


def rimmed_by_itself(piece):
    # an edge pixel still half ground-pink takes the colour of the paint just inside it
    values = np.asarray(piece).copy()
    solid = values[..., 3] > 0
    inside = ndimage.binary_erosion(solid, np.ones((3, 3)))
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    pinkish = solid & ~inside & (red > green + 10) & (blue > green - 12)
    if not inside.any():
        return piece

    rows, columns = ndimage.distance_transform_edt(~inside, return_distances=False, return_indices=True)
    values[pinkish] = values[rows[pinkish], columns[pinkish]]

    return Image.fromarray(values, 'RGBA')


@lru_cache(maxsize=None)
def cut(name, box=None, scale=1.0, *, loose=False, colours=28):
    piece = keyed(f'sp-{name}', box)
    piece = rimmed_by_itself(piece if loose else largest(piece))
    piece = piece.crop(piece.getbbox())
    if scale == 1:
        return piece

    # folded first, so a smaller piece takes whole colours and never a blend of two
    return shrunk(onto(piece, palette_of([piece], colours)), width=max(1, round(piece.width * scale)))


@lru_cache(maxsize=None)
def scene(name, box, width, colours=40):
    # an opaque painting, or one whose pixels are too fine to find: folded, then read by whole colours
    image = painting(f'sp-{name}').crop(box).convert('RGBA')
    half = image.resize((image.width // 2, image.height // 2), Image.Resampling.BOX)
    values = np.asarray(shrunk(onto(half, palette_of([half], colours)), width=width)).copy()
    values[pink(values)] = 0

    return picture(unpurpled(values.astype(float)))


def flipped(piece):
    return piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def toned(piece, light=1.0, sat=1.0):
    values = numbers(piece)
    grey = values[..., :3] @ (0.3, 0.59, 0.11)
    values[..., :3] = (grey[..., None] + (values[..., :3] - grey[..., None]) * sat) * light

    return picture(values)


def hazed(piece, colour, share, sat=1.0):
    values = numbers(toned(piece, 1, sat) if sat != 1 else piece)
    values[..., :3] = values[..., :3] * (1 - share) + np.array(colour) * share

    return picture(values)


def glowing(piece, spots, colour, gain=1.1, add=0.35, steps=6):
    # lamplight or day laid on the paint itself round each spot (x, y, across, down), in whole steps
    values = numbers(piece)
    y, x = np.mgrid[0:values.shape[0], 0:values.shape[1]].astype(float)
    grain = np.tile(GRAIN, (values.shape[0] // 4 + 1, values.shape[1] // 4 + 1))[: values.shape[0], : values.shape[1]]
    near = np.zeros(values.shape[:2])
    for at, row, across, down in spots:
        near = np.maximum(near, np.clip(1 - np.hypot((x - at) / across, (y - row) / down), 0, 1))

    near = (np.floor(near ** 1.3 * steps + grain) / steps)[..., None]
    warm = np.array(colour, float)
    values[..., :3] = values[..., :3] * (1 + gain * near * warm / warm.max()) + warm * add * near ** 2

    return picture(values)


def sunlit(piece, gold, share, over=112, light=1.0):
    # what already faces the light turns toward the sun's colour; the shade is left cool
    values = numbers(piece)
    grey = values[..., :3] @ (0.3, 0.59, 0.11)
    lit = np.clip((grey - over) / 60, 0, 1)[..., None] * share
    values[..., :3] = (values[..., :3] * (1 - lit) + np.array(gold) * lit) * light

    return picture(values)


class Strip:
    def __init__(self, width, height=VIEW, fill=None):
        self.image = Image.new('RGBA', (width, height), (*fill, 255) if fill else (0, 0, 0, 0))

    def lay(self, piece, x, foot, flip=False):
        # its last painted row stands on `foot`; what falls outside the strip is left off
        piece = flipped(piece) if flip else piece
        self.hang(piece, x, foot + 1 - piece.height)

        return self

    def hang(self, piece, x, top):
        sheet = Image.new('RGBA', self.image.size)
        sheet.paste(piece, (round(x), round(top)))
        self.image.alpha_composite(sheet)

        return self

    def each(self, piece, spots, foot):
        for at, spot in enumerate(spots):
            self.lay(piece, spot, foot, flip=at % 2 == 1)

        return self


def folded(image, colours=32):
    clean = picture(unpurpled(numbers(image)))

    return onto(clean, palette_of([clean], colours))


def store(image, name, colours=32):
    done = folded(image, colours)
    solid = np.asarray(done)[..., 3]
    save(done.convert('RGB') if solid.all() else done, f'{OUT}/{name}.png')

    return done
