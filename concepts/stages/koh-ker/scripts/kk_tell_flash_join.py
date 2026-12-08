"""The hiding tell redrawn so it reads as the Lurker's leaf
cape (taller, dark outline, dry-leaf colours), a soft cloud flash shaped like a cloud, and the
two forest giants with their boughs that stand before the fighters where the Jungle Road's roof
of leaves ends, so the scene behind can change unseen.
Writes `out/dress/tell-tuft-*.png`, `out/sheets/fx-cloud-flash.png`, `out/sheets/road-join.png`.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import frames, outlined, resized, sheet_pieces, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_dress import OUT  # noqa: E402
from kk_ramps import RAMPS, in_ramps, rgb  # noqa: E402
from kk_paths import SHEETS  # noqa: E402

pv_cut.keyed = kk_key.keyed
OUTLINE = (*rgb(RAMPS['teal'][0]), 255)
CAPE = [rgb(colour) for colour in ('#5e3626', '#8a6a30', '#b89040', '#d8b860', '#f0dc98')]
TUFTS = {'rest': (960, 70, 1240, 345), 'twitch': (55, 420, 310, 695), 'shake': (360, 390, 620, 695)}


def caped(image):
    # the tuft in the cape's dry-leaf colours by its own light and shade
    values = np.asarray(image).copy()
    solid = values[..., 3] > 0
    grey = values[solid][:, :3].astype(float) @ np.array([0.3, 0.59, 0.11])
    steps = np.linspace(grey.min(), grey.max(), len(CAPE))
    index = np.abs(grey[:, None] - steps[None, :]).argmin(axis=1)
    values[solid, :3] = np.array(CAPE)[index]

    return Image.fromarray(values, 'RGBA')


def tufts():
    cut = [trimmed(resized(trimmed(kk_key.keyed('kk-fx-ambush', box)), 0.055)) for box in TUFTS.values()]
    cells = [outlined(caped(piece), OUTLINE) for piece in cut]
    width, height = max(cell.width for cell in cells) + 2, max(cell.height for cell in cells)
    strip = frames(cells, width, height)

    return {f'tell-tuft-{i}': strip.crop((i * width, 0, (i + 1) * width, height)) for i in range(3)}


def cloud_flash(width=200, height=84):
    # sheet lightning inside a cloud: the painted flash, blown soft, brightest in its middle and
    # gone before its edges, on black for an additive draw
    painting = kk_key.painting('kk-fx-lightning-b').crop((1010, 20, 1368, 250))
    flash = painting.resize((width, height), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(7))
    values = np.asarray(flash).astype(float)
    ys, xs = np.mgrid[0:height, 0:width]
    fall = np.clip(1 - ((xs - width / 2) / (width / 2)) ** 2 - ((ys - height / 2) / (height / 2)) ** 2, 0, 1) ** 0.8
    values *= fall[..., None] * 1.3

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGB')


def near(image, dark=0.42):
    # a thing nearer than the fighters: dark, with a rim of the morning's gold on its left edges
    values = np.asarray(image).copy()
    solid = values[..., 3] > 0
    values[..., :3] = (values[..., :3] * dark + np.array(rgb(RAMPS['teal'][0])) * 0.12).astype(np.uint8)
    thick = ndimage.binary_erosion(solid, iterations=2)
    left_open = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1] & np.pad(thick, ((0, 0), (0, 2)))[:, 2:]
    values[left_open, :3] = rgb(RAMPS['straw'][2])

    return Image.fromarray(values, 'RGBA')


def crown(boughs):
    # the boughs as one crown overhead: their two ends fall away in leaf-sized bites, no straight side
    values = np.asarray(boughs).copy()
    height, width = values.shape[:2]
    rng = np.random.default_rng(8)
    for x in range(width):
        edge = min(x, width - 1 - x)
        reach = height * min(1.0, (edge / 46) ** 0.6) - int(rng.integers(0, 7)) * (edge < 46)
        values[max(0, int(reach)):, x] = 0 if edge < 46 else values[max(0, int(reach)):, x]

    return Image.fromarray(values, 'RGBA')


def road_join(width=208, height=216):
    # two forest giants and the last boughs of the roof of leaves, as one near piece
    giant = max(sheet_pieces('kk-road-mid', (0, 0, 236, 672), 6), key=lambda item: item[1].height)[1]
    giant = in_ramps(trimmed(resized(giant, 250 / giant.height)), 0.5, 24)
    boughs = in_ramps(trimmed(resized(kk_key.keyed('kk-road-canopy', (0, 0, 800, 672)), 0.26)), 0.6, 24)
    out = Image.new('RGBA', (width, height))
    out.alpha_composite(giant, (20, height - giant.height))
    twin = giant.transpose(Image.Transpose.FLIP_LEFT_RIGHT).resize((round(giant.width * 0.86), round(giant.height * 0.86)), Image.Resampling.NEAREST)
    out.alpha_composite(twin, (width - twin.width - 18, height - twin.height))
    out.alpha_composite(crown(boughs.crop((0, 0, width, min(boughs.height, 96)))), (0, 0))

    return near(out)


def main():
    made = tufts()
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')
    flash, join = cloud_flash(), road_join()
    flash.save(SHEETS / 'fx-cloud-flash.png')
    join.save(SHEETS / 'road-join.png')
    sheet = Image.new('RGBA', (760, 460), (200, 214, 190, 255))
    for i, piece in enumerate(made.values()):
        sheet.alpha_composite(piece.resize((piece.width * 5, piece.height * 5), Image.Resampling.NEAREST), (10 + i * 100, 10))
    sheet.paste(flash.resize((400, 168)), (340, 10))
    sheet.alpha_composite(join.resize((join.width * 2, join.height * 2), Image.Resampling.NEAREST), (10, 20))
    sheet.save(HERE.parent / 'review/tell-flash-join.png')
    print({**{name: piece.size for name, piece in made.items()}, 'fx-cloud-flash': flash.size, 'road-join': join.size})


if __name__ == '__main__':
    main()
