"""What the Brick Terraces stand on: each stretch of their road as a picture of its own, from the walk
line down into the flood. The spec takes the ground's picture away there (`hollows` up to the walk line)
and lays these over it; a picture goes on a block past its ends, over the kit's own edge stones."""
import numpy as np

from pd_kit_matter import noise
from pd_kit_terrace import BRICK, PAVING
from pd_zone_terraces_behind import farther_row
from pd_zone_terraces_breach import banks, breached
from pd_zone_terraces_door import walled_up
from pd_zone_terraces_dressing import band, base, pilaster, quoins
from pd_zone_terraces_heave import heaved
from pd_zone_terraces_marks import dead_drain, drain, inlay, let_in, lotus_block, overgrown, stair, worn
from pd_zone_terraces_openings import broken, vault
from pd_zone_terraces_rings import cracked, slipped_key
from pd_zone_terraces_wall import GROUND, Wall, shifted
from pd_zone_terraces_weather import deepened, moss, overcast, paved, stains, weathered, wet


def at(block):
    return block * 16 + 8


# the zone's ground as its spec has it, [block, rise]
STEPS = ((-99, 32), (10, 40), (11, 48), (17, 64), (24, 80), (26, 0), (33, 16), (34, 32),
         (35, 48), (38, 40), (43, 48), (46, 56), (47, 64), (48, 72), (49, 80), (52, 64), (63, 0), (67, 96))
HEIGHTS = [(at(block), rise) for block, rise in STEPS]


# under the hoist's deck: the first vault he sees, low and nearly drowned
UNDER_HOIST = (88, 48, -14, 12)


def landing():
    """Under the hoist's deck: the terrace's brick from the screen's own edge, one low vault in it, and on its
    left a spout that lets the shaft's water out."""
    wall = Wall(0, at(9), HEIGHTS, seed=2)
    vault(wall, *UNDER_HOIST, ring=5)
    stains(wall, [(8, 14, 12, 30), (119, 22, 8, 34), (70, 22, 7, 8)])
    drain(wall, 14, 8, 12, 4)
    overgrown(wall, *UNDER_HOIST, 5, seed=13)

    weathered(wall)
    overcast(wall)
    wet(wall, 4)
    deepened(wall)
    paved(wall, moss=11)

    return wall


# the first of the great vaults, whose ring stands bare where the terrace beside it has washed out
LANTERN_VAULT = (at(16) + 42, 60, 12, 41)


def first_terrace():
    """The stair up from the hoist, a culvert under its landing, the breach, and two great vaults."""
    wall = Wall(at(9), at(25) + 12, HEIGHTS, seed=3)
    base(wall, 8)
    vault(wall, at(13) + 2, 34, 0, 20, ring=5, order=4)
    vault(wall, *LANTERN_VAULT)
    vault(wall, at(21) + 40, 60, 12, 41)
    pilaster(wall, at(20) + 8, at(21) + 2, 12, -56)
    band(wall, at(20) + 9, at(21) + 3, 14, 5, out=3)
    band(wall, at(20) + 9, at(21) + 3, -8, 4, out=4)
    stair(wall, at(10) - 4, at(11) + 4)
    breached(wall, at(15), at(17), LANTERN_VAULT)
    stains(wall, [(at(12) + 12, 40, 9, 34), (at(17) - 2, 50, 9, 54), (at(21) - 4, 54, 11, 40), (at(24), 50, 8, 26)])
    moss(wall, [(at(20) + 12, 14, 7, 5), (at(21) + 2, 14, 4, 8)])
    dead_drain(wall, 345, 6, 32, 8)
    overgrown(wall, at(13) + 2, 34, 0, 20, 5)
    cracked(wall, (at(21) + 40, 60, 12, 41), 0.3, at(24) + 7)
    moss(wall, [(at(10) + 2, 8, 6, 8), (at(11) + 7, 9, 4, 5)])

    weathered(wall)
    overcast(wall)
    wet(wall)
    deepened(wall)
    paved(wall, moss=2)

    return heaved(banks(wall, at(15), at(17)), at(24), at(25))


def sunk_court():
    """Low wide vaults, half drowned, with a drain's pier between them."""
    wall = Wall(at(35), at(46), HEIGHTS, seed=8)
    vault(wall, at(36) + 34, 58, -6, 22)
    vault(wall, at(41) + 30, 58, -6, 22)
    pilaster(wall, at(39) + 8, at(41) - 6, 30, -56)
    band(wall, at(39) + 9, at(41) - 7, 30, 5, out=3)
    stains(wall, [(at(36), 38, 9, 26), (at(40), 24, 8, 30), (at(44) + 6, 38, 10, 36)])
    moss(wall, [(at(39) + 12, 30, 8, 7), (at(40) + 5, 30, 5, 10)])
    drain(wall, 649, 6, 18, 8)
    slipped_key(wall, (at(36) + 34, 58, -6, 22))
    farther_row(wall, (at(36) + 34, 58, -6, 22), at(36) + 42)
    overgrown(wall, at(41) + 30, 58, -6, 22, seed=8)

    weathered(wall)
    wet(wall)
    deepened(wall)
    paved(wall, gold=0.25, moss=5)

    return wall


def stair_wall():
    """Under the wide stair: a raking wall, one arch in its tall end."""
    wall = Wall(at(45), at(51) + 6, HEIGHTS, seed=11)
    base(wall, 12)
    vault(wall, at(49), 36, 20, 52, gold=0.3)
    stair(wall, at(46) - 4, at(49) + 6, gold=0.4)
    worn(wall, ((at(48), 4, 3), (at(46), 2, 2)), ((at(47), 4),), ((at(47), 9), (at(49), 6), (at(46), 5)))
    stains(wall, [(at(47) + 10, 48, 8, 40), (at(50) + 4, 60, 9, 30)])
    cracked(wall, (at(49), 36, 20, 52), 0.66, at(48) + 1)
    let_in(wall, lotus_block(), at(46) + 6, GROUND - 40)
    moss(wall, [(at(45) + 15, 12, 6, 8), (at(47) + 9, 12, 2, 3)])

    weathered(wall)
    wet(wall)
    deepened(wall)
    paved(wall, gold=0.35, moss=6)

    return wall


# the vault under the terrace's end that has lost its crown: what stands of it on this side is the terrace's,
# its far springing the low way's
FALLEN = (993, 56, 8, 52)


def upper_terrace():
    """The last terrace: a vault, a blind stretch between two buttresses, and its end, where the vault that bore
    it has come down: the walk goes on over it on two courses of brick, their underside in broken steps."""
    wall = Wall(at(51), at(63), HEIGHTS, seed=15)
    base(wall, 8)
    vault(wall, at(53) + 14, 50, 12, 40, gold=0.35)
    pilaster(wall, at(55) + 12, at(57) - 6, 50, -56)
    pilaster(wall, at(58) + 8, at(59) + 5, 50, -56)
    band(wall, at(55) + 12, at(59) + 5, 50, 5, out=2, gold=0.4)
    vault(wall, *FALLEN, gold=0.4)
    opened(wall)
    stains(wall, [(at(57) + 2, 45, 12, 40), (at(52) - 2, 54, 9, 36), (at(59) + 8, 54, 7, 30)])
    moss(wall, [(at(56), 50, 8, 6), (at(58) + 14, 50, 6, 8)])
    drain(wall, 926, 16, 31, 11)

    weathered(wall)
    wet(wall)
    deepened(wall)
    paved(wall, gold=0.4, moss=8)

    return wall


def opened(wall):
    """Past the vault's haunch its ring is gone, and the brick over it up to two courses under the paving."""
    up = GROUND - wall.row
    wander = noise((192, 16), (11, 8), 23)[0][:wall.width][None]
    left = at(60) + 13 + wander * 3
    broken(wall, (wall.x > left) & (up < 46 + 3 * wander - (wall.x > at(62)) * 3), 0.45)
    broken(wall, (wall.x > at(63) - 3 - 3 * wander) & (up < 48), 0.4)
    # the haunch ends on a brick's own end, and no crumb of the ring hangs past it
    wall.solid &= ~((wall.x > at(60) + 18) & (up < 40))
    wall.solid &= ~((wall.x >= at(60)) & (up <= 0))
    # under the last edge stone each course ends where its own brick broke
    short = np.random.default_rng(9).choice((1, 2, 4, 6), wall.course().max() + 1)[wall.course()]
    wall.solid &= ~((wall.x >= at(63) - short) & (up < 57))
    wall.lay((wall.x == at(63) - 1) & (wall.under < 8), np.full(wall.solid.shape, 1.0), PAVING)


def low_way():
    """Under the terrace's end, at the flood: the fallen vault's floor, a lump of it that lies against the
    terrace, a step back up, and what stands of its far pier, the ring still springing from it."""
    end = at(64)
    wall = Wall(at(60), end + 2, [(-99, 16), (at(61), 0), (at(63), 32)], seed=26)
    vault(wall, *FALLEN)
    up = GROUND - wall.row
    wall.solid |= up <= 0
    # its far face is brick ends, some fallen out, each course its own length
    course = wall.course()
    short = np.random.default_rng(4).choice((0, 0, 1, 1, 3), course.max() + 1)[course] * (up < 26)
    wall.solid &= wall.x < end - short
    wall.darken(wall.solid & ~shifted(wall.solid, (0, -1)), 0.5)
    wall.stairs |= wall.x >= at(63)
    wall.lay(wall.solid & (wall.x >= at(63) - 2) & ~shifted(wall.solid, (1, 0)), np.full(wall.solid.shape, 5.6), BRICK)
    moss(wall, [(at(63) + 12, 32, 3, 5)])

    wet(wall, 7)
    deepened(wall)
    paved(wall, moss=12)

    return wall


def last_wall():
    """The court's own wall, another thing than the terraces: of the same great laterite blocks as rise
    behind the lift, between two courses of sandstone, its window walled up in brick long ago."""
    # it starts over the ground's own edge stones, which are of the terraces' brick
    wall = Wall(at(67), at(74), [(-99, 96)], seed=21)
    base(wall, 96, bright=1)
    band(wall, at(67), at(74), 30, 6, gold=0.4)
    quoins(wall, at(67))
    stains(wall, [(at(68) + 12, 86, 14, 48), (at(70), 24, 16, 40)])
    moss(wall, [(at(67) + 13, 30, 5, 3), (at(70) + 9, 30, 9, 4)])
    stains(wall, [(1112, 14, 16, 44)])
    drain(inlay(wall, walled_up(), 1104, 108), 1120, 6, 16, 8)

    weathered(wall)
    wet(wall)
    deepened(wall)
    paved(wall, gold=0.5, moss=9)

    return wall


VAULTS = dict(landing=landing, first=first_terrace, court=sunk_court, stair=stair_wall, upper=upper_terrace, low=low_way,
              last=last_wall)
