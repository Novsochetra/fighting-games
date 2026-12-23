"""A terrapin that has hauled itself out on a sunk stone of the old road to lie in the sun: from its side, the
dome of its shell over a pale rim, its neck out toward the water. It looks up, blinks, and draws its head in as
the raft goes by."""
import numpy as np

from bm_inks import LEAF, OUTLINE, STRAW, in_light
from bm_scene_crossing_life import grid

GREEN, PALE = LEAF['moat'], in_light(STRAW, 'moat')
INKS = dict(k=OUTLINE['moat'], L=GREEN[5], M=GREEN[3], D=GREEN[2], s=PALE[4], S=PALE[2], w=np.array((255, 251, 224)))
SHELL = (
    '........kkkkkk........',
    '......kkLLLLLLkk......',
    '.....kLLLMLLLMMMkk....',
    '....kLLMMMLMMMDMMDk...',
    '....kLMMMDMMMDDDMDDk..',
    '...kLMMMDDMMDDDDDDDDk.',
    '...kssssssssssSSSSSSkk',
    '....kkkkkkkkkkkkkkkkMk',
    '.....kMMk.....kMDk.kk.',
    '.....kkkk.....kkkk....',
)
# its head and neck, laid over the shell's left end: (rows, how far left and down they go)
HEADS = (
    ('.kkkk..', 'kLLLLkk', 'kLkLLMM', '.kMMMMM', '..kkkkk'),
    ('.kkkk..', 'kLLLLk.', 'kLkLLMk', '.kMMMMk', '..kkMMM', '....kMM', '.....kk'),
    ('.kkkk..', 'kLLLLkk', 'kLMMLMM', '.kMMMMM', '..kkkkk'),
    ('.....kk', '....kLL', '....kkM', '....kkk'),
)
SPOTS = ((0, 7), (0, 4), (0, 7), (0, 9))
SIZE = (26, 14)


def terrapin_frames():
    """Its neck out, its head up, a blink, its head in."""
    frames = []
    for rows, (x, y) in zip(HEADS, SPOTS):
        out = grid((), INKS, SIZE)
        out.alpha_composite(grid(SHELL, INKS), (4, SIZE[1] - len(SHELL)))
        out.alpha_composite(grid(rows, INKS), (x, y))
        frames.append(out)

    return frames
