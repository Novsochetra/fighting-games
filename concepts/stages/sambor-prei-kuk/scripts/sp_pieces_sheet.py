"""The pieces as they stand in the game's folders: `sheets/pieces.png` with every one of them, one sheet a
group beside it, and the size list in `notes/pieces.md` (between its two marks) kept true.

    python3 sp_pieces_sheet.py
"""
import re
from pathlib import Path

from PIL import Image

import sp_art as art
from sp_dress_kit import FOLDER, contact

NOTES = Path(__file__).resolve().parents[1] / 'notes/pieces.md'
START, END = '<!-- sizes -->', '<!-- /sizes -->'
STEP = re.compile(r'^(.*?)-(\d)$')
MOVING = {'torch', 'brazier', 'candles', 'candle', 'oil-lamp', 'spirit-house', 'lantern', 'lantern-post', 'dove', 'hornbill-sit',
          'egret', 'kingfisher', 'bee-eater', 'oxen', 'monitor', 'squirrel', 'gecko', 'frog', 'hare', 'snake', 'butterfly',
          'butterfly-pale', 'dragonfly', 'ants'}

GROUPS = [
    ('forest', 'Dry Forest, on the ground', r'^fo-'),
    ('moat', 'Moat and Causeway, on the ground', r'^mo-'),
    ('ravine', 'The Ravine, on the ground', r'^ra-'),
    ('fig', 'Fig Ruin, on the ground (the grips hang over a rim)', r'^fi-'),
    ('dig', 'The Dig, on the ground', r'^di-'),
    ('terrace', 'Lion Terrace, on the ground', r'^te-'),
    ('camp', 'the raiders\' camps', r'^rd-'),
    ('gifts', 'offerings, and fallen carvings', r'^(of|cv)-'),
    ('covers', 'what a raider hides behind', r'^hide-'),
    ('walls', 'on a face, over a lip, in the water', r'^(wall-|fall-|laterite-arch)'),
    ('hanging', 'hung from an underside or the sky', r'^hang-'),
    ('great', 'landmarks and big works', r'^(tower|tree|palace|root|north|shell|kapok|bamboo|termite|palms|tripod|wheel|capstan|rope-drum|brick-p|sledge-l|stone-f|laterite-wall|gateway|scaffold)'),
    ('lamps', 'what burns', r'^(torch|brazier|candle|oil|spirit|lantern)'),
    ('life', 'what lives', r'.'),
]
# another builder's, in the same folder
THEIRS = re.compile(r'^(pass-|plinth)')


def shown():
    # one frame of everything that moves, by the name the game knows it by
    found = {}
    for path in sorted((art.GAME / FOLDER / 'dress').glob('*.png')):
        step = STEP.match(path.stem)
        name = step[1] if step and step[1] in MOVING else path.stem
        if name not in found and not THEIRS.match(name):
            found[name] = Image.open(path).convert('RGBA')

    return found


def grouped(pieces):
    left, out = dict(pieces), []
    for key, title, pattern in GROUPS:
        chosen = {name: left.pop(name) for name in list(left) if re.search(pattern, name)}
        out.append((key, title, chosen))

    return out


def words(pieces):
    return ', '.join(f'`{name}` {image.width}x{image.height}' for name, image in pieces.items())


def listed(groups, decks, fx):
    lines = [f'- **{title}** (`sheets/zone-{key}.png`): {words(chosen)}.' for key, title, chosen in groups]
    lines.append(f'- **decks/** (`sheets/decks.png`): {words(decks)}.')
    lines.append(f'- **fx/** (`sheets/fx.png`): {words(fx)}.')

    return '\n'.join(lines)


def folder(name, only=None):
    paths = sorted((art.GAME / FOLDER / name).glob('*.png'))

    return {path.stem: Image.open(path).convert('RGBA') for path in paths if only is None or path.stem in only}


def ours():
    import sp_decks
    import sp_fx

    decks = {*sp_decks.LEGGED, *sp_decks.SPECIAL}

    return folder('decks', decks), folder('fx', set(sp_fx.NAMES))


if __name__ == '__main__':
    groups = grouped(shown())
    for key, _, chosen in groups:
        contact(list(chosen.items()), f'zone-{key}', 2 if key == 'great' else 3)
    contact([item for _, _, chosen in groups for item in chosen.items()], 'pieces', 2, width=2200)
    decks, fx = ours()
    text = NOTES.read_text()
    head, tail = text.split(START)[0], text.split(END)[1]
    NOTES.write_text(f'{head}{START}\n{listed(groups, decks, fx)}\n{END}{tail}')
    print(sum(len(chosen) for _, _, chosen in groups), 'pieces', len(decks), 'decks', len(fx), 'lights')
