"""One sheet to look at with all that Krut leaves in the air and on the ground: `sheets/krut-fx.png`,
each strip in its own pixels.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_krut_fx.py

What is on it lies in assets/sprites/fx/ (`src/data/fx-sprites-krut.js`). His feathers are PixelLab's, packed by
pk_pixellab_feather.py and pk_pixellab_plumes.py; his shadows and the wind of his wings are pk_krut_painted_wind.py's, the mark
of a feather of his rain pk_krut_marks.py's and his dust pk_pixellab_dust.py's.
"""

import os

from PIL import Image

from pk_krut import ROOT, SCENE, VIEWS

SPRITES = f'{ROOT}/apps/web/games/steel-and-dust-2/assets/sprites/fx'
WIDTH, ROOM = 3600, 8


def placed(arts):
    """Each picture with its place, side by side as long as they fit, and the height of it all."""
    out, x, y, low = [], ROOM, ROOM, ROOM
    for art in arts:
        if x > ROOM and x + art.width > WIDTH - ROOM:
            x, y = ROOM, low + ROOM
        out.append((art, (x, y)))
        x, low = x + art.width + 2 * ROOM, max(low, y + art.height)

    return out, low + ROOM


def main():
    names = [name for name in sorted(os.listdir(SPRITES)) if name.startswith('krut')]
    arts = [Image.open(f'{SPRITES}/{name}').convert('RGBA') for name in names]
    places, height = placed(arts)
    sheet = Image.new('RGB', (WIDTH, height), SCENE)
    for art, at in places:
        sheet.paste(art, at, art)

    sheet.save(f'{VIEWS}/krut-fx.png', optimize=True)


if __name__ == '__main__':
    main()
