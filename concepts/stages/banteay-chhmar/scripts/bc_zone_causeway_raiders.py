"""The raiders' things on the causeway: the timber crane with a plain stone swaying from it, the thatched
lookout, the bridge over the first break (its boards fall, its posts and rope stay) and the sheeted stone.

    ~/flux3-env/bin/python bc_zone_causeway_raiders.py
"""
import numpy as np
from PIL import Image

from bc_art import GAME, painting, save
from bc_dress_morning_tools import ORDERED, blank, finished, ordered, trim
from bc_zone_causeway_stones import without_rows
from bc_zone_causeway_tones import CLOTH, LATERITE, STONE, WOOD, is_leaf, light_of, ramped

STRAW = ('#5a4a34', '#8f7440', '#bf9f5a', '#e2c884')
SWAY = (0, 1, 2, 2, 1, 0, -1, -2, -2, -1)


def is_pale(rgb):
    """Rope, thatch and stone: as light as they are grey or yellow, never red."""
    red, green, blue = (rgb[:, i] for i in range(3))

    return (red < green * 1.28) & (light_of(rgb) > 40)


def is_straw(rgb):
    red, green, blue = (rgb[:, i] for i in range(3))

    return (red < green * 1.34) & (green > blue * 1.25) & (light_of(rgb) > 70)


def timbered(picture):
    return ramped(picture, (STRAW, WOOD), (is_straw,))


def with_stone(picture):
    return ramped(picture, (STONE, WOOD), (is_pale,))


def crane():
    """The frame and its pulley; then the stone on its rope, a pixel more to a side the lower it hangs."""
    whole = painting(ORDERED / 'raider-crane.png', colours=48)
    frame = with_stone(trim(whole.crop((8, 10, 140, 98))))
    values = np.asarray(frame).copy()
    # the rope of the painting goes, as the stone brings its own
    values[27:66, 108:124] = 0
    frame = Image.fromarray(values, 'RGBA')
    load = with_stone(trim(whole.crop((150, 40, 196, 90))))

    return [hung(frame, load, sway) for sway in SWAY]


def hung(frame, load, sway):
    out = blank(frame.width + 12, frame.height)
    left, top = 116 - load.width // 2, 26
    for y in range(load.height):
        line = load.crop((0, y, load.width, y + 1))
        out.alpha_composite(line, (left + round(sway * y / load.height), top + y))
    out.alpha_composite(frame)

    return out


def with_rows(picture, first, last):
    """The rows from `first` to `last` once more, as a post is made longer."""
    more = last - first
    out = blank(picture.width, picture.height + more)
    out.paste(picture.crop((0, 0, picture.width, last)), (0, 0))
    out.paste(picture.crop((0, first, picture.width, picture.height)), (0, last))

    return out


def lookout():
    """The deck lies 40 over its foot, its thatch a man's height over that."""
    whole = timbered(ordered('raider-stages', (0, 0, 580, 724), 88))

    return with_rows(without_rows(whole, 66, 75), 22, 33)


BRIDGE_DECK = (14, 26)
POSTS = (12, 86)


def bridge():
    """What stands of the bridge once its boards are gone: a post and its rope on either bank and the
    trestle under the middle, down to the rubble."""
    whole = timbered(ordered('raider-stages', (1340, 200, 2172, 724), 48))
    values = np.asarray(whole).copy()
    values[BRIDGE_DECK[0]:BRIDGE_DECK[1], POSTS[0]:POSTS[1]] = 0
    legs = trim(Image.fromarray(values, 'RGBA').crop((POSTS[0], BRIDGE_DECK[1], POSTS[1], 48)))
    # the posts stand on the banks, so nothing of them shows under the boards
    values[BRIDGE_DECK[1]:] = 0
    out = blank(whole.width, 72)
    out.alpha_composite(Image.fromarray(values, 'RGBA'))
    trestle = with_rows(without_sides(legs), 10, 20)
    trestle = with_rows(trestle, 14, 30)
    out.alpha_composite(trestle, (POSTS[0], BRIDGE_DECK[1] - 1))

    return out


def without_sides(legs):
    """The middle post with its two braces, not the braces of the banks."""
    values = np.asarray(legs).copy()
    middle = legs.width // 2
    values[:, :middle - 14] = values[:, middle + 15:] = 0
    # the back post's edge would come out as dashes where the rows are repeated
    values[9:, :middle - 3] = 0

    return Image.fromarray(values, 'RGBA')


def boards():
    """The bridge's boards as the game's three frames: whole, shaking and coming down in two halves."""
    whole = timbered(ordered('raider-stages', (1340, 200, 2172, 724), 48))
    deck = whole.crop((16, 15, 82, 26))
    sagged, broken = blank(66, 24), blank(66, 24)
    for x in range(66):
        near = 1 - abs(x - 32.5) / 33
        line = deck.crop((x, 0, x + 1, deck.height))
        sagged.alpha_composite(line, (x, 8 + round(near * 2)))
        if abs(x - 33) > 1:
            broken.alpha_composite(line, (x, 6 + round(near * 7)))
    out = blank(66 * 3, 24)
    out.alpha_composite(deck, (0, 8))
    out.alpha_composite(sagged, (66, 0))
    out.alpha_composite(broken, (132, 0))

    return out


def sheeted():
    whole = ordered('stone-rows', (830, 200, 1290, 724), 54)
    ramps, tests = (CLOTH, LATERITE, STONE), (is_leaf, lambda rgb: rgb[:, 0] > rgb[:, 1] * 1.32)

    return ramped(whole, ramps, tests, {0: (26, 176)})


if __name__ == '__main__':
    for i, frame in enumerate(crane()):
        save(finished(frame), f'dress/cz-crane-{i}.png')
    save(finished(bridge()), 'dress/cz-bridge.png')
    save(finished(sheeted()), 'dress/cz-hide-sheeted.png')
    save(finished(lookout()), 'decks/bcLookout64.png')
    save(finished(boards()), GAME / 'sprites/lake/bc-bridge-boards.png')
