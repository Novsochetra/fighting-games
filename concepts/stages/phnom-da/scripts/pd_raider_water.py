"""What gives a Reed Diver away, as two strips for the game's effects: the reed he breathes through,
quiet and then with his bubbles round it, in three makes (`pd_raider_reeds.py`), and the fish that takes fright a moment before he comes.

    ~/flux3-env/bin/python pd_raider_water.py

They are set together from the flood's own small pictures (`pd_fx.py`) and the fish of the dressing
(`pd_dress_water*.py`), so they keep the flood's one colour. A pixel of theirs is one of the game's.
"""
from PIL import Image

from pd_art import GAME, home
from pd_raider_reeds import REEDS, reed

FX = GAME / 'sprites/fx'
# the reed's frame, and the row and column of it that lie on the water's line over the diver
REED = {'size': (40, 28), 'x': 20, 'line': 21}
FISH = {'size': (56, 40), 'x': 10, 'line': 35}
# (picture, its middle's distance from the diver, its lowest row over the line)
LEAP = [
    [('fx/splash-s-0', 0, -1)],
    [('fx/splash-s-1', 0, -1), ('dress/fish-0', 1, 1)],
    [('fx/splash-s-2', 0, -1), ('dress/fish-0', 6, 9)],
    [('fx/splash-s-3', 0, -1), ('dress/fish-1', 13, 15)],
    [('fx/splash-s-4', 0, -1), ('dress/fish-1', 19, 14)],
    [('dress/fish-2', 26, 8)],
    [('fx/splash-s-0', 32, -1), ('dress/fish-2', 31, -2)],
    [('fx/splash-s-2', 33, -1)],
    [('fx/splash-s-4', 33, -1)],
]


def picture(name):
    return Image.open(home(f'{name}.png')).convert('RGBA')


def laid(frame, piece, place, along, over):
    """The piece on the frame; nothing of a fish shows under the line."""
    left = place['x'] + along - piece.width // 2
    top = place['line'] - over - piece.height + 1
    shown = max(0, min(piece.height, place['line'] + 1 - top)) if over < 0 else piece.height
    frame.alpha_composite(piece.crop((0, 0, piece.width, shown)), (left, top))


def reed_frame(kind, beat, stirred):
    frame = Image.new('RGBA', REED['size'])
    # the reed's line is its row 17 of 24, the bubbles' row 9 of 14
    frame.alpha_composite(reed(kind, beat), (REED['x'] - 7, REED['line'] - 17))
    if stirred:
        near, far = picture(f'fx/bubbles-{beat}'), picture(f'fx/bubbles-{(beat + 2) % 4}')
        frame.alpha_composite(near, (REED['x'] - 18, REED['line'] - 9))
        frame.alpha_composite(far.transpose(Image.FLIP_LEFT_RIGHT), (REED['x'] + 3, REED['line'] - 9))

    return frame


def fish_frame(pieces):
    frame = Image.new('RGBA', FISH['size'])
    for name, along, over in pieces:
        laid(frame, picture(name), FISH, along, over)

    return frame


def strip(frames, name):
    wide, high = frames[0].size
    out = Image.new('RGBA', (wide * len(frames), high))
    for i, frame in enumerate(frames):
        out.paste(frame, (i * wide, 0))

    out.save(FX / f'{name}.png', optimize=True)
    print(name, out.size, len(frames))


def main():
    strip([reed_frame(kind, beat, stirred) for kind in range(len(REEDS)) for stirred in (False, True) for beat in range(4)], 'reedTell')
    strip([fish_frame(pieces) for pieces in LEAP], 'reedFish')


if __name__ == '__main__':
    main()
