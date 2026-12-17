"""Ta Prohm's own breakables, cut from ../chatgpt/chatgpt-props.png: an offering urn, a looters' crate
with a carved head, a bronze incense bowl and a cloth bundle, each whole and broken. The picture is
ChatGPT's, cleaned by Pixelize onto its own pixels (`pixelize props.webp --colours 48`). They are
half the size of the game's, so the pieces are halved here, their dark lines and outlines kept.
`python3 chatgpt_props.py`.
"""
from collections import Counter

from PIL import Image

from chatgpt_tiles import CLEAR, HERE, open_picture, without_magenta

OUT = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/sprites/lake'
FRAME = (48, 32)
# the frames as road-prop-sprites.js reads them: jar, crate, basket and sack, each whole then broken
FRAMES = 8


# a pixel this dark is a line of the drawing, which a shrink must not average away
LINE = 60


def lightness(colour):
    red, green, blue = colour[:3]

    return (red * 299 + green * 587 + blue * 114) // 1000


def block_colour(block):
    solid = [colour for colour in block if colour[3]]
    if len(solid) < 2:
        return CLEAR

    lines = [colour for colour in solid if lightness(colour) < LINE]
    if len(lines) >= 2:
        return min(lines, key=lightness)

    return Counter(solid).most_common(1)[0][0]


def halved(piece):
    out = Image.new('RGBA', ((piece.width + 1) // 2, (piece.height + 1) // 2), CLEAR)
    for y in range(out.height):
        for x in range(out.width):
            block = [piece.getpixel((min(2 * x + i, piece.width - 1), min(2 * y + j, piece.height - 1))) for j in (0, 1) for i in (0, 1)]
            out.putpixel((x, y), block_colour(block))

    return out


def outlined(piece, outline):
    out = piece.copy()
    clear = lambda x, y: not (0 <= x < piece.width and 0 <= y < piece.height) or piece.getpixel((x, y))[3] == 0
    for y in range(piece.height):
        for x in range(piece.width):
            edge = any(clear(x + i, y + j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if piece.getpixel((x, y))[3] and edge:
                out.putpixel((x, y), outline)

    return out


def columns_of(picture):
    filled = [x for x in range(picture.width) if picture.crop((x, 0, x + 1, picture.height)).getbbox()]
    spans, first = [], filled[0]
    for left, right in zip(filled, filled[1:]):
        if right > left + 1:
            spans.append((first, left + 1))
            first = right

    return [*spans, (first, filled[-1] + 1)]


def framed(piece):
    width, height = FRAME
    if piece.width > width or piece.height > height:
        raise SystemExit(f'a piece of {piece.size} does not fit a frame of {FRAME}')

    frame = Image.new('RGBA', FRAME, CLEAR)
    frame.paste(piece, ((width - piece.width) // 2, height - piece.height), piece)

    return frame


def main():
    picture = open_picture('chatgpt-props', without_magenta, scale=1)
    pieces = [picture.crop((left, 0, right, picture.height)) for left, right in columns_of(picture)]
    if len(pieces) != FRAMES:
        raise SystemExit(f'found {len(pieces)} pieces, not {FRAMES}')

    outline = min((colour for colour in picture.get_flattened_data() if colour[3]), key=lightness)
    sheet = Image.new('RGBA', (FRAME[0] * FRAMES, FRAME[1]), CLEAR)
    for index, piece in enumerate(pieces):
        small = outlined(halved(piece.crop(piece.getbbox())), outline)
        sheet.paste(framed(small), (index * FRAME[0], 0))

    sheet.save(OUT / 'tp-breakables.png')
    print('tp-breakables', sheet.size)


if __name__ == '__main__':
    main()
