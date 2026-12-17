"""The Yard's middle layer (yard-mid.png): a shrine tower, a colonnade and a long gallery, each whole,
cut from ../chatgpt/chatgpt-yard-shrines.png and chatgpt-yard-gallery.png (ChatGPT's, cleaned by
Pixelize onto their own pixels). The old painting cut its gallery off at a straight wall; here
every building stands apart, so the layer repeats without cutting one. `python3 chatgpt_yard_mid.py`.
"""
import subprocess
from io import BytesIO
from statistics import mean, pstdev

from PIL import Image

from chatgpt_tiles import CLEAR, HERE, OUT, open_picture, without_magenta

# down to the bottom of the view, so a building stands on its own base wherever the road dips
SIZE = (960, 216)
# where the buildings stand on the layer, as the old painting's did
FOOT = 180
# the course of stone its base repeats down in, each a step deeper in shade
COURSE = 8
SHADE = 0.12
# the shrines' picture holds the tower, then the colonnade
SHRINES = [(12, 131), (153, 373)]
GALLERY = (10, 503)
# each building's left edge on the layer, the space between them the trees behind
PLACES = {'tower': 40, 'colonnade': 200, 'gallery': 452}

# the painting it replaces, whose colours the scene was graded round
FIRST = '14d2c0e8'
LAYER = 'apps/web/games/steel-and-dust/assets/backdrops/ta-prohm/yard-mid.png'


def old_painting():
    blob = subprocess.run(['git', 'show', f'{FIRST}:{LAYER}'], capture_output=True, check=True, cwd=HERE).stdout

    return Image.open(BytesIO(blob)).convert('RGBA')


def channels(picture):
    solid = [pixel[:3] for pixel in picture.get_flattened_data() if pixel[3]]

    return [[pixel[channel] for pixel in solid] for channel in range(3)]


def graded_like(picture, model):
    # ChatGPT's stone is paler and warmer than the far stone the scene was painted round, and stood
    # out in front of it: each channel takes the old painting's middle and spread
    ours, theirs = channels(picture), channels(model)
    moves = [(mean(new), mean(old), pstdev(old) / max(pstdev(new), 1)) for new, old in zip(ours, theirs)]

    def moved(pixel):
        colour = [old + (value - new) * scale for value, (new, old, scale) in zip(pixel[:3], moves)]

        return (*[min(255, max(0, round(value))) for value in colour], pixel[3])

    graded = picture.copy()
    graded.putdata([moved(pixel) if pixel[3] else pixel for pixel in picture.get_flattened_data()])

    return graded


def with_base(piece):
    out = Image.new('RGBA', (piece.width, piece.height + SIZE[1] - FOOT), CLEAR)
    out.paste(piece, (0, 0))

    course = piece.crop((0, piece.height - COURSE, piece.width, piece.height))

    for step, top in enumerate(range(piece.height, out.height, COURSE), start=1):
        dark = Image.new('RGBA', course.size, (0, 0, 0, 255))
        shaded = Image.blend(course, dark, min(0.6, SHADE * step))
        shaded.putalpha(course.getchannel('A'))
        out.paste(shaded, (0, top))

    return out


def building(picture, span):
    left, right = span
    piece = picture.crop((left, 0, right, picture.height))

    return piece.crop(piece.getbbox())


def main():
    shrines = open_picture('chatgpt-yard-shrines', without_magenta, scale=1)
    gallery = open_picture('chatgpt-yard-gallery', without_magenta, scale=1)
    buildings = {
        'tower': building(shrines, SHRINES[0]),
        'colonnade': building(shrines, SHRINES[1]),
        'gallery': building(gallery, GALLERY),
    }

    layer = Image.new('RGBA', SIZE, CLEAR)
    for name, piece in buildings.items():
        layer.alpha_composite(with_base(piece), (PLACES[name], FOOT - piece.height))

    graded_like(layer, old_painting()).save(OUT / 'yard-mid.png')
    print('yard-mid', layer.size)


if __name__ == '__main__':
    main()
