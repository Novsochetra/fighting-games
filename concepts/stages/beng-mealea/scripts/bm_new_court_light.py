"""The light on the stones of the Fallen Sanctuary: what each lamp lights (`fx/heap-lit-*`, two beats of one flame) and
the whole court in the Ap's own light, from its left and from its right (`fx/heap-hers-*`). Every pixel is one of the
finished screen's own, as much warmer as ChatGPT painted the stones by its lamps (`court-b-lit`), or paler in her jade."""
import numpy as np
from PIL import Image
from scipy import ndimage

from bm_new_court import FLOOR, GAME, LEFT, WIDE, lintels, opened, pillars, road
from bm_new_court_gate import AT as GATE_AT, BEFORE, gate
from bm_new_sheet import saved

# each lamp's flame (24-beng-mealea-lamps.js) and how far it reaches
COURT = [(117, 105), (152, 105), (167, 161), (226, 121), (255, 97)]
GATE, CANDLES = (315, 115), (366, 137)
REACH, GATE_REACH, CANDLES_REACH = 38, 62, 24
# how much brighter the stones right by a flame are on the painted screen, and in how many rounds that falls off
WARM, ROUNDS, BEATS = np.array([2.5, 2.05, 1.14]), 6, (1, 0.86)
FALLS = 1.25

JADE, SIDE = np.array([1.05, 2.0, 1.9]), 0.5
# what stands in the court while she is there: (picture, its left edge, the row under it)
HOIST, OFFERING = ('ride/hoist', 5, 168), ('dress/heap-offering', 183, 160)
LAMPS = [(118, 128), (153, 128), (168, 184), (227, 144), (256, 120)]
THICKETS = [('bm-thicket', 58, 136), ('bm-thicket-parted', 62, 240)]


def laid(court, part, x, y):
    court.lay(part, x, y)


def stones():
    """The court as it stands before the far view, with its gate."""
    court = road()
    for part, middle in pillars():
        laid(court, part, middle - part.shape[1] // 2, FLOOR - part.shape[0])

    for part, x, y in lintels():
        laid(court, part, x, y)

    laid(court, gate(), GATE_AT, BEFORE)

    return court


def beside(court, place):
    name, x, foot = place
    part = opened(f'{GAME}/{name}.png')
    laid(court, part, x, foot - part.shape[0])


def furnished(court):
    beside(court, OFFERING)
    lamp = opened(f'{GAME}/dress/heap-lamp-court-dark.png')
    for x, foot in LAMPS:
        laid(court, lamp, x - lamp.shape[1] // 2, foot + 1 - lamp.shape[0])

    return court


def on_screen(court):
    return court.values[:, -LEFT : WIDE - LEFT]


def lit(court, flame, reach, beat):
    """A round of the stones about a flame, brighter by whole steps toward it."""
    x, y = flame
    box = court.values[max(0, y - reach) : y + reach, x - reach - LEFT : x + reach - LEFT].copy()
    rows = np.arange(-min(y, reach), box.shape[0] - min(y, reach)) + 0.5
    far = np.hypot(np.arange(-reach, reach)[None] + 0.5, rows[:, None]) / reach
    share = np.ceil(np.clip(beat - far, 0, 1) ** FALLS * ROUNDS) / ROUNDS
    box[..., :3] = np.minimum(box[..., :3] * (1 + share[..., None] * (WARM - 1)), 255)
    box[share == 0] = 0

    return np.pad(box, ((2 * reach - box.shape[0], 0), (0, 0), (0, 0)))


def hers(screen, side):
    """The whole court in her light, with that on the side of each stone she is on."""
    light = screen[..., :3] @ np.array([0.3, 0.59, 0.11])
    # by the blocks and the carving, and not by the grain of the stone
    broad = ndimage.uniform_filter(light, (5, 2))
    edge = np.clip(broad - np.roll(broad, side * 2, axis=1), -40, 40)
    tone = light[..., None] * 0.55 + screen[..., :3] * 0.45
    pale = np.clip((tone + SIDE * edge[..., None]) * JADE, 0, 255)

    return np.dstack([pale, screen[..., 3]])


def thorns_left_out(screen):
    for name, wide, x in THICKETS:
        sheet = opened(f'apps/web/games/steel-and-dust-2/assets/sprites/lake/{name}.png')[:, :wide]
        shape = ndimage.binary_closing(np.pad(sheet[..., 3] > 0, 4), iterations=3)[4:-4, 4:-4]
        rows = shape.shape[0]
        screen[FLOOR + 1 - rows : FLOOR + 1, x - wide // 2 : x + wide // 2][shape] = 0

    return screen


def main():
    court = furnished(stones())
    places = [*((str(i), flame, REACH) for i, flame in enumerate(COURT)), ('gate', GATE, GATE_REACH),
              ('candles', CANDLES, CANDLES_REACH)]
    for name, flame, reach in places:
        for index, beat in enumerate(BEATS):
            saved(lit(court, flame, reach, beat), f'{GAME}/fx/heap-lit-{name}-{index}.png')

    beside(court, HOIST)
    screen = thorns_left_out(on_screen(court).copy())
    saved(hers(screen, 1), f'{GAME}/fx/heap-hers-left.png')
    saved(hers(screen, -1), f'{GAME}/fx/heap-hers-right.png')


if __name__ == '__main__':
    main()
