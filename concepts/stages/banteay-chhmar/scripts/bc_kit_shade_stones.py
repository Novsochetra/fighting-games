"""Stones of the shaded kits: four uneven sides, worn corners, perhaps a chip off one, at any tilt, one
laid before the other, each lit on its upper left and falling into shade on its lower right.

A stone is `Stone(x, y, wide, tall, tilt)`, its middle in the sheet's pixels; a sheet wraps round both
ways. `pile` lays stones one over the other and keeps, for each pixel, whose it is, how deep in it and
which way its nearest edge faces; `shaded` gives the tones.
"""
from dataclasses import dataclass

import numpy as np

from bc_kit_shade_matter import LIGHT, noise


@dataclass
class Stone:
    x: float
    y: float
    wide: float
    tall: float
    tilt: float = 0.0
    round: float = 3.0
    chip: tuple = ()          # (which corner 0-3 from the upper left on, how far in)
    kind: int = 0
    tone: float = 0.0
    bold: float = 1.0
    wear: float = 1.0
    skew: tuple = (0, 0, 0, 0)  # how far each side leans, in pixels over its length


CORNERS = np.array([(-1, -1), (1, -1), (1, 1), (-1, 1)], float)


def sides_of(stone):
    """Each side as (outward normal, how far from the middle)."""
    half = np.array([stone.wide, stone.tall]) / 2
    leans = [stone.skew[0] / stone.wide, stone.skew[1] / stone.tall, stone.skew[2] / stone.wide, stone.skew[3] / stone.tall]
    normals = [(leans[0], -1), (1, leans[1]), (leans[2], 1), (-1, leans[3])]
    out = [(np.array(normal) / np.hypot(*normal), reach) for normal, reach in zip(normals, half[[1, 0, 1, 0]])]
    if stone.chip:
        corner, size = stone.chip
        normal = CORNERS[corner] / np.sqrt(2)
        out.append((normal, normal @ (CORNERS[corner] * half) - size))

    return out


def depth_in(stone, across, down):
    """How deep in the stone each pixel lies (below 0 outside it), and which way its edge faces."""
    turn = np.deg2rad(stone.tilt)
    x, y = across * np.cos(turn) + down * np.sin(turn), down * np.cos(turn) - across * np.sin(turn)
    sides = sides_of(stone)
    far = np.stack([reach - (x * normal[0] + y * normal[1]) for normal, reach in sides])
    short = np.clip(stone.round - far, 0, None)
    bend = np.sqrt((short ** 2).sum(0))
    normals = np.array([normal for normal, _ in sides])

    facing = np.einsum('kij,kl->ijl', short, normals) / np.maximum(bend, 1e-6)[..., None]
    flat = normals[far.argmin(0)]
    faces = np.where((bend > 0)[..., None], facing, flat)
    turned = np.dstack([faces[..., 0] * np.cos(turn) - faces[..., 1] * np.sin(turn),
                        faces[..., 0] * np.sin(turn) + faces[..., 1] * np.cos(turn)])
    place = np.dstack([x / stone.wide * 2, y / stone.tall * 2])

    return np.where(bend > 0, stone.round - bend, far.min(0)), turned, place


def box_of(stone):
    turn = np.deg2rad(abs(stone.tilt))
    across = (stone.wide * np.cos(turn) + stone.tall * np.sin(turn)) / 2 + 3
    down = (stone.wide * np.sin(turn) + stone.tall * np.cos(turn)) / 2 + 3

    return int(stone.x - across), int(stone.y - down), int(2 * across) + 2, int(2 * down) + 2


def pile(size, stones, seed, warp=0.8, lattice=(8, 6), joint=1.0):
    """The stones laid in order, a later one before the earlier; each leaves a joint this wide round it
    and throws its shade (`cast`) on what lies behind it, down and to the right."""
    width, height = size
    bend = [noise(size, lattice, seed + 61) * warp, noise(size, lattice, seed + 62) * warp]
    owner = np.full((height, width), -1)
    deep, cast = np.full((height, width), -9.0), np.zeros((height, width))
    faces, place = np.zeros((height, width, 2)), np.zeros((height, width, 2))

    for i, stone in enumerate(stones):
        left, top, wide, tall = box_of(stone)
        y, x = np.mgrid[top:top + tall, left:left + wide]
        into = y % height, x % width
        mine, facing, where = depth_in(stone, x + 0.5 - stone.x + bend[0][into], y + 0.5 - stone.y + bend[1][into])
        ring = (mine > -joint) & (mine <= 0)
        inside = mine > 0
        rows, columns = into[0][ring], into[1][ring]
        deep[rows, columns], owner[rows, columns] = -0.5, -1
        rows, columns = into[0][inside], into[1][inside]
        deep[rows, columns], owner[rows, columns], cast[rows, columns] = mine[inside], i, 0
        faces[rows, columns], place[rows, columns] = facing[inside], where[inside]

    return dict(owner=owner, deep=deep, faces=faces, place=place, stones=stones, seed=seed, size=size)


def each(pile_, name):
    """One of the stones' own numbers, pixel by pixel."""
    values = np.array([getattr(stone, name) for stone in pile_['stones']] + [0])

    return values[pile_['owner']]


def shaded(pile_, spec):
    """The tones: a broken bright line where an edge faces the light and a softer one inside it, a face
    with patches of wear in clusters, and two or three steps of shade where the stone turns away."""
    size, seed, deep = pile_['size'], pile_['seed'], pile_['deep']
    bold, wear = each(pile_, 'bold'), each(pile_, 'wear')
    facing = pile_['faces'] @ LIGHT
    coarse, fine = noise(size, spec.get('patch', (9, 6)), seed + 5), noise(size, spec.get('grain', (4, 3)), seed + 6)
    body = spec['base'] + each(pile_, 'tone') + noise(size, (70, 44), seed + 7) * spec.get('broad', 0.4)
    mottle = np.where(coarse + 0.5 * fine > 0.45, 1.0, 0) - np.where(coarse * 0.7 + 0.8 * fine < -0.62, 0.9, 0)
    tones = body + mottle * wear * spec.get('rough', 0.8) + (pile_['place'] @ LIGHT) * spec.get('round', 0.6) * bold

    worn = np.where(fine < -0.3, 0.3, 1.0)
    outer, second, third = deep < 1.05, (deep >= 1.05) & (deep < 2.1), (deep >= 2.1) & (deep < 3.2)
    lit, away = np.clip(facing * 1.5, 0, 1), np.clip(-facing * 1.5, 0, 1)
    bright, dark = spec.get('edge', 2.4) * bold * lit * worn, spec.get('turn', 2.2) * bold * away
    tones = tones + np.select([outer, second], [bright, bright * 0.35], 0)
    tones = tones - np.select([outer, second, third], [dark, dark * 0.65, dark * 0.3], 0)

    joint = spec['joint'] + noise(size, (24, 16), seed + 8) * spec.get('silt', 0.5)

    return np.where(deep <= 0, joint, tones)
