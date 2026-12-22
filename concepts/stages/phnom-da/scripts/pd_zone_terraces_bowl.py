"""The light in the first great vault: a bowl of burnt clay with oil in it, hung on three cords from a wooden bracket under
the crown, its flame where the halo and the glow on the arch have theirs. It turns a little in the draught."""
import numpy as np
from PIL import Image

from pd_kit_matter import ramp

FRAMES = 8
WIDE, TALL, MIDDLE = 21, 33, 10
WOOD = ramp('#3a2a1c', '#6b4f30', '#96733f', '#b98f55')
CORD = ramp('#4a3521', '#8d6a3c', '#c29a5e')
CLAY = ramp('#43201a', '#6f3625', '#9a5032', '#c37348', '#e39a62')
HEAT = {'r': (206, 92, 30), 'o': (240, 142, 48), 'y': (255, 206, 104), 'w': (255, 246, 212)}
# the rim's row, half its width, and the bowl under it: [half its width, tone on its left, at its middle, on its right]
RIM = 24
BOWL = ((7, 4, 3, 2), (6, 3, 2, 1), (5, 3, 2, 1), (4, 2, 1, 0), (2, 1, 1, 0))
FLAMES = (
    ('..o..', '..y..', '.oyo.', '.yyo.', 'oywyo', '.www.'),
    ('.....', '...o.', '..oy.', '.oyyo', 'oywyo', '.www.'),
    ('..r..', '..o..', '..yo.', '.oyyo', '.ywyo', '.www.'),
    ('.....', '.o...', '.yo..', 'oyyo.', 'oywy.', '.www.'),
)


def bracket(pixels):
    """Let into the crown's brick: a short beam end with a notch the cords lie in."""
    for row, (reach, tone) in enumerate(((5, 3), (5, 2), (4, 1))):
        pixels[row, MIDDLE - reach:MIDDLE + reach + 1] = (*WOOD[tone], 255)
    pixels[1, MIDDLE - 3:MIDDLE + 3:2] = (*WOOD[1], 255)
    pixels[3, MIDDLE - 1:MIDDLE + 2] = (*WOOD[0], 255)


def hung_bowl(frame):
    pixels = np.zeros((TALL, WIDE, 4), np.uint8)
    swing = np.sin(2 * np.pi * frame / FRAMES)
    lean = [int(round(swing * 1.1 * row / RIM)) for row in range(TALL)]
    # the third cord is behind the flame: it stops where the light hides it
    for row in range(4, RIM):
        far = (row - 4) / (RIM - 5) * 6
        for way, tone in ((-1, 2 if row % 3 else 1), (1, 1 if row % 3 else 0)):
            pixels[row, MIDDLE + int(round(way * far)) + lean[row]] = (*CORD[tone], 255)
    middle = MIDDLE + lean[RIM]
    for down, line in enumerate(FLAMES[frame % 4]):
        for across, mark in enumerate(line):
            if mark != '.':
                pixels[RIM - 6 + down, middle - 2 + across] = (*HEAT[mark], 255)
    for down, (half, left, face, right) in enumerate(BOWL):
        for x in range(-half, half + 1):
            tone = left if x < -half * 0.4 else face if x < half * 0.5 else right
            pixels[RIM + down, middle + x] = (*CLAY[tone], 255)
    # the oil's own light on the rim's inside
    pixels[RIM, middle - 4:middle + 5] = (*HEAT['o'], 255)
    pixels[RIM, middle - 2:middle + 3] = (*HEAT['y'], 255)
    bracket(pixels)

    return Image.fromarray(pixels)


def hung_bowls():
    return {f'hung-bowl-{frame}': hung_bowl(frame) for frame in range(FRAMES)}
