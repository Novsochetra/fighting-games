"""The water the ferry moves: the wave curling off each raft's bow, drops running off the blocks its rope slides
through, and the slap of the swell on a stump a hull goes by. Drawn by the `boatMirrors` of the raft's air.
What falls in throws the moat's own water up (`sprites/fx/spMoatSplash.png`, the zone's `splash`).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_spray.py
"""
import numpy as np

from PIL import Image

from sp_art import GAME, save
from sp_layers_west_kit import FOLDER, folded, image
from sp_zone_fig_fx import ramped

WHITE, PALE, TEAL, DEEP = (246, 250, 232), (196, 226, 214), (118, 178, 172), (52, 112, 118)
# the moat from its shade to the foam on it
THROWN = np.array([(24, 60, 70), (36, 88, 98), (56, 120, 124), (112, 172, 166), (206, 228, 212), (250, 248, 230)], float)


def put(out, x, y, colour):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*colour, 255)


# its left edge lies 8 columns inside the bow, its last row on the near swell
BOW = 34, 13


def bow(frame):
    """a lip of foam rolling out from under the bow and falling off to the right in broken strokes, a fleck or two
    thrown over it"""
    out = np.zeros((BOW[1], BOW[0], 4))
    lift = (0, 1, 2)[frame]
    for x in range(BOW[0] - 4 + lift):
        share = x / (BOW[0] - 4)
        crest = 9 - round((4.4 + lift * 0.8) * np.exp(-((x - 9 - lift) / 6.5) ** 2) - share * 1.6)
        if (x + frame * 2) % 11 > 11 - 9 * share ** 2:
            continue

        put(out, x, crest, WHITE)
        put(out, x, crest + 1, WHITE if x < 17 and (x + frame) % 5 else PALE)
        if x < 20:
            put(out, x, crest + 2, TEAL)
            if x % 4 != frame:
                put(out, x, crest + 3, DEEP)

    for x, y in (((15, 3), (18, 5)), ((17, 1), (21, 4), (13, 3)), ((20, 0), (24, 5)))[frame]:
        put(out, x, y, WHITE)
        put(out, x, y + 1, PALE)

    return image(out)


DROPS = 7, 24


def drops(frame):
    # each falls faster the lower it is; the last frame is its small ring on the deck's edge
    out = np.zeros((DROPS[1], DROPS[0], 4))
    for x, late, tone in ((1, 0, WHITE), (4, 2, PALE), (6, 1, PALE)):
        beat = (frame + late) % 4
        y = (1, 5, 12, 21)[beat]
        for i in range((1, 2, 3, 1)[beat]):
            put(out, x, y + i, tone)

        if beat == 3:
            put(out, x - 1, y, TEAL)
            put(out, x + 1, y, TEAL)

    return image(out)


SLAP = 40, 14


def slap(frame):
    """a broken ring of foam round something round, thrown up on the side the hull comes from and gone in three"""
    out = np.zeros((SLAP[1], SLAP[0], 4))
    wide, tall = ((13, 2.6), (16, 3.4), (19, 4))[frame]
    for step in range(120):
        turn = step / 120 * 2 * np.pi
        if (step + frame * 5) % 15 > (12, 10, 7)[frame]:
            continue

        x, y = round(SLAP[0] / 2 + wide * np.cos(turn)), round(9 + tall * np.sin(turn))
        put(out, x, y, WHITE if frame < 2 and np.sin(turn) > -0.2 else PALE)
        if np.sin(turn) > 0.4 and frame < 2:
            put(out, x, y + 1, TEAL)

    for x, y in (((9, 6), (31, 7)), ((7, 3), (10, 1), (32, 4)), ((6, 6),))[frame]:
        put(out, x, y, WHITE)
        put(out, x, y + 1, PALE)

    return image(out)


if __name__ == '__main__':
    made = {f'raft-bow-{frame}': bow(frame) for frame in range(3)}
    made |= {f'raft-drops-{frame}': drops(frame) for frame in range(4)}
    made |= {f'raft-slap-{frame}': slap(frame) for frame in range(3)}
    for name, picture in made.items():
        save(folded(picture, 8), f'{FOLDER}/fx/{name}.png')
    splash = ramped(Image.open(GAME / 'sprites/fx/splash.png').convert('RGBA'), THROWN)
    splash.save(GAME / 'sprites/fx/spMoatSplash.png', optimize=True)
    print(len(made) + 1, 'pictures')
