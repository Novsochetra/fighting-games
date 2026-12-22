"""The two lamps of the Dry Forest's creek cave, drawn so that flame and frame are still to be seen in their own glow:

    dress/fo-niche-0..3.png          a hollow in the bank closed by three rough stones, warm on their inner faces only,
                                     its candles apart, each flame white at its heart and orange at its tip
    dress/fo-lantern-post-0..5.png   a paper lantern in a frame of dark bamboo, swinging under the arm of its pole

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_lamps.py
"""
import math

from sp_zone_forest_ink import TEAL, canvas, chances, outlined, put, saved, shadow_under
from sp_zone_forest_stones import LATERITE, SANDSTONE, stone

WAX = ['f4e8c4', 'd8c49a', 'a08a70']
FLAME = ['fffbe0', 'ffd870', 'f49838', 'd45c24']
# the hollow's back, from beside the flames to its corners
BACK = ['a06038', '70463a', '4a3c3a', '34393e', '28343c']
WARM = ['f0b070', 'cc8450']
POLE = ['be9c62', '96764a', '5c4e3e']
PAPER = ['fff0b0', 'ffd070', 'f0a848', 'c87c3c']
FRAME = ['7a5438', '4a3830', '2e2a2c']
CORD = 'b09468'


def flame(array, x, y, beat, tall=3):
    """from its white heart up to its tip, which leans and shortens as the air moves"""
    lean = (0, 1, 0, -1)[beat % 4]
    put(array, x, y, FLAME[0])
    put(array, x, y - 1, FLAME[1])
    put(array, x + (lean > 0), y - 2, FLAME[2])
    if tall > 3 or beat % 2 == 0:
        put(array, x + lean, y - 3, FLAME[3])


def candle(array, x, foot, tall, beat):
    for y in range(foot - tall, foot):
        for dx in range(2):
            put(array, x + dx, y, WAX[0 if dx == 0 else 1] if y < foot - 1 else WAX[2])

    flame(array, x, foot - tall - 1, beat)


def niche(beat, width=26, height=22):
    chance = chances(66)
    array = canvas(width, height)
    candles = ((8, 4), (12, 6), (17, 3))
    for y in range(4, 18):
        for x in range(4, 22):
            far = min(math.hypot(x - at, (y - (14 - tall)) * 0.9) for at, tall in candles)
            far += 0.7 * math.sin(x * 1.7 + y * 2.3) - (0, 0.5, 0.2, 0.7)[beat]
            put(array, x, y, BACK[min(4, max(0, int(far / 1.25)))])

    stone(array, (1, 5), (5, 13), chance, LATERITE)
    stone(array, (20, 6), (5, 12), chance, LATERITE)
    stone(array, (3, 0), (20, 6), chance, SANDSTONE)
    stone(array, (0, 17), (26, 5), chance, LATERITE)
    # the light takes the faces turned to it, uneven as the stones are
    for y in range(8, 17):
        if y not in (9, 13):
            put(array, 5, y, WARM[y % 3 == 0])

        if y not in (8, 12, 15):
            put(array, 20, y, WARM[1])

    for x in range(6, 20):
        put(array, x, 17, WARM[0 if x % 5 in (1, 2, 3) else 1])
        if x % 4 != 1:
            put(array, x, 5, WARM[1])

    for (at, tall), late in zip(candles, (0, 2, 1)):
        candle(array, at, 17, tall, beat + late)

    return outlined(array, TEAL[4])


def lantern(array, at, lean, beat):
    """four ribs between two dark hoops, the paper brightest where the wick is behind it"""
    x, y = at
    for dy, half in enumerate((2, 4, 5, 5, 5, 5, 5, 5, 4, 2)):
        slide = round(lean * dy / 9)
        for dx in range(-half, half + 1):
            far = math.hypot(dx * 0.9, dy - 5.5) - (0, 0.5, 0.2, 0.6, 0.1, 0.4)[beat]
            tone = PAPER[min(3, max(0, int(far / 1.6)))]
            rib = dx in (-half, half) or dx in (-2, 2) and dy not in (4, 5, 6)
            put(array, x + dx + slide, y + dy, FRAME[0 if dx < 0 else 1] if rib or dy in (0, 9) else tone)

        if dy in (1, 8):
            for dx in range(-half, half + 1):
                put(array, x + dx + slide, y + dy, FRAME[1])

    end = x + round(lean)
    put(array, end, y + 10, CORD)
    put(array, end, y + 11, FRAME[0])


def lantern_post(beat, width=40, height=46):
    array = canvas(width, height)
    foot = height - 2
    for y in range(foot):
        for dx, tone in enumerate(POLE):
            put(array, 7 + dx, y, FRAME[1] if y % 11 == 6 else tone)

    for x in range(4, 27):
        put(array, x, 4, POLE[0])
        put(array, x, 5, POLE[2])

    for i in range(8):
        put(array, 10 + i, 12 - i, POLE[1])
        put(array, 10 + i, 13 - i, POLE[2])

    lean = 2.6 * math.sin(beat / 6 * 2 * math.pi)
    for i in range(6):
        put(array, 22 + round(lean * i / 9), 5 + i, CORD)

    lantern(array, (22 + round(lean * 0.6), 11), lean * 0.5, beat)
    outlined(array, TEAL[4])
    shadow_under(array, 2)

    return array


if __name__ == '__main__':
    for beat in range(4):
        saved(niche(beat), f'dress/fo-niche-{beat}.png')
    for beat in range(6):
        saved(lantern_post(beat), f'dress/fo-lantern-post-{beat}.png')
