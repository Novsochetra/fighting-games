"""The masons' own things, cut from the ordered pictures `mason-things`, `block-heaps` and `raider-crane`,
each at the size a hero of 30 wide asks for and a step toward the yard's dusk.
"""
import numpy as np
from PIL import Image

from bc_art import trimmed
from bc_ec_lib import given, small
from bc_zone_yard_gantry import toned
from bc_zone_yard_tools import ROPE, TIMBER, beams, finished, laid_on, lashing, piece, rope, tones_of

# box in the picture, then its size against the picture
THINGS = {
    'yd-mallet': ((0, 0, 84, 56), 0.36), 'yd-coil': ((90, 10, 156, 57), 0.38),
    'yd-wedges': ((181, 0, 238, 55), 0.4), 'yd-chips': ((269, 2, 328, 55), 0.4), 'yd-water-jar': ((354, 0, 419, 57), 0.42),
    'yd-saw-horse': ((83, 82, 157, 152), 0.62),
    'yd-rollers': ((178, 90, 243, 148), 0.42), 'yd-coals': ((268, 97, 329, 148), 0.42), 'yd-hat': ((454, 83, 508, 152), 0.46),
}
HEAPS = {'yd-heap-tall': (86, 194), 'yd-heap-leaf': (440, 531)}
# the crane's plain shaft, which is laid twice to make its legs as tall as the yard needs
SHAFT = (38, 62)
CRANE_LEGS = (58, 115)


def warmed(picture, multiply, lift):
    values = np.asarray(picture).astype(float).copy()
    values[..., :3] = values[..., :3] * np.array(multiply) + np.array(lift)
    values[values[..., 3] == 0] = 0

    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA')


def things():
    source = given('mason-things')

    drawn = {name: toned(small(source.crop(box), scale, 15)) for name, (box, scale) in THINGS.items()}
    drawn['yd-rollers'] = piled(drawn['yd-rollers'])

    return {name: {'frames': [picture]} for name, picture in drawn.items()}


def piled(rollers):
    """The painting's three rollers hang apart in the air: here one lies across the two others."""
    solid = np.asarray(rollers)[..., 3].any(1)
    edges = np.flatnonzero(np.diff(np.concatenate([[0], solid.astype(int), [0]])))
    logs = [trimmed(rollers.crop((0, int(top), rollers.width, int(foot)))) for top, foot in zip(edges[::2], edges[1::2])]
    tall = logs[0].height
    out = Image.new('RGBA', (rollers.width + 20, tall * 2 - 1))
    for picture, x, y in ((logs[0], 0, tall - 1), (logs[1], rollers.width - 8, tall - 1), (logs[2], 8, 0)):
        out.alpha_composite(picture.crop((0, 0, min(picture.width, out.width - x), tall)), (x, y))

    return out


def heaps():
    """The olive stones of the picture brought to the yard's cream."""
    source = given('block-heaps', 542)

    return {name: {'frames': finished([warmed(trimmed(source.crop((left, 0, right, source.height))), (1.17, 1.12, 1.08), (8, 6, 10))])}
            for name, (left, right) in HEAPS.items()}


def shafts_grown(values, rows):
    """The legs made `rows` longer: their own plain rows again, turned over every second time."""
    top, foot = SHAFT
    band, out = values[top:foot], []
    while sum(len(part) for part in out) < rows:
        out.append(band[::-1] if len(out) % 2 == 0 else band)

    return np.concatenate([values[:foot], np.concatenate(out)[:rows], values[foot:]])


def crane():
    """The arm reaches to the left, its pulley 12 from the end; the left leg stands on a step eight
    rows over the right one's foot. The hoist runs over the beam and down to a horn on the right leg."""
    picture = given('raider-crane').crop((0, 0, 129, 84)).transpose(Image.FLIP_LEFT_RIGHT)
    values = np.asarray(picture).copy()
    # the hook's rope goes: the slab's own sling hangs there
    values[25:, :30] = 0
    # turned over, the legs would be lit from the wrong side
    for leg in CRANE_LEGS:
        values[34:, leg - 9:leg + 9] = values[34:, leg - 9:leg + 9][:, ::-1]
    left, right = shafts_grown(values, 49), shafts_grown(values, 57)
    whole = np.zeros_like(right)
    whole[:len(left), :86] = left[:, :86]
    whole[:, 86:] = right[:, 86:]
    body = warmed(toned(Image.fromarray(whole, 'RGBA')), (1.12, 1.0, 0.9), (0, 0, 0))

    size = (body.width, body.height)
    near, far = CRANE_LEGS
    brace = beams(size, [((near + 6, 109), (far - 6, 56), 4, 3.0), ((near - 2, 113), (far + 4, 113), 5, 3.4)], 30)
    cords = tones_of(*size)
    rope(cords, [(13, 12), (24, -1)], 2)
    rope(cords, [(far + 7, 6), (far + 7, 99)], 2)
    lashing(cords, (far - 7, 95, far + 9, 104))
    for x in (near, far):
        lashing(cords, (x - 7, 110, x + 7, 117))

    base = piece((brace, TIMBER))
    base.alpha_composite(body)

    return laid_on(base, (piece((cords, ROPE)), 0, 0))


def pieces():
    return {**things(), **heaps(), 'yd-crane': {'frames': finished([crane()])}}
