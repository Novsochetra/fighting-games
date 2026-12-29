"""Cuts every still and moving thing of the Shrine Cave, the Deep and the Five Towers, their decks,
and writes their tables.

    ~/flux3-env/bin/python concepts/stages/phnom-banan/scripts/pb_dress_cave.py
"""
from pb_art import save
from pb_dress_cave_covers import cover_pieces
from pb_dress_cave_crystal import crystal_pieces
from pb_dress_cave_decks import deck_pictures
from pb_dress_cave_deep import deep_pieces
from pb_dress_cave_falls import falls_pieces
from pb_dress_cave_forms import cream_forms, slate_forms
from pb_dress_cave_life import bat_tells, life_pieces
from pb_dress_cave_mine import mine_pieces
from pb_dress_cave_painted import painted_pieces
from pb_dress_cave_rig import rig_pieces
from pb_dress_cave_shrine import shrine_pieces
from pb_dress_cave_small import small_pieces
from pb_dress_cave_tables import table
from pb_dress_cave_towers import tower_pieces
from pb_dress_cave_tools import capped

ZONES = {
    'shared': (crystal_pieces, small_pieces, life_pieces),
    'shrine': (shrine_pieces, cream_forms, falls_pieces),
    'deep': (deep_pieces, slate_forms, mine_pieces, rig_pieces),
    'painted': (painted_pieces,),
    'towers': (tower_pieces,),
}


def gathered(makers):
    out = {}
    for maker in makers:
        out |= maker()

    return capped(out)


def saved(pieces):
    for name, look in pieces.items():
        frames = look['frames']
        for index, frame in enumerate(frames):
            suffix = f'-{index}' if len(frames) > 1 else ''
            save(frame, f'dress/{name}{suffix}.png')


def zones():
    """The painted pieces join the zone their name begins with, over a drawn one of that name."""
    made = {zone: gathered(makers) for zone, makers in ZONES.items()}
    for name, look in made.pop('painted').items():
        made['shrine' if name.startswith('sh-') else 'deep'][name] = look

    return made


def decks():
    pictures = deck_pictures()

    return {name: (capped({name: {'frames': [picture]}})[name]['frames'][0], walk)
            for name, (picture, walk) in pictures.items()}


def write_tables(made):
    table('phnom-banan-dress-cave.js', 'PHNOM_BANAN_CAVE_DRESS',
          ('crystals, small things and creatures that any of the caves or the towers may use',),
          made['shared'])
    table('phnom-banan-dress-shrine.js', 'PHNOM_BANAN_SHRINE_DRESS',
          ("the Shrine Cave's dressing: cream flowstone, candles and offerings, the diggers' camp,",
           'the stalactites that fall; the shared cave pieces come with it'),
          made['shrine'], [('PHNOM_BANAN_CAVE_DRESS', './phnom-banan-dress-cave.js')])
    table('phnom-banan-dress-deep.js', 'PHNOM_BANAN_DEEP_DRESS',
          ("the Deep's dressing: slate formations and the diggers' works",), made['deep'])
    table('phnom-banan-dress-towers.js', 'PHNOM_BANAN_TOWERS_DRESS',
          ("the Five Towers' dressing: offerings, fallen stone, the pavilion and the head frame",),
          made['towers'])


def main():
    made = zones()
    for pieces in made.values():
        saved(pieces)
    saved(gathered((cover_pieces,)))
    saved(gathered((bat_tells,)))
    for name, (picture, _) in decks().items():
        save(picture, f'decks/{name}.png')
    write_tables(made)

    total = sum(len(pieces) for pieces in made.values())
    print(total, {zone: len(pieces) for zone, pieces in made.items()})


if __name__ == '__main__':
    main()
