"""The storm's painted light for Koh Ker: bolts, the tip's orb, the small arcs, the cloud flash, the
crawl down the crane's chain and the rain's splashes, cut from the fx sheets on black. Black turns
clear and each pixel's brightness its opacity, so the game can add a piece onto the picture
(`lighter`) or lay it on as it is (a bolt, which must read against pale cloud too)."""

import shutil
from pathlib import Path

import numpy as np
from PIL import Image

SHEETS = Path.home() / 'ComfyUI-Shared/output/koh-ker'
OUT = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker/fx'

# name: (sheet, rough box on the sheet, size in game pixels as (width or None, height or None),
# turned a quarter for the chain)
PIECES = {
    'fx-bolt-a': ('kk-fx-lightning', (40, 30, 310, 730), (None, 48), False),
    'fx-bolt-b': ('kk-fx-lightning', (360, 30, 560, 730), (None, 48), False),
    'fx-arc-a': ('kk-fx-lightning', (840, 575, 945, 725), (None, 12), False),
    'fx-arc-b': ('kk-fx-lightning', (995, 575, 1105, 725), (None, 12), False),
    'fx-crawl': ('kk-fx-boss-light', (400, 225, 930, 335), (None, 80), True),
    'fx-splash-a': ('kk-fx-rain', (70, 650, 210, 745), (12, None), False),
    'fx-splash-b': ('kk-fx-rain', (300, 655, 420, 745), (10, None), False),
    'fx-ring-a': ('kk-fx-rain', (515, 700, 645, 740), (12, None), False),
    'fx-ring-b': ('kk-fx-rain', (755, 705, 835, 740), (8, None), False),
}


def tight(image):
    values = np.asarray(image.convert('L'))
    rows = np.where(values.max(axis=1) > 24)[0]
    cols = np.where(values.max(axis=0) > 24)[0]

    return image.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))


def sized(image, size):
    width, height = size
    if width is None:
        width = max(1, round(image.width * height / image.height))
    if height is None:
        height = max(1, round(image.height * width / image.width))

    return image.resize((width, height), Image.Resampling.BOX)


def cleared(image):
    values = np.asarray(image).astype(float)
    brightness = values.max(axis=2)
    alpha = np.clip((brightness - 20) * 1.6, 0, 255)
    colour = values * (255 / np.maximum(brightness, 1))[..., None]
    out = np.dstack([np.clip(colour, 0, 255), alpha])

    return Image.fromarray(out.astype(np.uint8), 'RGBA')


# a bolt is drawn with its middle on the mast, so its lowest point is moved to the middle
def tip_centred(image):
    values = np.asarray(image.convert('L'))
    lowest = np.where(values.max(axis=1) > 60)[0][-1]
    tip = int(np.argmax(values[lowest]))
    half = max(tip, image.width - 1 - tip)
    out = Image.new('RGB', (half * 2 + 1, image.height))
    out.paste(image, (half - tip, 0))

    return out


# the orb on a mast's tip: a white core 6 pixels across, then two ice-blue rings fading out, 18
# pixels across in all
def orb(size=18):
    centre = (size - 1) / 2
    ys, xs = np.mgrid[0:size, 0:size]
    distance = np.hypot(xs - centre, ys - centre)
    rings = [(3, (255, 255, 255), 255), (6, (207, 232, 255), 170), (9, (156, 196, 232), 70)]
    out = np.zeros((size, size, 4))
    for radius, colour, alpha in reversed(rings):
        inside = distance < radius
        out[inside] = [*colour, alpha]

    return Image.fromarray(out.astype(np.uint8), 'RGBA')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    orb().save(OUT / 'fx-orb.png')
    # the cloud's sheet lightning is the designer's own soft cut, not the sheet's blocky one
    shutil.copy(Path(__file__).resolve().parents[1] / 'out/sheets/fx-cloud-flash.png', OUT / 'fx-cloud.png')
    for name, (sheet, box, size, turned) in PIECES.items():
        piece = tight(Image.open(SHEETS / f'{sheet}_00001_.png').convert('RGB').crop(box))
        if turned:
            piece = piece.transpose(Image.Transpose.ROTATE_90)
        piece = sized(piece, size)
        if name.startswith('fx-bolt'):
            piece = tip_centred(piece)
        cleared(piece).save(OUT / f'{name}.png')
        print(name, piece.size, '->', Image.open(OUT / f'{name}.png').size)


if __name__ == '__main__':
    main()
