"""Stands Krut's parts and wings up in a pose: joints from his trunk outward, two-bone legs that find
the ground, and one dark line round each limb. Angles are degrees clockwise from where the part was
painted; places are pixels from the middle of his hips."""

import numpy as np
from PIL import Image, ImageDraw

from pk_krut_hands import joined
from pk_krut_parts import cut_parts
from pk_krut_pixels import closed, outlined, paste, shaded, turned, whole
from pk_krut_wing import draw_tail, draw_wing

SIZE = (440, 440)
HIPS = (220, 260)
PARTS = cut_parts()
ROOT = np.array(PARTS['kilt']['home'])
NEAR_WING, FAR_WING = np.array((-24, -41)), np.array((14, -42))
TAIL = np.array((-18, 14))
THIGH, SHANK = 34.0, 16.0
KNEE_DOWN = np.array((-12, 32))
FAR_HIP = np.array((13, 16))
# the ways thigh and shank point and how far the foot droops, when a leg hangs at rest
NEAR_HANG, FAR_HANG = (110, 104, 56), (52, 114, 52)


# points worth knowing in the game: name of the part, which mark, where on the part in its own pixels
MARKS = {
    'head': {'eye': (22, 28), 'beak': (37, 33)},
    'fist': {'near_hand': (5, 7)}, 'open_hand': {'near_hand': (9, 9)}, 'palm': {'near_hand': (6, 2)},
    'far_fist': {'far_hand': (9, 7)}, 'far_open': {'far_hand': (9, 9)}, 'far_palm': {'far_hand': (9, 2)},
    'trunk': {'chest': (27, 24)},
}


# the jaw and nape on the head, and the collar's two ends and middle on the trunk
NECK_TOP = [(8, 36), (14, 28), (27, 38)]
NECK_FOOT = [(45, 11), (32, 15), (20, 11), (8, 4)]
PLUMAGE = np.concatenate([PARTS['head']['grid'][37:47, 11:25], PARTS['head']['grid'][37:47, 24:10:-1]], 1)


def short_head():
    """The head without the foot of its neck, for a neck that bends."""
    grid = PARTS['head']['grid'].copy()
    rows, cols = np.indices(grid.shape)
    grid[(rows > 40) | (rows > 37) & (cols > 28)] = 0
    return grid


SHORT_HEAD = short_head()


def spun(vector, degrees):
    angle = np.radians(degrees)
    x, y = vector
    return np.array([x * np.cos(angle) - y * np.sin(angle), x * np.sin(angle) + y * np.cos(angle)])


def home(name):
    return np.array(PARTS[name]['home']) - ROOT


class Stage:
    """One frame being put together; a layer is drawn, outlined, then laid on what is there."""

    def __init__(self, shift=(0, 0)):
        self.canvas = np.zeros((SIZE[1], SIZE[0]), int)
        self.shift = np.array(shift)
        self.marks = {}
        self.chest = np.zeros_like(self.canvas, bool)

    def place(self, at):
        return np.round(np.array(HIPS) + self.shift + at).astype(int)

    def part(self, layer, name, at, degrees, shade=0, grid=None):
        source = PARTS[name]
        art = source['grid'] if grid is None else grid
        art = shaded(art, shade) if shade else art
        piece, pivot = turned(art, source['pivot'], degrees)
        left, top = self.place(at) - pivot
        paste(layer, piece, left, top)
        for mark, spot in MARKS.get(name, {}).items():
            place = self.shift + at + spun(np.array(spot) - source['pivot'], degrees)
            self.marks[mark] = tuple(int(round(value)) for value in place)

    def layer(self):
        return np.zeros_like(self.canvas)

    def lay(self, layer, joint=None):
        drawn = outlined(whole(layer))
        if joint is not None:
            drawn = joined(drawn, self.canvas, self.chest, self.place(joint))
        paste(self.canvas, drawn, 0, 0)

    def drawn(self, picture, at):
        """Lays a wing or a tail with its own root on a place."""
        grid, origin = picture
        layer = self.layer()
        left, top = self.place(at) - np.array(origin)
        paste(layer, grid, left, top)
        self.lay(layer)


def waist(pose):
    """The trunk's joint: it turns with the hips and lifts with his breath."""
    return spun(home('trunk'), pose.get('hips', 0)) + (0, -pose.get('breath', 0))


def trunk_place(pose, name):
    """Where a joint of the trunk is once the trunk leans."""
    place = home(name) if isinstance(name, str) else np.array(name)
    return waist(pose) + spun(place - home('trunk'), pose.get('lean', 0))


def wing(stage, pose, which):
    spec = pose.get(which)
    if not spec:
        return
    dusk = which == 'far_wing'
    root = trunk_place(pose, FAR_WING if dusk else NEAR_WING)
    grid, origin = draw_wing(spec, dusk)
    if spec.get('flip', dusk):
        grid, origin = grid[:, ::-1], (grid.shape[1] - 1 - origin[0], origin[1])
    stage.drawn((grid, origin), root + spec.get('move', (0, 0)))


def arm(stage, pose, side, names):
    upper, fore, hand = names
    lean = pose.get('lean', 0)
    a, b, c = pose.get(side, (0, 0, 0))[:3]
    hand = pose.get(side + '_hand', hand)
    shade = pose.get(side + '_shade', 0)
    layer = stage.layer()
    elbow_step, wrist_step = home(fore) - home(upper), home(names[2]) - home(fore)
    shoulder = trunk_place(pose, upper) + pose.get(side + '_move', (0, 0))
    elbow = shoulder + spun(elbow_step, lean + a)
    wrist = elbow + spun(wrist_step, lean + a + b)
    stage.part(layer, hand, wrist, lean + a + b + c, shade)
    stage.part(layer, fore, elbow, lean + a + b, shade)
    stage.part(layer, upper, shoulder, lean + a, shade)
    stage.lay(layer, joint=shoulder if side == 'near_arm' else None)


def reach_leg(hip, ankle):
    """The turns of thigh and shank that put the ankle there, the knee bent forward."""
    way = np.array(ankle) - hip
    span = min(np.hypot(*way), THIGH + SHANK - 0.5)
    span = max(span, abs(THIGH - SHANK) + 1)
    facing = np.degrees(np.arctan2(way[1], way[0]))
    bend = (THIGH ** 2 + span ** 2 - SHANK ** 2) / (2 * THIGH * span)
    thigh_way = facing - np.degrees(np.arccos(np.clip(bend, -1, 1)))
    knee = hip + spun((THIGH, 0), thigh_way)
    end = hip + way / np.hypot(*way) * span
    shank_way = np.degrees(np.arctan2(*(end - knee)[::-1]))
    return thigh_way, knee, shank_way, end


THIGH_WAY = np.degrees(np.arctan2(KNEE_DOWN[1], KNEE_DOWN[0]))


def set_leg(hip, spec):
    """A leg given by the ways its thigh and shank point (90 is down), not by where it stands."""
    thigh_way, shank_way = spec['ways']
    knee = hip + spun((THIGH, 0), thigh_way)
    return thigh_way, knee, shank_way, knee + spun((SHANK, 0), shank_way)


def leg(stage, hip, spec, shade):
    """A leg that stands: `foot` its ankle from the hips, `tilt` its foot, `sole` which foot."""
    bones = set_leg(hip, spec) if 'ways' in spec else reach_leg(hip, spec['foot'])
    thigh_way, knee, shank_way, ankle = bones
    layer = stage.layer()
    sole = spec.get('sole', 'far_foot')
    stage.part(layer, sole, ankle, spec.get('tilt', 0), shade - (sole == 'far_foot'))
    stage.part(layer, 'shank', knee, shank_way - 94, shade)
    stage.part(layer, 'thigh', hip, thigh_way - THIGH_WAY, shade)
    stage.lay(layer)


def hung_leg(stage, hip, turns, rest, shade):
    """A leg that hangs in the air as it hangs at `rest`, but for the turns of its thigh and of the
    talons under it: the standing leg's own shank and foot, so he has one pair of feet everywhere."""
    thigh_way, shank_way, tilt = rest
    a, b = turns
    leg(stage, hip, {'ways': (thigh_way + a, shank_way + a + b), 'tilt': tilt + a + b}, shade)


def legs(stage, pose):
    hips = pose.get('hips', 0)
    if 'hang' in pose:
        near, far = pose['hang']
        hung_leg(stage, spun(FAR_HIP, hips), far, FAR_HANG, 1)
        hung_leg(stage, spun(home('thigh'), hips), near, NEAR_HANG, 0)
        return
    leg(stage, spun(FAR_HIP, hips), pose['far_leg'], 1)
    leg(stage, spun(home('thigh'), hips), pose['near_leg'], 0)


def neck(stage, layer, pose, head_at):
    """The feathers between his jaw and the collar, which a head held up on a leaning trunk would leave
    bare: the painted neck's own pattern laid over the gap, under both."""
    corners = [head_at + spun(np.array(spot) - PARTS['head']['pivot'], pose.get('head', 0))
               for spot in NECK_TOP]
    corners += [trunk_place(pose, 'trunk') + spun(np.array(spot) - PARTS['trunk']['pivot'], pose.get('lean', 0))
                for spot in NECK_FOOT]
    corners = [tuple(np.array(HIPS) + stage.shift + corner) for corner in corners]
    mask = Image.new('1', SIZE)
    ImageDraw.Draw(mask).polygon(corners, fill=1)
    inside = np.array(mask)
    rows, cols = np.nonzero(inside)
    layer[rows, cols] = PLUMAGE[rows % PLUMAGE.shape[0], cols % PLUMAGE.shape[1]]
    throat = inside & ~np.roll(inside, -4, axis=1)
    layer[throat] = shaded(layer, 2)[throat]


def body(stage, pose):
    lean, kilt, tilt = pose.get('lean', 0), pose.get('hips', 0), pose.get('head', 0)
    layer = stage.layer()
    head_at = trunk_place(pose, 'head') + pose.get('head_move', (0, 0))
    grid = None
    if lean - tilt > 12:
        neck(stage, layer, pose, head_at)
        grid = SHORT_HEAD
    stage.part(layer, 'head', head_at, tilt, grid=grid)
    stage.part(layer, 'trunk', waist(pose), lean)
    stage.chest = layer > 0
    stage.part(layer, 'kilt', home('kilt'), kilt)
    stage.lay(layer)


def sash(stage, pose):
    """The cloth from his buckle, over his thighs, so a pass blows it back across them."""
    kilt = pose.get('hips', 0)
    layer = stage.layer()
    stage.part(layer, 'sash', spun(home('sash'), kilt), kilt + pose.get('sash', 0))
    stage.lay(layer)


def stand_up(stage, pose):
    """Every layer of him on the stage, from the far wing to the near arm."""
    wing(stage, pose, 'far_wing')
    if not pose.get('wing_front'):
        wing(stage, pose, 'near_wing')
    if 'tail' in pose:
        stage.drawn(draw_tail(pose['tail']), spun(TAIL, pose.get('hips', 0)))
    arm(stage, pose, 'far_arm', ('far_upper', 'far_fore', 'far_fist'))
    if pose.get('legs_front'):
        body(stage, pose)
        legs(stage, pose)
    else:
        legs(stage, pose)
        body(stage, pose)
    sash(stage, pose)
    if pose.get('wing_front'):
        wing(stage, pose, 'near_wing')
    arm(stage, pose, 'near_arm', ('upper', 'fore', 'fist'))


TOE, HOOKS = 9, 4


def gripped(grid, edge):
    """His claws past the edge of what he stands on, that far right of his hips, hooked down over it."""
    sole = int(np.nonzero(grid[:, HIPS[0]:HIPS[0] + edge])[0].max()) + 1
    out = grid.copy()
    foot = slice(sole - TOE, sole + HOOKS)
    for column in range(HIPS[0] + edge, HIPS[0] + edge + 20):
        down = min(HOOKS, 1 + (column - HIPS[0] - edge) // 2)
        out[foot, column] = 0
        out[sole - TOE + down:sole + HOOKS, column] = grid[sole - TOE:sole + HOOKS - down, column]
    return out


def assemble(pose):
    """The frame on a big canvas, his hips at HIPS moved by `at`, and the marks from his hips."""
    stage = Stage(pose.get('at', (0, 0)))
    stand_up(stage, pose)
    grid = closed(stage.canvas)
    return gripped(grid, pose['grips']) if 'grips' in pose else grid, stage.marks
