"""The shared cutter of Preah Khan's grounds: a ChatGPT picture on its own pixels in, clean pieces at the
game's own size out. Pictures are float arrays (rows, columns, RGBA), alpha 0 or 255.

    python3 pk_sheet.py <picture> <out folder> [zoom]    # the halved sheet with a ruler, to read boxes from
"""
import sys
from collections import deque
from functools import cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'apps/web/games/steel-and-dust-2/assets/backdrops/preah-khan'
PICTURES = Path.home() / 'ComfyUI-Shared/output/preah-khan-pixel/chatgpt'
MAGENTA = np.array([255.0, 0.0, 255.0])
WEIGHTS = np.array([0.299, 0.587, 0.114])
# a pixel this dark is a line of the drawing, which a halving must not lose
LINE = 58


def colour(code):
    return np.array([int(code[i:i + 2], 16) for i in (0, 2, 4)], float)


def light(values):
    return values[..., :3] @ WEIGHTS


def solid(values):
    return values[..., 3] > 0


def clear(height, width):
    return np.zeros((height, width, 4))


def keyed(values):
    """The magenta gone: a pixel more than half of it is clear, one less gives its share back."""
    pink = np.minimum(values[..., 0], values[..., 2]) - values[..., 1]
    share = np.clip(pink / 255, 0, 0.95)[..., None]
    own = np.clip((values[..., :3] - share * MAGENTA) / (1 - share), 0, 255)
    # a grey-violet stone has a trace of pink of its own, which is no magenta behind it
    own = np.where(share > 0.06, own, values[..., :3])
    out = np.dstack([own, np.where(share[..., 0] < 0.5, 255.0, 0.0)])
    out[~solid(out)] = 0

    return out


def palette_of(pictures, colours):
    paint = np.concatenate([picture[solid(picture)][:, :3] for picture in pictures])
    row = Image.fromarray(paint.round().astype(np.uint8)[None], 'RGB')
    palette = row.quantize(colours, method=Image.Quantize.MEDIANCUT, kmeans=4).getpalette()

    return np.array(palette[:colours * 3], float).reshape(-1, 3)


def onto(values, palette):
    out = values.copy()
    paint = values[solid(values)][:, :3]
    nearest = np.concatenate([
        ((part[:, None] - palette[None]) ** 2 @ WEIGHTS).argmin(1) for part in np.array_split(paint, len(paint) // 20000 + 1)
    ])
    out[solid(values), :3] = palette[nearest]

    return out


def halved(values):
    """Half the size with no colour mixed: of each four pixels the darkest if two are lines of the drawing,
    else their middle one by lightness. Tried beside the commonest, the first and the most contrasting pixel:
    the middle one keeps rims and pits and drops the speckle.
    """
    height, width = values.shape[0] // 2, values.shape[1] // 2
    blocks = values[:height * 2, :width * 2].reshape(height, 2, width, 2, 4).transpose(0, 2, 1, 3, 4).reshape(height, width, 4, 4)
    paint = solid(blocks)
    tone = np.where(paint, light(blocks), 999)
    order = np.argsort(tone, axis=2, kind='stable')
    count = paint.sum(2)
    lined = (tone < LINE).sum(2) >= 2
    rank = np.where(lined, 0, count // 2)[..., None]
    picked = np.take_along_axis(order, np.minimum(rank, 3), axis=2)
    out = np.take_along_axis(blocks, picked[..., None], axis=2)[:, :, 0]
    out[count < 2] = 0

    return out


@cache
def sheet(name, colours=40):
    """A whole picture keyed, folded and halved. Copy what you change: it is shared."""
    values = keyed(np.asarray(Image.open(PICTURES / f'{name}-pixel.png').convert('RGB')).astype(float))

    return halved(onto(values, palette_of([values], colours)))


def cut(values, box):
    left, top, right, bottom = box

    return values[top:bottom, left:right].copy()


def regions(mask, join=1):
    """The boxes of what hangs together in a mask, `join` pixels apart counting as touching."""
    left_over = mask.copy()
    boxes = []
    reach = [(y, x) for y in range(-join, join + 1) for x in range(-join, join + 1)]
    for start in zip(*np.nonzero(mask)):
        if not left_over[start]:
            continue

        left_over[start] = False
        queue, found = deque([start]), [start]
        while queue:
            y, x = queue.popleft()
            for down, across in reach:
                at = (y + down, x + across)
                if 0 <= at[0] < mask.shape[0] and 0 <= at[1] < mask.shape[1] and left_over[at]:
                    left_over[at] = False
                    queue.append(at)
                    found.append(at)

        rows, columns = np.array(found).T
        boxes.append((columns.min(), rows.min(), columns.max() + 1, rows.max() + 1, len(found)))

    return boxes


def pieces(values, least=60):
    """The boxes of a sheet's pieces, top to bottom."""
    return [tuple(map(int, box[:4])) for box in regions(solid(values), join=2) if box[4] >= least]


def picture_of(values):
    return Image.fromarray(values.round().astype(np.uint8), 'RGBA')


def ruled(values, zoom=6, ground=(116, 146, 152, 255)):
    """The sheet enlarged, a tick every 10 pixels and a number every 20."""
    image = picture_of(values)
    board = Image.new('RGBA', image.size, ground)
    board.alpha_composite(image)
    board = board.resize((image.width * zoom, image.height * zoom), Image.Resampling.NEAREST)
    pen = ImageDraw.Draw(board)
    for at in range(0, max(image.size), 10):
        far, ink = (at % 50 == 0), (255, 255, 255, 255)
        pen.line([(at * zoom, 0), (at * zoom, 12 if far else 6)], ink)
        pen.line([(0, at * zoom), (12 if far else 6, at * zoom)], ink)
        if at % 20 == 0:
            pen.text((at * zoom + 2, 4), str(at), ink)
            pen.text((4, at * zoom + 2), str(at), ink)

    return board


if __name__ == '__main__':
    asked, folder, zoom = sys.argv[1], Path(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 6
    ruled(sheet(asked), zoom).save(folder / f'{asked}-ruled.png')
    print(sheet(asked).shape[1::-1], *pieces(sheet(asked)), sep='\n')
