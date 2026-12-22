"""The thin water off the Brick Terraces' drains, each fall whole from its lip down past the flood's lowest
line: two to four broken strands with the wall showing between them, close together at the lip and apart at
the foot, which sways a pixel; a strand three across is a veil, half clear at both its edges. Where it lands, a fan of foam with a breath of mist over it."""
import numpy as np
from PIL import Image

from pd_kit_matter import ramp

FRAMES = 6
RUN = 48
WATER = ramp('#5f6d64', '#8d9b8f', '#b6c1b2', '#d3dacb', '#e9ecdd')
MIST = np.array((200, 210, 198))

# how wide each is at its lip and at its foot, how tall, and its strands: [across at the lip, across at the
# foot (-1 to 1), how thick, how much of it is water, how far on it starts]
FALLS = {
    'hoist': dict(wide=(6, 12), tall=42, strands=((-0.9, -1.0, 1, 0.66, 5), (-0.1, -0.1, 2, 0.8, 0), (0.9, 1.0, 1, 0.55, 23))),
    'breach': dict(wide=(6, 9), tall=84, strands=((-0.8, -0.9, 1, 0.5, 15), (-0.1, -0.2, 3, 0.62, 27), (0.9, 0.7, 1, 0.42, 4))),
    'court': dict(wide=(5, 13), tall=48, strands=((-1.0, -1.0, 1, 0.6, 11), (-0.3, -0.35, 2, 0.78, 34), (0.5, 0.35, 1, 0.7, 3), (1.0, 1.0, 1, 0.4, 25))),
    'last': dict(wide=(5, 7), tall=46, strands=((-0.2, -0.3, 3, 0.66, 6), (1.0, 1.0, 1, 0.5, 28))),
}


def tone_at(row, run, share, start, lip):
    """How bright the strand is on a row, or None where it has torn: long threads of their own lengths."""
    place = (row - run + start) % RUN
    torn = 0.5 + 0.5 * np.sin(place / RUN * 2 * np.pi * 2 + start) * 0.8 + 0.2 * np.sin(place / RUN * 2 * np.pi * 5 + 1)
    if row > lip and torn > share + 0.18:
        return None

    return 4 if row < 2 or torn < share * 0.45 else 3 if torn < share * 0.85 else 2


def fall(name, frame):
    spec = FALLS[name]
    (lip, foot), tall = spec['wide'], spec['tall']
    wide = foot + 6
    pixels = np.zeros((tall, wide, 4), np.uint8)
    middle, run = wide / 2, frame * RUN // FRAMES
    for i, (above, below, thick, share, start) in enumerate(spec['strands']):
        for row in range(tall):
            down = (row / tall) ** 0.75
            across = above * lip / 2 * (1 - down) + below * foot / 2 * down
            sway = down * 0.9 * np.sin(2 * np.pi * (frame / FRAMES + i / 3) + row / 11)
            x = int(np.floor(middle + across + sway - thick / 2 + 0.5))
            tone = tone_at(row, run, share, start, 5)
            for step in range(thick):
                if tone is not None and 0 <= x + step < wide:
                    veiled = thick == 3 and step != 1
                    if not veiled:
                        pixels[row, x + step] = (*WATER[max(tone - step, 0)].astype(int), 255 if thick < 3 else 215)
                    elif np.sin((row - run) * 2 * np.pi / 16 + step * 1.7 + start) > -0.35:
                        pixels[row, x + step] = (*WATER[max(tone - 1, 1)].astype(int), 130)
    film(pixels, lip, middle)

    return Image.fromarray(pixels)


def film(pixels, lip, middle):
    """Off its lip it is one sheet for a few rows, bent over and brightest at the bend."""
    left, right = int(round(middle - lip / 2)), int(round(middle + lip / 2))
    for row, (tone, alpha) in enumerate(((3, 255), (4, 255), (2, 210), (1, 170), (1, 120))):
        for x in range(left, right + 1):
            if pixels[row, x, 3] == 0:
                pixels[row, x] = (*WATER[tone].astype(int), alpha)


# the drops thrown up where it lands: [across, how high, which frame it is highest in]
DROPS = ((-9, 3, 0), (-6, 6, 2), (-3, 8, 4), (1, 7, 1), (4, 9, 3), (7, 5, 5), (10, 3, 2))


def splash(frame, wide=30, tall=14):
    """A low fan of foam, ragged and never the same twice, drops over it and a pale breath of mist."""
    pixels = np.zeros((tall, wide, 4), np.uint8)
    middle, random = wide / 2, np.random.default_rng(40 + frame)
    for x in range(wide):
        away = abs(x + 0.5 - middle) / (wide / 2)
        high = 7 * (1 - away) ** 0.8 + random.uniform(-0.8, 0.8)
        for up in range(int(max(high, 0))):
            pixels[tall - 3 - up, x] = (*MIST, 46 if up > high * 0.5 else 78)
        foam = 3.4 * (1 - away * 1.05) ** 0.7 if away < 0.95 else 0
        foam += 0.9 * np.sin(x * 1.3 + frame * 2.1)
        for up in range(int(max(round(foam), 0))):
            pixels[tall - 2 - up, x] = (*WATER[4 if up else 3].astype(int), 255)
        if away < 0.9 and (x + frame * 2) % 7 < 5:
            pixels[tall - 1, x] = (*WATER[2].astype(int), 255)
    for across, high, best in DROPS:
        lift = np.sin(np.pi * ((frame - best) % FRAMES + 1.5) / (FRAMES + 1))
        x, row = int(middle + across * (1.2 - 0.3 * lift)), tall - 3 - int(round(high * lift))
        pixels[row, x] = (*WATER[4].astype(int), 255)

    return Image.fromarray(pixels)


def falls():
    out = {f'fall-{name}-{frame}': fall(name, frame) for name in FALLS for frame in range(FRAMES)}

    return out | {f'fall-splash-{frame}': splash(frame) for frame in range(FRAMES)}
