"""The ferry's wash on the old canal: the curl off her stem and the broken water behind her stern."""

from pd_back_water_kit import picture_of
from pd_zone_canal_things import drawn
from pd_zone_canal_wet import SILT

# the wash rides with the ferry: its picture starts this far before her deck's left end
WASH = {'width': 190, 'height': 13, 'line': 6, 'stern': 66, 'stem': 160, 'step': 5, 'reach': 62}
CREST = (246, 240, 222)
WASH_TONES = {'#': (*CREST, 250), '+': (*SILT[3], 235), 'o': (*SILT[2], 220), '-': (*SILT[0], 200)}
# the curl a hauled hull pushes off its stem: # its crest, + foam, o the silt it lifts, - its shade
CURLS = [['....##.................',
          '..##++##...............',
          '.#+ooo++##.............',
          '#+oooooo++##+..........',
          '+oooooooooo+++##..++...',
          '.--ooo------ooo+++..++.',
          '....----..-----........'],
         ['...##..................',
          '.##++##.#..............',
          '#+oooo++##.............',
          '+oooooooo++##..........',
          'oooooooooooo++##+..+...',
          '--oooo-----oooo+++...++',
          '...-----..------.......'],
         ['.......#...............',
          '..###.##...............',
          '##+++###...............',
          '+ooooo+++###...........',
          'ooooooooooo++###..++...',
          '.-oooo------ooo++++..+.',
          '...----...-----........']]
TRAIL = [(0, 9, 0), (4, 12, 2), (9, 7, 4), (13, 10, 1), (19, 13, 3), (24, 8, 0), (27, 6, 5)]


def wash(frame):
    """The curl off the hauled hull's stem, and behind her stern a churned patch that breaks up into
    strokes: they lie still as she goes on, and thin out as they are left."""
    pixels = drawn(WASH['width'], WASH['height'])
    for row, marks in enumerate(CURLS[frame % 3]):
        for column, mark in enumerate(marks):
            if mark in WASH_TONES:
                pixels[row + 1, WASH['stem'] + column] = WASH_TONES[mark]

    for turn in range(3):
        for start, length, down in TRAIL:
            stroke(pixels, start + turn * 30 + frame * WASH['step'], length, WASH['line'] + down)

    churn(pixels, frame)

    return picture_of(pixels)


def stroke(pixels, behind, length, row):
    fade = 1 - behind / WASH['reach']
    left = WASH['stern'] - behind - length
    if fade <= 0 or left <= 0:
        return

    pixels[row, left:left + length] = (*(CREST if fade > 0.55 else SILT[3]), round(110 + 140 * fade))
    pixels[row + 1, left + 1:left + length + 1] = (*SILT[0], round(150 * fade))


# the broken water at the stern, a stroke a line: how far behind it, how long, rows from the line, tone
CHURN = [(0, 13, -2, 3), (3, 8, -3, 2), (0, 19, -1, 4), (1, 11, 0, 2), (14, 9, 0, 3),
         (0, 7, 1, 4), (9, 13, 1, 3), (3, 15, 2, 2), (21, 6, 2, 3), (0, 9, 3, 1), (12, 10, 3, 2)]


def churn(pixels, frame):
    """Right behind the stern, where the water closes again: level strokes of foam over lifted silt, each
    longer and shorter on a beat of its own, never a scribble."""
    for index, (behind, length, down, tone) in enumerate(CHURN):
        beat = (frame + index) % 3
        right = WASH['stern'] - behind - beat
        left = max(0, right - length + beat)
        colour = CREST if tone == 4 else SILT[tone]
        pixels[WASH['line'] + down, left:right] = (*colour, 245 if tone > 2 else 215)
