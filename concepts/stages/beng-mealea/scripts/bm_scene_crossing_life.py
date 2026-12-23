"""Who else is out on the water: a kingfisher no bigger than a fist, one who gathers lotus in a canoe; and
what sways or rocks there."""
import numpy as np
from PIL import Image

from bm_inks import BAMBOO, CLAY, INDIGO, LOTUS, MARIGOLD, OLD_TIMBER, OUTLINE, STRAW, in_light
from bm_scene_crossing_parts import RAMPS, WATERS, aired, parts_of, picture

KINGFISHER_INKS = dict(
    k=OUTLINE['moat'], u=in_light(INDIGO, 'moat')[2], U=in_light(INDIGO, 'moat')[4], o=MARIGOLD[2], O=MARIGOLD[3], w=LOTUS[5],
)
KINGFISHERS = (
    ('..uuu.....', '.uUuukkkk.', '.uwooO....', '.uuUwo....', 'uUuuoO....', '.uuuoo....', '..uuo.....', '..uk.k....', '.uu.......', '.u........'),
    ('..........', '..uuu.....', '.uUuukkkk.', '.uwooO....', 'uUuUwoO...', '.uuuooo...', '..uuoo....', '..uk.k....', '..uu......', '...u......'),
    ('...uuu....', 'kkkkuuUu..', '...Oowwu..', '...owUuu..', '...OouuUu.', '...oouuu..', '....ouu...', '...k.ku...', '......uu..', '.......u..'),
)

# one who lives by the moat, off with her morning's lotus: a straw hat, a low canoe, white flowers in it
ROWER_INKS = dict(
    h=in_light(STRAW, 'moat')[5], H=in_light(STRAW, 'moat')[3], s=in_light(CLAY, 'moat')[3], i=in_light(INDIGO, 'moat')[3],
    I=in_light(INDIGO, 'moat')[2], p=in_light(BAMBOO, 'moat')[4], t=in_light(OLD_TIMBER, 'moat')[3], T=in_light(OLD_TIMBER, 'moat')[1],
    w=LOTUS[5], l=RAMPS['leaf'][3], c=WATERS[6], d=WATERS[1],
)
ROWER_HEAD = ('.........h..............', '.......hhhHH............', '.....hhhhhHHHH..........')
ROWER_HULL = ('t...wl.wIIIII.....lw..tt', '.tttttttttttttttttttttt.', '..TTTTTTTTTTTTTTTTTTT...', '.cc.dddccdddddccdddcc.c.')
ROWER_ARMS = (
    ('........sssp............', '.......iiisp............', '......iiiissp...........', '......iiii..p...........', '......iiii...p..........'),
    ('........ssspp...........', '.......iiiis.p..........', '......iiiisss.p.........', '......iiii.....p........', '......iiii......p.......'),
    ('........sss.............', '.......iiiisspp.........', '......iiiiss...pp.......', '......iiii.......p......', '......iiii..............'),
    ('........sssp............', '.......iiisp............', '......iiiisp............', '......iiii.p............', '......iiii..p...........'),
)


def rower_frames():
    return [aired(grid((*ROWER_HEAD, *arms, *ROWER_HULL), ROWER_INKS), 0.08) for arms in ROWER_ARMS]


def grid(rows, inks, size=None):
    wide, tall = size or (max(map(len, rows)), len(rows))
    rgb, solid = np.zeros((tall, wide, 3)), np.zeros((tall, wide), bool)
    for y, row in enumerate(rows, tall - len(rows)):
        for x, mark in enumerate(row):
            if mark != '.':
                rgb[y, x], solid[y, x] = inks[mark], True

    return picture(rgb, solid)


def kingfisher_frames():
    return [grid(rows, KINGFISHER_INKS) for rows in KINGFISHERS]


def swayed(image, water, lean, dip=0, seed=0):
    """What stands over the row `water` bent by `lean` px at its top and set `dip` rows down into it; its
    reflection under that row wavers the other way."""
    rgb, solid = parts_of(image)
    out, seen = np.zeros_like(rgb), np.zeros_like(solid)
    column = np.arange(image.width)
    for y in range(image.height):
        source = y - dip if y < water else y
        if source < 0:
            continue

        up = (water - source) / max(1, water)
        shift = round(lean * up ** 1.3) if y < water else round(-0.6 * lean * np.sin((y - water) * 1.2 + seed))
        from_ = column - shift
        inside = (from_ >= 0) & (from_ < image.width)
        out[y] = rgb[source, from_.clip(0, image.width - 1)]
        seen[y] = solid[source, from_.clip(0, image.width - 1)] & inside

    return picture(out, seen)


def on_water(image, water, reach, seed=0):
    """Its frames: four it sways through in the air, then four it rocks through on the raft's waves."""
    wide = Image.new('RGBA', (image.width + 6, image.height))
    wide.paste(image, (3, 0))
    calm = [(0, 0), (reach / 2, 0), (reach, 0), (reach / 2, 0)]
    rocked = [(-reach, 1), (0, 0), (reach + 1, 1), (0, 2)]

    return [swayed(wide, water, lean, dip, seed) for lean, dip in (*calm, *rocked)]
