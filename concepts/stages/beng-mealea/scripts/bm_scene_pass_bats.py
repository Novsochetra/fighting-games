"""The bats of the vault: a dozen that hang in the gap where the day falls in and burst out of it once, and the
stragglers that stay. Slate, their upper edge pale, or nothing of them would be seen in the gloom; each on a beat of its own.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_bats.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import ramp

FOLDER = 'backdrops/beng-mealea'
TONES = dict(zip('kdmhe', ramp('#1a2c3e', '#36546b', '#5f8093', '#cfe2e2', '#e6efe8')))
# wings up, level, down and folded in: ears, a body, and a scalloped hind edge
WINGS = (
    ('h............h', 'mh....hh....hm', 'dmh...kk...hmd', 'ddmhhkmmkhhmdd', 'kdddmkmmkmdddk', '.k.kddmmddk.k.', '......kk......'),
    ('.....h..h.....', '.hhh.kmmk.hhh.', 'hmmmhkeekhmmmh', 'dddddkmmkddddd', 'k.kddkmmkddk.k', '...k..dd..k...'),
    ('......h..h....', '...hhkmmkhh...', '.hmmmkeekmmmh.', 'hmdddkmmkdddmh', 'md.kk.dd.kk.dm', 'd............d'),
    ('....h....h....', '....khmmhk....', '..hmmkeekmmh..', '.hmddkmmkddmh.', '.mdd.kddk.ddm.', '..k...kk...k..'),
)
BEATS = (0, 1, 2, 3, 2, 1)
# one farther off, a tone nearer to the gloom
FAR_WINGS = (
    ('h........h', 'dm.h..h.md', 'dmmkmmkmmd', 'kddkmmkddk', '..k.dd.k..'),
    ('...h..h...', '.mmkmmkmm.', 'mdddmmdddm', 'dk.kddk.kd'),
    ('...h..h...', '..mkmmkm..', '.mddmmddm.', 'md.k..k.dm', 'd........d'),
    ('...h..h...', '..mkmmkm..', '.mddmmddm.', '.d.kddk.d.'),
)
FAR_TONES = dict(zip('kdmhe', ramp('#1c3044', '#335067', '#517184', '#a9c3c8', '#c4d6d6')))
HUNG = ('..kk..', '.dmmk.', 'kmhmdk', 'kmhmdk', 'kdmmdk', '.kddk.', '..kk..', '..dd..'), ('.kk.', 'dmhk', 'kmhk', 'kmdk', '.kk.', '.d..')
# the flock's picture, and each of them in it: where he hangs, where he is once they are out, his beat
SIZE = (132, 76)
FLOCK = (
    ((50, 0), (6, 44), 0), ((57, 1), (22, 58), 2), ((63, 0), (30, 30), 4), ((70, 2), (46, 46), 1), ((77, 0), (52, 18), 3),
    ((84, 1), (68, 34), 5), ((54, 8), (76, 58), 2), ((66, 8), (84, 12), 0), ((80, 9), (96, 42), 4), ((90, 0), (108, 24), 1), ((73, 9), (116, 52), 3),
)


def stamped(pixels, rows, x, y, tones=TONES):
    for row, line in enumerate(rows):
        for column, letter in enumerate(line):
            if letter in tones and 0 <= y + row < pixels.shape[0] and 0 <= x + column < pixels.shape[1]:
                pixels[y + row, x + column] = (*tones[letter].astype(int), 255)


def lone(beat):
    pixels = np.zeros((9, 16, 4), np.uint8)
    rows = WINGS[BEATS[beat]]
    stamped(pixels, rows, 1, 1 + (beat in (0, 5)))

    return pixels


def far_one(beat):
    pixels = np.zeros((7, 12, 4), np.uint8)
    stamped(pixels, FAR_WINGS[BEATS[beat]], 1, 1 + (beat in (0, 5)), FAR_TONES)

    return pixels


def flock(share, beat):
    """`share` of the way from where they hang to where they fly, each a little before or after the next."""
    pixels = np.zeros((SIZE[1], SIZE[0], 4), np.uint8)
    for i, ((left, top), (x, y), own) in enumerate(FLOCK):
        gone = np.clip(share * 1.5 - (i * 5 % 11) / 22, 0, 1)
        if gone == 0:
            stamped(pixels, HUNG[i % 2 if i > 5 else 0], left, top)
            continue

        fall = 10 * np.sin(gone * np.pi)
        bob = 1.5 * np.sin((beat + own) * np.pi / 3)
        stamped(pixels, WINGS[BEATS[(beat + own) % 6]], round(left + (x - left) * gone), round(top + (y - top) * gone + fall * (1 - gone) + bob))

    return pixels


if __name__ == '__main__':
    for beat in range(6):
        print(save(Image.fromarray(lone(beat)), f'{FOLDER}/fx/pass-bat-{beat}.png'))
        print(save(Image.fromarray(far_one(beat)), f'{FOLDER}/fx/pass-bat-far-{beat}.png'))
        print(save(Image.fromarray(flock(1, beat)), f'{FOLDER}/dress/pass-bats-fly-{beat}.png'))

    for step in range(5):
        print(save(Image.fromarray(flock(step / 5, step)), f'{FOLDER}/dress/pass-bats-{step}.png'))
