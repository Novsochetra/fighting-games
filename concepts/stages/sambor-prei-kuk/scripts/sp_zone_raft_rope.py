"""The ferry's rope over the old moat, from the near landing's post to the far one's, laid in the raft's
dress in front of what stands in the water: it runs through the blocks on the rafts' posts
(sp_zone_raft_logs.py), so it hangs at their row, sagging a little between the landings.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_rope.py
"""
import numpy as np
from PIL import Image

from sp_art import save
from sp_zone_raft_logs import ROPE, SHADE

# from the near landing's post to the far one's, world px; the sag, rows
LENGTH, SAG = 900, 3
# the lay of its strands along it, one pattern from end to end, whatever row the rope is on
TWIST = [(ROPE[0], ROPE[2]), (ROPE[0], ROPE[1]), (ROPE[1], ROPE[1]), (ROPE[1], ROPE[0]), (ROPE[1], ROPE[1]), (ROPE[2], ROPE[1])]
# it goes down a row strand by strand, its shade first and its upper strand last, this many columns apart, so no step
# of it is the whole rope's
APART = 6


def level(x):
    return SAG * (1 - ((x - LENGTH / 2) / (LENGTH / 2)) ** 2)


def strand(x, late):
    # the row of one strand: on the way down it follows late, on the way up it leaves early
    return int(round(level(x - late if x < LENGTH / 2 else x + late)))


def rope():
    out = np.zeros((SAG + 3, LENGTH, 4), np.uint8)
    for x in range(LENGTH):
        upper, lower = TWIST[x % len(TWIST)]
        top, middle, foot = (max(0, strand(x, late * APART)) + row for row, late in enumerate((1, 0, -1)))
        for y in range(top, foot + 1):
            tone = upper if y == top else SHADE[2] if y == foot else lower if y == middle else ROPE[1 + (x + y) % 2]
            out[y, x] = (*tone, 255)

    return Image.fromarray(out, 'RGBA')


if __name__ == '__main__':
    done = rope()
    save(done, 'backdrops/sambor-prei-kuk/dress/pass-rope.png', 16)
    print('pass-rope', done.size)
