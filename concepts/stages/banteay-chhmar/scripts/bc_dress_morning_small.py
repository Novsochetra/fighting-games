"""The small things between the big ones, drawn by hand of code: grass, cracked clay, shells and
pebbles, marigolds, offerings, and the little creatures, so no run of floor is bare.
"""
import math

from bc_dress_morning_tools import canvas, drawn, finished, hexed, lined

STRAW = ('#8a5a2c', '#c89440', '#e8c060', '#fbe498')
GREEN = ('#23413a', '#4c6a3a', '#7c9040', '#b4bc58')
CLAY = ('#5a3428', '#96684a', '#b98a62', '#e2c096')


def tuft(inks, blades, width, height):
    """Three frames of a tuft bending in a light wind: each blade from the middle of its foot."""
    frames = []
    for sway in (0, 1, 2):
        picture, pen = canvas(width, height)
        middle = width // 2
        for i, (lean, tall, ink) in enumerate(blades):
            tip = (middle + lean + (sway if tall > height // 2 else 0), height - tall)
            bend = (middle + lean // 2, height - tall * 2 // 3 - 1)
            pen.line([(middle + (i % 3) - 1, height - 1), bend, tip], fill=hexed(inks[ink]))

        frames.append(finished(picture))

    return frames


DRY = ((-8, 9, 0), (-6, 13, 1), (-3, 15, 2), (-1, 11, 1), (1, 17, 2), (3, 13, 3), (5, 15, 1), (8, 8, 0),
       (-4, 8, 3), (6, 10, 2), (0, 9, 0))
LOW = ((-9, 4, 0), (-6, 7, 1), (-2, 8, 2), (1, 6, 3), (4, 8, 2), (7, 5, 1), (9, 3, 0), (-4, 5, 1), (2, 4, 0))
LUSH = ((-7, 10, 0), (-5, 14, 1), (-2, 16, 2), (0, 12, 1), (2, 15, 3), (4, 11, 2), (7, 9, 1), (-3, 7, 0), (5, 6, 0))


def grasses():
    return {
        'br-tuft': tuft(STRAW, DRY, 20, 18),
        'br-tuft-low': tuft(STRAW, LOW, 22, 9),
        'br-tuft-green': tuft(GREEN, LUSH, 18, 17),
        'cw-tuft': tuft(GREEN, LOW, 22, 9),
        'cw-sedge': tuft(GREEN, DRY, 20, 18),
    }


def plates(spans, width):
    """Cracked clay curled at its edges, lying nearly flat: each plate a thin lip turned up at one end
    or both, over its own dark gap."""
    picture, pen = canvas(width, 7)
    for left, right, curl in spans:
        middle = (left + right) // 2
        lip = [(left, 6 - curl), (left + 3, 4), (middle, 5), (right - 3, 4), (right, 6 - (curl + 1) // 2)]
        pen.polygon(lip + [(right - 2, 6), (left + 2, 6)], fill=hexed(CLAY[1]))
        pen.line(lip, fill=hexed(CLAY[3]))
        pen.line([(x, y + 1) for x, y in lip], fill=hexed(CLAY[2]))
        pen.line([(left + 2, 6), (right - 2, 6)], fill=hexed(CLAY[0]))

    return [finished(picture)]


def pebbles(stones, width, inks=('#3c3a40', '#7c6c64', '#a89484', '#d8c4a8')):
    picture, pen = canvas(width, 8)
    for x, across, tall in stones:
        pen.ellipse((x, 7 - tall, x + across, 7), fill=hexed(inks[1]), outline=hexed(inks[0]))
        pen.line([(x + 1, 8 - tall), (x + across - 2, 8 - tall)], fill=hexed(inks[3]))
        pen.point((x + 1, 9 - tall), fill=hexed(inks[2]))

    return [finished(picture)]


def shells():
    ink = {'a': '#3a2a30', 'b': '#c8a488', 'c': '#f4e4c8', 'd': '#8c6458'}
    rows = ['.....aaa............', '...aaccbaa.....aa...', '..acbcbcbda..aacca..', '.acbcbcbdbda.acbda..',
            '.abbbbbdddda.abdda..', '..aaaaaaaaa...aaa...']

    return [finished(drawn(rows, ink))]


def snail():
    ink = {'a': '#2c1e20', 'b': '#8c4a2c', 'c': '#c8804c', 'd': '#eab880', 'e': '#c4b090'}
    rows = ['...aaa....a.a', '..acdca...e.e', '.acabcca..e.e', '.acacacba.aea', '.acbaacba.aea', '..abccbbaaeea',
            '.aeeeeeeeeeea', '..aaaaaaaaaa.']

    return [finished(drawn(rows, ink))]


def frog():
    ink = {'a': '#1c2420', 'b': '#4c6a3a', 'c': '#8c9c44', 'd': '#c8cc68', 'e': '#e8e0b0', 'f': '#f0b830'}
    sit = ['......aaa...', '.....afacaa.', '...aacccccca', '..acccdccca.', '.accbcccbee.', '.abbacbbeea.',
           'abbaaabbaba.', 'aaaaa.aa.aa.']
    gulp = ['......aaa...', '.....afacaa.', '...aacccccca', '..acccdccca.', '.accbcceeee.', '.abbacbeeee.',
            'abbaaabbaea.', 'aaaaa.aa.aa.']

    return [finished(drawn(rows, ink)) for rows in (sit, sit, sit, gulp)]


def bird(body, wing, belly, bill, legs, head_down=False):
    """A hen or a duck, standing or pecking."""
    picture, pen = canvas(20, 16)
    pen.ellipse((3, 5, 14, 12), fill=hexed(body))
    pen.polygon([(4, 7), (0, 3), (2, 8)], fill=hexed(wing))
    pen.ellipse((5, 7, 11, 11), fill=hexed(wing))
    pen.line([(5, 11), (12, 11)], fill=hexed(belly))
    head = (14, 9) if head_down else (13, 2)
    pen.line([(12, 7), (head[0] + 1, head[1] + 2)], fill=hexed(body), width=3)
    pen.ellipse((head[0], head[1], head[0] + 4, head[1] + 3), fill=hexed(body))
    pen.point((head[0] + 3, head[1] + 1), fill=hexed('#1c1418'))
    pen.line([(head[0] + 5, head[1] + 2), (head[0] + 5, head[1] + 2 + head_down)], fill=hexed(bill))
    for x in (7, 10):
        pen.line([(x, 12), (x, 14)], fill=hexed(legs))
        pen.line([(x, 14), (x + 1, 14)], fill=hexed(legs))

    return picture


def hen():
    up = bird('#a8542c', '#6c3020', '#d89050', '#f0b830', '#d8902c')
    down = bird('#a8542c', '#6c3020', '#d89050', '#f0b830', '#d8902c', head_down=True)
    for picture, x in ((up, 14), (down, 15)):
        picture.putpixel((x, 1 if x == 14 else 8), hexed('#d8382c'))
        picture.putpixel((x + 1, 1 if x == 14 else 8), hexed('#d8382c'))

    return [finished(lined(picture)) for picture in (up, up, down, up, down, up)]


def white_hen():
    up = bird('#eadcc0', '#b8a488', '#c8b898', '#e8a830', '#c8802c')
    down = bird('#eadcc0', '#b8a488', '#c8b898', '#e8a830', '#c8802c', head_down=True)

    return [finished(lined(picture)) for picture in (down, down, up, up)]


def chicks():
    ink = {'a': '#3a2418', 'b': '#e8a830', 'c': '#ffdc70', 'd': '#f07820'}
    first = ['..aa..........', '.accaa....aa..', '.acaccd..acca.', '.abcccaa.acacd', '..abbba..abcca', '...d.d....d.d.']
    second = ['..............', '..aa......aa..', '.accaa...acca.', '.abccca..abcad', '..abacd...abca', '...d.d....d.d.']

    return [finished(drawn(rows, ink)) for rows in (first, first, second)]


def marigolds(heads, width, height, sway):
    frames = []
    for lean in (0, sway):
        picture, pen = canvas(width, height)
        for x, top in heads:
            pen.line([(width // 2, height - 1), (x + 1, top + 3)], fill=hexed(GREEN[1]))
            pen.point((x, top + 5), fill=hexed(GREEN[2]))
            pen.point((x + 2, top + 6), fill=hexed(GREEN[2]))
            at = x + (lean if top < height // 2 else 0)
            pen.polygon([(at, top), (at + 2, top), (at + 3, top + 2), (at + 2, top + 4), (at, top + 4),
                         (at - 1, top + 2)], fill=hexed('#f0901c'))
            pen.line([(at, top + 4), (at + 2, top + 4)], fill=hexed('#8c3418'))
            pen.point((at + 3, top + 3), fill=hexed('#8c3418'))
            pen.point((at, top + 1), fill=hexed('#ffd040'))
            pen.point((at + 1, top + 2), fill=hexed('#c85018'))
            pen.point((at + 1, top), fill=hexed('#ffd040'))

        frames.append(finished(picture))

    return frames


def flame(pen, x, top, beat):
    lean = (0, 1, 0, -1)[beat % 4]
    pen.line([(x, top + 2), (x, top + 1)], fill=hexed('#f08c20'))
    pen.point((x, top + 2), fill=hexed('#ffe488'))
    pen.point((x + lean, top), fill=hexed('#e05a18'))


def candles():
    frames = []
    for beat in range(4):
        picture, pen = canvas(17, 17)
        pen.ellipse((0, 13, 16, 16), fill=hexed('#7c887c'), outline=hexed('#22242c'))
        for i, (x, top) in enumerate(((3, 8), (7, 4), (11, 7), (13, 10))):
            pen.rectangle((x, top + 3, x + 1, 14), fill=hexed('#f4e4b8'))
            pen.line([(x + 1, top + 4), (x + 1, 14)], fill=hexed('#c49c68'))
            flame(pen, x, top, beat + i)

        frames.append(finished(picture))

    return frames


def incense():
    """A bowl of sand with its sticks, one thread of smoke going up."""
    frames = []
    for beat in range(4):
        picture, pen = canvas(15, 30)
        for x, top in ((4, 15), (7, 12), (10, 16)):
            pen.line([(x, 23), (x - (x < 7) + (x > 7), top)], fill=hexed('#8c3c20'))
            pen.point((x - (x < 7) + (x > 7), top), fill=hexed('#ffb040'))

        pen.polygon([(1, 22), (13, 22), (11, 29), (3, 29)], fill=hexed('#4c6064'), outline=hexed('#1c2028'))
        pen.line([(2, 23), (12, 23)], fill=hexed('#a8c0b4'))
        for row in range(10):
            sway = round(math.sin((row + beat * 2.5) / 2.0) * (1 + row / 5))
            if (row + beat) % 5:
                picture.putpixel((min(14, max(0, 7 + sway)), 10 - row), hexed('#e8e4dc'))

        frames.append(finished(picture))

    return frames


def offering_bowl():
    picture, pen = canvas(19, 14)
    pen.polygon([(0, 8), (18, 8), (14, 13), (4, 13)], fill=hexed('#a85c30'), outline=hexed('#3a1c18'))
    pen.line([(1, 8), (17, 8)], fill=hexed('#e8a864'))
    for x, y in ((2, 4), (6, 2), (10, 3), (13, 5), (8, 5), (4, 6)):
        pen.ellipse((x, y, x + 3, y + 3), fill=hexed('#f0901c'), outline=hexed('#8c3418'))
        pen.point((x + 1, y + 1), fill=hexed('#ffd040'))

    return [finished(picture)]


def fallen_leaves():
    picture, pen = canvas(30, 4)
    for x, y, ink in ((0, 3, '#c89440'), (6, 2, '#8a5a2c'), (11, 3, '#e8c060'), (19, 3, '#a86a30'),
                      (25, 2, '#c89440'), (15, 1, '#8a5a2c')):
        pen.line([(x, y), (x + 2, y - 1), (x + 4, y)], fill=hexed(ink))

    return [finished(picture)]


def shards():
    picture, pen = canvas(22, 9)
    for points in (((0, 8), (3, 3), (8, 6), (7, 8)), ((10, 8), (11, 5), (15, 4), (14, 8)),
                   ((16, 8), (19, 2), (21, 4), (20, 8))):
        pen.polygon(points, fill=hexed('#b0603c'), outline=hexed('#3a1c18'))
        pen.line([points[0], points[1]], fill=hexed('#e89c68'))

    return [finished(picture)]


def creatures():
    return {
        'br-hen': hen(),
        'br-hen-white': white_hen(),
        'br-chicks': chicks(),
        'br-frog': frog(),
        'br-snail': snail(),
    }


def litter():
    return {
        'br-cracks': plates(((0, 11, 3), (13, 22, 4), (24, 33, 2)), 34),
        'br-cracks-wide': plates(((0, 8, 2), (10, 25, 4), (27, 37, 3), (39, 46, 2)), 47),
        'br-cracks-small': plates(((0, 7, 3), (9, 16, 2)), 17),
        'br-pebbles': pebbles(((0, 6, 4), (8, 4, 3), (14, 8, 6), (24, 3, 2)), 29),
        'br-pebbles-few': pebbles(((0, 4, 3), (7, 6, 4)), 15),
        'cw-pebbles': pebbles(((0, 7, 5), (9, 4, 3), (15, 5, 3), (23, 8, 4)), 33,
                              ('#22242c', '#5c6c6c', '#8c9c8c', '#c4c8a8')),
        'br-shells': shells(),
        'br-leaves': fallen_leaves(),
        'br-shards': shards(),
    }


def offerings():
    return {
        'br-marigolds': marigolds(((2, 4), (6, 0), (11, 2), (8, 7), (14, 6)), 19, 16, 1),
        'br-marigolds-low': marigolds(((1, 3), (5, 1), (9, 3)), 14, 11, 1),
        'br-marigold-bowl': offering_bowl(),
        'br-candles': candles(),
        'br-incense': incense(),
    }


def pieces():
    return {**grasses(), **litter(), **creatures(), **offerings()}
