"""What the raiders pitched (`dress/<name>.png`, `sink: 3`): two tents of old sail, a plank shelter on
bamboo legs, a rope strung with cloths, a fence of stakes; and the fig's roots gripping a rim.

    python3 sp_dress_camp.py [--look]
"""
import numpy as np
from PIL import Image, ImageDraw

from sp_dress_kit import biggest, clean, cut, dice, folded, grounded, main, sized, toned, trimmed

CANVAS = [(206, 190, 150), (174, 156, 120), (136, 124, 102), (96, 96, 90), (62, 72, 76)]
POLE = [(170, 126, 76), (116, 82, 54), (70, 56, 48)]
INSIDE = (34, 40, 46)


def tent_sheet(name, width, height):
    """a ridge tent from its side: a sheet in folds from its sagging ridge to its pegs, its open end dark"""
    rng = dice(name)
    values = np.zeros((height, width, 4), np.uint8)
    folds = [width * share for share in sorted(rng.uniform(0.24, 0.92, 4))]
    first, last = ridge_ends(width)

    for x in range(width):
        along = np.clip((x - first) / (last - first), 0, 1)
        ridge = 4 + round(3 * (1 - (2 * along - 1) ** 2))
        for y in range(ridge, height):
            down = (y - 4) / (height - 4)
            left, right = first - round(width * 0.17 * down ** 1.2), last + round(width * 0.14 * down ** 1.2)
            if not left <= x < right or y > height - 1 - round(1.5 * abs(np.sin(x / 5))):
                continue

            across = (x - left) / (right - left)
            near = min(abs(x + down * 5 - fold) for fold in folds)
            lit_rim = y - ridge < 2 and across < 0.8
            colour = INSIDE if across < 0.17 * down else CANVAS[sheet_tone(across, down, near, lit_rim)]
            values[y, x] = (*colour, 255)

    return Image.fromarray(values, 'RGBA')


def ridge_ends(width):
    return round(width * 0.2), round(width * 0.84)


def sheet_tone(across, down, near, lit_rim):
    if lit_rim:
        return 0

    tone = 1 if across < 0.55 else 2
    tone += 1 if near < 1.1 and down > 0.15 else -1 if near < 2.6 and down > 0.3 else 0
    tone += 1 if down > 0.88 else 0

    return int(np.clip(tone, 0, 4))


def sew_patch(draw, width, height):
    left, top = round(width * 0.4), round(height * 0.52)
    draw.rectangle((left, top, left + 6, top + 5), fill=(*CANVAS[2], 255))

    stitches = [(left + step, y) for y in (top - 1, top + 6) for step in (0, 2, 4, 6)]
    draw.point(stitches, fill=(*CANVAS[3], 255))


def tie_ropes(draw, width, height):
    first, last = ridge_ends(width)
    draw.line((last, 5, width - 1, height - 1), fill=(*POLE[1], 255))

    for share in (0.36, 0.68):
        x = first + round((last - first) * share)
        seam = [(x + round((y - 9) * (share - 0.5) * 0.3), y) for y in range(9, height - 3, 2)]
        draw.point(seam, fill=(*CANVAS[2 if share < 0.5 else 3], 255))


def stand_poles(draw, width):
    first, last = ridge_ends(width)
    for x in (first, last - 1):
        draw.line((x, 0, x, 6), fill=(*POLE[0], 255))
        draw.line((x + 1, 0, x + 1, 6), fill=(*POLE[2], 255))


def tent(name, width, height):
    out = tent_sheet(name, width, height)
    draw = ImageDraw.Draw(out)

    sew_patch(draw, width, height)
    tie_ropes(draw, width, height)
    stand_poles(draw, width)

    return folded(clean(out))


def shelter(width=92):
    # the painted bamboo platform with the middle of its span taken out, a roof here and not a floor
    values = np.asarray(cut('sp-platforms', (54, 49, 643, 362), whole=True))
    half = width // 2
    out = Image.fromarray(np.concatenate([values[:, :half], values[:, -half:]], axis=1), 'RGBA')

    return folded(clean(sized(toned(out, 0.68, 0.92, (190, 160, 110), 0.15), scale=0.76)))


def washing(width=62, height=34):
    # a rope between two poles with sacking and a red krama hung to dry
    values = Image.new('RGBA', (width, height))
    draw = ImageDraw.Draw(values)
    for x in (2, width - 4):
        draw.rectangle((x, 0, x + 1, height - 1), fill=(*POLE[1], 255))
        draw.line((x, 0, x, height - 1), fill=(*POLE[0], 255))

    for x in range(4, width - 4):
        across = (x - 4) / (width - 8)
        values.putpixel((x, 3 + round(5 * (1 - (2 * across - 1) ** 2))), (*POLE[2], 255))

    for left, wide, tall, tones in ((9, 13, 17, CANVAS), (25, 11, 13, [(196, 72, 52), (158, 50, 42), (112, 40, 40), (84, 36, 40), (60, 40, 44)]), (39, 14, 19, CANVAS[1:] + [CANVAS[-1]])):
        for x in range(wide):
            across = (left + x - 4) / (width - 8)
            top = 3 + round(5 * (1 - (2 * across - 1) ** 2))
            for y in range(tall - (x % 5 == 3)):
                tone = 0 if x % 5 == 1 else 2 if x % 5 == 3 else 1
                check = tones[0] == (196, 72, 52) and (x // 2 + y // 2) % 2
                values.putpixel((left + x, top + y), (*tones[min(4, tone + (1 if check else 0) + (1 if y > tall - 3 else 0))], 255))

    return folded(values)


def stakes(name, count):
    # sharpened poles lashed in a row, no two the same height
    rng = dice(name)
    out = Image.new('RGBA', (count * 6 + 2, 34))
    draw = ImageDraw.Draw(out)
    for i in range(count):
        x, top = 1 + i * 6, int(rng.integers(0, 9))
        draw.rectangle((x, top + 3, x + 4, 33), fill=(118, 98, 78, 255))
        draw.line((x, top + 3, x, 33), fill=(164, 140, 106, 255))
        draw.line((x + 4, top + 4, x + 4, 33), fill=(66, 64, 64, 255))
        draw.point([(x + 2, top), (x + 1, top + 1), (x + 2, top + 1), (x + 3, top + 2), (x + 1, top + 2), (x + 2, top + 2)], fill=(206, 190, 150, 255))
        draw.point([(x + 2, int(rng.integers(14, 30))), (x + 1, int(rng.integers(12, 30)))], fill=(84, 72, 64, 255))

    for y in (13, 26):
        draw.rectangle((0, y, out.width - 1, y + 2), fill=(150, 122, 78, 255))
        draw.line((0, y + 2, out.width - 1, y + 2), fill=(96, 78, 58, 255))

    return folded(out)


def grip(box, above=8):
    # the fig's roots let down over a rim: only what is greyer than brick is root, and what stands over
    # the rim but for its lowest rows is the trunk's
    image = cut('sp-tile-fig-fringe', box, whole=True, leaves=False, rim=False)
    values = np.asarray(image).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    values[~((values[..., 3] > 0) & (green >= red * 0.92) & (red + green + blue > 190))] = 0
    if not above:
        # an air root's shade behind the stump
        values[:round(values.shape[0] * 0.24), round(values.shape[1] * 0.62):] = 0

    out = trimmed(biggest(Image.fromarray(values, 'RGBA'), 1 if above else 0))

    out = trimmed(out.crop((0, above, out.width, out.height)))

    return folded(clean(toned(out, 0.5, 1.0, (190, 176, 146), 0.15)))


def build():
    stood = {
        'rd-tent': tent('rd-tent', 72, 40),
        'rd-tent-small': tent('rd-tent-small', 52, 32),
        'rd-shelter': shelter(),
        'rd-washing': washing(),
        'rd-stakes': stakes('rd-stakes', 7),
        'rd-stakes-short': stakes('rd-stakes-short', 4),
    }
    out = {name: grounded(image, 'fo', name) for name, image in stood.items()}
    out['fi-grip-a'] = grip((0, 128, 320, 345))
    out['fi-grip-b'] = grip((690, 128, 1010, 345))
    out['fi-grip-stump'] = grip((980, 60, 1190, 345), 0)

    return out


if __name__ == '__main__':
    main(build, 'camp')
