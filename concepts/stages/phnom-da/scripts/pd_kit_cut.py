"""The Laterite Cut: wet rust-red stone under a lip of orange gravel with a few olive tufts."""
import numpy as np

from pd_kit_atlas import CELL, SCREEN, WALK, lay, stacked
from pd_kit_fringe import hung
from pd_kit_grass import shadow_under, tufts
from pd_kit_matter import LIGHT, calmed, cells, noise, paint, ramp, shaded
from pd_kit_parts import stone_parts
from pd_kit_roots import creepers, threads
from pd_kit_strewn import apart, recoloured

# the faces stand out of the light under a storm: an eighth darker and a little cooler than the gravel
# of the tops, so the lamps' pools and the wet rims are what is bright
STONE = ramp('#260f11', '#3d1512', '#541d14', '#6c2717', '#82331b', '#994220', '#b2572a')
# the gravel of the tops: soaked rust-brown under the storm, and as it is inside a lamp's light
GRAVEL = ramp('#471b14', '#6d2d19', '#914422', '#b05f2f', '#c87c48', '#d8a074')
LAMPLIT = ramp('#5f2113', '#93391a', '#bb5420', '#d9762c', '#ee9a44', '#f8c278')
# the sky on the wettest of its stones
PEWTER = ramp('#77807e', '#98a19d', '#bcc4be')
OLIVE = ramp('#262a14', '#3d431d', '#5a612a', '#7a8038', '#9a9c4a', '#b9b566')
OCHRE = ramp('#271211', '#421b12', '#5e2915', '#7a3818', '#91491f', '#a65b2b', '#bc7540')
ROOT = ramp('#3a1a12', '#5a3020', '#7d4a30', '#9c6a48')
GLINT = ramp('#b4664a', '#d89a7c')
# what hangs under a roof is out of the storm's light: two steps darker than the faces and cooler
UNDER = ramp('#1c0c16', '#2c121c', '#3e1a22', '#522228', '#682c2c', '#7c3830', '#904434')
SHADE = (42, 16, 16)

FILL = dict(base=3.0, joint=0.55, joint_tone=0.6, round=0.9, own=0.4, rough=0.5, broad=0.35)
EDGE = dict(base=3.2, joint_tone=0.6, round=1.0, own=0.3, rough=0.3, edge=0.9, deep=(6, 12), wide=(8, 15), left=1.0, right=1.0, under=1.5, wobble=0.09,
            rows_l=(11, 5, 7, 9), rows_r=(6, 10, 12, 4), corner_rows=dict(l=(10, 6), r=(12, 4), bl=(5, 11), br=(7, 9)))
HANG = dict(FILL, base=3.3, stone=(8, 6), least=7, teeth=[(28, (19, 28), (8, 13)), (28, (13, 19), (6, 10)), (17, (9, 12), (4, 7))],
            fall=1.7, shade=0.2, outline=0.7, blunt=1.7)
SPEC = dict(seed=21, light=(240, 140, 70), glow=34)
# the strip is four screens wide, or the three hollows of the zone, a screen apart, would hang the same
# teeth: `(column of the strip, share of their length)`, the world's own column less 4608
HUNG = 4 * SCREEN
LENGTHS = ((0, 0.9), (100, 1.0), (124, 0.55), (228, 0.6), (244, 1.05), (420, 1.0), (512, 1.15), (624, 1.2), (850, 0.8), (980, 0.75), (1200, 1.0))
# one creeper under the bank and one by the ducks, none where a root or a drip hangs instead
VINES = ((70, 15), (75, 9), (292, 17))
TUFT = dict(blades=(5, 9), tall=(3, 7), spread=1.8, tip=4.6, every=(14, 26))


def gravel(width, seed, ends=''):
    """A bed of small stones, brightest where it breaks over the edge, crumbling down the face."""
    grains = shaded(cells((64, 32), (5, 4), seed, sizes=0.35), dict(base=2.6, joint=0.35, joint_tone=1.0, round=1.0, own=0.6, rough=0.3))
    bed = grains[:, :width].copy()
    random = np.random.default_rng(seed)
    crown = (noise((64, 8), (6, 8), seed + 3)[0][:width] * 0.8 + 0.7).round().astype(int)
    reach = 5 + (noise((64, 8), (5, 8), seed + 4)[0][:width] * 1.8).round().astype(int)
    for x in range(width):
        near = min([99] + [x] * ('l' in ends) + [width - 1 - x] * ('r' in ends))
        drop = max(0, 3 - near)
        top, foot = WALK - max(0, crown[x]) + (drop > 2), WALK + reach[x] + drop * 2
        bed[:top, x] = np.nan
        bed[foot:, x] = np.nan
        bed[top, x] = max(bed[top, x], 4) + random.uniform(-0.3, 0.8)
        bed[foot - 1, x] = min(bed[foot - 1, x], 0.9)
        if 'r' in ends and x > width - 4:
            bed[:, x] = np.minimum(bed[:, x], 3.2) - 0.4 * (x - width + 4)

    return bed


def sky_on(bed, seed):
    """Where the storm's grey lies on the wet crown of the bed: short level runs, most of it left dry."""
    random = np.random.default_rng(seed)
    glint = np.full(bed.shape, np.nan)
    x = int(random.integers(2, 7))
    while x < bed.shape[1] - 4:
        long = int(random.integers(2, 5))
        for column in range(x, min(x + long, bed.shape[1])):
            crown = int(np.argmax(~np.isnan(bed[:, column])))
            glint[crown, column] = 1.4 + (column == x + 1)
            if long > 3 and column < x + 2:
                glint[crown + 2, column + 2] = 0
        x += long + int(random.integers(4, 13))

    return glint


def top(width, seed, ends='', spots=None, lamplit=False):
    bed = calmed(gravel(width, seed, ends))
    art = paint(bed, LAMPLIT) if lamplit else lay(paint(bed, GRAVEL), paint(sky_on(bed, seed + 9), PEWTER))
    plants = np.full((32, width), np.nan)
    tufts(plants, TUFT, seed + 5, wrap=not ends, spots=spots)

    return shadow_under(lay(art, paint(plants, OLIVE)), SHADE)


def tuck(hand, lamplit):
    """The gravel that runs in against a higher face, five pixels of it."""
    bed = top(CELL, 77, '', spots=[], lamplit=lamplit)[WALK:]
    x = np.arange(CELL) if hand == 'l' else CELL - 1 - np.arange(CELL)
    rows = np.arange(CELL)[:, None]
    bed[(rows > 4 - x[None] * 1.3)] = 0

    return bed


def swell(width):
    """How long the teeth hang column by column of the world, eased from one roof to the next."""
    at = np.arange(width)
    lengths = np.interp(at, [column for column, _ in LENGTHS], [share for _, share in LENGTHS])

    return lengths + noise((width, 8), (24, 8), 6)[0][:width] * 0.16


def fringe():
    tones = calmed(hung((HUNG, 28), dict(HANG, swell=swell(HUNG)), 5))
    roots = threads(tones, dict(apart=20, long=(3, 9), tone=2.4), 8)

    vines = creepers((HUNG, 28), dict(tone=3.8, at=VINES), 3)

    return stacked(paint(roots, ROOT), paint(tones, UNDER), paint(vines, OLIVE))


def wet(tones, stones, share, seed):
    """Rain on the stones: a glint of a few pixels along the upper left of one in a few."""
    glint = apart(stones, share, seed)
    lit = stones['place'] @ LIGHT
    rim = (stones['gap'] > 1.2) & (stones['gap'] < 2.2) & (lit > 0.62) & glint[stones['stone']]

    return np.where(rim, np.where(tones > 4.2, 1.0, 0.0), np.nan)


def kit(lamplit=False):
    stones = cells((SCREEN, 128), (13, 10), 3, sizes=0.36, warp=1.8)
    tones = calmed(shaded(stones, FILL))
    fill = lay(recoloured(paint(tones, STONE), stones, OCHRE, tones - 0.45, 0.13, 8), paint(wet(tones, stones, 0.22, 4), GLINT))
    ends = dict(run=(64, 31, '', [6, 9, 31, 47]), left=(CELL, 32, 'l', [9]), right=(CELL, 33, 'r', [5]), one=(CELL, 34, 'lr', [8]))
    tops = {name: top(*each, lamplit) for name, each in ends.items()}
    parts = stone_parts(EDGE, STONE, SHADE, SPEC, tops, dict(TL=tuck('l', lamplit), TR=tuck('r', lamplit)))

    return dict(parts, fill=fill, fringe=fringe())
