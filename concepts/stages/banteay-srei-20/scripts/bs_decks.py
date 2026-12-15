"""The decks the zones stand on (`decks/<name>.png`), each centred on its platform's span and walked
on its `walk` row (src/render/tiles/tile-decks.js). Legs and piers reach exactly the ground under
a deck of their rise; chains run up past the top of the view.

    bsHangDeck32/40/48/56  the raiders' stone slab; its chains and gantry are dress (bs_gantry.py)
    bsPlankBridge          the rope bridge's planks over a 48 w gap, resting on both banks
    bsBoat                 a moored boat, its floor the walk row
    bsLintel48/64          a carved lintel on two monolith pillars 48 rows tall; Tall 80, Low 32, Mid 64
    bsScaffold             the raiders' timber tower, 48 w, 64 tall; bsScaffoldTall 40 w, 112
    bsGalleryStub          a stub of gallery roof on two pillars, 88 w, 72 tall
    bsPier                 a laterite pier top standing in the water, 32 w
"""
import numpy as np
from PIL import Image

from bs_art import AIR, contact, fold, guard, resized, rimmed, save, sheet_piece, trimmed
from bs_cut import keyed
from bs_pillar import lintel_on_pillars

def stretch_down(image, top, length):
    # rows from `top` down repeated until the picture is `length` rows below `top`
    segment = image.crop((0, top, image.width, image.height))
    out = Image.new('RGBA', (image.width, top + length))
    out.alpha_composite(image.crop((0, 0, image.width, top)))
    for y in range(top, top + length, segment.height):
        out.alpha_composite(segment, (0, y))

    return out.crop((0, 0, image.width, top + length))


def hang_deck(width):
    slab = keyed('bs-tile-hanging', box=(773, 452, 1302, 735 if width >= 48 else 562))
    slab = trimmed(resized(slab, (width + 4) / 526))
    # no chains of its own: it hangs from its gantry's chains (bs_gantry.py), never from the sky
    return slab, 0


def plank_bridge():
    planks = keyed('bs-tile-bridge', box=(0, 232, 1568, 457))
    planks = trimmed(resized(planks, 0.11))
    out = planks.crop((0, 0, 60, planks.height))
    rope = out.getchannel('A').getbbox()

    return trimmed(out), max(0, planks.height - 6 - rope[1]) if rope else 0


def boat():
    found = sheet_piece('bs-moat-boats', 0, scale=0.095)

    return found, 4


def lintel(width, legs):
    # the slab off the arches sheet on two carved monolith pillars (bs_pillar.py): its own stacked
    # block legs read as a ladder's rungs
    found = sheet_piece('bs-tile-arches', 1, scale=width / 473)
    solid = np.asarray(found.getchannel('A'))[:, found.width // 2] > 0
    slab_rows = int(np.argmin(solid)) if not solid.all() else found.height // 2

    return lintel_on_pillars(found, slab_rows, width, legs), 0


def scaffold(width, legs):
    frame = sheet_piece('bs-shaft-frame', 0, scale=width / 359)
    deck = keyed('bs-tile-bridge-ends', box=(872, 256, 1336, 513))
    deck = trimmed(resized(deck, (width + 6) / 464))
    deck = deck.crop((0, 0, deck.width, min(deck.height, 9)))
    out = Image.new('RGBA', (deck.width, legs + 2))
    out.alpha_composite(frame.crop((0, 0, frame.width, legs)), ((deck.width - frame.width) // 2, 2))
    out.alpha_composite(deck, (0, 0))

    return out, 0


def gallery_stub():
    # three columns under their lintel, from the galleries' near sheet, standing 72 tall
    found = trimmed(resized(keyed('bs-burn-near', box=(525, 250, 835, 515)), 90 / 310))

    return stretch_down(found, found.height - 12, 72 - found.height + 12), 0


def pier():
    found = sheet_piece('bs-tile-moat-ledges', 0, scale=32 / 250)

    return stretch_down(found, found.height // 2, 40), 2


def finished(image, zone):
    return guard(fold(rimmed(image, AIR[zone]['sun'], 1, 0.3), 40))


def build():
    decks = {f'bsHangDeck{w}': (*hang_deck(w), 'burn') for w in (32, 40, 48, 56)}
    decks['bsPlankBridge'] = (*plank_bridge(), 'moat')
    decks['bsBoat'] = (*boat(), 'moat')
    decks['bsLintel48'] = (*lintel(52, 48), 'terrace')
    decks['bsLintel48Tall'] = (*lintel(52, 80), 'terrace')
    decks['bsLintel64'] = (*lintel(68, 48), 'moat')
    decks['bsLintel48Low'] = (*lintel(52, 32), 'terrace')
    decks['bsLintel64Low'] = (*lintel(68, 32), 'moat')
    decks['bsLintel48Mid'] = (*lintel(52, 64), 'court')
    decks['bsScaffold'] = (*scaffold(48, 64), 'wall')
    decks['bsScaffoldTall'] = (*scaffold(40, 112), 'burn')
    decks['bsGalleryStub'] = (*gallery_stub(), 'court')
    decks['bsPier'] = (*pier(), 'moat')

    return {name: (finished(image, zone), walk) for name, (image, walk, zone) in decks.items()}


if __name__ == '__main__':
    made = build()
    for name, (image, walk) in made.items():
        save(image, f'decks/{name}.png')
        print(f'{name}: {image.width} x {image.height}, walk {walk}')

    contact([(name, image) for name, (image, _) in made.items()], 'decks.png', 3)
