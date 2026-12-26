"""What breaks on the road and was mended by hand in the Pixelize editor after it was cut from its painting:
`by-hand/wares-*.png`, the whole one and the broken one side by side, each on a frame of the breakables' sheet."""
from PIL import Image

from pd_art import GAME, MISSION

SHEET = GAME / 'sprites/lake/pd-breakables.png'
FRAME, TALL = 48, 30


def whole_and_broken(name):
    pair = Image.open(MISSION / f'by-hand/wares-{name}.png').convert('RGBA')

    return [pair.crop((left, 0, left + FRAME, TALL)) for left in (0, FRAME)]


def into_sheet(frames, first):
    """The mission's sheet with `frames` from number `first` on; what else it holds stays as it is."""
    sheet = Image.open(SHEET).convert('RGBA')
    out = Image.new('RGBA', (max(sheet.width, (first + len(frames)) * FRAME), TALL))
    out.paste(sheet, (0, 0))
    for i, frame in enumerate(frames):
        out.paste(frame, ((first + i) * FRAME, 0))

    out.save(SHEET, optimize=True)
    print(SHEET.name, out.size)
