"""What is walked on and is not ground: the plank walkways. Each picture's
`walk` row is the one under the feet; posts end on whole blocks."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_dress_water_bamboo import letters
from pd_dress_water_finish import few, shade_under
from pd_dress_water_paint import village
from pd_dress_water_tools import own

INK = (16, 18, 22)
BEAM = ((104, 94, 78), (66, 62, 58))


def strip():
    """The village kit's own deck: its ledge's middle, 64 px that repeat, so a walkway and the deck
    beside it are one carpenter's work."""
    kit = Image.open(BACKDROPS / 'kit-pd-village.png').convert('RGBA')

    return kit.crop((16, 80, 80, 87))


def post(length):
    """A round timber post, as thick as the village's own, any length, its grain never repeating in
    a way that shows: the painting's post is 43 rows long and is turned over for the rest."""
    grain = village(own('tile-village-blocks', (6, 15, 14, 58)))
    out = Image.new('RGBA', (grain.width + 1, length))
    for i, top in enumerate(range(0, length, grain.height)):
        out.alpha_composite(grain if i % 2 == 0 else grain.transpose(Image.Transpose.FLIP_TOP_BOTTOM), (0, top))
    pixels = np.asarray(out).copy()
    pixels[:, 0, :3], pixels[:, -1] = INK, (*INK, 255)

    return Image.fromarray(pixels)


def planks(width, start=0):
    """`width` of planks edge-on, over the beam that carries them, outlined at both ends."""
    deck = np.asarray(strip())
    columns = (np.arange(width) + start) % deck.shape[1]
    pixels = np.zeros((11, width, 4), np.uint8)
    pixels[:7] = deck[:, columns]
    pixels[[7, 10]] = (*INK, 255)
    for row, colour in zip((8, 9), BEAM):
        pixels[row] = (*colour, 255)
        pixels[row, 5::11] = (*BEAM[1], 255)
    pixels[7:, [0, 1, -2, -1]] = 0
    pixels[7:, [2, -3]] = (*INK, 255)
    pixels[1:7, [0, -1]] = (*INK, 255)
    pixels[0, [0, -1]] = 0

    return Image.fromarray(pixels)


def braced(canvas, left, top, way):
    """A knee brace from a post up to the beam: a diagonal two pixels thick in its outline."""
    pixels = np.asarray(canvas).copy()
    for step in range(9):
        x, y = left + way * step, top - step
        for down, colour in ((-1, INK), (0, (150, 136, 110)), (1, (92, 84, 72)), (2, INK)):
            if pixels[y + down, x, 3] == 0 or down in (0, 1):
                pixels[y + down, x] = (*colour, 255)

    return Image.fromarray(pixels)


def wetted(leg, rows=26):
    """The foot of a post that has stood in the flood: darker and green to the high-water mark."""
    pixels = np.asarray(leg).astype(float)
    for i in range(min(rows, pixels.shape[0])):
        share = min(1, (i + 1) / 6) * 0.42
        pixels[-rows + i if rows <= pixels.shape[0] else i, :, :3] *= 1 - share
        pixels[-rows + i if rows <= pixels.shape[0] else i, :, :3] += np.array((40, 50, 30)) * share * 0.8

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


def walkway(width, drop, inset=6):
    """Planks on a pair of posts that reach `drop` rows under the walk line."""
    deck = planks(width, {48: 0, 64: 21, 96: 9}.get(width, 40))
    leg = shade_under(post(drop - 7), range(0, 9))
    leg = wetted(leg) if drop > 64 else leg
    out = Image.new('RGBA', (width, drop))
    for left in (inset, width - inset - leg.width):
        out.alpha_composite(leg, (left, 7))
    if drop > 32:
        out = braced(braced(out, inset + leg.width, 19, 1), width - inset - leg.width - 1, 19, -1)
    if width > 80:
        out.alpha_composite(leg, ((width - leg.width) // 2, 7))
    out.alpha_composite(deck)

    return few(out, 24)


SPLINTERS = (1, 4, 2, 0, 5, 3, 6, 9, 7, 10, 8)
LOOSE_PLANK = ['.hhm..', '.hmmi.', 'ihmms.', '.hmms.', '.hmmsi', '.ihmsi', '..hmsi', '..hmsi', '..hmms', '..ihms', '...hsi', '...i..']


def stub(width, drop):
    """A walkway snapped off at its right: its last planks are splintered, one hangs by a nail."""
    out = np.asarray(walkway(width + 16, drop, 8)).copy()[:, :width]
    out[11:, width - 16:] = 0
    for row, bite in enumerate(SPLINTERS):
        out[row, width - bite:] = 0
        out[row, width - 1 - bite] = (*INK, 255)
    canvas = Image.new('RGBA', (width, drop))
    wood = {'i': INK, 'h': (196, 180, 146), 'm': (146, 132, 106), 's': (96, 88, 74)}
    canvas.alpha_composite(letters(LOOSE_PLANK, wood), (width - 19, 10))
    canvas.alpha_composite(Image.fromarray(out))

    return few(canvas, 24)


def deck_pieces():
    return {
        'pdWalk64': walkway(64, 48),
        'pdStubRight': stub(48, 112),
    }
