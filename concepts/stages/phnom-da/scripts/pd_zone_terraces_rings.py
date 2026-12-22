"""What time has done to the Brick Terraces' vaults, no two the same: a keystone slipped down out of its
ring with a brick gone over it, a ring cracked through from the paving. A vault is `(middle, wide, spring, crown)`, as `Wall.vault` takes it."""
import numpy as np

from pd_kit_terrace import BRICK
from pd_zone_terraces_marks import crack
from pd_zone_terraces_wall import GROUND, shifted

GAP = np.array((38, 19, 18), float)


def place(wall, vault):
    """How far each pixel is from the vault's middle and over its spring."""
    middle, _, spring, _ = vault

    return wall.x + 0.5 - middle, GROUND - wall.row - 0.5 - spring


def inside(wall, vault, by=0):
    _, wide, spring, crown = vault
    across, up = place(wall, vault)
    half, tall = wide / 2, crown - spring
    round_top = (across / (half + by)) ** 2 + (np.maximum(up, 0) / (tall + by)) ** 2 < 1

    return round_top & (np.abs(across) < half + by)


def slipped_key(wall, vault, ring=6, half=3, down=3):
    """The keystone has slid `down` rows out of its ring and is held by its neighbours: a wedge, narrower where
    it hangs, a corner of its foot broken off; dark over it, where the brick that sat on it has gone too."""
    middle, _, _, crown = vault
    left, top = int(middle) - half - wall.left, GROUND - crown - ring - wall.top
    tall, wide = ring + 5, half * 2 + 1
    over = (wall.row == GROUND - crown - ring - 3) & (wall.x == int(middle))
    hollowed(wall, np.isin(wall.stone, np.unique(wall.stone[over])) & (wall.row < GROUND - crown - ring) & ~wall.is_joint())
    socket = np.zeros_like(wall.solid)
    socket[top:top + down, left:left + wide] = True
    wall.rgb[socket] = GAP
    for step in range(tall):
        row, narrow = top + down + step, step * 2 // tall
        gone = 2 if step == tall - 1 else 1 if step == tall - 2 else 0
        for x in range(narrow, wide - narrow):
            tone = 4.6 - x * 0.35 - step * 0.12 + (step == 0) * 1.0 - (x == wide - narrow - 1) * 1.6
            broken = x < narrow + gone
            wall.solid[row, left + x] = not broken
            wall.rgb[row, left + x] = BRICK[int(np.clip(round(tone - (step == tall - 1) * 1.8), 0, 6))]
        for x in (narrow - 1, wide - narrow):
            if step < tall - down - 1 and wall.solid[row, left + x]:
                wall.rgb[row, left + x] = GAP

    return wall


def hollowed(wall, hole):
    """Where a brick is gone out of a face: dark, darkest under its top and on its left."""
    wall.rgb[hole] = GAP
    wall.darken(hole & ~shifted(hole, (2, 0)), 0.5, (20, 10, 12))
    sill = shifted(hole, (1, 0)) & ~hole & wall.solid
    wall.lay(sill, np.full(hole.shape, 5.4), BRICK, 0.8)


def cracked(wall, vault, turn, start, ring=6, order=5):
    """A crack from the paving at offset `start` down the mortar to the ring, and on through it and the order
    behind it at `turn`, 0 its right foot and 1 its left."""
    middle, wide, spring, crown = vault
    half, tall = wide / 2, crown - spring
    far = np.array((np.cos(np.pi * turn), np.sin(np.pi * turn)))
    head = GROUND - spring - far[1] * (tall + ring)
    top = GROUND - int(wall.walk[start - wall.left]) + 9
    crack(wall, start, GROUND - top, max(int(head - top) - 1, 4), seed=int(start))
    for step in range((ring + order) * 2 + 2):
        out = ring + 1 - step / 2
        x = int(round(middle + far[0] * (half + out) + 0.8 * np.sin(step / 2.6))) - wall.left
        row = int(round(GROUND - spring - far[1] * (tall + out))) - wall.top
        for aside in range(2 if out > 1 else 1):
            if 0 <= row < wall.height and wall.solid[row, x + aside]:
                wall.rgb[row, x + aside] = GAP
        if wall.solid[row, x + 2] and step % 3:
            wall.rgb[row, x + 2] = BRICK[5]

    return wall
