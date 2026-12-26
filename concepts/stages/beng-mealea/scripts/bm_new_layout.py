"""The maps of the causeway's other three screens and of the moat crossing's three for ChatGPT, off the floors
of 24-beng-mealea-causeway-stones.js, -crossing.js and -field-ground.js: brown is stone, light brown wood, blue water, green earth, orange the
floors one runs on, a red frame a thing that stands there."""
import sys

from PIL import Image, ImageDraw

STONE, DARK, WOOD, WATER, EARTH = '#6b4a34', '#3b2c24', '#b08a58', '#3f6470', '#5f6b34'
FLOOR, THING, AIR = '#ff8a00', '#e02020', '#d9d6c8'
LAKE = 196
# each floor: (from, to, row, matter, how thick); each back wall or pier: (from, top, to, bottom, colour)
SCREENS = {
    'gate': {
        'floors': [
            (16, 32, 152, STONE, 40), (32, 80, 144, STONE, 48), (80, 256, 144, STONE, 12),
            (256, 272, 152, STONE, 40), (272, 288, 160, STONE, 34), (288, 304, 168, STONE, 26),
            (304, 368, 168, WOOD, 6), (368, 384, 168, STONE, 26),
            (80, 128, 192, STONE, 4), (128, 192, 200, STONE, 4), (192, 256, 192, STONE, 4),
            (60, 88, 77, STONE, 14), (88, 216, 62, STONE, 28), (216, 244, 77, STONE, 14),
            (39, 65, 116, STONE, 28), (232, 256, 117, STONE, 27),
        ],
        'blocks': [
            (74, 90, 88, 144, STONE), (118, 90, 130, 144, STONE), (174, 90, 186, 144, STONE), (218, 90, 232, 144, STONE),
            (120, 156, 136, 192, STONE), (184, 156, 200, 192, STONE), (336, 176, 352, 196, STONE),
        ],
        'things': [(262, 116, 288, 152)],
    },
    'camp': {
        'floors': [
            (0, 48, 168, STONE, 26), (48, 162, 192, STONE, 6), (162, 384, 184, WOOD, 6),
            (48, 112, 128, WOOD, 5), (112, 144, 144, STONE, 12), (250, 276, 144, STONE, 44),
        ],
        'blocks': [(34, 134, 54, 168, STONE), (128, 156, 146, 192, STONE)],
        'things': [(3, 126, 44, 168), (100, 155, 140, 192), (170, 150, 180, 184), (186, 86, 244, 184), (303, 152, 353, 184)],
    },
    'bank': {
        'floors': [
            (0, 304, 184, EARTH, 26), (304, 320, 176, STONE, 24), (320, 336, 168, STONE, 32), (336, 384, 160, STONE, 40),
        ],
        'blocks': [],
        'things': [(186, 136, 210, 184)],
    },
    # the crossing's own three: they begin 60, 408 and 680 pixels into its zone
    'lake': {
        'floors': [
            (44, 92, 152, WOOD, 5), (124, 156, 176, STONE, 22), (172, 204, 152, STONE, 8),
            (236, 268, 160, STONE, 14), (300, 332, 168, STONE, 30),
        ],
        'blocks': [(52, 157, 55, 200, WOOD), (81, 157, 84, 200, WOOD), (178, 160, 198, 200, STONE), (244, 174, 260, 200, STONE)],
        'things': [(296, 100, 336, 168)],
    },
    'stones': {
        'floors': [
            (16, 48, 160, STONE, 14), (48, 128, 144, STONE, 12), (148, 172, 168, STONE, 10),
            (224, 264, 176, STONE, 20), (244, 276, 152, WOOD, 5), (272, 369, 184, WOOD, 6),
        ],
        'blocks': [
            (24, 174, 40, 200, STONE), (54, 156, 70, 200, STONE), (80, 156, 96, 200, STONE), (106, 156, 122, 200, STONE),
            (153, 178, 167, 200, STONE), (248, 157, 251, 200, WOOD), (269, 157, 272, 200, WOOD),
        ],
        'things': [(294, 150, 342, 184)],
    },
    'landing': {
        'floors': [
            (0, 97, 184, WOOD, 6), (97, 144, 184, STONE, 32), (144, 160, 176, STONE, 40), (160, 176, 168, STONE, 48),
            (176, 304, 160, STONE, 56), (304, 320, 168, STONE, 48), (320, 336, 176, STONE, 40), (336, 384, 184, EARTH, 32),
        ],
        'blocks': [(256, 176, 288, 208, WATER)],
        'things': [(14, 150, 62, 184), (188, 20, 288, 160)],
    },
}


def drawn(screen):
    image = Image.new('RGB', (384, 216), AIR)
    pen = ImageDraw.Draw(image)
    if screen.get('lake', True):
        pen.rectangle((0, LAKE, 383, 215), fill=WATER)

    for left, top, right, bottom, colour in screen['blocks']:
        pen.rectangle((left, top, right - 1, bottom - 1), fill=colour, outline=DARK)

    for left, right, row, colour, thick in screen['floors']:
        pen.rectangle((left, row, right - 1, row + thick - 1), fill=colour, outline=DARK)
        pen.line((left, row, right - 1, row), fill=FLOOR)

    for left, top, right, bottom in screen['things']:
        pen.rectangle((left, top, right - 1, bottom - 1), outline=THING)

    return image.resize((1536, 864), Image.NEAREST)


if __name__ == '__main__':
    for name, screen in SCREENS.items():
        drawn(screen).save(f'{sys.argv[1]}/layout-{name}.png')
