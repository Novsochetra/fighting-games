"""A bird on the wing, built from bones so every beat is one bird (the rig is Neak Pean's
egret, its neck folded and legs straight back), in the inks given."""
import numpy as np
from PIL import Image, ImageDraw

INKS = {
    'white': (255, 250, 232),
    'cool': (230, 232, 214),
    'shade': (172, 192, 178),
    'lit line': (148, 170, 158),
    'line': (88, 116, 116),
    'leg': (60, 76, 78),
    'beak': (238, 168, 60),
}
# the same bird in other feathers: a brown dove, a dark bird of the evening against the sky
DOVE = {'white': (196, 160, 118), 'cool': (166, 130, 98), 'shade': (112, 84, 74), 'lit line': (108, 84, 72),
        'line': (62, 48, 48), 'leg': (176, 86, 62), 'beak': (86, 70, 64)}
DUSK = {'white': (66, 82, 90), 'cool': (54, 68, 78), 'shade': (42, 54, 66), 'lit line': (44, 58, 70),
        'line': (34, 44, 58), 'leg': (34, 44, 58), 'beak': (50, 56, 66)}
FINE = 12
# how far the bird is turned toward the viewer, and how far below it he stands
YAW, PITCH = np.radians(30), np.radians(13)
ARM, HAND, CHORD = 7.4, 10.6, 6.6

# elevation of arm and hand over the level, how far the hand is swept back, the body's own lift
BEAT = [
    (56, 74, 8, 1), (44, 62, 2, 0), (16, 36, 0, 0), (-10, 6, 2, -1),
    (-34, -42, 8, -1), (-22, -62, 30, 0), (12, -30, 48, 1), (40, 22, 30, 1),
]
GLIDE = (12, 5, 6, 0)


def turned(point, roll, tilt):
    forward, up, side = point
    up, side = up * np.cos(roll) - side * np.sin(roll), up * np.sin(roll) + side * np.cos(roll)

    return forward * np.cos(tilt) - up * np.sin(tilt), forward * np.sin(tilt) + up * np.cos(tilt), side


def seen(point):
    """Bird space (forward, up, toward its right) to the picture."""
    forward, up, side = point
    across = forward * np.cos(YAW) - side * np.sin(YAW)
    toward = forward * np.sin(YAW) + side * np.cos(YAW)

    return across, -(up * np.cos(PITCH) + toward * np.sin(PITCH))


def wing(pose, side):
    """The wing's panels in bird space: arm, hand with its fingers, and the darker feathers behind."""
    arm, hand, sweep, _ = pose
    arm, hand, sweep = np.radians(arm), np.radians(hand), np.radians(sweep)
    out = lambda angle: np.array([0, np.sin(angle), side * np.cos(angle)])
    back = np.array([-1.0, 0, 0])
    root = np.array([3.6, 0.8, side])
    wrist = root + ARM * (out(arm) * np.cos(sweep * 0.45) - back * np.sin(sweep * 0.45))
    tip = wrist + HAND * (out(hand) * np.cos(sweep) + back * (np.sin(sweep) + 0.22))
    along = lambda share, behind: wrist + (tip - wrist) * share + back * behind

    return {
        'inner': [root, wrist, wrist + back * CHORD, root + back * (CHORD + 1.2)],
        'outer': [wrist, along(0.5, -0.5), tip, along(0.86, 2.4), along(0.72, 4.4), along(0.5, 5.6), wrist + back * CHORD],
        'under': [wrist + back * CHORD, wrist + back * (CHORD - 2), root + back * (CHORD - 1), root + back * (CHORD + 1.2)],
        'tips': [along(0.94, 1.0), along(0.86, 2.4), along(0.72, 4.4), along(0.5, 5.6), wrist + back * CHORD,
                 wrist + back * (CHORD - 1.8), along(0.5, 3.6), along(0.72, 2.6)],
    }


class Plan:
    """Flat shapes on a fine grid, each in its ink; the last one laid is on top."""

    def __init__(self, size, origin, scale, roll=0.0, tilt=0.0):
        self.size, self.origin, self.scale, self.lean = size, origin, scale, (roll, tilt)
        self.names = [None]
        self.grid = Image.new('L', (size[0] * FINE, size[1] * FINE))
        self.pen = ImageDraw.Draw(self.grid)

    def spot(self, point):
        x, y = seen(turned(point, *self.lean))

        return self.origin[0] + x * self.scale, self.origin[1] + y * self.scale

    def fine(self, point):
        return tuple(part * FINE for part in self.spot(point))

    def ink(self, name):
        self.names.append(name)

        return len(self.names) - 1

    def shape(self, name, points):
        self.pen.polygon([self.fine(point) for point in points], fill=self.ink(name))

    def ball(self, name, middle, radius):
        x, y = self.fine(middle)
        reach = radius * self.scale * FINE
        self.pen.ellipse([x - reach, y - reach, x + reach, y + reach], fill=self.ink(name))

    def pixels(self, least=0.46):
        """Ink of each pixel: clear unless the shapes hold enough of it, then the one holding most."""
        width, height = self.size
        cells = np.asarray(self.grid).reshape(height, FINE, width, FINE).transpose(0, 2, 1, 3).reshape(height, width, -1)
        held = np.stack([(cells == i).sum(-1) for i in range(1, len(self.names))], -1)

        return np.where(held.sum(-1) >= least * FINE * FINE, held.argmax(-1) + 1, 0)


def inked(plan, least, inks):
    ink = plan.pixels(least)
    out = np.zeros((*ink.shape, 4), np.uint8)
    for i, name in enumerate(plan.names):
        if name:
            out[ink == i] = (*inks[name], 255)

    return out


def lined(out, inks):
    """A soft line round the bird, lighter where the sky lights it from above."""
    solid = out[..., 3] > 0
    under, over, beside = (np.zeros_like(solid) for _ in range(3))
    under[1:] = solid[:-1]
    over[:-1] = solid[1:]
    beside[:, 1:] |= solid[:, :-1]
    beside[:, :-1] |= solid[:, 1:]
    out[(over | beside) & ~solid] = (*inks['lit line'], 255)
    out[under & ~solid] = (*inks['line'], 255)

    return out


def stroke(picture, points, tone):
    ImageDraw.Draw(picture).line([(round(x), round(y)) for x, y in points], fill=(*tone, 255))


def lay_wing(plan, pose, side):
    parts = wing(pose, side)
    for part in ('inner', 'outer'):
        plan.shape('white' if side > 0 else 'cool', parts[part])

    plan.shape('cool' if side > 0 else 'shade', parts['under'])
    plan.shape('shade', parts['tips'])


def flying(pose, *, scale=1.0, size=(34, 34), origin=(19, 19), roll=0, tilt=0, legs=0, line=True, inks=INKS):
    """One picture of the bird. `roll` leans it toward the viewer, `tilt` lifts its breast to land,
    `legs` lets the legs down, all in degrees."""
    plan = Plan(size, (origin[0], origin[1] + pose[3] * scale), scale, np.radians(roll), np.radians(tilt))
    lay_wing(plan, pose, -1)
    plan.shape('cool', [(-4.5, 1.1, 0), (-10.4, 0.6, 0), (-10.0, -0.7, 0), (-4.5, -1.2, 0)])
    plan.shape('white', [(5.4, 1.2, 0), (0.5, 1.9, 0), (-5.5, 1.3, 0), (-8.4, 0.1, 0), (-3.4, -1.5, 0),
                         (2, -1.8, 0), (6.2, -1.3, 0)])
    plan.shape('shade', [(-8.0, 0.0, 0), (-3.4, -1.6, 0), (2, -1.9, 0), (6.0, -1.4, 0), (1.6, -0.8, 0), (-3, -0.5, 0)])
    plan.ball('white', (7.0, -0.5, 0), 1.7)
    plan.ball('white', (9.4, 1.3, 0), 1.5)
    lay_wing(plan, pose, 1)

    out = inked(plan, 0.46 if line else 0.4, inks)
    picture = Image.fromarray(lined(out, inks) if line else out)
    under = Image.new('RGBA', size)
    hang = np.radians(legs)
    hip = (-8.6, -0.4, 0)
    foot = (-8.6 - 7.4 * np.cos(hang), -0.9 - 7.4 * np.sin(hang), 0)
    stroke(under, [plan.spot(hip), plan.spot(foot)], inks['leg'])
    under.alpha_composite(picture)
    beak = plan.spot((10.8, 1.2, 0))
    stroke(under, [beak, (beak[0] + (3.4 if line else 0.6), beak[1] + (0.6 if line else 0))], inks['beak'])
    if line:
        eye = plan.spot((9.7, 1.6, 0))
        stroke(under, [eye, eye], inks['leg'])

    return under
