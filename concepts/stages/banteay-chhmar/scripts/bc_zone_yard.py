"""Cuts and draws everything the Numbering Yard adds of its own, and lays it into the game: the pieces of
its dressing (`dress/yd-*`), its decks and its layers.

Run from this folder: `python bc_zone_yard.py`, or with the names of parts (`wheel lamps layers`). It
prints each piece's size and its flames, which `banteay-chhmar-dress-yard.js` names.
"""
import importlib
import sys

from bc_art import BACKDROPS, save

PARTS = ('wheel', 'gantry', 'lamps', 'things', 'sand', 'decks', 'beasts', 'sleeper', 'layers')


def saved(name, frames, out=None):
    folder = 'decks' if name.startswith('bc') else 'dress'
    if out is not None:
        save(out, BACKDROPS / folder / f'{name}.png')

    for i, frame in enumerate(frames):
        save(frame, BACKDROPS / folder / (f'{name}.png' if len(frames) == 1 else f'{name}-{i}.png'))


def built(part):
    module = importlib.import_module(f'bc_zone_yard_{part}')
    if part == 'layers':
        module.build()
        return

    for name, piece in module.pieces().items():
        saved(name, piece['frames'], piece.get('out'))
        print(name, piece['frames'][0].size, len(piece['frames']), piece.get('lit', ''))


if __name__ == '__main__':
    for part in sys.argv[1:] or PARTS:
        built(part)
