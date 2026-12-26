"""The water of the holy heads: the bend out of a mouth that each pour hangs from (`w-spouts`), and the pour
itself, each head's own bundle of threads (`w-falls-b`): the elephant's middling, the horse's full, the lion's
a weak one till his pool is filled, the ox's thin and muddy. And the lion's spout as the emptied pool comes
back, a thread, swollen, a flood and its end. What they stand in is `np_water_pools`.
"""
from np_art import MISSION, painting, trimmed
from np_layers_temple_kit import canvas
from np_water_falls import ROUND, inked, stream

# the painting's width: the pixels it is painted in, for the bends, and the spout as tall as the drop
BENDS_WIDE, SPOUTS_WIDE = 256, 214
# the bends' boxes in the painting, their right ends where the fall begins; the spouts' own boxes
BENDS = ((262, 826, 356, 896), (442, 826, 536, 896))
THIN_BEND = (468, 480, 582, 558)
# no longer than the drop from the lion's mouth to his full pool: under the water's line it would shine
THIN_TALL = 10
SPOUTS = ((52, 40, 372, 400), (424, 40, 756, 400), (796, 40, 1128, 400), (1169, 40, 1508, 400))

# spring water before red brick, from the crests to the gaps: cream only where it bends over a lip, and no gap
# so dark that the threads fall apart into patches; and the ox's, which the raiders have muddied
LIPS = ((222, 228, 200), (198, 212, 184), (170, 190, 166), (132, 162, 144), (110, 146, 130), (92, 128, 116))
THREADS = ((188, 206, 180), (178, 198, 172), (160, 182, 160), (134, 164, 146), (114, 148, 132), (98, 134, 120))
MUDDY = ((186, 184, 150), (174, 172, 138), (156, 158, 126), (134, 140, 112), (118, 126, 102), (104, 114, 94))
# each pour: how wide, its bundles of the painting `(name, left column, how far ahead)`, and its tones
POURS = {
    'elephant': (9, (('thin-b', 0, 0),), THREADS), 'horse': (12, (('thin-b', 0, 24), ('single-a', 8, 50)), THREADS),
    'lion': (4, (('single-a', 0, 0),), THREADS), 'ox': (6, (('thin-a', 0, 12),), MUDDY),
}


def pours():
    """Each hangs straight down from its bend and never ends."""
    return {f'dress/pool-pour-{head}': inked(stream((wide, ROUND), bundles), tones)
            for head, (wide, bundles, tones) in POURS.items()}


def cut(wide, box):
    whole = painting(MISSION / 'chatgpt/rework/w-spouts.png', width=wide, colours=20)
    scale = wide / 1536

    return whole.crop([round(edge * scale) for edge in box])


def alike(pictures):
    """On canvases of one size, so that a mouth stays where it is from one to the next."""
    size = max(one.width for one in pictures), max(one.height for one in pictures)
    out = []
    for one in pictures:
        sheet = canvas(*size)
        sheet.alpha_composite(one)
        out.append(inked(sheet, LIPS))

    return out


def layers():
    bends = alike([cut(BENDS_WIDE, box) for box in BENDS])
    spouts = alike([trimmed(cut(SPOUTS_WIDE, box)) for box in SPOUTS])
    thin = trimmed(cut(BENDS_WIDE, THIN_BEND))
    thin = thin.crop((0, 0, thin.width, THIN_TALL))
    named = {f'dress/pool-bend-{i}': one for i, one in enumerate(bends)}
    named |= {f'dress/pool-spout-{i}': one for i, one in enumerate(spouts)}
    named |= {'dress/pool-bend-thin': inked(thin, LIPS), 'dress/pool-bend-muddy': inked(thin, (LIPS[1], *MUDDY[1:]))}

    return {**pours(), **named}
