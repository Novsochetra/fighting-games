"""The Riverbank's bamboo works out of ChatGPT's paintings of old bamboo (chatgpt/bamboo): the loading stage, the perch
and the water wheel with its stand and trough. A painting is only cut, set together, turned and lengthened at its own
size; the user's Pixelize then makes the pixels and the one set of colours for all of it (pb_one_sheet.py). Only the water
is made by code (pb_stream_wheel.py).

    ~/flux3-env/bin/python -B pb_bamboo.py
"""
import numpy as np
from PIL import Image

import pb_stream_wheel as stream
from pb_art import MISSION, cleared, labelled, save, trimmed
from pb_one_sheet import pixelized
from pb_true_pixels import swatch

INKS = 16
FRAMES = 12


def things(number, smallest=4000):
    """a painting's separate things, the greatest first; found at a quarter of its size, for speed"""
    picture = cleared(Image.open(MISSION / f'chatgpt/bamboo/bamboo-{number}.png'))
    small = picture.resize((picture.width // 4, picture.height // 4), Image.NEAREST)
    found = []
    for box in boxes(small, smallest / 16):
        found.append(trimmed(picture.crop([edge * 4 + pad for edge, pad in zip(box, (-4, -4, 4, 4))])))

    return sorted(found, key=lambda piece: -piece.width * piece.height)


def boxes(picture, smallest):
    labels, count = labelled(np.asarray(picture)[..., 3] > 0)
    out = []
    for one in range(1, count + 1):
        ys, xs = np.nonzero(labels == one)
        if len(ys) >= smallest:
            out.append((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))

    return out


def longer(picture, knee, posts, tall):
    """its posts drawn out to `tall` from the row `knee` down; `posts` are the columns they stand in"""
    out = Image.new('RGBA', (picture.width, tall))
    out.alpha_composite(picture.crop((0, 0, picture.width, knee)))
    for left, right in posts:
        leg = picture.crop((left, knee, right, picture.height))
        out.alpha_composite(leg.resize((leg.width, tall - knee), Image.NEAREST), (left, knee))

    return out


def legs(picture):
    """the columns of the posts, by what stands on the lowest rows"""
    foot = (np.asarray(picture)[-30:, :, 3] > 0).any(0)
    edges = np.flatnonzero(np.diff(np.concatenate([[0], foot, [0]])))

    return [(max(0, left - 8), right + 8) for left, right in zip(edges[::2], edges[1::2]) if right - left > 20]


def deck(piece, width, rise):
    """a deck `width` pixels across and `rise` from its walk line to its foot, still at the painting's size"""
    knee = round(piece.height * 0.62)

    return longer(piece, knee, legs(piece), round(rise * piece.width / width)), (width, rise)


def at_size(picture, factor):
    return picture.resize((round(picture.width * factor), round(picture.height * factor)), Image.LANCZOS)


def leaning(post, start, end):
    """a painted post from one place to another"""
    way = np.array(end, float) - start
    long = int(np.hypot(*way))
    piece = post.crop((0, max(0, post.height - long), post.width, post.height))
    turned = piece.rotate(np.degrees(np.arctan2(way[0], way[1])), Image.BICUBIC, expand=True)
    middle = (np.array(start) + end) / 2

    return turned, (round(middle[0] - turned.width / 2), round(middle[1] - turned.height / 2))


def works(scale):
    """what stands still: behind the wheel its far legs, before it the near ones and the trough on its stakes"""
    parts = things(3)
    trough, post = max(parts, key=lambda piece: piece.width), max(parts, key=lambda piece: piece.height)
    left, right, top = stream.TROUGH
    thin = post.resize((round(4.2 * scale), post.height), Image.LANCZOS)
    size = [round(edge * scale) for edge in stream.CELL]
    behind, before = Image.new('RGBA', size), Image.new('RGBA', size)
    hub = np.array(stream.HUB) * scale
    for sheet, reach, foot in ((behind, (-12, 28), 117), (before, (-22, 20), 118)):
        for across in reach:
            piece, spot = leaning(thin, hub - (0, 3 * scale), (hub[0] + across * scale, foot * scale))
            sheet.alpha_composite(piece, spot)

    body = at_size(trough, (right - left) * scale / trough.width)
    for share in (0.107, 0.5, 0.913):
        x = left * scale + body.width * share
        piece, spot = leaning(thin, (x, (top + 13) * scale), (x - 2 * scale, 118 * scale))
        before.alpha_composite(piece, spot)
    before.alpha_composite(body, (round(left * scale), round((top - 3) * scale)))

    return behind, before


def wheel_frames():
    wheel = max(things(2), key=lambda piece: piece.width)
    scale = wheel.width / (2 * (stream.RIM + 5))
    side = wheel.width + 60
    square = Image.new('RGBA', (side, side))
    square.alpha_composite(wheel, ((side - wheel.width) // 2, (side - wheel.height) // 2))
    behind, before = works(scale)
    spot = [round(edge * scale - side / 2) for edge in stream.HUB]
    drawn = []
    for frame in range(FRAMES):
        sheet = behind.copy()
        turned = square.rotate(-frame * 360 / 16 / FRAMES, Image.BICUBIC)
        sheet.alpha_composite(turned.crop((max(0, -spot[0]), max(0, -spot[1]), side, side)), [max(0, edge) for edge in spot])
        sheet.alpha_composite(before)
        drawn.append((sheet, tuple(stream.CELL)))

    return drawn


def bucket_at(angle):
    """where a painted bucket's mouth is: inside the rim, a little ahead of its spoke"""
    mouth = np.array(stream.spot_at(angle + 0.1, stream.RIM - 5))

    return mouth, mouth


def wet(picture, frame):
    stream.TUBES, stream.tube_at = 16, bucket_at
    values = np.zeros((stream.CELL[1], stream.CELL[0], 4), np.uint8)
    given = np.asarray(picture)[:stream.CELL[1], :stream.CELL[0]]
    values[:given.shape[0], :given.shape[1]] = given
    turn = np.radians(frame * 360 / 16 / FRAMES)
    stream.foot(values, frame)
    stream.drips(values, frame)
    stream.pour(values, turn, frame)
    stream.trough_water(values, frame)

    return Image.fromarray(values)


def solid_of(picture):
    values = np.asarray(picture)

    return values[values[..., 3] > 0][:, :3]


if __name__ == '__main__':
    stage, perch = things(1)[:2]
    parts = [deck(stage, 150, 56), deck(perch, 56, 48), *wheel_frames()]
    stage, perch, *frames = pixelized('bamboo-riverbank', parts, INKS)
    save(stage, 'decks/pbRiverStage144.png')
    save(perch, 'decks/pbRiverPerch48.png')
    for frame, picture in enumerate(frames):
        save(wet(picture, frame), f'fx/water-wheel-{frame}.png')
    swatch(np.unique(np.concatenate([solid_of(picture) for picture in (stage, perch, *frames)]), axis=0), 'bamboo')
