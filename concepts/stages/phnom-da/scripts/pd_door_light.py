"""The light on Phnom Da's doors: low gold from the left, slate-blue shade, a lamp inside, and a
small palette. `pd_door.py` and `pd_entry_door.py` use it.
"""
import numpy as np
from PIL import Image

LUMA = np.array([0.299, 0.587, 0.114])
GOLD = np.array([255, 206, 118])
SLATE = np.array([44, 56, 88])
# a pixel darker than the first takes the shade, one lighter than the second takes the sun
SHADE_BELOW, SUN_ABOVE = 70, 130

FLAME = np.array([255, 236, 170])
# the doorway's dark, and its warmth from the lamp outward: [reach in pixels, colour]
DARK = (34, 26, 36)
GLOW = [(9, (58, 36, 34)), (6, (92, 50, 32)), (3, (168, 94, 42))]


def pixels(picture):
    return np.asarray(picture.convert('RGBA')).astype(float)


def image(values):
    return Image.fromarray(np.clip(values.round(), 0, 255).astype(np.uint8))


def toward(values, where, colour, share):
    values[where, :3] += (np.array(colour) - values[where, :3]) * share


def left_edges(solid):
    before = np.zeros_like(solid)
    before[:, 1:] = solid[:, :-1]

    return solid & ~before


def sunlit(picture, sun=GOLD, shade=SLATE, shares=(0.16, 0.2), rim=0.45):
    """The shares are how far the lit pixels lean to the sun and the dark ones to the shade."""
    values = pixels(picture)
    solid = values[..., 3] > 0
    luma = values[..., :3] @ LUMA

    toward(values, solid & (luma > SUN_ABOVE), sun, shares[0])
    toward(values, solid & (luma < SHADE_BELOW), shade, shares[1])
    toward(values, left_edges(solid) & (luma > SHADE_BELOW), sun, rim)

    return image(values)


def lamp_inside(picture, opening):
    """One small oil lamp far inside, low in the doorway's dark: three plain steps of warmth round it,
    a little taller than wide, its light on the floor before it and on the jambs' inner edges."""
    values = pixels(picture)
    left, top, right, bottom = opening
    inside = values[top:bottom, left:right, :3]
    dark = inside @ LUMA < 36
    inside[dark] = DARK

    rows, columns = np.mgrid[0:bottom - top, 0:right - left]
    lamp_x, lamp_y = right - left - 7, bottom - top - 13
    # two pixels of the sprite are one of the scene, and a step's edge keeps to those
    apart = np.hypot((columns // 2 - lamp_x // 2) * 2, (rows // 2 - lamp_y // 2) * 1.6)
    for reach, colour in GLOW:
        inside[dark & (apart < reach)] = colour
    jamb = ~dark & (np.abs(rows - lamp_y) < 15)
    inside[jamb] += np.array((52, 24, 4)) * (1 - np.abs(rows - lamp_y)[jamb] / 15)[:, None]
    inside[dark & (rows > lamp_y + 8) & (np.abs(columns - lamp_x) < 5)] = GLOW[1][1]

    inside[lamp_y - 4:lamp_y, lamp_x:lamp_x + 2] = FLAME
    inside[lamp_y:lamp_y + 2, lamp_x:lamp_x + 2] = GOLD
    inside[lamp_y + 2:lamp_y + 4, lamp_x - 2:lamp_x + 4] = (150, 74, 44)

    return image(values)


def folded(picture, colours):
    """Each pixel onto the nearest of a few colours, found by k-means over the picture's own."""
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    paint = values[solid][:, :3].astype(float)
    found, counts = np.unique(paint, axis=0, return_counts=True)
    weights = np.sqrt(counts)

    middles = found[[int(weights.argmax())]]
    while len(middles) < min(colours, len(found)):
        far = ((found[:, None] - middles[None]) ** 2).sum(axis=2).min(axis=1)
        middles = np.vstack([middles, found[(far * weights).argmax()]])

    for _ in range(40):
        nearest = ((found[:, None] - middles[None]) ** 2).sum(axis=2).argmin(axis=1)
        middles = np.array([
            np.average(found[nearest == i], axis=0, weights=weights[nearest == i]) if (nearest == i).any() else middle
            for i, middle in enumerate(middles)
        ])

    nearest = ((paint[:, None] - middles[None]) ** 2).sum(axis=2).argmin(axis=1)
    values[solid, :3] = middles[nearest].round().astype(np.uint8)

    return Image.fromarray(values)
