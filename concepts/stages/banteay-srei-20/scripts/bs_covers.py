"""The hiding obstacles (`dress/hide-*.png`), each at the size the zone specs give it, standing on a
soft contact shadow 3 rows deep (their dress entry sinks them 3). The tell a hidden raider gives is cut by bs_round1.py.
"""
from bs_art import AIR, contact, fold, guard, rimmed, save, shadowed, sheet_piece, toward, trimmed, resized
from bs_cut import keyed

SINK = 3

# name: (sheet, piece, height, zone light)
COVERS = {
    'hide-straw': ('bs-hide-field', 2, 52, 'moat'),
    'hide-cart': ('bs-hide-field', 0, 40, 'moat'),
    'hide-boat': ('bs-moat-boats', 3, 40, 'moat'),
    'hide-guardian': ('bs-hide-stone', 0, 40, 'wall'),
    'hide-pediment': ('bs-hide-stone-b', 1, 40, 'wall'),
    'hide-blocks': ('bs-hide-stone', 2, 44, 'burn'),
    'hide-siege-cart': ('bs-siege-cart-break', 0, 44, 'burn'),
    'hide-crates': ('bs-hide-camp', 2, 38, 'burn'),
    'hide-shrine': ('bs-hide-camp', 1, 44, 'terrace'),
    'hide-urn': ('bs-hide-camp', 3, 38, 'terrace'),
}

# the stone guardian and the pediment are the court's too, in its own light
COURT_COPIES = {'hide-pediment-court': 'hide-pediment', 'hide-guardian-court': 'hide-guardian'}


def cover(sheet, index, height, zone):
    piece = sheet_piece(sheet, index, height)
    piece = rimmed(toward(piece, AIR[zone]['sun'], 0.04), AIR[zone]['sun'], 1, 0.35)

    return guard(fold(shadowed(piece, round(piece.width * 1.05), SINK, 140), 40))


def court_copy(name):
    sheet, index, height, _ = COVERS[name]

    return cover(sheet, index, height, 'court')


def pieces_of(name):
    from bs_cut import pieces

    return pieces(keyed(name), join=8)


def build():
    out = {name: cover(*spec) for name, spec in COVERS.items()}
    out.update({name: court_copy(source) for name, source in COURT_COPIES.items()})

    return out


if __name__ == '__main__':
    made = build()
    for name, image in made.items():
        save(image, f'dress/{name}.png')
        print(name, image.size)

    contact(list(made.items()), 'covers.png', 4)
