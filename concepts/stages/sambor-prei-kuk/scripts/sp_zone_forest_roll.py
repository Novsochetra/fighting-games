"""A rolled sleeping mat straight from the side: a level roll of woven grass, a dyed band by each flat end, two cords
round it with their ends hanging, and the mat's free edge along its front. It took the place of a painted one that lay
on a slant with its round end showing (sp_dress.py `rd-roll`, which keeps the name and the size).

    dress/rd-roll.png   its last 3 rows under the walk line

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_roll.py
"""
from sp_zone_forest_ink import GRASS, blade, canvas, chances, outlined, put, saved, shadow_under

LONG, TALL, LEFT, TOP = 23, 9, 2, 1
# down the roll, from the sun on its top to the cool under it
STRAW = ['f0dca2', 'e2c88c', 'd0ae72', 'be985e', 'a88450', '907046', '745e42', '5a5446', '44504e']
DYED = ['cc7040', 'bc5c34', 'a84c2c', '96442a', '843e2a', '70382a', '5c342e', '4a3432', '3a3638']
CORD = ['fff2c8', 'd8bc88', '6a5a40', '3e3a34']


def straw(x, y, chance):
    """over and under: every other reed a tone down, each row of them half a step along"""
    if (x + y * 2) % 4 == 0 and chance.random() < 0.8:
        return STRAW[min(TALL - 1, y + 1)]

    return STRAW[y]


def roll():
    chance = chances(41)
    array = canvas(LONG + 4, TALL + TOP + 4)
    for y in range(TALL):
        short = 1 if y in (0, TALL - 1) else 0
        for x in range(short, LONG - short):
            dyed = x in (1, 2) or x in (LONG - 3, LONG - 2)
            put(array, LEFT + x, TOP + y, DYED[y] if dyed else straw(x, y, chance))

    # the free edge of the mat, its reeds' ends uneven
    for x in range(3, LONG - 3):
        put(array, LEFT + x, TOP + 5 + (chance.random() < 0.3), STRAW[7])
        if x % 3:
            put(array, LEFT + x, TOP + 4, STRAW[1])

    for x in (6, 15):
        for y in range(TALL):
            put(array, LEFT + x, TOP + y, CORD[min(3, y // 3)])
            put(array, LEFT + x + 1, TOP + y, CORD[2 if y < 4 else 3])

        put(array, LEFT + x + 2, TOP + 3, CORD[0])
        put(array, LEFT + x + 2, TOP + 4, CORD[1])
        put(array, LEFT + x + 3, TOP + 5, CORD[1])
        put(array, LEFT + x + 3, TOP + 6, CORD[2])

    outlined(array, '1a2226')
    for x, tall in ((1, 4), (LONG + 2, 5), (LONG, 3)):
        blade(array, x, TOP + TALL + 1, tall, chance)

    put(array, 9, TOP + TALL, GRASS[3])
    shadow_under(array, 2)

    return array


if __name__ == '__main__':
    saved(roll(), 'dress/rd-roll.png')
