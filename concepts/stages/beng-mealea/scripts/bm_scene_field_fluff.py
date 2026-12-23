"""What the great silk-cotton tree lets go at noon: its seeds, each in a tuft of white silk that turns over as it sails
through the beams."""
import numpy as np
from PIL import Image

SILK = dict(w=(255, 252, 226), s=(226, 226, 184), d=(150, 168, 128), n=(104, 84, 50))
TURNS = (
    ('.sw.', 'swww', 'dwws', '.dn.'), ('.ws.', 'wwws', 'swwd', '.nd.'), ('sww.', 'wwws', '.wnd', '..d.'), ('.sws', 'wwww', 'dnw.', '.d..'),
)


def tuft(rows):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out[y, x] = (*SILK[letter], 255)

    return Image.fromarray(out)


FLUFF = {f'field-silk-{i}': lambda rows=rows: tuft(rows) for i, rows in enumerate(TURNS)}
