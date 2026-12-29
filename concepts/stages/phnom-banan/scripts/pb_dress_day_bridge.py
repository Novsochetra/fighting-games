"""The Sangker bridge's own: the fishers' long house, their lanterns, fish and ropes, the poles and
rails of the bamboo way, and the boats tied under it."""

from pb_dress_day_tools import bit, canvas, columns, graded, keep, lay, mirrored, play, small, stand, swayed, trim
from pb_dress_day_river import post

WARM = (1.1, 1.0, 0.86)


def fish(index):
    return bit('river-near', 3).crop((6 + index * 8, 10, 14 + index * 8, 38))


def rope(width, sag, colour=(126, 82, 40), light=(196, 150, 86)):
    out = canvas(width, sag + 3)
    for x in range(width):
        y = round(sag * 4 * x * (width - 1 - x) / ((width - 1) ** 2))
        out.putpixel((x, y), (*light, 255))
        out.putpixel((x, y + 1), (*colour, 255))
        out.putpixel((x, y + 2), (40, 28, 24, 255))

    return out


def fish_string(width, count, sag=5):
    frames = []
    for shift in (0, 1, 0, -1):
        out = canvas(width + 4, sag + 32)
        lay(out, rope(width, sag), 2, 0)
        for i in range(count):
            x = 4 + round(i * (width - 14) / max(1, count - 1))
            drop = round(sag * 4 * (x + 2) * (width - x - 3) / ((width - 1) ** 2))
            lay(out, swayed(fish(i % 4), shift if i % 2 else -shift, fixed=0.2, hung=True), x - 2, drop + 2)
        frames.append(out)

    return frames


def hung():
    play('fish-string', fish_string(30, 3), 'bridge', 18)
    play('fish-string-long', fish_string(52, 6, 7), 'bridge', 18)
    frond = bit('bridge-heads', 0).crop((71, 14, 116, 36))
    play('frond-hung', [swayed(small(frond, factor=0.8), shift, fixed=0.1, hung=True)
                        for shift in (0, 1, 2, 1)], 'bridge', 16)
    lanterns = [bit('lamps-r2', index) for index in (1, 3, 1)]
    lanterns.append(mirrored(bit('lamps-r2', 3)))
    swing = [small(lantern, factor=0.52) for lantern in lanterns]
    play('lantern-hung', pad(swing), 'bridge', 20, lit=[[7, 18]])
    keep('lantern-still', small(bit('tile-bridge-dress', 7), factor=0.62), 'bridge', sink=1,
         lit=[[5, 10]])


def pad(frames):
    width = max(frame.width for frame in frames)
    height = max(frame.height for frame in frames)

    return [lay(canvas(width, height), frame, (width - frame.width) // 2, 0) for frame in frames]


def krama(shift):
    """A red and cream scarf knotted to a pole, its end lifting in the wind."""
    out = canvas(16, 22)
    red, cream, dark = (186, 62, 44, 255), (240, 214, 160, 255), (86, 30, 30, 255)
    for y in range(18):
        lean = round(shift * y / 17 * 4) + (1 if y > 12 else 0)
        for x in range(5):
            colour = cream if ((x // 2 + y // 3) % 2) else red
            out.putpixel((2 + x + lean, y + 2), dark if x == 4 else colour)
    for x in range(1, 8):
        out.putpixel((x, 1), red)
        out.putpixel((x, 2), dark)

    return out


def poles():
    keep('pole-short', post(22), 'bridge', sink=2)
    keep('pole-mooring', post(36), 'bridge', sink=4)
    keep('pole-tall', post(62), 'bridge', behind=True, sink=1)

    frames = []
    for shift in (0, 0.5, 1, 0.5):
        out = canvas(26, 58)
        stand(out, post(58), 2)
        lay(out, krama(shift), 8, 4)
        frames.append(out)
    play('pole-krama', frames, 'bridge', 12, behind=True, sink=1)

    pair = canvas(30, 36)
    stand(pair, post(36), 0)
    stand(pair, post(26), 21)
    lay(pair, rope(22, 6), 7, 13)
    keep('mooring-pair', pair, 'bridge', sink=4)

    stumps()

    heads = bit('bridge-heads', 1)
    keep('lantern-post', small(heads.crop((0, 0, 20, 83)), factor=0.8), 'bridge', behind=True,
         sink=1, lit=[[5, 16]])
    keep('birdhouse-post', small(heads.crop((53, 0, 80, 83)), factor=0.8), 'bridge', behind=True,
         sink=1)


def stumps():
    for name, height, cuts in (('pier-stump', 26, (6, 3, 0, 1, 4, 2, 7, 5, 8)),
                               ('pier-stump-tall', 42, (0, 2, 6, 9, 4, 1, 3, 8, 6))):
        broken = post(height)
        for x, depth in enumerate(cuts):
            for y in range(depth):
                broken.putpixel((x, y), (0, 0, 0, 0))
        keep(name, broken, 'bridge', sink=4)


def rails():
    """The low hand rail behind the split-bamboo way, post by post every 18 px."""
    painted = graded(bit('catwalk-b', 0), (1.12, 1.0, 0.8), 1.1)
    for name, width in (('rail-bamboo-32', 36), ('rail-bamboo-64', 72), ('rail-bamboo-96', 108)):
        keep(name, columns(painted, (0, width + 3)).crop((0, 0, width + 3, 23)), 'bridge',
             behind=True, sink=1)


def things():
    names = {0: ('bridge-basket', 0.6), 1: ('mallet-pegs', 0.6), 2: ('rope-coil', 0.55),
             3: ('rope-heap', 0.6), 4: ('bamboo-lengths', 0.62), 5: ('clay-stove', 0.7),
             6: ('ladle-jar', 0.62), 8: ('rice-heap', 0.66), 9: ('bamboo-poles-down', 0.8),
             10: ('cleat-rope', 0.55)}
    for index, (name, factor) in names.items():
        piece = graded(bit('tile-bridge-dress', index), WARM, 1.05)
        keep(name, small(piece, factor=factor), 'bridge', sink=1)
    keep('trap-basket', small(bit('hide-bank', 2).crop((0, 0, 22, 36)), factor=0.7), 'bridge', sink=1)
    keep('wash-tub', small(bit('breakables-tubs-r2', 3), factor=0.45), 'bridge', sink=1)
    keep('wheelbarrow', small(bit('breakables-tubs-r2', 0), factor=0.55), 'bridge', sink=1)


def boats():
    sampan = columns(bit('boats', 0), (0, 40), (44, 76), (144, 211))
    keep('sampan', small(sampan, factor=0.82), 'bridge', sink=5)
    barge = columns(bit('boats', 1), (0, 56), (140, 210))
    keep('sand-barge', trim(barge), 'bridge', sink=6)
    keep('dinghy', columns(bit('boats', 2), (0, 30), (182, 210)), 'bridge', sink=5)


def build():
    hung()
    poles()
    rails()
    things()
    boats()
