"""Light on worn stones, from a map of labels. A face is flat: what tells it is a thin broken light
along its upper edge, a shorter one down its left, the joint under it, and one of a few kinds of wear;
never a slope of light from corner to corner, which makes glazed bricks of a wall."""
import numpy as np

from bm_kit_matter import noise
from bm_kit_pass_bond import OPEN
from bm_kit_pass_kinds import eaten, pocked, scaled, two_toned

AIR = -2
KINDS = ('flat', 'eaten', 'scaled', 'pocked', 'proud', 'sunk')


def beside(labels, down, across, wrap=True):
    """The label one pixel off; past the picture's own edge is air."""
    out = np.roll(labels, (-down, -across), (0, 1))
    if not wrap:
        if down:
            out[-1 if down > 0 else 0] = AIR

        if across:
            out[:, -1 if across > 0 else 0] = AIR

    return out


def fields(size, seed):
    """The wear of the whole wall: broad patches, small ones, and a grain along the bed."""
    width, height = max(size[0], 32), max(size[1], 32)
    cut = np.s_[:size[1], :size[0]]

    return dict(
        broad=noise((width, height), (13, 8), seed)[cut], small=noise((width, height), (5, 3), seed + 1)[cut],
        bed=noise((width, height), (9, 2), seed + 2)[cut], damp=noise((width, height), (90, 60), seed + 3)[cut],
    )


def patches(field):
    """Two or three flat tones with clean edges, as a painter lays them, and never a grain."""
    level = field['broad'] + field['small'] * 0.45

    return np.select([level > 0.62, level < -0.72], [0.8, -0.8], 0.0)


class Stone:
    """One block: where it lies in the map, and how far each of its pixels is from its four sides."""

    def __init__(self, rows, columns, shape):
        height, width = shape
        self.at = rows, columns
        self.y = np.where(rows - rows.min() > height / 2, rows - height, rows)
        self.x = np.where(columns - columns.min() > width / 2, columns - width, columns)
        self.y, self.x = self.y - self.y.min(), self.x - self.x.min()
        self.tall, self.wide = int(self.y.max()) + 1, int(self.x.max()) + 1

    def across(self):
        return self.x / max(1, self.wide - 1) * 2 - 1, self.y / max(1, self.tall - 1) * 2 - 1


WORN = dict(eaten=eaten, scaled=scaled, pocked=pocked)
STAND = dict(proud=0.55, sunk=-0.95)


def edges(labels, field, wrap):
    """What each stone's rim takes of the light, as parts of the whole: the upper edge, the left one,
    the bed over the joint, and the joint itself under it and on its right. Where a gap is that joint
    already, a stone whose joints are `fine` keeps its last row and column."""
    up, left = beside(labels, -1, 0, wrap) != labels, beside(labels, 0, -1, wrap) != labels
    down, right = beside(labels, 1, 0, wrap) != labels, beside(labels, 0, 1, wrap) != labels
    near_down = np.roll(down, -1, 0) & ~down
    near_right = np.roll(right, -1, 1) & ~right
    whole = field['bed'] + field['small'] * 0.5 > -0.42

    corner = (up & left) | (up & near_right) | (left & near_down)

    under, past = beside(labels, 1, 0, wrap), beside(labels, 0, 1, wrap)
    met = (down & (under != OPEN)) | (right & (past != OPEN))

    return dict(up=up, left=left, joint=down | right, met=met, low=near_down | near_right, whole=whole, corner=corner)


def tones_of(labels, spec, seed, wrap=True, others=None):
    """The wall's tones, each stone painted by the wall's `spec` or by its own in `others`."""
    height, width = labels.shape
    plain = spec
    random = np.random.default_rng(seed)
    field = fields((width, height), seed)
    rim = edges(labels, field, wrap)
    out = np.full(labels.shape, float(spec['joint']))
    out[labels == AIR] = np.nan

    flat = patches(field)
    for name in np.unique(labels[labels >= 0]):
        stone = Stone(*np.nonzero(labels == name), labels.shape)
        spec = (others or {}).get(name, plain)
        kind = random.choice(KINDS, p=spec['kinds'])
        own = float(np.clip(random.normal(0, spec['own']), -1.1, 1.1)) + field['damp'][stone.at].mean() * spec['damp']
        face = spec['base'] + own + STAND.get(kind, 0) + flat[stone.at] * spec['patch']
        if kind in WORN and stone.wide > 9 and stone.tall > 8:
            face = face + WORN[kind](stone, field['small'][stone.at] + field['broad'][stone.at] * 0.5, random)

        if stone.wide > 17 and stone.tall > 7:
            face = face + two_toned(stone, field['small'][stone.at] + field['broad'][stone.at], random)

        out[stone.at] = edged(face, {key: value[stone.at] for key, value in rim.items()}, kind, stone, spec, random)

    return out


def edged(face, rim, kind, stone, spec, random):
    """A face with its rims. One that stands back lies in the shade of the stone over it."""
    face = np.maximum(face, spec.get('least', -np.inf))
    light = spec['light'] * random.uniform(0.55, 1.1) * (0.2 if kind == 'sunk' else 1)
    upper = np.where(rim['whole'], light, light * 0.15)
    side = np.where(rim['whole'] & (stone.y < stone.tall * random.uniform(0.4, 0.95)), light * 0.55, 0.0)
    if kind == 'sunk':
        face = np.where(stone.y < 2, face - 1.1, face)

    out = np.where(rim['low'], face - spec['low'], face)
    out = np.where(rim['left'], out + side, out)
    out = np.where(rim['up'], face + upper, out)
    out = np.where(rim['corner'], face - 0.2, out)

    tight = spec['joint'] + (1.1 if random.random() < spec['tight'] else 0.0)

    if spec.get('fine'):
        out = np.where(rim['joint'] & ~rim['met'], face - spec['low'], out)

    return np.where(rim['met'] if spec.get('fine') else rim['joint'], tight, out)
