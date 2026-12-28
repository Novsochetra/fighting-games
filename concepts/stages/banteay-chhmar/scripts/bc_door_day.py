"""What the west gate's doorway shows: its two stone leaves, a false door's rib of lotus bosses down
their meeting edges, sliding into the jambs on the morning that has come back, and the light it lays
on the jambs and the flight below.
"""
from PIL import Image, ImageDraw

# the doorway in the door's own pixels: left, top, right, bottom, the last two past its end
OPENING = (45, 85, 71, 166)
# how far each leaf has slid into its jamb, frame by frame, and how far the light has come down
SLID = (0, 1, 3, 6, 10, 13)
LIGHT = (0, 1, 1, 2, 2, 3)
REACH = (0, 9, 17, 26)

EDGE, DEEP, BODY, LIT, HIGH = (56, 46, 36), (92, 76, 54), (122, 102, 70), (154, 130, 86), (190, 164, 108)
BRONZE, GLEAM = (168, 122, 58), (228, 188, 104)
SKY = [(0, (190, 220, 222)), (13, (214, 232, 218)), (25, (236, 240, 214)), (35, (255, 244, 204))]
LAND = [(48, (238, 214, 142)), (54, (220, 188, 116)), (61, (250, 226, 172)), (68, (202, 178, 100)),
        (73, (255, 238, 190))]
FAR_TREE, NEAR_TREE = (176, 194, 150), (142, 168, 126)


def panel(draw, top):
    draw.rectangle((2, top, 8, top + 29), fill=DEEP)
    draw.line((2, top, 8, top), fill=EDGE)
    draw.line((2, top, 2, top + 29), fill=EDGE)
    draw.line((3, top + 29, 8, top + 29), fill=LIT)
    draw.line((8, top + 1, 8, top + 29), fill=LIT)
    middle = top + 15
    draw.polygon([(5, middle - 7), (7, middle), (5, middle + 7), (3, middle)], fill=BODY)
    draw.line((3, middle, 5, middle - 7), fill=HIGH)
    draw.line((5, middle - 2, 5, middle + 2), fill=HIGH)


def leaf():
    """The left one; its right neighbour is this turned round."""
    height = OPENING[3] - OPENING[1]
    picture = Image.new('RGBA', (13, height), (*BODY, 255))
    draw = ImageDraw.Draw(picture)
    panel(draw, 5)
    panel(draw, 46)
    draw.line((0, 0, 0, height), fill=DEEP)
    draw.line((1, 1, 9, 1), fill=LIT)
    draw.line((1, height - 2, 9, height - 2), fill=DEEP)
    # the ring on the middle rail
    draw.rectangle((4, 38, 7, 42), fill=EDGE)
    draw.rectangle((4, 37, 6, 40), fill=BRONZE)
    draw.point((4, 37), fill=GLEAM)
    draw.point((5, 39), fill=EDGE)
    # the rib the two leaves shut on
    draw.line((10, 0, 10, height), fill=EDGE)
    draw.line((11, 0, 11, height), fill=LIT)
    draw.line((12, 0, 12, height), fill=DEEP)
    for row in range(7, height - 4, 13):
        draw.polygon([(11, row - 3), (12, row), (11, row + 3), (10, row)], fill=HIGH)
        draw.point((11, row + 1), fill=BRONZE)

    draw.line((0, 0, 12, 0), fill=EDGE)
    draw.line((0, height - 1, 12, height - 1), fill=EDGE)

    return picture


def palm(draw, x, head):
    """A sugar palm far off: a thin trunk and a ball of stiff fan leaves with the sky showing between."""
    draw.line((x, head, x, 49), fill=NEAR_TREE)
    draw.ellipse((x - 2, head - 2, x + 2, head + 1), fill=NEAR_TREE)
    for dx, dy in ((-5, -1), (5, -1), (-4, -4), (4, -4), (-1, -5), (2, -5), (-4, 3), (4, 3)):
        draw.line((x, head, x + dx, head + dy), fill=NEAR_TREE)

    draw.line((x - 1, head + 2, x - 1, head + 4), fill=FAR_TREE)


def morning():
    """The open road home, flat from the side: sky, far trees, paddy, the road and the sill in the sun."""
    width, height = OPENING[2] - OPENING[0], OPENING[3] - OPENING[1]
    picture = Image.new('RGBA', (width, height))
    draw = ImageDraw.Draw(picture)
    for top, colour in SKY + LAND:
        draw.rectangle((0, top, width, height), fill=colour)

    for x, y, radius in ((1, 48, 7), (9, 50, 5), (16, 47, 6), (25, 49, 8)):
        draw.ellipse((x - radius, y - radius // 2 - 2, x + radius, y + 2), fill=FAR_TREE)

    draw.rectangle((0, 48, width, 49), fill=NEAR_TREE)
    palm(draw, 8, 29)
    palm(draw, 19, 38)
    for x, y, run in ((2, 57, 7), (14, 58, 9), (5, 65, 11), (17, 71, 6), (1, 77, 8)):
        draw.line((x, y, x + run, y), fill=(255, 250, 220))

    # the lintel's shadow, and the warm edge the light leaves on the jambs' faces
    draw.line((0, 0, width, 0), fill=(150, 132, 100))
    draw.line((0, 1, width, 1), fill=(176, 196, 186))
    draw.line((0, 2, 0, height), fill=(255, 252, 230))
    draw.line((width - 1, 2, width - 1, height), fill=(236, 214, 160))

    return picture


def brighter(colour, warmth):
    red, green, blue = colour[:3]

    return (min(255, round(red * (1 + 0.1 * warmth) + 8 * warmth)),
            min(255, round(green * (1 + 0.09 * warmth) + 6 * warmth)),
            min(255, round(blue * (1 + 0.03 * warmth))), 255)


def lit_places(strength):
    """Where the light falls: the jambs beside the doorway, then down the flight, wider a step at a time."""
    left, top, right, bottom = OPENING
    for y in range(top, bottom):
        yield from ((x, y, 1) for x in (left - 3, left - 2, right + 1, right + 2))

    for y in range(bottom, bottom + REACH[strength]):
        spread = 2 + (y - bottom) // 8 * 4
        yield from ((x, y, 2 if (y - bottom) < 8 else 1) for x in range(left - spread, right + spread))


def spill(frame, door, strength):
    if not strength:
        return

    for x, y, warmth in lit_places(strength):
        if 0 <= x < door.width and y < door.height and door.getpixel((x, y))[3]:
            frame.putpixel((x, y), brighter(door.getpixel((x, y)), warmth))


def doorway(slid):
    width, height = OPENING[2] - OPENING[0], OPENING[3] - OPENING[1]
    picture = morning() if slid else Image.new('RGBA', (width, height))
    half = width // 2
    if slid < half:
        stone = leaf()
        picture.alpha_composite(stone.crop((slid, 0, half, height)), (0, 0))
        picture.alpha_composite(stone.transpose(Image.FLIP_LEFT_RIGHT).crop((0, 0, half - slid, height)),
                                (half + slid, 0))

    return picture


def gate_frames(door):
    frames = []
    for slid, strength in zip(SLID, LIGHT):
        frame = Image.new('RGBA', door.size)
        frame.alpha_composite(doorway(slid), OPENING[:2])
        spill(frame, door, strength)
        frames.append(frame)

    return frames
