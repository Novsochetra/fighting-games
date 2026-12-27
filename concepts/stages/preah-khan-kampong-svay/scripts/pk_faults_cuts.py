"""Straight cuts: a line of 8 px or more where stones, joints and texture all end though they plainly go on."""
import numpy as np

from pk_faults_lib import box_sum
from pk_faults_picture import STEP, bridged, ended_joints, upright
from pk_faults_seams import long_cuts

SHORTEST = 8
LEVEL = 12
MASONRY = ('seam', 'wall', 'crown', 'face', 'back', 'kerb', 'ledge')


def _outlined_round(picture):
    """how much of the outline of what stands within 24 px is dark: whether the pieces here are drawn with one"""
    solid, size = picture.solid, 49
    edge = np.zeros(solid.shape, dtype=bool)
    for axis in (0, 1):
        for step in (1, -1):
            edge |= solid & ~np.roll(solid, step, axis)
    pad = size // 2
    edges = box_sum(np.pad(edge, pad), size, size)
    return box_sum(np.pad(edge & picture.dark, pad), size, size) / np.maximum(edges, 1)


def bare_edges(picture, shortest):
    """edges on the air with no outline where all the edges round them have one"""
    solid, light = picture.solid, picture.light
    outlined = _outlined_round(picture)
    padded = np.pad(solid, ((0, 0), (1, 1)))
    found = []
    for side, beyond in ((1, padded[:, 2:]), (-1, padded[:, :-2])):
        for x, top, bottom in upright(solid & ~beyond, shortest):
            rows = slice(top, bottom)
            inner = [x - side * i for i in range(2, 10) if 0 <= x - side * i < solid.shape[1]]
            if not inner or not 0 < x < solid.shape[1] - 1 or solid[rows][:, inner].all(axis=1).mean() <= 0.8:
                continue
            tone = light[rows, x].mean() / max(1, light[rows][:, inner].mean())
            if picture.dark[rows, x].mean() < 0.2 and 0.85 < tone < 1.12 and outlined[(top + bottom) // 2, x] > 0.6:
                found.append(_named((x, rows, 1), 2 * (bottom - top), 'edge with no outline'))
    return found


def _named(line, score, what):
    x, rows, wide = line
    return {'kind': 'cut', 'box': (x, rows.start, x + wide, rows.stop), 'score': score, 'what': what}


def _score(picture, x, rows, joints):
    apart = min(60, picture.apart[rows, x].mean()) / 60
    return (rows.stop - rows.start) * (1 + joints) * (0.4 + apart) * min(3, picture.sharpness(x, rows)) / 2


def inner_cuts(picture, shortest, left=0):
    """a line inside the stone far harder than what is beside it, with no joint on either side of it"""
    found = []
    for x, top, bottom in upright(bridged(picture.both & (picture.apart >= STEP)), shortest):
        rows = slice(top, bottom)
        grid = next((size for size in (16, 8) if (x + 1 + left) % size == 0), 0)
        hard = picture.sharpness(x, rows) >= (1.5 if grid else 2)
        joints = ended_joints(picture.dark, x, rows)
        is_raw = picture.raw(x, rows).sum() >= max(6, 0.6 * (bottom - top))
        if hard and is_raw and (joints or bottom - top >= (18 if grid else 30)) and not picture.drawn(x, rows):
            what = f'straight cut, {joints} joints end on it' + (f', on the {grid} px grid' if grid else '')
            found.append(_named((x, rows, 2), _score(picture, x, rows, joints) * (1.5 if grid else 1), what))
    return found


def _piece_ends(picture, piece, shortest):
    """where a piece of dressing itself stops on a straight line against what it lies on, with no outline"""
    name, (x0, y0), shown = piece
    solid = np.pad(shown, ((0, 0), (1, 1)))
    ends = [(solid[:, 1:-1] & ~solid[:, 2:], 0), (solid[:, 1:-1] & ~solid[:, :-2], -1)]
    found = []
    for edge, off in ends:
        for x, top, bottom in upright(edge, shortest):
            line, rows = x0 + x + off, slice(y0 + top, y0 + bottom)
            if not 0 <= line < picture.apart.shape[1]:
                continue
            is_raw = picture.raw(line, rows).mean() >= 0.6 and not picture.drawn(line, rows)
            if is_raw and picture.sharpness(line, rows) >= 1.3:
                joints = ended_joints(picture.dark, line, rows)
                what = f'the picture {name} ends in a straight line, {joints} joints end on it'
                found.append(_named((line, rows, 2), 1.5 * _score(picture, line, rows, joints), what))
    return found


def turn(found):
    for each in found:
        x0, y0, x1, y1 = each['box']
        each.update(box=(y0, x0, y1, x1), what=each['what'] + ', level')
    return found


def one_thing(zone, first, second):
    """whether two boxes are of one drawn thing, a jar or a tree and no wall"""
    piece = zone.one_piece(first, second)
    return piece is not None and not any(word in piece['name'] for word in MASONRY)


def _side_of_a_thing(zone, box):
    """whether a post, a jar or a tree ends here: its own straight side is no cut"""
    x0, y0, x1, y1 = box
    return any(one_thing(zone, side, side) for side in ((x0 - 3, y0, x0 + 1, y1), (x1 - 1, y0, x1 + 3, y1)))


def _painted_so(zone, box):
    """a thing is painted whole: a hard line within it was drawn, not cut"""
    x0, y0, x1, y1 = box
    if min(x1 - x0, y1 - y0) == 1:
        return one_thing(zone, box, box)
    upright = y1 - y0 > x1 - x0
    sides = ((x0 - 3, y0, x0, y1), (x1, y0, x1 + 3, y1)) if upright else ((x0, y0 - 3, x1, y0), (x0, y1, x1, y1 + 3))
    return one_thing(zone, *sides)


def cuts(zone, picture):
    """every straight cut of the ground and its dressing"""
    turned = picture.turned()
    found = bare_edges(picture, SHORTEST) + turn(bare_edges(turned, LEVEL))
    found += inner_cuts(picture, SHORTEST, zone.left) + turn(inner_cuts(turned, LEVEL))
    for piece in zone.pieces:
        shown, at = zone.shown(piece) if piece['kind'] == 'dress' else (None, None)
        if shown is not None:
            found += _piece_ends(picture, (piece['name'], at, shown), SHORTEST)
            found += turn(_piece_ends(turned, (piece['name'], at[::-1], shown.T), LEVEL))
    ends = {at - zone.left for piece in zone.pieces for at in (piece['left'], piece['left'] + piece['width'])}
    long = long_cuts(picture, zone.left, ends) if zone.pieces else []
    kept = [each for each in long if not _side_of_a_thing(zone, each['box'])]
    return kept + [each for each in found if not _painted_so(zone, each['box'])]
