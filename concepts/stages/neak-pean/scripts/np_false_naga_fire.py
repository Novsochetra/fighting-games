"""The fire that a plate of the False Naga goes off in, `fx/falseNagaFlash.png` and, for the last two, the large
`fx/falseNagaFire.png`, out of the game's own painted blast (`fx/blast.png`). That one stands on the ground: here its
flat foot is cut away along the dark between its painted lobes, and it hangs by its hot middle. Its smoke goes up.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_false_naga_fire.py
"""
import numpy as np
from PIL import Image

from np_art import GAME, labelled

FX = GAME / 'sprites/fx'
FRAME = (79, 69)
SIDE = 96
# where the middle of what burns is in each frame of the blast, and so many rows higher than that its smoke hangs
HEARTS = (64, 59, 52, 37, 46, 44, 42, 44)
RISEN = (0, 0, 0, 0, 5, 12, 19, 25)
SMALL, LARGE = (0, 1, 2, 4, 5, 6, 7), (1, 2, 3, 4, 5, 6, 7)
# how much of its width the round of its foot goes up by at its sides, and how far from it the cut may stray
ROUND, STRAYS = 0.5, 5
CRUMB = 4


def painted(number):
    wide = FRAME[0]
    sheet = Image.open(FX / 'blast.png').convert('RGBA')
    out = np.asarray(sheet.crop((number * wide, 0, (number + 1) * wide, FRAME[1]))).copy()
    # its smoke was painted plum, which is nowhere on this lake
    out[..., 2] = np.minimum(out[..., 2], out[..., 1] - out[..., 1] // 10)

    return out


def body_of(solid):
    pieces, _ = labelled(solid)
    sizes = np.bincount(pieces.ravel())
    sizes[0] = 0

    return pieces == sizes.argmax()


def cut_under(picture, body):
    """The row under which nothing is left in each column: from side to side down round the foot, wherever that is
    darkest."""
    columns = np.nonzero(body.any(0))[0]
    first, last = columns[0], columns[-1]
    foot = np.nonzero(body.any(1))[0][-1]
    across = np.linspace(-1, 1, last - first + 1)
    arc = foot - (last - first) * ROUND * (1 - np.sqrt(1 - across ** 2))

    light = np.where(picture[..., 3] > 0, picture[..., :3].astype(int).sum(-1), 0)
    cost = np.full((len(arc), 2 * STRAYS + 1), np.inf)
    came = np.zeros(cost.shape, int)
    rows = np.clip(np.round(arc)[:, None].astype(int) + np.arange(-STRAYS, STRAYS + 1), 0, foot)
    cost[0] = light[rows[0], first]
    for i in range(1, len(arc)):
        for j, row in enumerate(rows[i]):
            steps = cost[i - 1] + np.abs(rows[i - 1] - row) * 30
            came[i, j] = steps.argmin()
            cost[i, j] = steps.min() + light[row, first + i]

    under = np.full(picture.shape[1], picture.shape[0])
    at = int(cost[-1].argmin())
    for i in range(len(arc) - 1, -1, -1):
        under[first + i] = rows[i][at]
        at = came[i, at]

    return under


def hung(number):
    picture = painted(number)
    body = body_of(picture[..., 3] > 0)
    under = cut_under(picture, body)
    foot = np.nonzero(body.any(1))[0][-1]
    pieces, count = labelled((picture[..., 3] > 0) & ~body)
    for piece in range(1, count + 1):
        if np.nonzero((pieces == piece).any(1))[0][-1] > foot - 4:
            picture[pieces == piece] = 0

    rows = np.arange(picture.shape[0])[:, None]
    picture[(rows > under[None]) & body] = 0
    pieces, _ = labelled(picture[..., 3] > 0)
    picture[np.bincount(pieces.ravel())[pieces] < CRUMB] = 0

    out = np.zeros((SIDE, FRAME[0], 4), np.uint8)
    top = SIDE * 5 // 8 - HEARTS[number] - RISEN[number]
    seen = np.nonzero(picture[..., 3].any(1))[0]
    assert top + seen[0] >= 0 and top + seen[-1] < SIDE, (number, top, seen[0], seen[-1])
    out[top + seen[0]:top + seen[-1] + 1] = picture[seen[0]:seen[-1] + 1]

    return out


def main():
    for name, numbers in (('falseNagaFlash', SMALL), ('falseNagaFire', LARGE)):
        strip = np.hstack([hung(number) for number in numbers])
        Image.fromarray(strip).save(FX / f'{name}.png', optimize=True)
        print(name, strip.shape, 'anchor', FRAME[0] // 2, SIDE * 5 // 8)


if __name__ == '__main__':
    main()
