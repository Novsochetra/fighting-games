"""Ta Prohm's Gallery Roof, cut from ../chatgpt/chatgpt-roof.png: rounded roof stones under a ridge
of warm slabs, and the plants on them. `python3 chatgpt_roof.py`.
"""
from colorsys import hsv_to_rgb, rgb_to_hsv

from chatgpt_tiles import Sheet, ground, open_picture, save, without_magenta

STONES = {
    'lichen': (48, 26, 80, 47),
    'plain': (81, 26, 114, 47),
    'shade': (115, 26, 148, 47),
    'corner': (32, 49, 64, 68),
    'spot': (65, 49, 98, 68),
    'drip': (99, 49, 133, 68),
    'gold': (134, 49, 168, 68),
    'streak': (48, 70, 80, 90),
    'bloom': (81, 70, 114, 90),
    'pale': (115, 70, 149, 90),
    'worn': (150, 70, 184, 90),
    'cracked': (31, 91, 64, 111),
    'smooth': (65, 91, 98, 111),
    'bright': (99, 91, 133, 111),
    'calm': (134, 91, 168, 111),
}
COURSES = [
    (0, ['streak', 'smooth', 'spot', 'worn']),
    (16, ['calm', 'pale', 'drip', 'corner']),
    (8, ['smooth', 'gold', 'cracked', 'calm']),
    (24, ['bloom', 'worn', 'smooth', 'bright']),
]
SLABS = [(239, 286), (287, 330), (331, 374), (375, 421)]
SLAB_ROWS = (26, 27, 30, 32, 34, 37, 39, 40)
PIECES = {
    'roof-moss': (212, 124, 256, 135),
    'roof-fern': (274, 112, 322, 135),
    'roof-leaves': (339, 117, 421, 135),
}
ROOTS = (240, 155, 400, 214)


def graded(red, green, blue):
    red, green, blue = without_magenta(red, green, blue)
    hue, saturation, value = rgb_to_hsv(red / 255, green / 255, blue / 255)

    # its fallen leaves are pink, where the ones blowing past are brown
    if hue < 0.06 and saturation > 0.2:
        hue = 0.06

    # its orange light is stronger than the late sun on the trees behind the roof
    return tuple(round(channel * 255) for channel in hsv_to_rgb(hue, saturation * 0.82, value * 0.95))


def main():
    picture = open_picture('chatgpt-roof', graded)
    sheet = Sheet(
        picture=picture,
        outline=(24, 22, 30),
        mortar=(42, 38, 40),
        shade=(58, 72, 92),
        stone_width=32,
        stones=STONES,
        courses=COURSES,
        slab_width=48,
        slabs=SLABS,
        slab_rows=SLAB_ROWS,
        ends_from=SLABS[1],
    )

    save({
        **ground('tpRoof', sheet, picture.crop(ROOTS)),
        **{f'dress/{name}': picture.crop(box) for name, box in PIECES.items()},
    })


if __name__ == '__main__':
    main()
