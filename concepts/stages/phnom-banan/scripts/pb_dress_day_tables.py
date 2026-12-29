"""Writes the game's three dressing tables from what was cut, so that no table can name a frame that
is not there. A cover and its myna are left out: `phnom-banan-dress-covers.js` draws them."""
import subprocess
from collections import defaultdict

from pb_art import BACKDROPS

GAME = BACKDROPS.parents[2]
TABLES = {'river': ('river', 'RIVER'), 'bridge': ('bridge', 'BRIDGE'),
          'stair': ('stair', 'STAIR'), 'shrine': ('stair', 'STAIR')}
HEAD = """// the {zones}'s dressing, cut and listed by concepts/stages/phnom-banan/scripts/pb_dress_day.py
import {{ {imports} }} from './phnom-banan-dress-make.js';

export const PHNOM_BANAN_{const}_DRESS = {{
"""
ORDER = ('behind', 'anchor', 'sink', 'lit')


def literal(value):
    if value is True:
        return 'true'
    if isinstance(value, str):
        return f"'{value}'"

    return str(value)


def options_of(piece):
    kept = [key for key in ORDER if piece.get(key)]

    return '{ ' + ', '.join(f'{key}: {literal(piece[key])}' for key in kept) + ' }' if kept else ''


def wrapped(names, indent=4, width=96):
    lines = ['']
    for name in names:
        if len(lines[-1]) + len(name) > width - indent and lines[-1]:
            lines.append('')
        lines[-1] = f'{lines[-1]} {name}'.strip()

    return ('\n' + ' ' * indent).join(lines)


def entry(key, names):
    frames, period, options = key
    text = f'`{wrapped(names)}`' if len(' '.join(names)) > 70 else f"'{' '.join(names)}'"
    call = f'playing({text}, {frames}, {period}' if frames else f'still({text}'

    return f'  ...{call}{", " + options if options else ""}),\n'


def table(const, zones, pieces):
    groups = defaultdict(list)
    for name, piece in pieces:
        groups[(piece['frames'], piece.get('period', 0), options_of(piece))].append(name)
    imports = ['playing'] if any(key[0] for key in groups) else []
    imports += ['still'] if any(not key[0] for key in groups) else []
    body = ''.join(entry(key, groups[key]) for key in sorted(groups))

    return HEAD.format(zones=zones, imports=', '.join(imports), const=const) + body + '};\n'


def write(made):
    pieces = defaultdict(list)
    for name, piece in made.items():
        if piece['group'] in TABLES:
            pieces[TABLES[piece['group']]].append((name, piece))
    zones = {'river': 'river bank', 'bridge': 'Sangker bridge', 'stair': 'naga stair and cliff path'}
    for (file, const), found in pieces.items():
        path = GAME / 'src' / 'data' / 'backdrops' / f'phnom-banan-dress-{file}.js'
        path.write_text(table(const, zones[file], found))
        subprocess.run(['npx', 'prettier', '--write', str(path)], check=True, capture_output=True)
