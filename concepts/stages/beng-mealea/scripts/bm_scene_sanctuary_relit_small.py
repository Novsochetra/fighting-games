"""The court's small lights on its stones, painted as its lamps are (bm_scene_sanctuary_relit.py): the coals left in a bowl, the
candles before the gate, and the lamp in the raiders' adit, high and low."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, onto, palette_of, without_specks
from bm_inks import LAMPLIT
from bm_kit_heap_light import patchy
from bm_kit_matter import ramp
from bm_scene_sanctuary_relit import HALF, LAST, WARMED, box_round, lamplit, painted
from bm_scene_sanctuary_seen import MOUTH, ROAD, coloured, faces, facing, far_in, places, under_floor

# what is left in a bowl whose flame is out: the coals light the bowl they lie in and nothing past it
EMBER_HALF, EMBER_REACH, BOWL = 14, 13, (-8, 11, 6)
ASH = ramp('#3a3a33', '#5a4630', '#85552c', '#b0692f', '#d58a3c')


def ember_lit(flame):
    left, top = flame[0] - EMBER_HALF, ROAD - flame[1] - EMBER_HALF
    box = box_round(left, top, (EMBER_HALF, EMBER_HALF), False)
    y, x = np.mgrid[-EMBER_HALF:EMBER_HALF, -EMBER_HALF:EMBER_HALF] + 0.5
    turned = facing(box, x, y)
    near = 1 - np.hypot(x, y * 0.9) / EMBER_REACH
    face, steps = faces(box)
    # it narrows to its stem, and what is beside that is another stone
    narrower = np.maximum(y - 1, 0) * 1.3
    bowl = (x > BOWL[0] + narrower) & (x < BOWL[1] - narrower) & (y > -1) & (y < BOWL[2])
    out = painted(steps * 0.35 + near * 3 + turned * 0.8 - 0.9, ASH, face & bowl)

    return Image.fromarray(out.round().astype(np.uint8))


# the candles before the gate: where their flames stand, as `lamps` are written, half their picture and where their three rings end
CANDLE_AT, CANDLE_HALF, CANDLE_RINGS = (330, 41), (28, 22), (6.5, 15.5, 25)


def candle_lit(beat):
    """Three wicks light the step they stand on, its lip and the foot of what is by them, and no more."""
    left, top = CANDLE_AT[0] - CANDLE_HALF[0], ROAD - CANDLE_AT[1] - CANDLE_HALF[1]
    box = box_round(left, top, CANDLE_HALF, False)
    y, x = np.mgrid[-CANDLE_HALF[1]:CANDLE_HALF[1], -CANDLE_HALF[0]:CANDLE_HALF[0]] + 0.5
    turned = facing(box, x, y)
    ragged = patchy((2 * CANDLE_HALF[0], 2 * CANDLE_HALF[1]), (6, 4), 77 + beat) * 1.6 + beat * 1.5
    # it lies along the floor, and reaches farther that way than up
    off = np.hypot(x * 0.82, y * 1.2) + ragged - turned * 2.6
    face, steps = faces(box)
    amber, warm, last = (off < end for end in CANDLE_RINGS)
    # what is dark by itself, as the hollow behind them, is bronze and no rust
    amber &= steps + turned > 2.8
    out = painted(steps + 0.4 + turned * 0.6, LAMPLIT, face & amber)
    out += painted(steps + 0.2 + turned * 0.6, WARMED, face & warm & ~amber)
    out += painted(steps + 0.1 + np.maximum(turned, 0) * 0.6, LAST, face & last & ~warm)
    # the garland on the lamp near by is gold already
    out[far_in(left, top, CANDLE_HALF) | under_floor(left, top, CANDLE_HALF) | coloured(box)] = 0

    return without_specks(Image.fromarray(out.round().astype(np.uint8)), 3)


# the lamp in the raiders' adit under the hoist, as `lamps` are written: [at, rise]
ADIT_LAMP = (66, -19)
# where the court's own stones begin, which stand before the shaft and have their backs to it
COURT_FROM = 96


def adit_lit(beat=0):
    pixels = np.asarray(lamplit(ADIT_LAMP, beat=beat)).copy()
    pixels[:, COURT_FROM - ADIT_LAMP[0] + HALF[0]:] = 0

    return Image.fromarray(pixels)


def adit_low():
    """The same lamp burning low, once her night has come over the court: one ring of bronze, then only edges."""
    half = HALF
    left, top = ADIT_LAMP[0] - half[0], ROAD - ADIT_LAMP[1] - half[1]
    whole = np.asarray(lamplit(ADIT_LAMP, beat=1)).copy()
    y, x = np.mgrid[-half[1]:half[1], -half[0]:half[0]] + 0.5
    turned = facing(box_round(left, top, half, False), x, y)
    whole[np.hypot(x, y * 1.2) - turned * 5 > 15] = 0
    whole[:, COURT_FROM - left:] = 0

    return Image.fromarray(whole)


def mouth_lit():
    """The shaft's mouth with its lamp burning, for the ride, which lays it over whatever moves in the court."""
    out = Image.open(BACKDROPS / 'dress/heap-hoist-mouth.png').convert('RGBA')
    x, y = ADIT_LAMP[0] - MOUTH[0], ROAD - ADIT_LAMP[1] - (MOUTH[1] - 10)
    out.alpha_composite(adit_lit(), (x - HALF[0], y - HALF[1]))
    flame = Image.open(BACKDROPS / 'fx/flame-lamp-0.png').convert('RGBA')
    out.alpha_composite(flame, (x - flame.width // 2, y + 2 - flame.height))

    return onto(out, palette_of([out], 40))


# the two whose coals last
EMBERS = (1, 4)


def small_lights():
    flames = places()['lamps']
    lamps = {f'fx/heap-lit-adit-{beat}': (lambda beat=beat: adit_lit(beat)) for beat in (0, 1)}
    lamps['fx/heap-lit-adit-low'] = adit_low
    lamps.update({f'fx/heap-lit-candles-{beat}': (lambda beat=beat: candle_lit(beat)) for beat in (0, 1)})
    lamps['dress/heap-hoist-mouth-lit'] = mouth_lit
    lamps.update({f'fx/heap-lit-ember-{lamp}': (lambda lamp=lamp: ember_lit(flames[lamp])) for lamp in EMBERS})

    return lamps
