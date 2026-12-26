"""The inks of the Ap's sheet: ChatGPT's own colours, thousands of near ones brought together to a few (the
means of k groups of them). Her hair has inks apart from those of her face, as the second half of the fight
changes the one and not the other (`turnedInks`, src/art/ap-colors.js).

A picture of her is a grid of these inks by number; 0 is clear.
"""
import numpy as np

from bm_new_ap_cells import cell, face_of, warm_of

HAIR = ('#091326', '#0e233b', '#163450', '#1e4463', '#295476', '#346488', '#44789a', '#6ea0b5', '#9dc9d1', '#c5e4e9')
FACE = ('#0b2032', '#285165', '#4e7d8a', '#749fa6', '#98bcbe', '#b1cfcd', '#cce0dd', '#d9e8e2', '#e0ede6', '#ebf3ed')
WARM = ('#26181a', '#4a3631', '#62453a', '#7d5b47', '#9a7152', '#b38560', '#c69f72', '#d9c18f', '#e6d3ad', '#eee1c6',
        '#f4eddc', '#f9f6ec')
# what she goes home in, on the last sheets of her
GOLD = ('#301a17', '#542f22', '#76482b', '#96643a', '#c2681a', '#c48648', '#ea932c', '#f1b154', '#f8ca76', '#fce09b',
        '#fdedc1', '#fdf9e4', '#efd7c3', '#e7d9ce')
HOME = ('home', 'small')
# her skin came out a little grayer on some sheets: what brings it to that of the rest
PALER = {'rise': (2, 3, 0), 'dark': (11, 9, 4), 'thorns': (13, 10, 6)}
# pictures of her hair alone
FACELESS = (('dark', 3), ('level', 5), ('level', 6))
CLEAR = 0


def _bytes(inks):
    return np.array([[int(ink[i : i + 2], 16) for i in (1, 3, 5)] for ink in inks])


COLOURS = np.concatenate([[(0, 0, 0)], *map(_bytes, (HAIR, FACE, WARM, GOLD))]).astype(np.uint8)
FIRST = {'hair': 1, 'face': 1 + len(HAIR), 'warm': 1 + len(HAIR) + len(FACE)}
FIRST['gold'] = FIRST['warm'] + len(WARM)
# the light strands of her hair, all that is left of her as she goes
STRANDS = tuple(range(FIRST['hair'] + 7, FIRST['face']))


def nearest(colours, first, inks):
    apart = ((colours[:, None, :3].astype(int) - _bytes(inks)[None]) ** 2).sum(axis=2)

    return first + apart.argmin(axis=1)


def inked(name, number):
    """A painted picture as a grid of inks, and the middle of her face in it."""
    picture, middle = cell(name, number)
    warm = warm_of(picture)
    face = np.zeros_like(warm) if (name, number) in FACELESS else face_of(picture)
    hair = (picture[..., 3] > 0) & ~warm & ~face
    grid = np.zeros(picture.shape[:2], np.uint8)
    grid[hair] = nearest(picture[hair], FIRST['hair'], HAIR)
    grid[face] = nearest(picture[face][:, :3] + PALER.get(name, (0, 0, 0)), FIRST['face'], FACE)
    grid[warm] = nearest(picture[warm], *((FIRST['gold'], GOLD) if name in HOME else (FIRST['warm'], WARM)))

    return grid, middle


def rgba(grid):
    return np.dstack([COLOURS[grid], np.where(grid == CLEAR, 0, 255).astype(np.uint8)])
