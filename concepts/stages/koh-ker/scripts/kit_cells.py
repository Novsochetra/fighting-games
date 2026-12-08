"""Cutting 16 x 16 cells for a tile kit's atlas out of the batch 2 sheets: tops, fills, caps,
faces, undersides and what hangs from them, treads and ledges, each cut on its sheet's joints.

A `pitch` is how many painting pixels one 16 w block spans on that sheet; a `reference` is the
kit's own body (the rows under its top strip's walk line), which a cell from another sheet is
moved toward in colour so the kit reads as one material.
"""
import numpy as np
from scipy import ndimage
from PIL import Image

from kk_cut import array, despeckled, keyed, matched, painting, picture, resized, sheet_pieces, trimmed
from ramps import rgb

BLOCK = 16
HALF = BLOCK // 2


def scaled(image, pitch):
    return resized(image, BLOCK / pitch)


def joint_phase(image):
    # the column, 0 to 15, the strip's vertical joints fall on: the cells are cut from there
    grey = array(image.convert('RGB')).mean(axis=2)
    steps = np.abs(np.diff(grey, axis=1)).sum(axis=0)
    energy = [steps[phase::BLOCK].mean() for phase in range(BLOCK)]

    return (int(np.argmax(energy)) + 1) % BLOCK


def surface_of(image, share=0.9):
    alpha = np.asarray(image.getchannel('A')) > 0

    return next(y for y in range(image.height) if alpha[y].mean() >= share)


def top_band(name, pitch):
    band = trimmed(despeckled(scaled(keyed(name), pitch)))

    return band, surface_of(band)


def body_of(image, surface):
    return image.crop((0, surface, image.width, image.height))


def wrapped(image, width):
    unit = image.crop((0, 0, image.width - image.width % BLOCK or image.width, image.height))
    out = Image.new('RGBA', (width + unit.width, image.height))
    for x in range(0, width + unit.width, unit.width):
        out.paste(unit, (x, 0))

    return out


def band_cells(image, top, count, wrap=False):
    # `count` cells side by side from row `top`, on the joints, spread over the strip's width
    phase = joint_phase(image)
    if wrap or (image.width - phase) // BLOCK < count:
        image = wrapped(image, phase + count * BLOCK)
    step = max(1, ((image.width - phase) // BLOCK) // count)
    out = []
    for i in range(count):
        x = phase + i * step * BLOCK
        out.append(image.crop((x, max(0, top), x + BLOCK, max(0, top) + BLOCK)))

    return out


def texture_cells(name, pitch, reference, count, strength=0.6):
    # a sheet painted edge to edge: half its cells from its first course, half from its second
    image = scaled(painting(name).convert('RGBA'), pitch)
    image = matched(image, reference, strength) if reference is not None else image
    first = band_cells(image, 0, count // 2 + count % 2)
    second = band_cells(image, BLOCK, count // 2)

    return [cell for pair in zip(first, second) for cell in pair] + first[len(second):]


def piece(name, index, pitch, reference, join=3):
    found = trimmed(scaled(sheet_pieces(name, join=join)[index][1], pitch))

    return matched(found, reference) if reference is not None else found


def deeper(cells, factor):
    return [shaded(cell, factor) for cell in cells] if isinstance(cells, list) else shaded(cells, factor)


def shaded(cells, factor, colour=None, share=0.25):
    if isinstance(cells, list):
        return [shaded(cell, factor, colour, share) for cell in cells]

    values = array(cells)
    values[..., :3] *= factor
    if colour:
        values[..., :3] += (np.array(rgb(colour)) - values[..., :3]) * share

    return picture(values)


def caps(name, pitch, reference, lip_rows=0, keep_right=False):
    # the left end of the sheet's left cap and the right end of its right cap, from their walk
    # line (`lip_rows` above it for a grass lip)
    out = []
    for index, side in ((0, 'left'), (1, 'right')):
        found = trimmed(scaled(sheet_pieces(name, join=3)[index][1], pitch))
        found = matched(found, reference, 0.35 if keep_right and side == 'right' else 0.8)
        top = surface_of(found, 0.6) - lip_rows
        x = 0 if side == 'left' else found.width - BLOCK
        out.append(found.crop((x, top, x + BLOCK, top + BLOCK)))

    return out


def face_left(found):
    return [found.crop((0, y, BLOCK, y + BLOCK)) for y in (BLOCK, 2 * BLOCK)]


def face_right(found):
    x = found.width - BLOCK

    return [found.crop((x, y, x + BLOCK, y + BLOCK)) for y in (BLOCK, 2 * BLOCK)]


def inner(top):
    # a top tucked under a taller face: its end toward the wall in the wall's shadow
    out = []
    for side in ('left', 'right'):
        values = array(top)
        for i in range(6):
            x = i if side == 'left' else BLOCK - 1 - i
            values[:, x, :3] *= 0.55 + 0.075 * i
        out.append(picture(values))

    return out


def under_band(name, pitch, reference):
    band = trimmed(despeckled(scaled(keyed(name), pitch)))
    band = matched(band, reference, 0.7) if reference is not None else band
    alpha = np.asarray(band.getchannel('A')) > 0
    last_full = max(y for y in range(band.height) if alpha[y].mean() >= 0.95)

    return band, max(0, last_full - 11)


def under_row(name, pitch, reference):
    # six cells of the underside course (opaque down to its painted edge) and its two ends
    band, top = under_band(name, pitch, reference)
    under = band_cells(band, top, 6)

    return under + [rounded(under[0], 'left'), rounded(under[1], 'right')]


def hang_below(name, pitch, reference):
    band, top = under_band(name, pitch, reference)

    return band_cells(band, top + BLOCK, 8)


def hang_from_pieces(name, indices, scale, reference):
    # roots and dry grass hanging from a sheet's pieces, their tops on the cell's top, each cell
    # a different 16 columns of them
    out = []
    for index in indices:
        found = matched(trimmed(resized(sheet_pieces(name, join=3)[index][1], scale)), reference, 0.5)
        for i in range(4):
            x = min(max(0, found.width - BLOCK), i * max(1, (found.width - BLOCK) // 3))
            cell = Image.new('RGBA', (BLOCK, BLOCK))
            cell.alpha_composite(found.crop((x, 0, x + BLOCK, BLOCK)))
            out.append(cell)

    return out[:8]


def rounded(cell, side, depth=4):
    values = np.asarray(cell).copy()
    for y in range(BLOCK - 2 * depth, BLOCK):
        cut = (y - (BLOCK - 2 * depth)) // 2 + 1
        columns = slice(0, cut) if side == 'left' else slice(BLOCK - cut, BLOCK)
        values[y, columns] = 0

    return Image.fromarray(values, 'RGBA')


def solid_row(alpha, share=0.75):
    rows = np.nonzero(alpha.mean(axis=1) >= share)[0]

    return int(rows[0]) if len(rows) else None


def flat_tops(found, flat=3):
    # every 16 columns on the joints whose top is level (each half solid from about the same
    # row, so a tuft of grass does not count): (x, the walk line there)
    alpha = np.asarray(found.getchannel('A')) > 0
    phase = joint_phase(found)
    out = []
    for x in range(phase, found.width - BLOCK + 1, BLOCK):
        left, right = solid_row(alpha[:, x:x + HALF]), solid_row(alpha[:, x + HALF:x + BLOCK])
        if left is not None and right is not None and abs(left - right) <= flat:
            out.append((x, max(left, right)))

    return out


def stepped(stack):
    # a stair stack: the level block at the top of each column, the course under it, and its
    # first 8 rows as a tread
    tops, fills, halves = [], [], []
    for x, y in flat_tops(stack):
        top = stack.crop((x, y, x + BLOCK, y + BLOCK))
        tops.append(top)
        fills.append(stack.crop((x, y + BLOCK, x + BLOCK, y + 2 * BLOCK)))
        halves.append(tread(top))

    return tops, fills, halves


def tread(top):
    # a half step: the top's first 8 rows at the cell's top, its walk line on row 0
    cell = Image.new('RGBA', (BLOCK, BLOCK))
    cell.alpha_composite(top.crop((0, 0, BLOCK, HALF)))

    return cell


def treads(found, count, tops=()):
    # the sheet's level steps as treads; a sheet with none gives way to the kit's own tops
    found_treads = [tread(found.crop((x, y, x + BLOCK, y + BLOCK))) for x, y in flat_tops(found)]

    return repeat_to(found_treads or [tread(top) for top in tops], count)


def ledge_row(found, lip_rows=0):
    # a ledge's left end, two blocks from its middle and its right end, one course from its walk
    # line (`lip_rows` above it for a grass lip)
    top = surface_of(found, 0.6) - lip_rows
    row = found.crop((0, top, found.width, top + BLOCK))
    middle = max(BLOCK, (row.width - BLOCK) // 2 - HALF)
    xs = [0, middle, min(middle + BLOCK, row.width - 2 * BLOCK), row.width - BLOCK]

    return [row.crop((x, 0, x + BLOCK, BLOCK)) for x in xs]


def repeat_to(cells, count):
    if not cells:
        raise ValueError('no cells to repeat')

    return [cells[i % len(cells)] for i in range(count)]


def closed(cell, mode='all'):
    # a cell of solid ground has no clear pixel inside it: each one takes its nearest painted
    # neighbour's colour; a top keeps the clear air over its lip ('below'), an underside the clear
    # air under its edge ('above')
    values = np.asarray(cell.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    if not solid.any() or solid.all():
        return Image.fromarray(values, 'RGBA')

    rows = np.arange(BLOCK)[:, None]
    has = solid.any(axis=0)
    first = np.where(has, solid.argmax(axis=0), BLOCK)
    last = np.where(has, BLOCK - 1 - solid[::-1].argmax(axis=0), -1)
    inside = {'all': np.ones_like(solid), 'below': rows >= first[None, :], 'above': rows <= last[None, :]}[mode]
    holes = inside & ~solid
    _, (near_y, near_x) = ndimage.distance_transform_edt(~solid, return_indices=True)
    values[holes] = values[near_y[holes], near_x[holes]]

    return Image.fromarray(values, 'RGBA')


def flattened(cells, amount):
    # less contrast: each pixel drawn part of the way toward its cell's mean colour
    out = []
    for cell in cells:
        values = array(cell)
        solid = values[..., 3] > 0
        mean = values[solid][:, :3].mean(axis=0)
        values[..., :3] += (mean - values[..., :3]) * amount
        out.append(picture(values))

    return out


def bedrock_cells(name, pitch, from_share, reference):
    # the rough rock under a painted ground's built courses: eight cells from its lowest rows
    image = painting(name)
    rock = image.crop((0, round(image.height * from_share), image.width, image.height))
    small = matched(scaled(rock.convert('RGBA'), pitch), reference, 0.4)

    return band_cells(small, 0, 4) + band_cells(small, BLOCK, 4)


def built_ledge(top, low, keep=10):
    # a floating ledge's course: a top's first rows over an underside's last ones
    cell = Image.new('RGBA', (BLOCK, BLOCK))
    cell.alpha_composite(low.crop((0, keep, BLOCK, BLOCK)), (0, keep))
    cell.alpha_composite(top.crop((0, 0, BLOCK, keep)))

    return cell


def run_cells(image, top, count, left=0):
    # cells cut side by side from one run, cell i its columns 16i to 16i + 15, so what is painted
    # across them (strata, courses) carries on from cell to cell
    if image.width < left + count * BLOCK:
        image = wrapped(image, left + count * BLOCK)

    return [image.crop((left + i * BLOCK, top, left + (i + 1) * BLOCK, top + BLOCK)) for i in range(count)]


def bedrock_strip(name, pitch, from_share):
    # the rough rock under a painted ground's built courses, as one strip
    image = painting(name)
    rock = image.crop((0, round(image.height * from_share), image.width, image.height))

    return scaled(rock.convert('RGBA'), pitch)


def calmest(cells, count):
    # the cells with the fewest bright pixels: a crack or a root lit in the painting reads as a
    # flaw when it comes round again and again deep in a body
    def bright(cell):
        values = array(cell)

        return int((values[..., :3].mean(axis=2) > 150).sum())

    return sorted(cells, key=bright)[:count]
