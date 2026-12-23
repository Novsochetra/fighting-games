"""The porch of the next wing on its own terrace: a door under a carved gable, alone among the trees
beyond the ridge that gives way, with the evening through it. It is what he is walking to when the roof
goes, and it stands on as it did, a gallery's width further back."""
import numpy as np
from PIL import Image

from bm_art import light, pieces, snapped, without_specks
from bm_kit_matter import ramp
from bm_scene_roofs_tones import CHATGPT, lightness, lit_edge

LIBRARY = CHATGPT / 'library.png'
# its stone in the sun, a little into the haze, and its shade
STONE = ramp('#2c5570', '#3f6c88', '#5b8798', '#b4925c', '#d4aa60', '#ecc36c', '#fddc88', '#fff1ba')
# the porch and as much of the library's base as stands on either side of it, the middle of its door and
# the opening in that
SPOT, MIDDLE, DOOR = (60, 50, 222, 172), 78, (62, 43, 95, 90)
# how far the wall beside the door still stands, course by course from its lintel down, left and right,
# and the row the base begins on
COURSE, WALLS, BASE = 9, ((37, 38), (41, 36), (39, 42), (46, 45), (44, 52), (52, 50), (57, 61)), 91
ENDS = ((70, 66), (76, 72), (72, 78), (78, 81))


def porch():
    whole = pieces(snapped(LIBRARY))[0][1].crop(SPOT)
    pixels = np.asarray(whole)
    y, x = np.mgrid[0:whole.height, 0:whole.width]
    bright = np.clip((lightness(pixels) - 60) / 160, 0, 1)
    share = bright * 1.05 - (x - 24) / 106 * 0.16 + 0.03 - (y >= BASE) * 0.06

    out = np.zeros_like(pixels)
    out[..., :3] = STONE[np.clip((share * 7).round(), 0, 7).astype(int)]
    out[..., 3] = np.where(standing(x, y) & (pixels[..., 3] > 0), 255, 0)

    left, top, right, bottom = DOOR
    # whole while its edges are lit: the door's own stones have a light of their own
    out[top:bottom, left:right, 3] = 255
    lit = np.asarray(lit_edge(without_specks(Image.fromarray(out), 20), (255, 233, 160))).copy()
    lit[top:bottom, left:right] = 0
    reveal(lit)

    # the painting's own pale line along the head of the door
    lit[top - 1, left - 2:right + 2] = (*STONE[1], 255)

    return Image.fromarray(lit)


# how thick the door's stones are, as we see them past its edge: the left jamb, the lintel, the right one
THICK = (6, 4, 7)


def reveal(out):
    """The inside of the doorway: the left jamb between us and the sun, deep in its shade, the right one full
    in it but for the lintel's own shadow, and a worn sill."""
    left, top, right, bottom = DOOR
    near, over, far = THICK
    y, x = np.mgrid[top:bottom, left:right]
    joint = (y - top) % 12 == 9
    dark = np.where((x == left) | (x == left + near - 1), 0, 1) - joint
    head = np.where(y == top + over - 1, 0, 1)
    along = x - (right - far)
    sunny = 5.0 - (along > 2) - (along > far - 2) * 3 - joint * 2 + ((y - top) % 12 == 10)
    sunny = np.where(y - top < 9 + (far - along) * 0.8, 1 + (along < 2), sunny)
    tone = np.where(x < left + near, dark, np.where(y < top + over, head, sunny))
    tone = np.where(y >= bottom - 3, np.where(y == bottom - 3, 6 - (x < left + near + 3) * 4, 4 - (x < left + near + 5) * 2), tone)
    there = (x < left + near) | (y < top + over) | (along >= 0) | (y >= bottom - 3)

    area = out[top:bottom, left:right]
    area[there, :3] = STONE[np.clip(tone, 0, 7).round().astype(int)][there]
    area[there, 3] = 255


def standing(x, y):
    """What has not fallen: the gable whole, the pillars, the wall beside each as far as its stones hold,
    and the base, longer than all of it."""
    away = np.abs(x - MIDDLE)
    side = (x > MIDDLE).astype(int)
    gable = (y < 36) & (away < 4 + (y + 2) * 1.35) & (away < 47)
    course = np.clip((y - 30) // COURSE, 0, len(WALLS) - 1)
    wall = (y >= 30) & (y < BASE) & (away < np.array(WALLS)[course, side])
    step = np.clip((y - BASE) // 8, 0, len(ENDS) - 1)

    return gable | wall | (y >= BASE) & (away < np.array(ENDS)[step, side])


# the sun past the door's left jamb: [where each bar crosses its first row, half as wide, how strong], how far
# each goes over a row, and the row of the sill it lies down on
BARS, LEANS, SILL = ((6, 4.5, 1.0), (21, 2.2, 0.8)), 0.62, 40


def bars(wide=84, tall=88):
    """Two bars of the evening through the door, slanted, that land on its sill and lie across the steps
    before it, broken where one step ends over the next."""
    y, x = np.mgrid[0:tall, 0:wide]
    cover = np.zeros((tall, wide))
    for start, half, strong in BARS:
        # in the air one even tone with an edge to it, as a blur would be all one saw of the view
        air = (np.abs(x - start - y * LEANS) < half) * (y < SILL) * (x > 6) * (x < 34) * 0.5
        step = (y - SILL) // 7
        lying = np.clip(1.5 - np.abs(x - start - SILL * LEANS - (y - SILL) * 0.5 - step * 5) / (half + 1.5), 0, 1)
        lying = lying * (y >= SILL) * np.where((y - SILL) % 7 < 5, 1, 0.35) * np.clip((tall - y) / 44, 0, 1) * 0.95
        cover = np.maximum(cover, np.maximum(air, np.round(lying * strong * 3) / 3))

    return light(cover, (214, 142, 66), 0.6)


def spill(wide=104, tall=14):
    """The same two bars where they reach the cracked stones he walks on."""
    y, x = np.mgrid[0:tall, 0:wide]
    cover = np.zeros((tall, wide))
    for start, half, strong in ((22, 13, 1.0), (60, 7, 0.75)):
        cover = np.maximum(cover, np.clip(1.4 - np.abs(x - start - y * 1.6) / half, 0, 1) * strong)

    return light(cover * np.clip(1.15 - y / tall, 0, 1), (206, 134, 56), 0.5)
