"""What stands loose in the Rubble Field, out of ChatGPT's sheets `decks-k`, `crane-k`, `crane-m`,
`hides-k` and `small-k`:
the raiders' decks at the widths their floors need, what one hides behind, the hanging load, and the small
things, each lamp's pictures lying on one foot."""
import numpy as np

from bm_new_grade import graded, tones
from bm_new_join import shorter, taller
from bm_new_sheet import picture, pieces, saved

ART = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
# the raiders' boards, on the finished screen (columns, rows) and on their sheet
BOARDS, ON_SHEET = ((170, 240), (131, 137)), slice(0, 6)


CRANE_SHADE = np.array([0.86, 0.73, 0.72])
# the library's own stone, for what of the sheet has kept a blush of the key; all lighter is candle and flame
STONE, LIGHT = ((102, 250), (152, 154)), 150
# a creeper's tone where the key has turned it red, for one step of light
LEAF = np.array([0.76, 0.88, 0.4])


def toned(sample, box, screen):
    # as warm and as light as the same matter is on the finished screen
    here, _ = tones(sample)
    there, _ = tones(picture(screen)[slice(*box[1]), slice(*box[0])])

    return lambda values: values * (there / here)


# the crane stands before a wall of its own colour, and in the shade there
def dark(tone):
    return lambda values: tone(values) * CRANE_SHADE


def stony(part, tone):
    dark = part[..., :3].max(axis=2) < LIGHT
    green = part[..., 1] > part[..., 0]

    return np.where((dark & ~green)[..., None], graded(part, tone), part)


def leafy(part):
    light = part[..., :3].mean(axis=2)[..., None]

    return np.dstack([np.minimum(light * LEAF, 255), part[..., 3]]).astype(int)


def sized(part, width, rows=None):
    rows = rows or part.shape[0]
    down = ((np.arange(rows) + 0.5) * part.shape[0] / rows).astype(int)
    across = ((np.arange(width) + 0.5) * part.shape[1] / width).astype(int)

    return part[down][:, across]


def on_foot(parts):
    # the pictures of one flame, all as large as the largest, on one foot and one middle
    rows, width = (max(part.shape[axis] for part in parts) for axis in (0, 1))
    frames = []
    for part in parts:
        frame = np.zeros((rows, width, 4), int)
        left = (width - part.shape[1]) // 2
        frame[rows - part.shape[0] :, left : left + part.shape[1]] = part
        frames.append(frame)

    return frames


def decks(parts):
    first, shelf, second, long, _ = parts
    # posts under the braces come once more, down to the floor each deck stands on
    saved(taller(sized(first, 64), 66, 8), f'{ART}/decks/field-boards-64.png')
    saved(taller(sized(second, 112), 54, 10), f'{ART}/decks/field-boards-112.png')
    saved(taller(sized(long, 160), 52, 14), f'{ART}/decks/field-high-160.png')
    saved(hung(sized(shelf, 48)), f'{ART}/decks/field-shelf-48.png')
    saved(stepped(sized(first, 48)), f'{ART}/decks/field-lookout-48.png')


# the lookout's posts stand on two of the stair's steps: how deep the one on the right is, and from which column
STEP, STEP_FROM = 56, 30


def stepped(deck):
    deck = taller(taller(deck, 66, 14), 66, 14)
    deck[STEP:, STEP_FROM:] = 0

    return deck


GABLE = 62
# the shelf hangs by its knots from two ropes that go up out of the picture, [column of the knot]
KNOTS, UP = (11, 35), 41


def hung(shelf):
    rope = sized(pieces('crane-k')[1][2][48:78, 6:11], 3)
    whole = np.concatenate([np.zeros((UP, shelf.shape[1], 4), int), shelf])
    for knot in KNOTS:
        whole[: UP + 1, knot - 1 : knot + 2] = np.tile(rope, (2, 1, 1))[: UP + 1]

    return whole


def hides(parts, cart):
    gable, planks, rice, _ = parts
    saved(sized(planks, 52, 41), f'{ART}/dress/field-planks.png')
    saved(sized(rice, 50, 34), f'{ART}/dress/field-rice.png')
    # without the blocks it lies on, so that nothing is seen under it
    saved(sized(gable[:GABLE], 62, 44), f'{ART}/dress/field-gable.png')
    saved(sized(cart, 54, 42), f'{ART}/dress/field-cart.png')


# the load swings before the library's wall: a paler stone than that, so that one sees it come
def paler(values):
    grey = values.mean(axis=2, keepdims=True)

    return (values * 0.68 + grey * 0.32) * 1.28


def load(part):
    # a shorter sling: it hangs on the crane's own rope
    small = graded(sized(part, 34, 63), paler)
    saved(shorter(small, (12, 32), 13, 3), f'{ART}/dress/field-hung-block.png')


def lamps(parts):
    tone = toned(parts[0][-9:], STONE, 'library-a')
    parts = [stony(part, tone) for part in parts]
    candles, standing, hanging = parts[:4], [parts[4], parts[5], parts[11], parts[12]], parts[6:10]
    for name, frames in (('candles', candles), ('lamp-floor', standing), ('lamp-hang', hanging)):
        for index, frame in enumerate(on_foot(frames)):
            saved(frame, f'{ART}/dress/field-{name}-{index}.png')


def small(parts):
    saved(sized(parts[13], 28, 32), f'{ART}/dress/field-tray.png')
    saved(sized(parts[10], 25, 38), f'{ART}/dress/field-lotus-pot.png')
    for long, part in zip((60, 76, 92), parts[16:19]):
        saved(taller(leafy(part), 40, long - part.shape[0]), f'{ART}/dress/field-creeper-{long}.png')


def main():
    whole = {name: [part for _, _, part in pieces(name)] for name in ('decks-k', 'hides-k', 'crane-k', 'small-k')}
    wood = toned(whole['decks-k'][0][ON_SHEET], BOARDS, 'wood-a')
    decks([graded(part, wood) for part in whole['decks-k']])
    hides(whole['hides-k'], whole['crane-k'][2])
    load(whole['crane-k'][1])
    crane = pieces('crane-m')[0][2]
    saved(graded(crane, dark(toned(crane, BOARDS, 'wood-a'))), f'{ART}/dress/field-crane.png')
    lamps(whole['small-k'])
    small(whole['small-k'])


if __name__ == '__main__':
    main()
