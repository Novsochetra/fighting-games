"""Many set-together paintings through the user's Pixelize in one go: it picks the pixels, and one set of colours for all.
A painted outline is under half a game pixel wide, and Pixelize reads only the middle of a pixel, so it would keep the line
in scraps: each painting is first brought to two spots for each game pixel, and Pixelize does the rest.

    from sd_one_sheet import pixelized
    stage, perch = pixelized('bamboo-decks', [(stage, (150, 56)), (perch, (56, 48))], 16)
"""
import os
import subprocess

from PIL import Image

from sd_art import CACHE, PIXELIZE

SPOTS = 2
WIDEST = 704
AGENT = 'Banteay Srei'


def spots_for(sizes):
    """row by row, two clear pixels apart; and how large the sheet is"""
    spots, across, down, tall = [], 0, 0, 0
    for width, height in sizes:
        if across and across + width > WIDEST:
            across, down, tall = 0, down + tall + 2, 0
        spots.append((across, down))
        across, tall = across + width + 2, max(tall, height)

    whole = max(x + width for (x, _), (width, _) in zip(spots, sizes)), down + tall

    return spots, whole


def pixelized(name, parts, colours, spots_a_pixel=SPOTS, agent=AGENT):
    """`colours` is how many at most, or the file of a set (palettes/*.hex) to use"""
    spots, (width, height) = spots_for([size for _, size in parts])
    sheet = Image.new('RGBA', (width * spots_a_pixel, height * spots_a_pixel))
    for (picture, (across, down)), (x, y) in zip(parts, spots):
        size = across * spots_a_pixel, down * spots_a_pixel
        sheet.paste(picture.resize(size, Image.BOX), (x * spots_a_pixel, y * spots_a_pixel))

    CACHE.mkdir(parents=True, exist_ok=True)
    source = CACHE / f'{name}.png'
    sheet.save(source)
    inks = ['--colours', str(colours)] if isinstance(colours, int) else ['--palette', str(colours)]
    command = [str(PIXELIZE), str(source), '--out', str(CACHE), '--width', str(width), *inks]
    subprocess.run(command, check=True, capture_output=True, env={**os.environ, 'PIXELIZE_AGENT': agent})
    done = Image.open(CACHE / f'{name}-pixel.png').convert('RGBA')
    assert done.size == (width, height), (done.size, width, height)

    return [done.crop((x, y, x + across, y + down)) for (_, (across, down)), (x, y) in zip(parts, spots)]
