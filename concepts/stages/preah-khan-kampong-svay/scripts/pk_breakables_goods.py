"""What else the raiders pack and what the villagers carry, so that a crate on this road is always food: the masons' tool
chest, mats rolled up and tied and a cane basket under a cloth, each whole and broken. The tools are out of
the painting, the rest is laid pixel by pixel. Used by `pk_breakables.py`.
"""
import math

from PIL import Image

from pk_breakables_crate import CORD, LINE, WOOD, of_wood
from pk_breakables_ware import turned
from pk_props_lib import CLEAR, cut, ink, is_edge, outlined, trimmed

LOOTERS = 'pk-dress-looters-r2b'
MALLET, HEAD, HANDLE = (170, 0, 194, 44), (5, 26, 20, 36), (9, 3, 15, 26)
BOARD = [ink(code) for code in WOOD]
IRON = ('1c2224', '39464a', '5d6c6c', '8f9c92')
REED = ('2a2018', '5a4224', '86683a', 'ac8c50', 'cbb070', 'e4d094')
CANE = [ink(code) for code in ('4a3018', '6e4a24', '946a34', 'b88c48', 'd8b268')]
CLOTH = [ink(code) for code in ('5f5644', '857652', 'aa9468', 'c9b07e', 'dcc794')]
# the chest's front, row by row, as steps of the wood: a lid's rim, two boards and the foot
FRONT = (0, 6, 5, 1, 5, 4, 1, 5, 4, 1, 0)
CHEST, FRAME_HIGH = 28, 30


def stepped(step, across):
    """Down in the shade at the left, up in the sun at the right."""
    step -= 2 if across < 0.16 else 1 if across < 0.42 else 0

    return max(0, min(7, step + (across > 0.92)))


def chest_front():
    out = Image.new('RGBA', (CHEST, len(FRONT)), CLEAR)
    for y, row in enumerate(FRONT):
        for x in range(CHEST):
            batten = x in (3, 4, 5, 22, 23, 24)
            step = 5 if batten and 0 < y < len(FRONT) - 1 else row
            if x in (2, 6, 21, 25) and y > 2:
                step = 1
            elif not batten and step > 2 and (x * 7 + y * 13) % 11 == 0:
                step -= 1
            out.putpixel((x, y), LINE if step == 0 or x in (0, CHEST - 1) else BOARD[max(1, stepped(step, x / CHEST))])
    for x in (4, 23):
        for y in (4, 8):
            out.putpixel((x, y), ink(IRON[1]))
    # the cord it is carried by, hanging from two knots
    for x, y in ((10, 5), (11, 6), (12, 7), (13, 7), (14, 7), (15, 7), (16, 6), (17, 5), (10, 4), (17, 4)):
        out.putpixel((x, y), CORD[(x + y) % 2])
        out.putpixel((x, y + 1), CORD[2])

    return out


def mallet(long):
    """Standing on its head, as a mason leaves it, with so much of its handle."""
    painted = of_wood(cut(LOOTERS, MALLET))
    head, handle = painted.crop(HEAD), painted.crop(HANDLE).crop((0, 0, HANDLE[2] - HANDLE[0], long))
    out = Image.new('RGBA', (head.width, head.height + long), CLEAR)
    out.alpha_composite(head, (0, long))
    out.alpha_composite(handle, (HANDLE[0] - HEAD[0], 0))

    return out


def lid():
    """Shut, a little wider than the box, with the two battens over it and an iron hasp down the front."""
    out = Image.new('RGBA', (CHEST + 2, 5), CLEAR)
    for y, step in enumerate((0, 6, 5, 3, 0)):
        for x in range(out.width):
            batten = x in (4, 5, 6, 23, 24, 25)
            tone = min(7, step + 1) if batten and step else step
            edge = tone == 0 or x in (0, out.width - 1)
            out.putpixel((x, y), LINE if edge else BOARD[max(1, stepped(tone, x / out.width))])
    for x, y, tone in ((14, 2, 3), (15, 2, 3), (14, 3, 2), (15, 3, 1)):
        out.putpixel((x, y), ink(IRON[tone]))

    return out


def chest():
    """The mason's box, shut, and on it his mallet and a wedge of iron."""
    front, cover, tool = chest_front(), lid(), mallet(5)
    out = Image.new('RGBA', (cover.width, FRAME_HIGH), CLEAR)
    top = out.height - front.height - cover.height + 1
    out.alpha_composite(front, (1, out.height - front.height))
    out.alpha_composite(cover, (0, top))
    out.alpha_composite(tool, (3, top - tool.height + 1))
    for y, (left, right) in enumerate(((21, 26), (19, 27), (19, 27))):
        for x in range(left, right):
            out.putpixel((x, top - 3 + y), LINE if x in (left, right - 1) and y else ink(IRON[3 if y == 0 else 2]))

    return trimmed(out)


def broken_chest(slats):
    """Its boards in a heap and the mallet across them."""
    laid = mallet(18).transpose(Image.Transpose.ROTATE_270)
    out = Image.new('RGBA', (slats.width, slats.height + 6), CLEAR)
    out.alpha_composite(slats, (0, out.height - slats.height))
    out.alpha_composite(laid, (1, out.height - laid.height - slats.height // 2 + 3))

    return trimmed(out)


def rolled(size=12):
    """A mat of split reed rolled up, seen from its end: the turns of it, light at the upper right."""
    out = Image.new('RGBA', (size, size), CLEAR)
    tones = [ink(code) for code in REED]
    middle = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            across, down = x - middle, y - middle
            away = math.hypot(across, down)
            if away > size / 2:
                continue
            # one turn of the roll is two pixels of reed and one of shade
            turn = (away + math.atan2(down, across) / math.tau * 3) % 3
            lit = round(3.4 + (across - down) * 0.22)
            out.putpixel((x, y), tones[1] if turn < 1 and away < 4.6 else tones[max(2, min(5, lit))])

    return outlined(out, tones[0])


def mats():
    """Three rolled mats, one on two, held by one cord."""
    roll = rolled()
    out = Image.new('RGBA', (24, 22), CLEAR)
    out.alpha_composite(roll, (6, 0))
    out.alpha_composite(roll, (0, 10))
    out.alpha_composite(roll.transpose(Image.Transpose.ROTATE_270), (12, 10))
    for y in range(9, 21):
        for x in (1, 22) if y in range(12, 20) else ():
            out.putpixel((x, y), CORD[y % 2])
    # the cord goes over the upper one and in at both sides of it, its knot on top
    for x, y in ((4, 9), (5, 8), (18, 8), (19, 9), (6, 7), (17, 7)):
        out.putpixel((x, y), CORD[(x + y) % 2])

    return out


def broken_mats():
    """The cord is cut: one has rolled open, two lie as they fell, and the cord is on the open one."""
    tones = [ink(code) for code in REED]
    roll = rolled()
    out = Image.new('RGBA', (46, 12), CLEAR)
    foot = 11
    for x in range(8, 34):
        # it lies in waves, as a mat does that was long rolled up
        top = foot - 4 - (x in range(15, 22))
        for y in range(top, foot):
            plait = (x // 2 + (y - top)) % 2
            out.putpixel((x, y), tones[max(1, min(5, 5 - (y - top) - plait))])
    out = outlined(out, tones[0])
    out.alpha_composite(roll, (0, 0))
    out.alpha_composite(roll.transpose(Image.Transpose.ROTATE_180), (33, 0))
    for x, down in ((22, 0), (23, 0), (24, 1), (25, 1), (26, 0), (27, 0), (25, 2), (26, 2)):
        out.putpixel((x, foot - 4 + down), CORD[x % 2])

    return trimmed(out)


def basket():
    """Woven cane over uprights, bound at the rim and the foot, a cloth tucked over what is in it."""
    halves = [3, 6, 8.5, 10, 11, 12.5, 12.5, 12, 11.8, 11.6, 11.3, 11, 10.7, 10.4, 10, 9.6, 9.2, 8.8, 9.6, 9.6]
    out = turned(halves, CANE)
    middle = (out.width - 1) / 2
    for y in range(len(halves)):
        for x in range(out.width):
            if not out.getpixel((x, y))[3] or is_edge(out, x, y):
                continue
            light = min(4, max(0, round(2 + (x - middle) / 5)))
            if y < 5:
                fold = (x * 2 + y * 3) % 9 == 0
                out.putpixel((x, y), CLOTH[max(0, min(4, light + 1 - fold - (y == 4)))])
            elif y in (5, 6, 18):
                out.putpixel((x, y), CORD[(x + y) % 2] if x > middle - 4 else CORD[1 + (x + y) % 2])
            else:
                over = (x // 2 + y) % 2
                out.putpixel((x, y), CANE[max(0, min(4, light - 1 + over))])

    return out


def broken_basket():
    """Its foot, the canes of its side sprung out over it, and the cloth on the ground."""
    whole = basket()
    foot = whole.crop((0, 10, whole.width, whole.height))
    out = Image.new('RGBA', (whole.width + 14, foot.height + 5), CLEAR)
    canes = out.copy()
    for i, (x, tall, lean) in enumerate(((3, 3, -1), (7, 1, -1), (11, 4, 0), (15, 2, 0), (19, 4, 1), (22, 2, 1))):
        for up in range(tall + 1):
            canes.putpixel((x + (lean if up > 1 else 0) + 1, 5 - up), CANE[4 if i > 2 else 3])
    out.alpha_composite(foot, (0, 5))
    for x in range(14):
        tall = (2, 3, 4, 4, 5, 5, 4, 5, 4, 4, 3, 3, 2, 1)[x]
        for up in range(tall):
            out.putpixel((whole.width - 1 + x, out.height - 1 - up), CLOTH[max(0, min(4, 1 + up - ((x + up) % 4 == 0)))])
    out = outlined(out)
    out.alpha_composite(canes)

    return trimmed(out)


def goods(slats):
    """In the order of the sheet's frames, from the nineteenth on."""
    return [chest(), broken_chest(slats), mats(), broken_mats(), basket(), broken_basket()]
