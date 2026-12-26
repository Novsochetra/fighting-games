"""What stands loose in the court of the Fallen Sanctuary, out of ChatGPT's sheets `thorns-s` and `things-s`: the two
thickets with what is left of them once they are cut down, the lamps, the bowl of marigolds on the altar, and the
stones the Ap lifts out of the temple, whole and burst."""
import numpy as np

from bm_new_roofs_things import clean, cuts, reduced
from bm_new_sheet import keyed, saved

GAME = 'apps/web/games/steel-and-dust-2/assets'
DRESS = f'{GAME}/backdrops/beng-mealea/dress'
# both sheets are a little lighter and redder than the finished screen
SHADE, THORN_SHADE, CANES = np.array([0.88, 0.88, 0.82]), np.array([0.8, 0.72, 0.66]), (1.2, 0.98, 0.74)
STONE = (1.34, 0.94, 0.68)

# (file, the row a thicket stands on, the middle of each of its three states, frame's width and height)
THICKETS = [('bm-thicket', 84, (62, 187, 308), 58, 34), ('bm-thicket-parted', 189, (67, 193, 306), 62, 52)]
# (piece, name, its tone where the key has blushed it), by their order on the sheet: flowers keep their own
THINGS = [(0, 'heap-lamp-court-dark', STONE), (1, 'heap-lamp-gate', STONE), (2, 'heap-offering', None)]
STONES = ['loose', 'lotus', 'corbel']
BURST = 44


def shaded(part, tone=None, shade=SHADE):
    part = clean(part, tone) if tone else part.copy()
    part[..., :3] = (part[..., :3] * shade).astype(int)

    return part


def thorns():
    """The sheet with the thickets, no pink left on the pale tips of the thorns."""
    sheet = shaded(keyed('thorns-s'), CANES, THORN_SHADE)
    red, green, blue = (sheet[..., i] for i in range(3))
    pink = (red >= green) & (blue > green * 0.86)
    sheet[..., 2] = np.where(pink, green * 0.8, blue)

    return sheet


def thickets():
    sheet = thorns()
    for name, foot, middles, wide, tall in THICKETS:
        frames = [sheet[foot + 1 - tall : foot + 1, x - wide // 2 : x + wide // 2] for x in middles]
        saved(np.concatenate(frames, axis=1), f'{GAME}/sprites/lake/{name}.png')


def things():
    parts = cuts('things-s')
    for index, name, tone in THINGS:
        saved(shaded(parts[index], tone), f'{DRESS}/{name}.png')

    for index, name in enumerate(STONES):
        whole, burst = (shaded(parts[at + index], STONE) for at in (4, 7))
        saved(whole, f'{DRESS}/heap-stone-{name}.png')
        saved(reduced(burst, min(BURST, burst.shape[1]), burst.shape[0]), f'{DRESS}/heap-stone-{name}-broken.png')


if __name__ == '__main__':
    thickets()
    things()
