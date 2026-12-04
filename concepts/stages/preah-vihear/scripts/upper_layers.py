"""The layers of the three zones above the cliff (build spec 3.2, 4.2, 6.2): the Gate Stairs, the
Naga Causeway and the Cliff Edge, from far to front, each standing as the spec's table says.
"""
import numpy as np
from PIL import Image

from backdrops import (
    EDGE_RIM, FAR_WIDTH, FOOT_BASE, FRONT_BASE, NEAR_BASE, RIM, far_band, grounded, laid, scaled_to, solid_only, valleys,
)
from kit_paint import mapped
from ramps import toward_ramps
from pv_cut import (
    array, best_period, despeckled, faded_ends, fold, hazed, keyed, picture, resized, rim_lit, standing_pieces, strip,
    trimmed,
)

# the near layer of the stairs: the great stair drawn as a diagonal, this many world pixels a
# painting pixel
RUN_SCALE = 0.2
CLOUD_ROWS = 80
# the causeway's far ridge as a low band: its scale against the other far layers, and the row its
# foot stands on, so its skyline falls between rows 92 and 128 once it is drawn 50 rows higher
CAUSEWAY_FAR_SCALE = 0.6
CAUSEWAY_FAR_BASE = 250
# the two dark pillars of the first gate pass before the fight at parallax 1.2: one copy as wide
# as the zone's drift at that speed, so it never repeats, each pillar where it crosses the middle
# of the screen as the camera centres on the zone's offsets 342 and 522 (the layer starts on the
# screen's left at the zone's left wall, the basket bringing the heroes in there)
PILLARS_WIDTH = 1800
PILLARS = (372, 588)


def stair_run(name):
    run = trimmed(despeckled(solid_only(keyed(name)), 400))

    return resized(run, RUN_SCALE)


def stairs_near():
    # P1: the great stair as one diagonal behind the second flight, hazed so it stays mid-tone
    run = stair_run('pv-tile-stairs-run-up-b')
    layer = strip(900, [(run, 280, NEAR_BASE)])
    layer = hazed(layer, 0.4, (244, 184, 120), ground=0.1, from_row=NEAR_BASE - run.height, to_row=200)

    return fold(faded_ends(layer, 24), 48)


def stairs_layers():
    mid = scaled_to(valleys(keyed('pv-stairs-mid'), 4), 96)
    front = standing_pieces('pv-stairs-front', ground_rows=60, join=0)
    bough, low = front[0], scaled_to([front[2], *valleys(front[3], 3)], 28)
    bough = olive_leaves(despeckled(trimmed(resized(bough, 0.2 * 2 / 3)), 6))
    pillars = scaled_to([piece for piece in standing_pieces('pv-gate-pillars-front', ground_rows=10, join=0)[:2]], 260)
    pillars = [rim_lit(mapped(trimmed(resized(pillar, 16 / pillar.width)), ['#1c2333', '#2a3550']), RIM, ring=0) for pillar in pillars]
    # two low pieces a copy, whole and small, so one at most breaks the bottom edge of a screen
    flipped = [piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT) for piece in (low[1], low[3])]
    # clear of the spot the basket lands on (the zone's first 160 px)
    lows = [(low[0], 240), (flipped[1], 640)]
    front_layer = laid(900, lows, FRONT_BASE, 'stairs', 0.0, 0.0, 40, 0, RIM)
    front_layer.alpha_composite(bough, (8, 0))
    front_layer = fold(front_layer, 40)

    return {
        'stairs-far': far_band('pv-stairs-far', 'stairs'),
        'stairs-mid': laid(760, [(mid[0], 10), (mid[1], 200), (mid[2], 380), (mid[3], 580)], FOOT_BASE, 'stairs', 0.38),
        'stairs-front': front_layer,
        'stairs-pillars': fold(strip(PILLARS_WIDTH, [(pillars[0], PILLARS[0], 215), (pillars[1], PILLARS[1], 215)]), 32),
    }


def causeway_far():
    # a low band: the painting's distant hills and the stepped ridge at 0.6 of the far scale, the
    # upper temple's gallery small at its right end, the hills on its left laid again mirrored so
    # one copy spans the zone's drift; its skyline is the painting's own
    land = trimmed(grounded(despeckled(solid_only(keyed('pv-causeway-far')), 600)))
    band = resized(land, CAUSEWAY_FAR_SCALE * FAR_WIDTH / land.width)
    hills = band.crop((0, 0, band.width // 2, band.height)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    unmirrored = hills.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    width = hills.width * 2 + band.width
    layer = strip(width, [
        (unmirrored, 0, CAUSEWAY_FAR_BASE),
        (hills, hills.width, CAUSEWAY_FAR_BASE),
        (band, hills.width * 2, CAUSEWAY_FAR_BASE),
    ])
    layer = hazed(layer, 0.35, (244, 184, 120), ground=0.3, from_row=150, to_row=216)

    return toward_ramps(fold(faded_ends(layer, 24), 48), 0.2)


def olive_leaves(image):
    # green leaves go to dry olive by their light; white flowers stay
    values = array(image)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    leaf = (green > red + 10) & (green > blue + 10) & (values[..., 3] > 0)
    light = values[..., :3].mean(axis=2)
    values[leaf & (light >= 90), :3] = (122, 116, 52)
    values[leaf & (light < 90), :3] = (92, 90, 44)

    return picture(values)


def causeway_layers():
    mid = scaled_to(standing_pieces('pv-causeway-mid', ground_rows=20, join=1), 98)
    near = scaled_to(standing_pieces('pv-causeway-near', ground_rows=12, join=1), 86)
    front = scaled_to(standing_pieces('pv-causeway-front', ground_rows=40, join=1), 28)
    far = causeway_far()

    return {
        'causeway-far': far,
        'causeway-mid': laid(940, [(mid[0], 40), (mid[1], 330), (mid[2], 520), (mid[3], 700)], FOOT_BASE, 'causeway', 0.4),
        'causeway-near': laid(960, [
            (near[1], 20), (near[2], 190), (near[3], 210), (near[6], 380), (near[4], 580), (near[5], 600), (near[0], 790),
        ], NEAR_BASE, 'causeway', 0.2),
        'causeway-front': laid(640, [(front[0], 20), (front[2], 360)], FRONT_BASE, 'causeway', 0.0, 0.0, 40, 0, RIM),
    }


def cloud_band(name, haze):
    sea = trimmed(despeckled(solid_only(keyed(name)), 400))
    small = resized(sea, CLOUD_ROWS / sea.height)
    left, right = best_period(small, range(1, 40), range(small.width - 40, small.width), small.width - 80)
    unit = small.crop((left, 0, right, small.height))
    unit = unit.resize((504, CLOUD_ROWS), Image.Resampling.NEAREST)
    # a layer is as tall as the view: the clouds lie along its foot
    layer = Image.new('RGBA', (504, 216))
    layer.alpha_composite(unit, (0, 216 - CLOUD_ROWS))

    return fold(hazed(layer, haze, (246, 200, 144)), 40)


def edge_layers():
    front = scaled_to(valleys(keyed('pv-edge-front'), 4), 26)

    return {
        'clouds-far': cloud_band('pv-clouds-sea', 0.3),
        'clouds-near': cloud_band('pv-clouds-sea-b', 0.0),
        'edge-front': laid(384, [(front[2], 130)], FRONT_BASE, 'edge', 0.0, 0.0, 40, 0, EDGE_RIM),
    }


def layers():
    return {**stairs_layers(), **causeway_layers(), **edge_layers()}

