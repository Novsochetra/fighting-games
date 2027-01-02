"""The four paintings of a zone's ground, toned and cut for Pixelize's tile maker (`chatgpt/ground/cut/`).

    from pk_ground_cut import Ground, write_cuts
    write_cuts(Ground('village', ...))
"""
from dataclasses import dataclass, field

import numpy as np
from PIL import Image

from pk_art import MISSION, cleared, graded
from pk_cut import less_shine
from pk_endless import going_down

GROUND = MISSION / 'chatgpt/ground'
CUT = GROUND / 'cut'
MAGENTA = (255, 0, 255)
TOP_TALL = 190
TOP_ABOVE = 60
# the tile maker keeps 15 pixels of a long top
TOP_SCALE = 0.62
MARGIN = 40
# a tile of the game is this many painted pixels; the inside holds whole tiles, or it shows a seam where it comes again
WHOLE = 64
# rows over which the block's sides go from the light of its top to their own
FADING = 90
MOVED = (300, 500)
SEARCH = 16
# how far in from its edge a patch may end
RIM = 64


@dataclass(frozen=True)
class Ground:
    name: str
    # the strip of grass is painted beside the block; laid on every slab it would hide them
    straw: tuple
    # the one colour in the middle of the painted block
    flat: tuple
    # where the two long tops begin
    rows: tuple
    # the rows of the underside's painting that hang free
    under: tuple
    tones: dict
    deep: dict
    stones: float = 0.75
    # long ribs or roots under a ledge are cut flat unless they are made this much shorter
    shorter: float = 1
    # finds that would come again on every screen: other stones of the same painting lie over them
    once: list = field(default_factory=list)
    # end slabs painted a little higher than the rest: each is set down, over the dark joint under it
    ends: list = field(default_factory=list)
    slab: tuple = (90, 176)
    down: int = 10
    # the block with a hole, and the ring of stones round that hole: a second rim outside it ends up in every corner tile
    window: tuple | None = None
    ring: tuple | None = None
    # the ring's own floor is painted thinner than the walk; slabs of the block's top lie there, from this spot on
    sill: tuple | None = None
    # large lit stones show as bands where a corner tile ends: in the block the inside is this much smaller
    finer: float = 1
    # slabs painted thinner than the walk leave scraps of it hanging beside them: they get this much taller
    taller: float = 1
    sill_from: tuple | None = None
    # from this painted row on the block is so much darker: bright roots or stones would show where a tile cuts them
    sides_from: int | None = None
    sides: tuple = (1, 1, 1)
    # boxes of the block that the painter filled with more ledges: their lit tops would show in every corner tile
    plain: tuple = ()
    # the brightest a lit edge may be: a white line along all stones looks like plastic
    matte: int = 255

    def painted(self, name):
        return Image.open(GROUND / f'{self.name}-{name}.png').convert('RGB')


def level(ground, block):
    top, foot = ground.slab
    for left, right in ground.ends:
        slab = block.crop((left, top, right, foot))
        block.paste(MAGENTA, (left, top, right, top + ground.down))
        block.paste(slab, (left, top + ground.down))

    return block


def thick_slabs(ground, picture, box):
    left, top, right, foot = box

    return picture.crop(box).resize((right - left, round((foot - top) * ground.taller)), Image.Resampling.NEAREST)


def with_thick_top(ground, block):
    if ground.taller == 1:
        return block
    box = (0, ground.slab[0], ground.straw[0], ground.slab[1])
    slabs = np.asarray(thick_slabs(ground, block, box)).astype(int)
    rgb = np.asarray(block).copy()
    solid = np.abs(slabs - np.array(MAGENTA)).sum(-1) >= 90
    # taller slabs begin lower where their top is uneven: the old rim over them goes
    above = np.arange(len(slabs))[:, None] < np.where(solid.any(0), solid.argmax(0), 0)
    rgb[box[1] : box[1] + len(slabs), : box[2]][above] = MAGENTA
    # the joint under the slabs is dark and wide; only the painted stone goes lower
    rgb[box[1] : box[1] + len(slabs), : box[2]][solid] = slabs[solid]

    return Image.fromarray(rgb.astype(np.uint8))


def with_dark_sides(ground, block):
    if ground.sides_from is None:
        return block
    pixels = np.asarray(block).astype(float)
    part = ((np.arange(len(pixels)) - ground.sides_from) / FADING).clip(0, 1)[:, None, None]
    backdrop = np.abs(pixels - np.array(MAGENTA)).sum(-1) < 90
    darker = pixels * (1 - part + part * np.array(ground.sides))

    return Image.fromarray(np.where(backdrop[..., None], MAGENTA, darker).round().astype(np.uint8))


def free_places(size, box, finds):
    left, top, right, foot = box
    wide, tall = right - left, foot - top

    return [
        (x, y)
        for x in range(left % SEARCH, size[0] - wide, SEARCH)
        for y in range(top % SEARCH, size[1] - tall, SEARCH)
        if all(x + wide <= a or x >= c or y + tall <= b or y >= d for a, b, c, d in finds)
    ]


def cheapest_way(costs):
    """for each row the column where a cut shows least, one step aside at most from row to row"""
    total = costs.astype(float).copy()
    for row in range(1, len(total)):
        before = np.pad(total[row - 1], 1, constant_values=np.inf)
        total[row] += np.minimum(np.minimum(before[:-2], before[1:-1]), before[2:])
    way = [int(total[-1].argmin())]
    for row in range(len(total) - 2, -1, -1):
        first = max(way[-1] - 1, 0)
        way.append(first + int(total[row, first : way[-1] + 2].argmin()))

    return np.array(way[::-1])


def along_joints(away):
    """a patch ends where it is most like what lies under it, so no straight edge runs through a stone"""
    tall, wide = away.shape
    across, down = np.arange(wide)[None], np.arange(tall)[:, None]
    left = cheapest_way(away[:, :RIM])
    right = wide - 1 - cheapest_way(away[:, ::-1][:, :RIM])
    top = cheapest_way(away[:RIM].T)
    foot = tall - 1 - cheapest_way(away[::-1][:RIM].T)

    return (across > left[:, None]) & (across < right[:, None]) & (down > top[None]) & (down < foot[None])


def without_finds(ground):
    earth = ground.painted('earth')
    rgb = np.asarray(earth).astype(int).copy()
    wide = [(max(a - RIM, 0), max(b - RIM, 0), c + RIM, d + RIM) for a, b, c, d in ground.once]
    for box in wide:
        left, top, right, foot = box
        under = rgb[top:foot, left:right].copy()
        ways = []
        for x, y in free_places(earth.size, box, ground.once):
            over = rgb[y : y + foot - top, x : x + right - left]
            away = np.abs(under - over).sum(-1)
            keeps = along_joints(away)
            rim = keeps ^ (keeps & np.roll(keeps, 1, 0) & np.roll(keeps, -1, 0) & np.roll(keeps, 1, 1) & np.roll(keeps, -1, 1))
            ways.append((away[rim].mean(), x, y, keeps))
        _, x, y, keeps = min(ways, key=lambda way: way[:3])
        over = rgb[y : y + foot - top, x : x + right - left].copy()
        rgb[top:foot, left:right] = np.where(keeps[..., None], over, under)

    return Image.fromarray(rgb.astype(np.uint8))


def box_of(shape, box):
    left, top, right, foot = box
    inside_it = np.zeros(shape, bool)
    inside_it[top:foot, left:right] = True

    return inside_it


def filled(ground, block):
    """the flat dark middle of the block shows at every inner corner of the ground, so the painted inside goes in there"""
    rgb = np.asarray(block).astype(int)
    flat = np.abs(rgb - np.array(ground.flat)).sum(-1) < 40
    for box in ground.plain:
        flat |= box_of(flat.shape, box)
    deep = graded(without_finds(ground), **ground.deep).convert('RGB')
    small = deep.resize(tuple(round(side * ground.finer) for side in deep.size), Image.Resampling.BOX)
    times = tuple(-(-whole // side) for whole, side in zip(rgb.shape, (small.height, small.width)))
    deep = np.tile(np.asarray(small), (*times, 1))[: rgb.shape[0], : rgb.shape[1]]
    deep = np.roll(deep, MOVED, (0, 1))

    if ground.window:
        hole = np.abs(rgb - np.array(MAGENTA)).sum(-1) < 90
        flat |= box_of(flat.shape, ground.window) & ~box_of(flat.shape, ground.ring) & ~hole
        beside = box_of(flat.shape, (ground.window[0] - MARGIN, 0, flat.shape[1], flat.shape[0])) & ~box_of(flat.shape, ground.window)
        flat &= ~beside
        rgb[beside] = MAGENTA
        if ground.sill:
            left, top, right, foot = ground.sill_from
            x, y = ground.sill
            # from the painting: the block's own top may be thick by now
            slabs = np.asarray(thick_slabs(ground, ground.painted('block'), ground.sill_from)).astype(int)
            foot = top + len(slabs)
            solid = np.abs(slabs - np.array(MAGENTA)).sum(-1) >= 90
            rgb[y : y + foot - top, x : x + right - left][solid] = slabs[solid]
            flat[y : y + foot - top, x : x + right - left] &= ~solid

    return Image.fromarray(np.where(flat[..., None], deep, rgb).astype(np.uint8))


def toned(ground, name):
    picture = ground.painted(name)
    if name == 'block':
        picture = filled(ground, with_dark_sides(ground, with_thick_top(ground, level(ground, picture))))
    out = Image.new('RGBA', picture.size, MAGENTA)
    out.alpha_composite(less_shine(graded(cleared(picture), **ground.tones[name]), (0, 0, *picture.size), ground.matte))
    out = out.convert('RGB')
    if name == 'block':
        out.paste(MAGENTA, ground.straw)

    return out


def end_to_end(ground, sheet):
    out = Image.new('RGB', (sheet.width * 2, TOP_TALL), MAGENTA)
    for i, top in enumerate(ground.rows):
        out.paste(sheet.crop((0, top - TOP_ABOVE, sheet.width, top - TOP_ABOVE + TOP_TALL)), (i * sheet.width, 0))

    return out.resize(tuple(round(side * TOP_SCALE) for side in out.size), Image.Resampling.BOX)


def hanging(ground, sheet):
    strip = sheet.crop((0, ground.under[0], sheet.width, ground.under[1]))
    free = Image.new('RGB', (strip.width + MARGIN * 2, strip.height + MARGIN * 2), MAGENTA)
    free.paste(strip, (MARGIN, MARGIN))
    if ground.shorter == 1:
        return free

    return free.resize((free.width, round(free.height * ground.shorter)), Image.Resampling.NEAREST)


def inside(ground):
    earth = going_down(graded(without_finds(ground), **ground.tones['earth']).convert('RGB'))

    size = tuple(round(side * ground.stones / WHOLE) * WHOLE for side in earth.size)

    return earth.resize(size, Image.Resampling.NEAREST)


def write_cuts(ground):
    CUT.mkdir(exist_ok=True)
    made = {
        'block': toned(ground, 'block'),
        'top': end_to_end(ground, toned(ground, 'top')),
        'earth': inside(ground),
        'under': hanging(ground, toned(ground, 'under')),
    }
    for name, picture in made.items():
        picture.save(CUT / f'{ground.name}-{name}.png')
        print(ground.name, name, picture.size)
