"""The water that still runs on the old canal: rain gathered on the water gate's kerb, down its face and off the
arch's crown into the flood, and what drips from the net under the last boards. Light from the left."""

from pd_back_water_kit import picture_of
from pd_zone_canal_things import drawn
from pd_zone_canal_wet import SILT

FRAMES = 4
WATER = [(150, 164, 164), (188, 200, 196), (224, 232, 224)]
# rows down the brick, then through the air to the water
FACE, FALL, WIDTH = 12, 61, 23
STRAND = 16


def trickle(frame):
    """A thread that keeps to the bricks, comes off the arch's lip in beads, and breaks on the water in a ring."""
    pixels = drawn(WIDTH, FALL + 6)
    middle = WIDTH // 2
    for row in range(FALL):
        beat = (row - frame * STRAND // FRAMES) % STRAND
        on_brick = row < FACE
        shown = beat < 12 if on_brick else beat < 9 - (row - FACE) // 14
        if not shown:
            continue

        tone = 2 if beat == 0 else 1 if beat < 5 else 0
        x = middle - (row > 4) + (row > FACE // 2)
        pixels[row, x] = (*WATER[tone], 190 if on_brick else 225)
        if beat < 3 and not on_brick:
            pixels[row, x + 1] = (*WATER[0], 170)

    splash(pixels, (middle, FALL), frame)

    return picture_of(pixels)


def splash(pixels, spot, frame):
    x, row = spot
    half = (2, 4, 7, 9)[frame]
    alpha = (240, 220, 160, 90)[frame]
    for column in range(x - half, x + half + 1):
        edge = abs(column - x) / half
        pixels[row + (1 if edge < 0.7 else 0), column] = (*SILT[3], alpha)
        if edge < 0.6 and half > 3:
            pixels[row - 1, column] = (*SILT[3], alpha // 2)
    for across, up in (((-1, 2), (1, 1)), ((-2, 3), (2, 3), (0, 1)), ((-4, 1), (3, 2)), ())[frame]:
        pixels[row - up, x + across] = (*WATER[2], 230)


# the net's lowest knots: column, the row a drop lets go at, how late it does
KNOTS = [(4, 0, 0), (14, 4, 2), (24, 1, 1)]


def net_drip(frame):
    """Drops off the net's foot, each gathering, falling and ringing on the water in turn."""
    pixels = drawn(34, 26)
    for x, top, late in KNOTS:
        beat = (frame + late) % FRAMES
        if beat == 3:
            pixels[23, x - 2:x + 3] = (*SILT[3], 200)
            pixels[22, [x - 3, x + 3]] = (*SILT[3], 150)
            continue

        row = top + (0, 5, 14)[beat]
        pixels[row:row + 1 + beat, x] = (*WATER[2], 220)

    return picture_of(pixels)
