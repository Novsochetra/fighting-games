"""Roots let down the washed-out faces, each bundle grown its own way: one stout root with a fork, a
curve in it and a beard of fine ends, beside it one or two that gave up sooner. Laid under the grass of
the lip, from which its first rows come; the wind stirs their ends."""
import numpy as np

from pd_kit_fields import CLAY, GRASS
from pd_zone_fields_tools import blank, picture
from pd_zone_fields_under import STRAND, strand

# start, bend, end and thickness of each strand; a beard is [column, row, how many ends]; tufts of
# grass still hold on where the root leaves the bank
BUNDLES = {
    'a': (34, 44, (((13, 1), (6, 16), (16, 34), 2.6), ((10, 13), (3, 20), (5, 29), 1.4), ((22, 2), (25, 9), (21, 15), 1.6)),
          ((16, 34, 4), (5, 29, 2)), (12, 22)),
    'b': (26, 26, (((8, 0), (15, 8), (11, 20), 2), ((12, 9), (18, 12), (20, 17), 1), ((19, 1), (21, 4), (18, 8), 1)), ((11, 20, 3),), (9,)),
}


def beard(out, spot, seed):
    """The fine ends a root frays into, no two as long."""
    column, row, count = spot
    random = np.random.default_rng(seed)
    for i in range(count):
        x, y = float(column + i - count // 2), row
        lean = (i - (count - 1) / 2) * 0.35
        for _ in range(int(random.integers(3, 9))):
            if 0 <= y < out.shape[0] and 0 <= round(x) < out.shape[1]:
                out[y, round(x)] = (*STRAND[1 if i % 2 else 2].round().astype(int), 255)
            y += 1
            x += lean + random.choice((-0.4, 0, 0.4))

    return out


def shadowed_side(out):
    """The clay behind a stout root is in its shade: a dark pixel down its right."""
    solid = out[..., 3] > 0
    beside = np.zeros_like(solid)
    beside[1:, 1:] = solid[:-1, :-1]
    stout = np.zeros_like(solid)
    stout[:, 1:] = solid[:, 1:] & solid[:, :-1]
    beside[1:, 1:] &= stout[:-1, :-1]
    out[beside & ~solid] = (*CLAY[0].round().astype(int), 190)

    return out


def tuft(out, column, seed):
    random = np.random.default_rng(seed)
    for x in range(max(0, column - 4), min(out.shape[1], column + 5)):
        for row in range(int(random.integers(1, 5))):
            out[row, x] = (*GRASS[int(np.clip(4 - row + random.integers(-1, 1), 1, 5))].round().astype(int), 255)

    return out


def blown(spec, by):
    """The bundle with each strand's end `by` pixels to the right, the farther down the more."""
    width, height, strands, beards, tufts = spec
    at = lambda spot, share=1: (spot[0] + by * share * spot[1] / height, spot[1])

    return (width, height, tuple((at(start), at(bend, 0.7), at(end), thick) for start, bend, end, thick in strands),
            tuple((round(at((x, y))[0]), y, count) for x, y, count in beards), tufts)


def bundle(spec, seed):
    width, height, strands, beards, tufts = spec
    out = blank(width, height)
    for one in strands:
        out = strand(out, *one)
    for i, spot in enumerate(beards):
        out = beard(out, spot, seed + i)
    out = shadowed_side(out)
    for i, column in enumerate(tufts):
        out = tuft(out, column, seed + 10 + i)

    return picture(out)


def root_pieces():
    return {f'fields-roots-{name}-{beat}': bundle(blown(spec, beat * 1.1), 400 + 20 * i)
            for i, (name, spec) in enumerate(BUNDLES.items()) for beat in range(3)}
