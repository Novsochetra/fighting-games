"""What the bridges, the slabs and the sacks share: small pictures written as rows of letters, a turn that loses no
pixel, and the line round a picture.
"""
from PIL import Image

CLEAR = (0, 0, 0, 0)


def picture(rows, inks):
    lines = rows.strip('\n').split('\n')
    image = Image.new('RGBA', (max(map(len, lines)), len(lines)), CLEAR)
    for y, line in enumerate(lines):
        for x, letter in enumerate(line):
            if letter not in ' .':
                image.putpixel((x, y), inks[letter])

    return image


def sheared(image, slope, axis):
    """Every row (or column) moved whole by a slope: no pixel is lost and none is made."""
    reach = abs(slope) * (image.height if axis == 'x' else image.width)
    pad = int(reach) + 1
    size = (image.width + 2 * pad, image.height) if axis == 'x' else (image.width, image.height + 2 * pad)
    out = Image.new('RGBA', size, CLEAR)
    middle = (image.height if axis == 'x' else image.width) / 2
    for i in range(image.height if axis == 'x' else image.width):
        move = round((i - middle) * slope)
        if axis == 'x':
            out.paste(image.crop((0, i, image.width, i + 1)), (pad + move, i))
        else:
            out.paste(image.crop((i, 0, i + 1, image.height)), (i, pad + move))

    return out


def neighbours(image, spot):
    x, y = spot
    for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= x + i < image.width and 0 <= y + j < image.height:
            yield x + i, y + j


def relined(image, line):
    """The outer line taken off and drawn again one pixel thick, as shears leave it broken."""
    size = (image.width + 2, image.height + 2)
    out = Image.new('RGBA', size, CLEAR)
    out.paste(image, (1, 1))
    spots = [(x, y) for y in range(size[1]) for x in range(size[0])]
    solid = lambda spot: out.getpixel(spot)[3] > 0
    edge = [spot for spot in spots if out.getpixel(spot) == line and
            not all(solid(near) for near in neighbours(out, spot))]
    for spot in edge:
        out.putpixel(spot, CLEAR)

    crumbs = [spot for spot in spots if solid(spot) and sum(map(solid, neighbours(out, spot))) < 2]
    for spot in crumbs:
        out.putpixel(spot, CLEAR)

    ring = [spot for spot in spots if not solid(spot) and any(solid(near) for near in neighbours(out, spot))]
    for spot in ring:
        out.putpixel(spot, line)

    return out


def closed_line(frame, line, spared=lambda x, y: False):
    """The outer line drawn on wherever a light pixel stands bare against the air, and lone crumbs swept off."""
    solid = {(x, y) for y in range(frame.height) for x in range(frame.width) if frame.getpixel((x, y))[3]}
    crumbs = {spot for spot in solid if not spared(*spot) and not any(near in solid for near in neighbours(frame, spot))}
    bare = [spot for spot in solid - crumbs if sum(frame.getpixel(spot)[:3]) > 150 and not spared(*spot)]
    for spot in crumbs:
        frame.putpixel(spot, CLEAR)

    for spot in bare:
        for near in neighbours(frame, spot):
            if near not in solid:
                frame.putpixel(near, line)


def leaned(image, lean, line):
    """Turned to the left by shears; `lean` 0.3 is about 17 degrees. Middle stays in the middle."""
    return relined(sheared(sheared(image, lean, 'x'), -lean, 'y'), line) if lean else image
