"""Fire and light and what people left: the raiders' camp, the pilgrims' offerings, every lamp with
its own flame, and the water the wheel's channel pours out."""

from pb_dress_day_tools import bit, canvas, graded, keep, lay, play, small, stand
from pb_dress_day_moves import aflame, flickered
from pb_dress_day_river import post

WARM = (1.14, 1.02, 0.86)


def camp():
    things = {0: ('raider-tent', 0.85), 1: ('raider-gong', 0.75), 2: ('kettle-row', 0.6),
              4: ('bedrolls', 0.65), 5: ('shovel-rack', 0.7), 6: ('gourd-flask', 0.6),
              7: ('hat-rack', 0.65), 8: ('sack-stack', 0.7)}
    for index, (name, factor) in things.items():
        piece = graded(bit('dress-raiders', index), WARM, 1.05, (6, 2, 0))
        behind = index in (0, 5, 7)
        keep(name, small(piece, factor=factor), 'stair', behind=behind, sink=1)
    kettle = small(graded(bit('dress-raiders', 3), WARM, 1.05, (6, 2, 0)), factor=0.65)
    play('kettle-fire', aflame(kettle, 0, 0.6, (kettle.width // 2, kettle.height - 3)), 'stair', 7,
         sink=1, lit=[[kettle.width // 2, kettle.height - 8]])
    fire()


def fire():
    stones = small(bit('tile-bank-dress', 0), factor=0.9)
    logs = small(bit('tile-bank-dress', 4), factor=0.9)
    base = canvas(30, 12)
    stand(base, logs, 6, 9)
    stand(base, stones.crop((0, stones.height // 2, stones.width, stones.height)), 2)
    play('campfire', aflame(base, 2, 0.85, (15, 8)), 'river', 6, sink=1, lit=[[15, 8]])


def offerings():
    spirit = small(bit('dress-offerings', 0), factor=0.66)
    keep('spirit-post', spirit, 'stair', behind=True, sink=1)
    keep('incense-tin', small(bit('dress-offerings', 1), factor=0.46), 'stair', sink=1)
    keep('lotus-bowl', small(bit('dress-offerings', 3), factor=0.46), 'stair', sink=1)
    keep('krama-stump', small(bit('dress-offerings', 4), factor=0.52), 'stair', sink=1)
    keep('marigold-pot', small(bit('dress-offerings', 6), factor=0.46), 'stair', sink=1)
    candles = small(bit('dress-offerings', 2), factor=0.55)
    play('candle-rock', [flickered(candles, beat) for beat in range(4)], 'stair', 8, sink=1,
         lit=[[candles.width // 2, 5]])
    tray = small(bit('dress-offerings', 5), factor=0.55)
    play('offering-tray', [flickered(tray, beat, 0.8) for beat in range(4)], 'stair', 9, sink=1,
         lit=[[tray.width - 14, tray.height - 8]])
    stick = small(bit('tile-stair-dress', 4), factor=0.6)
    play('candle-stone', [flickered(stick, beat) for beat in range(4)], 'stair', 8, sink=1,
         lit=[[stick.width // 2, 3]])


def flames_of(index, factor, beat, above=0.3):
    return flickered(small(bit('lamps-r2', index), factor=factor), beat, above)


def lamps():
    play('bracket-lamp', [flames_of(index, 0.6, beat) for beat, index in enumerate((0, 2, 0, 2))],
         'stair', 8, lit=[[12, 3]])

    torch = [small(bit('lamps-r2', index), factor=0.75) for index in (4, 6)]
    height = max(stick.height for stick in torch)
    frames = [flickered(lay(canvas(10, height), stick, (10 - stick.width) // 2, height - stick.height), beat, 0.4)
              for beat, stick in enumerate(torch * 2)]
    play('torch', frames, 'stair', 6, lit=[[5, 6]])

    standing = []
    for frame in frames:
        out = canvas(12, height + 34)
        stand(out, post(36).crop((2, 0, 7, 36)), 4)
        lay(out, frame, 1, 2)
        standing.append(out)
    play('torch-post', standing, 'stair', 6, behind=True, sink=2, lit=[[6, 8]])

    candles = [flames_of(index, 0.55, beat, 0.6) for beat, index in enumerate((8, 10, 8, 10))]
    play('candle-cluster', candles, 'stair', 8, sink=1, lit=[[7, 4]])

    bell = [small(bit('lamps-r2', index), factor=0.7) for index in (7, 9)]
    width = max(one.width for one in bell)
    height = max(one.height for one in bell)
    still = [lay(canvas(width, height), one, 0, 0) for one in bell]
    play('bell-hung', [still[0], still[0], still[0], still[1]], 'stair', 22)


def wheel_posts():
    pair = canvas(40, 52)
    stand(pair, post(52), 0)
    stand(pair, post(52), 31)
    keep('wheel-posts', pair, 'river', behind=True, sink=1)


def spout():
    """The channel's water falling: bright heads running down a stream, a splash at its foot."""
    frames = []
    edge, deep = (40, 72, 76, 255), (70, 126, 118, 255)
    body, light = (138, 182, 156, 255), (244, 242, 208, 255)

    for beat in range(4):
        out = canvas(18, 58)
        for y in range(55):
            x = 4 + min(y // 6, 4) - (y < 2)
            run = (y - beat * 3) % 12
            tones = (edge, light if run < 5 else body, body if run < 8 else light,
                     light if (run + 6) % 12 < 3 else deep, edge)
            for column, tone in enumerate(tones):
                out.putpixel((x + column, y), tone)

        for i, x in enumerate((2, 4, 6, 8, 11, 13, 15, 16)):
            lift = (i * 3 + beat) % 4
            out.putpixel((x, 55 - lift), light)
            out.putpixel((x, 56 - lift), body)

        for x in range(3, 16):
            out.putpixel((x, 56), light if (x + beat) % 3 else body)
            out.putpixel((x, 57), deep)
        frames.append(out)
    play('wheel-spout', frames, 'river', 5)


def build():
    camp()
    offerings()
    lamps()
    wheel_posts()
    spout()
