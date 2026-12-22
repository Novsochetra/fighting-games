"""The Dig's timber props, each with the block of old footing it holds up: standing, its post knocked flat,
the block as it falls and stays, and the loose lump that drops out of the low footing.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_dig_props.py
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_layers_east import toned

SHEET = 'sp-dig-props'
DRESS = 'backdrops/sambor-prei-kuk/dress'
# how high the game holds a block up, and how tall a step it leaves (22-sambor-prei-kuk-dig.js)
POST, STEP = 40, 32


def cut(box):
    piece = art.keyed(SHEET, box)

    return piece.crop(piece.getbbox())


def without_rows(image, start, end):
    values = np.asarray(image)

    return Image.fromarray(np.concatenate([values[:start], values[end:]]), 'RGBA')


def main():
    whole = cut((67, 39, 340, 717))
    block_rows = round((262 - 39) / (717 - 39) * whole.height)
    block, post = whole.crop((0, 0, whole.width, block_rows)), whole.crop((0, block_rows, whole.width, whole.height))
    # a row out of one course here and there, never a course cut thin
    spare = block.height - STEP
    for i in range(spare):
        at = 9 + i * (block.height - 12) // max(1, spare)
        block = without_rows(block, at, at + 1)

    middle = post.height // 2
    post = without_rows(post, middle - (post.height - POST) // 2, middle - (post.height - POST) // 2 + post.height - POST)

    standing = Image.new('RGBA', (whole.width, STEP + POST))
    standing.alpha_composite(post, (0, STEP))
    standing.alpha_composite(block, (0, 0))
    fallen = cut((767, 504, 1280, 729))
    lump = max(art.pieces(cut((547, 85, 871, 371))), key=lambda found: found[1].width * found[1].height)[1]
    loose = art.shrunk(lump, width=28)

    pieces = {'dig-prop': standing, 'dig-prop-stone': block, 'dig-prop-fallen': fallen, 'dig-loose': loose}
    calm = {name: toned(piece, 0.7, 0.62) for name, piece in pieces.items()}
    palette = art.palette_of(list(calm.values()), 24)
    for name, piece in calm.items():
        done = art.onto(piece, palette)
        art.save(done, f'{DRESS}/{name}.png')
        print(name, done.size)


if __name__ == '__main__':
    main()
