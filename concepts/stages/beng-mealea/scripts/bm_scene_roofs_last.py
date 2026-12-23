"""The last gallery of the Gallery Roofs, under the ridge that gives way: the one that is drowned. Its wall
has fallen in under the cracked sill, and through the gap one sees arcade behind arcade, each paler, to a
court with the day in it. The evening comes down through the cracks in thin blades, the very ones he will
fall along, and lies on the still water. World columns 58 to 72; x counts from column 58."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise
from bm_scene_fall_light import LEFT as FALL_LEFT, TOP as FALL_TOP
from bm_scene_fall_stones import block
from bm_scene_roofs_courses import COLD, DAYS, EVENINGS
from bm_scene_roofs_flood import FLOOD, flooded
from bm_scene_roofs_leaves import lit_window
from bm_scene_roofs_under import UNDER, inner_wall, pillar

WIDE, TOP = 232, 138
DEEP = UNDER + 6 - TOP
# from here to there the wall has fallen in: [left, right], and the middle of what one sees through it
GAP, FAR = (50, 192), 128
# the line the wall broke on at both ends of the gap, course by course from its head: how far each stone
# reaches into the gap
LEFT_TEETH, RIGHT_TEETH = (26, 19, 22, 12, 15, 7, 9, 3), (30, 22, 25, 13, 17, 8, 4, 6)
COURSE = 7
# the water lies on the row WATER; the blades leave the cracks at these x on the row CRACK
WATER, CRACK, LEAN = 188, 168, 0.42
BLADES = ((107, 3.2, 1.0), (132, 2.2, 0.85), (153, 1.6, 0.7))
# past this column the forest shows again
END = 214


def rows_and_columns():
    y, x = np.mgrid[TOP:TOP + DEEP, 0:WIDE]

    return x, y


# [how far one pillar is from the next, how thick, where the first stands, the row under its lintel, the row
# it stands on, how much darker than the room behind it], the farther row first
ROWS = ((15, 4, 8, 171, 188, 1.5), (32, 9, 16, 166, 192, 2.3))


def day_in(x):
    """The day of the far court, less and less of it to both sides, the same between two pillars."""
    pitch, thick, start = ROWS[0][:3]
    middle = ((x - start - thick) // pitch + 0.5) * pitch + start + thick

    return np.clip(1.06 - np.abs(middle - FAR) / 74, 0, 1)


def arcades():
    """The rooms behind the gap: how light each place is. A row of pillars stands thinner and paler than
    the one before it, each on its own floor, under its own lintel."""
    x, y = rows_and_columns()
    glow = day_in(x)
    crown = 181 - glow * 3 + noise((WIDE, 1), (5, 1), 6)[0] * 3.5
    tone = 1.8 + glow * 4.4 - (y < 174) * 0.8 - (y > crown) * 1.1 - (y > crown + 5) * 0.8
    for row in ROWS:
        tone = colonnade(tone, 1.0 + glow * 4.2, x, y, row)

    return tone


def colonnade(tone, room, x, y, row):
    pitch, thick, start, head, foot, darker = row
    place, level = (x - start) % pitch, room - darker
    post = (place < thick) & (y >= head) & (y < foot)
    shaded = level + (place == 0) * 1.6 - (place >= thick - 2) * 0.7 - ((y - head) % 9 == 8) * 0.4
    wider = (place >= pitch - 1) | (place <= thick)
    cap = wider & (((y >= head) & (y < head + 3)) | ((y >= foot - 3) & (y < foot)))
    lintel = level + ((y - head) % 5 == 0) * 0.6 - ((y - head) % 5 == 4) * 0.7
    tone = np.where(post, shaded, tone)
    tone = np.where(cap, level + 0.9 - (y == head + 2) * 1.4 + (place == pitch - 1) * 0.6, tone)
    tone = np.where(y < head, lintel, tone)

    return np.where(y >= foot, level + 0.4 + (y == foot) * 1.4, tone)


def gap(x, y):
    """Where the wall is gone, stone by stone."""
    course = np.clip((y - TOP - 6) // COURSE, 0, len(LEFT_TEETH) - 1)

    return (x >= GAP[0] + np.array(LEFT_TEETH)[course]) & (x < GAP[1] - np.array(RIGHT_TEETH)[course])


def blades(x, y):
    """How much of the evening is on each place, 0 to 3."""
    found = np.zeros(x.shape)
    for start, half, full in BLADES:
        away = np.abs(x - start - (y - CRACK) * LEAN) / (half * (1 + (y - CRACK) / 90))
        found = np.maximum(found, np.clip(1.5 - away, 0, 1) * full)

    return np.floor(found * 3.6).clip(0, 3).astype(int) * (y >= CRACK - 26) * (y < WATER)


def wall(rgb, open_here, x, y):
    """What stands of the gallery's wall on both sides, darker to its head, and along the line it broke on
    its stones one by one, each with its own lit top."""
    painted = inner_wall(WIDE, TOP, 60, 0.02)
    step = np.abs(painted[..., None, :].astype(int) - COLD[None, None]).sum(-1).argmin(-1)
    level = np.clip(step - (y < TOP + 18) - (y < TOP + 11), 0, 5)
    rgb[~open_here] = COLD[level][~open_here]
    random = np.random.default_rng(7)
    for course, (left, right) in enumerate(zip(LEFT_TEETH, RIGHT_TEETH)):
        top = TOP + 6 + course * COURSE
        for end, inward in ((GAP[0] + left, -1), (GAP[1] - right, 1)):
            wide = int(random.integers(13, 20))
            first = end - wide if inward < 0 else end
            spot = (FALL_LEFT + first, FALL_TOP + top - TOP, FALL_LEFT + first + wide, FALL_TOP + top - TOP + COURSE + 1)
            block(rgb, spot, COLD, 2.6 + (course > 3) * 0.5, int(random.integers(1 << 20)))


def bay(whole=True):
    """All of it. `whole` false: as it is once the ridge has gone, its water with it, and without the blades,
    as the fall has its own light."""
    x, y = rows_and_columns()
    step = np.clip(arcades().round(), 0, 7).astype(int)
    ray = blades(x, y) if whole else np.zeros(x.shape, int)
    pale = np.where((step > 3)[..., None], DAYS[1][step], COLD[step])
    rgb = np.where((ray > 0)[..., None], EVENINGS[ray, np.clip(step, 1, 6)], pale)
    wall(rgb, gap(x, y), x, y)
    strewn(rgb)
    solid = x < END
    lit_window(rgb, solid)
    if whole:
        flooded(rgb, np.where((x < END) & ~solid, 4, blades(x, y)), WATER - TOP, gap(x, y))

    picture = Image.fromarray(np.dstack([rgb, solid * 255]).round().astype(np.uint8))
    picture.alpha_composite(standing_pillar(), (END - 22, 0))

    return picture


def standing_pillar():
    """The one that still holds this end of the ridge, its foot in the water."""
    pixels = np.asarray(pillar(UNDER - TOP + 2, 6)).copy()
    wet = np.arange(pixels.shape[0]) + TOP
    pixels[wet >= WATER, :, :3] = pixels[wet >= WATER, :, :3] * 0.55 + FLOOD[1] * 0.45
    pixels[wet == WATER, 1:-1] = (*FLOOD[7], 255)

    return onto_cold(Image.fromarray(pixels[:DEEP]))


def onto_cold(picture):
    pixels = np.asarray(picture).copy()
    deep = np.arange(pixels.shape[0]) + TOP > WATER
    step = np.abs(pixels[..., None, :3].astype(int) - FLOOD[None, None]).sum(-1).argmin(-1)
    pixels[deep, :, :3] = FLOOD[step][deep]

    return Image.fromarray(pixels)


def strewn(rgb):
    """What came down with the wall: a length of pillar, and two stones, their feet in the water."""
    for number, (left, top, right, foot, base) in enumerate(((66, 180, 80, 199, 3.4), (77, 184, 98, 199, 3.0), (163, 182, 178, 199, 3.2))):
        spot = (FALL_LEFT + left, FALL_TOP + top - TOP, FALL_LEFT + right, FALL_TOP + foot - TOP)
        block(rgb, spot, COLD, base, 90 + number)
