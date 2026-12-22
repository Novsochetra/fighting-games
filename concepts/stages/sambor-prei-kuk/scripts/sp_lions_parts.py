"""Cuts a standing lion into the parts of a puppet and paints in what each part hid: no part may
end where another covers it, or a turn would open a gap."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt

from sp_lions_faces import CHIPS, CLENCHED, FANGS, TONGUE, drawn_on
from sp_lions_paint import CLEAR
from sp_lions_shades import BELLY, DEEP, NECK, far_leg, shade_table

# room round the painting, so a part can reach past where it was painted
PAD = 40
CUT_ORDER = ('tail', 'skull', 'jaw', 'shoulder', 'nearFore', 'haunch', 'nearHind', 'farFore')


def padded(picture):
    return np.pad(picture, PAD, constant_values=CLEAR)


def inside(outline, shape):
    # drawn four times as large, so a corner between two pixels cuts where it says
    fine = Image.new('L', (shape[1] * 4, shape[0] * 4))
    ImageDraw.Draw(fine).polygon([((x + PAD) * 4, (y + PAD) * 4) for x, y in outline], fill=1)

    return np.asarray(fine).reshape(shape[0], 4, shape[1], 4).mean((1, 3)) >= 0.5


def carried_up(part, columns, *, deep, belly, up=16):
    """What a leg goes on as above its top, hidden: its own paint turned over, darker as it goes in."""
    out = np.full_like(part, CLEAR)
    for x in range(columns[0] + PAD, columns[1] + PAD):
        painted = np.flatnonzero(part[:, x] != CLEAR)
        rows = painted[0] - 1 - np.arange(up)
        source = part[np.minimum(2 * painted[0] - rows, painted[-1]), x]
        out[rows, x] = np.where(np.arange(up) < 3, deep[source], belly[source])

    return out


def closed(part, outline):
    """Every empty pixel of the outline takes the colour of the painted one nearest to it."""
    empty = part == CLEAR
    near = distance_transform_edt(empty, return_distances=False, return_indices=True)

    return np.where(empty & outline, part[tuple(near)], part)


def cut_apart(whole, cuts):
    left = whole != CLEAR
    parts = {}
    for name in CUT_ORDER:
        mask = inside(cuts[name], whole.shape) & left
        parts[name] = np.where(mask, whole, CLEAR)
        left &= ~mask

    return parts, left


def bounced(columns, start, end):
    """Columns run back and forth between two, so a narrow strip of skin covers a wide place."""
    span = end - start
    at = np.mod(columns - start, 2 * span)

    return start + np.where(at < span, at, 2 * span - 1 - at)


def wavering(count):
    """How far each column's paint slips up or down, so its shade never ends in a ruled line."""
    x = np.arange(count)

    return np.rint(1.9 * np.sin(x / 3.1) + 1.4 * np.sin(x / 1.7 + 1)).astype(int)


def skin_behind(whole, skin):
    """The trunk's skin carried across behind the near foreleg, from both sides of it."""
    (back, front, change) = skin
    height, width = whole.shape
    columns = np.arange(width) - PAD
    source = np.where(columns < change, bounced(columns, *back), bounced(columns, *front))
    rows = np.clip(np.arange(height)[:, None] + wavering(width), 0, height - 1)

    return whole[rows, source + PAD]


def trunk_of(whole, parts, left, *, rig, palette):
    """The trunk whole: under the mane, the shoulder and the haunch their own paint in deep shade,
    behind the leg its own skin, under the chin the dark of its chest."""
    outline = inside(rig['trunk'], whole.shape)
    deep, belly = shade_table(palette, DEEP), shade_table(palette, BELLY)
    hidden = np.where(parts['jaw'] != CLEAR, belly[whole], deep[whole])
    hidden = np.where(parts['skull'] != CLEAR, shade_table(palette, NECK)[whole], hidden)
    hidden = np.where(parts['nearFore'] != CLEAR, skin_behind(whole, rig['skin']), hidden)

    return closed(np.where(left & outline, whole, np.where(outline, hidden, CLEAR)), outline)


def mouth_of(rig, whole, palette):
    """The dark inside the jaws with the upper fangs, which the head carries, and the tongue with
    the lower ones, which the jaw does: a shut mouth covers both."""
    dark = np.where(inside(rig['mouth'], whole.shape), 0, CLEAR).astype(np.uint8)
    dark = np.where(inside(rig['gullet'], whole.shape), whole, dark)
    if rig['painting'] in CLENCHED:
        (left, top), rows = CLENCHED[rig['painting']]
        dark = drawn_on(dark, rows, (left + PAD, top + PAD), palette)

    x, y = (at + PAD for at in rig['teeth'])

    return {
        'mouth': drawn_on(dark, FANGS, (x, y), palette),
        'tongue': drawn_on(np.full_like(whole, CLEAR), TONGUE, (x - 1, y - 4), palette),
    }


def skull_of(rig, skull, palette):
    open_mouthed = np.where(inside(rig['gullet'], skull.shape), CLEAR, skull)
    if rig['painting'] not in CHIPS:
        return open_mouthed

    (x, y), rows = CHIPS[rig['painting']]

    return drawn_on(open_mouthed, rows, (x + PAD, y + PAD), palette)


def puppet_parts(picture, rig, palette):
    whole = padded(picture)
    parts, left = cut_apart(whole, rig['cuts'])
    deep, belly = shade_table(palette, DEEP), shade_table(palette, BELLY)

    parts['trunk'] = trunk_of(whole, parts, left, rig=rig, palette=palette)
    shank = np.where(inside(rig['shank'], whole.shape), parts['nearHind'], CLEAR)
    parts['farHind'] = far_leg(np.roll(shank, rig['farHindAcross'], 1), palette)
    parts['tail'] = closed(parts['tail'], inside(rig['tailRoot'], whole.shape))
    parts['skull'] = skull_of(rig, parts['skull'], palette)
    parts.update(mouth_of(rig, whole, palette))
    for leg, columns in rig['tops'].items():
        parts[leg + 'Top'] = carried_up(parts[leg], columns, deep=deep, belly=belly)

    return parts
