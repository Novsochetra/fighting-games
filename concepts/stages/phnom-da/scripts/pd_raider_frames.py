"""Twelve painted poses made into a raider's strips: each pose is set on its frame by its feet, and
what moves between two paintings moves by whole pixels (a breath, a leg drawn in)."""
from dataclasses import dataclass, field

import numpy as np
from PIL import Image

from pd_raider_cut import CLEAR, painted, shrunk, turned
from pd_raider_tidy import (
    mended, shaded, whole_cloth, without_crumbs, without_spurs, without_strays,
)

NAMES = ('step1', 'step2', 'step3', 'step4', 'stance', 'hit')
FIGHTING = ('drawn', 'strike', 'after', 'high', 'thrown', 'lying')
# all others stand on the floor, and nothing of them lies under it
ALOFT = ('high', 'thrown', 'loose')


@dataclass
class Shot:
    """One frame: a pose and what is done to it, in frame pixels but for `turn`, in degrees to the
    left. `breath` lowers (chest, head), `stride` draws the hind and front leg in, `loose` moves
    the weapon that has left his hands."""

    pose: str
    along: int = 0
    down: int = 0
    turn: float = 0
    breath: tuple = (0, 0)
    stride: tuple = (0, 0)
    loose: tuple | None = None


@dataclass
class Raider:
    size: tuple
    feet: tuple
    # each pose's figure, how many of its picture's pixels make one, its spot on the canvas, its inks
    poses: dict
    belt: int
    neck: int
    # nothing right of this moves with a breath: a pole or an oar that stands on the floor
    still: int = 999
    strays: list = field(default_factory=list)
    not_cloth: tuple = ()
    mends: dict = field(default_factory=dict)
    # a flat thing's ink and the one its far edge is drawn in
    shade: tuple | None = None
    # poses already shrunk, by their name and turn
    done: dict = field(default_factory=dict)


def lowered(grid, spot, raider, breath):
    """The chest and the head come down by whole pixels over legs that stand still."""
    chest, head = breath
    ahead, up = spot
    belt, neck = up - raider.belt, up - raider.neck
    edge = max(min(ahead + raider.still, grid.shape[1]), 0)
    out = grid.copy()
    out[neck + chest : belt + chest, :edge] = grid[neck:belt, :edge]
    out[head : neck + head, :edge] = grid[:neck, :edge]
    out[:head, :edge] = CLEAR

    return out


def drawn_in(grid, spot, raider, stride):
    """Each leg leans in from the hip: its foot comes in by all of `stride`, its knee by half."""
    ahead, up = spot
    out = grid.copy()
    hips = raider.belt - 8
    for height in range(hips):
        row = up - 1 - height
        share = 1 - height / hips
        hind, front = (round(reach * share) for reach in stride)
        old = grid[row].copy()
        new = np.full_like(old, CLEAR)
        if front:
            new[ahead : len(old) - front] = old[ahead + front :]
        else:
            new[ahead:] = old[ahead:]

        behind = old[: ahead]
        laid = np.full(ahead, CLEAR)
        laid[hind:] = behind[: ahead - hind]
        new[:ahead] = np.where(laid != CLEAR, laid, new[:ahead])
        spill = behind[ahead - hind :] if hind else behind[:0]
        new[ahead : ahead + hind] = np.where(spill != CLEAR, spill, new[ahead : ahead + hind])
        out[row] = new

    return out


def tidied(raider, pose, turn):
    """The pose on the grid, put right; kept, as a strip shows it more than once."""
    if (pose, turn) in raider.done:
        return raider.done[pose, turn]

    figure, step, at, inks = raider.poses[pose]
    grid, spot = shrunk(turned(figure, turn), at, step, inks)
    if pose not in ALOFT and not turn:
        grid[spot[1] :] = CLEAR

    grid = without_crumbs(without_spurs(grid))
    for ink, partner in raider.strays:
        grid = without_strays(grid, inks, ink, partner)

    grid = whole_cloth(grid, inks, raider.not_cloth)
    if raider.shade:
        grid = shaded(grid, *raider.shade)

    for box, swap in raider.mends.get(pose, []):
        grid = mended(grid, spot, box, swap)

    raider.done[pose, turn] = grid, spot

    return grid, spot


def grid_of(raider, shot):
    grid, spot = tidied(raider, shot.pose, shot.turn)
    if any(shot.stride):
        grid = drawn_in(grid, spot, raider, shot.stride)

    return (lowered(grid, spot, raider, shot.breath) if any(shot.breath) else grid), spot


def frame(raider, shot):
    layers = [(shot, (0, 0))]
    if shot.loose is not None:
        layers.append((Shot('loose'), shot.loose))

    cell = Image.new('RGBA', raider.size)
    for layer, (along, down) in layers:
        grid, (ahead, up) = grid_of(raider, layer)
        left = raider.feet[0] - ahead - 1 + shot.along + along
        top = raider.feet[1] - up - 1 + shot.down + down
        picture = painted(grid, raider.poses[layer.pose][-1])
        box = picture.getbbox()
        if left + box[0] < 0 or top + box[1] < 0 or left + box[2] > cell.width or top + box[3] > cell.height:
            raise SystemExit(f'{layer} does not fit {raider.size}: {(left, top)} {box}')

        cell.alpha_composite(picture.crop(box), (left + box[0], top + box[1]))

    return cell


def sheet_of(raider, strips):
    """A row per strip and a cell per frame, as `enemy-sprites.js` lists them."""
    wide, high = raider.size
    across = max(len(shots) for shots in strips.values())
    out = Image.new('RGBA', (wide * across, high * len(strips)))
    for row, shots in enumerate(strips.values()):
        for column, shot in enumerate(shots):
            out.paste(frame(raider, shot), (column * wide, row * high))

    return out
