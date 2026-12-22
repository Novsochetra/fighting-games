"""The fall from the Fig Ruin into the Dig (sp_rides.py runs it): the way down out of the cellar under its floor
(sp_zone_fig_floor.py), the shaft of brick, roots and earth he drops down, and what falls and hangs in front of
him.
"""
import numpy as np
from PIL import Image

import sp_art as art
import sp_ride_walls as walls
from sp_ride_diggings import FLAMES, MAKERS, diggings
from sp_ride_fall_candle import candlelit
from sp_ride_fall_cuts import CUTS
from sp_ride_fall_hole import fall_hole_shaft
from sp_ride_fall_room import tool_drift
from sp_ride_fall_roots import rooted
from sp_ride_front import ledge
from sp_ride_landing import landing, tapered
from sp_ride_seam import seamed
from sp_zone_dig_piers import laterite
from sp_zone_fig_fall import side_chunks
from sp_zone_fig_follow_light import follow_light

BACK = 'backdrops/sambor-prei-kuk'


def cut(name, box, leaves=True):
    picture = art.keyed(name, box, leaves)

    return picture.crop(picture.getbbox())


def tiled(image, width, height, shift=0):
    out = Image.new('RGBA', (width, height))
    for i, y in enumerate(range(0, height, image.height)):
        for x in range(-(i * shift % image.width), width, image.width):
            out.paste(image, (x, y))

    return out


def shaded(image, light, sat=1.0):
    values = np.asarray(image).astype(float).copy()
    grey = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] = (grey + (values[..., :3] - grey) * sat) * np.asarray(light)

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def snapped_box(name, box):
    values, columns, rows = art.snapped(name)
    inner = values[art.inside(rows, box[1], box[3]), art.inside(columns, box[0], box[2])]

    return Image.fromarray(np.dstack([inner, np.full(inner.shape[:2], 255, np.uint8)]), 'RGBA')


def finish(image, colours=32):
    return art.onto(image, art.palette_of([image], colours))


def brick(width, height, light=1.0):
    # the very brick the Fig Ruin's ground is laid from, so the way down goes on out of it
    fill = Image.open(art.GAME / BACK / 'fill-sp-fig.png').convert('RGB')
    out = Image.new('RGB', (width, height))
    for y in range(0, height, fill.height):
        for x in range(0, width, fill.width):
            out.paste(fill, (x, y))

    return np.asarray(out) * light


NAILED = (32, 476)
# what he passes in the earth: (its kind, its left side, its top row, its size)
PASSED = [
    ('burst', 264, 398), ('root', 330, 140, 488), ('footing', 238, 136, 60, 234, 3), ('footing', 32, 136, 30, 174, 5), ('strands', 176, 262, 26, 66, 3),
    ('fallen', 128, 330, 84, 64), ('kept', 10, 382), ('strands', 96, 456, 26, 58, 9),
    ('tools', 226, 478, 92, 68), ('nailed', NAILED[0], NAILED[1]), ('strands', 300, 470, 22, 60, 12), ('stolen', 112, 562),
    ('jars', 196, 588, 78, 60),
]


MAKERS.update(CUTS, tools=tool_drift)
FLAMES['tools'] = FLAMES['drift']


def in_its_colours(image, seen):
    # a cut changed, the shaft keeps the colours it has, its wells their own: found anew, every stone of it would shift
    has = np.asarray(Image.open(art.GAME / BACK / 'fall-shaft.png').convert('RGB'))
    lit_later = np.zeros(seen.shape, bool)
    lit_later[NAILED[1]:NAILED[1] + 92, NAILED[0]:NAILED[0] + 128] = True
    out = image.copy()
    for part in (seen, ~seen):
        colours = np.unique(has[part & ~lit_later], axis=0).astype(float)
        out.paste(art.onto(image, colours), mask=Image.fromarray(part))

    return out


def fall_shaft():
    # the brick the figs broke, the laterite it stands on, broken off below, and the earth under both,
    # with the temple's footings and the raiders' work in it
    light = walls.shade_map(684, middle=170, top=0.84, foot=0.72, edge=0.7)

    # laid across and down so that its last row lies on the Dig's first
    shift = (7512 % 512, -684 % 256)
    footings = [(laterite(walls.WIDTH, 132, 9), 132)]
    raw = brick(walls.WIDTH, 208)
    brickwork, _ = diggings(684, [], shift=shift, light=light, under=[(walls.opaque(raw), 0)])

    out, lit = diggings(684, PASSED, shift=shift, light=light, under=footings)
    bare, _ = diggings(684, [], shift=shift, light=light, under=footings)
    out = Image.fromarray(tapered(out, bare, 358, (520, 612)), 'RGBA')

    # the root that comes out from behind the brick, then the brick, then the roots down its face
    rooted(out, [(1, 214, 130, 128)])
    out, bare = (seamed(picture, brickwork, raw, light) for picture in (out, bare))
    rooted(out, [(0, 24, 0, 236), (3, 316, 0, 150)])
    pieces = (np.asarray(out) != np.asarray(bare)).any(axis=2)
    print('fall lamps', lit)

    return candlelit(in_its_colours(*landing(follow_light(out), pieces)), NAILED)


def fall_roots():
    # ledges of the shaft's own earth close in front, down both sides, creepers over their lips and further down
    # bare roots, so the way between stays clear
    out = Image.new('RGBA', (384, 684))
    for i, y in enumerate((14, 112, 230, 334, 446)):
        near = ledge(41 + i, leaves=i < 3)
        near = Image.fromarray(np.clip(near[:, ::-1] if i % 2 else near, 0, 255).round().astype(np.uint8), 'RGBA')
        out.alpha_composite(near, (384 - near.width if i % 2 else 0, y))

    return finish(out, 24)


def fall_debris():
    chunks = side_chunks()
    out = Image.new('RGBA', (384, 300))
    spots = [(30, 20), (120, 74), (250, 36), (330, 120), (70, 170), (190, 214), (290, 232), (18, 250), (236, 130), (352, 10), (150, 8), (110, 262)]
    for i, (x, y) in enumerate(spots):
        chunk = chunks[i % len(chunks)]
        if i % 3 == 2:
            chunk = chunk.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

        out.alpha_composite(chunk, (min(x, 384 - chunk.width), min(y, 300 - chunk.height)))

    return finish(out, 16)


def main():
    art.save(fall_shaft(), f'{BACK}/fall-shaft.png', 112)
    art.save(finish(fall_hole_shaft(), 24), f'{BACK}/fall-hole-shaft.png')
    art.save(fall_roots(), f'{BACK}/fall-roots.png')
    art.save(fall_debris(), f'{BACK}/fall-debris.png')
