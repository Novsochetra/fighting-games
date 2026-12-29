"""Writes the dress tables of the three zones from the pieces themselves, so names, frames, flame
spots and sinks can never drift from the pictures.
"""
from pb_art import GAME

DATA = GAME.parent / 'src/data/backdrops'
OPTIONS = ('lit', 'sink', 'behind')


def js_value(value):
    if value is True:
        return 'true'
    if isinstance(value, (list, tuple)):
        return '[' + ', '.join(js_value(part) for part in value) + ']'

    return str(value)


def options_of(look):
    """The table's options as JavaScript, empty when the piece has none."""
    parts = [f'{key}: {js_value(look[key])}' for key in OPTIONS if look.get(key)]

    return '{ ' + ', '.join(parts) + ' }' if parts else ''


def wrapped(names, width=88):
    lines = ['']
    for name in names:
        if len(lines[-1]) + len(name) > width:
            lines.append('')
        lines[-1] += (' ' if lines[-1] else '') + name

    return '\n     '.join(lines)


def call(kind, names, look):
    options = options_of(look)
    last = f', {options}' if options else ''
    if kind == 'still':
        return f'  ...still(\n    `{wrapped(names)}`{last},\n  ),'

    count, period = kind

    return f'  ...playing(`{wrapped(names)}`, {count}, {period}{last}),'


def entries(pieces):
    """Pieces that are written alike share one call."""
    groups = {}
    for name, look in pieces.items():
        count = len(look['frames'])
        kind = 'still' if count == 1 else (count, look['period'])
        groups.setdefault((kind, options_of(look)), []).append((name, look))

    return [call(kind, [name for name, _ in group], group[0][1]) for (kind, _), group in groups.items()]


def table(filename, constant, header, pieces, extra=()):
    imports = sorted([('./phnom-banan-dress-make.js', 'playing, still')] + [(path, name) for name, path in extra])
    lines = [f'// {line}' for line in header]
    lines += [f"import {{ {names} }} from '{path}';" for path, names in imports]
    lines += ['', f'export const {constant} = {{']
    lines += [f'  ...{name},' for name, _ in extra]
    lines += entries(pieces) + ['};', '']
    (DATA / filename).write_text('\n'.join(lines))
