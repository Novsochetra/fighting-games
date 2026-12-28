"""The war boats' colours and pixel brushes: the gallery wall's own grey-buff stone, rust lichen and moss,
so that a boat looks cut out of that wall, and the raiders' bamboo and red-brown timber.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from bc_art import GAME, painting, trimmed

BOATS = GAME / 'sprites/boats'
# darkest first: the wall's ramp, slate-teal in its shade and cream on its lit edges
STONE = ['#14252c', '#1d343b', '#2a474c', '#405c5a', '#5a7068', '#768576', '#949c86', '#b3b397', '#d1caaa',
         '#eee4c5']
RUST = ['#4a3a30', '#6e5038', '#96683f', '#c08a52']
MOSS = ['#2f4a36', '#51704a', '#7a9452']
GLOW = ['#c4622c', '#ff9a3c', '#ffcf6a', '#fff0b8']
BRONZE = ['#4a3420', '#7a5530', '#b98a45', '#e7c372']
BAMBOO = ['#272418', '#4c432a', '#726032', '#988046', '#bea866']
TIMBER = ['#2a1612', '#4e241a', '#7a3a26', '#a0563a', '#c47e52']
TARP = ['#4a3818', '#7c5c24', '#b08a3c', '#d8b45c']


def rgba(colour, alpha=255):
    return (*(int(colour[i:i + 2], 16) for i in (1, 3, 5)), alpha)


class Canvas:
    """A picture drawn pixel by pixel: every brush writes whole colours, nothing is blended."""

    def __init__(self, width, height):
        self.pixels = np.zeros((height, width, 4), np.uint8)

    @property
    def size(self):
        return self.pixels.shape[1], self.pixels.shape[0]

    def rect(self, x, y, width, height, colour):
        left, top = max(0, x), max(0, y)
        self.pixels[top:max(0, y + height), left:max(0, x + width)] = rgba(colour)

    def dot(self, x, y, colour):
        if 0 <= x < self.size[0] and 0 <= y < self.size[1]:
            self.pixels[y, x] = rgba(colour)

    def rows(self, x, y, shape, colours):
        """`shape` is a list of strings, a letter a pixel: `colours` says each letter's colour."""
        for down, line in enumerate(shape):
            for across, letter in enumerate(line):
                if letter in colours:
                    self.dot(x + across, y + down, colours[letter])

    def line(self, start, end, colour, thick=1):
        (x0, y0), (x1, y1) = start, end
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            x = round(x0 + (x1 - x0) * i / steps)
            y = round(y0 + (y1 - y0) * i / steps)
            self.rect(x, y, thick, thick, colour)

    def paste(self, picture, x, y):
        top = Image.fromarray(self.pixels)
        top.alpha_composite(picture, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
        self.pixels = np.asarray(top).copy()

    def outline(self, colour):
        """Every clear pixel beside a painted one takes the outline."""
        solid = self.pixels[..., 3] > 0
        beside = np.zeros_like(solid)
        beside[1:] |= solid[:-1]
        beside[:-1] |= solid[1:]
        beside[:, 1:] |= solid[:, :-1]
        beside[:, :-1] |= solid[:, 1:]
        self.pixels[beside & ~solid] = rgba(colour)

    def image(self):
        return Image.fromarray(self.pixels.copy())


def stone_of(picture, rust_keeps=True, shift=0):
    """A painting's part in the wall's stone: each pixel takes the ramp's colour for its brightness, and
    its warm browns stay as rust lichen. `shift` steps the whole part darker (negative) or lighter."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    rgb = pixels[..., :3].astype(int)
    grey = rgb @ np.array([0.3, 0.59, 0.11])
    steps = np.clip(np.searchsorted([22, 42, 62, 84, 106, 126, 148, 172, 200], grey) + shift, 0, 9)
    out = np.array([rgba(colour) for colour in STONE], np.uint8)[steps]
    if rust_keeps:
        warm = (rgb[..., 0] > rgb[..., 2] + 40) & (rgb[..., 0] > rgb[..., 1] + 18) & (grey < 130)
        rust = np.clip(np.searchsorted([50, 76, 104], grey), 0, 3)
        out[warm] = np.array([rgba(colour) for colour in RUST], np.uint8)[rust][warm]

    out[pixels[..., 3] == 0] = 0

    return Image.fromarray(out)


def painted(name):
    return trimmed(painting(name, colours=16))


def speckle(canvas, x, y, width, height, colours, seed, share=0.35):
    """A patch of lichen or moss on the painted pixels of a box, thicker at its middle."""
    random = np.random.default_rng(seed)
    for down in range(height):
        for across in range(width):
            far = ((across - width / 2) / (width / 2)) ** 2 + ((down - height / 2) / (height / 2)) ** 2
            px, py = x + across, y + down
            inside = 0 <= px < canvas.size[0] and 0 <= py < canvas.size[1]
            if inside and canvas.pixels[py, px, 3] and random.random() < share * (1.6 - far):
                canvas.dot(px, py, colours[random.integers(len(colours))])


def save_boat(picture, name):
    Path(BOATS).mkdir(parents=True, exist_ok=True)
    picture.save(BOATS / name, optimize=True)

    return picture
