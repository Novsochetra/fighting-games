"""The raft that comes in behind the first one: the same big bamboos, and on them no hutch but a low frame, two
forked sticks and a ridge cane, a sheet of thatch leant against its after end and the raiders' catch under it. A
third lower than the hutch, and seen through. Light from the left."""
from PIL import Image

from pd_zone_canal_outlier import trap
from pd_zone_canal_raft import BOATS, CANE, DECK, THATCH, raft, wrecked
from pd_zone_canal_things import cane

FLOOR = DECK[2]
RIDGE = FLOOR - 18
AFT, FORE = DECK[0] + 13, DECK[0] + 55
# her own bamboos, laid otherwise than the first one's
BEDS = [((6, 111), 30, 4), ((11, 118), 34, 7), ((10, 107), 38, 4), ((8, 115), 42, 6)]
LASHED = [(17, 2), (39, 3), (64, 2), (88, 3)]
# how thick the leant sheet is, and where its foot stands
SHEET, FOOT = 5, DECK[0] - 2
# gourds hung to dry from the ridge: column, how long a cord, how big
GOURDS = [(DECK[0] + 24, 3, 2), (DECK[0] + 45, 5, 2), (DECK[0] + 49, 2, 1)]


def open_frame(pixels):
    for column, lean in ((FORE, -1), (AFT, 1)):
        cane(pixels, [(column, FLOOR - 1), (column + lean, RIDGE - 2)], CANE[:4], 2, 8)
        pixels[RIDGE - 3, column + lean - 1] = pixels[RIDGE - 3, column + lean + 2] = (*CANE[2], 255)

    leant_sheet(pixels)
    cane(pixels, [(AFT - 4, RIDGE), (FORE + 6, RIDGE + 1)], CANE[1:], 2, 11)
    for column in (AFT, FORE - 1):
        pixels[RIDGE - 1:RIDGE + 3, column:column + 2] = (*CANE[0], 255)
    for gourd in GOURDS:
        hung(pixels, gourd)
    catch(pixels)


def leant_sheet(pixels):
    """Seen on its edge from the ridge down to the raft's stern: straw in uneven lengths, its underside dark."""
    long = FLOOR - 1 - RIDGE
    for down in range(long + 1):
        left = round(AFT - (AFT - FOOT) * down / long)
        ragged = (down * 7) % 5 // 2
        for across in range(-ragged, SHEET + 1):
            tone = 4 if across <= 0 else 3 if across == 1 else 2 if across < SHEET - 1 else 0
            tone -= (down * 3 + across) % 7 == 0
            pixels[RIDGE + down, left + across] = (*THATCH[max(tone, 0)], 255)


def hung(pixels, gourd):
    column, cord, half = gourd
    top = RIDGE + 3 + cord
    pixels[RIDGE + 2:top, column] = (*CANE[0], 255)
    for row in range(half * 2 + 1):
        wide = half - (row == 0) - (row == half * 2 and half > 1)
        for across in range(-wide, wide + 1):
            tone = 4 if across == -wide and row < half * 2 else 1 if across == wide else 3
            pixels[top + row, column + across] = (*CANE[tone], 255)


def catch(pixels):
    """Two fish traps, one on its side against the other, a rolled mat before them and a basket amidships."""
    canvas = Image.fromarray(pixels)
    stood, lying = trap(10, 13, CANE), trap(8, 12, CANE).rotate(90, expand=True)
    canvas.alpha_composite(stood, (DECK[0] + 17, FLOOR - 13))
    canvas.alpha_composite(lying, (DECK[0] + 27, FLOOR - 8))
    pixels[:] = canvas

    for row, (first, last) in enumerate(((1, 11), (0, 12), (0, 12), (1, 11))):
        for x in range(first, last):
            tone = (3, 2, 1, 0)[row] + (x in (3, 8) and row < 2)
            pixels[FLOOR - 4 + row, DECK[0] + 40 + x] = (*THATCH[tone], 255)
    for row, (first, last) in enumerate(((2, 9), (0, 11), (0, 11), (1, 10), (1, 10), (2, 9))):
        for x in range(first, last):
            tone = 3 if x < 3 else 2 if x < 7 else 1
            pixels[FLOOR - 6 + row, DECK[0] + 66 + x] = (*CANE[tone - ((x + row) % 3 == 0) if row else 0], 255)


def rafts():
    """Both, whole and broken: the one with the hutch, and the one that follows it."""
    whole = {'pd-raft-canal': raft(), 'pd-raft-open-canal': raft(open_frame, BEDS, LASHED)}

    return {BOATS / f'{name}{end}.png': draw(picture) for name, picture in whole.items()
            for end, draw in (('', lambda same: same), ('-wreck', wrecked))}
