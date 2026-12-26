"""The steam of the False Naga's vents out of `x-steam-3.png`, a hard jet that thins into wisps: `fx/falseNagaBlow.png`, a
vent that blows off, `fx/falseNagaSteam.png`, one that goes on breathing, and `fx/falseNagaJet.png`, the same jets laid flat
for the vents' answer over the stones. Each pixel of the painting is one of the sheets', half of one of the 384 by 216
screen, and its four inks are no brighter than the clouds behind it.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_false_naga_blow.py
"""
import numpy as np
from PIL import Image

from np_art import GAME, MISSION, labelled

FX = GAME / 'sprites/fx'
PAINTED = MISSION / 'chatgpt/rework/x-steam-3.png'
GRAIN = 4.27
# its inks, light to dark, as they were painted and as they are here
PAINT = np.array([(238, 233, 224), (206, 208, 208), (168, 174, 184), (126, 124, 156)])
INKS = np.array([(152, 168, 164), (130, 150, 150), (106, 128, 134), (86, 106, 118)])
# the vents' answer comes by full daylight, when the clouds are lighter too
BY_DAY = np.array([(186, 200, 194), (158, 176, 174), (126, 148, 150)])
CLEAR = -1
CRUMB = 10

# its eight steps in the painting: the column and the row its vent lies at, from where to where it reaches
STEPS = (
    (198, 477, 160, 240),
    (546, 477, 495, 640),
    (909, 477, 805, 1060),
    (1220, 477, 1140, 1500),
    (154, 978, 80, 330),
    (512, 978, 440, 720),
    (874, 978, 830, 1070),
    (1246, 978, 1210, 1380),
)
# a frame: so far to the left of its vent, to the right of it and over it
LEFT, RIGHT, TALL = 26, 68, 110
BLOW, STEAM, JET = (0, 1, 2, 4, 5, 6, 7), (0, 1, 5, 6, 7), (1, 2, 4, 5, 6, 7)


def step_of(ink, step):
    """Which ink lies on most of each pixel of a frame, or none where the backdrop does."""
    vent, foot, first, last = STEPS[step]
    out = np.full((TALL, LEFT + RIGHT), CLEAR)
    for y in range(TALL):
        rows = slice(max(0, round(foot - (TALL - y) * GRAIN)), max(0, round(foot - (TALL - y - 1) * GRAIN)))
        for x in range(LEFT + RIGHT):
            left = round(vent + (x - LEFT - 0.5) * GRAIN)
            block = ink[rows, max(first, left):min(last, round(left + GRAIN))]
            if block.size and (block == CLEAR).mean() < 0.5:
                out[y, x] = np.bincount(block[block != CLEAR]).argmax()

    pieces, _ = labelled(out != CLEAR)
    out[np.bincount(pieces.ravel())[pieces] < CRUMB] = CLEAR

    return out


def strip(looks, name, inks=INKS):
    joined = np.concatenate(looks, 1)
    solid = joined != CLEAR
    pixels = np.zeros((*joined.shape, 4), np.uint8)
    pixels[solid, :3] = inks[joined[solid]]
    pixels[solid, 3] = 255
    Image.fromarray(pixels).save(FX / f'falseNaga{name}.png', optimize=True)
    print(name, joined.shape, len(looks), 'frames of', looks[0].shape[::-1])


# what blew up blows forward, its wisps on top; its shade, which would be on top as well, is left out
def laid_flat(look):
    return np.where(look == len(INKS) - 1, len(INKS) - 2, look)[:, ::-1].T[:, ::-1]


def main():
    rgb = np.asarray(Image.open(PAINTED).convert('RGB')).astype(int)
    ink = np.abs(rgb[:, :, None] - PAINT).sum(-1).argmin(-1)
    ink[(rgb[..., 0] > rgb[..., 1] + 50) & (rgb[..., 2] > rgb[..., 1] + 40)] = CLEAR

    steps = [step_of(ink, step) for step in range(len(STEPS))]
    strip([steps[step] for step in BLOW], 'Blow')
    strip([steps[step] for step in STEAM], 'Steam')
    strip([laid_flat(steps[step]) for step in JET], 'Jet', BY_DAY)


if __name__ == '__main__':
    main()
