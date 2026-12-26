"""An atlas module of more lines than a file of the repo may have (150) is written as several.

The strips past its middle go to `<id>-more.js` beside it, and it takes them in after its own; a
second half still too long goes on the same way, to `<id>-more-more.js`.
"""

import os

MOST_LINES = 150
# the most lines of strips the first half of a longer one takes
MOST_STRIPS = 133
OPENS = '  [\n'


def fitted(path, text):
    """The text to write at `path`: as it is, or its first half with the second one written."""
    if text.count('\n') <= MOST_LINES:
        return text

    more = path.removesuffix('.js') + '-more.js'
    header, body = text.split('export const PIECES = [\n')
    strips = body.removesuffix('];\n').split(OPENS)[1:]
    lines = [strip.count('\n') + 1 for strip in strips]
    room = min(sum(lines) / 2, MOST_STRIPS)
    first = next(i for i in range(len(strips)) if sum(lines[: i + 1]) > room)
    with open(more, 'w') as out:
        rest = ''.join(OPENS + strip for strip in strips[first:])
        out.write(fitted(more, header + 'export const PIECES = [\n' + rest + '];\n'))

    return (
        header
        + f"import {{ PIECES as MORE }} from './{os.path.basename(more)}';\n\nexport const PIECES = [\n"
        + ''.join(OPENS + strip for strip in strips[:first])
        + '  ...MORE,\n];\n'
    )
