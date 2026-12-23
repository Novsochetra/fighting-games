"""How much of a zone's light a stone gives back. Every top drawn as bright as its ink goes would be snow
in a room of blue shade: the faces keep under the zone's ceiling, a top edge goes one step over it, and
only the left end of that edge glints."""
import numpy as np

from bm_kit_matter import noise
from bm_props_matter import Drawing

STONES = ('stone', 'odd_stone')
OPEN = ((0, 0.6, 0.8, 0.93, 1), (0, 0.6, 0.74, 0.8, 0.86))
# light as drawn, and as it is in the zone; under a roof the lit face itself is a step darker
CEILING = {
    'moat': OPEN, 'roof': OPEN,
    # nothing under the leaves is white, so the lit faces may be as gold as they were drawn
    'field': ((0, 0.8, 1), (0, 0.8, 0.88)),
    'pass': ((0, 0.45, 0.6, 0.74, 0.9, 1), (0, 0.42, 0.52, 0.6, 0.7, 0.76)),
    'heap': ((0, 0.6, 0.8, 1), (0, 0.56, 0.68, 0.78)),
}
MOSS_CEILING = ((0, 0.6, 0.8, 1), (0, 0.58, 0.7, 0.82))
# a top edge, its glint, and the light a pixel was drawn in to be part of one
CREST, GLINT, BRIGHT = 0.86, 1.0, 0.8


def runs_of(row):
    """(start, end) of every run of True in a row."""
    edges = np.flatnonzero(np.diff(np.pad(row.astype(int), 1)))

    return zip(edges[::2], edges[1::2])


def crests(light, stone):
    """The lit pixels under an edge of a block: what is over them is air or a joint."""
    over = np.vstack([np.full((1, light.shape[1]), np.nan), light[:-1]])

    return stone & (light >= BRIGHT) & (np.isnan(over) | (over < 0.2))


def crested(light, stone, drawn_light, seed=5):
    """The crests a step over the ceiling, worn away in places, each with a broken glint at its left end."""
    worn = noise((max(light.shape[1], 16), max(light.shape[0], 16)), (4, 2), seed)
    for y, row in enumerate(crests(drawn_light, stone)):
        for start, end in runs_of(row):
            if end - start < 4:
                continue

            along = np.arange(start, end)
            light[y, along[worn[y, start:end] > -0.45]] = CREST
            glint = along[:max(1, (end - start) // 4)]
            light[y, glint[glint % 5 != 3]] = GLINT

    return light


def in_the_light_of(drawing, zone):
    """The drawing as bright as its zone lets stone and moss be."""
    light = drawing.light.copy()
    stone, moss = np.isin(drawing.ink, STONES), drawing.ink == 'moss'
    light[stone] = np.interp(drawing.light[stone], *CEILING[zone])
    y, x = np.nonzero(moss & ((np.indices(light.shape) * np.array([3, 5])[:, None, None]).sum(0) % 7 > 1))
    light[y, x] = np.interp(drawing.light[y, x], *MOSS_CEILING)

    ink = drawing.ink.copy()
    # the dark end of wax and petals is a pale grey: as a line round them it is a halo
    ink[(ink == 'lotus') & (light < 0.12)] = 'bark'

    return Drawing(crested(light, stone, drawing.light), ink)
