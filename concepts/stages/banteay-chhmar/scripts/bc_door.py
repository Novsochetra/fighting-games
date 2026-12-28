"""The sanctuary's west gate, the last door of the road: `props/doors/banteay-chhmar.png`, its turned
round twin, and `-gate.png`, the frames drawn over its doorway.

    ~/flux3-env/bin/python bc_door.py

From `chatgpt/west-gate.png` on its own painted pixels (one of them a sprite pixel, so nothing is
scaled): the jambs are made taller by repeating a stretch of their carving, the steps are drawn out
to the left into a flight the hero walks up, and a marigold swag is hung over the door.
"""
from pathlib import Path

from PIL import Image

from bc_art import GAME, painting, trimmed
from bc_door_day import gate_frames
from bc_door_hung import flame, garland

PAINTING = Path(__file__).resolve().parents[1] / 'chatgpt/west-gate.png'
# the painting's own pixels across it, and the colours it is kept in
ACROSS, COLOURS = 539, 24
# the rows of the jambs' carving that are said twice, so a fighter fits the doorway
TALLER = (100, 116)
# the painted bowl's flame came through the cut as a pale lump: this box of it takes the stone fourteen
# rows higher, before a flame of our own is drawn over the bowl
LUMP = (85, 146, 95, 156)
# the front steps: rows of each tread from the top one, its painted left end, and the column the drawn
# out tread starts at
TREADS = [(167, 175, 37, 30), (175, 183, 34, 20), (183, 192, 31, 10)]
CAP, RUN = 3, 14
# a honey stone, a shade quieter than the painting so the sanctuary's tower stays the louder
GRADE = (0.95, 0.95, 0.97)
DOORS = GAME / 'sprites/props/doors'


def taller(picture, rows):
    top, bottom = rows
    out = Image.new('RGBA', (picture.width, picture.height + bottom - top))
    out.paste(picture.crop((0, 0, picture.width, bottom)), (0, 0))
    out.paste(picture.crop((0, top, picture.width, picture.height)), (0, bottom))

    return out


def quieter(picture):
    out = picture.copy()
    pixels = out.load()
    for y in range(out.height):
        for x in range(out.width):
            red, green, blue, alpha = pixels[x, y]
            if alpha:
                pixels[x, y] = tuple(round(channel * grade)
                                     for channel, grade in zip((red, green, blue), GRADE)) + (alpha,)

    return out


def unlit_bowl(picture):
    left, top, right, bottom = LUMP
    picture.paste(picture.crop((left, top - 14, right, bottom - 14)), (left, top))

    return picture


def stair(picture):
    """Each tread is drawn on to the left in its own stones, its painted end cap moved to the new end."""
    painted = picture.copy()
    for top, bottom, end, start in TREADS:
        cap = painted.crop((end, top, end + CAP, bottom))
        stone = painted.crop((end + CAP, top, end + CAP + RUN, bottom))
        for x in range(start + CAP, end + CAP, RUN):
            picture.paste(stone.crop((0, 0, min(RUN, end + CAP - x), bottom - top)), (x, top))

        picture.paste(cap, (start, top))

    return picture


def gate():
    native = trimmed(painting(PAINTING, ACROSS, COLOURS))
    if native.size != (114, 176):
        raise SystemExit(f'the west gate came out {native.size}: measure its rows and columns again')

    built = stair(unlit_bowl(taller(native, TALLER)))

    return garland(quieter(built))


def main():
    door = gate()
    door.save(DOORS / 'banteay-chhmar.png', optimize=True)
    door.transpose(Image.FLIP_LEFT_RIGHT).save(DOORS / 'banteay-chhmar-out.png', optimize=True)

    frames = gate_frames(door) + flame(door.size)
    strip = Image.new('RGBA', (door.width * len(frames), door.height))
    for i, frame in enumerate(frames):
        strip.alpha_composite(frame, (i * door.width, 0))

    strip.save(DOORS / 'banteay-chhmar-gate.png', optimize=True)
    print(door.size, len(frames))


if __name__ == '__main__':
    main()
