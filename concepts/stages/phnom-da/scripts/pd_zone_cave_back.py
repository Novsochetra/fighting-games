"""The Cave's nearer layers behind the road, drawn for its own terrain: `cave-vault` 0.5, `cave-shore` 0.8
(`pd_zone_cave_hall.py` and `_gallery` are what lies behind them). Where column c of a layer stands: x = c - parallax * camera."""
import numpy as np

from pd_hill_kit import canvas, fewer_colours, hazed, lifted, picture_of, rgba, stand
from pd_hill_pieces import piece
from pd_zone_cave_rock import FAR, NEAR, crown, hang, line, ragged, rock
from pd_zone_cave_stone import spires

HEIGHT = 216
DARK = (37, 43, 70)
PALE = (200, 219, 226)


def cooled(picture, share=0.66):
    """Cold air over the painted wall: its greys go blue, its rust stays as warm as it was."""
    pixels = rgba(picture)
    rgb = pixels[..., :3]
    light = (rgb @ np.array([0.3, 0.59, 0.11]) / 255)[..., None]
    cold = np.array(DARK) + (np.array(PALE) - np.array(DARK)) * np.clip(light * 1.35 - 0.12, 0, 1)
    warm = np.clip((rgb[..., 0] - rgb[..., 2] - 26) / 40, 0, 1)[..., None]
    pixels[..., :3] = rgb + (cold - rgb) * share * (1 - warm * 0.75)

    return picture_of(pixels)


# far flowstone sinks into grey-violet air, so it never reads as ice
FAR_AIR = (70, 64, 92)


def pillar(scene, name, across, x, foot, flip=False, haze=0.36):
    """A painted column of flowstone, as cold as its layer."""
    thing = hazed(cooled(piece(name, across), 0.75), FAR_AIR, haze)

    return stand(scene, thing, x, foot, flip)


def vault(width=780):
    """The roof of the hall and what holds it up; it opens over the landing and the great chamber."""
    feet = ragged(line(width, [(0, 34), (40, 30), (74, 8), (150, 6), (176, 34), (214, 52), (262, 44),
                               (300, 62), (352, 56), (400, 70), (470, 78), (520, 66), (560, 38), (590, 6),
                               (672, 4), (700, 36), (736, 58), (780, 62)]), 21, 3.5, 14)
    down = np.arange(HEIGHT)[:, None]
    shade = -np.clip((feet[None] - down) / 40, 0, 1) * 1.3 - 0.3
    pixels, _ = rock((width, HEIGHT), np.zeros(width, int), feet, FAR, 31, (26, 11), shade)
    roof = picture_of(hang(pixels.astype(float), feet, FAR, 17))

    scene = canvas(width)
    shelf = ragged(line(width, [(0, 176), (60, 170), (120, 186), (230, 190), (300, 178), (350, 172),
                                (430, 186), (560, 190), (640, 186), (700, 172), (780, 168)]), 23, 2, 12)
    ground, _ = rock((width, HEIGHT), shelf, np.full(width, HEIGHT), FAR, 33, (24, 10))
    scene.alpha_composite(picture_of(crown(ground.astype(float), shelf, FAR, 5)))
    for name, across, x, foot, flip in (
            ('flow-column', 430, -22, 178, False), ('flow-column', 470, 296, 182, True),
            ('flow-column', 440, 690, 178, False)):
        pillar(scene, name, across, x, foot, flip)
    for x, wide, spots in ((178, 40, [(8, 14, 4), (30, 11, 4), (19, 26, 5)]), (556, 46, [(9, 22, 5), (24, 13, 4), (36, 17, 5)])):
        far = spires(wide, 34, spots, x, FAR[1])
        stand(scene, far, x, int(shelf[x + wide // 2]) + 4)
    scene.alpha_composite(roof)

    return fewer_colours(hazed(scene, (62, 76, 104), 0.12), 60)


# (from column, to column): the piers the near shelf stands on; between them the lake goes on
PIERS = [(-10, 20), (88, 148), (206, 244), (424, 452), (505, 640), (822, 856), (930, 1012)]


def shelf_feet(width, tops):
    """The shelf's underside: vaults between its piers, their crowns 16 to 26 under its top."""
    feet = np.full(width, HEIGHT)
    for (_, left), (right, _) in zip(PIERS, PIERS[1:]):
        for x in range(max(left, 0), min(right, width)):
            across = (x - left + 0.5) / (right - left)
            rise = np.sqrt(max(0, 1 - (2 * across - 1) ** 2)) ** 0.6
            crown_row = tops[x] + 16
            feet[x] = round(crown_row + (HEIGHT - 24 - crown_row) * (1 - rise) ** 1.4)

    return feet


# where the day falls through the road into the lake, nothing of the shelf stands in its way
GAP = (708, 790)


def shore(width=1010):
    """The near rock: a shelf on piers over the lake."""
    level = line(width, [(0, 142), (60, 144), (120, 149), (228, 150), (246, 166), (340, 168), (358, 141),
                         (500, 139), (514, 146), (526, 166), (540, 178), (604, 180), (622, 172), (634, 150), (652, 127), (1010, 124)])
    tops = ragged(level, 41, 1.6, 12)
    feet = ragged(shelf_feet(width, level), 43, 2.4, 9)
    feet = np.where(shelf_feet(width, level) >= HEIGHT, HEIGHT, np.minimum(feet, HEIGHT))
    down = np.arange(HEIGHT)[:, None] - tops[None]
    shade = -np.clip((down - 20) / 60, 0, 1) * 1.1
    gone = (np.arange(width) >= GAP[0]) & (np.arange(width) < GAP[1])
    tops, feet = np.where(gone, HEIGHT + 40, tops), np.where(gone, 0, feet)
    pixels, _ = rock((width, HEIGHT), tops, feet, NEAR, 45, (19, 11), shade)
    pixels = crown(hang(pixels.astype(float), np.where(feet >= HEIGHT, 0, feet), NEAR, 47, 0.7), tops, NEAR, 9)

    return fewer_colours(lifted(picture_of(pixels), (40, 38, 46)), 100)
