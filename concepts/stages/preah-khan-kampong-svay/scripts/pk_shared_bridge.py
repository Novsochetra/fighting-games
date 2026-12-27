"""The raiders' rope bridge over the breach, its boards and posts out of wall-scene-c (`pk_wall_painted_bridge.py`) and its
rope out of `pk-works` (`pk_shared_bridge_rope.py`): its two ends, which stand; the rope and the loose planks between them
in five frames, whole, shaking, falling, and shaking with cracks that open; and what hangs from the ends once the planks
are gone (`pk-torn`): splintered boards, the snapped rope and frayed strands, three frames as the rope whips down and four
as it sways.

    ~/flux3-env/bin/python pk_shared_bridge.py
"""
import numpy as np
from PIL import Image

from pk_people_lib import leaned
from pk_props_lib import GAME, SHEETS
from pk_sheet import clear, light, onto, palette_of, picture_of, solid
from pk_shared_bridge_rope import FROM, GAP, HIGH, LOOSE, TO, WALK, frays, rail
from pk_shared_lib import set_on
from pk_shared_save import problems, save
from pk_wall_painted_bridge import boards, roped, standing_post
from pk_wall_torn import torn

# the near post stands on the wall's end, not over the edge of it, the far one on the ledge under the deck: first column,
# foot, and the first row of each lashing counted from its top
POST_TOP, POSTS = 3, ((742, 31, (3, 20)), (846, 58, (3, 20)))
DECK = (738, 862)
LEDGE = WALK + 34
# each end's picture is centred on its deck, so it is as wide on the side where there is nothing: the deck's
# middle, half the picture, and from where to where the end stands
ENDS = {'wall/bridge-end-16': (756, 28, (728, 764)), 'wall/bridge-end-32': (844, 28, (828, 872))}
BOARD = 16
FRAME = (LOOSE[1] - LOOSE[0], HIGH)
# where in a board its crack opens, and how the crack wanders as it goes down
CRACK_AT, CRACK = (5, 10, 7, 4), (0, 1, 1, 2, 1, 2)
EMBER, DARK = (244, 84, 44), (52, 34, 26)


def standing():
    """Both ends without a rope: boards as far as the gap, and the posts."""
    out = set_on(clear(LEDGE, TO - FROM), boards(DECK[1] - DECK[0]), DECK[0] - FROM, WALK)
    out[:, GAP[0] - FROM:GAP[1] - FROM] = 0
    # the board that stays is cut square where its neighbour went
    out[WALK:WALK + 6, [GAP[0] - 1 - FROM, GAP[1] - FROM], :3] = DARK
    for column, foot, lashed in POSTS:
        out = set_on(out, standing_post(foot - POST_TOP, lashed), column - FROM, POST_TOP)

    return out


def ends():
    """Each end as it stands, down to its last row of paint."""
    made = {}
    for name, (middle, half, stands) in ENDS.items():
        art = standing()
        gone = [x for x in range(FROM, TO) if not stands[0] <= x < stands[1]]
        art[:, np.array(gone) - FROM] = 0
        art = art[:, middle - half - FROM:middle + half - FROM]
        made[name] = art[:np.flatnonzero(solid(art).any(1)).max() + 1]

    return made


def between(art):
    """What a picture has over and between the ends, in the loose picture's own frame."""
    out = art.copy()
    behind = solid(standing())
    out[:len(behind)][behind] = 0

    return out[:, LOOSE[0] - FROM:LOOSE[1] - FROM]


def whole(sag=0, drops=(0, 0, 0, 0)):
    """The rope from post to post and the loose boards; a board may lie lower."""
    out = frays(max(drops))
    planks = boards(GAP[1] - GAP[0])
    planks[:, BOARD - 1::BOARD, :3] = DARK
    for i, drop in enumerate(drops):
        out = set_on(out, planks[:, BOARD * i:BOARD * (i + 1)], GAP[0] - FROM + BOARD * i, WALK + drop)

    return between(set_on(out, rail(sag), 0, 0))


def fallen():
    """The boards come down one by one."""
    out = clear(FRAME[1], FRAME[0])
    plank = picture_of(np.pad(boards(BOARD), ((1, 1), (1, 1), (0, 0))))
    left = GAP[0] - LOOSE[0]
    for x, y, lean in ((1, 30, -0.35), (17, 46, 0.6), (33, 40, -0.55), (43, 29, 0.3)):
        turned = np.asarray(leaned(plank, lean, (*DARK, 255))).astype(float)
        out = set_on(out, turned, left + x, y)

    return out


def cracked(art, deep):
    """The shaking boards as they give: their lit top glows red, and a crack opens across each, `deep` rows down."""
    out = art.copy()
    wood = solid(art) & (light(art) > 70)
    for i in range((GAP[1] - GAP[0]) // BOARD):
        left = GAP[0] - LOOSE[0] + BOARD * i
        for x in range(left, left + BOARD - 1):
            if wood[WALK + 3:WALK + 6, x].all():
                top = next(row for row in range(WALK, WALK + 6) if wood[row, x])
                out[top, x, :3] = EMBER
        middle = left + CRACK_AT[i % len(CRACK_AT)]
        for row in range(deep):
            x = middle + CRACK[row]
            rows = np.flatnonzero(wood[WALK:WALK + 10, x]) + WALK
            if row < len(rows):
                out[rows[row], x, :3] = DARK

    return out


def loose_sheet():
    shaking = whole(2, (1, 2, 1, 0))
    frames = [whole(), shaking, fallen(), cracked(shaking, 3), cracked(whole(3, (2, 3, 2, 1)), 6)]

    return np.concatenate(frames, axis=1)


def save_sheet(name, art, palette):
    done = onto(art, palette)
    if problems(name, done, False):
        raise SystemExit(problems(name, done, False))
    picture_of(done).save(GAME / f'assets/sprites/lake/{name}.png', optimize=True)

    return picture_of(done)


def main():
    pictures = ends()
    save(pictures, 32)
    sheets = {'pk-planks': loose_sheet(), 'pk-torn': roped(np.concatenate(torn(LOOSE, GAP, WALK), axis=1))}
    palette = palette_of([*sheets.values(), *pictures.values()], 32)
    for name, art in sheets.items():
        picture = save_sheet(name, art, palette)
        board = Image.new('RGBA', picture.size, (150, 142, 122, 255))
        board.alpha_composite(picture)
        board.resize((board.width * 3, board.height * 3), Image.NEAREST).convert('RGB').save(SHEETS / f'{name}.png')


if __name__ == '__main__':
    main()
