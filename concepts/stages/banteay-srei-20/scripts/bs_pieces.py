"""The citadel's big set pieces and its living and burning things, as dressing (`dress/`):

    gate-east              the outer gate pavilion, end of the Moat Causeway (its doorway warm
                           shadow, not a hole)
    gate-great             the great gate, over the Gate Wall's sunk court
    library                the library, over the library court
    raider-gate, raider-gate-open   the raiders' gate that shuts a fight in, shut and broken open
    posts-run              the row of lotus-bud posts along the causeway's far edge
    torch-0..3             a standing torch, its flame in four frames (flame-small on its cup)
    basket-0..3            a fire basket on a tripod, burning
    niche                  a fire niche for the walls (its flame from the lights)
    lamp-shelf             three oil lamps on a stone shelf
    kingfisher-0..3, frog-0..2, turtle, fish-0..1, fly-0..2, heron-0..1, bat-0..3, butterfly-0..1,
    gecko-0..2, dove-0..6, lotus-bud, lotus-open, lotus-pad-0..1, cattail
"""
from PIL import Image

from bs_art import AIR, contact, filled_holes, fold, guard, keyed, pieces, resized, rimmed, save, shadowed, toward, trimmed
from bs_art import black_fx

SINK = 2


def lit(image, zone):
    return rimmed(image, AIR[zone]['sun'], 1, 0.3)


def building(name, height, zone, box=None):
    image = filled_holes(keyed(name, box=box))
    image = trimmed(resized(image, height / image.height))

    return guard(fold(shadowed(lit(image, zone), round(image.width * 1.02), SINK, 150), 56))


def flames():
    found = pieces(black_fx('bs-fx-flame-small').convert('RGBA'), join=6)

    return [trimmed(resized(image, 7 / image.height)) for _, image in found[:4]]


def burning(base, cup, frames):
    # the holder with each flame frame set on its cup: (x, y) is where the flame's foot sits
    out = []
    for flame in frames:
        frame = Image.new('RGBA', (max(base.width, cup[0] + flame.width), base.height + flame.height))
        frame.alpha_composite(base, (0, flame.height))
        frame.alpha_composite(flame, (cup[0] - flame.width // 2, cup[1] + flame.height - flame.height))
        out.append(frame)

    return out


def holders():
    sheet = pieces(keyed('bs-tile-braziers'), join=8)
    torch = trimmed(resized(sheet[4][1], 40 / sheet[4][1].height))
    basket = trimmed(resized(keyed('bs-wall-near', box=(797, 321, 885, 541)), 30 / 220))
    niche = trimmed(resized(sheet[0][1], 22 / sheet[0][1].height))
    shelf = trimmed(resized(sheet[7][1], 20 / sheet[7][1].height))
    frames = flames()
    out = {}
    for name, base, cup_x in (('torch', torch, torch.width // 2), ('basket', basket, basket.width // 2)):
        base = shadowed(lit(base, 'wall'), round(base.width * 1.2), SINK, 120)
        for i, frame in enumerate(burning(base, (cup_x, 2), frames)):
            out[f'{name}-{i}'] = guard(fold(frame, 32))

    out['niche'] = guard(fold(lit(niche, 'wall'), 32))
    out['lamp-shelf'] = guard(fold(shadowed(lit(shelf, 'terrace'), shelf.width, SINK, 120), 32))

    return out


def sprites(name, indices, height, prefix, zone, join=4):
    found = pieces(keyed(name), join=join)
    scale = height / max(found[i][1].height for i in indices)

    return {f'{prefix}-{n}' if len(indices) > 1 else prefix: guard(fold(lit(trimmed(resized(found[i][1], scale)), zone), 24))
            for n, i in enumerate(indices)}


def life():
    out = {}
    out.update(sprites('bs-life-kingfisher', [0, 1, 2, 3], 12, 'kingfisher', 'moat'))
    out.update(sprites('bs-life-moat', [0, 1, 2], 8, 'frog', 'moat'))
    out.update(sprites('bs-life-moat', [3], 8, 'turtle', 'moat'))
    out.update(sprites('bs-life-moat', [4, 5], 10, 'fish', 'moat'))
    out.update(sprites('bs-life-moat', [6, 7, 8], 5, 'fly', 'moat'))
    out.update(sprites('bs-life-moat', [9, 10], 22, 'heron', 'moat'))
    out.update(sprites('bs-life-birds', [8, 9, 10, 11], 9, 'bat', 'wall'))
    out.update(sprites('bs-life-birds', [12, 13], 7, 'butterfly', 'terrace'))
    out.update(sprites('bs-life-birds', [14, 15, 16], 18, 'gecko', 'wall'))
    out.update(sprites('bs-life-birds', [0, 1, 2, 3, 4, 5, 6], 9, 'dove', 'court'))
    out.update(sprites('bs-life-lotus', [0], 14, 'lotus-bud', 'moat'))
    out.update(sprites('bs-life-lotus', [2], 14, 'lotus-open', 'court'))
    out.update(sprites('bs-life-lotus', [3, 4], 8, 'lotus-pad', 'moat'))
    out.update(sprites('bs-life-lotus', [8], 24, 'cattail', 'moat'))

    return out


def set_pieces():
    gates = [keyed('bs-endwall', box=box) for box in ((26, 80, 666, 685), (706, 80, 1348, 732))]
    gates = [guard(fold(shadowed(lit(trimmed(resized(g, 62 / 605)), 'moat'), None, SINK, 150), 48)) for g in gates]
    posts = trimmed(resized(keyed('bs-posts-run'), 0.11))

    return {
        'gate-east': building('bs-gate-east', 128, 'moat'),
        'gate-great': building('bs-gate-great', 150, 'wall'),
        'library': building('bs-library-b', 150, 'terrace'),
        'raider-gate': gates[0],
        'raider-gate-open': gates[1],
        'posts-run': guard(fold(lit(toward(posts, (40, 70, 80), 0.12), 'moat'), 40)),
        'treadwheel': building('bs-lift-head', 64, 'terrace', box=(560, 14, 1000, 300)),
    }


def build():
    out = set_pieces()
    out.update(holders())
    out.update(life())

    return out


if __name__ == '__main__':
    made = build()
    for name, image in made.items():
        save(image, f'dress/{name}.png')
        print(name, image.size)

    contact(list(made.items()), 'pieces.png', 3, columns=8)
