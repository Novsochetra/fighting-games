"""The four paintings of a zone's ground, toned and cut for Pixelize's tile maker (`chatgpt/ground/cut/`).

    from ts_ground_cut import Ground, write_cuts
    write_cuts(Ground('village', ...))
"""
from dataclasses import dataclass, field

import numpy as np
from PIL import Image

from ts_art import MISSION, cleared, graded
from ts_endless import going_down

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
    # from this painted row on the block is so much darker: bright roots or stones would show where a tile cuts them
    sides_from: int | None = None
    sides: tuple = (1, 1, 1)

    def painted(self, name):
        return Image.open(GROUND / f'{self.name}-{name}.png').convert('RGB')


def level(ground, block):
    top, foot = ground.slab
    for left, right in ground.ends:
        slab = block.crop((left, top, right, foot))
        block.paste(MAGENTA, (left, top, right, top + ground.down))
        block.paste(slab, (left, top + ground.down))

    return block


def with_dark_sides(ground, block):
    if ground.sides_from is None:
        return block
    pixels = np.asarray(block).astype(float)
    part = ((np.arange(len(pixels)) - ground.sides_from) / FADING).clip(0, 1)[:, None, None]
    backdrop = np.abs(pixels - np.array(MAGENTA)).sum(-1) < 90
    darker = pixels * (1 - part + part * np.array(ground.sides))

    return Image.fromarray(np.where(backdrop[..., None], MAGENTA, darker).round().astype(np.uint8))


def rim_cost(rgb, box, at):
    (left, top, right, foot), (x, y) = box, at
    away = np.abs(rgb[top:foot, left:right] - rgb[y : y + foot - top, x : x + right - left]).sum(-1)

    return away[0].sum() + away[-1].sum() + away[:, 0].sum() + away[:, -1].sum()


def free_places(size, box, finds):
    left, top, right, foot = box
    wide, tall = right - left, foot - top

    return [
        (x, y)
        for x in range(left % SEARCH, size[0] - wide, SEARCH)
        for y in range(top % SEARCH, size[1] - tall, SEARCH)
        if all(x + wide <= a or x >= c or y + tall <= b or y >= d for a, b, c, d in finds)
    ]


def without_finds(ground):
    earth = ground.painted('earth')
    rgb = np.asarray(earth).astype(int).copy()
    for box in ground.once:
        left, top, right, foot = box
        x, y = min(free_places(earth.size, box, ground.once), key=lambda at: rim_cost(rgb, box, at))
        rgb[top:foot, left:right] = rgb[y : y + foot - top, x : x + right - left]

    return Image.fromarray(rgb.astype(np.uint8))


def filled(ground, block):
    """the flat dark middle of the block shows at every inner corner of the ground, so the painted inside goes in there"""
    rgb = np.asarray(block).astype(int)
    flat = np.abs(rgb - np.array(ground.flat)).sum(-1) < 40
    deep = np.roll(np.asarray(graded(without_finds(ground), **ground.deep).convert('RGB')), MOVED, (0, 1))

    return Image.fromarray(np.where(flat[..., None], deep, rgb).astype(np.uint8))


def toned(ground, name):
    picture = ground.painted(name)
    if name == 'block':
        picture = filled(ground, with_dark_sides(ground, level(ground, picture)))
    out = Image.new('RGBA', picture.size, MAGENTA)
    out.alpha_composite(graded(cleared(picture), **ground.tones[name]))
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
