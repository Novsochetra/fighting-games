"""Round 2: every hanging deck hangs from something. Each is a timber gantry (dress, `behind`,
anchored at its left post) cut from the hoist head's painting: two posts on the ground beside the
deck, a beam over it with a pulley above each chain, the chains down to the slab. The slabs are cut
without chains of their own now (bs_decks.py), so nothing runs up into the open sky.

    gantry-moat     the moat's raider deck, its posts on the two piers beside the pool
    gantry-wall     the breach's deck, its left post on the breach floor, its right behind the step
    gantry-burn-a/b/c   the galleries' three decks over the burning oil and the siege yard
    gantry-hoist    the hoist's head frame over the lift: the chain from its pulley to the deck's ring

Each site: (slab width, deck top rise, ground rise under the left post, chain length, zone, offset
of the left post in its zone); the hoist's one chain hangs from the middle to the lift's ring.
"""
from PIL import Image

from bs_art import AIR, contact, fold, guard, keyed, resized, rimmed, save, trimmed
from bs_round1 import chains

SCALE = 0.09
GAP = 2
SITES = {
    'gantry-moat': (44, 48, 16, 34, 'moat', 620),
    # its left post just clear of the wall-walk's end, so it stands on the breach floor
    'gantry-wall': (40, 88, 16, 34, 'wall', 592),
    'gantry-burn-a': (52, 80, 0, 40, 'burn', 572),
    'gantry-burn-b': (44, 96, 0, 30, 'burn', 652),
    'gantry-burn-c': (52, 56, 0, 40, 'burn', 852),
    'gantry-hoist': (70, 87, 16, 70, 'burn', 1059),
    # the same frame over the lift where it arrives on the terraces, in their clean light
    'gantry-lift-top': (70, 87, 16, 70, 'terrace', 67),
}


def parts():
    painted = lambda box: trimmed(resized(keyed('bs-lift-head', box=box), SCALE))
    return {
        'pulley': painted((150, 70, 312, 160)),
        'beam': painted((108, 145, 535, 238)),
        'band': painted((150, 340, 245, 420)),
        'post': painted((150, 420, 245, 768)),
    }


def beam_across(beam, width):
    # the beam's two strapped ends kept, its plain middle repeated to the width
    end = beam.width // 4
    out = Image.new('RGBA', (width, beam.height))
    middle = beam.crop((end, 0, beam.width - end, beam.height))
    for x in range(end, width - end, middle.width):
        out.alpha_composite(middle, (x, 0))

    out.alpha_composite(beam.crop((0, 0, end, beam.height)), (0, 0))
    out.alpha_composite(beam.crop((beam.width - end, 0, beam.width, beam.height)), (width - end, 0))

    return out


def post_down(kit, height):
    post = kit['post'].resize((kit['post'].width, max(1, height - kit['band'].height)))
    out = Image.new('RGBA', (post.width, height))
    out.alpha_composite(kit['band'].resize((post.width, kit['band'].height)), (0, 0))
    out.alpha_composite(post, (0, kit['band'].height))

    return out


def chain_of(length):
    links = chains()
    found = max(links.values(), key=lambda image: image.height)

    return found.crop((0, found.height - length, found.width, found.height))


def gantry(kit, slab, chain, rises):
    # rises: (deck top, ground under the left post); the picture's foot is that ground
    top, ground = rises
    post_w = kit['post'].width
    width = slab + 2 * (GAP + post_w)
    lid = kit['pulley'].height - 2
    beam_h = kit['beam'].height
    height = lid + beam_h + chain + top - ground + 2
    out = Image.new('RGBA', (width, height))
    for x in (0, width - post_w):
        out.alpha_composite(post_down(kit, height - lid - 2), (x, lid + 2))

    hang = chain_of(chain + 3)
    pair = (post_w + GAP + 5, width - post_w - GAP - 6)
    for middle in pair if slab < 64 else (width // 2,):
        out.alpha_composite(hang, (middle - hang.width // 2, lid + beam_h - 1))
        out.alpha_composite(kit['pulley'], (middle - kit['pulley'].width // 2, 0))

    out.alpha_composite(beam_across(kit['beam'], width), (0, lid))

    return out


def finished(image, zone):
    return guard(fold(rimmed(image, AIR[zone]['sun'], 1, 0.35), 32))


def build():
    kit = parts()
    made = {}
    for name, (slab, top, ground, chain, zone, _) in SITES.items():
        made[name] = finished(gantry(kit, slab, chain, (top, ground)), zone)

    return made


if __name__ == '__main__':
    made = build()
    for name, image in made.items():
        save(image, f'dress/{name}.png')
        print(name, image.size, 'left post at', SITES[name][5])

    contact(list(made.items()), 'gantries.png', 3)
