"""The bee-eater at the raiders' tunnel, a size down from the painted one so the forest looks as tall as it is.

    dress/fo-bee-eater-0..3.png   at rest, looking up, its tail flicked, preening; the twig is its row 13

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_birds.py
"""
from sp_zone_forest_ink import canvas, put, saved

TONES = {
    'l': 'c4c46c', 'G': '96aa48', 'g': '6e8c40', 'D': '45643c', 't': '4a8c84', 'T': '2a525a', 'y': 'e0b860',
    'k': '1c2a30', 'b': '8a6248', 'B': '54443c',
}
HEAD = ['......llGg....', '.....lGGGgD...', '.kkkkkkkkgD...', '...kkyyGGgD...', '.....yyyGgDD..']
UP = ['.kk...lGGg....', '...kkkGGGgD...', '.....kkkkgD...', '.....yykGgD...', '.....yyyGgDD..']
PREENING = ['..............', '.......lGGg...', '......lGGGgD..', '.....yGkkkgD..', '.....yykkgDD..']
BODY = [
    '.....lGGGggD..', '....lGGGtggDD.', '....lGGtttgDD.', '....lGGttggDD.', '.....GGttggD..', '.....gGgtgDD..', '......ggggDT..',
    '......gkgkTT..', '.bbbbbbbbbbbb.', '..BB..BBtTBB..',
]
TAIL = ['........tTT...', '........tTT...', '.........tT...', '.........tTT..', '..........tT..', '..........tT..', '...........T..']
FLICKED = ['........tTT...', '.........tTT..', '..........tT..', '..........tTT.', '...........tT.', '...........tT.', '............T.']
FRAMES = [HEAD + BODY + TAIL, UP + BODY + TAIL, HEAD + BODY + FLICKED, PREENING + BODY + TAIL]


def drawn(rows):
    array = canvas(len(rows[0]), len(rows))
    for y, row in enumerate(rows):
        for x, tone in enumerate(row):
            if tone in TONES:
                put(array, x, y, TONES[tone])

    return array


if __name__ == '__main__':
    for frame, rows in enumerate(FRAMES):
        saved(drawn(rows), f'dress/fo-bee-eater-{frame}.png')
