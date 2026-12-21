"""The decks, the barricade and the log dam of Phnom Kulen's road, cut from the ChatGPT pictures in
../chatgpt/ (cleaned by Pixelize to at most 32 colours; prompts.md says how). All are drawn at the
fighters' density, two pixels to a world pixel. `python3 chatgpt_road_pieces.py`.
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
PICTURES = HERE.parent / 'chatgpt'
SPRITES = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/sprites'
CLEAR = (0, 0, 0, 0)

DECK_WIDTH = 160
ACROSS, DOWN = Image.Transpose.FLIP_LEFT_RIGHT, Image.Transpose.FLIP_TOP_BOTTOM
# each deck's rows in the picture; where its legs are too short for the road, the rows of them drawn
# again below themselves, how each copy is turned, and the columns of the two legs on the cut deck.
# The posts' copies turn upside down and back, so their grain runs on; the stones' copy turns
# sideways, so the same stones never stand twice in a column and keep their light from above
DECKS = {
    'oldtimber': ((28, 85), (60, 70), [DOWN, None, DOWN, None], [(8, 28), (131, 151)]),
    'lingaslab': ((103, 168), None, [], []),
    'mossledge': ((184, 250), (217, 241), [ACROSS], [(6, 36), (123, 154)]),
}
FENCE_FRAME = (80, 84)
# two of the dam's logs are left out, so the water under its gate still shows on the screen
DAM_LOGS = (162, 201)


def open_picture(name):
    return Image.open(PICTURES / f'chatgpt-{name}.png').convert('RGBA')


def trimmed(piece):
    return piece.crop(piece.getbbox())


# only the legs' own columns are copied, without the roots and ferns that hang beside them
def with_longer_legs(deck, rows, turns, legs):
    first, last = rows
    longer = len(turns) * (last - first)
    out = Image.new('RGBA', (deck.width, deck.height + longer), CLEAR)
    out.paste(deck.crop((0, 0, deck.width, last)), (0, 0))
    out.paste(deck.crop((0, last, deck.width, deck.height)), (0, last + longer))
    for left, right in legs:
        leg = deck.crop((left, first, right, last))
        for index, turn in enumerate(turns):
            copy = leg if turn is None else leg.transpose(turn)
            out.paste(copy, (left, last + index * leg.height))

    return out


def deck(picture, span, rows, turns, legs):
    top, bottom = span
    piece = picture.crop((0, top, picture.width, bottom))
    left, _, right, _ = piece.getbbox()
    middle = (left + right) // 2
    centred = piece.crop((middle - DECK_WIDTH // 2, 0, middle + DECK_WIDTH // 2, piece.height))

    return with_longer_legs(centred, [row - top for row in rows], turns, legs) if rows else centred


def columns_of(picture):
    filled = [x for x in range(picture.width) if picture.crop((x, 0, x + 1, picture.height)).getbbox()]
    starts = [x for x in filled if x - 1 not in filled]
    ends = [x + 1 for x in filled if x + 1 not in filled]

    return list(zip(starts, ends))


def barricade(picture):
    width, height = FENCE_FRAME
    pieces = [trimmed(picture.crop((left, 0, right, picture.height))) for left, right in columns_of(picture)]
    if len(pieces) != 3:
        raise SystemExit(f'found {len(pieces)} pieces, not 3')

    sheet = Image.new('RGBA', (width * 3, height), CLEAR)
    for index, piece in enumerate(pieces):
        sheet.paste(piece, (index * width + (width - piece.width) // 2, height - piece.height))

    return sheet


def dam(picture):
    first, last = DAM_LOGS
    out = Image.new('RGBA', (picture.width, picture.height - (last - first)), CLEAR)
    out.paste(picture.crop((0, 0, picture.width, first)), (0, 0))
    out.paste(picture.crop((0, last, picture.width, picture.height)), (0, first))

    return trimmed(out)


def save(piece, path):
    piece.save(SPRITES / path, optimize=True)
    print(path, piece.size, len({pixel for pixel in piece.get_flattened_data() if pixel[3]}), 'colours')


def main():
    decks = open_picture('decks')
    for name, cut in DECKS.items():
        save(deck(decks, *cut), f'platforms/{name}.png')

    save(barricade(open_picture('barricade')), 'lake/kulen-fence.png')
    save(dam(open_picture('dam')), 'props/kulen-dam.png')


if __name__ == '__main__':
    main()
