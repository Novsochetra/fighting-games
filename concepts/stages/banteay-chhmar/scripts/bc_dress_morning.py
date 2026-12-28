"""Builds the dressing and the decks of the Dry Baray, the Causeway and the Moat into the game, with
their three tables, their sheets of breakables, fence and planks, and the catalogue the zone builders
choose from.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_dress_morning.py
"""
from pathlib import Path

import bc_dress_morning_decks as decks
import bc_dress_morning_hung as hung
import bc_dress_morning_life as life
import bc_dress_morning_prow as prow
import bc_dress_morning_sheets as sheets
import bc_dress_morning_small as small
import bc_dress_morning_things as things
import bc_dress_morning_trees as trees
import bc_dress_morning_village as village
import bc_dress_morning_water as water
import bc_dress_morning_works as works
from bc_dress_morning_catalogue import catalogue
from bc_dress_morning_tables import tables

GAME = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust'
ART = GAME / 'assets/backdrops/banteay-chhmar'
CATALOGUE = Path('/private/tmp/claude-501/s/080488854776/scratchpad/work/dress-morning/catalogue.png')
FAMILIES = (village, trees, things, works, small, life, water, hung)


def every_piece():
    out = {'br-prow': prow.prow()}
    for family in FAMILIES:
        made = family.pieces()
        twice = out.keys() & made.keys()
        assert not twice, f'{family.__name__} names these again: {twice}'
        out.update(made)

    return {name: footed(frames) for name, frames in out.items()}


def footed(frames):
    """Clear rows under the lowest paint of any frame go, so a piece stands on its last row."""
    foot = max(frame.getchannel('A').getbbox()[3] for frame in frames)

    return [frame.crop((0, 0, frame.width, foot)) for frame in frames]


def save(folder, name, picture):
    folder.mkdir(parents=True, exist_ok=True)
    picture.save(folder / f'{name}.png', optimize=True)


def main():
    pieces = every_piece()
    for name, frames in pieces.items():
        if len(frames) == 1:
            save(ART / 'dress', name, frames[0])
            continue

        for i, frame in enumerate(frames):
            save(ART / 'dress', f'{name}-{i}', frame)

    for name, frames in decks.pieces().items():
        save(ART / 'decks', name, frames[0])

    for name, sheet in sheets.sheets().items():
        save(GAME / 'assets/sprites/lake', name, sheet)

    tables(pieces, GAME / 'src/data/backdrops')
    catalogue(pieces, decks.pieces(), sheets.sheets(), CATALOGUE)
    print(len(pieces), 'pieces', sum(len(frames) for frames in pieces.values()), 'pictures')


if __name__ == '__main__':
    main()
