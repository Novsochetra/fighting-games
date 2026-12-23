"""Beng Mealea's props into the game: dress, decks and the breakable sheets, and a sheet to look at.

    ~/flux3-env/bin/python bm_props.py            # everything
    ~/flux3-env/bin/python bm_props.py sheet      # sheets/props.png only, beside the hero's height

A thing is drawn in light and ink (bm_props_matter.py), painted in its zone's inks, and stood on a soft
contact shadow as deep as the `sink` its entry in beng-mealea-props.js gives it.
"""
import sys
from pathlib import Path

import bm_props_breaks_camp as breaks
import bm_props_decks as decks
import bm_props_gives as gives
import bm_props_spans as spans
import bm_props_towers as towers
from bm_art import problems_of, save
from bm_inks import ZONES
from bm_props_list import everything
from bm_props_matter import grounded, painted
from bm_props_sheet import props_sheet
from bm_props_sun import in_the_light_of

DRESS, DECKS, LAKE = 'backdrops/beng-mealea/dress', 'backdrops/beng-mealea/decks', 'sprites/lake'

DECK_PIECES = {
    'lookout-48': (lambda: towers.lookout(48), 'moat'),
    'lookout-64': (lambda: towers.lookout(64), 'moat'),
    'watch-48': (lambda: towers.watch(48), 'roof'),
    'watch-64': (lambda: towers.watch(64), 'roof'),
    'trestle-80': (decks.loading_deck, 'moat'),
    'rope-shelf-48': (lambda: decks.shelf(88), 'field'),
    'rope-shelf-48-pass': (lambda: decks.shelf(32), 'pass'),
    'lintel-ledge-48': (decks.lintel_ledge, 'heap'),
    'pontoon-48': (lambda: decks.pontoon(48), 'moat'),
    'pontoon-80': (lambda: decks.pontoon(80), 'moat'),
}

SHEETS = {
    'bm-breakables': (breaks.camp_sheet, 'moat'),
    'bm-breakables-pass': (breaks.camp_sheet, 'pass'),
    'bm-breakables-stores': (breaks.stores_sheet, 'moat'),
    'bm-breakables-stores-pass': (breaks.stores_sheet, 'pass'),
    'bm-planks': (spans.span_sheet, 'moat'),
    'bm-planks-roof': (lambda: spans.span_sheet(1), 'roof'),
    'bm-planks-run-2': (lambda: spans.run_sheet(2), 'field'),
    'bm-planks-run-3': (lambda: spans.run_sheet(3), 'field'),
    'bm-barricade': (gives.barricade_sheet, 'pass'),
    'bm-barricade-field': (gives.barricade_sheet, 'field'),
}


def stood(name, drawing, zone, depth):
    """The picture on its contact shadow, its own pixels held to the art's rules first."""
    picture = painted(in_the_light_of(drawing, zone), zone)
    if found := problems_of(picture, 44):
        raise ValueError(f'{name}: {", ".join(found)}')

    return grounded(picture, zone, depth) if depth else picture


def pictures():
    """(path in the game's assets, zone, picture) of everything."""
    for name, (drawing, zone, depth) in everything().items():
        yield f'{DRESS}/{name}.png', zone, stood(name, drawing, zone, depth)

    for folder, table in ((DECKS, DECK_PIECES), (LAKE, SHEETS)):
        for name, (draw, zone) in table.items():
            picture = painted(in_the_light_of(draw(), zone), zone)
            if found := problems_of(picture, 72):
                raise ValueError(f'{name}: {", ".join(found)}')

            yield f'{folder}/{name}.png', zone, picture


def build(write=True):
    by_zone = {zone: [] for zone in ZONES}
    for path, zone, picture in pictures():
        by_zone[zone].append((Path(path).stem, picture))
        if write:
            save(picture, path, soft=True)

    props_sheet(by_zone, Path(__file__).resolve().parents[1] / 'sheets/props.png')

    return sum(map(len, by_zone.values()))


if __name__ == '__main__':
    print(build(write=sys.argv[1:] != ['sheet']), 'pictures')
