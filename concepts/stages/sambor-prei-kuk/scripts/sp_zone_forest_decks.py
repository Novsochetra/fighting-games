"""The Dry Forest's scaffold, drawn for the raiders who put it up, and the inks and parts its other decks are made of
(sp_zone_forest_shelves.py):

    decks/sp-fo-scaffold-64.png       a scaffold of thin bamboo 48 over the ground: four poles ringed at
                                      their nodes, a cross beam, braces lashed corner to corner, a dark
                                      plank top; it stands two rows in the ground (walk row 1)

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_decks.py
"""
from sp_zone_forest_ink import LIT, ROOT, RUST, TEAL, canvas, chances, outlined, put, saved

# bamboo that has stood a season in the weather: greyer and darker than the raiders' sand-coloured cloth, who
# fight in front of it; only the planks they walk on catch the sun
POLE = ['a2977a', '8a8066', '716b56', '575647', '3f4640']
NODE, NODE_LIT = '42443b', 'b3a684'
ROPE = ['ceb486', '967858', '7a6856']
PLANK = ['be9c54', '7a6038', '5c5436', '402728']


def pole(array, x, top, bottom, chance, width=5):
    """a bamboo pole standing: lit on its left, cool on its right, a ring at every node"""
    tones = POLE if width == 5 else POLE[1:]
    node = top + chance.randint(3, 9)
    for y in range(top, bottom):
        for dx, tone in enumerate(tones[:width]):
            put(array, x + dx, y, tone)

        put(array, x + width - 1, y, TEAL[1] if y % 3 else POLE[4])
        if y == node:
            for dx in range(width):
                put(array, x + dx, y, NODE)
                put(array, x + dx, y + 1, NODE_LIT if dx < 2 else POLE[2])

            node += chance.randint(10, 14)


def beam(array, left, right, y, chance):
    """a pole lying across, its nodes as rings"""
    node = left + chance.randint(4, 9)
    for x in range(left, right):
        for dy, tone in enumerate((POLE[1], POLE[2], POLE[3])):
            put(array, x, y + dy, tone)

        if x == node:
            for dy in range(3):
                put(array, x, y + dy, NODE)

            node += chance.randint(9, 13)


def lashing(array, x, y):
    for dx, dy in ((0, 0), (1, 1), (2, 2), (2, 0), (0, 2), (1, 0), (1, 2)):
        put(array, x + dx, y + dy, ROPE[(dx + dy) % 2])


def brace(array, start, end, thick=2):
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
        put(array, x, y, POLE[2])
        for t in range(1, thick):
            put(array, x, y + t, POLE[3])


def planks(array, left, right, top, chance):
    """the deck's boards seen edge on: a lit top, dark faces, a gap at each board's end"""
    gap = left + chance.randint(5, 9)
    for x in range(left, right):
        put(array, x, top, PLANK[0] if chance.random() > 0.15 else LIT[2])
        for dy, tone in ((1, PLANK[1]), (2, PLANK[1]), (3, PLANK[2]), (4, PLANK[3])):
            put(array, x, top + dy, tone)

        if x == gap:
            for dy in (1, 2, 3):
                put(array, x, top + dy, PLANK[3])

            gap += chance.randint(7, 11)


def scaffold(span, rise, poles, seed):
    chance = chances(seed)
    width, height = span + 4, rise + 3
    array = canvas(width, height)
    spots = [round(1 + i * (width - 7) / (poles - 1)) for i in range(poles)]
    middle = 6 + (height - 6) // 2
    # crossed only in every other bay and only over the fighters' heads, who are lost in more sticks than that
    for bay, (left, right) in enumerate(zip(spots, spots[1:])):
        brace(array, (left + 4, 9), (right, middle))
        if bay % 2 == 1 or poles < 4:
            brace(array, (right, 9), (left + 4, middle))

    for x in spots:
        pole(array, x, 0, height, chance)

    beam(array, 0, width, 6, chance)
    beam(array, 1, width - 1, middle, chance)
    planks(array, 0, width, 1, chance)
    for x in spots:
        lashing(array, x + 1, 6)
        lashing(array, x + 1, middle)

    for x in spots:
        for dx in range(5):
            put(array, x + dx, height - 1, RUST[7])

    return outlined(array, TEAL[4], sides=((1, 0), (0, 1)))


def rope(array, x, top, bottom):
    """a twisted rope going down: a light strand and a dark one wound round each other"""
    for y in range(top, bottom):
        twist = y % 4
        put(array, x, y, ROPE[0] if twist < 2 else ROPE[1])
        put(array, x + 1, y, ROPE[1] if twist < 2 else ROPE[2])
        put(array, x + 2, y, ROOT[4] if twist in (1, 2) else ROPE[2])


if __name__ == '__main__':
    saved(scaffold(64, 48, 4, 51), 'decks/sp-fo-scaffold-64.png')
