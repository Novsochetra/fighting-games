"""Cells for the three timber kits: the village's plank walks, the long pier and the raiders'
ship. Their frames are open between beams and posts: the gaps are filled with the deep teal shade
under the planks before they go in the atlas, so nothing shows through a deck.
"""
import numpy as np
from PIL import Image

import kit_cells as cells
from kr_cut import array, keyed, matched, picture, resized, sheet_pieces, trimmed

BLOCK = 16
UNDER_DECK = np.array([16, 38, 46])
OPEN_BAY = np.array([38, 82, 96])
# painting pixels to one 16 w block, read off each sheet by eye
PITCH = {'village': 92, 'pier': 128, 'ship': 118, 'piles': 120}


def on_shade(cell, shade=UNDER_DECK, share=1.0):
    values = array(cell)
    alpha = values[..., 3:] / 255
    values[..., :3] = values[..., :3] * alpha + shade * (1 - alpha) * share + values[..., :3] * (1 - alpha) * (1 - share)
    values[..., 3] = 255

    return picture(values)


def band(name, pitch):
    image = trimmed(resized(keyed(name), BLOCK / pitch))
    alpha = np.asarray(image.getchannel('A')) > 0
    surface = next(y for y in range(image.height) if alpha[y].mean() >= 0.7)

    return image, surface


def row(image, top, count=8):
    # only the columns painted all the way down the cell's rows, so no cell is half air
    alpha = np.asarray(image.getchannel('A'))[top:top + BLOCK] > 0
    solid = np.nonzero(alpha.mean(axis=0) > 0.9)[0]
    image = image.crop((int(solid.min()), 0, int(solid.max()) + 1, image.height))

    return cells.band_cells(image, top, count, wrap=True)


def pile_cells(name, indices, pitch):
    # 16 columns round the middle of each post or brace, from its middle rows
    found = [trimmed(resized(piece, BLOCK / pitch)) for _, piece in sheet_pieces(name, join=3)]
    out = []
    for index in indices:
        piece = found[index % len(found)]
        x = max(0, piece.width // 2 - BLOCK // 2)
        y = piece.height // 3
        cell = Image.new('RGBA', (BLOCK, BLOCK))
        cell.alpha_composite(piece.crop((x, y, x + BLOCK, y + BLOCK)))
        out.append(on_shade(cell))

    return out


def braced(name, pitch, tops):
    # the cross-braced bay under a deck: its timbers over shade, cut along the deck's width
    found = [trimmed(resized(piece, BLOCK / pitch)) for _, piece in sheet_pieces(name, join=3)]
    bay = max(found, key=lambda piece: piece.width)
    out = []
    for i in range(tops):
        x = (i * BLOCK * 3) % max(1, bay.width - BLOCK)
        y = BLOCK // 2 + (i % 2) * BLOCK
        out.append(on_shade(bay.crop((x, y, x + BLOCK, y + BLOCK))))

    return out


def open_water(shade):
    # between the stilts the bay shows: the shade under the planks fading to the sea's own teal
    return np.array(shade, dtype=float)


def stilts(post_width=7, shade=UNDER_DECK):
    # one stilt in every cell, always on the same columns, so the posts run unbroken down from the
    # planks to the sea whatever cells the drawer scatters; only their wood differs cell to cell
    found = [trimmed(piece) for _, piece in sheet_pieces('kr-tile-village-piles', join=3)]
    solid = [piece for piece in found if (np.asarray(piece.getchannel('A')) > 0).mean() > 0.75]
    posts = [resized(piece, post_width / piece.width) for piece in solid]
    out = []
    for i in range(8):
        post = posts[i % len(posts)]
        y = post.height // 4 + (i * 11) % max(1, post.height // 2)
        cell = Image.new('RGBA', (BLOCK, BLOCK))
        cell.alpha_composite(post.crop((0, y, post.width, y + BLOCK)), (POST_X, 0))
        out.append(on_shade(cell, open_water(shade)))

    return out


# the column a stilt stands on in its cell
POST_X = 4


def timbered(cells_row, count):
    # the cells most covered by timber, so no cell under the kerb is a hole of shade
    return sorted(cells_row, key=lambda cell: -(np.asarray(cell.getchannel('A')) > 0).mean())[:count]


def village():
    image, surface = band('kr-tile-village-deck-top', 200)
    tops = [on_shade(cell) for cell in row(image, surface)]
    # under the planks the shade; lower down, open water between the posts
    fill = stilts()
    deep = stilts(shade=OPEN_BAY)
    under, top = band('kr-tile-village-under', 92)
    unders = [on_shade(cell) for cell in row(under, top, 6)]

    return tops, fill, deep, unders + [cells.rounded(unders[0], 'left'), cells.rounded(unders[1], 'right')]


def pier():
    image, surface = band('kr-tile-pier-top', PITCH['pier'])
    # the most timbered of sixteen, so no top is a flat cell of shade
    tops = [on_shade(cell) for cell in timbered(row(image, surface, 16), 8)]
    fill = [on_shade(cell) for cell in timbered(row(image, surface + BLOCK, 16), 8)]
    deep = braced('kr-tile-pier-piles', PITCH['piles'], 8)
    unders = [on_shade(cell) for cell in timbered(row(image, surface + BLOCK, 16), 6)]

    return tops, fill, [cells.shaded([cell], 0.8, '#0e2028', 0.25)[0] for cell in deep], unders + [cells.rounded(unders[0], 'left'), cells.rounded(unders[1], 'right')]


def ship():
    image, surface = band('kr-tile-boat-deck', PITCH['ship'])
    # its straight middle only: the bow's curve is the ship's own picture
    image = image.crop((0, 0, int(image.width * 0.62), image.height))
    tops = [on_shade(cell) for cell in row(image, surface)]
    fill = [on_shade(cell) for cell in row(image, surface + BLOCK)]
    deep = [on_shade(cell) for cell in row(image, surface + 2 * BLOCK)]
    unders = row(image, surface + BLOCK, 6)

    return tops, fill, deep, unders + [cells.rounded(unders[0], 'left'), cells.rounded(unders[1], 'right')]


def deck_rows(kind):
    return {'village': village, 'pier': pier, 'ship': ship}[kind]()
