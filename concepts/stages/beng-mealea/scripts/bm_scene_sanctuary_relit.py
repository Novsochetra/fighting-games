"""Every light of the court, painted onto its own stones step by step on the inks: no wash lies over anything, a dark
line stays dark, and what is turned to the light takes more of it than what is turned away. A lamp's light falls in
rings that go round the form of a stone: flame on what is right by it and looks at it, bronze, the hour's own teal
only warm, and last an edge here and there. The raiders' lamps have a picture each; her light has two of the whole court, one with it to the left of everything and one with it
to the right, and the game shows as much of them as she is near (src/render/fighters/ap-lit-court.js).

Made from the empty court as the game lays it. After anything in it moves or is redrawn, with a dev server up:
    node bm_scene_sanctuary_shot.mjs ../sheets && python bm_scene_sanctuary.py lights
"""
import numpy as np
from PIL import Image

from bm_art import without_specks
from bm_inks import LAMPLIT
from bm_kit_heap_light import patchy
from bm_kit_matter import ramp
from bm_scene_sanctuary_seen import (
    HOIST_AT, ROAD, TALL, WIDE, behind, coloured, deck, faces, facing, far_in, places, play, relief, standing, stones, under_floor,
)
from bm_scene_sanctuary_sling import CLEAR, RING_ROW

# a lamp's picture is this much to either side of its flame, and its light reaches so far
HALF, REACH = (44, 38), 37
# the gate's own is what the whole road was walked for: it lights the porch, the carving over it and the great fig
GATE_HALF, GATE_REACH = (72, 62), 66
# farther out a stone is itself and only warm: never darker than it was, its lighter faces bronze and gold, its darker
# ones hardly turned, and in the last ring all of it nearly the hour's own
WARMED = ramp('#1d312f', '#35453b', '#5f603f', '#927d42', '#c09a4e', '#e2bd6a', '#f6dd9a', '#fff1cd')
LAST = ramp('#16333a', '#25504f', '#40705f', '#6f8d63', '#a6ac70', '#d0c88c', '#ebe4b2', '#f9f4d4')
# where each of the four ends, in pixels from the flame of one of the raiders' lamps
RINGS = (15.5, 24, 32, 39)
EDGES = ramp('#3a4336', '#5c5a3c', '#8a6f40', '#b08a4e', '#cda766')
HERS = ramp('#17505c', '#1f6d78', '#36929a', '#66bcb9', '#a0dccd', '#d2f4e2', '#f2fff0')


def painted(steps, colours, shown):
    out = np.zeros((*steps.shape, 4))
    out[..., :3] = colours[np.clip(steps.round().astype(int), 0, len(colours) - 1)]
    out[..., 3] = 255
    out[~shown] = 0

    return out


def as_stones_end(far, flame, left, top):
    """How far from the light each pixel is, mostly by itself and a little as its whole stone is: so a ring bends along
    the joints and is no disc."""
    labels, across, down, sizes = stones()
    whole = np.hypot(across - flame[0], (down - (ROAD - flame[1])) * 1.08)
    height, width = far.shape
    y, x = np.mgrid[top:top + height, left:left + width]
    there = (y >= 0) & (y < TALL) & (x >= 0) & (x < WIDE)
    name = np.where(there, labels[np.clip(y, 0, TALL - 1), np.clip(x, 0, WIDE - 1)], 0)
    # a long stone is lit by its near end alone
    share = np.where(name > 0, np.clip(60 / sizes[name], 0, 0.22), 0)

    return far * (1 - share) + whole[name] * share


def box_round(left, top, half, far):
    """The court round a lamp, as wide as its picture, with nothing where the screen ends."""
    whole = np.zeros((TALL + 200, WIDE + 200, 4))
    whole[100:100 + TALL, 100:100 + WIDE] = standing() if far else play()
    if far:
        trees = whole[100:100 + TALL, 100:100 + WIDE]
        bare = play()[..., 3] == 0
        trees[bare] = behind()[bare]

    return whole[top + 100:top + 100 + 2 * half[1], left + 100:left + 100 + 2 * half[0]]


def lamplit(flame, half=HALF, reach=REACH, beat=0, on_deck=False):
    """Amber, warm stone, and past that only the edges that look at the flame. On its other `beat` the flame is lower,
    and all three draw in. What is carved keeps every line it has: a tone goes up its own step, never onto one."""
    left, top = flame[0] - half[0], ROAD - flame[1] - half[1]
    far = half is GATE_HALF
    box = box_round(left, top, half, far)
    y, x = np.mgrid[-half[1]:half[1], -half[0]:half[0]] + 0.5
    ragged = patchy((2 * half[0], 2 * half[1]), (7, 6), sum(flame) + beat) * 1.3 + beat * 1.2
    turned = facing(box, x, y)
    # what looks at the flame is as good as nearer to it, and what looks away is farther
    off = (as_stones_end(np.hypot(x, y * 1.08), flame, left, top) + ragged) * REACH / reach - turned * 3.4

    face, steps = faces(box)
    carved = 3 + (steps - 3) * 1.25 + relief(steps, face) * 0.9
    amber, warm, last, edge = (off < end for end in RINGS)
    # timber far off a flame's own bowl is only warm: amber on a whole post is a painted board
    amber &= not on_deck
    # a face in the shade of its own stone is bronze even there: flame on it would be rust
    amber &= (carved + turned > 1.9) | (off < 5)

    out = painted(carved + 1.0 + np.clip(1 - off / RINGS[0], 0, 1) * 1.7 + turned * 0.9, LAMPLIT, face & amber)
    out += painted(carved + 0.6 + turned * 0.9, WARMED, face & warm & ~amber)
    out += painted(steps + relief(steps, face) * 0.5 + 0.25 + np.maximum(turned, 0) * 0.9, LAST, face & last & ~warm)
    out += painted(3.4 - (off - RINGS[2]) / 3, EDGES, face & edge & ~last & (turned > 0.55))

    # cloth, wood and gold are only brighter
    own = face & coloured(box) & last
    warmer = np.clip(box[..., :3] * np.where(amber, 1.42, 1.2)[..., None] + (26, 8, -14), 0, 255)
    # bronze gone green is bronze again there: nothing a flame lights is lime
    warmer[..., 1] = np.where(warmer[..., 1] > warmer[..., 0], warmer[..., 0] * 0.92, warmer[..., 1])
    out[own, :3] = warmer[own]

    out[far_in(left, top, half)] = 0
    aboard = deck()[top + 100:top + 100 + 2 * half[1], left + 100:left + 100 + 2 * half[0]]
    out[aboard != on_deck] = 0
    if flame[1] > 0:
        out[under_floor(left, top, half)] = 0

    return without_specks(Image.fromarray(out.round().astype(np.uint8)), 3)


def hers(side):
    """The whole court as her light finds it from that side (-1: she is to the left), and a little of the trees and
    the heap behind. The lines of what stands in it and its deepest shade are there as they are: laid down with the rest
    they stay dark in all that shines about her."""
    out = np.zeros((TALL, WIDE, 4))
    y, x = np.mgrid[:TALL, :WIDE]
    for pixels, more, cover in ((behind(), -0.7, 0.5), (standing(), 0.35, 1)):
        turned = facing(pixels, np.full(x.shape, -side * 1.0), np.full(x.shape, 0.55))
        face, steps = faces(pixels)
        shown = face & (steps + turned > 0.9)
        lit = painted(steps + more + turned * 0.95, HERS, shown)
        own = shown & coloured(pixels)
        lit[own, :3] = np.clip(pixels[own][:, :3] * 1.25 + (0, 16, 24), 0, 255)
        lit[..., 3] *= cover
        out = np.where(shown[..., None], lit, out)

    dark = (standing()[..., 3] > 0) & (out[..., 3] < 255)
    out[dark] = standing()[dark]
    left, top, right, foot = SLING
    out[top:foot, left:right] = 0

    return Image.fromarray(out.round().astype(np.uint8))


# what still swings in the hoist (bm_scene_sanctuary_sling.py): a picture of it would lie still over it
SLING = (HOIST_AT[0] + CLEAR[0], HOIST_AT[1] + CLEAR[1], HOIST_AT[0] + CLEAR[2], HOIST_AT[1] + RING_ROW)

# the one that stands highest: the pier it stands on is far under its flame, and has its light down its face
HIGH, HIGH_REACH = 4, 50


def lights():
    flames = [*places()['lamps'], places()['gate']]
    names = [*range(len(flames) - 1), 'gate']
    round_of = lambda name: (GATE_HALF, GATE_REACH) if name == 'gate' else (HALF, HIGH_REACH if name == HIGH else REACH)
    lamps = {f'fx/heap-lit-{name}-{beat}': (lambda flame=flame, name=name, beat=beat: lamplit(flame, *round_of(name), beat))
             for name, flame in zip(names, flames) for beat in (0, 1)}

    lamps.update({f'fx/heap-lit-hoist-{beat}': (lambda beat=beat: lamplit(flames[0], beat=beat, on_deck=True)) for beat in (0, 1)})

    return {**lamps, 'fx/heap-hers-left': lambda: hers(-1), 'fx/heap-hers-right': lambda: hers(1)}
