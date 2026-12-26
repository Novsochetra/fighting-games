"""The animals of Beng Mealea, cut from paintings: those its three neighbours in this game already have
(Phnom Da, Sambor Prei Kuk, Banteay Srei, Bokor), copied into this mission's own `dress/` and `fx/`. Nothing
here draws: it only copies, trims, turns round, matches colours and sets on one canvas. Sambor Prei Kuk's
`egret-off`, `hornbill` and `dig-moth` and Phnom Da's `snails` are drawn by scripts: never take those.

    /usr/bin/python3 concepts/stages/beng-mealea/scripts/bm_new_life.py
"""
from pathlib import Path

from PIL import Image

BACKDROPS = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops'
HOME = BACKDROPS / 'beng-mealea'
SAMBOR, DA, SREI = 'sambor-prei-kuk', 'phnom-da/dress', 'banteay-srei/dress'
# the rows of a picture that are the shade of water under it, which lies nowhere here
SHADE = {'frog': 2}
FLOCK = {'size': (76, 40), 'birds': [(0, 16, 0), (26, 0, 2), (52, 12, 3)]}
# the far flock's six tones, lightest first, and what they are on the egret that stands near
NEAR_TONES = {
    'fffcee': 'fffed0', 'eee8d4': 'f9efc6', 'ccccc2': 'cadbbe', '96a4a6': '98c3b4', '60747c': '367182', '3c424c': '34161f',
}
STANDING, LEAPS_FROM, FLIES_AT = (42, 38), (10, 16), (10, 6)
# how far under the top of its path a butterfly is on each beat, and which wing beat that is
BOBBING = [(5, 0), (3, 1), (1, 0), (0, 1), (1, 0), (3, 1), (4, 0), (6, 1)]


def picture(folder, name):
    return Image.open(BACKDROPS / folder / f'{name}.png').convert('RGBA')


def row_of(folder, name, numbers):
    return [picture(folder, f'{name}-{i}') for i in numbers]


def without_shade(image, rows):
    return image.crop((0, 0, image.width, image.height - rows))


def on_one_canvas(images):
    """Every frame on a canvas as large as the largest, its middle over its middle and its foot on its foot."""
    wide, high = (max(side) for side in zip(*(image.size for image in images)))
    placed = []
    for image in images:
        canvas = Image.new('RGBA', (wide, high))
        canvas.paste(image, ((wide - image.width) // 2, high - image.height))
        placed.append(canvas)

    return placed


def turned(images):
    return [image.transpose(Image.FLIP_LEFT_RIGHT) for image in images]


def flock(wings):
    """A few of them together, far off, no two on one beat."""
    frames = []
    for beat in range(len(wings)):
        canvas = Image.new('RGBA', FLOCK['size'])
        for x, y, behind in FLOCK['birds']:
            bird = wings[(beat + behind) % len(wings)]
            canvas.alpha_composite(bird, (x, y))

        frames.append(canvas)

    return frames


def toned(image, tones):
    pixels = image.load()
    for x in range(image.width):
        for y in range(image.height):
            *ink, alpha = pixels[x, y]
            if alpha:
                pixels[x, y] = (*bytes.fromhex(tones[bytes(ink).hex()]), alpha)

    return image


def placed(image, size, at):
    canvas = Image.new('RGBA', size)
    canvas.alpha_composite(image, at)

    return canvas


def taking_off(wings):
    """The far flock's bird in the near one's colours: its wings go up on the ground, then beat in the air."""
    near = [toned(wing, NEAR_TONES) for wing in wings]

    return [placed(near[0], STANDING, LEAPS_FROM), *(placed(wing, STANDING, FLIES_AT) for wing in near)]


def fluttering(wings):
    wide, high = (max(side) for side in zip(*(wing.size for wing in wings)))
    drop = max(down for down, _ in BOBBING)

    return [placed(wings[beat], (wide, high + drop), (0, down)) for down, beat in BOBBING]


def frogs():
    sitting = [without_shade(frog, SHADE['frog']) for frog in row_of(DA, 'frog', (0, 1))]

    return on_one_canvas([*sitting, *row_of(DA, 'frog-leap', (0, 1))])


def everyone():
    wings = row_of(f'{SAMBOR}/fx', 'egret-fly', range(4))
    egrets = [*row_of(f'{SAMBOR}/dress', 'egret-wade', range(3)), *taking_off([wing.copy() for wing in wings])]
    moths = on_one_canvas(row_of('bokor/dress', 'moth', (0, 1)))
    kingfishers = [*row_of(DA, 'kingfisher', (0, 1)), picture(DA, 'cut-kingfisher-flick')]

    return {
        'dress/dove': on_one_canvas(row_of(f'{SAMBOR}/dress', 'dove', (0, 1, 5, 2, 3, 4))),
        'dress/egret': egrets,
        'dress/egret-left': turned(egrets[:3]),
        'fx/crossing-egrets': flock(wings),
        'dress/kingfisher': on_one_canvas(kingfishers),
        'dress/dragonfly': row_of(f'{SAMBOR}/dress', 'dragonfly', range(2)),
        'dress/squirrel': row_of(f'{SAMBOR}/dress', 'squirrel', range(3)),
        'dress/buffalo': row_of(DA, 'fields-buffalo', range(10)),
        'dress/frog': frogs(),
        'dress/terrapin': [picture(SREI, 'turtle')],
        'fx/field-flutter-gold': fluttering(row_of(f'{SAMBOR}/dress', 'butterfly', (0, 1))),
        'fx/field-flutter-orange': fluttering(row_of(SREI, 'butterfly', (0, 1))),
        'fx/heap-moth': [moths[beat] for beat in (0, 1, 0, 1)],
    }


def main():
    for name, frames in everyone().items():
        for i, frame in enumerate(frames):
            frame.save(HOME / f'{name}-{i}.png', optimize=True)

        print(name, len(frames), frames[0].size)


if __name__ == '__main__':
    main()
