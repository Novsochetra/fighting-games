# run in pixel-ai-engine/pixelize: uv run python <this file> <game folder> : ChatGPT's six last poses of the Angkor Warrior, as his strip `blade_plant`
import sys
from pathlib import Path
from PIL import Image
from pixelize import Colours, Options, pixelize

HERE, GAME = Path(__file__).parent, Path(sys.argv[1])
HERO = GAME / 'assets/sprites/heroes/angkor'
FRAME, FEET, WIDTH = (128, 112), 108, 105
# how far right each pose is laid in its frame: the sword stays in one spot of the ground, then his feet do
SHIFTS = [15, 2, 22, 29, 17, 13]


# his own colours only, so the new poses are painted as the old ones are
def own_colours():
    colours = set()
    for path in (HERO / 'hero_ult.png', HERO / 'arsenal/hero_cleave.png', HERO / 'arsenal/hero_win.png'):
        sheet = Image.open(path).convert('RGBA')
        colours |= {colour[:3] for _, colour in sheet.getcolors(99999) if colour[3] > 200}

    return sorted(colours)


def nearest(colour, colours):
    red, green, blue = colour

    return min(colours, key=lambda own: 2 * (own[0] - red) ** 2 + 4 * (own[1] - green) ** 2 + 3 * (own[2] - blue) ** 2)


def cut(index, colours):
    picture = Image.open(HERE / f'pose-{index}.png').convert('RGB')
    small = pixelize(picture, Options(width=WIDTH, colours=Colours('none', 48))).image.convert('RGB')
    page = Image.new('RGBA', small.size)
    for x in range(small.width):
        for y in range(small.height):
            red, green, blue = small.getpixel((x, y))
            if not (blue > green + 24 and blue > red + 10):
                page.putpixel((x, y), (*nearest((red, green, blue), colours), 255))

    return page


def lay_out(poses):
    strip = Image.new('RGBA', (FRAME[0] * len(poses), FRAME[1]))
    for index, (pose, shift) in enumerate(zip(poses, SHIFTS)):
        _, top, _, bottom = pose.getbbox()
        pose = pose.crop((0, top, pose.width, bottom))
        strip.alpha_composite(pose, (index * FRAME[0] + shift, FEET - pose.height))

    return strip


colours = own_colours()
poses = [cut(index + 1, colours) for index in range(len(SHIFTS))]
lay_out(poses).save(HERO / 'arsenal/hero_blade_plant.png', optimize=True)
