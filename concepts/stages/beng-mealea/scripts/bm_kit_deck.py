"""The raiders' new road: honey planks on a crib they threw up in a week. One picture of the four places it
stands on the ground: long baulks run past plain posts, the timber behind them two steps darker or old and grey,
one ragged opening shows the stones they built against, and everything that hangs is tied to something."""
import numpy as np

from bm_inks import MOSS, NEW_TIMBER, OLD_TIMBER, ROPE, STONE, in_light
from bm_kit_atlas import stacked
from bm_kit_deck_crib import crib
from bm_kit_deck_planks import walk
from bm_kit_deck_stages import BEARER, stages
from bm_kit_deck_stones import behind, feet_green
from bm_kit_grounds import Ground
from bm_kit_grounds_rims import rims
from bm_kit_matter import calmed, paint
from bm_kit_timber import GREY, frame_of

# the wood of the stage, the raft and the decks: a ramp of this runs straight into a boardwalk of theirs
HONEY, OLD = in_light(NEW_TIMBER, 'moat'), OLD_TIMBER
STONES, GREEN, HEMP = STONE['field'], MOSS['field'], ROPE
SHADE = tuple(int(part) for part in HONEY[0])
SKIP = 112

RIMS = dict(
    top=dict(rows=(5.3, 4.6), rough=0.8, seed=6, grain=(9, 5)), top_ramp=HONEY, stone=HONEY,
    stones=((0, 32, 0),), tones=dict(l=(4.9, 4.4, 3.6, 3.5), r=(1.1, 1.9, 2.1, 2.6)),
    thick=7, cap=dict(l=(5, 4.5, 4.2, 4), r=(1.4, 2.6, 3.4, 3.8)), cap_ramp=HONEY, band=BEARER,
)


def picture(ground):
    frame = frame_of(ground.size, 5)
    crib(frame, ground)
    seen = stages(frame, ground)
    walk(frame, ground)

    tones = calmed(np.maximum(frame.tones, 0))
    wood = paint(tones, HONEY)
    grey = frame.wood == GREY
    wood[grey] = paint(tones, OLD)[grey]
    art = stacked(behind(ground, STONES, GREEN), wood, paint(frame.rope, HEMP), paint(feet_green(frame, ground), GREEN))

    return art, seen | (ground.solid & ~np.isnan(frame.tones))


def kit():
    ground = Ground('deck', SKIP)
    art, seen = picture(ground)

    return dict(rims(RIMS), fill=ground.fill(art), fringe=ground.fringe(art, seen))
