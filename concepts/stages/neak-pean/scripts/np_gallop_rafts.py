"""The raiders' two rafts, whole, breaking and going down, from chatgpt/rework/g-rafts.png: two sheet
px to a world px. Every cut keeps its deck on one row, as gallop-boats.js has it."""
import numpy as np
from PIL import Image

from np_art import graded
from np_gallop_own import REWORK, aired, own_pixels
from np_gallop_raft import BOATS, without_plum
from np_settle import settled

SIZE = 2.5
# a tone under the heroes' own raft, so the crew stands out on it and the two decks are told apart
LIGHT = {'multiply': (0.84, 0.9, 0.88), 'saturation': 0.8}
# the log raft goes by behind ours, in the same old wood: a breath of the lake's air lies on it, and its
# bark, its knots and its straw ropes are still read
FAR, AIR = {'multiply': (0.86, 0.88, 0.83), 'saturation': 0.76}, 0.1
# each row of the sheet: the rows it lies between, the row the crew's feet are on, and its rafts' names
ROWS = [
    ((60, 190), 112, 'np-buffalo-raft'),
    ((190, 352), 251, 'np-log-raft'),
]
STATES = [((0, 192), ''), ((192, 400), '-break'), ((400, 627), '-wreck')]
# rows kept over the deck and under it, in every state
OVER, UNDER = 50, 56


def cut(sheet, across, rows, feet):
    """One raft, as wide as it is, `OVER` rows from its top to its deck."""
    alone = sheet.crop((across[0], rows[0], across[1], rows[1]))
    left, _, right, _ = alone.getbbox()
    wide = (right - left + 1) // 2 * 2
    out = Image.new('RGBA', (wide, OVER + UNDER))
    above = feet - rows[0] - OVER
    out.alpha_composite(alone.crop((left, max(0, above), right, alone.height)), (0, max(0, -above)))

    return out


def main():
    sheet = own_pixels(REWORK / 'g-rafts.png', SIZE, exact=True)
    for rows, feet, name in ROWS:
        for across, state in STATES:
            piece = cut(sheet, across, rows, feet)
            is_far = name == 'np-log-raft'
            raft = without_plum(aired(graded(piece, **FAR), AIR) if is_far else graded(piece, **LIGHT))
            raft = settled(raft, 0.02)
            raft.save(BOATS / f'{name}{state}.png', optimize=True)
            print(name + state, raft.size, np.asarray(raft)[OVER + 2, :, 3].astype(bool).sum())


if __name__ == '__main__':
    main()
