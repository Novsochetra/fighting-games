"""The Carved Gallery's pieces (`ga-`): the colonnade with half its corbelled roof, fallen blocks,
the raiders' frame round the panel (whole and in falling parts), their winch, half-crated slabs
and the things of their work.
"""
from bc_art import boxed, graded, trimmed
from bc_ec_common import everything, fire_piece, painted, recoloured, stillness, teal, warm
from bc_ec_lib import blank, cols_of, cut, flipped, given, rows_of, small, stand
from bc_ec_stone import ragged_sides, block, ragged_top

import numpy as np
from PIL import Image

PALE = 150


def buff(picture, saturation=0.66):
    """The ordered stone brought to the gallery's grey-buff."""
    return graded(picture, (0.94, 0.98, 0.95), saturation)


def vault_section(box, scale):
    """A part of the ordered gallery without its plinth; `box` in the cleaned picture's pixels."""
    return small(buff(given('gallery-vault').crop(box), 0.8), scale, 24)


def vault_pieces():
    left = vault_section((0, 0, 234, 134), 0.62)
    whole = vault_section((0, 0, 542, 134), 0.55)

    return {
        'ga-colonnade': stillness(left, behind=True),
        'ga-colonnade-broken': stillness(whole, behind=True),
    }


def pillars():
    post = vault_section((10, 55, 44, 134), 0.72)
    stump = vault_section((255, 102, 290, 134), 0.72)

    return {
        'ga-pillar': stillness(post),
        'ga-pillar-stump': stillness(stump),
        'ga-pillar-broken': stillness(ragged_top(rows_of(post, 44, (22, 40)), 29)),
        **vault_pieces(),
    }


def bay(box, scale, cut=('left', 'right'), seed=4):
    """A part of the ordered fallen bay; `cut` names the sides the box runs through stone, and
    a box that starts below the bay's top is broken there too."""
    part = small(buff(trimmed(given('fallen-bay').crop(box))), scale, 24)
    if box[1]:
        part = ragged_top(part, seed, 7)

    return ragged_sides(part, seed, cut) if cut else part


def blocks():
    return {
        'ga-bay': stillness(bay((0, 0, 536, 175), 0.46, ()), behind=True),
        'ga-bay-left': stillness(bay((0, 60, 200, 175), 0.55, ('right',))),
        'ga-bay-right': stillness(bay((300, 0, 536, 175), 0.5, ('left',)), behind=True),
        'ga-heap-roof': stillness(bay((0, 120, 120, 175), 0.62, ('right',), 6)),
        'ga-heap-slant': stillness(bay((206, 92, 366, 175), 0.55, seed=9)),
        'ga-heap-gable': stillness(bay((404, 104, 536, 175), 0.55, ('left',), 11)),
        'ga-heap-small': stillness(bay((104, 130, 205, 175), 0.6, seed=2)),
        'ga-block': stillness(block(24, 16, 'gallery', 5)),
        'ga-block-b': stillness(block(17, 12, 'gallery', 6)),
    }


POST = 44


def frame_picture():
    """The ordered frame's two pairs of posts and top beam, opened wide enough for the panel: its
    lower beam and ropes, which would cross the holy figure, are cut away."""
    whole = small(given('panel-frame').crop((0, 0, 268, 228)), 0.62, 24)
    values = np.asarray(whole).copy()
    # the posts' carved feet are wider than the posts, so they keep their own columns
    values[34:116, 36:whole.width - 36] = 0
    opened = Image.fromarray(values)

    return cols_of(opened, 196, (whole.width // 2 - 12, whole.width // 2 + 12))


def upright(whole, left):
    """One pair of posts, without the flecks of rope and pulley its box catches."""
    cut = whole.crop((left, 0, left + POST, whole.height))

    return max(boxed(cut), key=lambda item: item[1].width * item[1].height)[1]


def fallen_frame(whole):
    post = upright(whole, 0).transpose(Image.ROTATE_90)
    other = post.transpose(Image.FLIP_LEFT_RIGHT)
    beam = whole.crop((30, 0, 130, 30))
    canvas = blank(190, 46)
    stand(canvas, post.crop(post.getbbox()), 0, 46)
    stand(canvas, other.crop(other.getbbox()), 62, 46)
    stand(canvas, tipped(beam.crop(beam.getbbox()), 9), 46, 34)

    return canvas.crop(canvas.getbbox())


def frame_parts():
    whole = frame_picture()
    post = upright(whole, 0)
    other = np.asarray(upright(whole, whole.width - POST)).copy()
    # half a pulley hangs off the right post's beam end
    other[23:40, :7] = 0
    other = Image.fromarray(other)
    beam = whole.crop((24, 0, whole.width - 24, 34))

    return {
        'ga-frame': stillness(whole, behind=True),
        'ga-frame-post-left': stillness(trimmed(post), behind=True),
        'ga-frame-post-right': stillness(trimmed(other), behind=True),
        'ga-frame-beam': stillness(trimmed(beam)),
        'ga-frame-tipping': stillness(tipped(trimmed(post), -32)),
        'ga-frame-fallen': stillness(fallen_frame(whole)),
    }


def pale_rope(red, green, blue, light):
    return (light > PALE) & (red > blue + 30)


def tipped(picture, degrees):
    turned = picture.rotate(degrees, resample=Image.NEAREST, expand=True)

    return turned.crop(turned.getbbox())


def winch():
    ordered = small(trimmed(given('panel-frame').crop((278, 90, 402, 228))), 0.46, 24)
    broken = small(cut('winch-break', 1), 0.68)

    return {
        'ga-winch': stillness(ordered),
        'ga-winch-broken': stillness(recoloured(broken, [(everything, 'timber'), (pale_rope, 'rope')])),
    }


def raiders():
    crate = recoloured(painted('dress-raiders', 0, 0.78), [(teal, 'gallery')])
    crates = recoloured(painted('dress-raiders', 2, 0.78), [(teal, 'gallery')])
    trestle = painted('hide-gallery', 2, 0.62)
    wagon = recoloured(painted('hide-gallery', 0, 0.55), [(everything, 'timber')])
    pediment = painted('hide-gallery', 1, 0.6, 'gallery')

    return {
        'hide-crates': stillness(crates_cover()),
        'hide-slab': stillness(slab_cover()),
        'ga-wagon': stillness(wagon),
        'ga-pediment': stillness(pediment),
        'ga-lintel-fallen': stillness(painted('hide-gallery-r2', 1, 0.95, 'gallery')),
        'ga-crate-slab': stillness(crate),
        'ga-crate-stack': stillness(crates),
        'ga-slab-trestle': stillness(recoloured(trestle, [(everything, 'timber'), (stone_of, 'gallery')])),
        'ga-tool-rack': stillness(painted('dress-raiders', 4, 0.72)),
        'ga-sledge': stillness(painted('dress-raiders', 6, 0.8)),
        'ga-pulley-coil': stillness(painted('dress-raiders', 9, 0.75)),
        'ga-sack': stillness(painted('dress-raiders', 7, 0.7)),
        'ga-tarp-screen': stillness(painted('dress-raiders', 8, 0.9)),
        'ga-crate': stillness(recoloured(painted('hide-gallery-r2', 0, 0.62), [(everything, 'timber')])),
        'ga-chest': stillness(painted('breakables-tools', 2, 0.52)),
        'ga-saw-bench': stillness(recoloured(painted('breakables-tools', 0, 0.55), [(warm, 'timber')])),
    }


def slab_cover():
    """The plain slab, a course taller and wider so a soldier fits behind it."""
    slab = painted('hide-gallery-r2', 2, 1.0)
    tall = rows_of(slab, 43, (8, slab.height - 8))

    return cols_of(tall, 49, (10, tall.width - 10))


def crates_cover():
    """Two of the raiders' crates and one on top: what a soldier's size man can hide behind."""
    low = recoloured(painted('hide-gallery-r2', 0, 0.66), [(everything, 'timber')])
    canvas = blank(low.width * 2 - 6, low.height * 2 - 2)
    stand(canvas, low, 0, canvas.height)
    stand(canvas, low, low.width - 6, canvas.height)
    stand(canvas, flipped(low), low.width // 2 - 2, canvas.height - low.height + 2)

    return canvas.crop(canvas.getbbox())


def stone_of(red, green, blue, light):
    inside = red * 0
    height = red.shape[0]
    inside[height // 4:height * 3 // 5, red.shape[1] // 4:red.shape[1] * 3 // 4] = 1

    return inside == 1


def small_things():
    lamp = painted('tile-gallery-dress-r2', 6, 0.62)

    return {
        'ga-blade': stillness(painted('tile-gallery-dress-r2', 3, 0.9)),
        'ga-chisels': stillness(painted('tile-gallery-dress-r2', 7, 0.75)),
        'ga-mallet': stillness(painted('tile-gallery-dress-r2', 9, 0.65)),
        'ga-jar': stillness(painted('tile-gallery-dress-r2', 11, 0.65)),
        'ga-rope-peg': stillness(painted('tile-gallery-dress-r2', 13, 0.65)),
        'ga-rope-coil': stillness(painted('tile-gallery-dress', 5, 0.58)),
        'ga-log': stillness(painted('tile-gallery-dress', 9, 0.6)),
        'ga-two-man-saw': stillness(painted('tile-gallery-dress', 3, 0.66)),
        'ga-mat': stillness(painted('tile-gallery-dress', 6, 0.6)),
        'ga-wedges': stillness(painted('tile-gallery-dress', 8, 0.55)),
        'ga-chips': stillness(painted('tile-gallery-dress-r2', 1, 1.0)),
        'ga-sawdust': stillness(painted('tile-gallery-dress-r2', 2, 1.0)),
        'ga-offering': stillness(painted('tile-gallery-dress-r2', 8, 1.0)),
        'ga-incense': stillness(painted('tile-gallery-dress-r2', 10, 0.68)),
        'ga-block-moss': stillness(painted('tile-gallery-dress-r2', 0, 0.8, 'gallery')),
        'ga-lamp': fire_piece(lamp, [(lamp.width - 2, 1)]),
        'ga-rubble': stillness(painted('tile-gallery-dress', 0, 0.62)),
    }


def gallery_pieces():
    return {**pillars(), **blocks(), **frame_parts(), **winch(), **raiders(), **small_things()}
