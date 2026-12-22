"""The flood as it is seen from the hill: a sheet of water that goes from pale pewter at the horizon
to silty ochre near the eye, in lying dashes, and what stands in it with its broken reflection."""
import numpy as np

from pd_hill_kit import HEIGHT, picture_of, rgba

RAIN_WATER = [(176, 190, 188), (166, 178, 170), (156, 162, 146), (146, 146, 122), (136, 130, 98),
              (128, 116, 80)]


def water(width, top, ramp, rng, glints=(), height=HEIGHT):
    """Water from row `top` down. `glints` are lighter strokes: (colour, how many, first and last
    row, left and right end)."""
    sheet = np.zeros((height, width, 4))
    levels = len(ramp)
    for y in range(top, height):
        depth = ((y - top) / max(height - 1 - top, 1)) ** 0.75
        x = 0
        while x < width:
            run = rng.randint(3, 8 + (y - top) // 5)
            level = depth * (levels - 0.6) + rng.gauss(0, 0.28)
            sheet[y, x:x + run, :3] = ramp[min(max(int(level), 0), levels - 1)]
            x += run
    sheet[top:, :, 3] = 255

    for colour, count, (first, last), (left, right) in glints:
        for _ in range(count):
            y = rng.randint(first, last)
            x = rng.randint(left, right)
            run = rng.randint(3, 5 + (y - top) // 4)
            sheet[y, x:x + run, :3] = colour

    return picture_of(sheet)


def drowned(scene, piece, x, line, rng, sink=0, depth=None, share=0.5):
    """Stands a piece in the water at row `line`, `sink` of its own rows under, and lays its
    reflection below: upside down, squashed to half, broken into dashes."""
    seen = piece.crop((0, 0, piece.width, piece.height - sink))
    scene.alpha_composite(seen, (x, line - seen.height))
    depth = depth or seen.height // 2
    pixels, shape = rgba(scene), rgba(seen)

    for row in range(min(depth, scene.height - line)):
        source = shape[max(seen.height - 1 - row * 2, 0)]
        shift = rng.choice((-1, 0, 0, 1)) if row else 0
        for left in range(0, seen.width, 1):
            there = 0 <= x + left + shift < scene.width and source[left, 3] > 0
            if there and (row < 1 or (row + left // 7) % 4 != 3):
                spot = pixels[line + row, x + left + shift]
                fade = share * (1 - row / (depth * 1.25))
                spot[:3] += (source[left, :3] * 0.8 - spot[:3]) * fade

    scene.paste(picture_of(pixels))

    return scene
