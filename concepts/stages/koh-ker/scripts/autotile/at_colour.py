"""A kit's colour against the mission's paintings (quality round 1), applied to its cut parts before
their edges are drawn: the stone moved onto the painting behind it (`ramp`) or turned by hand
(`shift`), plain blocks among its fills and tops (`plain`), its joints lifted a step off its
outline (`lift`), and the earth's odd pieces (`odd`).
"""
import numpy as np

from at_earth import earth_odd
from at_pips import blotches_varied, pips_thinned
from at_match import each, greenish, lightness, lifted, matched, plained, ramp_of, shifted, stone_pixels
from at_source import HERE

BACKDROPS = HERE.parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker'


def lit_stone(pixels):
    # a painting's stone: no sky, no leaf, no deep shadow
    red, green, blue = pixels[:, 0], pixels[:, 1], pixels[:, 2]

    return (red > blue * 1.08) & (pixels.sum(axis=1) > 240) & ~((green > red * 1.02) & (green > blue))


def softened(cell, factor):
    # a busy texture's strokes pulled toward its middle colour (the earth's hatch, a third)
    out = cell.astype(np.float64)
    stone = (cell[..., 3] > 0) & ~greenish(out[..., :3])
    if not stone.any():
        return cell

    middle = np.median(out[stone][:, :3], axis=0)
    out[stone, :3] = middle + (out[stone, :3] - middle) * factor

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def outline_of(parts):
    stone = stone_pixels(parts)
    darkest = stone[int(np.argmin(lightness(stone)))]

    return np.array([*np.rint(darkest).astype(np.uint8), 255], dtype=np.uint8)


def plain_parts(parts, count, mat):
    out = dict(parts)
    out['c'] = [plained(cell) if i < count else cell for i, cell in enumerate(parts['c'])]
    out['t'] = [cell if i == 0 else plained(cell, rows=slice(mat + 2, 14)) for i, cell in enumerate(parts['t'])]
    out['l'] = [parts['l'][0], *[plained(cell, columns=slice(3, 14)) for cell in parts['l'][1:]]]
    out['r'] = [parts['r'][0], *[plained(cell, columns=slice(2, 13)) for cell in parts['r'][1:]]]
    if 'c2' in parts and count:
        # the odd stone with a tuft in its foot joint is the one tuft stamped down a wall
        out['c2'] = [plained(cell) if i == 2 else cell for i, cell in enumerate(parts['c2'])]

    return out


def recoloured(parts, spec):
    if spec.get('ramp'):
        name, strength = spec['ramp']
        parts = matched(parts, ramp_of(BACKDROPS / f'{name}.png', lit_stone), strength)
    if spec.get('shift'):
        parts = shifted(parts, *spec['shift'])
    if spec.get('soften'):
        parts = each(parts, lambda cell: softened(cell, spec['soften']))
    if spec.get('plain'):
        parts = plain_parts(parts, spec['plain'], spec['mat'])
    outline = outline_of(parts)
    if spec.get('lift'):
        parts = pips_thinned(lifted(parts, outline))
    if spec.get('blotches'):
        parts = blotches_varied(parts)
    if spec.get('odd') == 'earth':
        parts = {**parts, 'c2': earth_odd(parts['c'], outline)}

    return parts, outline
