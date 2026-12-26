"""Pack the grid sheet of a big figure whose limbs reach far: the False Naga's, for tools/pack_enemy_sheets.py.

One box round all of it (tools/sheet_packing.py) would hold more air than paint. So each frame is cut
across into bands so many rows high, and a band again where there is air between a limb and the rest.
Its entry is the six numbers of each of these pieces, one after another. They touch, so they have no
clear pixel round them, and are only for a sheet drawn one of its pixels to one of the screen.
"""

from sheet_packing import best_layout, blank, save_like

# the widest air a piece of a band may hold
AIR = 6


def apart(band):
    """The [left, right] of what is painted in a band, parted where there is air between."""
    spans = []
    for x in range(band.width):
        if not band.crop((x, 0, x + 1, band.height)).getbbox():
            continue

        if spans and x - spans[-1][1] <= AIR:
            spans[-1][1] = x + 1
        else:
            spans.append([x, x + 1])

    return spans


def boxes_of(alpha, bands):
    """The box of what is painted in each band of a cell, or in each part of it."""
    boxes = []
    for top in range(0, alpha.height, bands):
        band = alpha.crop((0, top, alpha.width, min(top + bands, alpha.height)))
        for left, right in apart(band):
            _, first, _, last = band.crop((left, 0, right, band.height)).getbbox()
            boxes.append((left, top + first, right, top + last))

    return boxes


def cut_bands(sheet, frame_width, frame_height, bands):
    """Each row of cells as a list of (cell left, cell top, paint boxes) or None for an empty cell,
    without the empty cells after a row's last frame."""
    alpha = sheet.convert('RGBA').getchannel('A')
    rows = []
    for top in range(0, sheet.height, frame_height):
        row = []
        for left in range(0, sheet.width, frame_width):
            boxes = boxes_of(alpha.crop((left, top, left + frame_width, top + frame_height)), bands)
            row.append((left, top, boxes) if boxes else None)

        while row and row[-1] is None:
            row.pop()

        rows.append(row)

    return rows


def unique_pieces(sheet, rows):
    """The distinct pieces, and for each frame the index of each of its pieces and where its box sat."""
    pieces, seen = [], {}
    def kept(left, top, box):
        piece = sheet.crop((left + box[0], top + box[1], left + box[2], top + box[3]))
        key = (piece.size, piece.tobytes())
        if key not in seen:
            seen[key] = len(pieces)
            pieces.append(piece)

        return seen[key], box[0], box[1]

    frames = [
        [None if frame is None else [kept(*frame[:2], box) for box in frame[2]] for frame in row]
        for row in rows
    ]

    return pieces, frames


def pack_bands(sheet, frame_width, frame_height, path, bands):
    """Writes the packed sheet to path; returns each row's entries and the pixels before and after."""
    pieces, frames = unique_pieces(sheet, cut_bands(sheet, frame_width, frame_height, bands))
    if not pieces:
        raise ValueError(f'{path}: nothing is painted on the sheet')

    width, height, spots = best_layout(pieces)
    packed = blank(sheet, (width, height))
    for piece, spot in zip(pieces, spots):
        packed.paste(piece, spot)

    save_like(packed, sheet, path)

    def entry(frame):
        return [number for i, left, top in frame for number in (*spots[i], *pieces[i].size, left, top)]

    entries = [[None if frame is None else entry(frame) for frame in row] for row in frames]

    return entries, (sheet.width * sheet.height, width * height)
