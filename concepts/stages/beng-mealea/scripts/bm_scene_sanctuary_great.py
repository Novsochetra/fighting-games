"""The greatest of the blocks that came down with the court, each drawn by itself: a bed that looks up and is lit, a worn
face, an end turned into the night, corners and edges knocked off, and one thing on it that no other has. All of it lies
along the block's own bed, whatever its angle."""
import numpy as np
from PIL import Image

from bm_art import outlined, without_specks
from bm_inks import MOSS, OUTLINE, STONE
from bm_kit_heap_light import patchy
from bm_kit_matter import paint
from bm_scene_sanctuary_inks import BLUES

# how light its parts are, on the ramp of eight
EDGE, BED, FACE, FOOT, END = 6, 4.9, 3.1, 1.8, 2.2


def on_block(size, stone):
    """Where every pixel lies on it: how far along its bed, how far under that, and whether it is on it at all."""
    x, y, wide, tall, angle = stone
    turn = np.radians(angle)
    rows, columns = np.mgrid[:size[1], :size[0]] + 0.5
    along = (columns - x) * np.cos(turn) + (rows - y) * np.sin(turn) + wide / 2
    under = -(columns - x) * np.sin(turn) + (rows - y) * np.cos(turn) + tall / 2

    return along, under, (along >= 0) & (along < wide) & (under >= 0) & (under < tall)


def chipped(solid, along, under, stone, gone):
    """`gone`: (its middle along the edge, how wide, how deep, from the foot up or the bed down). What is left of each is a
    facet that looks another way."""
    tall, facet = stone[3], np.zeros(solid.shape, bool)
    for middle, wide, deep, at_foot in gone:
        reach = np.clip(1 - np.abs(along - middle) / (wide / 2), 0, 1) * deep
        into = tall - under if at_foot else under
        facet |= solid & (into < reach + 1.8) & (into >= reach) & (reach > 0)
        solid = solid & (into >= reach)

    return solid, facet


def cracked(tones, solid, along, under, points):
    """From joint to joint of `points` (along, under), dark, its far lip lit."""
    for (start, start_row), (end, end_row) in zip(points, points[1:]):
        on = (under >= min(start_row, end_row)) & (under < max(start_row, end_row))
        at = start + (end - start) * (under - start_row) / (end_row - start_row)
        tones[solid & on & (np.abs(along - at) < 0.62)] = 0.7
        tones[solid & on & (along - at >= 0.62) & (along - at < 1.6)] += 0.9


def great(size, corner, stone, seed, chips=(), crack=(), groove=None, wedges=(), lichen=()):
    """One block of the screen on a picture whose upper left corner is `corner` there. `groove`: how far under its bed a
    course line runs, and from where to where; `wedges`: where along its bed the marks lie it was split with; `lichen`: (along, under, half as wide)."""
    stone = (stone[0] - corner[0], stone[1] - corner[1], *stone[2:])
    _, _, wide, tall, _ = stone
    along, under, solid = on_block(size, stone)
    solid, facet = chipped(solid, along, under, stone, chips)

    worn = patchy(size, (8, 5), seed) + patchy(size, (3, 2), seed + 1) * 0.45
    tones = np.interp(under, (0, 1.2, 1.3, 3.6, 3.7, tall * 0.55, tall * 0.6, tall), (EDGE, EDGE, BED, BED, FACE + 0.2, FACE, FACE - 0.9, FOOT))
    tones += np.where(worn > 0.55, 0.8, 0) - np.where(worn < -0.6, 0.8, 0)
    # the lit edge is broken where the stone was knocked, and its bed is dull there
    tones[(under < 4) & (patchy(size, (5, 9), seed + 2) < -0.2)] -= 1.1

    end = along > wide - 6 + patchy(size, (9, 3), seed + 3) * 2
    tones[end] = END + (under[end] < 3) * 1.6 - (under[end] > tall - 4) * 0.7
    if groove:
        depth, first, last = groove
        run = (along >= first) & (along < last) & (worn > -0.75)
        tones[run & (np.abs(under - depth) < 0.6)] -= 1.5
        tones[run & (under - depth >= 0.6) & (under - depth < 1.6)] += 0.7

    for at in wedges:
        tones[(np.abs(along - at) < 0.6) & (under > 1) & (under < 5.4)] = 0.9
        tones[(along - at >= 0.6) & (along - at < 1.6) & (under > 1) & (under < 5)] += 0.9

    cracked(tones, solid, along, under, crack)
    tones[facet] = np.where(under[facet] < tall / 2, 3.9, 1.3)
    out = paint(np.where(solid, np.clip(tones, 1, 6), np.nan), STONE['heap'])
    blue = solid & (end | (tones < 1.9))
    out[blue] = paint(np.clip(tones, 1, 6), BLUES)[blue]
    grown(out, solid, along, under, lichen, seed)

    return outlined(without_specks(Image.fromarray(out), 5), OUTLINE['heap'])


def grown(out, solid, along, under, patches, seed):
    """Lichen lies flat on the face, ragged, in two tones, and has no line round it."""
    rough = patchy(out.shape[1::-1], (3, 2.4), seed + 4)
    for middle, down, half in patches:
        far = np.hypot((along - middle) / half, (under - down) / (half * 0.62)) + rough * 0.75
        for ends, tone in ((1, 2), (0.6, 4)):
            out[solid & (far < ends), :3] = MOSS['heap'][tone]
