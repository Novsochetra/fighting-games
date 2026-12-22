"""What the raiders' lookout has set up on the old water gate's kerb: a bamboo pole with a red rag on it, and at its
foot his mat, his gourd and a hooded lamp of clay, its flame out of the rain."""
from pd_back_water_fields import tones
from pd_zone_canal_gate_bricks import LOW
from pd_zone_canal_things import cane

CANE = tones('2b2b27', '5c5640', '857a56', 'aa9d74')
CORD = tones('5a4c38', '9a8460')
RAG = tones('5e1f1e', '8f2f28', 'b8463a')
MAT = tones('3b3229', '675a42', '8a7a57', 'a99a72')
GOURD = tones('42301f', '765733', 'a07c46')
CLAY = tones('3f2a22', '6d4634', '99654a', 'c08d68', 'ffb458', 'ffe49a')
POLE, HEAD = 88, LOW - 34
# where the lamp's flame stands, counted from the kerb as the rest is
LAMP = (80, LOW - 4)

RAG_LINES = ['122.....', '12221...', '.122221.', '.0112220', '..0.1110', '.....00.']
MAT_LINES = ['..3333333333..', '.323232323231.', '32212221222110', '21102110211011', '.110111011010.']
LAMP_LINES = ['....2....', '...232...', '.1233211.', '.1322211.', '13244421.', '12455421.', '12455421.', '13244211.', '.1111110.']
GOURD_LINES = ['..1..', '..1..', '.121.', '.121.', '12210', '12210', '.110.']


def laid(pixels, lines, corner, tone_of):
    x, y = corner
    for row, line in enumerate(lines):
        for column, mark in enumerate(line):
            if mark != '.':
                pixels[y + row, x + column] = (*tone_of[int(mark)], 255)


def watch_pole(pixels):
    cane(pixels, [(POLE, LOW), (POLE, HEAD)], CANE, 3, 9)
    for row in range(3):
        pixels[HEAD + 5 + row, POLE - 1:POLE + 4] = (*CORD[row % 2], 255)

    laid(pixels, RAG_LINES, (POLE + 3, HEAD + 6), RAG)
    laid(pixels, MAT_LINES, (60, LOW - 5), MAT)
    laid(pixels, GOURD_LINES, (55, LOW - 7), GOURD)


def clay_lamp(pixels):
    """Laid on after its own light, or its clay would burn too."""
    laid(pixels, LAMP_LINES, (LAMP[0] - 4, LOW - 9), CLAY)
