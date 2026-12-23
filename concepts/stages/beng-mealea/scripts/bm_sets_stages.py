"""The two landings of the rope ferry, out of raft.png at its own pixels: the near stage's lamp, that burns
in four frames, and the post the rope is made fast to, and the far stage with the drum the rope is
wound on. Decks on row DECK, their piles 32 rows under it."""
from bm_props_matter import blank, lay
from bm_sets_boards import deck as boarded
from bm_sets_cut import cut, lined, matter
from bm_sets_parts import flame, lamp, over, stage_post, stretched

DECK = 96
TALL = 132
NEAR, FAR = 119, 97
# where the rope leaves the near stage's post, where the lamp burns, and where the drum takes the rope
NEAR_ROPE, NEAR_LAMP = (117, 42), (89, 85)
FAR_ROPE, FAR_LAMP = (38, 67), (86, 85)


# the painting's cleanest piles, by their first columns
PILES = (17, 42, 68, 119)


# the boards of the far landing (bm_sets_boards.py), mended
FAR_BOARDS = ((8, '^'), (5, '-'), (11, '-'), (9, 'o'), (6, '-'), (14, '-'), (7, '^'), (5, 'o'), (10, '-'), (8, '-'), (6, 's'), (8, '-'))


def deck(boards, seed, piles, ropes=()):
    """Boards on piles, their feet mossy, as deep as the bed of the shallows."""
    top = boarded(boards, seed, ropes)
    out = blank(top.width, 39)
    for i, x in enumerate(piles):
        first = PILES[i % len(PILES)]
        pile = matter(cut('raft', (first, 122, first + 8, 146)), 'new_timber moss lotus')
        lay(out, stretched(pile, 4, 33), x, 6)

    # the shade the boards throw on their own piles
    out.light[8:11][out.light[8:11] > 0.3] -= 0.2

    return lay(out, top, 0, 0)


def lamp_on(out, spot, frame):
    x, y = spot
    lay(out, lamp(), x - 5, DECK - 8)

    return lay(out, flame(frame), x - 2, y - 3)


def near_stage(frame):
    """Its lamp and the post the rope ends on: its boards and its gong are in the causeway's own pictures
    (bm_scene_causeway_stage.py, bm_scene_causeway_gong.py), so the whole gong stands in that zone's last screen."""
    out = over((NEAR, TALL), (stretched(stage_post(), 18, 60), 106, DECK - 60))

    return lamp_on(lined(out, but=('rope',)), NEAR_LAMP, frame)


def far_stage(frame):
    drum = matter(cut('raft', (236, 82, 295, 116)), 'new_timber rope')
    out = over((FAR, TALL), (deck(FAR_BOARDS, 13, (4, 33, 62, 85), (60,)), 0, DECK - 1), (drum, 18, DECK - 34))

    return lamp_on(lined(out, but=('rope',)), FAR_LAMP, frame)
