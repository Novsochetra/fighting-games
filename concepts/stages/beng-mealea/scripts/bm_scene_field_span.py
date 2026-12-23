"""The run of two old spans over the sunken court, at the end of its life: a board snapped and hanging through the
gap it left, the beams bowed under their load, one of them splinted with rope. As the run it is made after
(bm_props_spans.py) it has eight frames a place; only the first of each, whole, is another."""
import numpy as np

from bm_props_bits import beam, splintered
from bm_props_breaks_camp import in_a_row
from bm_props_matter import blank, cropped, painted, put
from bm_props_parts import knot, roped
from bm_props_shapes import crack
from bm_props_spans import creeper, place_frames, ragged, shaking, split_along, whole
from bm_props_spans_down import GREY, WIDE, falling, lichen, lying
from bm_props_sun import in_the_light_of
from bm_props_wood import board
from bm_scene_field_hangs import rope_end

HEIGHT, TOP, PLACES = 84, 30, 2


def plank(out, left, right, up, seed):
    face = board(right - left, 7, seed, base=0.7, streak=0.3)
    face[1, 1:-1] = np.where((np.arange(right - left - 2) + seed) % 9 == 4, 0.64, 0.97)
    put(out, ragged(face, seed), GREY, left, TOP - up)
    split_along(out, left + 4, TOP + 3 - up, max(3, right - left - 11))
    out.light[TOP + 2 - up, right - 4] = 0.2

    return out


def bowed(out, low, seed):
    """The beam under the boards in two lengths, sunk where they meet and long since cracked there."""
    beam(out, (0, TOP + 8), (low, TOP + 11), 6.8, GREY, seed, base=0.56, streak=0.2)
    beam(out, (WIDE - 1, TOP + 8), (low - 1, TOP + 11), 6.8, GREY, seed + 1, base=0.52, streak=0.2)

    return crack(out.light, (low, TOP + 8), 6, seed)


def snapped_board():
    """The first place: a board broke here, and its near half hangs by a nail."""
    out = blank(WIDE, HEIGHT)
    bowed(out, 40, 3)
    plank(out, 0, 19, 0, 12)
    plank(out, 15, 31, 1, 31)
    plank(out, 43, WIDE, 0, 24)
    splintered(out, (31, TOP + 3), (1, -0.2), 5, 5)
    splintered(out, (42, TOP + 3), (-1, 0.3), 8, 4)
    beam(out, (43, TOP + 5), (34, TOP + 25), 5.4, GREY, 9, base=0.68, streak=0.3)
    splintered(out, (34, TOP + 25), (-0.4, 1), 4, 4)
    for x in (4, 60):
        knot(out, x, TOP + 5)

    creeper(out, 13, TOP + 13, 14, 6)
    rope_end(out, 53, TOP + 13, 24)

    return lichen(out, 13, 3)


def splinted():
    """The second: the raiders have tied what cracked, and would not trust it themselves."""
    out = blank(WIDE, HEIGHT)
    bowed(out, 42, 7)
    plank(out, 0, 17, 1, 41)
    plank(out, 25, 49, 0, 17)
    plank(out, 45, WIDE, 1, 29)
    splintered(out, (17, TOP + 2), (1, 0.4), 3, 3)
    beam(out, (30, TOP + 13), (57, TOP + 13), 4, 'new_timber', 5, base=0.56)
    for x in (33, 41, 51):
        roped(out, x, TOP + 6, TOP + 17, thick=3)

    creeper(out, 5, TOP + 13, 10, 8)
    creeper(out, 61, TOP + 13, 12, 5)

    return lichen(out, 19, 3)


def run():
    frames = [frame for place in range(PLACES) for frame in place_frames(place, PLACES)]
    frames[0], frames[8] = snapped_board(), splinted()

    return painted(in_the_light_of(in_a_row([*frames, lying(HEIGHT, TOP)]), 'field'), 'field')


def propped(out, top):
    """The struts of the one that lies alone: the left one stands on the bracket of the boardwalk's last post (`bracket`),
    the right one in the notch of a stone of the pier its end is borne on (bm_scene_field_pier.py)."""
    beam(out, (19, top + 12), (4, top + 26), 4.6, GREY, 7, base=0.44)
    beam(out, (35, top + 12), (47, top + 25), 4.6, GREY, 9, base=0.5)

    return out


def alone():
    """As every zone's (bm_props_spans.py), but for how it is held up."""
    frames = [whole(87, 8, False, 3), shaking(87, 8, False, 3)]

    return painted(in_the_light_of(in_a_row([*(propped(frame, 8) for frame in frames), falling(87, 8, 0.45), lying(87, 8)]), 'field'), 'field')


# the baulk, how it goes through the boardwalk's last post: how long it is and how much of it is before the post, so in
# the deck's own picture (bm_scene_field_decks.py); the rest is `bracket`
BAULK, BEFORE = 27, 19


def baulk():
    """What the left strut stands on: a baulk tied across a post, as brown as that in the shade of the boards."""
    out = blank(BAULK, 11)
    put(out, board(BAULK, 6, 5, base=0.36, streak=0.1), 'new_timber', 0, 3)
    out.light[4:8, -4:-1] = ((0.62, 0.54, 0.46), (0.54, 0.4, 0.4), (0.48, 0.38, 0.32), (0.4, 0.32, 0.26))

    return out


def bracket():
    """The end of it that stands out past the boardwalk, under the old strut."""
    return painted(in_the_light_of(cropped(baulk(), (BEFORE, 0, BAULK, 11)), 'field'), 'field')


BRACKET = {'field-bracket': bracket}
SPAN = {'bm-planks-field-run': run, 'bm-planks-field': alone}
