"""The cliff path: rope rails and end posts for the plank walk, the braces and broken planks under
it, and the cave mouth with the evening's last wedge of light inside."""
from collections import deque
from math import sin

from pb_dress_day_tools import bit, canvas, graded, keep, play, trim
from pb_dress_day_moves import flickered

WARM = (1.12, 1.0, 0.82)


def enclosed(picture):
    """The clear pixels that no path from the edges reaches: the inside of the arch."""
    width, height = picture.size
    alpha = picture.getchannel('A').load()
    open_air = set()
    queue = deque((x, 0) for x in range(width) if not alpha[x, 0])
    queue.extend((x, y) for y in range(height) for x in (0, width - 1) if not alpha[x, y])
    while queue:
        x, y = queue.popleft()
        if (x, y) in open_air or not (0 <= x < width and 0 <= y < height) or alpha[x, y]:
            continue
        open_air.add((x, y))
        queue.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))

    return [(x, y) for y in range(height) for x in range(width)
            if not alpha[x, y] and (x, y) not in open_air]


GLOW = ((0.09, (214, 148, 76)), (0.15, (164, 104, 60)), (0.22, (114, 72, 50)),
        (0.31, (76, 50, 42)), (0.42, (46, 36, 38)))
STALAGMITES = ((0.38, 26, 5), (0.44, 14, 4), (0.62, 20, 4), (0.67, 34, 6))


def inside_colour(picture, x, y):
    """The cave's warm dark: lamp light low on its floor, fading in dithered rings into teal black,
    and stalagmites standing against it."""
    width, height = picture.size
    for centre, tall, half in STALAGMITES:
        rise = height * 0.86 - y
        lean = x - width * centre
        if 0 <= rise < tall and abs(lean) <= half * (1 - rise / tall) + 0.5:
            return (148, 98, 58) if lean < -half * (1 - rise / tall) + 1 else (48, 32, 30)

    far = ((x - width * 0.52) ** 2 + ((y - height * 0.84) * 0.7) ** 2) ** 0.5 / height
    # the rock's folds bend the rings, so that they are no target
    far += 0.024 * sin(x * 0.23 + y * 0.09) + 0.016 * sin(y * 0.21 - x * 0.13) + ((x + y) % 2) * 0.014
    for edge, colour in GLOW:
        if far < edge:
            return colour

    return (22, 32, 38)


def lit_inside(picture):
    out = picture.copy()
    for x, y in enclosed(picture):
        out.putpixel((x, y), (*inside_colour(picture, x, y), 255))

    return out


def mouth():
    rock = lit_inside(bit('cave-mouth', 0))
    frames = []
    for beat in range(4):
        low = flickered(rock.crop((0, 100, rock.width, rock.height)), beat, 0.55)
        frame = rock.copy()
        frame.paste(low, (0, 100))
        frames.append(frame)
    play('cave-mouth', frames, 'shrine', 9, behind=True, sink=16,
         lit=[[58, 112], [96, 40]])


def ends():
    for name, index, sink in (('cliff-end-jars', 0, 19), ('cliff-end-pot', 1, 17)):
        keep(name, graded(bit('catwalk-ends', index), WARM, 1.05), 'shrine', behind=True,
             sink=sink)
    hanging = graded(bit('catwalk-ends', 2).crop((0, 0, 26, 52)), WARM, 1.05)
    keep('cliff-planks-hanging', hanging, 'shrine', behind=True, sink=hanging.height - 3)


def rails():
    painted = graded(bit('catwalk-b', 0).crop((0, 0, 220, 18)), WARM, 1.1)
    for name, width in (('rope-rail-48', 52), ('rope-rail-96', 106), ('rope-rail-144', 160)):
        keep(name, painted.crop((0, 0, width, 18)), 'shrine', behind=True, sink=1)


def strut(out, start, end, width):
    """A round bamboo pole from `start` to `end`, a pixel of light along its upper edge."""
    steps = max(abs(end[0] - start[0]), abs(end[1] - start[1]))
    tones = ((226, 184, 100), (178, 132, 66), (118, 84, 46), (44, 30, 28))
    for i in range(steps + 1):
        x = round(start[0] + (end[0] - start[0]) * i / steps)
        y = round(start[1] + (end[1] - start[1]) * i / steps)
        for column in range(width):
            tone = tones[3] if i % 13 == 6 else tones[min(3, column * 4 // width)]
            out.putpixel((x + column, y), (*tone, 255))


def braces():
    out = canvas(40, 44)
    strut(out, (32, 2), (2, 40), 5)
    strut(out, (32, 2), (32, 40), 4)
    for x in range(28, 40):
        for y in range(0, 4):
            out.putpixel((x, y), (*((206, 170, 100) if y < 2 else (104, 72, 44)), 255))
    keep('cliff-brace', trim(out), 'shrine', behind=True, sink=trim(out).height)


def build():
    mouth()
    ends()
    rails()
    braces()
