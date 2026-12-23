"""A heap of fallen blocks laid for its road, for the kits rubble and heap: long slabs that came to rest level
make the walk lines, whole blocks hang down through the undersides at their own depths, and the great ones lie
anyhow behind them, over broken ones and gravel."""
from dataclasses import dataclass

import numpy as np

from bm_kit_rubble_blocks import field_of, window
from bm_kit_rubble_great import laid_over
from bm_kit_rubble_throw import covered, packed, strewn
from bm_pieces import labelled


@dataclass(frozen=True)
class Heap:
    """`field` is the blocks of bm_kit_rubble_blocks.py; the names of the great ones by what they are."""
    field: dict
    names: dict

    def mask(self, *kinds):
        return np.isin(self.field['stone'], [one for kind in kinds for one in self.names[kind]])

    def slivers(self, least=46):
        """What is left to see of a great block beside or between others that lie on it, where that is too little to
        be read as a stone."""
        stone, blocks = self.field['stone'], self.field['blocks']
        out = np.zeros(stone.shape, bool)
        for one in range(self.field['first'], len(blocks)):
            _, _, into = window(blocks[one], stone.shape[::-1], 2)
            labels, count = labelled(stone[into] == one)
            small = [label for label in range(1, count + 1) if (labels == label).sum() < least]
            out[into] |= np.isin(labels, small) & (labels > 0)

        return out


def slabs(ground, spec, random):
    """The blocks a walk line runs over, their upper sides on it: uneven in length, a jammed gap here and
    there, and each a hair out of level."""
    out = []
    for edge in ground.tops:
        x = edge.left - (6 if edge.ends[0] == 'wall' else 0)
        end = edge.right + (6 if edge.ends[1] == 'wall' else 0)
        while x < end:
            wide = min(float(random.integers(*spec['wide'])), end - x + 3)
            tall = float(random.integers(*spec['tall']))
            if wide > 7:
                lean = random.choice((-1, 1)) * random.uniform(0, spec['lean']) * (wide > 15)
                out.append((x + wide / 2, edge.y + tall / 2 + 0.2, wide / 2, tall / 2, lean))

            x += wide + (random.integers(*spec['gap']) if random.random() < spec['open'] else 0)

    return out


def hanging(ground, spec, random):
    """The blocks that come down through an underside, the ones at its ends wedged against the walls beside."""
    out = []
    for edge in ground.undersides:
        room = min(edge.room - 6, spec['deep'][1])
        x = edge.left + (random.uniform(-4, 2) if edge.ends[0] == 'wall' else 5)
        end = edge.right - (0 if edge.ends[1] == 'wall' else 5)
        while x < end:
            wide, tall = random.uniform(*spec['wide']), random.uniform(*spec['tall'])
            foot = edge.y + random.uniform(min(spec['deep'][0], room - 1), room)
            lean = random.choice(spec['leans']) * random.choice((-1, 1))
            out.append((x + wide / 2, foot - tall / 2, wide / 2, tall / 2, lean))
            x += wide * random.uniform(0.8, 1.25)

    return out


def laid_heap(ground, spec, seed):
    """`spec`: `slabs`, `hung`, `great` and `behind` (sorts of `strewn`), `small` (of `packed`), and `placed`,
    blocks set by hand."""
    size, random = ground.size, np.random.default_rng(seed)
    walk = slabs(ground, spec['slabs'], random)
    hung = hanging(ground, spec['hung'], random)
    set_by_hand = list(spec.get('placed', ()))
    front = [*set_by_hand, *walk, *hung]
    great = strewn(size, spec['great'], seed + 1, 0.05, front)
    behind = strewn(size, spec['behind'], seed + 2, 0.22, [*front, *great])
    small = packed(size, spec['small'], seed + 3, covered(size, [*behind, *great, *front]))

    kinds = dict(behind=behind, great=great, placed=set_by_hand, hung=hung, walk=walk)
    field = laid_over(field_of(size, small, seed + 4), [block for kind in kinds.values() for block in kind], seed + 5)
    names, first = {}, len(small)
    for kind, blocks in kinds.items():
        names[kind] = range(first, first + len(blocks))
        first += len(blocks)

    return Heap(field, names)


def subdued(tones, bright=4.6, dark=2.1):
    """A lit edge on a face that is itself in deep shade is a scratch, not light: it goes down to a dull one."""
    faces = np.where(tones < bright, tones, np.nan)
    round_it = np.stack([np.roll(faces, (down, across), (0, 1)) for down in range(-2, 3) for across in range(-2, 3)])
    count = np.maximum((~np.isnan(round_it)).sum(0), 1)
    mean = np.nansum(round_it, axis=0) / count

    return np.where((tones >= bright) & (mean < dark), 2.7, tones)


def shown(ground, heap):
    """The picture's own pixels: the ground, and the blocks that hang out of it, each whole as far down as its
    underside lets it."""
    out = ground.solid.copy()
    hung = heap.mask('hung')
    for edge in ground.undersides:
        columns = np.arange(edge.left, edge.right) % ground.width
        # the rim of an underside is the fringe's to paint: it is open but for the blocks
        out[edge.y - 4:edge.y, columns] = True
        rows = slice(edge.y, edge.y + edge.room - 6)
        out[rows, columns] = hung[rows, columns]

    return out


def near_spots(heap, spots):
    """The blocks whose middles lie near one of `spots` (column, row, how far), as they fell together."""
    middles = np.array([block[:2] for block in heap.field['blocks']])
    mine = np.zeros(len(middles), bool)
    for x, y, far in spots:
        mine |= np.hypot(middles[:, 0] - x, (middles[:, 1] - y) * 1.3) < far

    return np.isin(heap.field['stone'], np.flatnonzero(mine))
