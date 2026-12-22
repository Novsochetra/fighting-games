"""What the wall under the hoist's deck shows: the ride lays its own shaft wall there, over the terrace's, so
this picture goes over that one: the first vault he sees, low and nearly drowned, with the far water and an
older pier painted inside it, and a spout with its stain."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_kit_matter import noise, ramp
from pd_kit_terrace import MOSS
from pd_zone_terraces_vaults import UNDER_HOIST, landing
from pd_zone_terraces_wall import GROUND

LEFT, TOP, WIDE, TALL = 0, 162, 144, 54
# the spout, left of the deck and of the rope that hangs off its end as it lands
SPOUT = 14
WATER = ramp('#8f9d92', '#a5b0a0', '#b6bea9', '#c6cab1', '#d6d5bb')
FLOOD = np.array((163, 183, 173), float)
PIER = ramp('#6d5a50', '#84695c', '#987a69', '#ab8c78', '#bd9f8a')


def beyond(rows, columns):
    """Through the vault: the flood's silver, lying in long level lengths, and the pier of the arcade behind."""
    random = np.random.default_rng(9)
    tones = np.full(rows.shape, 2.4) - np.clip((178 - rows) / 6, 0, 1.6)
    for row in range(int(rows.min()), int(rows.max()) + 1):
        for _ in range(3):
            left, long = random.integers(50, 118), random.integers(8, 26)
            tones[(rows == row) & (columns >= left) & (columns < left + long)] += random.choice((-0.8, 0.9))
    out = WATER[np.clip(np.round(tones), 0, 4).astype(int)].astype(float)
    round_top = ((columns + 0.5 - 81) / 15) ** 2 + (np.maximum(189 - rows, 0) / 13) ** 2 < 1
    pier = ~round_top
    joint = (rows % 5 == 0) | ((columns + (rows // 5) % 2 * 4) % 8 == 3)
    # three flat tones, as the back piers of the other vaults have: its edge, its face, and the brick's own shade
    lit = np.where(columns < 97, 3, np.where(columns < 102, 2, 1)) - joint * 1.0 - (rows < 178)
    out[pier] = PIER[np.clip(np.round(lit), 0, 4).astype(int)][pier]
    turned = pier & np.roll(round_top, 1, 1)
    out[turned] = PIER[4]
    low = rows >= 189
    out[low] += (FLOOD - out[low]) * np.where(pier[low], 0.25, 0.85)[:, None]

    return out


def hoist_wall():
    rows, columns = np.mgrid[TOP:TOP + TALL, LEFT:LEFT + WIDE]
    middle, wide, spring, crown = UNDER_HOIST
    across, up = columns + 0.5 - middle, GROUND - rows - 0.5 - spring

    def inside(by):
        return ((across / (wide / 2 + by)) ** 2 + (np.maximum(up, 0) / (crown - spring + by)) ** 2 < 1) & (np.abs(across) < wide / 2 + by)

    ring = inside(6)
    wall = landing()
    spot = rows - wall.top, columns - wall.left
    pixels = np.zeros((TALL, WIDE, 4))
    pixels[ring, :3], pixels[ring, 3] = wall.rgb[spot][ring], 255
    hole = ring & ~wall.solid[spot]
    pixels[hole, :3] = beyond(rows, columns)[hole]
    shade = hole & (np.roll(~hole, 1, 0) | np.roll(~hole, 2, 0))
    pixels[shade, :3] *= 0.8
    damp(pixels, rows, columns, ring)
    spout(pixels, wall, rows, columns)

    return Image.fromarray(pixels.round().clip(0, 255).astype(np.uint8))


def damp(pixels, rows, columns, ring):
    """Rain and spray on the bricks the ride's wall has: under the spout, down both sides of the vault, and
    green along the line the flood stands to."""
    field = noise((160, 64), (6, 5), 31)[rows - TOP, columns - LEFT]
    wet = np.zeros(rows.shape)
    for middle, half, top in ((SPOUT, 8, 172), (122, 5, 168), (62, 4, 176), (138, 4, 172)):
        near = np.clip(1.3 - np.abs(columns - middle) / half + field * 0.3, 0, 1)
        wet = np.maximum(wet, near * np.clip((rows - top) / 6, 0, 1))
    wet = np.maximum(wet, np.clip((rows - 191 + field * 3) / 5, 0, 1))
    free = ~ring
    pixels[free, :3] = (34, 20, 20)
    pixels[free, 3] = (np.floor(wet * 4) / 4 * 96)[free]
    green = free & (rows > 188) & (rows < 199) & (field + (rows - 194) / 9 > 0.55)
    pixels[green, :3], pixels[green, 3] = MOSS[np.where(field > 0.75, 3, 2)][green], 225


def spout(pixels, wall, rows, columns):
    """The drain's mouth out of the landing's own wall, its sill and lintel with it."""
    box = (columns >= SPOUT - 6) & (columns < SPOUT + 7) & (rows >= 165) & (rows < 174)
    spot = rows - wall.top, columns - wall.left
    pixels[box, :3], pixels[box, 3] = wall.rgb[spot][box], 255


# the hoist's head frame is wider than the room left of the wheel: this much of its beam is taken out there,
# between the brace and the wheel, so that the whole of it stands inside the first screen
SHORTER, BRACED = 11, 47


def hoist_head():
    whole = np.asarray(Image.open(home('ride/hoist-head.png')).convert('RGBA'))
    out = whole.copy()
    out[:, :SHORTER] = 0
    out[:, SHORTER:SHORTER + BRACED] = whole[:, :BRACED]

    return Image.fromarray(out)
