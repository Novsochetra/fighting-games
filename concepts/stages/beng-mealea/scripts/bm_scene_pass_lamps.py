"""What each lamp the raiders set along the road turns warm: the wall behind it, the floor under it, the roof over it,
what stands by it as whole things, and nothing seen through the wall's openings, which lies too far off.
It is worked out from the zone as the game shows it without them (`sheets/pass-unlit.png`), so what comes out is the
lamps' own light on every stone, whatever its ink and the day on it. Run after everything else of the zone is painted,
and after bm_scene_pass_unlit.mjs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_lamps.py

`fx/pass-lamp-<lamp>-0..1`, the three it shrinks to (`-mid`, `-small`, `-bowl`) and `fx/pass-lamp-low-<lamp>-0..1`, laid over the
zone with the canvas's `hard-light`; `sheets/pass-lit.png`, the zone with them, to look at.
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation

from bm_art import save
from bm_scene_pass_amber import STEPS, WEIGHTS, in_amber, steps_of
from bm_scene_pass_beds import Beds
from bm_scene_pass_parts import LEFT, TALL, WIDE
from bm_scene_pass_reach import LOW, Reach
from bm_scene_pass_relief import relief
from bm_scene_pass_relit import laid_over
from bm_scene_pass_road import LAMPS, underside
from bm_scene_pass_takes import behind_him, seen_through, takes_light, wet
from bm_scene_pass_things import lit_whole, things
from bm_scene_pass_wall import back_wall

SHEETS = Path(__file__).resolve().parent.parent / 'sheets'

# a round's size, wider than any of them reaches
SIZE = (184, 136)
# the most light the shoring's posts have on their left edges, and all over
POSTS = 4, 1
# how dark they are, and how far under the vault
FEET = 0.19, 16
# what a lamp's round shrinks to as its flame does while her light is near: how much of its reach is left, and how much of
# its light, as its heart goes first
DIM = (('mid', 0.92, 0.74), ('small', 0.74, 0.6), ('bowl', 0.52, 0.48))


def shown(name):
    """A picture of the zone without its lamps, on the wall's own canvas."""
    out = np.zeros((TALL, WIDE, 3))
    picture = np.asarray(Image.open(SHEETS / f'{name}.png').convert('RGB')).astype(float)
    out[:, -LEFT:-LEFT + picture.shape[1]] = picture

    return out


class Zone:
    """The zone without its lamps, and what of it takes their light."""
    def __init__(self):
        # what sways a little is lit where it hangs still
        self.seen, self.near, self.wet = shown('pass-swaying'), takes_light(), wet()
        self.light, self.things = self.seen @ WEIGHTS, things()
        # the dark feet of the vault's stones stay the vault's
        self.near &= (self.light > FEET[0]) | (np.arange(TALL)[:, None] >= underside()[None] + FEET[1])
        self.near &= ~seen_through(self.seen)
        self.beds = Beds(self.light, back_wall().light)
        self.reach, self.posts = Reach(self.beds), behind_him()
        self.whose = self.reach.whose(*self.things)

    def steps(self, place, turn=0, shrunk=1.0, bright=1.0):
        """How much of one light every pixel has: the wall and the ground by how near they are and which way each edge
        of them looks, and what stands before them as whole things."""
        flame = self.reach.flames[place][0]
        share = self.reach.of(place, turn, shrunk) * bright
        level = np.where(self.near, steps_of(share + relief(share, self.light, self.beds, flame) / STEPS), 0)
        for there, most in zip(self.posts, POSTS):
            level = np.where(there, np.minimum(level, most), level)

        names, count = self.things
        names, share = np.where(self.whose[names] == place, names, 0), self.reach.bare(place, turn, shrunk) * bright
        level = np.where(self.things[0] > 0, lit_whole(names, count, share, self.light, flame), level)

        return np.where(self.wet, 0, np.clip(level, 0, STEPS))


def lamp_round(flame, level, zone, glows=False):
    """One lamp's round, a loop's frame: the flame's heart is its middle, two rows over the lamp's own."""
    wide, tall = SIZE
    left, top = flame[0] - wide // 2 - LEFT, flame[1] - 2 - tall // 2
    rows = np.arange(tall) + top
    part = np.ix_(np.clip(rows, 0, TALL - 1), np.arange(wide) + left)
    level = level[part] * ((rows >= 0) & (rows < TALL))[:, None]
    under, lit = zone.seen[part], level > 0
    out = np.zeros((tall, wide, 4), np.uint8)
    out[lit, :3], out[lit, 3] = laid_over(under, in_amber(under, level, glows))[lit], 255

    return Image.fromarray(out)


def main():
    zone = Zone()
    whole, rounds = zone.seen.copy(), []
    for i, flame in enumerate(LAMPS):
        rounds += [(f'{i}-{turn}', flame, zone.steps(i, turn)) for turn in range(2)]
        rounds += [(f'{i}-{name}', flame, zone.steps(i, 0, *left)) for name, *left in DIM]

    for i, flame in enumerate(LOW):
        rounds += [(f'low-{i}-{turn}', flame, zone.steps(len(LAMPS) + i, turn)) for turn in range(2)]

    for name, flame, level in rounds:
        print(save(lamp_round(flame, level, zone), f'backdrops/beng-mealea/fx/pass-lamp-{name}.png', soft=True))
        if name.endswith('-0'):
            whole = np.where((level > 0)[..., None], in_amber(zone.seen, level), whole)

    Image.fromarray(whole[:, -LEFT:-LEFT + 1152].round().astype(np.uint8)).save(SHEETS / 'pass-lit.png')


if __name__ == '__main__':
    main()
