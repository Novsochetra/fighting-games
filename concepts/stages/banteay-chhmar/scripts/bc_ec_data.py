"""Writes the four zones' dress tables (`-dress-{gallery,yard,heart,sanctuary}.js`) from the cut
pieces, so a picture's frames, lights and standing behind are never typed twice.
"""
import json
import textwrap

from bc_art import MISSION

GAME = MISSION.parents[2] / 'apps/web/games/steel-and-dust'
TABLES = GAME / 'src/data/backdrops'
ZONES = (
    ('gallery', 'GALLERY', ('ga-', 'ec-', 'gecko', 'hide-slab', 'hide-crates'),
     "the gallery's (`ga-`), the two geckos and what any zone may strew (`ec-`)"),
    ('yard', 'YARD', ('ya-', 'hide-sand', 'hide-stack'), "the Numbering Yard's (`ya-`)"),
    ('heart', 'HEART', ('he-', 'hide-roots', 'hide-lintel'), "the Heart's (`he-`)"),
    ('sanctuary', 'SANCTUARY', ('sa-',), "the sanctuary's (`sa-`)"),
)


WIDTH = 100


def options(look):
    """What a piece is besides its picture, as (key, value) pairs."""
    entries = []
    if look.get('behind'):
        entries.append(('behind', True))

    if 'lit' in look:
        entries.append(('lit', tuple(map(tuple, look['lit']))))

    return tuple(entries)


def inline(entries):
    return '{ ' + ', '.join(f'{key}: {json.dumps(value)}' for key, value in entries) + ' }'


def several(value):
    """Prettier breaks a list of two lists or more, whatever its length."""
    return isinstance(value, tuple) and len(value) > 1


def broken(head, entries):
    """A table's line laid out the way Prettier lays it."""
    out = [f'{head}, {{']
    for key, value in entries:
        line = f'    {key}: {json.dumps(value)},'
        if several(value):
            line = '\n'.join([f'    {key}: [', *(f'      {json.dumps(pair)},' for pair in value), '    ],'])

        out.append(line)

    return '\n'.join([*out, '  }),'])


def listed(names):
    lines = textwrap.wrap(' '.join(names), 92, break_long_words=False, break_on_hyphens=False)
    if len(lines) == 1:
        return f"'{lines[0]}'"

    return '`' + '\n    '.join(['', *lines]) + '`'


def grouped(pieces):
    """The pieces by how they are written: (frames, period, options) -> names."""
    groups = {}
    for name, look in pieces.items():
        frames = len(look['frames'])
        key = (frames, look['period'] if frames > 1 else 0, options(look))
        groups.setdefault(key, []).append(name)

    return sorted(groups.items())


def chunks(names, room=56):
    """Names in runs short enough to share a line with their options."""
    out = [[]]
    for name in names:
        if out[-1] and len(' '.join([*out[-1], name])) > room:
            out.append([])

        out[-1].append(name)

    return out


def call(key, names):
    frames, period, entries = key
    head = f'  ...still({listed(names)}'
    if frames > 1:
        head = f'  ...playing({listed(names)}, {frames}, {period}'

    if not entries:
        return f'{head}),'

    line = f'{head}, {inline(entries)}),'
    fits = len(line) <= WIDTH and not any(several(value) for _, value in entries)

    return line if fits else broken(head, entries)


def calls(key, names):
    return [call(key, run) for run in (chunks(names) if key[2] else [names])]


def module(constant, about, pieces):
    groups = grouped(pieces)
    used = sorted({'still' if key[0] == 1 else 'playing' for key, _ in groups})

    return '\n'.join([
        f"import {{ {', '.join(used)} }} from './banteay-chhmar-dress-make.js';",
        '',
        f'// {about};',
        '// written by concepts/stages/banteay-chhmar/scripts/bc_ec_dress.py, which cuts the pictures',
        f'export const {constant}_PIECES = {{',
        *(line for key, names in groups for line in calls(key, names)),
        '};',
        '',
    ])


def written(pieces):
    for zone, constant, prefixes, about in ZONES:
        own = {name: look for name, look in pieces.items() if name.startswith(prefixes)}
        if own:
            path = TABLES / f'banteay-chhmar-dress-{zone}.js'
            path.write_text(module(constant, about, own))
