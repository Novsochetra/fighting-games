"""The things a fighter stands on in Koh Ker that are not the tile kit (build spec 1.1, 2.2, 4.1,
6.1, 7.1): the fallen giant's trunk, the lintel across two stumps, the bamboo scaffolds, the blocks
hung on a rope and on chains, and the bamboo bridge. Each is written at game size to
`out/decks/<name>.png`, as wide as its platform unless its table row says otherwise, and its walk
row (the row a fighter's feet stand on) is printed and written to `out/decks/walk.json`.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))
from pv_cut import despeckled, resized, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_dress import REVIEW, contact  # noqa: E402
from kk_ramps import in_ramps  # noqa: E402

OUT = HERE.parent / 'out/decks'
DRESS = HERE.parent / 'out/dress'
# the trunk alone, out of a painting with plants and dark corners round it (painting pixels)
TRUNK = [(440, 232), (500, 243), (1250, 243), (1300, 195), (1385, 185), (1385, 300), (1340, 330), (1330, 420),
         (1300, 470), (1140, 470), (1140, 560), (1100, 560), (1000, 470), (700, 480), (690, 590), (640, 590),
         (600, 480), (500, 470), (440, 445)]
CHAIN_ROWS = 120


def masked(image, polygon):
    mask = Image.new('L', image.size, 0)
    ImageDraw.Draw(mask).polygon(polygon, fill=255)
    values = np.asarray(image).copy()
    values[np.asarray(mask) == 0] = 0

    return Image.fromarray(values, 'RGBA')


def wide(image, width):
    return trimmed(resized(image, width / image.width))


def stacked(parts):
    # pieces of one picture set one under the other, left edges together
    out = Image.new('RGBA', (max(part.width for part in parts), sum(part.height for part in parts)))
    y = 0
    for part in parts:
        out.alpha_composite(part, (0, y))
        y += part.height

    return out


def trunk():
    # the giant's trunk is as thick as its gully is deep: it is pressed to two thirds of its height
    # and loses the two limbs under it, so a fighter in the gully is seen under it
    piece = trimmed(masked(kk_key.keyed('kk-bridge-trunk'), TRUNK))
    piece = despeckled(wide(piece, 124), 6)
    piece = piece.crop((0, 0, piece.width, 40))
    piece = hard_rows(piece, round(piece.height * 0.66))

    return in_ramps(piece, 0.5, 40), round((243 - 185) * 124 / (1385 - 440) * 0.66)


def hard_rows(image, height):
    # fewer rows, each pixel taken whole from the row nearest it
    return image.resize((image.width, height), Image.Resampling.NEAREST)


def legged(piece, height):
    # legs grown down to the ground by repeating the picture's last row
    out = Image.new('RGBA', (piece.width, height))
    out.alpha_composite(piece.crop((0, 0, piece.width, min(piece.height, height))))
    last = piece.crop((0, piece.height - 1, piece.width, piece.height))
    for y in range(piece.height, height):
        out.alpha_composite(last, (0, y))

    return out


def lintel():
    piece = trimmed(kk_key.keyed('kk-tile-supports', (650, 415, 1368, 768)))

    return legged(in_ramps(wide(piece, 64), 0.5, 32), 32), 0


def scaffold(box, cuts, width, height):
    # a bamboo tower shortened to the height a platform needs: its plank deck and top rail, then
    # its feet with the bottom rail, the posts running through
    tower = kk_key.keyed('kk-tile-scaffold', box)
    parts = [tower.crop((0, top, tower.width, bottom)) for top, bottom in cuts]
    piece = wide(stacked(parts), width)

    return legged(in_ramps(piece, 0.5, 32), height), 0


def hung(box, width, rope_box):
    # a block on its rope or chains: the rope repeated upward out of the screen
    sheet = kk_key.keyed('kk-tile-hanging')
    scale = width / (box[2] - box[0])
    block = resized(sheet.crop(box), scale)
    rope = resized(sheet.crop(rope_box), scale)
    out = Image.new('RGBA', (block.width, CHAIN_ROWS + block.height))
    for y in range(CHAIN_ROWS - rope.height, -rope.height, -rope.height):
        out.alpha_composite(rope, (0, max(y, 0)), (0, max(-y, 0)))
    out.alpha_composite(block, (0, CHAIN_ROWS))
    solid = np.asarray(block)[..., 3] > 0
    top = int(np.nonzero(solid.sum(axis=1) > 0.6 * block.width)[0].min())

    return in_ramps(out, 0.5, 32), CHAIN_ROWS + top


def summit_block():
    # the summit's carved block on the crane's two chains
    sheet = kk_key.keyed('kk-tile-hanging')
    block = Image.open(DRESS / 'sm-block.png').convert('RGBA')
    block = block.resize((32, round(block.height * 32 / block.width)), Image.Resampling.NEAREST)
    link = resized(sheet.crop((460, 110, 560, 400)), 0.075)
    out = Image.new('RGBA', (32, CHAIN_ROWS + block.height))
    for x in (4, 32 - 4 - link.width):
        for y in range(CHAIN_ROWS - link.height, -link.height, -link.height):
            out.alpha_composite(link, (x, max(y, 0)), (0, max(-y, 0)))
    out.alpha_composite(block, (0, CHAIN_ROWS))

    return in_ramps(out, 0.4, 32), CHAIN_ROWS


def bamboo(width):
    # the deck of culms end-on under its rope rail, cut on a culm's joint so it tiles
    period = 61.5
    count = round(width / (period * 0.075))
    piece = kk_key.keyed('kk-tile-bridge-bamboo', (31, 228, 31 + round(count * period), 500))
    piece = resized(piece, size=(width, round(piece.height * 0.075)))
    solid = np.asarray(piece)[..., 3] > 0
    rail = np.nonzero(solid.sum(axis=1) > 0.8 * width)[0]
    top, bottom = int(rail[0]), int(rail[0]) + 3
    # the pole the culms hang from is the deck: two poles thick, so it reads as something to walk on
    pole = piece.crop((0, top, width, bottom))
    out = stacked([piece.crop((0, 0, width, bottom)), pole, piece.crop((0, bottom, width, piece.height))])

    return in_ramps(out, 0.5, 24), top


def decks():
    return {
        'kkTrunk': trunk(),
        'kkLintel': lintel(),
        'kkScaffold': scaffold((700, 60, 1100, 760), [(10, 110), (560, 700)], 48, 32),
        'kkScaffoldTall': scaffold((15, 60, 305, 760), [(10, 340), (560, 660)], 32, 48),
        'kkHang1': hung((80, 400, 340, 700), 16, (180, 160, 240, 340)),
        'kkHang2': hung((420, 400, 860, 690), 32, (420, 110, 860, 400)),
        'kkHangBlock': summit_block(),
        'kkBambooLow': bamboo(80),
        'kkBambooHigh': bamboo(96),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    made = decks()
    for name, (piece, _) in made.items():
        piece.save(OUT / f'{name}.png')
    walks = {name: {'width': piece.width, 'height': piece.height, 'walk': walk} for name, (piece, walk) in made.items()}
    (OUT / 'walk.json').write_text(json.dumps(walks, indent=2) + '\n')
    contact({name: piece for name, (piece, _) in made.items()}, scale=4).save(REVIEW / 'decks-sheet.png')
    print(walks)


if __name__ == '__main__':
    main()
