"""The fishers' stage out on the water, the first thing beside the raft to step up on: split bamboo on tall
canes, poles for the morning's fish over it (bm_scene_crossing_catch.py), a net hung under it to dry, a
trap; and beside it their great lift net, up out of the water and dripping, in frames."""
import numpy as np

from bm_props_bits import beam, cord
from bm_props_matter import blank, drawn, lay, outlined, painted, put
from bm_props_parts import girt, knot, shaded
from bm_props_wood import bamboo, upright
from bm_scene_crossing_drowned import drowned
from bm_scene_crossing_old_road import WATER
from bm_scene_crossing_parts import aired

# rows over the stage's walk line, how high it stands over the raft's deck, how broad it is
WALK, RISE, WIDE = 30, 32, 48
ROOM = 4
# it stands in the water that many rows nearer than the old road does
NEARER = 3
# how far the morning's haze has taken what the fishers own, the side one steps on, then all that stands or
# hangs behind it: the raft alone is of full honey
PALER, FAR_SIDE = 0.26, 0.5


def mesh(out, tops, foots, left, ink='tarp', light=0.62):
    """A net between two lines given column by column: its threads cross, and one sees through it."""
    for i, (top, foot) in enumerate(zip(tops, foots)):
        for y in range(round(top), round(foot) + 1):
            edge = y >= round(foot) or y == round(top)
            if edge or (i + y) % 4 == 0 or (i - y) % 4 == 0:
                if 0 <= y < out.height and 0 <= left + i < out.width:
                    out.light[y, left + i], out.ink[y, left + i] = light + 0.24 * edge, ink

    return out


TALL = WALK + RISE + WATER + 20
POSTS = ((ROOM + 3, 3), (ROOM + 21, WALK - 5), (ROOM + 41, 8))


def hazed(out, share):
    return aired(painted(outlined(out, but=('rope', 'tarp', 'straw', 'iron', 'water_moat')), 'moat'), share)


def under_the_deck():
    """The far canes, and the net that hangs in two swags off the under side, its floats along it."""
    out = blank(WIDE + ROOM * 2, TALL)
    for x in (ROOM + 13, ROOM + 32):
        put(out, upright(bamboo, 3, TALL - WALK - 4, x, base=0.4), 'bamboo', x, WALK + 4)

    across = np.arange(20)
    mesh(out, np.full(20, WALK + 8), WALK + 12 + 9 * np.sin(across / 19 * np.pi) ** 0.8, ROOM + 6)
    mesh(out, np.full(15, WALK + 8), WALK + 11 + 6 * np.sin(across[:15] / 14 * np.pi) ** 0.8, ROOM + 27)

    return hazed(out, FAR_SIDE)


def stage():
    out, tall, posts = blank(WIDE + ROOM * 2, TALL), TALL, POSTS
    beam(out, (posts[0][0], WALK + 32), (posts[1][0] + 3, WALK + 8), 2.4, 'bamboo', 5, base=0.5)
    beam(out, (posts[2][0] + 3, WALK + 30), (posts[1][0], WALK + 10), 2.4, 'bamboo', 6, base=0.44)
    for x, top in posts:
        put(out, upright(bamboo, 4, tall - top, x + 5, base=0.62), 'bamboo', x, top)

    # two canes under a floor of split ones, their ends of uneven length
    put(out, bamboo(WIDE + 4, 4, 81, base=0.5), 'bamboo', ROOM - 2, WALK + 4)
    put(out, bamboo(WIDE + 1, 3, 82, base=0.74), 'straw', ROOM, WALK)
    put(out, bamboo(WIDE + 6, 3, 83, base=0.6), 'bamboo', ROOM - 3, WALK + 2)
    shaded(out, (ROOM, WALK + 8, ROOM + WIDE, WALK + 11), 0.2)
    for x, _ in posts:
        girt(out, WALK + 5, x - 1, x + 5, thick=2)
        knot(out, x - 1, WALK + 6)

    # where the line of the morning's catch is tied off, twice round the post
    lay(out, drawn(('hhhhh', 'dhhhd', '.dhd.'), dict(h=('rope', 0.92), d=('rope', 0.3))), posts[2][0], 13)

    whole = under_the_deck()
    whole.alpha_composite(hazed(out, PALER))

    return drowned(whole, WALK + RISE + WATER + NEARER, 17)


# the lift net's picture, the row and column its boom turns on, how far the boom reaches out and up
NET, NET_SINK = (104, 116), 14
PIVOT, REACH = (22, 62), (42, -46)
# half as wide as its corners stand apart
HALF = 25
# how it hangs, frame by frame: the boom's tip lower or higher, the bag swung aside, where a drop has got to
SWINGS = ((0, 0, 0), (1, 1, 9), (2, 1, 22), (2, 0, 40), (1, -1, 60), (0, -1, -1))


def lift_net(beat):
    dip, swing, drop = SWINGS[beat]
    out = blank(*NET)
    x, y = PIVOT
    tip = (x + REACH[0], y + REACH[1] + dip)

    # its foot stands in the water beside the stage, its butt is weighed down with a stone
    put(out, upright(bamboo, 4, NET[1] - y + 8, 31, base=0.56), 'bamboo', x - 2, y - 8)
    butt = (x - 11, y + 13 - dip // 2)
    beam(out, butt, tip, 3.4, 'bamboo', 32, base=0.64)
    cord(out, butt, (butt[0], butt[1] + 7))
    lay(out, drawn(('..kkkk..', '.klmmdk.', 'klmmmddk', 'kmmmdddk', '.kddddk.', '..kkkk..'), dict(k=('odd_stone', 0.02), l=('odd_stone', 0.86), m=('odd_stone', 0.66), d=('odd_stone', 0.4))),
        butt[0] - 4, butt[1] + 5)
    knot(out, x - 2, y - 2)

    corners = ((tip[0] - HALF + swing, tip[1] + 21), (tip[0] + HALF + swing, tip[1] + 21))
    # two bent canes hold its corners apart
    for cx, cy in corners:
        for share in np.linspace(0, 1, 60):
            bend = np.sin(share * np.pi) * 6
            px, py = round(tip[0] + (cx - tip[0]) * share), round(tip[1] + 2 + (cy - tip[1] - 2) * share - bend)
            for thick in (0, 1):
                out.light[py + thick, px], out.ink[py + thick, px] = 0.8 - thick * 0.46, 'straw'

    long = corners[1][0] - corners[0][0] + 1
    share = np.linspace(0, 1, long)
    top = corners[0][1] + 5 * np.sin(share * np.pi)
    foot = top + 2 + 15 * np.sin(np.clip(share + swing * 0.03, 0, 1) * np.pi) ** 0.7
    mesh(out, top, foot, corners[0][0], light=0.7)

    low = corners[0][0] + int(foot.argmax())
    if drop >= 0:
        for i, fall in enumerate((drop, drop - 26)):
            row = round(foot.max()) + 1 + fall
            if fall >= 0 and row + 1 < NET[1]:
                out.light[row:row + 2, low + i * 5 - 2], out.ink[row:row + 2, low + i * 5 - 2] = 1.0, 'water_moat'

    return drowned(hazed(out, 0.42), NET[1] - NET_SINK, 23)


def lift_net_frames():
    return [lift_net(beat) for beat in range(len(SWINGS))]
